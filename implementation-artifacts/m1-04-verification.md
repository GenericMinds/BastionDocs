# M1-04 repair learning verification

November 29, 2026. Server commit `1acc39445febd4c486b17c3e101b54389704c8b2`. Implementation and deterministic checks complete; live client, real restart, and representative pacing acceptance are recorded separately below. These tests do not establish final balance.

## Implemented boundary

Server content only. `bastion.repairLearningEnabled` defaults false. When enabled, automatic stock learning is suppressed for ordinary `SurvivorMobile` characters in the low-skill check, regular check, `Gain` (including Pub45), `LegacyGain`, `GainStat` and `IncreaseStat` paths. Action success remains unchanged. Staff and existing stock characters retain their behavior. Direct administrative/scripted assignments remain possible and never create earned ledger credit. This is not a global audit of all advancement scrolls, teachers, or content grants.

Owner command `[BastionRepairSeed` targets a valid nearby ground location. The persistent registry seeds exactly one genuine crate and a neighboring box of 30 salvage pieces; deleting or consuming either does not replenish it. No starter inventory changes. Use an isolated fixture area without teachers/advancement items. This placement does not establish refuge geography.

Ordinary Survivors collect salvage, double-click their dagger and target the repair crate. Five active-world seconds later, a valid attempt consumes one salvage and resolves its useful result. The crate starts at 0/100, each success adds 20, and at 100 it becomes usable shared storage. Five learning opportunities are shared across all workers and valid outcomes. Failure gives half success credit; invalid/canceled work costs nothing. Exhausted work still repairs. One pending attempt per actor and crate, monotonic attempt IDs, and validation before mutation prevent duplicate completion. Moving out of range, changing maps, logout, death, invalid tools/material and disabling the prototype cancel work. Loaded pending work is canceled on the loop, not completed offline.

The Survivor v1 ledger persists fractional Carpentry, fractional Dexterity, and whole earned Dexterity. V0 migration preserves initial baselines but initializes earned credit to zero, regardless of raw stat changes. Skill/stat locks do not accumulate new hidden credit. Individual skill limits, the below-20 fixture relevance limit, Dexterity 125 and existing total-stat cap bound awards. There is no combined skill-cap check or cross-skill atrophy in the repair adapter. Existing raw-minus-baseline diagnostic properties remain diagnostics, not earned ledgers.

Registry persistence captures an immutable `(seeded, crate serial)` value on the game loop before worker serialization. Crates persist need identity, condition, allowance, pending actor/tool/deadline, sequence and last completion. Personal ledger, material and crate changes are coherent at completed world-save boundaries; no stronger crash durability is claimed.

## Build and automated evidence

From `BastionServer`:

- `dotnet build -c Release --nologo -v minimal`: passed, zero warnings/errors.
- `dotnet test -c Release --no-build --no-restore --nologo -v minimal`: passed 1,109 Server tests and 1,467 UOContent tests, no skipped tests.
- `RepairLearningTests`: 32 cases, covering meaningful failures/exhaustion, useful repair after exhaustion, completion/replay, competing workers and busy actors, invalid origin/tool, movement/logout/death/material/config/access invalidation, locks/relevance/ceilings, stock entry gates, high combined skills without atrophy, staff changes versus earned credit, pending/completed crate round trips, fractional ledger round trip, explicit v0 serialized migration, seed-once deletion, immutable registry capture and active-clock pause.
- `git diff --check`: passed for tracked server changes.

Tests use deterministic outcome rolls, synthetic terrain and connected test NetStates. The pending-save test invokes the generated post-deserialization hook explicitly; a real process restart is separate evidence. The v0 compatibility test serializes the previous layout after a `PlayerMobile` payload and reads it through the new Survivor deserializer; the original saved world still requires a real isolated load.

## Pinned expected-rate comparison

Reference: server `58bdbc8ac03fe6b9f2c9a5a4e0b873c625c43874`, inherited EJ defaults, direct skill checks rather than simulated recipes. Only Carpentry trained; combined ceiling 700, individual ceiling 100; baseline stats 20/20/20; Strength/Dexterity locks Up; Carpentry primary Strength and secondary Dexterity; no acceleration, modifiers, faction loss or anti-macro restriction. Stock Pub45 flat stat chance is .05, primary selection .75, and the stat interval is strictly more than three seconds. Aggregate cap blocking is deliberately excluded from Bastion awards.

The pure comparison computes expected Gain invocation, preserves the below-10 invocation exception and <=10 random increment distribution, and clips each possible increment at the individual ceiling. Earned credit uses a billionth-point fixed denominator, floors fractional calculations, and only changes engine skill/stat fields across their display-unit boundaries. Success is 50% of expected stock skill credit and 10% of expected stock Dexterity credit; a meaningful failure receives half those amounts. No stock gain method is called by the adapter.

| Carpentry | Expected stock skill / opportunity | Repair success skill credit | Repair success Dexterity credit |
| --- | ---: | ---: | ---: |
| 0.0 | .250000000 | .125000000 | .001250000 |
| 9.9 | .250000000 | .125000000 | .001250000 |
| 10.0 | .127857143 | .063928571 | .000639285 |
| 10.1 | .051084186 | .025542092 | .000638552 |
| 19.9 | .044364186 | .022182092 | .000554552 |
| 20.0 | 0 (no challenge) | 0 | 0 |

Deterministic matched traces test novice, 9.9, 10.0, 10.1 and 19.9; all-success and mixed outcomes; equal five-second opportunities; and four repair opportunities versus sixteen nominal 1.25-second stock cycles over twenty active seconds. The faster stock trace explicitly accounts for each Dexterity gain blocking the next two opportunities. Expected repair progress stays below the comparison in these traces. This is analytical active-time evidence with fixed skill/challenge and opportunity assumptions, not observed player pacing or proof about a full world economy. Skill relevance clipping can further reduce actual credit near 20.

## Live evidence and acceptance limitations

Root agent owns isolated live client/playtest evidence and may append it here. At implementation handoff, the following are not yet verified by this agent:

- Two ordinary clients collecting finite materials, taking turns, reading feedback and using restored shared storage.
- Actual exhausted-allowance play, observed cancellation/empty-world pause, and player understanding.
- Old-world load and real save/process restart for pending and completed repairs, including unchanged finite supply and earned ledgers.
- Representative active-playtime pacing including supply acquisition, travel and need availability; subjective slow-but-worthwhile progress.

Combat progression, broad mastery curves, final rates/caps, grandmaster specialization and additional learning adapters remain outside this story. Do not call these implemented or balanced from the build/test results.

## Root live verification

Used a new isolated copy `.local/m1-04-repair` of the stopped cleanup world, official copied client data, unchanged client build and the new server assemblies. Prior saves were retained. The old world loaded successfully; an existing ordinary Survivor (Alden) and a fresh ordinary Survivor (Mira, separate account) performed the interaction. Owner was used only to seed/administer the fixture.

- Alden collected 15 wood and completed a repair: condition 20/100, allowance 4, wood 14, Carpentry 0.1 displayed, fractional Dexterity 0.001250, raw Dexterity 20. [First repair](../playtests/evidence/m1-04/first-repair.png).
- Mira collected the other 15 wood and repaired the same crate: condition 40/100, shared allowance 3, her wood 14 and independent Carpentry 0.1 / Dexterity fraction 0.001250. [Second player](../playtests/evidence/m1-04/second-player-repair.png).
- Saved, disconnected both ordinary players and kept only Owner connected. Active time stayed exactly 851645 ms at 15:23:55 and 15:23:57, eligible sessions zero. Restart preserved both players' earned credit and shared 40/100 condition / three opportunities. [Alden](../playtests/evidence/m1-04/after-restart-alden.png), [Mira](../playtests/evidence/m1-04/after-restart-mira.png).
- At condition 80/100, allowance 1, Alden wood 12, Carpentry 0.3 and Dexterity fraction 0.003750, captured an active repair, saved at 15:27:09, then disconnected before completion. After a real process restart the pending work was canceled: all listed values remained unchanged, with no offline result/material cost/credit. [Before save](../playtests/evidence/m1-04/pending-before-save.png), [after restart](../playtests/evidence/m1-04/pending-canceled-after-restart.png).
- A subsequent real failed roll consumed one wood and the last opportunity without improving condition: still 80/100, wood 11, Carpentry 0.4 displayed and Dexterity fraction 0.004375. [Meaningful failure](../playtests/evidence/m1-04/failure-exhausts-learning.png).
- Next repair succeeded after allowance exhaustion: condition 100/100, wood 10, unchanged Carpentry 0.4 and Dexterity fraction 0.004375. [Useful repair without learning](../playtests/evidence/m1-04/useful-repair-after-exhaustion.png).
- Alden deposited his dagger in restored shared storage; Mira retrieved it into her own pack, proving ordinary deposit/lift access across players. No extra item was minted. [Transfer](../playtests/evidence/m1-04/shared-storage-transfer.png). This disposable save leaves the transferred dagger with Mira.
- Repeated owner seeding after restart was rejected. [Rejection](../playtests/evidence/m1-04/reseed-rejected.png). Final save completed at 15:30:36; all clients/server stopped afterward.

These observations validate the fixture and completed-save behavior, not final world pacing or subjective enjoyment. Five-second work timing and mathematical expected-rate bounds are automated checks; supply acquisition/travel/need availability require later worldspace playtests. No production migration or deployed shard change occurred. Selected non-secret [console events](../playtests/evidence/m1-04/console-events.txt) support load/save/pause chronology.

## Final review verification

Three independent reviewers completed. All accepted findings were patched: post-load fresh-attempt handling, reduced/zero individual caps, interruption feedback, actual clock-driven award traces, and immediate leave/return cancellation coverage. No accepted progression finding was deferred. See the build spec's per-finding triage log.

Parent verification after patches: Release build passed with zero warnings/errors; full workspace tests passed **1,109 Server + 1,486 UOContent**, zero failed/skipped. This includes **45 repair cases** and six concurrently authored starting-world cases outside the progression commit. The progression-only expected count is 1,480 UOContent cases. The live screenshots above precede these final focused review patches; the added regression tests verify those patches. No final world balance claim is made.

D019 adds destroyed/damaged/repaired visual states and D020 confirms player construction without plots. These are recorded construction targets; the current fixed, single-sprite fixture does not implement them or enemy damage.
