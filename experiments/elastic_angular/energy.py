"""Independent weak-gravity check: Newtonian second variation of the total energy.

Ritz calculation for a prestressed hyperelastic shell with finite strain and self-gravity.
It shares only the spherical background with modes.py, none of the perturbation equations.
"""
import math
from pathlib import Path
import sys

import numpy as np
from numpy.polynomial import legendre
from scipy.linalg import eigh

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'elastic'))
import static  # noqa: E402


def lowest(strain, B, ratio, nu, l, c0, order=7, cells=200):
    """Lowest eigenvalue of the energy per unit kinetic norm, divided by c0. Negative: unstable."""
    _, states = static.shoot(strain, ratio, B, nu, c0, cells, path=True)
    r, m, er = states.reshape(cells+1, 3).T
    X = np.linspace(ratio*B, B, cells+1)
    et = np.log(r/X)
    stiff, mu = static.moduli(nu, c0)
    n, rho, _, _ = static.matter(er, et, nu, c0)
    slope = static.derivative(X, np.array([r, m, er]), nu, c0)[0]
    weight = np.ones(cells+1)
    weight[1:-1:2], weight[2:-1:2] = 4, 2
    weight *= (X[1]-X[0])/3*slope                      # Simpson in X, written as dr
    a, b = r[0], r[-1]
    x = (2*r-a-b)/(b-a)
    P = np.array([legendre.legval(x, np.eye(order+1)[i]) for i in range(order+1)])
    dP = np.array([legendre.legval(x, legendre.legder(np.eye(order+1)[i])) if i else 0*x
                   for i in range(order+1)])*2/(b-a)
    O, L = 0*P, l*(l+1)
    U, dU, V, dV = np.vstack([P, O]), np.vstack([dP, O]), np.vstack([O, P]), np.vstack([O, dP])
    T, shear = (2*U-L*V)/r, (U-V)/r

    def q(f, k, g=None):
        return (f*(k*weight*r*r)) @ (f if g is None else g).T

    s = er+2*et
    wr, wt = stiff*s+2*mu*(er-s/3), stiff*s+2*mu*(et-s/3)
    br, bt = np.exp(2*er), np.exp(2*et)
    gap = np.where(np.abs(br-bt) < 1e-12, 1e-12, br-bt)
    whole = dU+T
    # first-order strains squared: K s^2 + 2 mu |dev|^2, with |hoop|^2 = T^2/2 + L(L-2)V^2/(2r^2)
    E = q(whole, n*(stiff-2*mu/3))+2*mu*(q(dU, n)+q(T, n)/2+L*(L-2)/2*q(V/r, n))
    # second-order strains times 2, weighted by the first derivatives of W
    mix = shear*bt+dV*br
    E += q(dU, -n*wr)+L*q(shear, n*wr*bt/br)+L*q(dV, n*wt*br/bt)+L*q(mix, n*(wr/br-wt/bt)/gap)
    E -= q(T, n*wt)/2+L*(L-2)/2*q(V/r, n*wt)
    # gravity: tidal field of the background plus the self-field of the displaced matter
    g = m/r**2
    E += q(U, rho*(4*math.pi*rho-2*g/r))+L*q(V, rho*g/r)
    density = -(rho*whole+np.gradient(rho, r, edge_order=2)*U)*r*r*weight
    density[:, 0] -= rho[0]*U[:, 0]*a*a
    density[:, -1] += rho[-1]*U[:, -1]*b*b
    low, high = np.minimum.outer(r, r), np.maximum.outer(r, r)
    E -= 4*math.pi/(2*l+1)*density @ ((low/high)**l/high) @ density.T
    norm = q(U, rho)+L*q(V, rho)
    return float(eigh((E+E.T)/2, norm, eigvals_only=True)[0]*b*b/c0)
