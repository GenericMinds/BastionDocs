# Construction lifecycle verification

November 29, 2026. **Implemented, independently reviewed and verified within the bounded prototype.** Final world balance, generated-world integration and clearing are not claimed complete.

Scope: [approved construction spec](spec-player-construct-lifecycle.md). Server baseline: `1acc39445febd4c486b17c3e101b54389704c8b2`. Concurrent starting-world work was committed separately as server `60bbdfffe` and docs `4d37fb4`; it was preserved and excluded from this review.

## Automated checks

Parent verification after all fixes:

- `dotnet build -c Release --nologo -v minimal`: passed, zero warnings/errors.
- `dotnet test -c Release --no-build --no-restore --nologo -v minimal`: **1,109 engine + 1,516 content tests passed**, zero failed/skipped.
- Content coverage includes **27 construction cases and 45 repair cases**. Tests cover full-footprint rejection, contested placement, interrupted work, fixed damage/cooldown, shared workers, duplicate resolution, real-object spill, blocked spill candidates, reconstruction without learning, serialization state, hammer-only repair, actual hammer menu/piece targeting, and production hostile AI/pause/priority/fallback.

Three independent reviewers completed. Accepted fixes clarify menu costs/availability, allow fallback from unreachable targets, and test real interaction/AI entry points. The full per-finding triage is in the spec. Legacy satellite corruption was not demonstrated as an ordinary gameplay path; no automatic regeneration was added. Documentation explains the storage-range boundary and finite tool provisioning for older fixtures.

## Asset evidence

Installed tiledata and decoded art confirmed intact `AA0D–AA0F`, damaged `AA10–AA12`, and destroyed `AA13–AA15`. Three installed intact placements establish offsets `(0,0)`, `(-1,0)`, `(0,-1)`; one anchor is `(2987,3450,16)` in `statics0x.mul`. All three assemblies were then observed in the actual client. The wreck is a substantial standing pile, not flat rubble.

## Isolated live checks

Used `.local/construct-lifecycle`, copied from the stopped previous repair runtime, with separate saves/private settings and TCP2594 / UDP12594. Owner administered disposable test supplies and positioning; Alden and Mira remained ordinary Survivors. No production save or another workstream's runtime was changed.

1. Owner provisioned one hammer and 60 wood to Alden; another hammer and 60 wood were placed on nearby ground during initial fixture setup. Alden's pre-existing 10 wood paid for his timed build at `(3502,2575,14)`. The player used the hammer menu and chose the ground location. [Built pile](../playtests/evidence/construction/build-complete.png).
2. Alden deposited 60 real wood through the pile inventory. Mira opened the same storage, deposited her existing dagger, and Alden retrieved that dagger. [Shared transfer](../playtests/evidence/construction/shared-transfer.png).
3. Owner spawned the bounded test hostile. It attacked nearby ordinary players before the pile. After both players were moved outside its territory, with Alden still connected, it damaged the pile and displayed the damaged art. [Damaged state](../playtests/evidence/construction/enemy-damaged.png). This tests the demonstration hostile, not automatic integration of all world enemies.
4. Disconnecting ordinary players left only Owner. The hostile remained beside the pile while condition stayed exactly 75 across observations separated by more than five seconds. [Before](../playtests/evidence/construction/paused-before.png), [after](../playtests/evidence/construction/paused-after.png).
5. A real process restart preserved the damaged assembly, 75 condition and stored 60 wood. [Reload](../playtests/evidence/construction/damaged-after-restart.png).
6. Resuming ordinary-player time let the hostile finish destruction. The first live run exposed contents hidden under the wreck; code was corrected to find nearby clear ground. The original 60 wood was moved by Owner during diagnosis, and a separate finite 20 wood was explicitly provisioned for rebuilding. This initial recovery is not claimed as ordinary-player proof of the corrected spill.
7. Started a rebuild, saved and disconnected before its five-second deadline. After restart the pile remained destroyed at zero, with all 20 wood still in Alden's backpack. [Pending before save](../playtests/evidence/construction/pending-rebuild-before-save.png), [canceled after restart](../playtests/evidence/construction/pending-rebuild-canceled-after-restart.png).
8. Alden rebuilt the wreck using six actual attempts: five successes and one failure, consuming six wood. It reached 100 condition with 14 wood remaining, unchanged Carpentry0.4 and earned Dexterity fraction0.004375, and zero learning allowance. [Failure](../playtests/evidence/construction/rebuild-failure-no-learning.png), [restored](../playtests/evidence/construction/rebuild-complete-no-learning.png).
9. Deposited the same dagger, then a second bounded hostile destroyed the rebuilt pile under the corrected spill code. The dagger, serial `0x4000003D`, landed outside the footprint at `(3503,2574,14)`. Alden retrieved it through ordinary client object handles, without moving or recreating that item through staff commands. [Recovered dagger](../playtests/evidence/construction/spilled-dagger-recovered.png).
10. A further real restart with the final reviewed assembly preserved the destroyed, empty pile and Alden's recovered dagger, hammer and 14 wood. [Final reload](../playtests/evidence/construction/destroyed-and-recovered-after-restart.png). Final save completed before shutdown; the isolated server and clients were stopped.

Selected [console events](../playtests/evidence/construction/console-events.txt) record load/save chronology. Live action evidence predates the last menu-label and unreachable-candidate patches; those patches have production-path automated tests, and the final assembly was used for the last reload. Pending build restart was not separately exercised live; construction jobs are memory-only, while pending persisted repair cancellation was tested through an actual restart.

## Limits and next integration

This establishes the bounded construction loop, not enjoyable siege pacing or final economic balance. No engine/client edits were needed. Hammer durability is not consumed by these prototype actions. Storage uses the inherited two-tile root access range; inventory-window transfer is the verified client path. A fully enclosed wreck with no legal nearby spill tile retains goods at its root rather than deleting them; universal accessibility in enclosed geometry is not claimed.

Existing small repair crates preserve their saved identity and finite learning need, but their old single-sprite art does not become a three-piece pile. The obsolete dagger action was removed; the serialized tool field name remains for save compatibility. Starting-world tool placement and enemy adapter integration remain separate work. [Operations](../operations/construction-prototype.md) documents activation and older-fixture provisioning.

The owner's later clearing requirement is recorded in D023: other players may clear player-built wrecks; authored/procedural structures must not be permanently cleared. Clearing and persistent removal-origin enforcement are the next feature, not part of this completed prototype.
