---
title: 'M1-03: Survivor character creation UI'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: '2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionDocs/specs/progression.md'
  - '{project-root}/BastionDocs/implementation-artifacts/m1-02-verification.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** TazUO still offers stock professions, allocations, races, clothing and cities that conflict with server-enforced Survivor creation.

**Approach:** Present human appearance/name followed by Survivor confirmation. Show the actual starting contract and submit compatible creation data to the existing server policy.

## Boundaries & Constraints

**Always:** Retain naming, body sex, skin, hair and appropriate facial-hair choices. Preview built-in human undergarments with no granted clothing. Confirmation identifies Survivor, functional base Strength/Dexterity/Intelligence 20/20/20, earned advancement zero, trained skills zero, and one dagger. Use clear labels distinguishing base functionality from earned advancement. Back preserves appearance/name. Cancel returns to character selection. Submit once; server remains authoritative.

**Never:** Offer profession/race/skill/stat/city allocation or clothing colors; grant gear; change server rules; introduce player magic, canonical geography or fake completion of the survival loop. Do not replace the in-world status/skills UI in this story. Do not rebuild the entire login interface or update the client framework.

## I/O & Edge-Case Matrix

| Scenario | Input / state | Expected behavior | Error handling |
| --- | --- | --- | --- |
| Appearance | Male/female, valid name and human cosmetic choices | Accurate unclothed preview; advance to Survivor confirmation | Retain existing name validation |
| Navigation | Back from confirmation, then forward; cancel from appearance | Same name/appearance retained; no stock intermediate screens | No creation packet on navigation |
| Confirmation | User confirms valid draft | Human, base 20s, zero skill values, profession zero, server-provided valid city index | Server validates final result |
| Repeat submit | Double click, Enter repetition, stale confirmation | At most one creation send for current attempt | Disable or gate while entering world |
| Missing prerequisites | No available city metadata, full character slots, disconnected session | Do not submit invalid request | Readable message and recoverable navigation |
| Server rejection | Creation fails or connection drops | Existing login failure/reconnect path remains usable | No loop of automatic submissions |

</frozen-after-approval>

## Code Map

Paths relative to BastionClient. Baseline: `2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef`. Tested server `4c03280e5082780b6db2bec3a1f65dcfa29335d1`.

- `src/ClassicUO.Client/Game/UI/Gumps/CharCreation/CharCreationGump.cs`: owns pages and draft; replace live route through profession/trade/city. Preserve appearance instance for Back. Remove orphaned stock creation screens and their exclusive helpers after a reference audit (owner clarification during implementation).
- `.../CreateCharAppearanceGump.cs`: currently offers races, adds shoes/shirt/pants and clothing color controls. Keep human hair/skin/sex/name validation; remove false equipment/race choices.
- `src/ClassicUO.Client/Game/Scenes/LoginScene.cs`: CreateCharacter finds slot and sends without a duplicate-step guard; guard current attempt and prerequisites before sending.
- `src/ClassicUO.Client/Network/OutgoingPackets.cs`: existing writer preserves negotiated 0x00/0xF8 formats; serialize cosmetic inputs with zero trained values. Avoid unnecessary protocol rewrite.
- Existing Label, Button, ResizePic and MessageBoxGump controls provide the visual style; existing unit tests reference the client but have no full graphics fixture.

## Tasks & Acceptance

**Execution:**
- [x] `src/ClassicUO.Client/Game/UI/Gumps/CharCreation/CharCreationGump.cs` — two-step flow, retained draft and dedicated error presentation; no route to stock choices.
- [x] `src/ClassicUO.Client/Game/UI/Gumps/CharCreation/CreateCharAppearanceGump.cs` — human-only controls and truthful body preview without clothing items/colors.
- [x] `src/ClassicUO.Client/Game/UI/Gumps/CharCreation/SurvivorConfirmationGump.cs` — readable summary and Back/Create controls at the existing 640x480 login layout; reuse assets, not generated art.
- [x] `src/ClassicUO.Client/Game/Data/SurvivorCreationPolicy.cs` — centralize current creation values and prerequisite validation used by the real UI/send path, enabling meaningful non-graphics tests. Constants mirror the tested server contract, not runtime discovery of future server tuning.
- [x] `src/ClassicUO.Client/Game/Scenes/LoginScene.cs` — single-attempt submit guard and slot/city/connection validation. Keep existing failure handling.
- [x] `tests/ClassicUO.UnitTests/Game/SurvivorCreationTests.cs` — exercise the production policy/transition seams for defaults, navigation preservation, invalid prerequisites and duplicate submission. Avoid tests that merely assert constants unused by the UI.
- [x] `BastionDocs/implementation-artifacts/m1-03-verification.md` — actual screenshots, male/female preview, invalid name, back/cancel, confirmation, ordinary creation and persisted server result; record exact build/tests and limitations.

**Acceptance Criteria:**
- Given an ordinary player starts creation, when they navigate forward/back, then only human appearance and Survivor confirmation appear and valid choices persist.
- Given confirmation, when creation is submitted, then the server produces the agreed dagger-only Survivor without any selectable stock template or allocation.
- Given invalid prerequisites or repeated input, when submission is attempted, then there is no invalid/duplicate send and the player can recover through the login flow.

## Implementation Notes

Implemented two-step Survivor flow, shared creation policy/attempt guard and zero-valued packet skill fields. Removed orphaned stock screens and profession loader under D010. Build/tests and actual UI/save/restart evidence are recorded in [m1-03-verification.md](m1-03-verification.md); live connection-drop recovery is verified; explicit rejection injection remains unverified; both packet formats now have loopback coverage.

## Spec Change Log

- November 29, 2026: Live disconnect verification exposed inherited EOF detection and relay-handler gaps that could hang creation. Expanded the affected path to NetClient.SocketWrapper.Read and the existing login relay/disconnect handling; fixed and covered with a real loopback test plus client/server drop-and-reconnect evidence. Frozen behavior expectations are unchanged.

- November 29, 2026: Owner explicitly requires removal of orphaned base code, including old class templates. Remove the unused profession/trade/city gumps and their exclusive loader/stubs; preserve shared cosmetics and live protocol metadata. This supersedes the earlier recommendation to retain legacy compile dependencies.

## Review Triage Log

All three independent review layers completed before triage. Edge-case review returned no findings. Individual findings are recorded before grouping below.

| Finding | Verdict | Evidence and route |
| --- | --- | --- |
| Blind 1: outgoing packet bytes untested | medium | Policy tests do not execute the serializer; legacy and modern layouts could diverge unnoticed. Patch: capture both actual packets and assert fields. |
| Blind 2: actual appearance navigation unverified | false | Recorded live Back/forward screenshots retain the real name/body/hair; cancellation and invalid-name recovery also ran. A graphics fixture is not required to repeat this evidence. |
| Blind 3: relay/scene disconnect integration coverage | medium | Live drop-before-submit passed, but submitted-state recovery has no direct regression test. Patch: exercise the actual relay socket and scene handler in both creation states. |
| Blind 4: orderly close at selection ignored | medium | New EOF detection emits Success, while the existing non-creation handler ignores Success; a closed character-selection screen remains displayed. Patch: include selection in the demonstrated recovery branch. |
| Blind 5: pending data before EOF untested | medium | New EOF handling must preserve queued data; existing test covers only empty idle/closed sockets. Patch: add loopback data-then-close regression. |
| Blind 6: exceptions after attempt consumption | low | Unexpected exceptions can leave the attempt consumed, but the ordinary draft is initialized and profile IOExceptions are already caught by ConfigurationResolver.Save. Broader unexpected-error recovery would add branches for rare pre-existing configuration/runtime failures. Rejected under the low-impact complexity rule; no speculative retry of an ambiguous send. |
| Blind 7: confirmation lacks name/preview | false | The appearance page already exposes the selected identity and Back preserves it; confirmation fulfills the approved starting-contract purpose. No incorrect character or lost choice was demonstrated. |
| Blind 8: duplicated server contract constants | false | Explicitly bounded prototype contract, documented update requirement, pinned server revision and actual client/server creation evidence already provide the requested cross-repository validation. Runtime tuning discovery/shared-schema generation is not required here. |
| Blind 9: city metadata boundary tests | low | Null entries, above-byte indices and invalid-before-valid selection are real branches without coverage. Patch with a small data-driven test. |
| Blind 10: stale-attempt/login-step guards untested | medium | Policy tests do not exercise the scene's identity/step gates. Patch: invoke real scene rejection paths and assert no outgoing packet. |
| Verification 1: serialized packet regression gap | medium | Pre-verified test search confirms no serializer coverage. Patch; same root cause as Blind 1. |
| Verification 2: disconnect scene regression gap | medium | Pre-verified test search confirms wrapper-only coverage; live pre-submit evidence does not cover both scene states or protect the relay subscription. Patch; same root cause as Blind 3. |

Grouped patches: packet bytes (Blind 1, Verification 1); scene disconnect integration (Blind 3, Verification 2); selection EOF recovery (Blind 4); buffered EOF regression (Blind 5); metadata boundaries (Blind 9); stale scene rejection (Blind 10). No intent gap or specification re-derivation is required; fixes use existing internal seams and demonstrated states.

All grouped patches completed. Parent reran the Release solution build and full test suite: build passed, 181 tests passed, none failed or skipped. Actual loopback packet capture covers both negotiated formats; real relay socket tests cover creation, submitted-screen and selection disconnection. No review findings deferred. Prior live creation/save/restart/navigation evidence remains valid; the final selection-recovery extension is covered by the socket/scene test, not a new graphical run.

## Design Notes

This fork is the Bastion client; a stock-shard mode is not required. Keep English copy concise and avoid technical/protocol details in the product UI. Staff creation remains a server administrative exception; test ordinary accounts. The confirmation describes starting state, not an implemented progression model or current equipment after play. The tested values must be updated alongside server tuning until a future metadata contract exists.

## Verification

- From BastionClient: `dotnet build ClassicUO.sln -c Release --nologo -v minimal`.
- `dotnet test tests/ClassicUO.UnitTests/ClassicUO.UnitTests.csproj -c Release -p:Platform=x64 --no-build --no-restore --nologo -v minimal`.
- Run the rebuilt client against a new isolated copy of the tested server; create ordinary characters through the new UI, inspect server-enforced state, reconnect/restart and preserve evidence. Keep prior saves untouched and stop test processes afterwards.
