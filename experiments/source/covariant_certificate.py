# SPDX-License-Identifier: MIT
"""Exact identities for a closed classical canonical four-scalar source class.

This is a covariant field-model closure, not an identified elastic material.
It excludes matching a pointwise NEC-violating target with this source class.
"""
import sympy as s


def run_symbolic():
    q, p, support, reservoir = fields = s.symbols('q p support reservoir', real=True)
    # Natural units c=hbar=1. Positive hypothetical coefficients, not material data.
    V = (q*q + 2*p*p + 3*support**2 + 4*reservoir**2)/2
    V += (q-p)**2/4 + (q-support)**2/6 + (q-reservoir)**2/8 + q**4/20
    grad = [[s.Symbol(f'd{a}_{mu}', real=True) for mu in range(4)] for a in range(4)]
    hess = [[[s.Symbol(f'dd{a}_{min(mu,nu)}_{max(mu,nu)}', real=True)
              for nu in range(4)] for mu in range(4)] for a in range(4)]
    eta = [-1, 1, 1, 1]
    potential_gradient = [s.diff(V, f) for f in fields]
    box = [sum(eta[mu]*hess[a][mu][mu] for mu in range(4)) for a in range(4)]
    residuals = []
    # Expand divergence of mixed T^mu_nu directly by the product rule.
    # T^mu_nu = sum_a eta^mu_mu grad_a,mu grad_a,nu - delta^mu_nu B.
    for nu in range(4):
        divergence = sum(eta[mu]*(hess[a][mu][mu]*grad[a][nu]
                                 + grad[a][mu]*hess[a][mu][nu])
                         for a in range(4) for mu in range(4))
        divergence -= sum(eta[mu]*grad[a][mu]*hess[a][nu][mu]
                          for a in range(4) for mu in range(4))
        divergence -= sum(potential_gradient[a]*grad[a][nu] for a in range(4))
        on_shell_form = sum((box[a]-potential_gradient[a])*grad[a][nu] for a in range(4))
        residuals.append(s.expand(divergence-on_shell_form))
    k = s.symbols('k0 k1 k2 k3', real=True)
    norm = sum(eta[mu]*k[mu]**2 for mu in range(4))
    B = sum(eta[mu]*grad[a][mu]**2 for a in range(4) for mu in range(4))/2 + V
    squares = sum(sum(k[mu]*grad[a][mu] for mu in range(4))**2 for a in range(4))
    null_contraction = squares-norm*B
    null_remainder = s.rem(s.expand(null_contraction-squares),
                           k[0]**2-k[1]**2-k[2]**2-k[3]**2, k[0])
    mass_matrix = s.hessian(V, fields).subs({f:0 for f in fields})
    minors = [mass_matrix[:n,:n].det() for n in range(1,5)]
    # Principal symbol of four minimally coupled canonical scalar equations.
    xi = s.symbols('xi0 xi1 xi2 xi3', real=True)
    symbol = sum(eta[mu]*xi[mu]**2 for mu in range(4))
    principal = s.eye(4)*symbol
    checks = {
        'four_stress_divergence_identities_exact': all(r==0 for r in residuals),
        'null_contraction_is_sum_of_real_squares': s.expand(null_remainder)==0,
        'positive_vacuum_mass_matrix': all(v>0 for v in minors),
        'principal_characteristics_are_metric_null': s.expand(principal.det()-symbol**4)==0,
    }
    return {
        'protocol_id':'SWG-COVARIANT-CLOSURE-01',
        'model':'Four real classical minimally coupled canonical scalar fields with a nonnegative local polynomial potential',
        'signature':'(-,+,+,+)', 'units':'c=hbar=1; hypothetical coefficients',
        'potential':str(V), 'potential_gradient':[str(v) for v in potential_gradient],
        'stress_tensor':'T_mn=sum_a(d_m phi_a d_n phi_a)-g_mn*(0.5*sum_a(g^ab d_a phi d_b phi)+V)',
        'on_shell_divergence':'nabla_mu T^mu_nu=sum_a(Box_g phi_a-dV/dphi_a)*d_nu phi_a=0',
        'divergence_residuals_exact':[str(r) for r in residuals],
        'null_energy':'T_mn k^m k^n=sum_a(k^m d_m phi_a)^2 >= 0 for real null k',
        'null_identity_remainder_exact':str(null_remainder),
        'vacuum_mass_squared_matrix':[[str(v) for v in row] for row in mass_matrix.tolist()],
        'sylvester_leading_minors_exact':[str(v) for v in minors],
        'characteristic_polynomial':str(symbol**4),
        'checks':{k:bool(v) for k,v in checks.items()},
        'full_tensor_within_declared_field_class':True,
        'physical_material_identified':False,
        'pointwise_NEC_violating_target_match':'EXCLUDED within this classical canonical minimally coupled source class',
        'scope_limits':[
            'Local inertial symbolic identity extends covariantly by the scalar commutator and metric compatibility; it is not a numerical spacetime evolution.',
            'Field role names do not identify a real elastic solid, support structure, actuator or thermal bath.',
            'Finite conservative reservoir field exchanges energy; irreversible dissipation is not established.',
            'Local characteristics do not prove global existence, finite actuator reachability, vehicle stability or FTL.',
            'Quantum renormalized stress, noncanonical kinetic terms, nonminimal coupling and alternative gravitational equations are outside this certificate.',
            'Negative conclusion applies only to target tensors that require pointwise NEC violation under the same Einstein-matter matching assumptions.'
        ],
        'physical_ftl_demonstrated':False,'sympy_version':s.__version__,
    }
