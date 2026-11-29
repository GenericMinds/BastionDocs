---
title: 'M1-01: Persisted active time and timed probe'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: 'bf2b19d2009e6940c3fff5f9fb45ce3457b018da'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionServer/CLAUDE.md'
  - '{project-root}/BastionDocs/specs/world-time.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Bastion lacks shared active time that survives saving and stops when its final eligible player disconnects. Ordinary server timers alone do not provide this contract.

**Approach:** Add a content-layer persisted clock and one disposable timed probe. Prove session transitions, remaining-duration recovery, and single completion without coupling login or saving to gameplay pause.

## Boundaries & Constraints

**Always:** Follow D007: connected in-world ordinary players count, including AFK and connected dead players (owner confirmed); staff-only sessions, character selection and NPCs do not. Count current character access level, not account ownership. Update game state only on the loop. Preserve the last coherent save; distinguish crash rollback from duplicate completion within restored state.

**Never:** Freeze Core.Now, networking, or all timers; change Projects/Server; convert inherited gameplay timers in this story; award items or progression from the probe; replace existing test saves; claim full-world pause or A01–A36 completion.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected behavior | Error handling |
| --- | --- | --- | --- |
| Presence | Two eligible players become one, then zero | Continue once at world rate, then stop immediately on observed disconnect | Duplicate events never double-count |
| Entry/reconnect | Login passes through internal map; reconnect has a new session | Count only established in-world session; stale removal cannot remove replacement | Reconcile actual session identity |
| Non-player presence | Staff, NPC, selection screen, or AFK ordinary player | First three excluded; AFK ordinary included | No idle timeout policy added |
| Save/load | Pending or completed probe in snapshot | Restore elapsed active time and operation ID/state; zero initial sessions; no downtime catch-up | Reject unsupported/corrupt state through normal load failure |
| Probe commands | Start/status via server console | Positive bounded duration; one pending probe; monotonic ID; completion count changes once | Invalid duration or overlapping start leaves state unchanged |

</frozen-after-approval>

## Code Map

Paths are relative to BastionServer. Baseline: `bf2b19d2009e6940c3fff5f9fb45ce3457b018da`.

- `Projects/UOContent/Engines/Player Murder System/PlayerMurderSystem.cs`: GenericPersistence registration in Configure and login/disconnect event patterns.
- `Projects/Server/Serialization/GenericPersistence.cs`, `Projects/Server/World/World.cs`: reuse persistence infrastructure unchanged. Capture clock/state on loop in Serialize() before base.Serialize(); writer serialization is worker-driven. WorldSave event is too late for snapshot capture.
- `Projects/UOContent/Mobiles/PlayerMobile.cs`: PlayerLoginEvent, deletion, map and access-level hooks; add narrowly scoped clock notifications where lifecycle events are insufficient.
- `Projects/Server/Mobiles/Mobile.cs`: Connected precedes internal-map restoration; Disconnected precedes delayed Logout. Read only.
- `Projects/UOContent/Console/ConsoleCommands.cs`: console callbacks marshal through Core.LoopContext.Post; preserve this boundary.
- `Projects/UOContent.Tests/Tests/WorldSaves/SaveStabilityTests.cs`: existing xUnit world/persistence fixtures.

## Tasks & Acceptance

**Execution:**
- [x] `Projects/UOContent/Bastion/Time/ActiveTimeState.cs` — deterministic elapsed-time and probe state machine; explicit sampled monotonic time, validated durations and persisted completion state.
- [x] `Projects/UOContent/Bastion/Time/BastionTimeSystem.cs` — register persistence, capture immutable save payload, reconcile eligible sessions and advance clock on the loop. Restore paused with no live session references.
- [x] `Projects/UOContent/Mobiles/PlayerMobile.cs` — notify map/access/deletion transitions only where needed, preserving existing behavior.
- [x] `Projects/UOContent/Bastion/Time/BastionTimeCommands.cs` — console status/start probe commands, marshalled to loop; use project logging, no player rewards.
- [x] `Projects/UOContent.Tests/Tests/Bastion/ActiveTimeTests.cs` and `BastionTimeIntegrationTests.cs` — test matrix, real lifecycle adapter and serialization round trips, including snapshot boundaries and completed reload.
- [x] `BastionDocs/implementation-artifacts/m1-01-verification.md` — record commands/results, isolated runtime test, remaining coverage; update owning specs/backlog without overstating pause coverage.

**Acceptance Criteria:**
- Given controlled time and session transitions, when ordinary players enter/leave, then elapsed active time equals their union of eligible intervals, not the sum of player durations.
- Given a pending probe, when the last player disconnects and the server saves/restarts, then remaining duration and operation identity survive without consuming empty time.
- Given completed saved state, when loaded and advanced again, then that operation does not complete again.
- Given no eligible players, when an administrator requests status/save and ordinary clients log in, then services remain responsive and the clock resumes correctly.

## Implementation Notes

Implemented the six execution tasks. Evidence and exact limits: [M1-01 verification](m1-01-verification.md). Probe command accepts 1–86,400 integer seconds; the state machine supports millisecond samples. This bound is an engineering choice for the disposable probe. Existing gameplay timers remain untouched.

Review patches completed: single-sample transitions, production worker/file persistence regression, empty-file rejection, and console boundary/dispatch coverage. Final Release build clean; 2,518 tests passed; patched-runtime pending and completed reload checks passed. No findings deferred; rare administrator Player-flag mutation remains a documented low-impact limitation.

## Spec Change Log

## Review Triage Log

| Finding | Verdict | Evidence / disposition |
| --- | --- | --- |
| Blind 1: administrative Player flag edits lack notification | low | Mobile.Player setter has no event; direct administrator mutation can leave eligibility stale. Ordinary creation/session flows keep this flag stable. Reject added polling/engine hooks for this rare administrative transformation; document limitation. |
| Blind 2: second sample may complete without log | low | Reconcile/Remove call Advance then SetActive with another sample; completion between samples bypasses logging. Patch both transitions to use one timestamp through existing paths. |
| Blind 3: production serialization entry point lacks regression test | medium | Tests manually capture; live runtime proves current behavior but not automated regression protection. Patch with production entry-point/pipeline test. |
| Blind 4: empty file / partial-field corruption coverage | medium | GenericPersistence file loader returns for existing zero-length files, silently starting this new system fresh. Patch content override to reject existing empty payload and test it plus truncated payload fields; absent first-run file remains valid. |
| Blind 5: command parsing/dispatch coverage | medium | State tests bypass seconds conversion and console dispatch. Patch command boundary tests with existing loop/console facilities where practical. Live commands are already verified. |
| Edge 1: administrative Player flag edits | low | Same verified Mobile.Player setter behavior as Blind 1. Reject additional machinery for rare administrative transformation; retain explicit limitation. |
| Verification 1: production save entry-point coverage | medium | Filed regression gap accepted: deleting CaptureSnapshot from Serialize() would not fail current tests. Same patch as Blind 3. |
| Verification 2: seconds conversion coverage | medium | Filed regression gap accepted: Start input/conversion is bypassed by all added automated tests. Same patch as Blind 5. |

## Design Notes

Use monotonic deltas, accounting up to a transition before changing eligibility. Persist accumulated duration and probe state, not process timestamps or sessions. A periodic loop timer processes due probes; session/map/access changes settle time immediately. Save workers receive a captured immutable payload and never sample live clock state. Probe completion is a state transition in this payload, not an external exactly-once delivery guarantee.

## Verification

- From BastionServer: `dotnet build ModernUO.slnx -c Release --nologo -v minimal`.
- `dotnet test ModernUO.slnx -c Release --no-build --no-restore --nologo -v minimal`.
- In a new isolated runtime copy, start a probe, connect two ordinary clients, remove one then the last, save/restart, reconnect and observe one completion. Verify status/save while paused. Preserve the earlier M0 snapshots.
