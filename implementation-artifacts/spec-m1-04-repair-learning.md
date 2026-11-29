---
title: 'M1-04: Useful repair learning prototype'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: '58bdbc8ac03fe6b9f2c9a5a4e0b873c625c43874'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionDocs/specs/progression.md'
  - '{project-root}/BastionDocs/planning-artifacts/m1-04-learning-policy-proposal.md'
  - '{project-root}/BastionDocs/planning-artifacts/m1-04-repair-test-profile.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Make one useful repair activity teach through server-verified outcomes, persisting its learning allowance and personal progress. An ordinary dagger-only Survivor repairs a wooden supply container using finite salvage; Carpentry and Dexterity are the approved initial associations.

## Boundaries & Constraints

**Selected isolation:** suppress inherited automatic gains for ordinary Survivors while the opt-in prototype is enabled; preserve action results. Owner approved proceeding. Linked fixture constants are disposable engineering test inputs, not final balance.

**Selected test rates:** inherited ModernUO defaults are the comparison baseline; target half expected Carpentry gain and one-tenth expected Dexterity gain, subject to active-playtime verification. These are provisional rates, not final balance.

**Always:** meaningful failures share the same finite per-need allowance as successful work; manufactured damage creates no fresh allowance. No combined skill cap or forced atrophy; individual ceilings remain. Combat must eventually advance more slowly than crafting, stats slowly, and nothing faster than the adopted base-UO comparison. Separate useful results from learning. Preserve beginner usefulness and staff administration.

**Never:** adopt the illustrative five opportunities as final balance; turn this crate into a route to mastery; grant starter material; create unlimited bootstrap supplies; call current pacing proven from a build; change engine code or implement combat progression in this story.

## I/O & Edge-Case Matrix

| Scenario | Expected behavior |
| --- | --- |
| Valid useful attempt | Server consumes finite material and resolves work; eligible personal credit obeys policy. |
| Meaningful failure | No useful repair fabricated; any credit spends the same need allowance. |
| Invalid, canceled or finished work | No material/credit mutation. |
| Duplicate callback or competing workers | At most one completion per attempt; no over-repair or duplicate award. |
| Exhausted allowance or manufactured loop | Useful repair can continue; no new learning allowance. |
| Save/restart, no eligible player | Persist need/credit/pending state; no offline work or replay award. |
| Other skill/stat gain entry | Prototype scope follows the explicitly selected isolation policy; ordinary action results remain functional. |
| High combined skills | Qualifying Carpentry may rise to its own ceiling without lowering another skill. |

</frozen-after-approval>

## Code Map

Paths relative to BastionServer; inspected HEAD `58bdbc8ac03fe6b9f2c9a5a4e0b873c625c43874`.

- `Projects/UOContent/Skills/SkillCheck.cs`: CheckSkill's below-10 branch bypasses AllowGain; Gain also grants Pub45 stats. LegacyGain, GainStat and IncreaseStat are alternate paths. Guard selected scope while preserving success; do not reuse Gain for earned awards.
- `Projects/UOContent/Bastion/Creation/SurvivorMobile.cs`: v0 baseline fields. Add versioned personal earned ledger with v0 migration defaulting to zero; raw-minus-baseline is not an authoritative earned ledger.
- `Projects/UOContent/Items/Containers/Container.cs`: SmallCrate provides existing art/container foundation. Dagger targeting already dispatches ICarvable through `Targets/BladedItemTarget.cs`.
- `Projects/UOContent/Bastion/Time/BastionTimeSystem.cs`: Advance and Snapshot.ElapsedMilliseconds supply active time; its diagnostic probe is not a general scheduler.
- `Projects/Server/Skills.cs`: read-only reference; BaseFixedPoint setter updates totals/packets without enforcing aggregate cap. Content award service must enforce individual bounds.

## Tasks & Acceptance

- [x] `Projects/UOContent/Bastion/Learning/RepairLearningPolicy.cs` — validated policy and fixed-point credit calculation against pinned comparison; no accelerated/stock double gains.
- [x] `Projects/UOContent/Bastion/Learning/RepairSupplyCrate.cs` and `SalvagedWood.cs` — finite genuine need, physical materials, timed dagger interaction, useful storage and replay-safe loop transitions; serialization and deletion cleanup.
- [x] `Projects/UOContent/Bastion/Learning/RepairFixtureSystem.cs` — owner-only seed-once registry, active-time polling and saved immutable payload; deletion/exhaustion does not reseed.
- [x] `Projects/UOContent/Bastion/Creation/SurvivorMobile.cs` — earned Dexterity credit/remainder, deliberate v0 migration, locks and individual bounds; never derive credit from staff or modifier changes.
- [x] `Projects/UOContent/Skills/SkillCheck.cs` — suppress selected ordinary Survivor stock gains in low/regular/legacy/direct paths, preserving action results and non-Survivor behavior.
- [x] `Projects/UOContent/Bastion/Learning/RepairProgressGump.cs` — readable condition/result, Carpentry and base/earned Dexterity using existing client facilities.
- [x] `Projects/UOContent.Tests/Tests/Bastion/RepairLearningTests.cs` — matrix, baseline-rate comparison, serialization, duplicate/concurrent resolution, migration, no combined-cap/atrophy and stock-path gates.
- [x] `BastionDocs/implementation-artifacts/m1-04-verification.md` — separate tests/build, measured pacing, two ordinary clients, depleted allowance, pause and real restart evidence.

Given ordinary Survivors and a real repair need, when they perform valid work, then useful changes and bounded learning persist exactly once. Given invalid/replayed/manufactured work, no gain is awarded. Given an approved comparison trace, progression must meet its rate bound before balance is called verified.

## Implementation Notes

Owner selected rates and isolation. New serialized types and Survivor versioning require isolated old-save tests. Footprint is a bounded server-content feature with a server gump, not client/engine work. Shared maps and stock item types remain. Other agents own worldspace docs: do not stage their changes. Implementation agent handles server/tests and spec/verification notes; root handles shared docs and live playtests.

## Spec Change Log

## Review Triage Log

### Review pass 1

| Finding | Verdict / route | Evidence |
| --- | --- | --- |
| Blind 1: new work before first post-load poll canceled | medium / patch | TryStart accepts while `_loaded`; Poll cancels indiscriminately. Clear restored state before accepting fresh work, with regression test. |
| Blind 2: transient inventory removal between polls | false | Contract validates owned tool/material at start and resolution; it does not require continuous inventory reservation. Returning real resources before resolution does not mint work or bypass consumption. Movement/logout have separate explicit cancellation rules. |
| Blind 3: reduced individual cap not passed to reference | medium / patch | Award uses default 100 while application honors actual skill ceiling. Pass current cap and test clipped expectation. |
| Blind 4: missing registry on existing save | low / rejected | Requires external removal/incomplete restore of one persistence file; missing registry is also the legitimate pre-feature save path verified here. General corrupt-backup recovery is not solved by this fixture, and distinguishing deleted files needs new recovery state/complexity. Completed coherent saves are the stated boundary. |
| Blind 5: cancellation has no feedback | medium / patch | Invalidated pending work clears state without closing its started gump or notifying the worker. Add direct interruption feedback without success-path cancellation noise. |
| Blind 6: arithmetic pacing trace bypasses actual awards | medium / patch | Existing formula checks are useful but cannot catch timing/award wiring regressions. Add clock-driven production attempt trace and compare actual credited values independently. |
| Blind 7: starting-world arrival coverage | false / unrelated concurrent work | SurvivorCreation.cs was an unstaged edit from the separate worldspace session and accidentally included by whole-tree diff generation. It is not part of this progression change; StartingWorldTests.cs is also being authored there. Exclude its files from progression review/commit; do not modify their work. |
| Edge 1: post-load new-attempt cancellation | medium / patch | Same demonstrated `_loaded` race as Blind 1; same correction. |
| Edge 2: reduced cap reference mismatch | medium / patch | Same default-cap defect as Blind 3; same correction. |
| Verification 1: immediate movement hook untested | medium / patch | Poll masks missing immediate cancellation. Add leave-and-return-before-poll regression with no mutation and fresh-attempt availability. |

Review outcome: all accepted patch findings fixed. Final build zero warnings/errors; 45 repair cases pass. Full workspace suite passes (1,109 engine / 1,486 content, including six concurrent worldspace tests). Live evidence and final-patch boundaries are recorded in m1-04-verification.md. No accepted progression finding deferred.

## Verification

`dotnet build -c Release --nologo -v minimal`; `dotnet test -c Release --no-build --no-restore --nologo -v minimal`. Use deterministic injected outcomes and matched comparison traces; live tests use isolated saves/settings and both ordinary players. Verify pending and completed persistence separately; retain prior saves and stop processes afterward.
