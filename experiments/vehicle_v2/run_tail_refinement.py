#!/usr/bin/env python3
"""One fixed exact-rational refinement of retained-channel BV tail bounds.

This program reads the pinned previous result, not the transmission grid.
It is a new proof calculation, not a replay of the prior research campaign.
Only the root campaign runner is to execute it after protocol freezing.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as Q
import hashlib
import json
import math
import os
from pathlib import Path
import platform

BITS = 160
SCALE = 1 << BITS
TERMS = 32
CONTROL_TERMS = 16
INPUT = "results/response-source-20261213/response_audit.json"
INPUT_SHA256 = "a30a9a481f46b9f7bd8d860c9aab8854c2d9b221a68d7d13e0160f4895630746"


def stopped(root: Path) -> None:
    if os.environ.get("SWG_STOP") == "1" or any(
        (root / n).exists() or (root / n).is_symlink()
        for n in ("STOP", "STOP_RESEARCH", "STOP_SWG")
    ):
        raise RuntimeError("research STOP active")


def down(x: Q) -> Q:
    return Q((x.numerator * SCALE) // x.denominator, SCALE)


def up(x: Q) -> Q:
    return -down(-x)


def interval(lo: Q, hi: Q) -> dict:
    if lo > hi:
        raise AssertionError("inverted exact interval")
    return {"lower_exact": str(lo), "upper_exact": str(hi),
            "lower_approx": float(lo), "upper_approx": float(hi),
            "width_upper_exact": str(up(hi-lo)),
            "width_approx": float(hi-lo)}


def pi_enclosure() -> tuple[Q, Q]:
    # Forty even alternating terms bound atan(1/d); Machin's identity is exact.
    def atan(d: int) -> tuple[Q, Q]:
        x = Q(1, d)
        lo = sum(((-1)**j * x**(2*j+1) / (2*j+1)
                  for j in range(40)), Q(0))
        return lo, lo + x**81/81
    a, b = atan(5), atan(239)
    return down(16*a[0]-4*b[1]), up(16*a[1]-4*b[0])


def channel_weight(k: int, ell: int) -> int:
    return (2*ell+1) * math.prod(
        ell*(ell+1)-j*(j+1) for j in range(2,k+1))


def reflection_majorant(q: Q, b: Q, p: int, terms: int) -> dict:
    """Enclose J=int_b^inf q^2*x^-p/(2*x^2-q)^2 dx, not actual reflection.

    Actual reflection E is only known to satisfy 0<=E<=J. Therefore the lower
    series sum must never be reported as a physical reflection lower bound.
    """
    if q < 0 or b <= 0 or b*b <= q or p <= 1 or terms < 1:
        raise ValueError("requires q>=0, b>0, b^2>q, p>1, terms>=1")
    z = q/(2*b*b)
    a = q*q/4 * b**(-p-3)
    direct = [a*(n+1)*z**n/(p+3+2*n) for n in range(terms)]
    recur = a/(p+3)
    for n, term in enumerate(direct):
        if term != recur:
            raise AssertionError("independent coefficient forms disagree")
        recur *= z*Q(n+2,n+1)*Q(p+3+2*n,p+5+2*n)
    partial = sum(direct, Q(0))
    # Sum_{n=K}^inf (n+1) z^n = z^K [(K+1)-Kz]/(1-z)^2.
    remainder_geometric = a*z**terms*(terms+1-terms*z) / (
        (p+3+2*terms)*(1-z)**2)
    first_omitted = a*(terms+1)*z**terms/(p+3+2*terms)
    ratio_cap = z*Q(terms+2,terms+1)*Q(p+3+2*terms,p+5+2*terms)
    if not (0 <= z < Q(1,2) and 0 <= ratio_cap < 1):
        raise AssertionError("geometric remainder domain violated")
    remainder_ratio = first_omitted/(1-ratio_cap)
    upper = partial + min(remainder_geometric, remainder_ratio)
    old = a/((p+3)*(1-z)**2)
    if not (Q(0) <= partial <= upper <= old):
        raise AssertionError("refined bound fails exact nesting")
    return {"lower": partial, "upper": upper, "old": old, "z": z,
            "remainder_geometric": remainder_geometric,
            "remainder_ratio": remainder_ratio}


def control_checks(prior: dict, pi_lo: Q, pi_hi: Q) -> list[dict]:
    checks = []
    def check(name: str, ok: bool) -> None:
        checks.append({"name": name, "passed": bool(ok)})
        if not ok:
            raise AssertionError(name)
    old_pi = prior["pi_certificate"]
    check("independent_pi_bracket_contains_prior_bracket",
          pi_lo <= Q(old_pi["lower_exact"]) <= Q(old_pi["upper_exact"]) <= pi_hi)
    zero = reflection_majorant(Q(0), Q(2), 4, TERMS)
    check("zero_potential", zero["lower"] == zero["upper"] == 0)
    z, k = Q(1,4), TERMS
    finite = sum(((n+1)*z**n for n in range(k)), Q(0))
    tail = z**k*(k+1-k*z)/(1-z)**2
    check("finite_geometric_tail_identity", finite+tail == 1/(1-z)**2)
    q, b, p = Q(2), Q(2), 4
    fine = reflection_majorant(q,b,p,TERMS)
    coarse = reflection_majorant(q,b,p,CONTROL_TERMS)
    check("fixture_nested_16_32", coarse["lower"] <= fine["lower"]
          <= fine["upper"] <= coarse["upper"])
    # Independent monotone rectangle bound after t=1/x, over [0,1/b].
    # f(t)=q^2*t^(p+2)/(2-q*t^2)^2 is nonnegative increasing here.
    h = Q(1,8)/b
    def f(t: Q) -> Q:
        return q*q*t**(p+2)/(2-q*t*t)**2
    left = h*sum((f(j*h) for j in range(8)), Q(0))
    right = h*sum((f(j*h) for j in range(1,9)), Q(0))
    check("independent_monotone_rectangle_fixture",
          left <= fine["lower"] <= fine["upper"] <= right)
    try:
        reflection_majorant(Q(4), Q(2), 4, TERMS)
    except ValueError:
        rejected = True
    else:
        rejected = False
    check("above_barrier_equality_rejected", rejected)
    return checks


def run(root: Path) -> dict:
    stopped(root)
    source = root/INPUT
    if source.is_symlink() or source.stat().st_size > 8*1024*1024:
        raise ValueError("invalid bounded input file")
    raw = source.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != INPUT_SHA256:
        raise ValueError("pinned previous output identity differs")
    prior = json.loads(raw)
    proto_path = Path(__file__).with_name("TAIL_PROTOCOL.json")
    protocol_raw = proto_path.read_bytes()
    protocol = json.loads(protocol_raw)
    if (protocol["input_sha256"] != digest or protocol["series_terms_primary"] != TERMS
        or protocol["series_terms_nested_control"] != CONTROL_TERMS
        or protocol["cutoff_multipliers"] != [1,2,4]
        or protocol["outward_dyadic_bits"] != BITS
        or protocol["machin_even_terms"] != 40):
        raise ValueError("frozen protocol and implementation differ")
    pi_lo, pi_hi = pi_enclosure()
    checks = control_checks(prior, pi_lo, pi_hi)
    rows = {}
    witness_count = 0
    all_nested = all_better = all_ordered = all_scaling = all_physical_nested = True
    for k in (1,2,3):
        old = prior["moments"][str(k)]
        witnesses = old["high_frequency_witnesses"]
        if [w["ell"] for w in witnesses] != list(range(k+1,51)):
            raise ValueError("unexpected retained-channel list")
        c_lo = Q(k*k,2*4**k)/pi_hi
        c_hi = Q(k*k,2*4**k)/pi_lo
        nref = Q(str(old["diagnostic_estimates"]["simpson"]["N_estimate"]))
        budget = nref/1000
        p = 2*k+2
        cases = []
        previous_exact_upper_by_ell = {}
        for multiplier in (1,2,4):
            stopped(root)
            physical_lo = physical_hi = majorant_lo = majorant_hi = Q(0)
            series_gap_hi = Q(0)
            detail = []
            for item in witnesses:
                ell = item["ell"]
                q = Q(ell*(ell+1),27)
                if Q(item["q_exact"]) != q:
                    raise ValueError("prior q metadata differs from formula")
                original_b = Q(item["xmax_exact"])
                b = multiplier*original_b
                w = channel_weight(k,ell)
                if w <= 0:
                    raise AssertionError("nonpositive channel weight")
                fine = reflection_majorant(q,b,p,TERMS)
                coarse = reflection_majorant(q,b,p,CONTROL_TERMS)
                if ell in previous_exact_upper_by_ell:
                    all_scaling = all_scaling and fine["upper"] <= (
                        previous_exact_upper_by_ell[ell]/2**(p+3))
                previous_exact_upper_by_ell[ell] = fine["upper"]
                nested = coarse["lower"] <= fine["lower"] <= fine["upper"] <= coarse["upper"]
                all_nested = all_nested and nested
                all_better = all_better and fine["upper"] <= fine["old"]
                unity = b**(1-p)/(p-1)
                lo = max(Q(0),down(w*(unity-fine["upper"])))
                hi = up(w*unity)
                ml, mh = down(w*fine["lower"]), up(w*fine["upper"])
                physical_lo += lo
                physical_hi += hi
                majorant_lo += ml
                majorant_hi += mh
                series_gap_hi += up(w*(fine["upper"]-fine["lower"]))
                detail.append({"ell":ell, "p":p, "weight":w,
                    "original_cutoff_exact":str(original_b), "cutoff_exact":str(b),
                    "q_exact":str(q), "z_exact":str(fine["z"]),
                    "terms":TERMS, "above_barrier_domain":b*b>q,
                    "nested_control":nested,
                    "weighted_physical_tail_lower_exact":str(lo),
                    "weighted_physical_tail_upper_exact":str(hi),
                    "weighted_majorant_integral_lower_exact":str(ml),
                    "weighted_majorant_integral_upper_exact":str(mh),
                    "weighted_previous_majorant_upper_exact":str(up(w*fine["old"])),
                    "weighted_series_remainder_upper_exact":str(up(w*(fine["upper"]-fine["lower"]))),
                    "physical_reflection_lower_bound_claimed":False})
                witness_count += 1
            tail_lo = down(c_lo*physical_lo)
            tail_hi = up(c_hi*physical_hi)
            ml = down(c_lo*majorant_lo)
            mh = up(c_hi*majorant_hi)
            all_ordered = all_ordered and 0 <= tail_lo <= tail_hi
            if multiplier == 1:
                previous_tail = old["BV_retained_channel_high_frequency_bound"]
                all_physical_nested = all_physical_nested and (
                    Q(previous_tail["lower_exact"]) <= tail_lo <= tail_hi
                    <= Q(previous_tail["upper_exact"]))
            cases.append({"cutoff_multiplier":multiplier,
                "scope":"current_retained_channel_tail" if multiplier==1 else "higher_cutoff_forecast_extra_band_not_integrated",
                "actual_retained_channel_high_tail":interval(tail_lo,tail_hi),
                "mathematical_reflection_majorant_integral":interval(ml,mh),
                "series_truncation_width_upper_exact":str(up(c_hi*series_gap_hi)),
                "fixed_reference_moment_exact":str(nref),
                "allocated_reference_budget_exact":str(budget),
                "tail_width_fraction_of_diagnostic_reference":float((tail_hi-tail_lo)/nref),
                "meets_allocated_reference_budget":tail_hi-tail_lo <= budget,
                "majorant_lower_exceeds_reference_budget":ml>budget,
                "relative_to_true_full_moment_certified":False,
                "additional_band_required":multiplier!=1,
                "additional_band_integrated":False,
                "original_cutoff_retained":multiplier==1,
                "full_current_moment_certified":False,
                "witnesses":detail})
        rows[str(k)]={"previous_physical_high_tail":old["BV_retained_channel_high_frequency_bound"],
                      "cases":cases}
    for name,value in (
        ("all_432_channel_cutoff_witnesses", witness_count==432),
        ("all_16_32_enclosures_nested", all_nested),
        ("all_refinements_no_wider_than_previous_majorant", all_better),
        ("all_physical_intervals_ordered_nonnegative", all_ordered),
        ("original_cutoff_physical_intervals_nest_inside_prior", all_physical_nested),
        ("doubling_cutoff_exact_majorant_scaling_before_outward_rounding", all_scaling),
    ):
        checks.append({"name":name,"passed":bool(value)})
        if not value:
            raise AssertionError(name)
    return {"protocol_id":protocol["protocol_id"],
            "input_path":INPUT,"input_sha256":digest,
            "protocol_sha256":hashlib.sha256(protocol_raw).hexdigest(),
            "implementation_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "python":platform.python_version(),"arithmetic":"exact Fraction with outward dyadic160 accumulation",
            "normalization":"N_k/(M c^2 r_s^(2k)); x=GM omega/c^3",
            "pi_enclosure":interval(pi_lo,pi_hi),"checks":checks,
            "checks_passed":all(c["passed"] for c in checks),
            "retained_channel_cutoff_witnesses":witness_count,"moments":rows,
            "old_campaign_replayed":False,"scattering_runs":0,"cached_gamma_reintegrations":0,
            "complete_integral_certificate":False,"physical_ftl_demonstrated":False,
            "unresolved_error_terms":prior["unresolved_error_terms"],
            "decision":"Refine the retained-channel physical high-frequency enclosure by integrating an existing pointwise majorant more tightly. Higher-cutoff cases are forecasts only; their intervening bands remain unintegrated. The complete moment/R2 certificate and any transport inference remain open."}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output",required=True)
    args = parser.parse_args()
    root = Path.cwd().resolve()
    output = Path(args.output)
    if not output.is_absolute():
        output = root/output
    output.resolve(strict=False).relative_to(root)
    if output.exists() or output.is_symlink():
        raise ValueError("output already exists; preserve recorded outcomes")
    stopped(root)
    result = run(root)
    output.parent.mkdir(parents=True,exist_ok=True)
    with output.open("x",encoding="utf-8") as handle:
        json.dump(result,handle,indent=2,sort_keys=True,allow_nan=False)
        handle.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
