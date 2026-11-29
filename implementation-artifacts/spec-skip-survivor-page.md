---
title: 'Create directly from appearance and name'
type: 'feature'
created: '2026-11-29'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
---

<frozen-after-approval reason="owner explicitly requested skipping the redundant Survivor page">

## Intent

Remove the Survivor confirmation page. After choosing appearance and a valid name, Create Character submits creation directly. Back returns to character selection without sending. Retain a compact explanation of the fixed untrained, dagger-only start and distinguish functional base attributes from earned advancement. Keep server-owned starting rules, supported creation packets, name validation, advertised destination/free-slot selection, duplicate/stale attempt rejection and disconnect/error recovery. Remove the orphaned confirmation gump and its page-specific state rather than hiding it.

</frozen-after-approval>

## Implementation Notes

- Small client-only flow change, no protocol or save migration and no server changes/deployment. Code map: CharCreationGump.cs, CreateCharAppearanceGump.cs, SurvivorCreationPolicy.cs, SurvivorConfirmationGump.cs (delete), SurvivorCreationTests.cs.
- Appearance validation continues before submission. LoginScene remains authoritative for current-attempt/current-step checks, destination validation, normalization and packet send. Error dismissal returns to appearance; failed prerequisite checks do not consume the attempt.
- Verify Release build, creation tests/full client suite, source references and in-client presentation where available. Distinguish automated flow evidence from visual/live creation evidence.

## Review triage

Independent blind review; no other layers configured for this one-shot change.

| Finding | Verdict and evidence | Resolution |
|---|---|---|
| Policy-only test does not establish UI-owner submission wiring | Medium verification gap: it could pass with the owner call removed. | Added actual CharCreationGump → LoginScene → loopback packet test: one submit, no double-submit, Back without packet, unchanged normalized attributes. Existing name-validation and stale/disconnect/prerequisite tests retained. Art-dependent button rendering is outside this automated test. |
| Base attribute label omits “each” | Low: could imply 20 total rather than each stat. | Changed compact label to “Base stats: 20 each”; earned stats remain separately shown. |
| SetCharacter wrapper conceals submission side effect | Low: wrapper now sends rather than only storing data. | Renamed owner action SubmitCharacter; draft setter remains a setter. |

## Verification

- Release solution build passed with inherited warnings and zero errors (24 warnings in the recorded full build).
- Final client suite: 191 passed, none failed/skipped. New loopback test exercises production owner submission and receives exactly one modern creation packet; existing tests cover both packet formats, normalization, names, missing metadata, stale attempts and disconnection.
- Source reference search found no remaining confirmation-gump/confirmation-state references; the unused gump file and Back/confirmation state were removed. Git whitespace checks and documentation links passed.
- Isolated client launched and connected to the existing disposable test world during investigation. Automated desktop input was inconsistent, so no successful live appearance → creation playtest or visual fit acceptance is claimed. Final layout and live invalid-name/error dismissal remain manual follow-up. Test client/server were stopped; the user's main runtime was not changed.
- No server code, save schema, starter grant, skill/stat baseline or live deployment changes. Historical M1-03 evidence remains intact and describes its original two-page flow.
