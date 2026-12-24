"""MAT-04: does an elastic wall stay round on the path from weak gravity to 0.375?"""
import os
for _name in ('OPENBLAS_NUM_THREADS', 'OMP_NUM_THREADS', 'MKL_NUM_THREADS'):
    os.environ[_name] = '1'
import argparse  # noqa: E402
import json  # noqa: E402
from pathlib import Path  # noqa: E402
import sys  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import energy  # noqa: E402
import modes  # noqa: E402


def first_signs(D):
    """Indices i where D changes sign between i and i+1."""
    return [int(i) for i in np.where(D[:-1]*D[1:] < 0)[0]]


def touches(D):
    """Near-double roots: a minimum of |D| whose parabola reaches zero without a sign change."""
    found = []
    for i in range(1, len(D)-1):
        a, b, c = D[i-1:i+2]
        if a*b > 0 and b*c > 0 and abs(b) < min(abs(a), abs(c)):
            curvature, slope = (a-2*b+c)/2, (c-a)/2
            if slope*slope-4*curvature*b >= 0:
                found.append(i)
    return found


def scan(ratio, nu, orders, targets, steps, c0=1.0):
    """All zero-frequency points on one path, for one grid."""
    e, B, C = modes.path_to(np.asarray(targets), ratio, nu, c0, steps)
    rows = []
    for l in orders:
        D = modes.mismatch(e, B, ratio, nu, l, c0, steps)
        if not np.isfinite(D).all():
            raise ArithmeticError('nonfinite determinant')
        rows.append(dict(l=l, zeros=[interpolate(C, D, i) for i in first_signs(D)],
                         touches=[float(C[i]) for i in touches(D)], determinant=D.tolist()))
    return dict(steps=steps, compactness=C.tolist(), orders=rows)


def wall(p, ratio, nu):
    """One wall with its decision. A numerical failure leaves this wall unresolved, not the others."""
    try:
        return examine(p, ratio, nu)
    except (ArithmeticError, np.linalg.LinAlgError) as error:
        return dict(relaxed_ratio=ratio, poisson=nu, valid=False, first_zero=None,
                    disposition='unresolved', failure=str(error))


def slowest_wave(strains, sizes, ratio, nu):
    """Smallest squared speed of short waves in any direction, over the path and the wall."""
    return min(modes.static.profile(float(e), ratio, float(B), nu, steps=40)['smallest_speed2']
               for e, B in zip(strains, sizes))


def examine(p, ratio, nu):
    targets = np.linspace(p['start'], p['end'], p['points'])
    grids = [scan(ratio, nu, p['orders'], targets, steps) for steps in p['steps']]
    start = float(modes.path_to(targets[:1], ratio, nu, 1.0, p['steps'][-1])[0][0])
    size = float(modes.sizes_for([start], ratio, nu, 1.0, 100)[0])
    energies = {str(l): energy.lowest(start, size, ratio, nu, l, 1.0, cells=100) for l in p['orders']}
    e, B, _ = modes.path_to(targets, ratio, nu, 1.0, p['steps'][0])
    slowest = slowest_wave(e[::7], B[::7], ratio, nu)
    drift, agree = 0.0, True
    for rows in zip(*(g['orders'] for g in grids)):
        agree &= len({len(row['zeros']) for row in rows}) == 1 and not any(row['touches'] for row in rows)
        for a, b in zip(rows[-2]['zeros'], rows[-1]['zeros']):
            drift = max(drift, abs(a/b-1))
    first = [(row['zeros'][0], row['l']) for row in grids[-1]['orders'] if row['zeros']]
    valid = bool(agree and drift < p['grid_tolerance'] and min(energies.values()) > 0 and slowest > 0)
    return dict(relaxed_ratio=ratio, poisson=nu, valid=valid, grid_drift=drift, start_energies=energies,
                slowest_wave_speed2=slowest,
                first_zero=dict(compactness=min(first)[0], l=min(first)[1]) if first else None,
                disposition='unresolved' if not valid else 'rejected' if first else 'no_mode_found', grids=grids)


def thresholds(strains, ratio, nu, orders, c0, steps, free=True):
    """First zero in strain for each order, from the coupled equations in very weak gravity."""
    B = modes.sizes_for(strains, ratio, nu, c0, steps)
    found = {}
    for l in orders:
        D = modes.mismatch(strains, B, ratio, nu, l, c0, steps, free)
        i = first_signs(D)
        if i:
            found[l] = interpolate(strains, D, i[0])
    return found


def interpolate(x, y, i):
    """Cubic interpolation of the sign change between i and i+1."""
    j = min(max(i-1, 0), len(x)-4)
    fit = np.poly1d(np.polyfit(x[j:j+4]-x[i], y[j:j+4], 3))
    low, high, sign = 0.0, x[i+1]-x[i], np.sign(fit(0.0))
    for _ in range(60):
        middle = (low+high)/2
        low, high = (middle, high) if np.sign(fit(middle)) == sign else (low, middle)
    return float(x[i]+(low+high)/2)


def controls(p):
    """Checks away from the registered walls, all in weak gravity."""
    c = p['controls']
    c0, steps = c['c0'], p['steps'][1]
    out = {}
    worst, clamped = 0.0, np.inf
    for ratio, nu, end in c['energy_walls']:
        strains = np.linspace(-0.002, end, 60)
        sizes = modes.sizes_for(strains, ratio, nu, c0, steps)
        ours = thresholds(strains, ratio, nu, c['energy_orders'], c0, steps)
        wrong = thresholds(strains, ratio, nu, c['energy_orders'], c0, steps, free=False)
        for l in c['energy_orders']:
            E = np.array([energy.lowest(a, b, ratio, nu, l, c0, cells=100) for a, b in zip(strains, sizes)])
            theirs = interpolate(strains, E, first_signs(E)[0])
            worst = max(worst, abs(ours.get(l, np.inf)/theirs-1))
            clamped = min(clamped, abs(wrong.get(l, np.inf)/theirs-1))
    out['energy'] = dict(largest_relative_difference=worst, passed=bool(worst < 1e-4))
    out['clamped_face'] = dict(smallest_relative_difference=float(clamped) if np.isfinite(clamped) else None,
                               passed=bool(clamped > 0.05))
    ratio, nu, end = c['energy_walls'][0]
    e = np.array([-0.02])
    B = modes.sizes_for(e, ratio, nu, c0, steps)
    shift = energy.lowest(-0.02, B[0], ratio, nu, 1, c0, cells=100)
    dent = energy.lowest(-0.02, B[0], ratio, nu, 2, c0, cells=100)
    near = [float(modes.mismatch(e, B, ratio, nu, l, c0, steps)[0]) for l in (1.01, 1.001)]
    out['translation'] = dict(energy_l1=shift, energy_l2=dent, determinant_ratio=near[0]/near[1],
                              passed=bool(abs(shift) < 1e-5*dent and abs(near[0]/near[1]-10) < 0.5))
    thin = []
    for ratio in c['thin_ratios']:
        strains = np.linspace(-0.001, -0.06, 60)
        found = thresholds(strains, ratio, 0.3, c['thin_orders'], c0, steps)
        e = np.array([max(found.values())])
        B = modes.sizes_for(e, ratio, 0.3, c0, steps)
        r, m, _ = modes.static.shoot(e, ratio, B, 0.3, c0, steps)[1]
        inner = ratio*B*np.exp(e)
        h = float(2*((r-inner)/(r+inner))[0])
        young = c0*(1+0.3)*(1-0.6)/(1-0.3)
        thin.append(dict(thickness=h, required=float(young/(2*m/(r+inner))[0]), published=required(h)))
    gaps = [t['required']/t['published']-1 for t in thin]
    out['thin_limit'] = dict(walls=thin, relative_differences=gaps,
                             passed=bool(abs(gaps[-1]) < 0.05 and abs(gaps[-1]) < abs(gaps[0])))
    soft = []
    for nu in c['soft_poisson']:
        mu = modes.static.moduli(nu, c0)[1]
        strains = np.linspace(-0.002, -0.2, 60)
        e = np.array([max(thresholds(strains, 0.9, nu, c['soft_orders'], c0, steps).values())])
        B = modes.sizes_for(e, 0.9, nu, c0, steps)
        soft.append(dict(poisson=nu, shear=mu/c0,
                         limit=float(modes.compactness(e, B, 0.9, nu, c0, steps)[0])/c0))
    out['little_shear'] = dict(walls=soft, passed=bool(
        abs(soft[1]['limit']/soft[0]['limit']/(soft[1]['shear']/soft[0]['shear'])-1) < 0.1))
    return out


def required(h):
    """Thin-wall stiffness E/rho in units GM/R from docs/ANGULAR_STABILITY.md."""
    sys.path.insert(0, str(HERE.parent/'angular'))
    import newtonian
    return float(newtonian.required_stiffness(h))


def verdicts(walls, controls_pass):
    """H1: every A/B=0.9 wall has a zero mode. H2: no A/B=0.8 wall has one."""
    def judge(ratio, expected):
        got = [w['disposition'] for w in walls if w['relaxed_ratio'] == ratio]
        if not controls_pass or not got:
            return 'inconclusive'
        if any(g not in (expected, 'unresolved') for g in got):
            return 'rejected'
        return 'supported' if all(g == expected for g in got) else 'inconclusive'
    return dict(H1=judge(0.9, 'rejected'), H2=judge(0.8, 'no_mode_found'))


def report(p):
    checks = controls(p)
    passed = all(c['passed'] for c in checks.values())
    walls = [wall(p, ratio, nu) for ratio in p['ratios'] for nu in p['poisson']]
    return dict(campaign=p['campaign'], controls=checks, controls_pass=passed, walls=walls,
                verdicts=verdicts(walls, passed), physical_ftl_demonstrated=False)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', required=True)
    path = Path(parser.parse_args().output)
    protocol = json.loads((HERE/'protocol.json').read_text(encoding='utf-8'))
    with path.open('x', encoding='utf-8') as handle:
        json.dump(report(protocol), handle, indent=1, allow_nan=False)
        handle.write('\n')
