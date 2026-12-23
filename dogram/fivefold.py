"""FIVEFOLD-001: bounded synthetic five-capacity composition witness.

This is not a human agency score, 5D geometry engine, discovery system, or
public operator admission. Its five labels name a toy sequential grammar.
"""
from __future__ import annotations

from typing import Any

from .canonical import sha256_json
from .phaselift import evaluate_phaselift
from .transverse import analyze_transverse

SCHEMA = "dogram.fivefold.specimen/v0"
CAPACITIES = ("LIVE", "MAKE", "REPAIR", "REMEMBER", "BEGIN_AGAIN")
STATES = ("need", "sustained", "made", "repaired", "remembered", "restartable")
BASE_OPS = tuple("op/" + capacity.lower().replace("_", "-") for capacity in CAPACITIES)
PENDING_RECEIPT = "phaselift/receipt-under-construction"


def replay(seed: str, steps: list[str]) -> dict[str, Any]:
    """Execute the frozen finite grammar, without external effects."""
    if not isinstance(seed, str) or not seed:
        raise ValueError("INVALID_SEED")
    if not isinstance(steps, list) or any(not isinstance(s, str) for s in steps):
        raise ValueError("INVALID_STEPS")

    state = STATES[0]
    trace = [state]
    reason = None
    for step in steps:
        if step not in CAPACITIES:
            reason = "UNKNOWN_CAPACITY"
            break
        position = CAPACITIES.index(step)
        if state != STATES[position]:
            reason = "PRECONDITION_MISMATCH"
            break
        state = STATES[position + 1]
        trace.append(state)
    completed = reason is None and len(steps) == len(CAPACITIES) and state == STATES[-1]
    return {
        "seed": seed,
        "state": state,
        "trace": trace,
        "completed": completed,
        "reason": reason,
        "artifact_digest": sha256_json({"seed": seed, "trace": trace}) if completed else None,
    }


def _valid_case(value: Any) -> bool:
    return (
        isinstance(value, dict)
        and set(value) == {"domain", "seed"}
        and isinstance(value["domain"], str)
        and bool(value["domain"])
        and isinstance(value["seed"], str)
        and bool(value["seed"])
    )


def _trial(role: str, candidate: str, digest: str, domain: str,
           carrier: str, trial_id: str, output_ref: str) -> dict[str, Any]:
    return {
        "schema": "dogram.phaselift.trial/v0",
        "role": role,
        "trial_id": trial_id,
        "receipt_id": "receipt/" + trial_id,
        "candidate_ref": candidate,
        "candidate_digest": digest,
        "context_fingerprint": {"domain": domain, "carrier_kind": carrier},
        "distinct_from": None,
        "input_refs": ["input/" + trial_id],
        "output_refs": [output_ref],
        "transformation_id": "transform/fivefold-sequential-handoff",
        "transformation_version": 1,
        "composition_witnesses": [],
        "omega_before": list(BASE_OPS),
        "generated_operations": [],
        "provenance_refs": ["synthetic-source/" + trial_id],
        "residuals": [],
    }


def evaluate_fivefold(specimen: dict[str, Any]) -> dict[str, Any]:
    """Inspect a finite claimed composition with explicit hostile controls.

    A PHASELIFT PROMOTE is a *local synthetic* classification, not public
    operator admission, independent historical evidence, or a real-world lift.
    """
    if not isinstance(specimen, dict) or set(specimen) != {
        "schema", "candidate_id", "operation_id", "steps", "repeat",
        "transfer", "probe_ref", "transverse",
    } or specimen.get("schema") != SCHEMA:
        raise ValueError("SCHEMA_INVALID")

    steps = specimen["steps"]
    if not isinstance(steps, list) or steps != list(CAPACITIES):
        return {"disposition": "REFUSE", "reason": "FIVE_CAPACITIES_REQUIRED",
                "public_operator_admission": False}
    if not _valid_case(specimen["repeat"]) or not _valid_case(specimen["transfer"]):
        raise ValueError("INVALID_CASE")
    if specimen["repeat"]["domain"] == specimen["transfer"]["domain"]:
        return {"disposition": "REFUSE", "reason": "TRANSFER_CONTEXT_NOT_DISTINCT",
                "public_operator_admission": False}
    candidate = specimen["candidate_id"]
    operation = specimen["operation_id"]
    probe = specimen["probe_ref"]
    if (
        not isinstance(candidate, str) or not candidate
        or not isinstance(operation, str) or not operation.startswith("op/")
        or operation in BASE_OPS
        or not isinstance(probe, str) or not probe
    ):
        raise ValueError("INVALID_OPERATOR_IDENTITY")

    repeat = replay(specimen["repeat"]["seed"], steps)
    transfer = replay(specimen["transfer"]["seed"], steps)
    omissions = {
        capacity: replay(specimen["repeat"]["seed"], [
            item for item in steps if item != capacity
        ])["completed"]
        for capacity in CAPACITIES
    }
    if (not repeat["completed"] or not transfer["completed"]
            or any(omissions.values())
            or repeat["artifact_digest"] == transfer["artifact_digest"]):
        return {"disposition": "REFUSE", "reason": "REPLAY_OR_ABLATION_FAILED",
                "public_operator_admission": False}

    transverse_spec = specimen["transverse"]
    if (not isinstance(transverse_spec, dict)
            or set(transverse_spec) != {"m", "n", "generators"}
            or not isinstance(transverse_spec["generators"], list)):
        raise ValueError("INVALID_TRANSVERSE")
    analysis = analyze_transverse(
        transverse_spec["m"], transverse_spec["n"],
        tuple(transverse_spec["generators"]),
    )

    digest = sha256_json(specimen)
    a = _trial("REPEAT", candidate, digest, specimen["repeat"]["domain"],
               "toy-ordered-trace", "fivefold-repeat", "artifact/repeat")
    b = _trial("TRANSFER", candidate, digest, specimen["transfer"]["domain"],
               "toy-ordered-trace", "fivefold-transfer", "artifact/transfer")
    b["distinct_from"] = {
        "trial_ref": a["trial_id"],
        "dimensions": ["domain"],
    }
    c = _trial("GENERATE", candidate, digest, "composition",
               "toy-ordered-trace", "fivefold-generate", "artifact/fivefold-output")
    c["input_refs"] = ["artifact/first-two", "artifact/remaining-three"]
    c["composition_witnesses"] = [{
        "left_ref": "artifact/first-two",
        "right_ref": "artifact/remaining-three",
        "output_ref": "artifact/fivefold-output",
        "verb_id": "verb/fivefold-compose",
        "phase": "PLUS_CO",
        "left_capability_refs": list(BASE_OPS[:2]),
        "right_capability_refs": list(BASE_OPS[2:]),
        "output_capability_refs": list(BASE_OPS) + [operation],
        "surplus_capability_refs": [operation],
    }]
    c["generated_operations"] = [{
        "operation_id": operation,
        "operation_version": 1,
        "input_kinds": list(CAPACITIES),
        "output_kind": "synthetic-portable-handoff",
        "derivation_refs": ["artifact/fivefold-output", "receipt/fivefold-generate"],
        "replay_probe_ref": probe,
    }]
    phase_spec = {
        "schema": "dogram.phaselift.specimen/v0",
        "candidate_id": candidate,
        "candidate_version": 1,
        "trials": [a, b, c],
    }
    result, receipt = evaluate_phaselift(phase_spec)
    supported = result["disposition"] == "PROMOTE" and result["delta_omega"] == [operation]
    return {
        "disposition": "SUPPORTS_FINITE_SPECIMEN" if supported else "REFUSE",
        "reason": None if supported else "PHASELIFT_NOT_PROMOTED",
        "capacities": list(CAPACITIES),
        "generated_operation": operation if supported else None,
        "repeat": repeat,
        "transfer": transfer,
        "omission_completion": omissions,
        "transverse": analysis.to_data(),
        "phaselift": result,
        "phaselift_receipt": receipt,
        "public_operator_admission": False,
        "human_worth_assessment": None,
        "real_world_transfer_verified": False,
    }


__all__ = ["CAPACITIES", "replay", "evaluate_fivefold"]
