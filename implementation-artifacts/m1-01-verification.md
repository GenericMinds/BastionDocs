# M1-01 verification

Recorded November 29, 2026 against server baseline `bf2b19d2009e6940c3fff5f9fb45ce3457b018da` with M1-01 recorded in local server commit `64180becf35b3a0c79a23de2378b9c982cf7fc7a`. Scope: persisted active time and one disposable timed probe. No full-world pause or A01–A36 completion is claimed.

## Implementation

- `ActiveTimeState` consumes explicit monotonic millisecond samples and accounts for the union of eligible intervals. It persists elapsed duration, operation ID, pending/completed state, remaining duration, and completion count. Invalid or overlapping starts do not mutate state. Probe command duration is bounded to 1–86,400 integer seconds; this is a disposable-test engineering limit, not gameplay balance.
- `BastionTimeSystem` registers normal `GenericPersistence`, captures an immutable payload on the game loop before worker serialization, and restores with no live sessions. Unsupported versions, truncated input, and invalid state fail deserialization through the existing load path.
- Connected/disconnected events and narrow PlayerMobile map/access/deletion hooks reconcile the actual current session. Ordinary connected in-world characters count, including AFK and dead characters. Current character access governs eligibility, including ordinary characters owned by staff accounts. Internal-map/selection, staff characters, and NPCs do not count.
- `bastion-time` and `bastion-probe <seconds>` marshal console requests onto the loop and use project logging. A recurring 250 ms loop timer checks the probe; lifecycle transitions and saves settle elapsed time immediately. No rewards, inherited gameplay timer changes, or `Projects/Server` edits.

## Build and automated checks

Run from `BastionServer`:

```powershell
dotnet build ModernUO.slnx -c Release --nologo -v minimal
dotnet test ModernUO.slnx -c Release --no-build --no-restore --nologo -v minimal
dotnet test Projects/UOContent.Tests/UOContent.Tests.csproj -c Release --no-restore --nologo -v minimal --filter FullyQualifiedName~Bastion
```

Release build: **passed**, zero warnings/errors. Final full tests: **1,109 Server + 1,409 UOContent passed**, zero failed/skipped (2,518 total). The 39 new Bastion cases passed. Parent repeated the full Release build and suites after the review fixes; targeted integration coverage also passed all 26 cases. Initial test attempts exposed fixture omissions (account/security setup and Player flag), corrected before the final runs.

Coverage includes interval union, paused duration, invalid/overlapping starts, signed monotonic-counter wrap, pending/completed restoration, corrupt state, actual Mobile/NetState transitions, internal-map reconnect restoration, staff-account ordinary-character eligibility, character access/map/deletion changes, ghost/idle presence, duplicate and stale notifications, immutable captured payload despite subsequent live completion, unsupported version, and truncation. `git diff --check` passed in both repositories.

## Isolated runtime: M1-TIME-001

New disposable runtime: workspace `.local/m1-active-time`. Fresh Release binaries/Data/Configuration were copied there, with Saves copied from frozen `.local/m0-backup`. Neither the M0 backup nor `.local/restore-validation` was overwritten. Runtime details and credentials remain private under `.local`; the [M0 setup](../operations/foundation-runtime.md) supplies the tested EJ/data/client baseline. The existing console helper used `BASTION_SERVER_DIR` to select the new runtime.

Observed local server times:

| Observation | Evidence | Result |
| --- | --- | --- |
| Start while empty | 13:21:04: probe 1 Pending, remaining 120,000 ms, elapsed 0, eligible 0 | Pass |
| Two ordinary TazUO clients | 13:21:10: elapsed 5,017 ms, eligible 2, remaining 114,983 ms | Pass; world rate, not player-summed time |
| Remove first client | 13:21:30: elapsed 25,278 ms, eligible 1, remaining 94,722 ms | Pass |
| Remove final client | 13:21:33: elapsed 27,204 ms, eligible 0, remaining 92,796 ms | Pass |
| Status/save while paused | Save snapshot finished 13:21:33; status at 13:21:47 still exactly 27,204/92,796 ms | Pass |
| Pending reload without catch-up | 13:22:03: elapsed 27,204 ms, eligible 0, probe 1 remaining 92,796 ms | Pass |
| Ordinary reconnect | Client authenticated and entered world; 13:22:27 elapsed 48,676 ms, eligible 1 | Pass |
| Reject invalid/overlapping command | `bastion-probe 0` and `bastion-probe 1` at 13:23:33 both reported unchanged while operation 1 pending | Pass |
| Single completion | 13:23:38: operation 1 completed, count 1; 13:23:48 status remained Completed, remaining 0 | Pass |
| Completed save/reload | 13:24:06: elapsed 131,506 ms, eligible 0, operation 1 Completed, count 1 | Pass |
| Advance completed state after reconnect | 13:24:47: elapsed 171,220 ms, eligible 1, operation 1 still Completed, count 1 | Pass; no repeated completion |

Selected console evidence is [m1-01-runtime-events.txt](m1-01-runtime-events.txt). Full private transcripts are `.local/m1-active-time/pending-before-restart.log`, `completed-before-restart.log`, and `completed-after-restart.log`. The test server and clients were stopped after verification; the isolated completed save remains available.

## Final patched runtime: M1-TIME-002

Repeated after the review fixes with the latest Release binaries in a new `.local/m1-active-time-final` copy of the frozen M0 save. M1-TIME-001 and M0 evidence/saves were preserved. Exact selected output: [m1-01-final-runtime-events.txt](m1-01-final-runtime-events.txt).

| Observation | Local time and result |
| --- | --- |
| Empty start | 13:31:00: probe 1 Pending, 30,000 ms remaining, elapsed 0, eligible 0 |
| Two ordinary clients | 13:31:04: elapsed 2,371 ms, eligible 2, remaining 27,629 ms |
| One client | 13:31:06: elapsed 4,386 ms, eligible 1, remaining 25,614 ms |
| Final disconnect | 13:31:08: elapsed 5,325 ms, eligible 0, remaining 24,675 ms |
| Paused save/status | Snapshot completed 13:31:09; 13:31:18 status remained exactly 5,325/24,675 ms |
| Pending reload | 13:31:35: exactly 5,325 ms elapsed, 24,675 ms remaining, operation 1, eligible 0 |
| Resume and completion | Ordinary client reconnected; 13:32:03 logged operation 1 completion count 1 |
| Completed snapshot | Save finished 13:32:14; snapshot captured 41,541 ms elapsed |
| Completed reload | 13:32:34: 41,541 ms elapsed, operation 1 Completed, remaining 0, count 1, eligible 0 |
| Completed reconnect | 13:32:40: elapsed advanced to 44,102 ms, eligible 1, operation 1 still Completed, count 1 |

All steps passed. The final runtime's full private logs are `pending-before-restart.log`, `completed-before-restart.log`, and `completed-after-restart.log` under `.local/m1-active-time-final`. Test clients and server were stopped. The completed snapshot and all earlier evidence remain available.

Review regression tests additionally cover a single sampled timestamp at due eligibility transitions, the production parameterless Serialize entry through a real serialization worker and file reload, absent versus empty payload files, partial-field truncation, command conversion/bounds/invalid inputs/overlap, and registered console callbacks deferred through the loop.

## Limits

The probe completion is a transition within saved state, not an external exactly-once delivery mechanism. A crash before a coherent snapshot can roll back post-save work; no forced-crash test was performed. Existing world snapshot behavior is reused unchanged.

Staff, ghost, map/access changes, malformed snapshots, and stale session notifications were tested with the lifecycle/serialization fixtures; the runtime exercise used ordinary living clients. No combat, hunger, learning, AI, corpse expiry, assault, or other inherited timer was converted. Gameplay acceptance remains open, as does subjective playtesting. No client source changes were needed.

## Review result

Three independent BMAD review layers were triaged. Fixed transition sampling/logging and added production persistence, empty-file, partial-truncation and console input/dispatch coverage. No findings deferred. A rare administrative limitation remains: manually toggling Mobile.Player on a connected character does not immediately reconcile eligibility; use ordinary character/session flows during testing. No engine hooks or polling were added solely for that transformation.
