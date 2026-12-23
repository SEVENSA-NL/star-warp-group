"""Forward dynamics only. Use the fixed campaign in scripts/reproduce.py."""
import argparse
import hashlib
import json
import math
import platform
from pathlib import Path


def initial(e, kick):
    mass = 0.5 * (math.sqrt(1 + kick*kick) - 0.25)
    return mass, (1., kick, 0., math.sqrt(2*e), 0.)


def matter(r, phi, u, eta, e, w):
    # Integrated surface first law for an affine fluid at fixed composition.
    excess = (0.625-2*e) * math.expm1(-2*(1+eta)*math.log(r)) / (1+eta)
    kinetic, potential = 0.5*u*u, 0.5*(w*phi)**2
    return (0.5-e+excess + kinetic+potential,
            0.125-e+eta*excess + kinetic-potential)


def mass_residual(r, A, m, M):
    return abs(m*(A-m/(2*r))-M)


def flow(state, M, eta, e, w):
    r, v, phi, u, work = state
    S, P = matter(r, phi, u, eta, e, w)
    x = 2*M/r
    A, B = math.sqrt(1+v*v), math.sqrt(1+v*v-x)
    if x >= 1 or A <= r*S or not math.isfinite(S+P+work):
        raise ArithmeticError('outside admitted branch')
    d = x/(A+B)
    acc = A*B/(r*d)*(2*r*P+d-x/(2*B))
    return v, acc, u, -2*v*u/r-w*w*phi, 2*r*v*P


def step(y, h, args):
    a = flow(y, *args)
    b = flow(tuple(v+h*k/2 for v,k in zip(y,a)), *args)
    c = flow(tuple(v+h*k/2 for v,k in zip(y,b)), *args)
    d = flow(tuple(v+h*k for v,k in zip(y,c)), *args)
    return tuple(v+h/6*(i+2*j+2*k+l) for v,i,j,k,l in zip(y,a,b,c,d))


def integrate(p, eta, e, w, kick, n):
    M, y = initial(e,kick)
    args = (M,eta,e,w)
    a0 = flow(y,*args)[1]
    mass_err = work_err = gap = peak = 0.
    dec = sec = rmin = float('inf')
    saved = {}
    status = 'finished'
    for i in range(n*p['end']+1):
        if i:
            y = step(y,1/n,args)
        r,v,phi,u,work = y
        S,P = matter(r,phi,u,eta,e,w)
        m = r*r*S
        A, B = math.sqrt(1+v*v), math.sqrt(1+v*v-2*M/r)
        if not all(map(math.isfinite,y)) or not r>2*M or not A>r*S:
            raise ArithmeticError('invalid state')
        mass_err = max(mass_err,mass_residual(r,A,m,M))
        work_err = max(work_err,abs(m+work-0.5))
        gap = max(gap,abs(A-B-r*S))
        dec,sec = min(dec,S-abs(P)),min(sec,S+2*P,S+P)
        peak,rmin = max(peak,abs(r-1)),min(rmin,r)
        if i%n == 0 and i//n in p['samples']:
            saved[str(i//n)] = [r,v]
        if min(dec,sec)<0 or peak>=0.05:
            status = 'stress_exit' if min(dec,sec)<0 else 'radius_exit'
            break
    return dict(n=n, mass=M, acceleration0=a0, status=status, time=i/n,
                min_R=rmin, max_abs_displacement=peak, min_DEC=dec, min_SEC=sec,
                mass_error=mass_err, work_error=work_err, junction_error=gap,
                samples=saved, final_state=list(y))


def trajectory(p, eta, e, w, kick):
    grids = [integrate(p,eta,e,w,kick,n) for n in p['steps_per_unit']]
    coarse, middle, fine = grids
    def distance(a,b):
        x,z = a['samples'],b['samples']
        return max(abs(v-w) for t in x.keys() & z.keys() for v,w in zip(x[t],z[t]))
    delta = distance(middle,fine)
    times = [g['time'] for g in grids]
    ok = (len({g['status'] for g in grids})==1 and max(times)-min(times)<0.05
          and delta<1e-5 and max(fine[k] for k in ('mass_error','work_error','junction_error'))<1e-7)
    return dict(kick=kick,resolved=ok,grid_deltas=[distance(coarse,middle),delta],
                status=fine['status'] if ok else 'unresolved', grids=grids)


def classify(p, eta, e, tag):
    w = 1. if tag=='1' else 0.5*math.sqrt(2.5*(eta-0.55))
    cases = [trajectory(p,eta,e,w,k) for k in p['seeds']]
    ref = cases[0]
    starts = ref['resolved'] and all(abs(g['acceleration0'])<1e-12 and
              '1' in g['samples'] and g['samples']['1'][0]<1-1e-9 for g in ref['grids'])
    returns = ref['status']=='finished' and all(abs(g['final_state'][0]-1)<1e-5 and
              abs(g['final_state'][1])<1e-5 for g in ref['grids'])
    return dict(eta=eta,e=e,frequency=tag,omega=w,starts=starts,returns=returns,
                bounded_triple=starts and all(c['status']=='finished' for c in cases),cases=cases)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, required=True)
    opt = parser.parse_args()
    raw = Path(__file__).with_name('protocol.json').read_bytes()
    p = json.loads(raw)
    controls = [trajectory(p,0.6,0.,1.,0.)]
    controls.extend(trajectory(p,eta,0.,1.,k) for eta in (0.6,0.25) for k in p['seeds'][1:])
    a,b,c,d,e = controls
    checks = dict(static=a['status']=='finished' and a['grids'][-1]['max_abs_displacement']<1e-12,
                  bounded=b['status']==c['status']=='finished',
                  departing=d['status']==e['status']=='radius_exit',
                  kick_energy=b['grids'][-1]['mass']==c['grids'][-1]['mass']>0.375,
                  reject_excess=mass_residual(1,1,0.5,a['grids'][0]['mass']+0.001)>1e-7)
    rows = [classify(p,s,f,t) for s in p['eta'] for f in p['e'] for t in p['frequencies']]
    record = dict(campaign=p['campaign'],python=platform.python_version(),
                  protocol_sha256=hashlib.sha256(raw).hexdigest(),
                  checks=checks, controls=controls, models=rows, physical_ftl_demonstrated=False,
                  measurements=0, nonspherical_modes=False)
    with opt.output.open('x') as out:
        print(json.dumps(record,allow_nan=False,separators=(',',':')).replace('{"n":', '\n{"n":'),file=out)
    if not all(checks.values()):
        raise ArithmeticError('control failure')


if __name__ == '__main__':
    main()
