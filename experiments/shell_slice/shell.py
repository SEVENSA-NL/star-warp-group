"""Spherical contraction only. Rational endpoints and outward square roots."""
from math import isqrt
from common import F, floor_at, run


def root_bounds(q, scale):
    n = isqrt(q.numerator * scale**2 // q.denominator)
    lo = F(n, scale)
    hi = lo if lo*lo == q else F(n+1, scale)
    if not 0 <= lo <= hi or not lo**2 <= q <= hi**2:
        raise ArithmeticError('root bound failure')
    return lo, hi


def quotient(a, b):
    if b[0] <= 0:
        raise ArithmeticError('invalid denominator interval')
    corners = [u/v for u in a for v in b]
    return min(corners), max(corners)


def bounds(x, v, y, scale):
    if not (0 < x[0] <= x[1] < 1 and v[0] <= v[1] <= 0 and y[0] <= y[1]):
        raise ValueError('outside declared domain')
    w0, w1 = 1+v[1]**2, 1+v[0]**2
    a = root_bounds(w0, scale)[0], root_bounds(w1, scale)[1]
    b = root_bounds(w0-x[1], scale)[0], root_bounds(w1-x[0], scale)[1]
    d0, d1 = a[0]-b[1], a[1]-b[0]
    u = quotient((x[0]/2+y[0], x[1]/2+y[1]), b)
    h = quotient(y, a)
    t0, t1 = u[0]-h[1], u[1]-h[0]
    return {'A': a, 'B': b, 'd': (d0,d1), 't': (t0,t1),
            'S': (2*d0, 2*d1), 'P': (t0-d1, t1-d0),
            'S+P': (d0+t0,d1+t1), 'S+2P': (2*t0,2*t1),
            'S-P': (3*d0-t1,3*d1-t0)}


def calculate(p):
    def point(y):
        z = bounds([F(3,4)]*2, [F(0)]*2, [y]*2, p['scale'])
        if any(lo != hi for lo,hi in z.values()):
            raise ArithmeticError('point must be exact')
        return {k: a[0] for k,a in z.items()}
    box = bounds(*[list(map(F,p[k])) for k in ('x','v','y')], p['scale'])
    static = point(F(0))
    controls = {'static': static['S']==1 and static['P']==F(1,4),
                'sec_boundary': point(F(-3,4))['S+2P']==0,
                'dec_upper_boundary': point(F(3,4))['S-P']==0,
                'sec_fail_outside': point(F(-19,25))['S+2P']<0,
                'dec_fail_outside': point(F(19,25))['S-P']<0}
    tests = {k: box[k][0] >= F(value) for k,value in p['targets'].items()}
    dec = {k: box[k][0] > F(p['strict_dec_margin']) for k in ('S','S+P','S-P')}
    return {'controls': controls, 'static': static, 'intervals_exact': box,
            'lower_bounds_down_9dp': {k:floor_at(v[0]) for k,v in box.items()},
            'published_bounds_certified': tests, 'strict_dec_margin_certified': dec,
            'decision': 'certified_on_box' if all([*tests.values(),*dec.values()]) else 'inconclusive',
            'nonspherical_pulses_tested': False}


if __name__ == '__main__':
    run('shell', calculate)
