#!/usr/bin/env python3
"""Bounded Schwarzschild response audit; no scattering ODE is executed.

Exact results concern integrals of the declared linear interpolant of stored
binary64 samples, and the passive finite-channel high-frequency upper bound.
They do not certify the underlying Regge-Wheeler response or its infinite sum.
Original contribution, MIT. Input data remain attributed to their own source.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import platform
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
import scipy
from scipy.integrate import simpson
from scipy.interpolate import PchipInterpolator
from scipy.special import zeta

EXPECTED_DATA_SHA256 = "cbe9e298e95742d0b2f847a6295c42c726cfe705c7896f5a070980bd87d94af8"
DYADIC_BITS = 128
SCALE = 1 << DYADIC_BITS
ROOT_NAMES = ("STOP", "STOP_RESEARCH", "STOP_SWG")


def stops(root):
    if os.environ.get("SWG_STOP") == "1" or any((root / n).exists() for n in ROOT_NAMES):
        raise RuntimeError("research STOP active")


def down(x):
    return Q((x.numerator * SCALE) // x.denominator, SCALE)


def up(x):
    return -down(-x)


def atan_bounds(inv, n=96):
    # Even alternating-series truncations are lower bounds for 0 < 1/inv < 1.
    if inv <= 1 or n <= 0 or n % 2:
        raise ValueError("positive inverse > 1 and positive even term count required")
    x = Q(1, inv)
    s = sum(((-1) ** j * x ** (2*j+1) / (2*j+1) for j in range(n)), Q(0))
    return s, s + x ** (2*n+1) / (2*n+1)


def pi_bounds():
    a, b = atan_bounds(5), atan_bounds(239)
    return 16*a[0]-4*b[1], 16*a[1]-4*b[0]


def interval_out(a, b):
    if a > b:
        raise ValueError("inverted exact interval")
    return {"lower_exact": str(a), "upper_exact": str(b),
            "lower_approx": float(a), "upper_approx": float(b),
            "width_upper_exact": str(up(b-a))}


def weight(k, ell):
    return (2*ell+1) * math.prod(ell*(ell+1)-j*(j+1) for j in range(2,k+1))


def page_coeff(ell):
    odd = math.prod(range(1, 2*ell+2, 2))
    r = Q(math.factorial(ell-2)*math.factorial(ell+2), math.factorial(2*ell)*odd)
    return float(4 * r*r * 2**(2*ell+2))


def approximate_parts(x, g, ell, k, method="simpson", thin=1):
    x, g = x[::thin], g[::thin]
    p = 2*k+2
    low = 0.0
    if ell <= 6:
        n = 2*ell+3-p
        low = page_coeff(ell)*(x[0]**n/n+2*math.pi*x[0]**(n+1)/(n+1))
    if method == "pchip":
        middle = float(PchipInterpolator(x, g*x**(-p)).integrate(x[0],x[-1]))
    elif ell <= 6:
        middle = float(simpson(g*x**(1-p),x=np.log(x)))
    else:
        middle = float(simpson(g*x**(-p),x=x))
    high = float(x[-1]**(1-p)/(p-1))
    return low, middle, high


def fitted_channel_tail(k, ells, integrals, fit0=34, degree=3):
    # Independently sum the fitted ansatz to infinity with Hurwitz zeta.
    # This eliminates the author's finite 400000 sum cut, NOT the fit error.
    lead = 27.0**(k+0.5)/(2*k+1)
    selected = ells >= fit0
    L = ells[selected]+0.5
    u = L**-2
    y = integrals[selected]*L**(2*k+1)/lead
    fit = np.polynomial.Polynomial.fit(u, y, degree).convert().coef
    # weight = 2 L prod_j(L^2-(j+1/2)^2).
    poly = np.array([1.0])
    for j in range(2,k+1):
        poly = np.polynomial.polynomial.polymul(poly,[-(j+0.5)**2,1.0])
    start = float(ells[-1]+1.5)
    tail = 0.0
    for m, a in enumerate(poly):
        for r, b in enumerate(fit):
            exponent = 2*k+2*r-2*m
            if exponent < 2:
                raise ValueError("nonconvergent fitted tail")
            tail += 2*lead*a*b*float(zeta(exponent,start))
    return tail, [float(v) for v in fit]


def exact_linear_integrals(x, g, powers):
    """Dyadic enclosures of exact integrals of piecewise-linear g(x) x^-p.

    Every stored float is interpreted as its exact binary rational. Segment
    integration is rational; outward rounding happens only after integration.
    No assertion is made about the unknown function between sample points.
    """
    xs = [Q.from_float(float(v)) for v in x]
    gs = [Q.from_float(float(v)) for v in g]
    out = {}
    for p in powers:
        lo = hi = Q(0)
        xp = [v**(1-p) for v in xs]
        xp2 = [xp[i]*xs[i] for i in range(len(xs))]
        for i in range(len(xs)-1):
            a,b = xs[i:i+2]
            slope = (gs[i+1]-gs[i])/(b-a)
            intercept = gs[i]-slope*a
            exact = slope*(xp2[i+1]-xp2[i])/(2-p) + intercept*(xp[i+1]-xp[i])/(1-p)
            if exact < 0:
                raise ValueError("negative integral of nonnegative interpolant")
            lo += down(exact)
            hi += up(exact)
        out[p] = (lo,hi)
    return out


def ratio_bounds(moments):
    if len(moments)!=3 or any(a<=0 or b<a for a,b in moments):
        raise ValueError("three ordered positive moment intervals required")
    return moments[1][0]**2/(moments[0][1]*moments[2][1]), moments[1][1]**2/(moments[0][0]*moments[2][0])


def arithmetic_threshold():
    mid = [Q("2.8431"),Q("20.022"),Q("131.44")]
    rounded = [(v-e,v+e) for v,e in zip(mid,[Q("0.00005"),Q("0.0005"),Q("0.005")])]
    lower,_ = ratio_bounds(rounded)
    low,high = Q(0),Q(1)
    for _ in range(64):
        e = (low+high)/2
        if lower*(1-e)**2 > (1+e)**2:
            low=e
        else:
            high=e
    e=Q(1,100)
    robust=lower*(1-e)**2/(1+e)**2
    control=[Q(2,5),Q(8,35),Q(16,105)]
    return {"rounded_table_ratio_lower_exact":str(lower),
            "critical_equal_relative_error_bracket":interval_out(low,high),
            "conditional_ratio_lower_at_one_percent":str(robust),
            "conditional_ratio_lower_at_one_percent_approx":float(robust),
            "one_percent_bound_actually_established":False,
            "uniform_sphere_control_ratio_exact":str(control[1]**2/(control[0]*control[2]))}


def run(data_path, stop_root):
    start=time.monotonic()
    stops(stop_root)
    blob=data_path.read_bytes()
    digest=hashlib.sha256(blob).hexdigest()
    if digest!=EXPECTED_DATA_SHA256:
        raise ValueError("input SHA256 mismatch")
    with np.load(data_path,allow_pickle=False) as z:
        required={f"{letter}{ell}" for letter in "xg" for ell in range(2,51)}
        if set(z.files)!=required:
            raise ValueError("unexpected NPZ members")
        grids={ell:(z[f"x{ell}"].copy(),z[f"g{ell}"].copy()) for ell in range(2,51)}
    violations=[]
    for ell,(x,g) in grids.items():
        if x.dtype!=np.float64 or g.dtype!=np.float64 or x.ndim!=1 or g.shape!=x.shape or len(x)<4:
            raise ValueError("invalid grid shape or dtype")
        if not (np.all(np.isfinite(x)) and np.all(np.isfinite(g)) and np.all(x>0) and np.all(np.diff(x)>0) and np.all(g>=0)):
            raise ValueError("invalid grid values")
        if np.any(g>1):
            violations.append({"ell":ell,"count_above_one":int(np.sum(g>1)),"maximum_excess":float(np.max(g)-1)})
    pi_lo,pi_hi=pi_bounds()
    result={"protocol_id":"R2-CERT-01","input_sha256":digest,
      "upstream_archive_commit":"93d4ad9a071281025037f6645ed99f527086312b",
      "later_live_commit_with_same_grid":"c89bcaec5df147a4a7a7d8a6098509847743295c",
      "units":"N_k/(M c^2 r_s^(2k)); x=GM omega/c^3",
      "scattering_runs":0,"grid_channels":49,
      "total_grid_samples":sum(len(x) for x,g in grids.values()),
      "grid_unitarity_excesses_unclipped":violations,
      "moments":{},"arithmetic_control":arithmetic_threshold(),
      "pi_certificate":interval_out(pi_lo,pi_hi),
      "surrogate_definition":"linear interpolation of exact stored binary64 Gamma values in linear x; exact rational integration of surrogate times x^(-2k-2)",
      "surrogate_is_underlying_response":False,
      "complete_integral_certificate":False,
      "physical_ftl_demonstrated":False,
      "high_frequency_bound_source":"https://arxiv.org/pdf/0806.2209; v2 Eq.15 and24; spin2, real single-peak Schwarzschild potential, x=GM omega/c^3",
      "unresolved_error_terms":["Regge-Wheeler ODE error","horizon and far-boundary series remainder","true response versus sample interpolant","low-frequency asymptotic remainder","infinite partial-wave fit remainder"],
      "software":{"python":platform.python_version(),"numpy":np.__version__,"scipy":scipy.__version__}}
    exact_by_ell={}
    for ell,(x,g) in grids.items():
        stops(stop_root)
        powers=[2*k+2 for k in range(1,4) if ell>=k+1]
        exact_by_ell[ell]=exact_linear_integrals(x,g,powers)
    approximate_N={name:[] for name in ("simpson","pchip","half_grid")}
    for k in range(1,4):
        ells=np.arange(k+1,51)
        p=2*k+2
        C=k*k/(2*math.pi*4**k)
        Clo=Q(k*k,2*4**k)/pi_hi
        Chi=Q(k*k,2*4**k)/pi_lo
        elo=ehi=high_upper=high_lower=reflection_upper=Q(0)
        high_witnesses=[]
        for ell in ells:
            ell=int(ell)
            w=weight(k,ell)
            a,b=exact_by_ell[ell][p]
            elo+=w*a; ehi+=w*b
            xmax=Q.from_float(float(grids[ell][0][-1]))
            unity_exact=Q(w,p-1)*xmax**(1-p)
            term=up(unity_exact)
            high_upper+=term
            q=Q(ell*(ell+1),27)
            if xmax*xmax<=q:
                raise ValueError("Boonserm-Visser upper frequency domain not satisfied")
            reflection=up(w*q*q/(2-q/(xmax*xmax))**2*xmax**(-p-3)/(p+3))
            lower=max(Q(0),down(unity_exact-reflection))
            high_lower+=lower
            reflection_upper+=reflection
            high_witnesses.append({"ell":ell,"xmax_exact":str(xmax),"q_exact":str(q),
              "domain_xmax_squared_gt_q":True,"weighted_upper_exact":str(term),
              "weighted_BV_lower_exact":str(lower),"weighted_reflection_error_upper_exact":str(reflection)})
        exact_interval=interval_out(down(Clo*elo),up(Chi*ehi))
        variants={}
        for name in approximate_N:
            method="pchip" if name=="pchip" else "simpson"
            thin=2 if name=="half_grid" else 1
            pieces=np.array([approximate_parts(*grids[int(ell)],int(ell),k,method,thin) for ell in ells])
            J=pieces.sum(axis=1)
            tail,coefs=fitted_channel_tail(k,ells,J)
            weighted=np.array([weight(k,int(ell)) for ell in ells])
            components=C*(weighted[:,None]*pieces).sum(axis=0)
            n=float(sum(components)+C*tail)
            variants[name]={"N_estimate":n,"low_frequency_estimate":float(components[0]),"finite_frequency_estimate":float(components[1]),"unity_high_frequency_estimate":float(components[2]),"fitted_partial_wave_tail_estimate":float(C*tail),"fitted_tail_fraction":float(C*tail/n),"fit_coefficients_ascending":coefs,"certified":False}
            approximate_N[name].append(n)
        result["moments"][str(k)]={"finite_frequency_linear_surrogate_integral":exact_interval,
          "passive_retained_channel_high_frequency_bound":interval_out(Q(0),up(Chi*high_upper)),
          "BV_retained_channel_high_frequency_bound":interval_out(down(Clo*high_lower),up(Chi*high_upper)),
          "BV_reflection_error_upper_exact":str(up(Chi*reflection_upper)),
          "BV_reflection_error_upper_approx":float(up(Chi*reflection_upper)),
          "high_frequency_witnesses":high_witnesses,"diagnostic_estimates":variants,
          "integral_certification_status":"INCOMPLETE"}
    result["diagnostic_R2"]={name:values[1]**2/(values[0]*values[2]) for name,values in approximate_N.items()}
    result["decision"]="Partial certificates obtained for declared surrogate and actual retained-channel high-frequency integral, including a Boonserm-Visser reflection remainder bound in the stated Schwarzschild model. Complete Schwarzschild moment integrals and R2>1 robustness remain UNCERTIFIED."
    result["elapsed_seconds"]=time.monotonic()-start
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",required=True,type=Path)
    parser.add_argument("--data",type=Path,default=Path(__file__).parent/"data/r22_gamma_grids.npz")
    parser.add_argument("--stop-root",type=Path,default=Path(__file__).resolve().parents[2])
    args=parser.parse_args()
    output=run(args.data,args.stop_root)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2,sort_keys=True,allow_nan=False)+"\n")
    print(json.dumps({"output":str(args.output),"R2":output["diagnostic_R2"],"complete_certificate":output["complete_integral_certificate"],"seconds":output["elapsed_seconds"]}))
