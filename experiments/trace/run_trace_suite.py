#!/usr/bin/env python3
"""Reproducible, bounded, offline mathematical trace checks using only stdlib."""

import argparse
import hashlib
import json
import os
from fractions import Fraction
from pathlib import Path
from datetime import datetime, timezone

from trace_core import clock_first_moment, clock_kernel, entropy_rate, expected_return, hitting_times, matrix, padded, return_times, serial, stationary, trace


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path(__file__).parent / "results" / "trace_results.json")
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("Refusing to overwrite an existing output; use the supported replication wrapper")
    root = Path(__file__).resolve().parent
    if os.environ.get("SWG_STOP") == "1" or (root / "STOP_SWG").exists():
        raise SystemExit("Stopped: SWG_STOP or STOP_SWG kill-switch is set")
    input_path = root / "frozen_inputs.json"
    if input_path.stat().st_size > 512 * 1024:
        raise SystemExit("Frozen input exceeds the bounded fixture size")
    raw = input_path.read_bytes()
    fixtures = json.loads(raw)["cases"]
    records = []

    protocols = {
        "H01": ("Compute first-return trace from frozen Eq. (8), compare exact Eq. (12) with printed Eq. (9).", "Exact second row 61/90,29/90; printed second row differs beyond four-decimal rounding."),
        "H02": ("Compute the first-return trace of the separate working-paper Example 2.1 using rational arithmetic.", "Matrix equals [[7/12,5/12],[1/4,3/4]]."),
        "H03": ("Trace a four-state fixture first to three states, then to two; compare with direct reduction.", "Exact matrices agree."),
        "H04": ("Solve stationary laws and linear first-return times independently; normalize original stationary mass.", "Trace stationary law is normalized restriction; mean return = 1/pi(visible)."),
        "H05": ("Use the working-paper Example 6.7 and evaluate entropy with each chain's native step.", "Parent 2/5 bits/step; trace 2/3 bits/trace-step; no novelty claim."),
        "H06": ("Repeat entropy and return-time calculations for a distinct aperiodic three-state fixture.", "Trace 1 bit/trace-step, mean11 parent steps; parent entropy about0.5172687214."),
        "H07": ("Insert 0,1,3,7 deterministic hidden states per visible state and recompute traces and clocks.", "Same trace, mean raw steps1,2,4,8 respectively."),
        "H08": ("Observe only nodes0,4 in an eight-node deterministic directed ring with one edge/raw step.", "Four edges per visible jump still require four underlying steps."),
        "H09": ("Pass a two-state kernel with an absorbing hidden trap into the finite-return trace solver.", "Reject unsupported non-return case rather than normalize away lost probability."),
        "H10": ("Evaluate clock-generating matrix K(1) and analytic first derivative K'(1) with exact rational arithmetic; test ring at z=1/2.", "K(1)=trace; derivative row sums equal independent mean return times; ring off-diagonal K(1/2)=1/16."),
        "H11": ("Compare printed Eq. (54) at x=1/5,y=7/10 with independent first-hitting linear equations and geometric waiting times.", "Correct commute45/7; printed expression3240/259; discrepancy under stated convention."),
        "H12": ("Compute transitive reachability on a three-state directed cycle and on the corresponding finite event-time unwrapping.", "State reachability violates antisymmetry; event-time unwrapping removes cycles. This is a scope check, not a full theorem audit.")
    }

    def record(id_, claim, passed, metrics, sources):
        protocol, expected = protocols[id_]
        records.append({"id": id_, "status": "PASS" if passed else "FAIL", "claim": claim,
                        "protocol": protocol, "expected": expected, "actual": serial(metrics),
                        "seed": None, "deterministic": True,
                        "provenance": {"source_ids": sources, "inputs": "frozen_inputs.json", "implementation": "trace_core.py"},
                        "metrics": serial(metrics), "source_ids": sources})

    source = fixtures["traces_2025_equation_8"]
    p = matrix(source["kernel"])
    actual = trace(p, source["visible"])
    expected = matrix(source["derived_exact_trace"])
    printed = matrix(source["printed_trace_decimal"])
    discrepancy = [[printed[i][j] - actual[i][j] for j in range(2)] for i in range(2)]
    # PASS means the discrepancy was reproduced, not that the printed equation is correct.
    record("H01", "Eq. (8)/(12) gives an arithmetic discrepancy with printed Eq. (9).",
           actual == expected and abs(discrepancy[1][0]) > Fraction(1, 100),
           {"exact_trace": actual, "printed_minus_derived": discrepancy,
            "max_abs_difference": max(abs(x) for row in discrepancy for x in row),
            "interpretation": "Illustrative arithmetic error; not a refutation of trace theory."},
           ["HOFFMAN_TRACES_2025"])

    source = fixtures["computation_working_example_2_1"]
    p = matrix(source["kernel"])
    actual = trace(p, source["visible"])
    record("H02", "The working-paper Example 2.1 trace is reproduced exactly.",
           actual == matrix(source["expected_trace"]), {"exact_trace": actual}, ["TRACE_COMPUTATION_WORKING"])

    source = fixtures["nested_trace_fixture"]
    p = matrix(source["kernel"])
    direct = trace(p, source["inner_visible"])
    nested = trace(trace(p, source["outer_visible"]), [0, 1])
    record("H03", "Nested first-return traces equal the direct trace for this fixture.", direct == nested,
           {"direct": direct, "nested": nested}, ["HOFFMAN_TRACES_2025"])
    visible = source["inner_visible"]
    pi = stationary(p)
    mass = sum(pi[i] for i in visible)
    restricted = [pi[i] / mass for i in visible]
    actual_pi = stationary(direct)
    mean = expected_return(p, visible)
    record("H04", "Stationary restriction and mean return time retain the parent clock.",
           actual_pi == restricted and mean == 1 / mass,
           {"stationary_parent": pi, "stationary_trace": actual_pi,
            "visible_stationary_mass": mass, "mean_parent_steps_per_trace_step": mean,
            "kac_reciprocal": 1 / mass}, ["HOFFMAN_TRACES_2025", "TRACE_COMPUTATION_WORKING"])

    source = fixtures["published_entropy_counterexample"]
    p = matrix(source["kernel"])
    tp = trace(p, source["visible"])
    hparent, htrace = entropy_rate(p), entropy_rate(tp)
    mean = expected_return(p, source["visible"])
    record("H05", "The already published working-paper entropy counterexample is replicated.",
           tp == matrix(source["expected_trace"]) and abs(hparent - 2 / 5) < 1e-12 and abs(htrace - 2 / 3) < 1e-12,
           {"trace": tp, "parent_bits_per_parent_step": hparent, "trace_bits_per_trace_step": htrace,
            "mean_parent_steps_per_trace_step": mean,
            "visible_bits_per_parent_step": htrace / float(mean),
            "novelty": "Known result, working paper section 6.6."}, ["TRACE_COMPUTATION_WORKING"])

    source = fixtures["independent_aperiodic_entropy_example"]
    p = matrix(source["kernel"])
    tp = trace(p, source["visible"])
    mean = expected_return(p, source["visible"])
    hparent, htrace = entropy_rate(p), entropy_rate(tp)
    record("H06", "An additional irreducible aperiodic example confirms clock-dependent entropy rates.",
           tp == matrix(source["expected_trace"]) and stationary(p) == list(map(Fraction, source["expected_stationary"]))
           and mean == Fraction(source["expected_mean_return_steps"]) and htrace > hparent,
           {"trace": tp, "stationary_parent": stationary(p),
            "parent_bits_per_parent_step": hparent, "trace_bits_per_trace_step": htrace,
            "mean_parent_steps_per_trace_step": mean, "visible_bits_per_parent_step": htrace / float(mean),
            "novelty": "Additional example of an already known result, not a discovery."},
           ["TRACE_COMPUTATION_WORKING", "SWG_LOCAL_ANALYSIS_20261212"])

    base = matrix([["1/2", "1/2"], ["1/2", "1/2"]])
    metrics = []
    for depth in (1, 2, 4, 8):
        padded_p, visible = padded(base, depth)
        tp = trace(padded_p, visible)
        mean = expected_return(padded_p, visible)
        metrics.append({"padding": depth, "trace_unchanged": tp == base,
                        "mean_parent_steps_per_trace_step": mean,
                        "trace_bits_per_trace_step": entropy_rate(tp),
                        "parent_bits_per_parent_step": entropy_rate(padded_p)})
    record("H07", "Hidden padding leaves the visible trace unchanged while increasing actual steps.",
           all(m["trace_unchanged"] and m["mean_parent_steps_per_trace_step"] == m["padding"] for m in metrics),
           {"cases": metrics, "physical_FTL_demonstrated": False}, ["TRACE_COMPUTATION_WORKING"])

    ring = matrix([[int(j == (i + 1) % 8) for j in range(8)] for i in range(8)])
    visible = [0, 4]
    tp, waits = trace(ring, visible), return_times(ring, visible)
    record("H08", "Coarse observations of a local ring do not accelerate its underlying propagation.",
           tp == matrix([[0, 1], [1, 0]]) and waits == [Fraction(4), Fraction(4)],
           {"visible_distance_edges": 4, "naive_edges_per_trace_step": 4,
            "parent_steps_to_cover_distance": waits, "actual_edges_per_parent_step": 1,
            "physical_FTL_demonstrated": False}, ["SWG_LOCAL_ANALYSIS_20261212", "TRACE_COMPUTATION_WORKING"])

    rejected = False
    try:
        trace(matrix([["1/2", "1/2"], ["0", "1"]]), [0])
    except ValueError:
        rejected = True
    record("H09", "A non-returning hidden trap is rejected, never renormalized into a fake trace.",
           rejected, {"trap_rejected": rejected}, ["SWG_LOCAL_ANALYSIS_20261212"])

    p = matrix(fixtures["nested_trace_fixture"]["kernel"])
    visible = fixtures["nested_trace_fixture"]["inner_visible"]
    generated = clock_kernel(p, visible, 1)
    moment = clock_first_moment(p, visible)
    waits = return_times(p, visible)
    ring_half = clock_kernel(ring, [0, 4], Fraction(1, 2))
    record("H10", "A return-time generating matrix retains the hidden clock discarded by a plain trace.",
           generated == trace(p, visible) and [sum(row) for row in moment] == waits
           and ring_half == matrix([[0, "1/16"], ["1/16", 0]]),
           {"K_at_1": generated, "Kprime_at_1": moment, "row_sum_first_moments": [sum(row) for row in moment],
            "independent_return_steps": waits, "ring_K_at_half": ring_half,
            "interpretation": "Mathematical probability-generating extension; no identified physical hidden clock."},
           ["SWG_LOCAL_ANALYSIS_20261212", "TRACE_COMPUTATION_WORKING"])

    source = fixtures["traces_2025_equation_54"]
    x, y = Fraction(source["x"]), Fraction(source["y"])
    p = matrix([[1 - x, x], [y, 1 - y]])
    linear_commute = hitting_times(p, 1)[0] + hitting_times(p, 0)[1]
    geometric_commute = 1 / x + 1 / y
    printed_commute = ((x + y)**2 * (x*x - x*y + x + y)) / (x*x * (x*x - y*y + x + 3*y) * y)
    record("H11", "The displayed Eq. (54) disagrees with direct first-hitting calculations for the stated kernel.",
           linear_commute == geometric_commute == Fraction(source["expected_from_geometric_waits"])
           and printed_commute == Fraction(3240, 259) and printed_commute != linear_commute,
           {"x": x, "y": y, "linear_system_commute": linear_commute,
            "geometric_wait_commute": geometric_commute, "printed_expression_commute": printed_commute,
            "interpretation": "Reproducible displayed-formula discrepancy; request author review, no global refutation claim."},
           ["HOFFMAN_TRACES_2025"])

    def closure(adjacency):
        reach = [list(row) for row in adjacency]
        for i in range(len(reach)):
            reach[i][i] = True
        for k in range(len(reach)):
            for i in range(len(reach)):
                for j in range(len(reach)):
                    reach[i][j] = reach[i][j] or (reach[i][k] and reach[k][j])
        return reach

    state_reach = closure([[j == (i + 1) % 3 for j in range(3)] for i in range(3)])
    event_reach = closure([[j == i + 1 for j in range(10)] for i in range(10)])
    failures = [(i, j) for i in range(3) for j in range(i + 1, 3) if state_reach[i][j] and state_reach[j][i]]
    event_antisymmetric = all(not (event_reach[i][j] and event_reach[j][i])
                              for i in range(10) for j in range(i + 1, 10))
    record("H12", "Reachability on cyclic states is not yet a causal partial order on spacetime events.",
           len(failures) == 3 and event_antisymmetric,
           {"state_reachability_antisymmetry_failures": failures, "event_unwrapping_antisymmetric": event_antisymmetric,
            "interpretation": "A causal embedding requires an additional construction; only the naive state-reachability reading is tested."},
           ["HOFFMAN_TRACES_2025", "SWG_LOCAL_ANALYSIS_20261212"])

    output = {
        "schema_version": "1.0.0", "suite": "hoffman-first-return-audit", "execution_date_utc": datetime.now(timezone.utc).date().isoformat(),
        "classification": "mathematical_replication_only", "physical_FTL_demonstrated": False,
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "code_sha256": {name: hashlib.sha256((root / name).read_bytes()).hexdigest()
                        for name in ("trace_core.py", "run_trace_suite.py")},
        "passed": sum(r["status"] == "PASS" for r in records), "total": len(records), "records": records,
        "limitations": ["Finite rational Markov kernels; no laboratory observations.",
                        "First-return counts are not physical spacetime measurements.",
                        "Passing reproduces stated checks, not all theorems or the conscious-realism interpretation.",
                        "Native-clock entropy comparisons use different time units; raw-step-normalized rates are reported.",
                        "General non-returning/substochastic trace kernels are not implemented; such hidden blocks are rejected."]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"passed": output["passed"], "total": output["total"], "output": str(args.output),
                      "physical_FTL_demonstrated": False}, indent=2))
    if output["passed"] != output["total"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
