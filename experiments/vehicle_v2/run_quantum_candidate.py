#!/usr/bin/env python3
"""One fixed, auditable Q1 model screen. Standard library only; no apparatus.

Run only after the parent has recorded the frozen protocol and code hashes.
Only --output is accepted: physical inputs are in QUANTUM_PROTOCOL.json.
The output is created exclusively, so an existing result is never overwritten.
"""

import argparse
import hashlib
import json
import math
from pathlib import Path
import sys


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def simpson_average(fn, width, intervals):
    """Independent numerical integral on [-width/2,width/2] / width."""
    if width <= 0 or intervals < 2 or intervals % 2:
        raise ValueError("Positive width and an even interval count are required")
    start = -width / 2.0
    step = width / intervals
    values = [fn(start), fn(start + width)]
    values.extend((4.0 if j % 2 else 2.0) * fn(start + j * step)
                  for j in range(1, intervals))
    return math.fsum(values) / (3.0 * intervals)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Output already exists; registered results must not be overwritten")
    protocol_path = Path(__file__).with_name("QUANTUM_PROTOCOL.json")
    protocol_bytes = protocol_path.read_bytes()
    p = json.loads(protocol_bytes)
    if p.get("schema_version") != "star-warp-quantum-protocol-v1":
        raise ValueError("Unexpected protocol schema")
    f = p["fixed_inputs"]
    h = float(f["planck_constant_J_s"])
    c = float(f["speed_of_light_m_s"])
    wavelength = float(f["wavelength_m"])
    volume = float(f["normalization_volume_m3"])
    periods_in_box = f["longitudinal_box_wavelengths"]
    rs = f["r_values"]
    phase_count = f["phase_samples"]
    intervals = f["simpson_subintervals"]
    tol = float(f["dimensionless_absolute_tolerance"])
    if not (h > 0 and c > 0 and wavelength > 0 and volume > 0 and tol > 0):
        raise ValueError("Positive finite SI parameters and tolerance are required")
    if not all(math.isfinite(x) for x in (h, c, wavelength, volume, tol, *rs)):
        raise ValueError("All numeric parameters must be finite")
    if not isinstance(periods_in_box, int) or periods_in_box <= 0:
        raise ValueError("The periodic box must have a positive integer wavelength count")
    if phase_count < 4 or phase_count % 4 or intervals < 2 or intervals % 2:
        raise ValueError("Phase grid must divide by four; Simpson count must be even")
    if any(r < 0 or r > 2 for r in rs) or rs != [0.0, 0.5, 1.0, 2.0]:
        raise ValueError("Only the frozen squeeze-parameter cases are allowed")

    photon_energy = h * c / wavelength
    density_unit = photon_energy / volume
    optical_period = wavelength / c
    omega = 2.0 * math.pi / optical_period
    length = periods_in_box * wavelength
    area = volume / length
    checks = []

    def check(name, passed, diagnostic=None):
        checks.append({"name": name, "passed": bool(passed), "diagnostic": diagnostic})

    def close(name, actual, expected):
        residual = actual - expected
        check(name, math.isfinite(residual) and abs(residual) <= tol,
              {"actual_dimensionless": actual, "expected_dimensionless": expected,
               "residual_dimensionless": residual, "absolute_tolerance": tol})

    rows = []
    for r in rs:
        label = "r=" + str(r)
        n = math.sinh(r) ** 2
        m = math.sinh(r) * math.cosh(r)
        umin = n - m
        umax = n + m
        variance_squeezed = math.exp(-2.0 * r)
        variance_antisqueezed = math.exp(2.0 * r)
        values = [n - m * math.cos(4.0 * math.pi * j / phase_count)
                  for j in range(phase_count)]
        phase_mean = math.fsum(values) / phase_count
        mode_energy = photon_energy * n
        fake_whole_box_energy = density_unit * umin * volume
        negative_fraction = 0.0 if r == 0 else math.acos(math.tanh(r)) / math.pi
        negative_interval = 0.0 if r == 0 else math.acos(math.tanh(r)) / omega

        close(label + ": occupation double-angle identity", n, 0.5 * (math.cosh(2 * r) - 1))
        close(label + ": minimum exponential identity", umin, 0.5 * math.expm1(-2 * r))
        close(label + ": maximum exponential identity", umax, 0.5 * math.expm1(2 * r))
        close(label + ": phase mean", phase_mean, n)
        close(label + ": phase-grid minimum", min(values), umin)
        close(label + ": phase-grid maximum", max(values), umax)
        close(label + ": ideal quadrature product", variance_squeezed * variance_antisqueezed, 1.0)
        check(label + ": nonnegative full-mode energy", mode_energy >= 0.0,
              {"joules": mode_energy})
        check(label + ": fixed-mode negative lower bound", umin >= -0.5 - tol,
              {"minimum_in_photon_density_units": umin, "bound": -0.5})
        if r == 0:
            check(label + ": exact vacuum null", all(v == 0.0 for v in values)
                  and mode_energy == 0.0 and variance_squeezed == 1.0
                  and variance_antisqueezed == 1.0)
        else:
            check(label + ": negative patch and positive global energy", umin < 0 and mode_energy > 0)
            check(label + ": local minimum is not full-box energy", fake_whole_box_energy < 0 < mode_energy)
        close(label + ": phase flip swaps extrema", n - m * math.cos(math.pi), umax)

        # A periodic-box spatial integral reduces to the integral over one
        # wavelength. This integrates u(z) directly, separately from the grid.
        spatial_mean = simpson_average(
            lambda x: n - m * math.cos(4 * math.pi * x), 1.0, intervals)
        close(label + ": direct spatial integral per wavelength", spatial_mean, n)

        window_rows = []
        for w in f["time_windows"]:
            width = (float(w["seconds"]) if "seconds" in w
                     else float(w["optical_periods"]) * optical_period)
            if width < 0 or not math.isfinite(width):
                raise ValueError("Window width must be finite and nonnegative")
            arg = omega * width
            direct_sinc = 1.0 if width == 0 else math.sin(arg) / arg
            if w["exact_sinc_zero"]:
                if "optical_periods" not in w or (2 * w["optical_periods"]) % 1 != 0:
                    raise ValueError("Exact zero only applies to positive integer half-periods")
                if width == 0:
                    raise ValueError("A zero-width window has sinc=1")
                sinc = 0.0
            else:
                sinc = direct_sinc
            phase_zero_average = n - m * sinc
            optimized_minimum = n - m * abs(sinc)
            numeric_mean = None
            if w["independent_simpson_check"]:
                # Integrate in units of optical periods to keep SI scales out
                # of the quadrature. The full width is dimensionless here.
                width_periods = width / optical_period
                numeric_mean = simpson_average(
                    lambda t: n - m * math.cos(4 * math.pi * t),
                    width_periods, intervals)
                close(label + ": window integral " + w["id"], numeric_mean, phase_zero_average)
            if w["exact_sinc_zero"]:
                close(label + ": exact averaged interference removal " + w["id"], phase_zero_average, n)
            if w["id"] == "one_nanosecond":
                check(label + ": nanosecond averaged minimum nonnegative", optimized_minimum >= -tol,
                      {"minimum_in_photon_density_units": optimized_minimum})
            window_rows.append({
                "window_id": w["id"], "full_width_s": width,
                "sinc_used": sinc, "direct_float_sinc_diagnostic": direct_sinc,
                "sinc_zero_is_analytic": w["exact_sinc_zero"],
                "phase_zero_average_J_m3": density_unit * phase_zero_average,
                "phase_optimized_minimum_J_m3": density_unit * optimized_minimum,
                "independent_simpson_mean_in_photon_density_units": numeric_mean
            })

        rows.append({
            "r": r, "occupation_number": n,
            "squeezed_variance_ratio": variance_squeezed,
            "antisqueezed_variance_ratio": variance_antisqueezed,
            "minimum_energy_density_J_m3": density_unit * umin,
            "maximum_energy_density_J_m3": density_unit * umax,
            "phase_mean_energy_density_J_m3": density_unit * phase_mean,
            "spatial_mean_energy_density_J_m3": density_unit * spatial_mean,
            "analytic_full_mode_energy_J": mode_energy,
            "numeric_spatial_integral_energy_J": density_unit * spatial_mean * volume,
            "invalid_local_minimum_times_full_volume_J": fake_whole_box_energy,
            "strictly_negative_phase_fraction": negative_fraction,
            "duration_of_each_negative_interval_s": negative_interval,
            "negative_intervals_per_optical_period": 0 if r == 0 else 2,
            "time_windows": window_rows
        })

    probe = f["truncated_commutator_probe"]
    if probe["equal_time"] is not True:
        raise ValueError("The frozen locality scope probe is equal-time")
    separation = probe["separation_wavelengths"]
    commutator_coefficient = math.sin(2.0 * math.pi * separation)
    check("truncated one-mode equal-time commutator is nonzero",
          abs(commutator_coefficient) > tol,
          {"separation_m": separation * wavelength,
           "coefficient_of_2iC_squared": commutator_coefficient,
           "meaning": "Incomplete local-field algebra, not physical faster-than-light signalling"})
    check("complete apparatus and FTL are explicitly not inferred", True)
    passed = all(item["passed"] for item in checks)
    result = {
        "schema_version": "star-warp-quantum-result-v1",
        "protocol_id": p["protocol_id"], "candidate_id": p["candidate_id"],
        "evidence_type": "analytic_model_screen_with_numerical_consistency_controls",
        "status": "PASS_MODEL_CONTROLS" if passed else "FAIL_MODEL_CONTROLS",
        "protocol_sha256": sha256(protocol_bytes),
        "runner_sha256": sha256(Path(__file__).read_bytes()),
        "units": "SI, except dimensionless explicitly marked quantities",
        "constants_and_geometry": {
            "h_J_s": h, "c_m_s": c, "wavelength_m": wavelength,
            "normalization_volume_m3": volume, "photon_energy_J": photon_energy,
            "single_photon_density_J_m3": density_unit,
            "fixed_mode_local_lower_bound_J_m3": -0.5 * density_unit,
            "optical_period_s": optical_period, "omega_rad_s": omega,
            "periodic_box_length_m": length, "periodic_box_transverse_area_m2": area,
            "geometry_is_material_cavity": False
        },
        "cases": rows,
        "checks": checks,
        "checks_passed": sum(item["passed"] for item in checks),
        "checks_total": len(checks),
        "resource_ledger": {
            "mode_energy": "computed for the ideal prepared mode only",
            "pump_preparation_energy_J": None,
            "walls_crystal_support_energy_J": None,
            "local_oscillator_detector_energy_J": None,
            "lost_energy_and_heat_J": None,
            "complete_apparatus_energy_J": None,
            "finite_causal_preparation_dynamics": None,
            "payload_coupling": None,
            "null_means": "unknown; never zero or passed"
        },
        "admission_decision": p["decision_rule"],
        "physical_measurements_performed": False,
        "independent_external_replication_performed": False,
        "physical_FTL_demonstrated": False,
        "new_anomaly_demonstrated": False,
        "complete_apparatus_source": False,
        "known_physics_control_only": True,
        "scope_limitations": [
            "Finite periodic normalization box is not a closed cavity, pump, walls and detector apparatus.",
            "The minimum belongs to one fixed mode and inertial phase sampling, not every quantum state or observer.",
            "The rectangular-window diagnostic is not a general quantum-energy-inequality proof.",
            "A single-mode field truncation does not establish microcausality or local controllability.",
            "A homodyne variance result alone is not a direct measurement of instantaneous local stress-energy.",
            "No metric, curvature, gravitational upper bound, vehicle clock ratio or payload transport is inferred.",
            "Passing controls certifies the implemented calculation only, not a novel effect or physical device."
        ]
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("x", encoding="utf-8") as handle:
        json.dump(result, handle, indent=2, allow_nan=False)
        handle.write("\n")
    print(json.dumps({"status": result["status"], "checks_passed": result["checks_passed"],
                      "checks_total": result["checks_total"], "output": str(args.output),
                      "A": p["decision_rule"]["A"], "B": p["decision_rule"]["B"]}))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
