"""P1-1. Child of the registered offline operator only. No campaign imports."""
import hashlib
import json
import math
import os
from pathlib import Path
import sys

if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"

import numpy as np
import scipy
from scipy.integrate import solve_ivp
from scipy.optimize import root

ROOT = Path(__file__).resolve().parents[2]
BASE = "3b67b88d341e9831394addbc7546222577f2501a"
ARCHIVE = "results/transfer-20261231/thick.json"
PIN = "7de89066670cec5301aa400c1d4c0acf4e83979e24b2a52f3ee7477915d3d861"
CASES = [[.60, .2, 1.], [.65, .2, 1.], [.75, .2, 1.], [.65, .2, .89]]
BUFFER = 1e-7


def stop():
    if os.environ.get("SWG_STOP") == "1" or any(
            (ROOT / p).exists() or (ROOT / p).is_symlink()
            for p in ("STOP", "STOP_RESEARCH", "STOP_SWG")):
        raise SystemExit(130)


def law(g, t, alpha, beta):
    # W, radial pressure per particle, hoop pressure per particle.
    return (1 + alpha*(g*g/2 + t*t) + beta*(2*g*t + t*t),
            -alpha*g - 2*beta*t, -beta*g - (alpha+beta)*t)


def acoustic(g, t, alpha, beta):
    # Endpoints at squared radial direction cosine z=0 and z=1.
    w, p, q = law(g, t, alpha, beta)
    ir, it = w+p, w+q
    if np.any(np.minimum(ir, it) <= 0):
        raise ArithmeticError("Nonpositive inertia. No normalized speeds.")
    d = 2*np.asarray(g-t, dtype=float)
    rate = np.divide(d, -np.expm1(-d), out=np.ones_like(d), where=d != 0)
    mu = (alpha-beta)/2
    radial = mu*rate
    hoop = radial*np.exp(-d)
    return (hoop/ir, (alpha+p)/ir, (alpha+q)/it, radial/it,
            (beta+p+radial)/np.sqrt(ir*it), mu/it)


def lower_bound(data, value):
    # Is the entire three-polarization symbol at least value times I?
    a0, a1, b0, b1, coupling, s0 = data
    u, v = a0-value, b0-value
    da, db = a1-a0, b1-b0
    endpoints = np.minimum.reduce([a0, a1, b0, b1, s0]) >= value
    quad = da*db + coupling**2
    slope = u*db + v*da - coupling**2
    inside = (quad > 0) & (slope < 0) & (slope > -2*quad)
    return endpoints & (~inside | (4*quad*u*v >= slope**2))


def smallest(data):
    a0, a1, b0, b1, coupling, s0 = data
    top = np.minimum.reduce([a0, a1, b0, b1, s0])
    bottom = top - np.abs(coupling)/2 - 1
    for _ in range(47):
        mid = (bottom+top)/2
        ok = lower_bound(data, mid)
        bottom, top = np.where(ok, mid, bottom), np.where(ok, top, mid)
    return (bottom+top)/2


def extremes(data):
    return smallest(data), -smallest(tuple(-d for d in data))


def hessian_error(g, t, alpha, beta):
    # Independent finite difference in a rank-one deformation of the stretch.
    dr = np.array([.6, .8, 0.])
    stretch = np.diag(np.exp([g, t, t]))
    eps = 2e-4

    def energy(increment):
        lengths = np.linalg.svd((np.eye(3)+np.outer(increment, dr)) @ stretch,
                                compute_uv=False)
        e = np.log(lengths)
        return 1 + beta*e.sum()**2/2 + (alpha-beta)*(e @ e)/2

    def curvature(vec):
        return (energy(eps*vec)-2*energy(np.zeros(3))+energy(-eps*vec))/eps**2

    w, p, q = law(g, t, alpha, beta)
    a0, a1, b0, b1, k, s0 = acoustic(g, t, alpha, beta)
    mat = np.array([[(.64*a0+.36*a1)*(w+p), .48*k*math.sqrt((w+p)*(w+q)), 0.],
                    [.48*k*math.sqrt((w+p)*(w+q)), (.64*b0+.36*b1)*(w+q), 0.],
                    [0., 0., (.64*s0+.36*b1)*(w+q)]])
    axes = np.eye(3)
    probes = [*axes, axes[0]+axes[1], axes[2]-axes[0], axes[2]+axes[1]]
    return float(max(abs(curvature(v)-v @ mat @ v) for v in probes))


def controls():
    relaxed = extremes(acoustic(0., 0., .81, .2025))
    # Positive diagonal endpoints 0.5. At z=1/2 the eigenvalues are -0.1 and 1.1.
    bad = extremes((.5, .5, .5, .5, 1.2, .5))
    err = hessian_error(.15, -.20, .81, .2025)
    return dict(relaxed=list(map(float, relaxed)), indefinite=list(map(float, bad)),
                oblique_error=err, ok=bool(np.allclose(relaxed, [.30375, .81],
                                                       rtol=0., atol=1e-10)
                and np.allclose(bad, [-.1, 1.1], rtol=0., atol=1e-10)
                and err < 2e-6))


def shoot(case, C, guess, tol):
    a, nu, speed = case
    alpha = speed**2
    beta = alpha*nu/(1-nu)

    def integrate(pair, dense):
        t0, b = map(float, pair)
        if b <= 0:
            raise ArithmeticError("Nonpositive squared length scale")

        def rhs(x, state):
            y, mass, g, _ = map(float, state)
            t = math.log(y/x)
            w, p, q = law(g, t, alpha, beta)
            nr = math.exp(-g-2*t)
            f = 1-2*mass/y
            slope = math.exp(g)*math.sqrt(f)
            dy = slope/y
            dl = (mass/y+b*y*y*nr*p)*dy/f
            dg = ((w+p)*dl-2*(q-p)*dy-2*(p+beta)*(dy-1/x))/(p+alpha)
            return slope, b*y*y*nr*w*slope, dg, dl

        start = (a*math.exp(t0), 0., -2*beta*t0/alpha, 0.)
        sol = solve_ivp(rhs, (a, 1.), start, method="DOP853", rtol=tol,
                        atol=tol*.01, dense_output=dense)
        if not sol.success:
            raise ArithmeticError("Radial integration failed")
        y, mass, g, _ = sol.y[:, -1]
        gap = [g+2*beta*math.log(y)/alpha, 2*mass/(y+start[0])-C]
        return gap, sol

    ans = root(lambda pair: integrate(pair, False)[0], guess,
               method="hybr", options={"xtol": 1e-10, "maxfev": 45})
    gap, sol = integrate(ans.x, True)
    if max(map(abs, gap)) >= 1e-8:
        raise ArithmeticError("Unsatisfied boundary equations")
    x = np.linspace(a, 1., 257)
    y, mass, g, lr = sol.sol(x)
    t = np.log(y/x)
    n = np.exp(-g-2*t)
    w, p, q = law(g, t, alpha, beta)
    u = mass/y
    if np.min(1-2*u) <= 0 or np.min(np.diff(y)) <= 0:
        raise ArithmeticError("Radius or metric failure")
    lapse = np.exp(lr-lr[-1])*math.sqrt(1-2*u[-1])
    B = math.sqrt(ans.x[1]/(4*math.pi))
    fields = dict(x=x, r=B*y, u=u, g=g, t=t, n=n, rho=n*w, pr=n*p, pt=n*q,
                  lapse=lapse)
    residual = float(max(*map(abs, gap), abs(n[0]*p[0]), abs(n[-1]*p[-1])))
    return ans.x, fields, residual


def analyze(fields, case):
    _, nu, speed = case
    alpha = speed**2
    beta = alpha*nu/(1-nu)
    g, t = fields["g"], fields["t"]
    w, p, q = law(g, t, alpha, beta)
    dec = w-np.maximum(np.abs(p), np.abs(q))
    inertia = w+np.minimum(p, q)
    if np.min(inertia) <= 0:
        return np.stack([dec, inertia]), None
    data = acoustic(g, t, alpha, beta)
    slowest, fastest = extremes(data)
    checks = np.stack([dec, inertia, slowest, 1-fastest])
    return checks, dict(radial2=data[3], hoop2=data[5])


def verdict(margins):
    low = float(np.min(margins))
    if low < -BUFFER:
        return "rejected"
    if low <= BUFFER:
        return "unresolved"
    return "local_screen_clear"


def path(archived, control_ok):
    case = archived["case"]
    a, nu, speed = case
    rec = dict(case=case, records=[], screen="unresolved")
    background = archived["background"]
    valid = control_ok
    differences = []
    statuses = []
    try:
        # Distinct shooting histories for both tolerances. The archived scale
        # is deliberately withheld from the solves and used only as a check.
        previous = [[], []]
        for C, ref in zip(background["compactness"], background["length_squared_scale"],
                          strict=True):
            stop()
            grids = []
            for j, tol in enumerate((1e-8, 1e-11)):
                guesses = previous[j]
                if not guesses:
                    guess = [-.2*C, 1.5*C*(1+a)/(1-a**3)]
                elif len(guesses) == 1:
                    guess = guesses[-1]
                else:
                    guess = 2*guesses[-1]-guesses[-2]
                pair, fields, residual = shoot(case, C, guess, tol)
                guesses.append(pair)
                checks, shear = analyze(fields, case)
                grids.append((pair, fields, residual, checks, shear))
            coarse, fine = grids
            pair, fields, _, checks, shear = fine
            face = max(row[2] for row in grids)
            scale_diff = max(abs(row[0][1]-ref) for row in grids)
            state_diff = float(max(np.max(np.abs(coarse[1][k]-fields[k])) for k in fields))
            if coarse[3].shape != checks.shape:
                raise ArithmeticError("Inconsistent inertia sign")
            margin_diff = float(np.max(np.abs(coarse[3]-checks)))
            if shear is not None:
                margin_diff = float(max(margin_diff, *(np.max(np.abs(coarse[4][k]-shear[k]))
                                                        for k in shear)))
            margins = [np.min(checks[:, ::step], axis=1) for step in (4, 2, 1)]
            grid_diff = float(np.max(np.abs(margins[-1]-margins[-2])))
            decisions = {verdict(np.min(row[3][:, ::step], axis=1))
                         for row in grids for step in (4, 2, 1)}
            ok = (face < 1e-8 and scale_diff < 1e-5 and state_diff < 1e-5
                  and margin_diff < 1e-5 and grid_diff < 1e-4 and len(decisions) == 1)
            valid = valid and ok
            statuses.append(verdict(margins[-1]))
            differences.append([face, scale_diff, state_diff, margin_diff, grid_diff])
            rec["records"].append(dict(C=C, shooting=[row[0].tolist() for row in grids],
                                       drift=list(map(float, differences[-1])),
                                       margins=[v.tolist() for v in margins],
                                       index=np.argmin(checks, axis=1).tolist(),
                                       consistent=bool(ok)))
        rec["max_drift"] = np.max(differences, axis=0).tolist()
        rec["target"] = dict(C=C, B=math.sqrt(pair[1]/(4*math.pi)),
                             **{k: v.tolist() for k, v in fields.items()})
        if shear is not None:
            rec["target"].update({k: v.tolist() for k, v in shear.items()})
            err = hessian_error(fields["g"][128], fields["t"][128],
                                speed**2, speed**2*nu/(1-nu))
            rec["target_hessian_error"] = err
            valid = valid and err < 2e-6
        if valid:
            if "rejected" in statuses:
                rec["screen"] = "rejected"
            elif "unresolved" not in statuses:
                rec["screen"] = "local_screen_clear"
    except (ValueError, ArithmeticError, np.linalg.LinAlgError) as exc:
        rec["error"] = str(exc)
    return rec


def study():
    stop()
    blob = (ROOT / ARCHIVE).read_bytes()
    if hashlib.sha256(blob).hexdigest() != PIN:
        raise ValueError("Archive hash mismatch")
    old = json.loads(blob)
    if (old["phase"] != "thick" or [r["case"] for r in old["cases"]] != CASES
            or not all(r["consistent"] and r["screen"] == "no_sign_change_sampled"
                       and len(r["background"]["compactness"]) == 51
                       and r["background"]["compactness"][-1] == .375
                       for r in old["cases"])):
        raise ValueError("Wrong baseline selection")
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        control = controls()
        rows = [path(item, control["ok"]) for item in old["cases"]]
    return dict(base=BASE, source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                archive_sha256=PIN, python=sys.version.split()[0], numpy=np.__version__,
                scipy=scipy.__version__, controls=control, cases=rows,
                physical_ftl_demonstrated=False)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--output":
        raise SystemExit("Use the registered entry point.")
    dest = Path(sys.argv[2])
    if dest.parent.parent != Path("run-output") or dest.suffix != ".json":
        raise SystemExit("Invalid stage output.")
    packet = study()
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(packet, handle, sort_keys=True, separators=(",", ":"), allow_nan=False)
        handle.write("\n")
    if any("error" in row for row in packet["cases"]):
        raise SystemExit(1)
