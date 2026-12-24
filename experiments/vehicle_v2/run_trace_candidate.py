#!/usr/bin/env python3
"""T1 fixed latency benchmark. Run only inside the preregistered campaign.

No laboratory data, payload dynamics, or physical trace-to-clock map is used.
The adjacent TRACE_PROTOCOL.json defines the complete fixed numerical domain.
"""

import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path


def as_fraction(pair):
    return Fraction(pair[0], pair[1])


def as_decimal(value):
    return Decimal(value.numerator) / Decimal(value.denominator)


def rational_record(value):
    return {
        "numerator": value.numerator,
        "denominator": value.denominator,
        "seconds": float(value),
    }


def erlang_cdf_decimal(time_s, rate, shape, precision):
    """Finite Erlang CDF, with domain zero supplied by its mathematical law."""
    if time_s <= 0:
        return Decimal(0)
    with localcontext() as context:
        context.prec = precision
        x = Decimal(rate) * as_decimal(time_s)
        term = Decimal(1)
        polynomial = term
        for k in range(1, shape):
            term *= x / Decimal(k)
            polynomial += term
        return Decimal(1) - (-x).exp() * polynomial


def erlang_cdf_positive_tail(time_s, rate, shape, settings):
    """Independent binary64 positive Poisson-tail representation, fixed cap."""
    if time_s <= 0:
        return 0.0
    x = rate * float(time_s)
    term = math.exp(-x) * x ** shape / math.factorial(shape)
    terms = [term]
    for k in range(shape + 1, shape + settings["poisson_tail_term_cap"]):
        term *= x / k
        terms.append(term)
        partial = math.fsum(terms)
        if k > x and term <= settings["poisson_tail_relative_term_stop"] * partial:
            return partial
    raise ArithmeticError("Poisson-tail diagnostic exceeded its preregistered cap")


def signal_cdf(time_s, rate, shape, precision, front, causal, release, present):
    if not present:
        return Decimal(0)
    elapsed = time_s - release - (front if causal else Fraction(0))
    return erlang_cdf_decimal(elapsed, rate, shape, precision)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists; registered results must not be overwritten")

    here = Path(__file__).resolve().parent
    protocol_path = here / "TRACE_PROTOCOL.json"
    protocol_bytes = protocol_path.read_bytes()
    protocol = json.loads(protocol_bytes)
    n = protocol["n_links"]
    distance = as_fraction(protocol["distance_per_link_m"])
    c = protocol["c_m_per_s"]
    rates = protocol["rates_per_s"]
    numerical = protocol["numerics"]
    precision = numerical["decimal_precision"]
    tolerance = numerical["absolute_agreement_tolerance"]
    front = n * distance / c
    release = as_fraction(protocol["intervention"]["delayed_release_s"])
    if n <= 0 or distance <= 0 or c <= 0 or not rates or any(r <= 0 for r in rates):
        raise ValueError("The registered model requires positive length, rate and link count")
    grid = sorted(
        [(row["label"], as_fraction(row["front_multiple"]) * front +
          as_fraction(row["offset_s"])) for row in protocol["time_grid"]],
        key=lambda item: item[1],
    )

    records = []
    raw = []
    mean_records = []
    laplace_records = []
    release_records = []
    off_records = []
    for rate in rates:
        for label, time_s in grid:
            naive = erlang_cdf_decimal(time_s, rate, n, precision)
            causal = erlang_cdf_decimal(time_s - front, rate, n, precision)
            independent_naive = erlang_cdf_positive_tail(time_s, rate, n, numerical)
            independent_causal = erlang_cdf_positive_tail(time_s - front, rate, n, numerical)
            raw.append((rate, time_s, naive, causal, independent_naive, independent_causal))
            records.append({
                "rate_per_s": rate,
                "time_label": label,
                "time_s": rational_record(time_s),
                "relation_to_front": "before" if time_s < front else
                    ("at" if time_s == front else "after"),
                "naive_cdf_decimal": str(naive),
                "causal_cdf_decimal": str(causal),
                "naive_cdf": float(naive),
                "causal_cdf": float(causal),
                "naive_cdf_independent": independent_naive,
                "causal_cdf_independent": independent_causal,
            })
            for causal_mode, expected in ((False, naive), (True, causal)):
                translated = signal_cdf(time_s + release, rate, n, precision,
                    front, causal_mode, release, True)
                release_records.append({
                    "rate_per_s": rate, "time_label": label,
                    "model": "causal" if causal_mode else "naive",
                    "translation_exact_in_decimal": translated == expected,
                })
                off = signal_cdf(time_s, rate, n, precision, front,
                    causal_mode, Fraction(0), False)
                off_records.append(off)

        mean_naive = Fraction(n, rate)
        mean_causal = front + mean_naive
        mean_records.append({
            "rate_per_s": rate,
            "mean_naive_s": rational_record(mean_naive),
            "mean_causal_s": rational_record(mean_causal),
            "mean_shift_s": rational_record(mean_causal - mean_naive),
            "hard_causal_front_s": rational_record(front),
            "light_time_over_naive_mean": float(front / mean_naive),
            "light_time_over_causal_mean": float(front / mean_causal),
            "warning": "Mean ratios are not operational information-front speed measurements.",
        })
        with localcontext() as context:
            context.prec = precision
            s = Decimal(numerical["laplace_s_per_s"])
            rate_dec = Decimal(rate)
            hold_transform = rate_dec / (rate_dec + s)
            naive_transform = hold_transform ** n
            one_link_flight = (-s * as_decimal(distance / c)).exp()
            causal_transform = (one_link_flight * hold_transform) ** n
            observed_ratio = causal_transform / naive_transform
            expected_ratio = (-s * as_decimal(front)).exp()
            laplace_records.append({
                "rate_per_s": rate,
                "s_per_s": int(s),
                "naive_transform_decimal": str(naive_transform),
                "causal_transform_decimal": str(causal_transform),
                "observed_ratio_decimal": str(observed_ratio),
                "expected_ratio_decimal": str(expected_ratio),
                "absolute_error": float(abs(observed_ratio - expected_ratio)),
            })

    checks = []

    def check(name, passed, scope):
        checks.append({"id": name, "passed": bool(passed), "scope": scope})

    check("C01_probability_bounds",
          all(0 <= row[2] <= 1 and 0 <= row[3] <= 1 for row in raw),
          "Canonical CDF domain on the fixed grid; no clipping")
    max_error = max(max(abs(float(row[2]) - row[4]), abs(float(row[3]) - row[5]))
                    for row in raw)
    check("C02_independent_cdf_agreement", max_error <= tolerance,
          "Two numerical representations; not a universal interval certificate")
    early = [row for row in raw if 0 < row[1] < front]
    check("C03_naive_positive_before_front", bool(early) and all(row[2] > 0 for row in early),
          "Demonstrates the instantaneous-jump model artifact")
    check("C04_causal_zero_before_front", all(row[3] == 0 for row in raw if row[1] < front),
          "Exact transition support supplied by d/c in every link law")
    at_front = [row for row in raw if row[1] == front]
    check("C05_causal_zero_at_front", len(at_front) == len(rates) and
          all(row[3] == 0 for row in at_front), "No point mass at zero exponential holding time")
    after_front = [row for row in raw if row[1] > front]
    check("C06_causal_positive_after_front", bool(after_front) and
          all(row[3] > 0 for row in after_front), "Positive control for nonzero response")
    monotonic = True
    for rate in rates:
        rate_rows = [row for row in raw if row[0] == rate]
        for previous, following in zip(rate_rows, rate_rows[1:]):
            monotonic = monotonic and previous[2] <= following[2] and previous[3] <= following[3]
    check("C07_cdf_monotonicity", monotonic, "Fixed-grid distribution consistency")

    graph = protocol["graph"]
    expected_graph = [[i, i + 1] for i in range(n)]
    check("C08_same_embedded_destination", graph == expected_graph and
          protocol["visible_states"] == [0, n] and
          protocol["hidden_states"] == list(range(1, n)) and all(rate > 0 for rate in rates),
          "Structural certificate: both finite-wait constructions reach the same endpoint with probability one")
    check("C09_exact_mean_shift", all((front + Fraction(n, rate)) - Fraction(n, rate) == front
          for rate in rates), "Exact rational identity E[Tc]-E[T0]=D/c")
    check("C10_rate_cannot_move_hard_front", all(
          erlang_cdf_decimal(front - front, rate, n, precision) == 0 and
          erlang_cdf_decimal(Fraction(1, 1000000000), rate, n, precision) > 0
          for rate in rates), "Preset rate changes the holding law, not minimum flight time")
    check("C11_sender_off_has_no_signal", all(value == 0 for value in off_records),
          "Ideal signal-only null; detector background is outside this model")
    before_release = all(signal_cdf(release / 2, rate, n, precision, front,
        causal_mode, release, True) == 0 for rate in rates for causal_mode in (False, True))
    check("C12_local_release_time_translation", before_release and all(
          row["translation_exact_in_decimal"] for row in release_records),
          "Local release shifts the complete response, with no change to remote rate parameters")
    check("C13_independent_laplace_shift", all(row["absolute_error"] <= tolerance
          for row in laplace_records), "Per-link transform product versus total flight-time factor")
    baseline = protocol["baseline_rate_per_s"]
    check("C14_mean_proxy_does_not_establish_front",
          front / Fraction(n, baseline) > 1 and front / (front + Fraction(n, baseline)) < 1,
          "A mean transit proxy can suggest an artificial gain while failing physical support requirements")
    if [row["id"] for row in checks] != protocol["checks"]:
        raise ValueError("Implementation and registered control list differ")

    passed = all(row["passed"] for row in checks)
    output = {
        "schema_version": "1.0",
        "campaign_id": protocol["campaign_id"],
        "protocol_id": protocol["protocol_id"],
        "candidate_id": "T1",
        "status": "PASS" if passed else "FAIL",
        "classification": protocol["classification"],
        "physical_ftl_demonstrated": False,
        "laboratory_experiment": False,
        "independent_physical_replication": False,
        "physical_trace_clock_calibration": False,
        "total_path_length_m": {"numerator": (n * distance).numerator,
                                "denominator": (n * distance).denominator},
        "reference_front_s": rational_record(front),
        "delayed_release_s": rational_record(release),
        "fixed_rate_time_records": len(records),
        "control_count": len(checks),
        "controls_passed": sum(row["passed"] for row in checks),
        "maximum_independent_cdf_error": max_error,
        "cdf_records": records,
        "means": mean_records,
        "laplace_records": laplace_records,
        "release_translation_records": release_records,
        "checks": checks,
        "provenance": {
            "runner": Path(__file__).name,
            "runner_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
            "protocol": protocol_path.name,
            "protocol_sha256": hashlib.sha256(protocol_bytes).hexdigest(),
        },
        "limitations": [
            "No apparatus, measured clock map, material source, or payload has been modeled.",
            "Decimal and binary64 agreement is not a formal interval certificate.",
            "Exact front is conditional on the declared local minimum-time law.",
            "Unknown physics is not excluded by assuming ordinary local flight times.",
            "A mathematical coarse-graining equivalence does not supply an actuator."
        ],
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(output, handle, indent=2, allow_nan=False)
        handle.write("\n")
    print(json.dumps({"status": output["status"], "candidate_id": "T1",
        "controls_passed": output["controls_passed"], "control_count": len(checks),
        "rate_time_records": len(records), "physical_ftl_demonstrated": False}))
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
