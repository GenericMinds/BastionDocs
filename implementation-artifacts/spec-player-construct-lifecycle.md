---
title: 'Player-built supply piles and construct lifecycle'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: '1acc39445febd4c486b17c3e101b54389704c8b2'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionServer/AGENTS.md'
  - '{project-root}/BastionServer/CLAUDE.md'
  - '{project-root}/BastionDocs/specs/construction.md'
  - '{project-root}/BastionDocs/specs/progression.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** The repair fixture cannot be built by players or damaged by enemies, and its single sprite does not communicate its condition.

**Approach:** Introduce a buildable three-piece supply pile with persistent repaired, damaged and destroyed states. Players choose valid world locations without plots. Destruction spills actual contents and leaves a wreck that can be rebuilt with materials.

## Boundaries & Constraints

**Always:** Shared storage and repair access. Prefer fighting players before attacking nearby constructs. Preserve existing hostile territory, pause and resident-combat behavior. Existing approved repair needs retain their finite shared allowance; new builds, hostile damage and rebuilding never mint or refill learning allowance. Use installed stock three-piece art for this prototype. Preserve existing saves and seeded small crates without expanding their footprint on load.

**Confirmed prototype damage:** Each eligible hostile attack removes 5% of maximum construct condition (five points on the 0–100 scale), not 5% of remaining condition. This supersedes the proposed 20% damage. Attacks occur every five active seconds at adjacent range.

**Never:** Plot, house, socket or settlement membership prerequisites; free materials; duplicate contents; wall-clock progress during pause; arbitrary world scans; engine edits; new learning rates; private ownership, demolition, raids or a full building catalog. Do not modify or commit the concurrent worldspace work under `Bastion/World`, `SurvivorCreation.cs`, `StartingWorldTests.cs`, or its documents. Provide an integration adapter and a separate opt-in demonstration hostile if the existing world AI cannot be integrated without touching those files.

**Approved prototype profile:** Build with a carpentry `Hammer` and 10 salvaged wood over 10 active seconds. Repair and rebuild use the hammer, one wood per five-active-second attempt, and 20 condition restored per successful work. These are disposable test settings, not final balance. Construction and rebuilding create no learning allowance. Survivors still start with only their dagger and required backpack; acquire hammers in the world. Supply a finite hammer alongside the isolated repair fixture supplies, without replenishing it on reload.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Build | Ordinary living Survivor, own carpentry hammer, sufficient salvaged wood, valid reachable footprint | Timed work consumes materials once and creates one repaired pile | Reject invalid geometry or insufficient resources without loss |
| Interrupted build | Move away, logout, death, lost tool/material, contested footprint or restart | No construction, cost or learning | Cancel and explain; no offline completion |
| Damage | Eligible nearby hostile, active world, cooldown ready | Condition falls; all viewers see damaged art | Reject distant, paused, deleted or already destroyed targets |
| Destruction | Damage exhausts condition | Cancel pending work; spill each real item once; retain destroyed pile | Repeated damage cannot spill twice |
| Rebuild / repair | Valid shared work with finite materials | Wreck becomes usable through material-consuming work and matching visuals | No fresh learning allowance; serialize competing workers |
| Persistence | Save/reload every lifecycle state | Same footprint, condition, contents, allowance and visuals | Restored pending work cancels without spending |
| Compatibility | Existing seeded crate and approved need | Existing repair and learning remain valid, including zero-condition repairable crates | Never reinterpret legacy zero condition as destruction |

</frozen-after-approval>

## Code Map

- `BastionServer/Projects/UOContent/Bastion/Learning/RepairSupplyCrate.cs` — preserve type and need ledger; separate destruction from zero condition; reuse validation and interruption rules.
- `BastionServer/Projects/UOContent/Bastion/Learning/RepairFixtureSystem.cs` — existing targeting and finite seeding; migrate polling to an active-work registry without double resolution.
- `BastionServer/Projects/UOContent/Bastion/Creation/SurvivorMobile.cs` — existing worker interruption hooks.
- `BastionServer/Projects/UOContent/Bastion/Time/` — active elapsed time and ordinary-player presence.
- `BastionServer/Projects/UOContent/Bastion/World/StartingWorldPeople.cs` — read-only integration reference: `StartingWorldAI`, territory and priority rules. Stock `Combatant` accepts mobiles, not items.
- `BastionClient/src/ClassicUO.Assets/ArtLoader.cs` — read-only art reference. Verified south pile IDs: intact `AA0D–AA0F`, damaged `AA10–AA12`, destroyed `AA13–AA15`. All pieces require correct assembly and retain impassable tile flags.

## Tasks & Acceptance

**Execution:**
- [x] `BastionServer/Projects/UOContent/Bastion/Construction/` — add opt-in ordinary-player build interaction, footprint validation, active work registry, shared pile and hostile damage adapter; expose build and repair through the carpentry hammer rather than a staff command; preserve other inherited carpentry tools and menus.
- [x] `BastionServer/Projects/UOContent/Bastion/Learning/` — reuse repair safely, preserving existing fixture and learning behavior; remove only demonstrably orphaned code.
- [x] `BastionServer/Projects/UOContent.Tests/Tests/Bastion/` — cover every matrix row, duplicate callbacks, competing workers, player targeting priority and no allowance farming; add generated serialization migrations where needed.
- [x] `BastionDocs/specs/construction.md` and construction verification — record decisions, prototype settings, integration contract and separate observed evidence.

**Acceptance Criteria:**
- Two ordinary players can place, share, damage through an enemy, repair and rebuild a pile outside predefined sites using finite supplies.
- Three assembled states are visibly distinct in the actual client; transitions preserve coherent footprint and interaction targeting.
- Terrain support, overlap, reachability and LOS checks apply to the full footprint at placement completion. Never allow overlap with mobiles or existing constructs.
- Destroyed contents retain identity and quantity after spill and restart; rebuilding never recovers or recreates spilled items.

## Implementation Notes

Implemented hammer-only work, shared active-work registration, three-piece piles, a separate test hostile and adapter, and unchanged legacy repair serialization layout. Wrecks remain visibly destroyed until rebuilt to100; partially damaged nonwreck piles remain usable. Parent read the scoped diff, verified21 initial construction tests plus45 repair tests and the full2,619-test suite. Live spill retrieval exposed an obscured-ground placement defect; corrected with bounded clear-ground selection and two further tests (68 focused cases). Live verification is recorded separately in construct-lifecycle-verification.md. Concurrent world commit60bbdfffe is excluded from this review diff.

Final parent verification: Release build zero warnings/errors; 1,109 engine + 1,516 content tests passed, including27 construction cases and45 repair cases. Live save/restart, hammer rebuilding, shared storage and corrected spill retrieval are recorded in the verification artifact. D023 clearing is a subsequent target, not silently included in this lifecycle implementation.

## Spec Change Log

## Review Triage Log

Three independent reviewers completed; all accepted code fixes were applied and regression-tested. Each finding is recorded separately below.

| Finding | Verdict / resolution | Evidence |
| --- | --- | --- |
| Blind1: Build offered while disabled | Low; patched | Menu now omits Build and rejects stale build responses; actual menu test passes. |
| Blind2: rebuild price appears to cover full restoration | Low; patched | Menu says per attempt and identifies100condition restoration requirement. |
| Blind3: satellite deposit versus root storage range | Low; documented | Engine lifts require two tiles from root; double-click already explains moving closer. Adjacent positions remain usable. No engine override added for the outer edge. |
| Blind4: unreachable first pile blocks other targets | Medium; patched | Failed approach now continues enumeration; production-AI fallback test passes. |
| Blind5: missing satellite references are not regenerated | False for demonstrated ordinary lifecycle | Player actions cannot independently delete immovable pieces; root deletion removes them together. Full runtime reload preserved all three. No demonstrated normal path to missing references; automatic regeneration after staff deletion is not adopted. |
| Blind6: unit serialization test shares existing references | Low; verification supplied | Unit test alone is limited. Actual process restarts verified assembled damaged and destroyed piles, stored contents, pending cancellation and recovered goods; recorded in verification. |
| Blind7: substitute hostile bypasses production AI | Medium; patched | Added actual hostile clock/pause/player-priority and candidate-fallback tests. |
| Blind8: direct drop tests bypass client path | Low; verification supplied | Two actual clients opened storage, deposited and retrieved real goods; both piece target callbacks now tested. World art drops can select ground; inventory-window transfer is the verified path. |
| Blind9: earlier seeded worlds lack a hammer | Medium; documented recovery | No silent reseeding or free starter grant. Operations specify finite owner-provisioned world tools for older disposable fixtures; ordinary hammer use was verified on an upgraded save. |
| Verification1: hammer response/target conversion untested | Medium; patched | Real double-click/menu response/target invocation covers both pieces and resulting work/material/condition changes. |
| Verification2: production hostile consumer untested | Medium; patched | Actual AI exercised with controlled active time, paused state and ordinary-player priority. |
| Edge1: first unreachable candidate blocks later pile | Medium; patched | Same verified root cause as Blind4; fallback test passes. |

## Design Notes

Assembly offsets require verification: names and individual sprites are verified, assembled placement is not. Legacy small crates remain compatible fixtures; the new buildable pile fulfills the new visual target. Keep condition, physical destruction and eligibility for learning separate. New callable seams belong in construction content, not the engine. Resolve unforeseen intent gaps with the parent rather than inventing policy.

## Verification

- Release server build and full existing test suite; report counts, failures and warnings separately.
- Isolated runtime using disposable saves and finite supplied materials; do not manipulate another workstream's server/client. Demonstrate two-player sharing, three visual states, real hostile damage, spill identity, rebuild, pause and save/restart. Record anything not observed as unverified.
- Validate documentation links and scoped Git diffs; exclude foreign working files. No remote operations.
