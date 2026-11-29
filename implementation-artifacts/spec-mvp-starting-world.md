---
title: 'MVP starting world: chapel to farm expedition'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: '58bdbc8ac03fe6b9f2c9a5a4e0b873c625c43874'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionDocs/planning-artifacts/mvp-starting-worldspace.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Replace disposable New Haven geography with the approved compact opening: concealed chapel encampment, woodland salvage, forest lookout, outlying farm provisions, hollow return path, and an optional burning-village edge occupied by scavengers and a lesser commander. The owner approved proceeding with this world plan and authorized routine actions without further permission prompts.

Deliver a reproducible authored map and an opt-in persistent world population suitable for a first food expedition. Use the existing UO baseline art temporarily. Names remain descriptive; no additional cosmology becomes canon.

## Boundaries & Constraints

**Always:** keep a normal dagger-only Survivor useful; provisions and salvage are finite shared physical objects; repair and quest acceptance never gate travel; give visible warnings and multiple approaches; seed each save once and preserve depletion, deaths and repair through restart. Preserve concurrent progression changes and its tuning. Keep prototype encounter/population values explicit and tunable, not final balance.

**Never:** mutate the original asset baseline or existing saves, generate stock towns, grant rewards/free replacement kits, require the commander kill, grant blanket camp immortality, change engine code, or claim complete survival/death gameplay from this area. Existing death/needs policies remain separate dependencies; no new starvation, corpse or resurrection policy is selected.

## I/O & Edge-Case Matrix

| Scenario | Expected behavior |
| --- | --- |
| Fresh isolated world, explicit owner bootstrap | One population, finite supplies, damaged repair container and normal camp arrival. |
| Repeat bootstrap or depleted/dead/deleted content | Refuse reseeding; never replace resources or defeated enemies. |
| Food collected and returned | Physical inventory moves to accessible camp storage once; no quest-token duplication or currency grant. |
| Save/restart | Preserve registry and extant object references; missing content remains missing. |
| Map unavailable or mismatched | Fail startup preparation/arrival validation rather than silently enter stock geography. |
| No ordinary players online | New encounter activity and repair work stop; use active-world eligibility. |

</frozen-after-approval>

## Code Map

- `BastionAssets/tools/`, `BastionAssets/sources/` — new reproducible MUL terrain/statics authoring pipeline; imported baseline remains ignored in vendor. Match server/client map dimensions and omit map1 UOP/diff files from derived runtime pack.
- `BastionServer/Projects/UOContent/Bastion/Creation/SurvivorCreation.cs` — route enabled worlds to validated chapel arrival; preserve disabled test behavior. Do not touch concurrent `SurvivorMobile.cs` or `Skills/SkillCheck.cs`.
- `BastionServer/Projects/UOContent/Bastion/Learning/RepairSupplyCrate.cs` — reuse InitializeNeed and Poll from world registry without editing progression implementation; use existing SalvagedWood.
- `BastionServer/Projects/UOContent/Bastion/Time/BastionTimeSystem.cs` — existing eligible session count and active milliseconds.
- `BastionServer/Projects/UOContent/Bastion/World/` — new content classes, persistent registry, owner bootstrap and entry commands. Reuse GenericPersistence snapshot pattern and generated entity serialization.
- Stock Imp art supplies body 74/sound 422; use new mundane melee creature behavior, not stock mage/loot inheritance. BaseRegion avoids town guards.

## Tasks & Acceptance

- [x] `BastionAssets/sources/starting-world.json`, `tools/build_starting_world.py` — generate authored terrain/statics, layout manifest, checksum and isolated map profile; validate connectivity and deterministic output.
- [x] `BastionServer/Projects/UOContent/Bastion/World/*.cs` — implement persistent opt-in population, directions, real food/water/storage, finite salvage and existing repair integration; bounded enemies with readable home territories and no stock loot.
- [x] `BastionServer/Projects/UOContent/Bastion/Creation/SurvivorCreation.cs` — enabled-world arrival without altering ordinary creation inventory/progression.
- [x] `BastionServer/Projects/UOContent.Tests/Tests/Bastion/StartingWorldTests.cs` — verify repeat seed refusal, deletion/depletion persistence, bootstrap validation, reference snapshots, supplies and arrival behavior.
- [x] `BastionAssets/tools/prepare_starting_world.ps1` — prepare isolated runtime asset/settings profile, preserving original installation and saves; document activation.
- [x] `BastionDocs/implementation-artifacts/mvp-starting-world-verification.md` and `operations/starting-world.md` — record builds/tests, map validation and actual runtime evidence distinctly; list unverified visual/solo encounter/death/needs checks.

Given the generated map and enabled population, when a new Survivor arrives, then the chapel, salvage, farm and alternative return route are connected and usable without entering the village.

Given recovered food, when the player brings it to camp, then the shared storage retains the same physical food after save/reload without granting duplicate supplies.

Given an already seeded save, when bootstrap repeats after content is consumed or destroyed, then it creates nothing.

## Implementation Notes

Client integration: moved custom map-dimension assignment from `GameController.LoadContent` to immediately before asset loading in `Client.cs`. This fixes black terrain caused by indexing the small authored map with stock dimensions. The rebuilt client rendered the chapel and supported ordinary movement and resident directions.

Review closure: all six actionable issues were fixed and verified (farm wording, resident regeneration, missing-registry refusal, route validation, active AI coverage and production asset validation). Final checks passed: 2,598 server tests, 181 client tests and five authored-route tests. Full-process save/restart preserved population references and refused reseeding. Remaining live expedition/death checks are explicitly listed in the verification report.

Footprint: new asset generator/source and world content/tests, one creation hook, documentation. No production migration or live deployment. Use a 256×256 authored island in an isolated Trammel map profile; other map slots remain baseline. Numeric content values are disposable prototype inputs. Food uses existing edible items; drinking uses finite water objects. This does not establish ongoing NPC provisioning or full survival needs. Current uncommitted repair work is an integration dependency, not owned by this change.

## Spec Change Log

## Review Triage Log

| Finding | Verdict and evidence | Disposition |
| --- | --- | --- |
| Blind 1: outside enemy ground wording | low — village warning can be read as promising no farm threat although its crates are inside scavenger range. | Clarify dialogue. |
| Blind 2: essential NPC designation | false for this bounded change — designation remains an explicit open dependency in the approved world plan and operations; these residents are not represented as designated protected identities. | Retain limitation; no blanket immunity or unapproved identity designation. |
| Blind 3: resident regeneration while empty | medium — CampResident inherits natural regeneration without the threat eligibility gate. | Gate and test resident regeneration. |
| Blind 4: absent registry duplicates | high — GenericPersistence tolerates missing files, so a partial saved-world restore can reset the seed marker. | Fail closed for an existing save missing its registry. |
| Blind 5: incomplete bootstrap after exception | maybe-false — claiming seed before population intentionally prevents duplication; no reachable constructor failure was demonstrated. Existing operations require a fresh isolated destination after failed bootstrap. | Record unverified failure-injection follow-up, do not introduce a resetting/replenishing recovery command. |
| Blind 6: both routes not tested | medium — global connectivity does not show each advertised route remains usable independently. | Validate the authored route corridors and interactions. |
| Blind 7: no reconstructed persistence test | false as an overall absence claim — real process save/restart restored population/reference identity and later Rowan; broader live delivery/death/repair transitions are explicitly unrun, not claimed. | Keep documented coverage boundary; unit item serialization supplements runtime population reload. |
| Blind 8: preparation doesn't build | false — operations explicitly requires Release build first; preparation consumes that output and does not promise to build it. | Preserve documented prerequisite. |
| Edge 1: repeated consecutive route point | false for supplied input — no source route has repeated consecutive coordinates; this tool authors a pinned profile rather than accepting arbitrary user routes. | No extra runtime branch. |
| Edge 2: route crosses boundary | false for supplied input — every route/corridor is well inside the fixed map; source and dimensions are versioned together. | No edge-wrap behavior reachable with current profile. |
| Edge 3: missing registry | high — same verified partial-save issue as Blind 4. | Same fail-closed fix. |
| Verification 1: active AI untested | medium — existing tests call Think only while inactive; target/pursuit calls could be removed without failure. | Add active AI acquisition and movement assertion. |
| Verification 2: asset validator bypass | medium — successful tests use injected true; production validator only receives wrong dimensions in direct negative test. | Exercise actual file/hash checks with matching/corrupt/conflicting assets. |

## Verification

Run deterministic map generation/connectivity/format checks and server Release build plus targeted world tests, then full server tests if build succeeds. Prepare an isolated runtime and verify load/save/restart where tools permit. Record client appearance and ordinary-player navigation only if directly observed; keep remaining checklist rows not run.
