"""Angular modes of a self-gravitating thin shell in the Newtonian limit.

Exploratory algebra for MAT-03. No time integration and no registered campaign.
Units: shell radius R = 1 and surface gravity GM/R^2 = 1, so squared rates are in GM/R^3.
Displacement: radial W*Y and tangential V*grad(Y), with v = V*sqrt(l(l+1)).
"""
import json
import math

COMPRESSION = 0.25  # equilibrium P/S = GM/(4R): self-gravity balanced by surface pressure


def stiffness(l, gamma, shear=0.0, bending=0.0, poisson=0.3):
    """Symmetric K with d2(W,v)/dt2 = -K(W,v); returns K_ww, K_wv, K_vv.

    S is rest-mass density and gamma is dlnP/dlnS. shear is (surface shear modulus)/S and bending is D/(S R^2), both over GM/R.
    """
    L = l*(l+1)
    c2 = gamma*COMPRESSION
    ww = -(L-2)/4 + 4*(c2-0.25) - 1 + L/(2*l+1) + bending*(L-2)*(L-1-poisson)
    wv = -(2*c2 - (l+1)/(2*l+1))*math.sqrt(L)
    vv = c2*L - L/(2*l+1) + shear*(L-2)
    return ww, wv, vv


def eigenvalues(l, gamma, shear=0.0, bending=0.0, poisson=0.3):
    a, b, c = stiffness(l, gamma, shear, bending, poisson)
    mean, half = (a+c)/2, math.hypot((a-c)/2, b)
    return mean-half, mean+half


def growth_rate(l, gamma):
    """Exponential growth rate of a fluid shell in units sqrt(GM/R^3)."""
    return math.sqrt(max(0.0, -eigenvalues(l, gamma)[0]))


def solid(e, thickness, poisson=0.3):
    """Tangent moduli in the compressed wall: isotropic plate with e = (E/rho)/(GM/R) and thickness h/R as (gamma, shear, bending)."""
    return (e/(2*(1-poisson))/COMPRESSION, e/(2*(1+poisson)), e*thickness**2/(12*(1-poisson**2)))


def solid_is_stable(e, thickness, poisson=0.3):
    gamma, shear, bending = solid(e, thickness, poisson)
    # Buckling sets in near l ~ (12(1-nu^2))^(1/4) * sqrt(R/h); scan well past it.
    highest = 10 + math.ceil(8/math.sqrt(thickness))
    return gamma > 1.5 and all(eigenvalues(l, gamma, shear, bending, poisson)[0] > 0 for l in range(2, highest+1))


def required_stiffness(thickness, poisson=0.3):
    """Smallest e for which every sampled mode l >= 2 is stable."""
    low, high = 1e-3, 1e3/thickness
    for _ in range(80):
        middle = math.sqrt(low*high)
        if solid_is_stable(middle, thickness, poisson):
            high = middle
        else:
            low = middle
    return high


def classical_buckling(thickness, poisson=0.3):
    """Zoelly's thin-shell buckling estimate, which has no gravity perturbation."""
    return math.sqrt(3*(1-poisson**2))*COMPRESSION/thickness


def stiffness_without_gravity_perturbation(l, gamma, shear=0.0, bending=0.0, poisson=0.3):
    """Same wall held by a uniform external pressure that follows the surface (Zoelly's problem)."""
    L, c2 = l*(l+1), gamma*COMPRESSION
    return (-(L-2)/4 + 4*c2 + bending*(L-2)*(L-1-poisson), -2*c2*math.sqrt(L), c2*L + shear*(L-2))


def causal_modulus(poisson=0.3):
    """E/(rho c^2) at which longitudinal sound in the bulk solid reaches c."""
    return (1+poisson)*(1-2*poisson)/(1-poisson)


def thinnest_causal_solid(compactness, poisson=0.3):
    """Formal extrapolation: smallest h/R whose required E/(rho c^2) stays causal at GM/(R c^2) = compactness."""
    low, high = 1e-4, 1.0
    for _ in range(60):
        middle = math.sqrt(low*high)
        if required_stiffness(middle, poisson)*compactness <= causal_modulus(poisson):
            high = middle
        else:
            low = middle
    return high


def report():
    ells, gammas = [2, 3, 4, 6, 10, 30, 100], [1.5, 2.0, 2.4, 3.0, 3.2, 4.0]
    thicknesses = [0.2, 0.1, 0.03, 0.01, 0.001]
    return {
        'scope': 'Newtonian thin shell, linear modes, algebra only, no registered campaign',
        'fluid_growth_rate': {str(g): {str(l): growth_rate(l, g) for l in ells} for g in gammas},
        'solid': [{'thickness': h, 'required_E_over_rho': required_stiffness(h),
                   'classical': classical_buckling(h),
                   'formal_causal_compactness_limit': causal_modulus()/required_stiffness(h)} for h in thicknesses],
        'thinnest_causal_solid_at_compactness_0.375': thinnest_causal_solid(0.375),
        'physical_ftl_demonstrated': False,
    }


if __name__ == '__main__':
    print(json.dumps(report(), indent=2))
