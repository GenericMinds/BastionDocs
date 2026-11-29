# Verification and playtest record

Updated: November 29, 2026.



## Current evidence

Release builds and existing unit tests are recorded in [foundation build baseline](operations/foundation-build.md): server 2,479 tests passed; client 160 passed. Run M0-RUNTIME-001 verified two ordinary clients, shared equipment state after restart, and isolated backup restore; see [runtime evidence](operations/foundation-runtime.md). All [A01–A36 checks](milestones/acceptance.md) remain **Not run**; inherited unit-test results do not satisfy Bastion gameplay acceptance. Tooling evidence is recorded separately in [M0](milestones/m0-foundation.md).

## Record format

For each real run, append a dated record with:

| Field | Required evidence |
| --- | --- |
| Run ID and intent | Stable identifier, A-IDs/system under test, and reason for the run. |
| Environment | Server/client commits, SDK/runtime, configuration, map/asset revision. |
| Initial state | Save snapshot, character state, ordinary or staff access, connected humans. |
| Procedure | Actions another person can repeat, including disconnect/restart boundaries. |
| Expected / actual | Distinct factual statements; never substitute the specification for observation. |
| Result | Pass, fail, blocked, or not run; record partial coverage. |
| Evidence | Relevant logs, screenshots, save references, and exact error messages without credentials. |
| Follow-up | Defect or open decision, affected docs, and later retest reference. |

## First proposed sessions

1. **Foundation:** connect two ordinary clients, change a world object, save/restart, confirm both see the same resulting state.
2. **Fresh Survivor:** inspect start/inventory/skills/resources, obtain food, retreat, and return it without staff advantages.
3. **Shared rescue:** race two interactions, complete one rescue, reconnect/restart, and verify one person and one outcome.
4. **Clock and defense:** disconnect the owner with another player online, then disconnect everyone mid-assault, wait/restart, and verify correct continuation.
5. **Death and recovery:** include nested bags, currency, and protected-item flags; verify inventory loss and valid safe return.
6. **Progression and scarcity:** compare useful repeated work against trivial/manual/automated loops, including relog and restart.

The foundation session is recorded in M0-RUNTIME-001. The remaining sessions are proposed, not executed results. Record enjoyment, clarity of warnings, navigation, and meaningful choices separately from state correctness. Do not mark a feature enjoyable solely because an automated test passes.

## Source and maintenance

Derived from [handoff v0.3](BASTION_CODEX_HANDOFF.md), Sections 14.2–15 and 19. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](decisions.md). Technical reference labels T1–T35 resolve in [technical references](references.md); inherited research claims are not verification of the local checkout.
