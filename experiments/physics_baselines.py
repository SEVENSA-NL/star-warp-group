#!/usr/bin/env python3
"""Deterministic explanatory checks, not a physical warp experiment.

No external dependencies. Units: years, light-years, c=1 unless stated.
Run: python physics_baselines.py --output physics_baseline_results.json
"""

import argparse
import json
import math
from pathlib import Path


def special_relativity_roundtrip(distance_ly, beta):
    if not distance_ly > 0 or not 0 < beta < 1:
        raise ValueError("Require positive one-way distance and 0 < beta < 1")
    earth = 2 * distance_ly / beta
    gamma = 1 / math.sqrt(1 - beta * beta)
    return {"distance_one_way_ly": distance_ly, "speed_c": beta,
            "earth_years": earth, "crew_years": earth / gamma,
            "earth_over_crew": gamma,
            "assumption": "Flat spacetime; instantaneous turnaround; acceleration legs omitted"}


def anti_telephone(speed_c, beta, separation_ly):
    """Two signal legs with equal superluminal speeds in each sender's frame.

    Initial A at x=0, B at x=L+beta*t, emission at t=0.
    Assumes controllable two-way FTL under Lorentz-related sender frames.
    This assumption need not hold for a constrained proposed warp geometry.
    """
    if not speed_c > 1 or not 0 <= beta < 1 or not separation_ly > 0:
        raise ValueError("Require speed > c, 0 <= beta < 1 and positive separation")
    u = speed_c
    receive = separation_ly / (u - beta)
    x_receive = u * receive
    returned = separation_ly * (2 * u - beta * (1 + u * u)) / (u - beta) ** 2
    gamma = 1 / math.sqrt(1 - beta * beta)
    return_time_in_sender_frame = gamma * (returned - receive + beta * x_receive)
    return {"signal_speed_c": u, "relative_speed_c": beta,
            "initial_separation_ly": separation_ly,
            "receive_at_B_earth_years": receive,
            "return_at_A_earth_years": returned,
            "return_leg_duration_in_B_frame_years": return_time_in_sender_frame,
            "closed_loop_condition_beta_above": 2*u/(1+u*u),
            "return_before_emission": returned < 0,
            "interpretation": "Conditional causal inconsistency; not a universal proof against every proposed FTL theory"}


def positive_density_counterexample(beta=0.8):
    # Local orthonormal tetrad, lower-index T_ab=diag(1,-2,0,0).
    if not 0 <= beta < 1:
        raise ValueError("Require 0 <= beta < 1")
    gamma2 = 1 / (1-beta*beta)
    return {"stress_energy_covariant_diag": [1,-2,0,0],
            "metric_diag": [-1,1,1,1],
            "eulerian_energy": 1,
            "boost_beta": beta,
            "boosted_energy": gamma2*(1-2*beta*beta),
            "null_contraction_k_1_1_0_0": -1,
            "interpretation": "Positive T00 in one tetrad does not establish WEC or NEC"}


def ideal_warp_clock_rate(speed_c, profile_at_center=1):
    # ds^2=-dt^2+(dx-v_s*f*dt)^2+dy^2+dz^2 and dx=v_s*dt.
    tau2 = 1-speed_c**2*(1-profile_at_center)**2
    return {"prescribed_speed_c": speed_c,
            "profile_at_center": profile_at_center,
            "proper_time_squared_over_coordinate_time_squared": tau2,
            "proper_time_rate": math.sqrt(tau2) if tau2 >= 0 else None,
            "interpretation": "Metric identity for prescribed Alcubierre center; no source, actuator, or physical realization established"}


def run():
    sr = [special_relativity_roundtrip(4.0, beta) for beta in (0.1,0.5,0.99)]
    at = anti_telephone(2.0, 0.9, 1.0)
    ec = positive_density_counterexample()
    clocks = [ideal_warp_clock_rate(v) for v in (0.5, 1.0, 2.0, 10.0)]
    checks = {
        "SR_earth_over_crew_at_least_one": all(x["earth_over_crew"] >= 1 for x in sr),
        "SR_earth_trip_exceeds_light_roundtrip": all(x["earth_years"] > 8 for x in sr),
        "anti_telephone_return_before_emission": at["return_before_emission"],
        "return_future_directed_in_sender_frame": at["return_leg_duration_in_B_frame_years"] > 0,
        "one_frame_positive_not_WEC": ec["eulerian_energy"] > 0 and ec["boosted_energy"] < 0,
        "null_direction_violates_NEC": ec["null_contraction_k_1_1_0_0"] < 0,
        "ideal_center_equal_clock_rate": all(x["proper_time_rate"] == 1 for x in clocks),
        "anti_telephone_threshold_boundary": abs(anti_telephone(2.0,0.8,1.0)["return_at_A_earth_years"]) < 1e-12,
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    return {"schema_version":"1.0", "claim_level":"analytic_sanity_checks_only",
            "new_physical_discovery":False, "physical_FTL_demonstrated":False,
            "special_relativity_baselines":sr, "conditional_anti_telephone":at,
            "energy_condition_counterexample":ec, "prescribed_warp_clock_identity":clocks,
            "checks":checks, "checks_passed":sum(checks.values())}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.output and args.output.exists():
        raise SystemExit("Refusing to overwrite an existing output; use the supported replication wrapper")
    result = json.dumps(run(), indent=2, allow_nan=False)+"\n"
    if args.output:
        args.output.write_text(result, encoding="utf-8")
    print(result)
