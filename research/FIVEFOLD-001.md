# FIVEFOLD-001 — Five capacities, one bounded composition witness

**Status:** experimental branch specimen; no public operator admission.  
**Owner:** Dogram; human-facing FIVEFOLD remains a proposal.  
**Source base:** Dogram main `7ef69b8153aec82eb928a8c80c371921988e4e94`.  
**Date:** 2026-12-23.

## Research question

Can five caller-declared, individually insufficient toy operations be composed into one reproducible finite operation identity, while refusing missing pieces, false transfers, circular proof, or human-worth scoring?

The five labels are **LIVE / MAKE / REPAIR / REMEMBER / BEGIN_AGAIN**. They are *not* measurements of human capacities, nor five-dimensional Euclidean coordinates. The finite-state toy transitions are:

```
need --LIVE--> sustained --MAKE--> made --REPAIR--> repaired
     --REMEMBER--> remembered --BEGIN_AGAIN--> restartable
```

The composed operation `op/fivefold-portable-handoff` represents one shorthand for executing the full declared sequence on a supplied synthetic seed. The new `op/` identity does **not** imply a fundamentally new mathematical primitive, real-world social impact, or executable admission.

## What the code actually tests

- Two supplied toy domains and two different seeds are replayed using the same frozen finite grammar.
- Each one of the five capacities is indispensable to this particular toy route.
- The order matters; repetition or an unknown sixth word does not replace a missing step.
- Both completed traces receive different deterministic artifact digests.
- The successful synthetic trace is lowered into Dogram's existing PHASELIFT-3 `REPEAT -> TRANSFER -> GENERATE` contract, with a declared `PLUS_CO` witness.
- PHASELIFT can classify the candidate locally; `public_operator_admission` remains false.
- A supplied two-generator `Z_12 x Z_18` transverse example reports closure reachability (216 states), **separate** from whether the Fivefold candidate passes. The generator integers are mathematical controls, not asserted mappings from human dimensions.
- A self-referential replay-probe reference is refused by PHASELIFT.

The two domains are labels interpreted by a single algorithm. Thus `TRANSFER` is **synthetic context differentiation**, not independent implementation, behavioral, or historical transfer. The replay probe is a declared reference, not proof of independent outside execution.

## Falsification controls

`tests/test_fivefold.py` checks:
1. full exact five-step composition;
2. five separate omission refusals;
3. reordered-step refusal;
4. duplicate-capacity failure;
5. non-distinct transfer domain refusal;
6. reused-seed refusal;
7. circular-probe refusal;
8. unknown-capacity failure;
9. undeclared field and boolean dimension smuggling refusals;
10. deterministic replay.

Run locally with:

```sh
python -m unittest tests.test_fivefold -v
```

**Test status at authoring:** Not executed in the connected repository. Existing GitHub Actions should not be enabled solely for this experiment. Do not call the specimen green without a test run.

## Candidate integrations

- **MOTIF:** supply independently specified transforms and a second interpreter as a stronger transfer control.
- **LOADOUT:** bind only the five required toy operations under declared authority and read-only execution fences.
- **Static Workshop:** rebuild and replay this operation offline from a pinned source snapshot.
- **Human Terminal:** expose the five human-purpose doors without scoring people.
- **Free Graph / MEMENTO:** preserve a historical trace and the difference between a performed act and an inferred connection.

These are **handoff ideas**, not completed integrations.

## What would upgrade the claim?

1. Independently executable implementations from at least two distinct contexts, not merely different seed labels.
2. Replay receipts from outside this evaluator, each with pinned code, input and version.
3. A positive compositional-surplus demonstration where no base operation or permitted subcomposition already performs the candidate transformation.
4. Negative controls revealing when the supposed new verb is only renaming or packaging.
5. Owner-local admission after review; neither this specimen nor a passing PHASELIFT receipt authorizes public operations.

## Boundary

GRAPH REACHABILITY != HUMAN AGENCY.  
SYNTHETIC PHASELIFT PROMOTE != REAL-WORLD PROMOTION.  
NEW OPERATION NAME != NEW GENERAL CAPABILITY.  
REPLAY != INDEPENDENT VALIDATION.  
CONTRIBUTION != HUMAN WORTH.  
PROPOSAL != AUTHORITY.

The goal is a tiny falsifiable starting point, not a retrospective declaration that FIVEFOLD already exists as a finished system.
