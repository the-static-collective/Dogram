import copy
import json
import unittest
from pathlib import Path

from dogram.fivefold import CAPACITIES, evaluate_fivefold, replay

FIXTURE = Path(__file__).parent / "fixtures" / "fivefold-001.json"


class FivefoldTests(unittest.TestCase):
    def load(self):
        return json.loads(FIXTURE.read_text(encoding="utf-8"))

    def test_exact_fivefold_composition_is_synthetic_operator_candidate(self):
        result = evaluate_fivefold(self.load())
        self.assertEqual(result["disposition"], "SUPPORTS_FINITE_SPECIMEN")
        self.assertEqual(result["phaselift"]["disposition"], "PROMOTE")
        self.assertEqual(result["phaselift"]["delta_omega"], ["op/fivefold-portable-handoff"])
        self.assertEqual(result["capacities"], list(CAPACITIES))
        self.assertTrue(result["repeat"]["completed"])
        self.assertTrue(result["transfer"]["completed"])
        self.assertNotEqual(result["repeat"]["artifact_digest"], result["transfer"]["artifact_digest"])
        self.assertFalse(any(result["omission_completion"].values()))
        self.assertEqual(result["transverse"]["closure_reach_count"], 216)
        self.assertFalse(result["public_operator_admission"])
        self.assertFalse(result["real_world_transfer_verified"])
        self.assertIsNone(result["human_worth_assessment"])

    def test_omitting_any_one_of_five_refuses(self):
        for missing in CAPACITIES:
            specimen = self.load()
            specimen["steps"].remove(missing)
            result = evaluate_fivefold(specimen)
            self.assertEqual(result["disposition"], "REFUSE", missing)
            self.assertEqual(result["reason"], "FIVE_CAPACITIES_REQUIRED", missing)

    def test_reordering_even_two_steps_refuses(self):
        specimen = self.load()
        specimen["steps"][0], specimen["steps"][1] = specimen["steps"][1], specimen["steps"][0]
        self.assertEqual(evaluate_fivefold(specimen)["disposition"], "REFUSE")
        self.assertFalse(replay("toy-case", specimen["steps"])["completed"])

    def test_repeated_capacity_cannot_fake_completion(self):
        self.assertFalse(replay("toy-case", ["LIVE"] * 5)["completed"])
        self.assertFalse(replay("toy-case", list(CAPACITIES) + ["LIVE"])["completed"])

    def test_same_domain_is_not_transfer(self):
        specimen = self.load()
        specimen["transfer"]["domain"] = specimen["repeat"]["domain"]
        result = evaluate_fivefold(specimen)
        self.assertEqual(result["reason"], "TRANSFER_CONTEXT_NOT_DISTINCT")

    def test_same_seed_refuses_second_artifact(self):
        specimen = self.load()
        specimen["transfer"]["seed"] = specimen["repeat"]["seed"]
        result = evaluate_fivefold(specimen)
        self.assertEqual(result["reason"], "REPLAY_OR_ABLATION_FAILED")

    def test_circular_probe_cannot_promote(self):
        specimen = self.load()
        specimen["probe_ref"] = "phaselift/receipt-under-construction"
        result = evaluate_fivefold(specimen)
        self.assertEqual(result["disposition"], "REFUSE")
        self.assertIn("CIRCULAR_PROMOTION_PROOF", result["phaselift"]["reason_codes"])

    def test_unknown_step_does_not_become_a_capability(self):
        state = replay("toy-case", ["LIVE", "MAKE", "MAGIC", "REPAIR"])
        self.assertFalse(state["completed"])
        self.assertEqual(state["reason"], "UNKNOWN_CAPACITY")

    def test_invalid_fields_and_type_smuggling_fail_closed(self):
        specimen = self.load()
        specimen["human_score"] = 999
        with self.assertRaisesRegex(ValueError, "SCHEMA_INVALID"):
            evaluate_fivefold(specimen)
        specimen = self.load()
        specimen["transverse"]["m"] = True
        with self.assertRaises(ValueError):
            evaluate_fivefold(specimen)

    def test_deterministic_receipt(self):
        specimen = self.load()
        self.assertEqual(evaluate_fivefold(specimen), evaluate_fivefold(copy.deepcopy(specimen)))


if __name__ == "__main__":
    unittest.main()
