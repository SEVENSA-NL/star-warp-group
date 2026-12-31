"""SWG P0-1 / P0-3. Independent static boundary code using the published equations.

Run only under the frozen research protocol. No previous solver or ledger imports.
Outputs one JSON document. A clean static screen is not a stability certificate.
"""
from argparse import ArgumentParser
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import numpy as np
import scipy
from scipy.integrate import solve_bvp
from scipy.optimize import brentq
from scipy.special import hyp2f1

PROVENANCE = "9e9379c214cb70c672d89eaa2bab5aef9f9a1225"
GRIDS = (16, 32, 64)
ORDERS = tuple(range(2, 13))
SAMPLES = np.linspace(.01, .375, 51)
REFERENCE = .34076739
REPEAT = (.8, 0., 1.)
THICK = ((.60, .2, 1.), (.65, .2, 1.), (.75, .2, 1.), (.65, .2, .89))
C1, C2 = .5 - math.sqrt(3)/6, .5 + math.sqrt(3)/6


def stop():
    for path in (Path.cwd(), *Path(__file__).resolve().parents[:3]):
        if any((path / x).exists() for x in ("STOP", "STOP_RESEARCH", "STOP_SWG")):
            raise SystemExit("Stopped by research marker")
    if os.getenv("SWG_STOP") == "1":
        raise SystemExit("Stopped by SWG_STOP")


class Equilibrium:
    """Lobatto BVP in h = log(X/B), not shooting from the inner face."""
    def __init__(self, ratio, poisson, sound):
        self.ratio = ratio
        self.left = math.log(ratio)
        self.alpha = sound**2
        self.beta = self.alpha*poisson/(1-poisson)
        self.mu = (self.alpha-self.beta)/2

    def fields(self, h, y):
        u, t, g, b = y
        f = 1 - 2*u
        D = np.exp(g-t)*np.sqrt(f)             # d log r / d h
        N = b*np.exp(2*h-g)                   # 4 pi r^2 n
        U = N*(1 + self.alpha*(g*g/2 + t*t) + self.beta*(2*g*t + t*t))
        P = -N*(self.alpha*g + 2*self.beta*t)
        Q = -N*(self.beta*g + (self.alpha+self.beta)*t)
        A = (u+P)/f                           # half the log-r lapse exponent derivative
        E = (U-u)/f
        tdot = 1 - 1/D
        gdot = ((U+P)*A - 2*(Q-P) - 2*(P+N*self.beta)*tdot)/(P+N*self.alpha)
        return u, t, g, f, D, N, U, P, Q, A, E, tdot, gdot

    def ode(self, h, y):
        u, _, _, _, D, _, U, _, _, _, _, tdot, gdot = self.fields(h, y)
        return np.array([D*(U-u), D*tdot, D*gdot, np.zeros_like(u)])

    def bc(self, a, b, C):
        z = 2*self.beta/self.alpha
        return np.array([a[0], a[2]+z*a[1], b[2]+z*b[1],
                         2*b[0]/(1 + self.ratio*np.exp(a[1]-b[1])) - C])

    def equilibrium(self, C, previous):
        stop()
        h = np.linspace(self.left, 0, 25)
        if previous is None:
            x = np.exp(h)
            a = self.ratio
            u = C*(1+a)*(x**3-a**3)/(2*(1-a**3)*x)
            t = np.full(h.shape, -.2*C)
            g = -2*self.beta/self.alpha*t
            b = np.full(h.shape, 1.5*C*(1+a)/(1-a**3))
            start = np.array([u, t, g, b])
        else:
            start = previous.sol(h)
        sol = solve_bvp(self.ode, lambda a, b: self.bc(a, b, C),
                        h, start, tol=1e-8, bc_tol=1e-11, max_nodes=3000)
        if not sol.success:
            raise ArithmeticError(f"Static BVP at C={C}: {sol.message}")
        if np.max(sol.y[0]) >= .5 or np.min(sol.y[3]) <= 0:
            raise ArithmeticError("Nonphysical equilibrium branch")
        return sol

    def matrices(self, h, sol, orders):
        # Basis vectors (w/r, v, 4 pi r^2 delta p_r, 4 pi r S, H0, r H0').
        # Third axis labels the six independent inputs, not angular order.
        bg = self.fields(h, sol.sol(h))
        u, t, g, f, D, N, U, P, Q, A, E, td, gd = (z[:, None, None] for z in bg)
        L = (orders*(orders+1))[None, :, None]
        W, v, R, Y, H, J = np.eye(6)
        tau = -2*self.mu*N*v
        H2 = -H - 4*tau
        Z = A*(H2-H)+H+H2-4*Y/f
        Kd = Z-J
        K = (2*f*(A*Kd + Z - (2*A+1)*H2) - L*H - 4*R)/(L-2)
        T = K + 2*W/D - L*v
        dg = -(R + (P+N*self.beta)*T)/(P+N*self.alpha)
        dQ = -(Q+N*self.beta)*dg - (Q+.5*N*(self.alpha+self.beta))*T
        dU = -(U+P)*dg - (U+Q)*T
        d = g-t
        rate = np.divide(-np.expm1(-2*d), d, out=np.full_like(d, 2.), where=(d != 0))
        vd = -W/D**2 - Y*rate/(2*self.mu*N*f)
        Wd = dg - H2/2 - W*(1+E-gd)
        Rd = -A*(dU+R) + 2*dQ + L*Y/f - J*(U+P)/2 - Kd*(P-Q)
        Yd = -(1+A+E)*Y - dQ - tau*(1-L/2) - H*(U+Q)/2 - H2*(Q-P)/2
        H2d = -J + 8*self.mu*N*(vd + (2-gd-2*td)*v)
        Jd = (-(1+2*A-E)*J + L*H/f + 2*(dU+R+2*dQ+H2*(U+P+2*Q))/f
              - 2*A*Kd + A*H2d)
        mat = np.stack(np.broadcast_arrays(Wd, vd, Rd, Yd, J, Jd), axis=-2)
        return D[..., None]*mat, K, np.broadcast_to(D*Kd, K.shape)

    def edges(self, sol, orders):
        vals = self.fields(np.array([self.left, 0.]), sol.y[:, [0, -1]])
        u, _, _, f, _, N, U, P, Q, A, _, _, _ = vals
        z = 2*u[-1]
        l = orders
        F = hyp2f1(l-1, l+1, 2*l+2, z)
        F1 = (l-1)/2*hyp2f1(l, l+2, 2*l+3, z)
        exterior = -l-1 - z/(1-z) - z*F1/F
        inner = np.zeros((len(l), 6, 3))
        inner[:, [0, 1, 4], :] = np.eye(3)
        inner[:, 2, 0] = (U[0]+P[0])*A[0] - 2*(Q[0]-P[0])
        inner[:, 3, 0] = Q[0]
        inner[:, 5, 0] = -2*(U[0]+2*Q[0])/f[0]
        inner[:, 5, 1] = 8*A[0]*self.mu*N[0]
        inner[:, 5, 2] = l
        outer = np.zeros((len(l), 3, 6))
        outer[:, 0, 2] = 1.
        outer[:, 0, 0] = -(U[1]+P[1])*A[1] + 2*(Q[1]-P[1])
        outer[:, 1, 3] = 1.
        outer[:, 1, 0] = -Q[1]
        outer[:, 2, 5] = 1.
        outer[:, 2, 4] = -exterior
        outer[:, 2, 0] = 2*(U[1]+2*Q[1])/f[1]
        outer[:, 2, 1] = -8*A[1]*self.mu*N[1]
        outer /= np.linalg.norm(outer, axis=2, keepdims=True)
        return inner, outer

    def transfer(self, sol, cells, orders):
        # Two Gauss stages as a 12x12 block system. Positive orientation QR
        # keeps consecutive determinant signs comparable at high angular order.
        orders = np.asarray(orders, float)
        h = np.linspace(self.left, 0., cells+1)
        step = -self.left/cells
        gauss = np.concatenate([h[:-1]+C1*step, h[:-1]+C2*step])
        mat, _, der = self.matrices(gauss, sol, orders)
        _, K, _ = self.matrices(h, sol, orders)
        a, b = step*mat[:cells], step*mat[cells:]
        blocks = np.empty((cells, len(orders), 12, 12))
        blocks[:, :, :6, :6] = np.eye(6)-a/4
        blocks[:, :, :6, 6:] = -(C1-.25)*b
        blocks[:, :, 6:, :6] = -(C2-.25)*a
        blocks[:, :, 6:, 6:] = np.eye(6)-b/4
        stages = np.linalg.solve(blocks, np.vstack([np.eye(6), np.eye(6)]))
        M1, M2 = stages[:, :, :6, :], stages[:, :, 6:, :]
        operators = np.eye(6) + .5*(a @ M1 + b @ M2)
        def apply(rows, m):
            return np.einsum("...i,...ij->...j", rows, m)
        kin = K[:-1]
        kout = apply(K[1:], operators)
        dint = step/2*(apply(der[:cells], M1) + apply(der[cells:], M2))
        # Unused Einstein identity evaluated on all six local unit states.
        defect = float(np.max(np.abs(kout-kin-dint)/(1+np.abs(kout)+np.abs(kin)+np.abs(dint))))
        state, bound = self.edges(sol, orders)
        for op in operators:
            q, r = np.linalg.qr(op @ state, mode="reduced")
            diag = np.diagonal(r, axis1=-2, axis2=-1)
            if np.any(np.abs(diag) < 1e-13):
                raise ArithmeticError("Loss of numerical rank")
            state = q*np.sign(diag)[:, None, :]
        end = bound @ state
        det = np.linalg.det(end)
        singular = np.linalg.svd(end, compute_uv=False)
        if not (np.all(np.isfinite(det)) and np.isfinite(defect)):
            raise ArithmeticError("Nonfinite transfer")
        return det, singular[:, -1], defect


def sweep(case, smoke=False):
    model = Equilibrium(*case)
    values = np.asarray([.035, .08, .11]) if smoke else SAMPLES
    orders = (2, 4, 7) if smoke else ORDERS
    profiles = []
    previous = None
    for C in values:
        previous = model.equilibrium(C, previous)
        profiles.append(previous)
    bg = {"compactness": values.tolist(),
          "length_squared_scale": [float(x.y[3, 0]) for x in profiles],
          "max_bc": float(max(np.max(np.abs(model.bc(x.y[:, 0], x.y[:, -1], c)))
                              for c, x in zip(values, profiles))),
          "max_rms": float(max(np.max(x.rms_residuals) for x in profiles))}
    branch = bool(np.all(np.diff(bg["length_squared_scale"]) > 0))
    grids = []
    for cells in GRIDS:
        stop()
        sweep_data = [model.transfer(x, cells, orders) for x in profiles]
        det = np.asarray([x[0] for x in sweep_data])
        defect = max(x[-1] for x in sweep_data)
        roots = []
        close_minima = []
        for j, order in enumerate(orders):
            row = det[:, j]
            for k in range(1, len(row)-1):
                if (row[k-1]*row[k] > 0 and row[k]*row[k+1] > 0 and
                        abs(row[k]) < .02*min(abs(row[k-1]), abs(row[k+1]))):
                    close_minima.append([order, float(values[k])])
            for i, (l, r) in enumerate(zip(row, row[1:])):
                if l*r > 0 or (r == 0 and i+2 < len(row)):
                    continue
                def evaluate(c):
                    eq = model.equilibrium(c, profiles[i])
                    d, s, e = model.transfer(eq, cells, [order])
                    return float(d[0]), float(s[0]), e
                x0, x1 = map(float, values[i:i+2])
                root = brentq(lambda x: evaluate(x)[0], x0, x1, xtol=2e-11)
                dr, sv, er = evaluate(root)
                lo = max(x0, root-1e-6)
                hi = min(x1, root+1e-6)
                roots.append({"l": order, "C": float(root), "det": dr, "traction_metric_residual": sv,
                              "K_defect": er, "lo": lo, "hi": hi, "det_lo": evaluate(lo)[0],
                              "det_hi": evaluate(hi)[0]})
        grids.append({"cells": cells, "K_defect": defect, "crossings": roots,
                      "near_zero_flags": close_minima, "det_by_C_then_l": det.tolist()})
    same = all([v["l"] for v in grid["crossings"]] ==
               [v["l"] for v in grids[-1]["crossings"]] for grid in grids)
    drift = max((abs(a["C"]-b["C"]) for a, b in
                 zip(grids[-1]["crossings"], grids[-2]["crossings"])), default=0.) if same else None
    valid = (same and drift < 1e-4 and branch and bg["max_bc"] < 1e-9 and bg["max_rms"] < 1.1e-8
             and grids[-1]["K_defect"] < grids[0]["K_defect"]
             and all(not g["near_zero_flags"] for g in grids)
             and all(r["det_lo"]*r["det_hi"] <= 0 and r["traction_metric_residual"] < 1e-6
                     for g in grids for r in g["crossings"]))
    first = min(grids[-1]["crossings"], key=lambda x: x["C"], default=None)
    return {"case": list(case), "background": bg, "orders": list(orders), "grids": grids,
            "increasing_scale": branch, "matching_counts": same, "finest_drift": drift,
            "first": first, "consistent": bool(valid),
            "screen": ("unresolved" if not valid else
                       "static_mode_detected" if first else "no_sign_change_sampled")}


def repeat_ok(w):
    return bool(w["case"] == list(REPEAT) and w["consistent"] and w["first"] and
                w["first"]["l"] == 3 and abs(w["first"]["C"]-REFERENCE) <= 1e-4)


def main():
    parser = ArgumentParser()
    parser.add_argument("phase", choices=("smoke", "reproduce", "thick"))
    parser.add_argument("--baseline", type=Path)
    args = parser.parse_args()
    stop()
    digest = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    results = {"phase": args.phase, "provenance": PROVENANCE, "source_sha256": digest,
               "python": sys.version.split()[0], "numpy": np.__version__, "scipy": scipy.__version__,
               "physical_ftl_demonstrated": False, "cases": []}
    if args.phase == "thick":
        raw = args.baseline.read_bytes()
        prior = json.loads(raw)
        if not (prior["phase"] == "reproduce" and prior["source_sha256"] == digest
                and prior["provenance"] == PROVENANCE and prior["baseline_agreement"]
                and repeat_ok(prior["cases"][0])):
            raise SystemExit("P0-1 gate failed")
        results["baseline_sha256"] = hashlib.sha256(raw).hexdigest()
        cases = THICK
    elif args.phase == "reproduce":
        cases = (REPEAT,)
    else:
        cases = ((.83, .12, 1.),)
    with np.errstate(divide="raise", over="raise", invalid="raise"):
        for case in cases:
            try:
                results["cases"].append(sweep(case, args.phase == "smoke"))
            except (ArithmeticError, ValueError, np.linalg.LinAlgError) as err:
                results["cases"].append({"case": list(case), "consistent": False,
                                         "screen": "unresolved", "error": str(err)})
    if args.phase == "reproduce":
        results["baseline_agreement"] = repeat_ok(results["cases"][0])
    print(json.dumps(results, sort_keys=True, allow_nan=False, separators=(",", ":")))
    if any("error" in w for w in results["cases"]):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
