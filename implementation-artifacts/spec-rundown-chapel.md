---
title: 'Rundown chapel shelter and exhausted inhabitants'
type: 'feature'
created: '2026-11-29'
status: 'done'
route: 'dispatch'
baseline_commit: '24d6a00b2b634c95b7716b9a07c2050769220b70'
server_baseline_commit: '60bbdfffee168d5a8901f6a3c3b2892a0c588557'
review_loop_iteration: 0
context:
  - '{project-root}/BastionAssets/AGENTS.md'
  - '{project-root}/BastionDocs/planning-artifacts/bastion-assets-plan.md'
  - '{project-root}/BastionServer/CLAUDE.md'
---

<frozen-after-approval reason="owner-approved rundown shelter direction and standing authorization to implement">

## Intent

The owner rejected the starting area's grass-filled, unfurnished chapel as insufficiently detailed. Make the arrival read as a dilapidated chapel sheltering a pathetic gathering of remaining survivors: worn stone floor, broken furnishings, neglected altar, sparse candles, improvised bedding and debris, with forest crowding the clearing. Use supported nonstanding poses for exhausted residents, including prone only if it works for living NPCs.

## Boundaries & Constraints

**Always:** preserve arrival, NPC and gameplay-object coordinates, finite shared supplies, existing saved entity identities and both travel routes. Keep central aisles, entrances and interaction approaches usable. Use original authored arrangements over ignored baseline art, with concrete tile provenance and deterministic output. Keep living residents alive, targetable and able to give directions. Make deprivation visible without turning the camp into a furnished prosperous church.

**Never:** fabricate corpses as living residents, grant supplies through scenery, alter learning/repair/construction policy, respawn dead residents, reseed an existing world, change stock engine behavior or redistribute baseline artwork. Concurrent construction changes belong to another workstream and must remain untouched.

## I/O & Edge-Case Matrix

| Scenario | Expected result |
| --- | --- |
| Generate the dressed map twice | Identical primary/X files and hashes; floor remains dry and walkable. |
| Navigate chapel and both food routes | Arrival, doors and usable-object approaches reachable despite furnishings. |
| Living residents at existing positions | Compatible seats render nonstanding poses; interaction and saved identities unchanged. |
| Wrong or old map pack with updated server | Existing exact-hash validation refuses mismatched assets. |

</frozen-after-approval>

## Code Map

- `BastionAssets/sources/starting-world.json` — authoritative authored arrangement and decorative tile IDs; existing sites/interactions remain fixed.
- `BastionAssets/tools/build_starting_world.py` — deterministic land/static packing and independent route validation. Currently every static blocks validation, so distinguish verified nonblocking seating/decor from physical obstacles using baseline flags; keep conservative checking for uncertain obstacles. Land flagstone IDs 0x201–0x204 are dry/passable and preserve Z0.
- `BastionAssets/tools/test_starting_world.py` — decode generated pack and validate paths; adapt obstacle model consistently and add meaningful floor/furnishing/seat coverage.
- `BastionClient/src/ClassicUO.Client/Game/GameObjects/Mobile.cs:892` and `Views/MobileView.cs:297`, `Game/Data/ChairTable.cs` — existing stationary human seating detects a static at the same XY within one Z. Wooden benches0xB2C/0xB2D are recognized; both have height1 and no impassable/surface flag. Seat residents49,60 and51,68 without moving them or changing serialization. Lookout remains standing. No verified persistent living prone animation: leave that explicitly unsupported if investigation cannot establish it.
- `BastionServer/Projects/UOContent/Bastion/World/StartingWorldSystem.cs` — update only six map checksums after generation. Do not touch seeding, registry, repair or concurrent construction code. Server baseline is recorded separately above.
- `.local/render-construct-art.ps1` — existing local baseline art decoder can be adapted in an ignored diagnostic script to inspect candidate art. Do not edit the construction script.
- `.local/chapel-art-candidates.png` — visually verified contact sheet: benches0xB2C/B2D, ragged bedrolls0xA55/A56, broken chairs0xC10/C19, timber debris0xC2D/C2E, candles0xB1A/0xA26 and weeds0xCC7. Plain three-piece stone table0x1205,0x1206,0x1204 at offsets0,1,2 along X makes an altar with candle atZ6 (see LargeStoneTableSouthAddon). Avoid named altar IDs0x120E–0x1216: those are bloody ritual-floor pieces, not chapel furnishings.
- `BastionAssets/local/starting-world-verified` — stopped isolated runtime with existing world save; root will back up/refresh generated map pack and matching assembly while stopped, then inspect client. Other running construction sessions must not be stopped or altered.

## Tasks & Acceptance

- [x] `BastionAssets/sources/starting-world.json`, `tools/build_starting_world.py` — author a cohesive ruined chapel: varied flagstone floor, central aisle, sparse broken pews, altar/candles, bedrolls, rubble, wall breaches and close woodland/undergrowth. Improve immediate approach detail; preserve routes and gameplay coordinates. Verify art selections against local metadata and diagnostic previews.
- [x] `BastionAssets/tools/test_starting_world.py` — verify no grass floor remains across the intended chapel interior, seats match resident positions and client table, and decorative placement cannot invalidate route/interaction checks.
- [x] `BastionServer/Projects/UOContent/Bastion/World/StartingWorldSystem.cs` — pin regenerated checksums and run targeted starting-world tests with matching generated pack.
- [x] `BastionDocs/implementation-artifacts/rundown-chapel-verification.md` — root records actual visual and runtime checks separately from generator/build tests, including seating and unchanged NPC interactions, plus remaining limitations.

Given a Survivor at the chapel, when the updated matching pack loads, then the building has a stone interior, recognizable neglected chapel fittings and visibly makeshift refugee accommodation.

Given seated residents, when approached and double-clicked, then they remain living ordinary inhabitants and provide the same directions; after reconnect the seats still render without an animation spam timer.

Given a previously seeded save, when matching scenery assets and assembly are updated while stopped, then no additional population or resources are created.

## Implementation Notes

No unresolved intent gaps; art arrangement is an ordinary implementation choice. Work is reversible source/art generation; root owns any isolated runtime refresh after preserving old files. The owner already authorized actions, so no repeated approval checkpoint. Existing construction work is intentionally excluded from commits. Implementation agent owns assets and server checksum patch/testing only; root owns runtime, evidence and final documentation. Do not launch BMAD again or commit from the implementation agent.

## Spec Change Log

## Review Triage Log

| Finding | Verdict and evidence | Disposition |
| --- | --- | --- |
| Blind1: route tests require ignored tiledata | medium — the prior geometry suite could run without proprietary art; class-wide metadata loading removed that capability. | Split baseline integration tests from geometry tests; missing baseline skips only integration tests. |
| Blind2: chair-table text test does not prove deployed seating | false as a remaining gap — deployed chair.txt includes both IDs; root observed both residents seated, interacted with both and reconnected successfully. | Runtime screenshots supplement the structural test. |
| Blind3: direct build caller bypasses metadata validation | false for the supported production path — main validates the supplied baseline before build; test callers are trusted authored fixtures, not external input. | Keep production validation and independent integration checks; do not invent a public generator API. |
| Blind4: east/south wall breach configuration ignored | false for supplied source — all five authored breach coordinates are north/west and decoded tests verify their omission. | No arbitrary-layout editor is exposed; no new branch for unreachable input. |
| Blind5: changed hashes need rollout/recovery guidance | medium — existing opt-in profile activation documentation did not explain a scenery update to an existing save. | Added paired assembly/six-file update and rollback instructions, preserving saves and noting occupied furnishing positions. |
| Edge1: empty floor list | false for supplied input — pinned source defines four verified stone tiles and regression checks require all four. | No external authoring input or empty list in this profile. |
| Edge2: invalid interior bounds | false for supplied input — fixed rectangle40,55 through56,71 is inside256×256 and all289 cells are verified. | No user-authored bounds path; retain pinned profile. |
| Verification reviewer | No gaps found. | No change. |

## Verification

Generate twice with `tools/build_starting_world.py`; run `tools/test_starting_world.py`; build server Release and run StartingWorldTests. Root inspects client visuals, seating, movement and directions on the isolated saved world. Use actual screenshots as evidence, never an illustration as proof of a running map.
