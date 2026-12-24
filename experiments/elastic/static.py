"""Static relativistic elastic shells around an empty cavity.

Exploratory equilibrium study. G = c = 1 and the relaxed density is 1. The relaxed body is a
flat shell A <= X <= B, and r(X) is the areal radius of each layer in equilibrium.
Material: energy per particle W = 1 + K s^2/2 + mu |dev e|^2 in logarithmic strains e.
c0 = K + 4 mu/3 is the squared longitudinal speed of the relaxed solid. For c0 <= 1 the
principal longitudinal speeds stay causal; characteristic_speeds() checks other directions.
Needs NumPy. Relaxed sizes are scanned up to B = 4, enough for A/B up to about 0.995.
"""
import json
import math

import numpy as np

TARGET = 0.375  # GM/(R c^2) of the earlier thin-shell studies, applied here at the mean face radius


def moduli(nu, c0=1.0):
    mu = c0*(1-2*nu)/(2*(1-nu))
    return c0-4*mu/3, mu


def matter(er, et, nu, c0=1.0):
    """Particle density, energy density, radial and tangential pressure."""
    K, mu = moduli(nu, c0)
    s = er+2*et
    n = np.exp(-s)
    W = 1+K*s*s/2+mu*(er*er+2*et*et-s*s/3)
    return n, n*W, -n*(K*s+2*mu*(er-s/3)), -n*(K*s+2*mu*(et-s/3))


def free_face(et, nu):
    """Radial strain at which the radial pressure vanishes."""
    return -2*nu/(1-nu)*et


def derivative(X, state, nu, c0):
    r, m, er = state
    K, mu = moduli(nu, c0)
    n, rho, pr, pt = matter(er, np.log(r/X), nu, c0)
    f = 1-2*m/r
    slope = np.sqrt(np.maximum(f, 1e-12))*np.exp(er)
    force = -(rho+pr)*(m+4*np.pi*r**3*pr)/(r*r*f)+2*(pt-pr)/r
    by_radial, by_tangential = -pr-n*c0, -2*pr-2*n*(K-2*mu/3)
    return np.array([slope, 4*np.pi*r*r*rho*slope,
                     (force*slope-by_tangential*(slope/r-1/X))/by_radial])


def shoot(strain, ratio, B, nu, c0=1.0, steps=80, path=False):
    """Integrate from the inner face. Returns outer radial pressure and state(s)."""
    strain, B = np.broadcast_arrays(np.asarray(strain, float), np.asarray(B, float))
    A = ratio*B
    h = (B-A)/steps
    y = np.array([A*np.exp(strain), np.zeros_like(A), free_face(strain, nu)])
    states = [y]
    with np.errstate(all='ignore'):
        for i in range(steps):
            X = A+i*h
            k1 = derivative(X, y, nu, c0)
            k2 = derivative(X+h/2, y+h/2*k1, nu, c0)
            k3 = derivative(X+h/2, y+h/2*k2, nu, c0)
            k4 = derivative(X+h, y+h*k3, nu, c0)
            y = y+h/6*(k1+2*k2+2*k3+k4)
            if path:
                states.append(y)
        pressure = matter(y[2], np.log(y[0]/B), nu, c0)[2]
    return pressure, np.array(states) if path else y


def sequence(ratio, nu, c0=1.0, strains=None, steps=80):
    """Equilibria for fixed A/B: relaxed size B for each inner strain, and compactness."""
    strains = np.linspace(-0.004, -0.7, 175) if strains is None else strains
    sizes = np.geomspace(0.01, 4, 100)
    grid = shoot(strains[:, None], ratio, sizes[None, :], nu, c0, steps)[0]
    change = np.isfinite(grid[:, :-1]*grid[:, 1:]) & (grid[:, :-1]*grid[:, 1:] < 0)
    first = np.argmax(change, axis=1)
    rows = np.arange(len(strains))
    low, high = sizes[first], sizes[first+1]
    sign = np.sign(grid[rows, first])
    for _ in range(45):
        middle = (low+high)/2
        same = np.sign(shoot(strains, ratio, middle, nu, c0, steps)[0]) == sign
        low, high = np.where(same, middle, low), np.where(same, high, middle)
    B = (low+high)/2
    pressure, (r, m, _) = shoot(strains, ratio, B, nu, c0, steps)
    valid = change.any(axis=1) & (np.abs(pressure) < 1e-6)
    inner = ratio*B*np.exp(strains)
    return dict(strain=strains, B=np.where(valid, B, np.nan), compactness=2*m/(r+inner),
                outer_compactness=m/r, thickness=2*(r-inner)/(r+inner))


def fold(seq):
    """Index of the first maximum of B(strain) from weak gravity.

    For a fixed body, F(strain, B)=0 selects equilibria. dB/dstrain=0 there means dF/dstrain=0,
    a static radial mode, so radial stability inherited from weak gravity ends at this point.
    """
    B = seq['B']
    if not np.isfinite(B[0]):
        raise ValueError('sequence does not start in weak gravity')
    for i in range(len(B)-1):
        if not np.isfinite(B[i+1]):
            raise ValueError('sequence lost before the fold')
        if B[i+1] <= B[i]:
            return i
    raise ValueError('no fold in range')


def at_fold(seq, key):
    """Value of a sequence quantity at the interpolated maximum of B."""
    i = fold(seq)
    B, q = seq['B'][i-1:i+2], seq[key][i-1:i+2]
    x = (B[0]-B[2])/(2*(B[0]-2*B[1]+B[2]))
    return float(q[1]+x*(q[2]-q[0])/2+x*x*(q[0]-2*q[1]+q[2])/2)


def characteristic_speeds(er, et, nu, c0=1.0, directions=91):
    """Smallest and largest squared wave speed over all directions and polarizations.

    Small waves on a strained hyperelastic solid with inertia rho + p_j for polarization j.
    The two hoop directions are equal, so directions in the radial-hoop plane suffice.
    """
    K, mu = moduli(nu, c0)
    n, rho, pr, pt = matter(er, et, nu, c0)
    ar, at = np.exp(-2*er), np.exp(-2*et)
    radial = at*(pt-pr)/(at-ar)  # propagation radial, polarization hoop
    hoop = ar*(pt-pr)/(at-ar)    # propagation hoop, polarization radial
    low, high = np.inf, -np.inf
    for angle in np.linspace(0, np.pi/2, directions):
        c2, s2 = np.cos(angle)**2, np.sin(angle)**2
        a = ((n*c0+pr)*c2+hoop*s2)/(rho+pr)
        b = ((n*c0+pt)*s2+radial*c2)/(rho+pt)
        cross2 = (n*(K-2*mu/3)+radial+pr)**2*c2*s2/((rho+pr)*(rho+pt))
        middle, half = (a+b)/2, np.sqrt((a-b)**2/4+cross2)
        out_of_plane = (radial*c2+n*mu*s2)/(rho+pt)
        low = min(low, np.min(middle-half), np.min(out_of_plane))
        high = max(high, np.max(middle+half), np.max(out_of_plane))
    return float(low), float(high)


def profile(strain, ratio, B, nu, c0=1.0, steps=400):
    """Local checks through the wall: strain, energy condition and characteristic speeds."""
    pressure, states = shoot(strain, ratio, B, nu, c0, steps, path=True)
    r, m, er = states.T
    X = np.linspace(ratio*B, B, steps+1)
    et = np.log(r/X)
    n, rho, pr, pt = matter(er, et, nu, c0)
    ar, at = np.exp(-2*er), np.exp(-2*et)
    shear = np.maximum(at*(pt-pr)/((rho+pt)*(at-ar)), ar*(pt-pr)/((rho+pr)*(at-ar)))
    slowest, fastest = characteristic_speeds(er, et, nu, c0)
    mean = (r[0]+r[-1])/2
    return dict(compactness=m[-1]/mean, outer_compactness=m[-1]/r[-1], thickness=(r[-1]-r[0])/mean,
                hoop_strain_inner=et[0], hoop_strain_outer=et[-1],
                largest_pressure_over_density=np.max(np.abs([pr/rho, pt/rho])),
                largest_principal_shear_speed2=np.max(shear), smallest_speed2=slowest, largest_speed2=fastest,
                cavity_clock_rate=clock_rate(r, m, er, et, nu, c0), outer_radial_pressure=abs(float(pressure)))


def clock_rate(r, m, er, et, nu, c0=1.0):
    """Rate of a cavity clock relative to a distant one."""
    _, _, pr, _ = matter(er, et, nu, c0)
    pull = (m+4*np.pi*r**3*pr)/(r*(r-2*m))
    rise = np.sum((pull[1:]+pull[:-1])/2*np.diff(r))
    return float(np.sqrt(1-2*m[-1]/r[-1])*np.exp(-rise))


def at_compactness(seq, target=TARGET):
    """Strain and B where the stable branch reaches the target, or None."""
    end = fold(seq)
    c = seq['compactness'][:end+1]
    if c[-1] < target:
        return None
    i = int(np.argmax(c >= target))
    w = (target-c[i-1])/(c[i]-c[i-1])
    return tuple(float(seq[k][i-1]+w*(seq[k][i]-seq[k][i-1])) for k in ('strain', 'B'))


def refine(strain, B, ratio, nu, c0=1.0, steps=400):
    """Newton solve of the outer condition for B at fixed strain."""
    for _ in range(12):
        F, up, down = (float(shoot(strain, ratio, B*x, nu, c0, steps)[0]) for x in (1, 1+1e-6, 1-1e-6))
        B -= F*2e-6*B/(up-down)
    return B


def report():
    target = []
    for nu in (0.0, 0.15, 0.3, 0.4):
        for ratio in (0.95, 0.9, 0.8):
            seq = sequence(ratio, nu)
            row = dict(poisson=nu, relaxed_ratio=ratio, fold_compactness=at_fold(seq, 'compactness'),
                       fold_outer_compactness=at_fold(seq, 'outer_compactness'),
                       fold_thickness=at_fold(seq, 'thickness'),
                       fold_compactness_at_relaxed_speed2_0p8=at_fold(sequence(ratio, nu, 0.8), 'compactness'))
            found = at_compactness(seq)
            if found:
                B = refine(found[0], found[1], ratio, nu)
                row['at_target'] = {k: float(v) for k, v in profile(found[0], ratio, B, nu).items()}
            target.append(row)
    return dict(scope='static spherical equilibria and radial fold, exploratory, no angular modes',
                target_compactness=TARGET, walls=target, physical_ftl_demonstrated=False)


if __name__ == '__main__':
    print(json.dumps(report(), indent=2, allow_nan=False))
