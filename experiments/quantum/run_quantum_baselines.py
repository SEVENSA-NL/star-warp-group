#!/usr/bin/env python3
"""Run five fixed standard-quantum baselines and three invalid-input guards.

Bounded one-pass execution; no external services, hardware or retry loop.
"""

import argparse
import hashlib
import itertools
import json
import os
import platform
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import numpy as np

from quantum_core import I, X, Z, P0, P1, amplitude_damping, amplitude_damping_unitary, channel, choi, dual_channel, max_abs, partial_trace, serial, validate_density, validate_kraus


ROOT = Path(__file__).resolve().parent


def check_stop():
    bases = {ROOT, ROOT.parent, ROOT.parent.parent, Path.cwd().resolve()}
    if os.environ.get("SWG_STOP") == "1" or any((base / name).exists()
            for base in bases for name in ("STOP_RESEARCH", "STOP_SWG")):
        raise SystemExit("Research stopped by SWG_STOP, STOP_RESEARCH or STOP_SWG")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=ROOT / "results" / "quantum_baselines.json")
    args = parser.parse_args()
    if args.output.exists():
        raise SystemExit("Refusing to overwrite an existing output; use the supported replication wrapper")
    check_stop()
    frozen_path = ROOT / "frozen_parameters.json"
    if frozen_path.stat().st_size > 512 * 1024:
        raise SystemExit("Frozen input exceeds the bounded fixture size")
    frozen_bytes = frozen_path.read_bytes()
    frozen = json.loads(frozen_bytes)
    tol = float(frozen["tolerance"])
    gamma = float(Fraction(frozen["parameters"]["amplitude_damping_gamma"]))
    p = float(Fraction(frozen["parameters"]["depolarization_probability"]))
    records = []

    def record(id_, passed, actual, limitations):
        proto = frozen["protocols"][id_]
        records.append({"id": id_, "status": "PASS" if passed else "FAIL", "title": proto["title"],
                        "classification": "standard_quantum_model_baseline", "protocol": proto["protocol"],
                        "expected": proto["expected"], "actual": serial(actual), "tolerance": tol,
                        "deterministic": True, "seed": None, "limitations": limitations,
                        "physical_FTL_demonstrated": False,
                        "provenance": {"source_ids": proto["source_ids"], "parameters": "frozen_parameters.json",
                                       "implementation": "quantum_core.py"}})

    # E023: exact integer enumeration contrasted with a known quantum prediction.
    check_stop()
    local = []
    for a0, a1, b0, b1 in itertools.product((-1, 1), repeat=4):
        s = a0*b0 + a0*b1 + a1*b0 - a1*b1
        local.append({"A0": a0, "A1": a1, "B0": b0, "B1": b1, "S": s})
    singlet = np.array([0, 1, -1, 0], complex) / np.sqrt(2)
    rho = validate_density(np.outer(singlet, singlet.conj()), tol)
    a = [Z, X]
    b = [(Z + X) / np.sqrt(2), (Z - X) / np.sqrt(2)]
    corr = np.array([[np.trace(rho @ np.kron(aa, bb)).real for bb in b] for aa in a])
    quantum_s = float(corr[0,0] + corr[0,1] + corr[1,0] - corr[1,1])
    local_max = max(abs(row["S"]) for row in local)
    record("E023", local_max == 2 and abs(quantum_s + 2*np.sqrt(2)) <= tol,
           {"all_local_deterministic_strategies": local, "local_max_abs_S": local_max,
            "singlet_correlators": corr, "singlet_S": quantum_s, "singlet_abs_S": abs(quantum_s),
            "analytic_quantum_abs_S": 2*np.sqrt(2), "residual": abs(quantum_s + 2*np.sqrt(2))},
           ["State and measurement operators are assumed by standard quantum theory.",
            "No samples or quantum hardware were used; this does not derive quantum theory from trace logic."])

    # E024: local operations and remote marginal; postselection kept explicitly conditional.
    check_stop()
    bell = np.array([1, 0, 0, 1], complex) / np.sqrt(2)
    rho = validate_density(np.outer(bell, bell.conj()), tol)
    bob0 = partial_trace(rho, keep=1)
    hadamard = (X + Z) / np.sqrt(2)
    local_channels = {"hadamard": [hadamard], "nonselective_Z_measurement": [P0,P1],
                      "amplitude_damping": amplitude_damping(gamma)}
    remote = []
    for name, ks in local_channels.items():
        combined = channel(rho, [np.kron(k,I) for k in ks], tol)
        validate_density(combined, tol)
        reduced = validate_density(partial_trace(combined, keep=1), tol)
        remote.append({"alice_operation": name, "bob_state": reduced, "max_abs_change": max_abs(reduced - bob0)})
    branches = []
    average = np.zeros((2,2), complex)
    for outcome, projector in enumerate((P0,P1)):
        k = np.kron(projector,I)
        branch = k @ rho @ k.conj().T
        probability = float(np.trace(branch).real)
        reduced = validate_density(partial_trace(branch / probability, keep=1), tol)
        branches.append({"alice_outcome": outcome, "probability": probability, "conditional_bob_state": reduced,
                         "conditional_change_from_unlabelled_state": max_abs(reduced - bob0)})
        average += probability * reduced
    record("E024", max(row["max_abs_change"] for row in remote) <= tol
           and max_abs(average - bob0) <= tol and min(row["conditional_change_from_unlabelled_state"] for row in branches) > tol,
           {"original_bob_state": bob0, "nonselective_local_channels": remote, "postselected_branches": branches,
            "unlabelled_mixture": average, "mixture_residual": max_abs(average-bob0),
            "outcome_label_required_to_select_remote_subensemble": True},
           ["The conditional subensemble is unavailable remotely without the outcome labels.",
            "Tests these explicit channels; general no-signalling follows from trace preservation, not this finite list alone."])

    # E025: transposition preserves trace but fails complete positivity.
    check_stop()
    depol = lambda m: (1-p)*m + p*np.trace(m)*I/2
    jd = choi(depol)
    jt = choi(lambda m: m.T)
    eigd = np.linalg.eigvalsh(jd)
    eigt = np.linalg.eigvalsh(jt)
    tpd = max_abs(partial_trace(jd, keep=0)-I)
    tpt = max_abs(partial_trace(jt, keep=0)-I)
    expd = np.array([p/2,p/2,p/2,2-3*p/2])
    expt = np.array([-1,1,1,1])
    record("E025", max_abs(eigd-expd)<=tol and max_abs(eigt-expt)<=tol and tpd<=tol and tpt<=tol
           and float(eigd.min())>=-tol and float(eigt.min()) < -tol,
           {"choi_normalization": "unnormalized; trace2 for qubit TP maps", "depolarization_choi": jd,
            "depolarization_choi_eigenvalues": eigd, "depolarization_TP_residual": tpd,
            "depolarization_CP": bool(eigd.min()>=-tol), "transpose_choi": jt,
            "transpose_choi_eigenvalues": eigt, "transpose_TP_residual": tpt,
            "transpose_CP": bool(eigt.min()>=-tol), "transpose_is_not_a_valid_local_quantum_channel": True},
           ["The transpose is a mathematical negative control, not an implemented physical operation.",
            "A trace-preserving map alone is insufficient; complete positivity matters for entangled inputs."])

    # E026: system energy, deliberately no unmodeled claim about total energy.
    check_stop()
    energy = float(Fraction(frozen["parameters"]["energy_excited_level"]))
    h = energy * P1
    dephase = [P0,P1]
    damp = amplitude_damping(gamma)
    hd = dual_channel(h,dephase,tol)
    ha = dual_channel(h,damp,tol)
    initial_energy = float(np.trace(P1@h).real)
    after_d = float(np.trace(channel(P1,dephase,tol)@h).real)
    after_a = float(np.trace(channel(P1,damp,tol)@h).real)
    record("E026", max_abs(hd-h)<=tol and max_abs(ha-(1-gamma)*h)<=tol
           and max_abs(ha-h)>tol and abs(after_d-initial_energy)<=tol
           and abs(after_a-(1-gamma)*energy)<=tol,
           {"H":h,"energy_unit":frozen["parameters"]["energy_unit"],"dephasing_dual_H":hd,
            "dephasing_conservation_residual":max_abs(hd-h),"damping_dual_H":ha,
            "damping_conservation_residual":max_abs(ha-h),"initial_system_energy":initial_energy,
            "dephased_system_energy":after_d,"damped_system_energy":after_a,
            "damping_system_energy_change":after_a-initial_energy,
            "total_energy_balance_evaluated":False,"environment_energy_in_this_record":None},
           ["Only the reduced system Hamiltonian is modeled in this record.",
            "Its lost energy does not establish a violation of energy conservation for system plus environment.",
            "Complete positivity and trace preservation alone do not ensure system-energy conservation."])

    # E027: explicit finite unitary dilation and partial trace, including coherences.
    check_stop()
    spec = frozen["parameters"]["mixed_fixture"]
    mixed = validate_density(np.array(spec["real"])+1j*np.array(spec["imag"]),tol)
    u = amplitude_damping_unitary(gamma)
    unitary_residual=max_abs(u.conj().T@u-np.eye(4))
    outputs=[]
    for name,input_state in (("ground",P0),("excited",P1),("coherent_mixed",mixed)):
        validate_density(input_state,tol)
        joint=u@np.kron(input_state,P0)@u.conj().T
        validate_density(joint,tol)
        reduced=validate_density(partial_trace(joint,keep=0),tol)
        kraus_output=validate_density(channel(input_state,damp,tol),tol)
        outputs.append({"input_name":name,"input_state":input_state,"dilation_output":reduced,
                        "kraus_output":kraus_output,"max_abs_difference":max_abs(reduced-kraus_output)})
    record("E027",unitary_residual<=tol and max(o["max_abs_difference"] for o in outputs)<=tol,
           {"unitary":u,"unitary_residual":unitary_residual,"environment_initial_state":P0,
            "tensor_order":"system tensor environment","outputs":outputs},
           ["This supplies a standard mathematical dilation of amplitude damping.",
            "No claim that this unitary has been engineered in a laboratory; no FTL or Hoffman-theory derivation."])

    # Guards are reported separately: they do not increase the experiment count.
    check_stop()
    guards=[]
    guard_cases=[("G001","Reject a trace-one matrix with a negative eigenvalue",
                  lambda:validate_density(np.diag([1.1,-.1]),tol)),
                 ("G002","Reject an incomplete Kraus family that loses probability",
                  lambda:validate_kraus([np.sqrt(.8)*I],tol)),
                 ("G003","Reject an amplitude-damping probability greater than one",
                  lambda:amplitude_damping(1.1))]
    for id_,purpose,fn in guard_cases:
        rejected=False
        message=None
        try:
            fn()
        except ValueError as exc:
            rejected=True
            message=str(exc)
        guards.append({"id":id_,"status":"PASS" if rejected else "FAIL","purpose":purpose,
                       "invalid_input_rejected":rejected,"message":message})

    check_stop()
    result={"schema_version":"1.0.0","suite":"standard-quantum-baselines",
            "executed_at_utc":datetime.now(timezone.utc).isoformat(),
            "classification":"standard_quantum_model_baselines_not_hoffman_derivation",
            "environment":{"python_version":platform.python_version(),"python_implementation":platform.python_implementation(),
                           "numpy_version":np.__version__,"platform":sys.platform},
            "tolerance":tol,"deterministic":True,"random_seed":None,"execution_attempt":1,
            "automatic_retries":0,"physical_FTL_demonstrated":False,
            "input_sha256":hashlib.sha256(frozen_bytes).hexdigest(),
            "code_sha256":{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                           for name in("quantum_core.py","run_quantum_baselines.py")},
            "experiment_count":len(records),"experiment_pass_count":sum(r["status"]=="PASS" for r in records),
            "guard_count":len(guards),"guard_pass_count":sum(r["status"]=="PASS" for r in guards),
            "records":records,"guards":guards,
            "limitations":["Five deterministic finite-matrix model baselines, not laboratory experiments.",
                           "No derivation of quantum physics from Hoffman's trace theory is attempted or claimed.",
                           "Passing validates these concrete numerical expectations, not new propulsion physics."]}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2,ensure_ascii=False,allow_nan=False)+"\n")
    print(json.dumps({"experiments":f"{result['experiment_pass_count']}/{result['experiment_count']}",
                      "guards":f"{result['guard_pass_count']}/{result['guard_count']}",
                      "physical_FTL_demonstrated":False,"output":str(args.output)},indent=2))
    if result["experiment_pass_count"]!=len(records) or result["guard_pass_count"]!=len(guards):
        raise SystemExit(1)


if __name__=="__main__":
    main()
