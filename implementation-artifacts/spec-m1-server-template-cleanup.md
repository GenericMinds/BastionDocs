---
title: 'Remove orphaned server starter templates'
type: 'refactor'
created: '2026-11-29'
status: 'done'
route: 'oneshot'
baseline_commit: '4c03280e5082780b6db2bec3a1f65dcfa29335d1'
context: []
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

Remove inherited starter-template code that became unreachable after ordinary accounts began creating SurvivorMobile, applying owner decision D010. Preserve the dagger-only Survivor contract, staff creation behavior, live starting-city metadata, shared item types, and existing-save compatibility. No changes to the engine, progression rules, supported expansion, saved entities, or private production saves.

</frozen-after-approval>

## Implementation Notes

Authorized by the owner's proceed following the recorded server cleanup recommendation. Investigation found no unresolved user-facing choices or irreversible changes. Small footprint: one content file, a stronger existing staff regression, and documentation/evidence. No public API additions.

In `BastionServer/Projects/UOContent/Engines/Character Creation/CharacterCreation.cs`, delete the unreachable ordinary-player branch and its private skill/stat/gear helpers and allowed-skill set. Keep staff AddBackpack/PackItem, stock city metadata, profession validation and pre-SA profession arrival fallbacks: those fallbacks can still affect staff when Felucca is unavailable. Retain ProfessionInfo and its data because PlayerMobile legacy deserialization still calls VerifyProfession. Retain all serialized item/mobile classes, including SurvivorRags compatibility.

Strengthen `Projects/UOContent.Tests/Tests/Bastion/SurvivorCreationTests.cs` staff assertions for both packet forms, exact kit, attributes/skills, human/blessed state and destination. Existing tests already cover forged allocations, constrained arrival/account state, TestCenter exclusion and Survivor round-trip. Run Release build and the relevant existing suite; no tests that merely assert deleted methods are absent.

Use changed binaries with a new isolated copy of a stopped existing test save. Verify load, save, clean shutdown and reload separately from automated tests. Keep source saves intact and stop test processes. Record results and retained dependencies in `m1-server-template-cleanup-verification.md`.

Implemented the bounded deletion: 1,024 net content lines removed, no serialized types removed. Release build passed with zero warnings/errors; full server suite passed 2,534 tests. Isolated existing world loaded 57 items/6 mobiles, saved, stopped and reloaded the same counts. See [verification](m1-server-template-cleanup-verification.md). The small-change workflow runs one independent blind review; edge and verification-gap layers are not configured for this route.

## Review Triage Log

| Finding | Verdict | Evidence and disposition |
| --- | --- | --- |
| 1: TestCenter bank supply helpers orphaned | medium | Repository-wide search confirms FillBankbox lost its sole caller; its private supply helpers have no registrations/reflection consumers. Patch: delete that helper tree, retaining enabled TestCenter speech and help. |
| 2: profession allocation parser remains | false | Stats/skill totals decide whether each profession is accepted, thereby determining identity lookup and the maximum used by legacy VerifyProfession. They are live parser inputs; deleting or simplifying them changes compatibility semantics. Retained deliberately. |
| 3: ordinary creation still validates profession data | low | This is unchanged pre-existing behavior. Moving validation changes observable event arguments and loader timing, beyond orphan deletion. Defer as a separate decoupling consideration. |
| 4: explicit staff guard/helper requested | false | Private factory constructs SurvivorMobile for every ordinary account; that type returns before grants. No current player path can enter staff initialization. A speculative future factory rewrite is not a defect in this deletion. |
| 5: staff profession test diversity | low | Replacing the old case reduced coverage of default choices. Patch: include default, valid and invalid profession values in the packet theory. |
| 6: lowest staff boundary coverage | low | Counselor uses the same branch but lacks direct regression coverage. Patch: include it alongside GameMaster. |
| 7: hidden expansion fixture dependency | false | Sequential UOContent fixture explicitly establishes Expansion.EJ in TestServerInitializer.Initialize; the tests follow that shared deterministic fixture. The asserted Felucca path is valid under the tested baseline, not an ambient developer configuration. |

The TestCenter deletion is the directly orphaned continuation of the removed starter call, not removal of TestCenter's live functionality or shared item classes. It adds one content file to the bounded cleanup. Patches introduce no public surface, data migration or new gameplay behavior.

Final patches remove the TestCenter bank-fill helper tree and cover both packet formats, default/valid/invalid profession IDs, and Counselor/GameMaster boundaries. Final Release build: zero warnings/errors. Full suite: 2,544 passed, none failed/skipped. Existing world loaded again with final binaries and the copied asset baseline. Finding 3 remains explicitly deferred; all other findings are patched or refuted.
