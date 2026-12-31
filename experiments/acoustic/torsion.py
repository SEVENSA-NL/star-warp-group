"""Registered P1-2 axial study. Read a verified P1-1 archive, never repeat it."""
import os
import sys
import hashlib
import json
from pathlib import Path

if __name__ == "__main__":
    os.environ["OPENBLAS_NUM_THREADS"] = "1"

import numpy as np
import scipy
from scipy.linalg import eigh_tridiagonal, expm

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "results/acoustic-20261231"
PIN = "40b86e0aa922fb76a99c9af986c36f24e55618f4ae93555e8401fa1cf2ecf5a9"
ORDERS = (1, 2, 3, 12, 24)


def stop():
    if os.getenv("SWG_STOP") == "1" or any((ROOT / s).exists() or (ROOT / s).is_symlink()
            for s in ("STOP", "STOP_RESEARCH", "STOP_SWG")):
        raise SystemExit(130)


def operator(data, stride, ell):
    # Samuelsson and Andersson v2, equations 2-5. Schwarzschild time.
    r, u, rho, pt, vr, vt, lapse = (np.array(data[name], float)[::stride]
            for name in ("r", "u", "rho", "pt", "radial2", "hoop2", "lapse"))
    dr = np.diff(r)
    if not (len(r) == 1+256//stride and np.all(dr > 0) and np.all(r > 0)
            and all(np.all(v > 0) for v in (1-2*u, rho+pt, vr, vt, lapse))):
        raise ValueError("Invalid wall state")
    f = np.sqrt(1-2*u)
    inertia = r**4*(rho+pt)/(lapse*f)
    flux = r**4*lapse*f*(rho+pt)*vr
    weight = inertia*(np.r_[0., dr]+np.r_[dr, 0.])/2
    spring = (flux[1:]+flux[:-1])/(2*dr)
    potential = (ell-1)*(ell+2)*vt*(lapse/r)**2
    return weight, spring, potential


def solve(data, stride, ell):
    w, s, q = operator(data, stride, ell)
    d = (np.r_[0., s]+np.r_[s, 0.])/w+q
    e = -s/np.sqrt(w[:-1]*w[1:])
    vals, vecs = eigh_tridiagonal(d, e, lapack_driver="stev")
    state = dict(nodes=len(w), lowest_squared=float(vals[0]),
                 next_squared=float(vals[1]), min_potential=float(q.min()),
                 min_spring=float(s.min()), min_mass=float(w.min()))
    if ell == 1:
        state["rigid_overlap"] = float(abs(vecs[:, 0] @ np.sqrt(w/w.sum())))
        return state
    if vals[0] <= 0:
        state["growing_rate_if_negative"] = float(np.sqrt(max(0., -vals[0])))
        return state
    freq = np.sqrt(vals[:3])
    state["angular_frequency"] = float(freq[0])
    state["redshift_scaled_frequency"] = float(freq[0]*data["r"][-1])
    if stride > 1:
        return state
    # Analytic semidiscrete time evolution, three radial modes with equal energy.
    # Check the energy in physical nodal coordinates using both boundary weights.
    t = np.linspace(0, 40*np.pi/freq[0], 1601)
    phases = t[:, None]*freq[None, :]
    modes = vecs[:, :3]/np.sqrt(w[:, None])
    y = (np.cos(phases)/freq) @ modes.T
    v = -np.sin(phases) @ modes.T
    kin = .5*(v*v) @ w
    grad = .5*(np.diff(y, axis=1)**2) @ s
    ang = .5*(y*y) @ (q*w)
    total = kin + grad + ang
    state["evolution"] = dict(omega=freq.tolist(), energy_error=float(
        np.max(np.abs(total/1.5-1))), samples=len(t), columns=[
        "time", "inner", "outer", "kinetic", "radial", "angular", "total"],
        every_twentieth=np.column_stack((t, y[:, 0], y[:, -1], kin,
                                        grad, ang, total))[::20].tolist())
    return state


def trajectory(target, ell):
    rows = [solve(target, stride, ell) for stride in (4, 2, 1)]
    rec = dict(order=ell, grids=rows)
    if ell == 1:
        rec["status"] = "rigid_control" if all(
            abs(r["lowest_squared"]) < 1e-7*r["next_squared"]
            and abs(r["rigid_overlap"]-1) < 1e-8 for r in rows) else "unresolved"
    elif all(r["lowest_squared"] > 0 for r in rows):
        rec["relative_drift"] = abs(rows[1]["angular_frequency"]/
                                    rows[2]["angular_frequency"]-1)
        rec["status"] = "positive_axial" if (
            rec["relative_drift"] < .002 and rows[-1]["evolution"]["energy_error"] < 1e-7
            and all(r["min_mass"] > 0 and r["min_spring"] > 0 and
                    r["min_potential"] > 0 for r in rows)) else "unresolved"
    else:
        rec["status"] = "negative" if all(
            r["lowest_squared"] < -1e-7 for r in rows) else "unresolved"
    return rec


def reduced(rotation, coupling, loss):
    # Independent dimensionless proxy. No measured transport coefficients.
    identity = np.eye(2)
    zero = np.zeros((2, 2))
    j = np.array([[0., -1.], [1., 0.]])
    gen = np.block([[zero, identity, zero],
                    [-identity, -2*rotation*j, -coupling*identity],
                    [zero, coupling*identity, -loss*identity]])
    damping = np.diag([0.]*4+[2*loss]*2)
    defect = float(np.max(np.abs(gen + gen.T + damping)))
    values = np.linalg.eigvals(gen)
    initial = np.array([1., 0., 0., 0., 0., 0.])
    samples = np.stack([expm(gen*t) @ initial for t in np.linspace(0., 40*np.pi, 321)])
    energy = np.sum(samples**2, axis=1)
    return dict(rotation=rotation, coupling=coupling, loss=loss,
                balance_defect=defect, largest_real_part=float(values.real.max()),
                spectrum=sorted([[float(z.real), float(z.imag)] for z in values]),
                final_fraction=float(energy[-1]), largest_step=float(np.max(np.diff(energy))))


def controls():
    elastic, spin, warm, both, gain = [reduced(*v) for v in [
        (0., 0., .3), (.1, 0., .3), (0., .2, .3), (.1, .2, .3), (.1, .2, -.03)]]
    all_cases = [elastic, spin, warm, both, gain]
    check = np.linalg.eigvalsh(np.array([[0., -1.], [-1., 0.]]))
    # Negative stiffness eigenvalue gives a positive real growth exponent.
    split = sorted([v[1] for v in spin["spectrum"] if v[1] > .01])
    ok = (abs(check[0]+1) < 1e-10 and
          all(v["balance_defect"] < 1e-12 for v in all_cases) and
          all(abs(v["final_fraction"]-1) < 1e-9 for v in [elastic, spin]) and
          np.allclose(split, [np.sqrt(1.01)-.1, np.sqrt(1.01)+.1], rtol=0, atol=1e-10) and
          all(v["largest_step"] < 1e-9 and v["final_fraction"] < 1 and
              v["largest_real_part"] <= 1e-10 for v in (warm, both)) and
          gain["largest_real_part"] > 0 and gain["final_fraction"] > 1)
    return dict(ok=bool(ok), stiffness_eigenvalues=check.tolist(), thermal_pairs=all_cases)


def study():
    stop()
    blob = (ART/"acoustic.json").read_bytes()
    receipt = json.loads((ART/"acoustic-ledger.json").read_bytes())["attempts"][-1]
    if (hashlib.sha256(blob).hexdigest() != PIN or receipt["status"] != "succeeded"
            or receipt["suites"][0]["output_sha256"] != PIN):
        raise ValueError("Input mismatch")
    prior = json.loads(blob)
    selected, excluded = [], []
    check = controls()
    if not check["ok"] or not prior["controls"]["ok"]:
        raise ArithmeticError("Control failure")
    for wall in prior["cases"]:
        stop()
        if wall["screen"] != "local_screen_clear":
            excluded.append(wall["case"])
            continue
        if wall["target"]["C"] != .375:
            raise ValueError("Wrong compactness")
        rows = [trajectory(wall["target"], ell) for ell in ORDERS]
        selected.append(dict(case=wall["case"], modes=rows))
    return dict(input_sha256=PIN, source_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                python=sys.version.split()[0], numpy=np.__version__, scipy=scipy.__version__,
                controls=check, cases=selected, excluded=excluded, physical_ftl_demonstrated=False)


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] != "--output":
        raise SystemExit("Use the registered entry point.")
    dest = Path(sys.argv[2])
    if dest.parent.parent != Path("run-output") or dest.name != "torsion.json":
        raise SystemExit("Invalid stage output.")
    with np.errstate(divide="raise", over="raise", invalid="raise"):
        packet = study()
    with dest.open("x", encoding="utf-8") as handle:
        json.dump(packet, handle, sort_keys=True, separators=(",", ":"), allow_nan=False)
        handle.write("\n")
