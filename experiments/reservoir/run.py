"""MAT-02: damped shell with a tracked heat reservoir. Run only through scripts/reproduce.py."""
import argparse
import hashlib
import json
import math
import platform
from pathlib import Path

LIMIT = 1e-7


def exterior_mass(kick):
    # Initial proper mass is 1/2 at R=1 for every case.
    return 0.5 * (math.sqrt(1 + kick*kick) - 0.25)


def fluid(r, eta, e):
    excess = (0.625-2*e) * math.expm1(-2*(1+eta)*math.log(r)) / (1+eta)
    return 0.5-e+excess, 0.125-e+eta*excess


def matter(r, v, phi, u, X, c):
    """Total density, total pressure and reservoir density."""
    Sf, Pf = fluid(r, c['eta'], c['e'])
    kinetic, potential = 0.5*u*u, 0.5*(c['w']*phi)**2
    H = X * r**(-2*(1+c['chi']))
    return (Sf+kinetic+potential+H,
            Pf+kinetic-potential+c['chi']*H-c['zeta']*2*v/r, H)


def flow(y, c):
    r, v, phi, u, X, _, _, _ = y
    S, P, H = matter(r, v, phi, u, X, c)
    x = 2*c['M']/r
    if not 0 < x < 1 or not math.isfinite(S+P):
        raise ArithmeticError('outside admitted branch')
    A, B = math.sqrt(1+v*v), math.sqrt(1+v*v-x)
    if A <= r*S:
        raise ArithmeticError('outside admitted branch')
    d = x/(A+B)
    acc = A*B/(r*d)*(2*r*P+d-x/(2*B))
    theta = 2*v/r
    heat = c['gamma']*u*u + c['zeta']*theta*theta
    stored = 0. if c.get('discard') else r**(2*(1+c['chi']))*heat
    return (v, acc, u, -theta*u-c['w']**2*phi-c['gamma']*u, stored,
            2*r*v*P, r*r*heat, 2*r*v*c['chi']*H)


def step(y, h, c):
    k1 = flow(y, c)
    k2 = flow([a+h/2*b for a, b in zip(y, k1)], c)
    k3 = flow([a+h/2*b for a, b in zip(y, k2)], c)
    k4 = flow([a+h*b for a, b in zip(y, k3)], c)
    return [a+h/6*(p+2*q+2*s+t) for a, p, q, s, t in zip(y, k1, k2, k3, k4)]


def mass_residual(r, A, m, M):
    return abs(m*(A-m/(2*r))-M)


def static_radius(M, eta, e, chi):
    """Fully thermalised rest radius nearest R=1, or None between 0.8 and 1.01."""
    if 2*M >= 0.8:
        return None

    def balance(r):
        root = math.sqrt(1-2*M/r)
        m = r*(1-root)
        Sf, Pf = fluid(r, eta, e)
        return 2*r*(Pf+chi*(m/(r*r)-Sf)) + m/r - M/(r*root)
    if abs(balance(1.)) < 1e-15:
        return 1.
    for i in range(20000):
        for a, b in ((1-(i+1)*1e-5, 1-i*1e-5), (1+i*1e-5, 1+(i+1)*1e-5)):
            if b > 1.01 or balance(a)*balance(b) > 0:
                continue
            low = balance(a)
            for _ in range(80):
                mid = (a+b)/2
                if low*balance(mid) <= 0:
                    b = mid
                else:
                    a = mid
            return (a+b)/2
    return None


def failed(n, reason):
    """Keep a broken grid as evidence. It can never be valid."""
    return dict(n=n, status='numerical_failure', time=None, reason=reason, samples={}, errors={}, final_state=None)


def integrate(p, c, n):
    try:
        return evolve(p, c, n)
    except (ArithmeticError, ValueError) as error:
        return failed(n, str(error))


def evolve(p, c, n):
    y = [1., c['kick'], 0., math.sqrt(2*c['e']), 0., 0., 0., 0.]
    errors = dict(mass=0., work=0., junction=0., ledger=0.)
    peak, dec, sec, heat_drop = 0., math.inf, math.inf, 0.
    saved, status = {}, 'finished'
    for i in range(n*p['end']+1):
        if i:
            old = y[4]
            y = step(y, 1/n, c)
            heat_drop = max(heat_drop, old-y[4])
        r, v, phi, u, X, work, heat, heat_work = y
        if not all(map(math.isfinite, y)) or not r > 2*c['M']:
            raise ArithmeticError('invalid state')
        S, P, H = matter(r, v, phi, u, X, c)
        m, A, B = r*r*S, math.sqrt(1+v*v), math.sqrt(1+v*v-2*c['M']/r)
        errors['mass'] = max(errors['mass'], mass_residual(r, A, m, c['M']))
        errors['work'] = max(errors['work'], abs(m+work-0.5))
        errors['junction'] = max(errors['junction'], abs(A-B-r*S))
        errors['ledger'] = max(errors['ledger'], abs(r*r*H+heat_work-heat))
        dec, sec = min(dec, S-abs(P)), min(sec, S+2*P, S+P)
        peak = max(peak, abs(r-1))
        if i % n == 0 and i//n in p['samples']:
            saved[str(i//n)] = [r, v]
        if min(dec, sec) < 0 or peak >= p['band']:
            status = 'stress_exit' if min(dec, sec) < 0 else 'radius_exit'
            break
    return dict(n=n, status=status, time=i/n, max_abs_displacement=peak, min_DEC=dec, min_SEC=sec,
                largest_heat_decrease=heat_drop, errors=errors, samples=saved, final_state=y)


def trajectory(p, eta, e, w, chi, kick, **changes):
    c = dict(eta=eta, e=e, w=w, chi=chi, kick=kick, M=exterior_mass(kick),
             gamma=p['gamma'], zeta=p['zeta'])
    c.update(changes)
    grids = [integrate(p, c, n) for n in p['steps_per_unit']]
    fine, deltas, valid = grids[-1], None, False
    if all(g['status'] != 'numerical_failure' for g in grids):
        deltas = [max(abs(a-b) for t in x['samples'].keys() & y['samples'].keys()
                      for a, b in zip(x['samples'][t], y['samples'][t])) for x, y in zip(grids, grids[1:])]
        times = [g['time'] for g in grids]
        valid = (len({g['status'] for g in grids}) == 1 and max(times)-min(times) < 0.1 and max(deltas) < 1e-6
                 and max(fine['errors'].values()) < LIMIT and fine['largest_heat_decrease'] <= 0)
    target = static_radius(c['M'], eta, e, chi)

    def rests(radius, tolerance):
        return bool(valid and fine['status'] == 'finished' and radius is not None and all(
            abs(g['final_state'][0]-radius) < tolerance and abs(g['final_state'][1]) < tolerance for g in grids))
    return dict(parameters=c, predicted_radius=target, valid=valid, grid_deltas=deltas,
                status=fine['status'] if valid else 'unresolved',
                settled=rests(target, 1e-6), returned=rests(1., 1e-5), grids=grids)


def decide(rows):
    """Apply the registered rules. Unresolved trajectories cannot confirm or reject."""
    valid = [r for r in rows if r['valid']]
    finished = [r for r in valid if r['status'] == 'finished']
    def state(rejected, supported):
        return 'rejected' if rejected else 'supported' if supported and len(valid) == len(rows) else 'inconclusive'
    def ends(chi_is_one, returned):
        return any(r['settled'] and r['returned'] is returned
                   and (r['parameters']['chi'] == 1) is chi_is_one for r in valid)
    return dict(
        trajectories=len(rows), valid=len(valid), finished=len(finished),
        settled=sum(r['settled'] for r in rows), returned=sum(r['returned'] for r in rows),
        exits=len(valid)-len(finished), unresolved=len(rows)-len(valid),
        H1=state(any(not r['settled'] for r in finished), finished),
        H2=state(any((r['returned'] and r['parameters']['chi'] < 1) or
                     (r['settled'] and not r['returned'] and r['parameters']['chi'] == 1) for r in valid),
                 ends(False, False) and ends(True, True)),
        former_exits=[dict(eta=r['parameters']['eta'], e=r['parameters']['e'], omega=r['parameters']['w'],
                           chi=r['parameters']['chi'], kick=r['parameters']['kick'], status=r['status'],
                           settled=r['settled'])
                      for r in rows if r['parameters']['e'] == 0.001 and
                      (r['parameters']['eta'] == 0.6 or r['parameters']['w'] < 1)])


def frequency(eta, tag):
    return 1. if tag == '1' else 0.5*math.sqrt(2.5*(eta-0.55))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    opt = parser.parse_args()
    raw = Path(__file__).with_name('protocol.json').read_bytes()
    p = json.loads(raw)
    controls = dict(static=trajectory(p, 0.6, 0., 1., 0.5, 0.),
                    lost_heat=trajectory(p, 0.8, 0.001, 1., 0.5, 0., discard=True),
                    field_only=trajectory(p, 0.8, 0.001, 1., 0.5, 0., zeta=0.),
                    damped=trajectory(p, 0.7, 0.0005, 1., 0.5, 0.),
                    excess_mass=trajectory(p, 0.7, 0.0005, 1., 0.5, 0., M=exterior_mass(0.)+0.001))
    rows = [trajectory(p, eta, e, frequency(eta, tag), chi, kick)
            for eta in p['eta'] for e in p['e'] for tag in p['frequencies']
            for chi in p['chi'] for kick in p['seeds'][str(chi)]]
    static, lost, field = controls['static'], controls['lost_heat'], controls['field_only']
    checks = dict(
        static=static['valid'] and static['grids'][-1]['max_abs_displacement'] < 1e-12,
        lost_heat=not lost['valid'] and lost['grids'][-1]['errors'].get('work', 0) > LIMIT,
        field_only=field['valid'] and field['status'] == 'finished' and not field['settled'],
        damped=controls['damped']['valid'] and controls['damped']['settled'] and not controls['damped']['returned'],
        excess_mass=not controls['excess_mass']['valid'])
    record = dict(campaign=p['campaign'], python=platform.python_version(),
                  protocol_sha256=hashlib.sha256(raw).hexdigest(), checks=checks, decision=decide(rows),
                  controls=controls, models=rows, physical_ftl_demonstrated=False,
                  measurements=0, nonspherical_modes=False)
    # Write first: a failed control is evidence too and must stay inspectable.
    with opt.output.open('x') as out:
        print(json.dumps(record, allow_nan=False, separators=(',', ':')).replace('{"n":', '\n{"n":'), file=out)
    if not all(checks.values()):
        raise ArithmeticError('control failure')


if __name__ == '__main__':
    main()
