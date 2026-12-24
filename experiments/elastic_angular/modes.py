"""Static even-parity (l >= 2) deformations of a relativistic elastic shell and its metric.

G = c = 1, relaxed density 1. Regge-Wheeler gauge:
  g_tt = -e^nu (1 + H0 Y), g_rr = e^lam (1 + H2 Y), angular part r^2 (1 + K Y),
  displacement xi^r = w Y, xi^theta = v dY/dtheta (contravariant).
The state is (w, v, dpr, S, H0, dH0/dr) with Eulerian radial pressure dpr and T^r_theta = S dY/dtheta.
A nontrivial solution that is regular in the cavity, decays outside and leaves both faces
free is a mode of zero frequency. Backgrounds come from experiments/elastic/static.py.
"""
import math
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'elastic'))
import static  # noqa: E402

PI = math.pi


def background(X, state, nu, c0):
    """Background quantities; a prime is d/dr."""
    r, m, er = state
    stiff, mu = static.moduli(nu, c0)
    et = np.log(r/X)
    n, rho, pr, pt = static.matter(er, et, nu, c0)
    slope, dm, der = static.derivative(X, state, nu, c0)
    f = 1-2*m/r
    x1 = 1/slope
    er1 = der*x1
    m1 = dm*x1
    nu1 = 2*(m+4*PI*r**3*pr)/(r*r*f)
    lam1 = 2*(m1/r-m/r**2)/f
    pr1 = -(rho+pr)*nu1/2+2*(pt-pr)/r
    top, bottom = 2*(m+4*PI*r**3*pr), r*r-2*m*r
    nu2 = (2*(m1+12*PI*r*r*pr+4*PI*r**3*pr1)-top*(2*r-2*m-2*r*m1)/bottom)/bottom
    return dict(X=X, r=r, er=er, et=et, n=n, rho=rho, pr=pr, pt=pt, slope=slope, x1=x1, er1=er1,
                nu1=nu1, nu2=nu2, lam1=lam1, pr1=pr1, el=1/f, stiff=stiff, mu=mu, c0=c0)


def constraints(b, y, L):
    """Algebraic part: H2, K and dK/dr, elastic strains, stresses and density."""
    w, v, dpr, S, H0, H1 = y
    r, el, n, mu = b['r'], b['el'], b['n'], b['mu']
    tau = -2*mu*n*v
    H2 = -H0-16*PI*r*r*tau
    Z = b['nu1']*(H2-H0)/2+(H0+H2)/r-16*PI*el*S
    K1 = Z-H1
    K = (r*r*K1*b['nu1']+2*r*(Z-H2*b['nu1'])-L*H0*el-2*H2-16*PI*r*r*el*dpr)/((L-2)*el)
    T = K+2*w*b['x1']/b['X']-L*v
    rest = n*(b['stiff']-2*mu/3)
    e = -(dpr+T*(b['pr']+rest))/(b['pr']+n*b['c0'])
    s = e+T
    dpt = -(b['pt']*s+n*(b['stiff']*s+2*mu*(T/2-s/3)))
    drho = -(b['rho']+b['pr'])*e-(b['rho']+b['pt'])*T
    return dict(tau=tau, H2=H2, K=K, K1=K1, e=e, dpt=dpt, drho=drho)


def slopes(b, y, L):
    """d/dr of the perturbation state."""
    w, v, dpr, S, H0, H1 = y
    r, el, n, mu, nu1, lam1 = b['r'], b['el'], b['n'], b['mu'], b['nu1'], b['lam1']
    c = constraints(b, y, L)
    d = b['er']-b['et']
    small = np.abs(d) < 1e-9
    safe = np.where(small, 1, d)
    D = np.where(small, 0.5+d/2, safe/(1-np.exp(-2*safe)))
    w1 = c['e']-c['H2']/2-w*(lam1/2-b['er1'])
    v1 = (-S*el*np.exp(-2*b['et'])/(2*mu*n*D)-b['x1']**2*w)/b['X']**2
    s1 = b['er1']+2*(1/r-b['x1']/b['X'])
    H21 = -H1-16*PI*(2*r*c['tau']-r*r*2*mu*n*(v1-s1*v))
    dpr1 = L*S*el/r**2-(nu1*(dpr+c['drho'])+(b['pr']+b['rho'])*H1)/2 \
        - (b['pr']-b['pt'])*c['K1']-2*(dpr-c['dpt'])/r
    S1 = -((2-L)*c['tau']+H0*(b['pt']+b['rho'])+c['H2']*(b['pt']-b['pr'])+S*(lam1+nu1))/2 \
        - c['dpt']-2*S/r
    H11 = -c['K1']*nu1+c['H2']*(nu1**2-lam1*nu1+2*b['nu2'])/2+H1*(lam1/2-nu1)+H21*nu1/2 \
        + 2*(c['H2']*nu1-H1)/r+L*H0*el/r**2+8*PI*el*(c['drho']+dpr+2*c['dpt'])
    return np.array([w1, v1, dpr1, S1, H1, H11])


def outside(r, m, l):
    """d ln H0/dr of the decaying static vacuum solution at areal radius r."""
    z = 2*m/r
    total, change, term = 1.0, 0.0, np.ones_like(z)
    for k in range(4000):
        term = term*(l-1+k)*(l+1+k)/((2*l+2+k)*(k+1))*z
        total, change = total+term, change+(k+1)*term
        if np.max(np.abs(term)*(k+1)) < 1e-15:
            break
    else:
        raise ArithmeticError('exterior series did not converge')
    # H0 = z^(l+1)/(1-z) F(l-1, l+1; 2l+2; z)
    return -(l+1+z/(1-z)+change/total)/r


def edge_jump(b, w, H2_change=0.0):
    """H0' in the vacuum minus H0' in the matter at a displaced free face."""
    return b['nu1']*H2_change/2+8*PI*b['el']*w*(b['rho']+2*b['pt'])


def integrate(strain, B, ratio, nu, l, c0=1.0, steps=40, path=False):
    """Three regular solutions through the wall, for arrays strain and B."""
    strain, B = np.atleast_1d(np.asarray(strain, float)), np.atleast_1d(np.asarray(B, float))
    A, L = ratio*B, l*(l+1)
    h = (B-A)/steps
    base = np.array([A*np.exp(strain), np.zeros_like(A), static.free_face(strain, nu)])
    b = background(A, base, nu, c0)
    r, one, zero = b['r'], np.ones_like(A), np.zeros_like(A)
    w = np.stack([zero, r, zero])
    v = np.stack([zero, zero, one])
    H0 = np.stack([one, zero, zero])
    # Free inner face with nu' = 0, so only the displaced edge changes the slope.
    y = np.array([w, v, -w*b['pr1'], w*b['pt'], H0, l*H0/r-edge_jump(b, w)])

    def rate(X, base, y):
        b = background(X, base, nu, c0)
        return static.derivative(X, base, nu, c0), slopes(b, y, L)*b['slope']

    saved = [(A, base, y)]
    for i in range(steps):
        X = A+i*h
        p1, q1 = rate(X, base, y)
        p2, q2 = rate(X+h/2, base+h/2*p1, y+h/2*q1)
        p3, q3 = rate(X+h/2, base+h/2*p2, y+h/2*q2)
        p4, q4 = rate(X+h, base+h*p3, y+h*q3)
        base, y = base+h/6*(p1+2*p2+2*p3+p4), y+h/6*(q1+2*q2+2*q3+q4)
        if path:
            saved.append((X+h, base, y))
    return saved if path else (B, base, y)


def mismatch(strain, B, ratio, nu, l, c0=1.0, steps=40, free=True):
    """Scaled 3x3 determinant of the outer conditions. Zero means a static mode.

    free=False replaces the free outer face by a clamped one (a deliberately wrong condition).
    """
    X, base, y = integrate(strain, B, ratio, nu, l, c0, steps)
    b = background(X, base, nu, c0)
    c = constraints(b, y, l*(l+1))
    w, v, dpr, S, H0, H1 = y
    r, m = base[0], base[1]
    beyond = H1+edge_jump(b, w, -H0-c['H2'])
    rows = [(dpr+w*b['pr1'])/c0, (S-b['pt']*w)/(c0*r), r*(beyond-outside(r, m, l)*H0)]
    if not free:
        rows[:2] = [w/r, v]
    matrix = np.moveaxis(np.array(rows), 2, 0)
    size = np.linalg.norm(matrix, axis=2, keepdims=True)
    return np.linalg.det(matrix/size)


def sizes_for(strain, ratio, nu, c0=1.0, steps=80):
    """Smallest relaxed size B in equilibrium for each inner strain."""
    strain = np.asarray(strain, float)
    grid = np.geomspace(0.001, 4, 130)*math.sqrt(c0)
    F = static.shoot(strain[:, None], ratio, grid[None, :], nu, c0, 10)[0]
    change = np.isfinite(F[:, :-1]*F[:, 1:]) & (F[:, :-1]*F[:, 1:] < 0)
    if not (change.any(axis=1) & (F[:, 0] > 0)).all():  # positive outer pressure for tiny gravity
        raise ArithmeticError('no equilibrium for some strain')
    rows, i = np.arange(len(strain)), np.argmax(change, axis=1)
    f0, f1 = F[rows, i], F[rows, i+1]
    old, new = grid[i], grid[i]-f0*(grid[i+1]-grid[i])/(f1-f0)
    low, high = 0.98*grid[i], 1.02*grid[i+1]
    before = static.shoot(strain, ratio, old, nu, c0, steps)[0]
    for _ in range(30):                                  # secant on the requested grid
        now = static.shoot(strain, ratio, new, nu, c0, steps)[0]
        done = (np.abs(now) < 1e-15*c0) | (new == old) | (now == before)
        step = np.where(done, 0, now*(new-old)/np.where(done, 1, now-before))
        old, before, new = new, now, np.where(done, new, new-step)
        if np.max(np.abs(step/new)) < 1e-13:
            break
    else:
        raise ArithmeticError('equilibrium did not converge')
    if np.any(new < low) or np.any(new > high):
        raise ArithmeticError('equilibrium left its bracket')
    return new


def compactness(strain, B, ratio, nu, c0=1.0, steps=80):
    r, m, _ = static.shoot(strain, ratio, B, nu, c0, steps)[1]
    return 2*m/(r+ratio*B*np.exp(strain))


def path_to(targets, ratio, nu, c0=1.0, steps=80, strains=None):
    """Equilibria on the first (radially stable) branch at the requested compactness values."""
    strains = np.linspace(-0.001, -0.45, 200) if strains is None else strains
    B = sizes_for(strains, ratio, nu, c0, steps)
    C = compactness(strains, B, ratio, nu, c0, steps)
    end = int(np.argmax(np.diff(B) <= 0)) if np.any(np.diff(B) <= 0) else len(B)-1
    if C[end] < np.max(targets) or C[0] > np.min(targets) or np.any(np.diff(C[:end+1]) <= 0):
        raise ArithmeticError('requested compactness is not on the first stable branch')
    e = np.interp(targets, C[:end+1], strains[:end+1])
    size = sizes_for(e, ratio, nu, c0, steps)
    return e, size, compactness(e, size, ratio, nu, c0, steps)
