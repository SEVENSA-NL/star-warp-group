# SPDX-License-Identifier: MIT
"""Finite moving source/support masses plus two explicit elastic wave ports.

Linear transverse mechanics in SI units. No 3+1 stress-energy or GR claim.
All massive coordinates are at the same ideal point junction. Both ports
are separate finite strings in the frozen early-time window; reservoir radiation is not intrinsic
absorption into the same measurement port.
"""
from __future__ import annotations

from fractions import Fraction as F
import copy
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import sys

import numpy as np
import scipy
from scipy.integrate import quad, solve_ivp
from scipy.linalg import expm


def rational_parameters(protocol):
    p = {k: F(v) for k, v in protocol['parameters_si'].items()}
    positive = [k for k in p if k != 'pump_initial_velocity_m_per_s']
    if any(p[k] <= 0 for k in positive):
        raise ValueError('Mass, stiffness, impedance, speed and distance must be positive')
    if p['wave_speed_m_per_s'] > 299792458:
        raise ValueError('Wave speed exceeds c')
    return p


def matrices(p):
    m, M, P = [p[k] for k in ('material_mass_kg', 'support_mass_kg', 'pump_mass_kg')]
    k, h = [p[k] for k in ('material_support_spring_N_per_m', 'material_pump_spring_N_per_m')]
    Z0, Zr = [p[k] for k in ('measurement_port_impedance_kg_per_s', 'reservoir_port_impedance_kg_per_s')]
    Z = Z0 + Zr
    # State order q, X, Y, dq/dt, dX/dt, dY/dt.
    A = [[F(0) for _ in range(6)] for _ in range(6)]
    for i in range(3):
        A[i][i+3] = F(1)
    A[3] = [-(k+h)/m, k/m, h/m, -Z/m, F(0), F(0)]
    A[4] = [k/M, -k/M, F(0), F(0), F(0), F(0)]
    A[5] = [h/P, F(0), -h/P, F(0), F(0), F(0)]
    H = [[F(0) for _ in range(6)] for _ in range(6)]
    H[0][0], H[1][1], H[2][2] = k+h, k, h
    H[0][1] = H[1][0] = -k
    H[0][2] = H[2][0] = -h
    H[3][3], H[4][4], H[5][5] = m, M, P
    return A, H


def multiply(a, b):
    return [[sum((a[i][k]*b[k][j] for k in range(len(b))), F(0))
             for j in range(len(b[0]))] for i in range(len(a))]


def transpose(a):
    return [list(row) for row in zip(*a)]


def rank_rational(a):
    a = [[F(x) for x in row] for row in a]
    row = 0
    for col in range(len(a[0])):
        pivot = next((i for i in range(row, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[row], a[pivot] = a[pivot], a[row]
        v = a[row][col]
        a[row] = [x/v for x in a[row]]
        for i in range(len(a)):
            if i != row and a[i][col]:
                f = a[i][col]
                a[i] = [x-f*y for x, y in zip(a[i], a[row])]
        row += 1
        if row == len(a):
            break
    return row


def exact_checks(p):
    A, H = matrices(p)
    Z = p['measurement_port_impedance_kg_per_s'] + p['reservoir_port_impedance_kg_per_s']
    ah, ha = multiply(transpose(A), H), multiply(H, A)
    balance = [[ah[i][j]+ha[i][j]+(2*Z if i == j == 3 else 0)
                for j in range(6)] for i in range(6)]
    # P_total = m*vq + M*vX + P*vY + (Z0+Zr)*q, outgoing ports.
    momentum = [[Z, F(0), F(0), p['material_mass_kg'], p['support_mass_kg'], p['pump_mass_kg']]]
    pb = multiply(momentum, A)
    b = [[F(0)], [F(0)], [F(0)], [F(0)], [F(0)], [1/p['pump_mass_kg']]]
    columns = [b]
    for _ in range(5):
        columns.append(multiply(A, columns[-1]))
    ctrb = [[col[i][0] for col in columns] for i in range(6)]
    c = [[F(1), F(0), F(0), F(0), F(0), F(0)]]
    obs = [c[0]]
    for _ in range(5):
        c = multiply(c, A)
        obs.append(c[0])
    # Dark internal mode of q readout when the two spring/mass frequencies coincide.
    d = dict(p)
    d['material_pump_spring_N_per_m'] = (
        d['material_support_spring_N_per_m']*d['pump_mass_kg']/d['support_mass_kg'])
    da, _ = matrices(d)
    dc = [[F(1), F(0), F(0), F(0), F(0), F(0)]]
    dobs = [dc[0]]
    for _ in range(5):
        dc = multiply(dc, da)
        dobs.append(dc[0])
    return {
        'energy_identity_exact': all(x == 0 for row in balance for x in row),
        'transverse_momentum_identity_exact': all(x == 0 for x in pb[0]),
        'energy_matrix_zero_entries': [[str(x) for x in row] for row in balance],
        'momentum_derivative_zero_entries': [str(x) for x in pb[0]],
        'pump_force_controllability_rank': rank_rational(ctrb),
        'q_observability_rank': rank_rational(obs),
        'coincident_internal_frequency_q_observability_rank': rank_rational(dobs),
        'controllability_scope': 'Unbounded ideal force on colocated pump mass; algebraic reachability only. Prepared +/- finite initial velocities tested separately. No finite-horizon, saturated-actuator or continuum-global controllability claim.'
    }


def state_at(A, z0, t):
    if t < 0:
        raise ValueError('Use retarded_field for pre-initial times; no backward evolution')
    return expm(A*t) @ z0


def retarded_field(A, z0, t, distance, wave_speed):
    """Exact outgoing d'Alembert boundary solution for initially resting lead.

    This is the analytic domain of dependence, not a threshold applied to
    numerical pre-response. Does not claim an arbitrary spectral fit is causal.
    """
    tau = t-distance/wave_speed
    if tau < 0:
        return 0.0
    return float(state_at(A, z0, tau)[0])


def scattering(p, omega, reservoir=True):
    """Two-port steady-state transfer, computed through local dynamical matrix.

    q = f_in + f_out at measurement boundary. Solve with incident velocity 1.
    Retained reservoir flux is genuine energy leaving through a separate port.
    """
    pp = dict(p)
    if not reservoir:
        pp['reservoir_port_impedance_kg_per_s'] = F(0)
    aa, _ = matrices(pp)
    a = np.array(aa, dtype=float)
    forcing = np.zeros(6, dtype=complex)
    Z0 = float(pp['measurement_port_impedance_kg_per_s'])
    Zr = float(pp['reservoir_port_impedance_kg_per_s'])
    forcing[3] = 2*Z0/float(pp['material_mass_kg'])
    z = np.linalg.solve(1j*omega*np.eye(6)-a, forcing)
    r = z[3]-1
    absorption = Zr*abs(z[3])**2/Z0
    return {'omega_rad_per_s': omega, 'reflected_power_fraction': float(abs(r)**2),
            'reservoir_power_fraction': float(absorption),
            'power_balance_error': float(abs(abs(r)**2+absorption-1))}


def check_stop(protocol_path):
    if os.environ.get('SWG_STOP') == '1':
        raise RuntimeError('SWG_STOP=1')
    # Inspect enclosing checkout, not just output filename.
    for parent in [Path.cwd(), *Path(protocol_path).resolve().parents]:
        for name in ('STOP', 'STOP_RESEARCH', 'STOP_SWG'):
            if (parent/name).exists():
                raise RuntimeError(f'Stop marker present: {name}')


def run_suite(protocol_path):
    """One registered suite invocation; root runner owns the persistent ledger."""
    check_stop(protocol_path)
    raw = Path(protocol_path).read_bytes()
    protocol = json.loads(raw)
    p = rational_parameters(protocol)
    A0, H0 = matrices(p)
    A, H = np.array(A0, dtype=float), np.array(H0, dtype=float)
    exact = exact_checks(p)
    z0 = np.zeros(6)
    z0[5] = float(p['pump_initial_velocity_m_per_s'])
    m, M, P = [float(p[k]) for k in ('material_mass_kg', 'support_mass_kg', 'pump_mass_kg')]
    Z0, Zr = [float(p[k]) for k in ('measurement_port_impedance_kg_per_s', 'reservoir_port_impedance_kg_per_s')]
    Einit, Pinit = .5*P*z0[5]**2, P*z0[5]
    duration = float(F(protocol['duration_s']))
    port_length = float(p['each_port_length_m'])
    endpoint_time = port_length/float(p['wave_speed_m_per_s'])
    if duration >= endpoint_time:
        raise ValueError('Run extends to finite-port endpoint interaction; outgoing reduction no longer admitted')
    times = np.linspace(0, duration, protocol['sample_count'])
    states = np.array([state_at(A, z0, t) for t in times])
    # Independent integration algorithm, not another model or parameter trial.
    ivp = solve_ivp(lambda t, z: A @ z, (0, duration), z0,
                    method='DOP853', t_eval=times, rtol=2e-12, atol=1e-14)
    if not ivp.success:
        raise RuntimeError(ivp.message)
    comparison = float(np.max(np.abs(states-ivp.y.T)))
    local = .5*np.einsum('ij,jk,ik->i', states, H, states)
    # Independent quadrature of vq^2; do NOT define bath energy as Einit-E_local.
    energy_records = []
    for t in [0., 1., 5., 10., 30., duration]:
        integral, qerr = quad(lambda s: float(state_at(A, z0, s)[3])**2,
                             0., t, epsabs=1e-13, epsrel=2e-11, limit=200)
        st = state_at(A, z0, t)
        el = float(.5*st @ H @ st)
        eout, eres = Z0*integral, Zr*integral
        ptot = m*st[3]+M*st[4]+P*st[5]+(Z0+Zr)*st[0]
        energy_records.append({
            'time_s': t, 'local_energy_J': el, 'outgoing_measurement_energy_J': eout,
            'reservoir_energy_J': eres, 'total_energy_J': el+eout+eres,
            'energy_residual_J': el+eout+eres-Einit,
            'momentum_total_kg_m_per_s': float(ptot),
            'momentum_residual_kg_m_per_s': float(ptot-Pinit),
            'quadrature_error_estimate_J': float((Z0+Zr)*qerr),
            'quadrature_error_is_certified': False,
            'apparent_deficit_if_reservoir_omitted_J': Einit-el-eout
        })
    energy_error = max(abs(x['energy_residual_J']) for x in energy_records)/Einit
    momentum_error = max(abs(x['momentum_residual_kg_m_per_s']) for x in energy_records)
    distance, speed = [float(p[k]) for k in ('observation_distance_m', 'wave_speed_m_per_s')]
    arrival = distance/speed
    causal_records = []
    for off in protocol['arrival_offsets_s']:
        offset = float(F(off))
        t = arrival+offset
        causal_records.append({'time_s': t, 'offset_from_front_s': offset,
                               'displacement_m': retarded_field(A, z0, t, distance, speed)})
    frequencies = [float(F(v)) for v in protocol['frequencies_rad_per_s']]
    freq = [scattering(p, w) for w in frequencies]
    single_port = [scattering(p, w, reservoir=False) for w in frequencies]
    asymptotic = 4*Z0*Zr/m**2
    high_value = frequencies[-1]**2*freq[-1]['reservoir_power_fraction']
    eig = np.linalg.eigvals(A)
    zeros = sum(abs(v) < 1e-10 for v in eig)
    # Negative admission control only; no negative-stiffness evolution.
    bad = copy.deepcopy(protocol)
    bad['parameters_si']['material_support_spring_N_per_m'] = '-5'
    try:
        rational_parameters(bad)
        negative_rejected = False
    except ValueError:
        negative_rejected = True
    null_states = np.array([state_at(A, np.zeros(6), t) for t in times])
    opposite = np.array([state_at(A, -z0, t) for t in times])
    checks = {
        'exact_energy_identity': exact['energy_identity_exact'],
        'exact_momentum_identity': exact['transverse_momentum_identity_exact'],
        'controllability_rank_6': exact['pump_force_controllability_rank'] == 6,
        'observability_rank_6': exact['q_observability_rank'] == 6,
        'dark_mode_negative_control': exact['coincident_internal_frequency_q_observability_rank'] < 6,
        'energy_ledger': energy_error <= protocol['acceptance']['max_relative_energy_residual'],
        'momentum_ledger': momentum_error <= protocol['acceptance']['max_absolute_momentum_residual_kg_m_per_s'],
        'independent_numerical_route': comparison <= protocol['acceptance']['max_expm_ivp_component_difference_si'],
        'strict_prearrival_zero': all(r['displacement_m'] == 0 for r in causal_records if r['offset_from_front_s'] < 0),
        'nonzero_after_arrival': next(abs(r['displacement_m']) for r in causal_records if r['offset_from_front_s'] == .5) >= protocol['acceptance']['positive_signal_at_arrival_plus_half_second_min_abs_m'],
        'two_port_scattering_power': max(r['power_balance_error'] for r in freq) <= protocol['acceptance']['max_scattering_power_balance_error'],
        'one_port_no_absorption': max(abs(r['reflected_power_fraction']-1) for r in single_port) <= 1e-12 and all(r['reservoir_power_fraction'] == 0 for r in single_port),
        'high_frequency_rolloff': abs(high_value/asymptotic-1) <= protocol['acceptance']['high_frequency_scaled_absorption_relative_error_at_10000'],
        'passive_stability': max(v.real for v in eig) <= protocol['acceptance']['max_positive_eigenvalue_real_part_per_s'] and zeros == 1,
        'negative_stiffness_rejected': negative_rejected,
        'zero_pump_exact': bool(np.all(null_states == 0)),
        'opposite_pump_sign': bool(np.max(np.abs(opposite+states)) == 0),
        'hidden_reservoir_not_free_energy': abs(energy_records[-1]['apparent_deficit_if_reservoir_omitted_J']-energy_records[-1]['reservoir_energy_J']) <= Einit*1e-9 and energy_records[-1]['reservoir_energy_J'] > Einit/10
    }
    checks = {name: bool(value) for name, value in checks.items()}
    return {
        'protocol_id': protocol['protocol_id'], 'protocol_sha256': hashlib.sha256(raw).hexdigest(),
        'source_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'evidence_level': 'exact_algebra_plus_numerical_reduced_model',
        'suite_checks': checks, 'passed': sum(checks.values()), 'total': len(checks),
        'exact': exact, 'parameters_si': protocol['parameters_si'],
        'initial_energy_J': Einit, 'initial_transverse_momentum_kg_m_per_s': Pinit,
        'finite_ports': {'each_length_m': port_length, 'first_endpoint_interaction_s': endpoint_time, 'window_s': duration, 'measurement_lead_reference_mass_kg': Z0*port_length/float(p['wave_speed_m_per_s']), 'reservoir_lead_reference_mass_kg': Zr*port_length/float(p['wave_speed_m_per_s']), 'reference_mass_is_complete_apparatus_mass': False},
        'max_relative_energy_residual': energy_error,
        'max_absolute_momentum_residual_kg_m_per_s': momentum_error,
        'max_expm_ivp_component_difference_si': comparison,
        'energy_records': energy_records,
        'strict_causal_front_arrival_s': arrival, 'causal_records': causal_records,
        'scattering': freq, 'one_port_control': single_port,
        'asymptotic_omega_squared_absorption': asymptotic,
        'last_omega_squared_absorption': high_value,
        'eigenvalues_per_s': [{'real': float(v.real), 'imag': float(v.imag)} for v in eig],
        'neutral_translation_modes': int(zeros),
        'environment': {'python': sys.version.split()[0], 'numpy': np.__version__, 'scipy': scipy.__version__, 'platform': platform.system()},
        'limitations': [
            'Complete energy and transverse momentum only within a linear reduced mechanical action; fixed longitudinal tensions and 3D supports are not modeled.',
            'The finite strings are evaluated only before their first endpoint interaction. Their later reflections and recurrence are not simulated. Harmonic scattering separately uses ideal half-line ports; it is not the infinite-time absorption of a finite closed object.',
            'No constitutive data, quantum state, finite-temperature material, nonlinear failure, 3+1 Hilbert stress tensor, ANEC test, gravitational scattering, metric response or FTL result.',
            'The numerical quadrature error estimates are not rigorous enclosures. Exact algebraic identities are independent of these floating-point tests.',
            'No physical restart, bounded shutdown reachability, actuator saturation or full continuum controllability is established.',
            'Exact causal zeros follow the analytic outgoing characteristic solution and frozen causal initial data, not a numerical clamp on a fitted spectral response.',
            'This is not a replay or repair of historical LOCAL-PUMP/QNM or W1 work; historical failures and budgets are unchanged.'
        ],
        'full_3plus1_stress_tensor_complete': False, 'physical_ftl_demonstrated': False
    }


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--protocol', required=True)
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    dest = Path(args.output)
    if dest.exists():
        raise SystemExit('Refuse to replace an existing outcome')
    result = run_suite(args.protocol)
    dest.write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps({'protocol_id': result['protocol_id'], 'passed': result['passed'], 'total': result['total'], 'physical_ftl_demonstrated': False}))
    raise SystemExit(0 if result['passed'] == result['total'] else 1)
