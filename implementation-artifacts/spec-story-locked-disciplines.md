---
title: 'Hide and enforce story-locked player disciplines'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: 'f1988860d43224408a2dc9fd2202871224f28c4b'
baseline_client_commit: 'aca6dcd7717551e196640fe4ffaec3453718a1b4'
baseline_docs_commit: '0815d59deb073876222399c3d0e98ffd612d3d9e'
route: 'dispatch'
review_loop_iteration: 0
context: ['{project-root}/BastionDocs/specs/progression.md', '{project-root}/BastionDocs/specs/stock-content.md']
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Inherited skills and spell interfaces expose powers that Bastion players should discover through later story arcs. An empty skill value or hidden button does not prevent their use.

**Approach:** Enforce unavailable player disciplines on the server and hide their client skill and ability entries. Preserve their identifiers and reusable implementations for future earned access. This delivery introduces the initial lock, not the stories or their rewards.

## Boundaries & Constraints

**Always:** Lock player spellcasting, including Magery, Chivalry, Necromancy, Mysticism and Spellweaving, and Poisoning and bard capabilities (Musicianship, Peacemaking, Discordance, Provocation). Apply to ordinary players, including legacy player characters. Preserve enemy supernatural attacks and incoming poison hazards. Keep existing skill values, caps, saves, item identities and macro IDs intact. Server rejection precedes expenditure or effects; client suppression is presentation, not security. Later personal unlocks must not automatically grant powers to everyone.

**Owner-approved scope:** Also lock/hide Evaluating Intelligence, Meditation, Spirit Speak, Inscription and Imbuing; retain Resisting Spells and Focus. Lock/hide Bushido and Ninjitsu including their special moves. Block player poison production, application and offensive poison effects, while retaining enemy poison and incoming hazards. All four bard skills, Necromancy and Chivalry are explicitly confirmed. Approval: owner agreed to these recommendations and instructed implementation on November 29, 2026.

**Owner amendment:** Cartography is also locked and hidden pending a redesigned mapping concept. Keep the world map, minimap and ordinary navigation UI available. This does not implement the future mapping system.

**Never:** Implement story arcs, grant powers, erase skills, delete NPC-dependent spell code, renumber network IDs, change expansion settings or progression rates, or treat this as removal of every magical item property. Do not overwrite the running playtest save or deploy while the owner is playing.

## I/O & Edge-Case Matrix

| Scenario | Input / State | Expected Output / Behavior | Error Handling |
|---|---|---|---|
| Ordinary player | Locked spell/skill through normal UI, macro, scroll or wand | No action, resource spend or advancement | Brief unavailable message |
| Existing profile | Saved hotbar, spellbook or macro referencing locked ability | Hidden unusable control; saved mapping retained | No crash or remapping |
| Login/reconnect | Fresh or existing character | Same locked presentation and enforcement | No default unlock window |
| Enemy | Hostile casting or poison attack | Retains existing behavior | Existing rules apply |
| Mundane action | Carpentry, hiding, weapon combat or first aid | Remains available under existing rules | Existing rules apply |

</frozen-after-approval>

## Code Map

- Server `Projects/UOContent/Mobiles/PlayerMobile.cs`: `AllowSkillUse` and inherited virtual `CheckSpellCast` support ordinary-player policy without engine edits.
- Server `Spells/Base/Spell.cs`: `Cast` calls the virtual cast hook; inspect cast completion for delayed validation. `SpecialMove.cs` is a separate combat ability path.
- Server `Skills/SkillCheck.cs`: gain gates; existing `Bastion/Learning/RepairLearningPolicy.cs` suppresses stock Survivor gains only under its prototype setting.
- Server `Items/Skill Items/Musical Instruments/BaseInstrument.cs`: direct music bypasses skill-use packets. `Skills/Poisoning.cs` has targets and delayed application.
- Server `Items/Weapons/Abilities/{InfectiousStrike,SerpentArrow}.cs`, `Items/Skill Items/Ninjitsu/NinjaWeapons.cs`, `Items/Weapons/BaseWeapon.cs`, legacy knife/sword/spear classes and `Engines/Craft/DefAlchemy.cs`: poison scope-dependent paths.
- Client paths below are under `src/ClassicUO.Client/`: `Game/UI/Gumps/StandardSkillsGump.cs`, `SkillGumpAdvanced.cs`, `SpellbookGump.cs`, `SkillButtonGump.cs`, `UseSpellButtonGump.cs`; `Game/UI/Controls/MacroControl.cs`; `Game/GameActions.cs`. Preserve enum-indexed selections when filtering.
- Client `Network/PacketHandlers.cs` extended `0xBF` dispatcher and `Game/World.cs:Clear` support a versioned availability snapshot and character-session reset. `SkillProgressBar.cs:AddSkill` exposes gain notifications.

## Tasks & Acceptance

**Execution:**
- [x] Server `Projects/UOContent/Bastion/Progression/DisciplineAvailability.cs` — centralize the approved initial catalog and ordinary-player checks; keep policy separate from stock skill lock arrows.
- [x] Server code-map hooks — enforce casting, skills, direct music, advancement and approved poison/martial scope, including delayed work; retain staff testing and NPC behavior.
- [x] Server `Bastion/Progression/DisciplineAvailabilityProtocol.cs`, client `Network/PacketHandlers.cs` and `Game/World.cs` — send a versioned character-bound availability snapshot on login through an unused private extended subcommand; reject malformed/version/identity mismatches and reset on logout. Default restricted disciplines to unavailable. Future stories can reuse this channel; no grant interface now.
- [x] Client `Game/Data/DisciplineAvailability.cs` and mapped UI/action files — suppress grouped/flat/search results, spell controls, gain notices and macro choices, and block stale local requests. Refresh after snapshots. Filter mixed mastery books per ability so mundane entries survive; no client toggle grants access.
- [x] Server `Projects/UOContent.Tests/Tests/Bastion/DisciplineAvailabilityTests.cs` and client `tests/ClassicUO.UnitTests/Game/DisciplineAvailabilityTests.cs` — test enforcement, catalog agreement, stable IDs, stale controls, reconnect initialization and permitted mundane/NPC behavior.
- [x] Docs `decisions.md`, `specs/progression.md`, `specs/stock-content.md` and `implementation-artifacts/discipline-availability-verification.md` — record the approved catalog, retained dependencies, evidence and future-unlock boundary.

**Acceptance Criteria:**
- Given an ordinary player with existing spell items and trained values, when a locked action is requested through any covered entry point, then it fails without cost or progression.
- Given either skill-list UI and a saved profile, when opened or restored, then unavailable entries are absent and remaining skill/macro identifiers are unchanged.
- Given a reconnect or server restart, when the same character returns, then locked access remains unavailable and existing values/items remain preserved.
- Given a hostile NPC or mundane player activity, when used, then this policy does not disable it.

## Implementation Notes

- Server portion implemented by `implement_discipline_locks`; client portion is next, sequentially. Parent owns final integration, independent review and live verification. Do not redo the server implementation; inspect it for the wire contract and report integration gaps.
- Implemented wire: extended packet `0xBF`, private subcommand `0xBA51`, total packet length 18; version byte 1, character serial uint32, unavailable-skill mask uint64, all integers network big endian. Ordinary mask IDs after the Cartography amendment: 9,12,15,16,22,23,25,29,30,32,46,49,51,52,53,54,55,56. Staff mask zero. Login sends a snapshot. Server policy is not a saved entitlement system.
- Server Release build passed with zero warnings/errors; six focused tests passed. Content suite passed 1522 tests before the final stale-special-move guard and test precondition improvements; parent must rerun final integration suite. Live checks pending.
- Parent separately added `current-projects.md` and index links at the owner's request. Preserve these changes. Next implementer owns the client policy/protocol/UI/tests portion; parent will update final documentation/evidence.

## Spec Change Log

## Review Triage Log

| Finding | Verdict | Evidence and route |
|---|---|---|
| Blind 1: online access changes leave stale client policy | medium | PlayerMobile.OnAccessLevelChanged exists but does not send the snapshot; patch that existing hook. |
| Blind 2: retained Meditation contributes regeneration | medium | RegenRates directly reads the retained skill; patch availability checks around the effective value without erasing training. |
| Blind 3: retained Bushido contributes parry | medium | BaseWeapon.CheckParry directly reads Value/NonRacialValue; patch those effective values. |
| Blind 4: hidden Down-locked skills can lose training | medium | SkillCheck.Gain's reduction loop ignores availability; patch the existing eligibility condition. |
| Blind 5: combat-book navigation reaches hidden poison pages | medium | Controls are hidden but ChangePage still accepts the corresponding detail pages; patch page selection to skip them. |
| Blind 6: skill groups collapse on policy revisions | low | Initial load already minimizes groups; runtime policy changes currently occur only in administrative testing. Reject extra state-restoration complexity for this rare cosmetic case; avoid redundant identical-mask revisions as a direct correction. |
| Blind 7: queued progress notices survive policy changes | low | Requires a notice queued while unrestricted followed by administrative demotion. Reject added queue-management machinery for this rare cosmetic case; ordinary sessions never gain locked skills. |
| Blind 8: snapshot test bypasses login wiring | medium | Direct helper tests do not prove event registration or dispatch; patch integration tests. Runtime ordinary login alone cannot prove packet arrival because its default mask is already restricted. |
| Blind 9: no-cost fixtures lack valid control actions | medium | Rejection checks may pass because underlying items cannot otherwise act; strengthen focused fixtures/control assertions. |
| Edge 1: empty spell macro dropdown throws | high | Filtering produces zero labels; ComboboxGump.Max requires a nonempty sequence. Patch by omitting the empty dropdown and retaining the saved action. |
| Verification 1: lifecycle dispatch/reset untested | medium | Accepted regression gap, same root as Blind 8; exercise actual handler and World.Clear, not only helpers. |
| Verification 2: filtered macro selection mapping untested | medium | Predicate tests do not verify the selected original enum or retained unavailable action. Patch regression coverage for the existing mapping. |
| Parent 1: poison trap crafting remains available | medium | DefTinkering exposes PoisonTrapCraft independently of DefAlchemy; patch its existing CanCraft path and target completion guard. |

All accepted entries are local corrections or regression tests using existing state and interfaces. No new story rules, save schema or public protocol are required. Patches run sequentially, followed by final parent verification.

All accepted patches completed. Parent inspected the patched diffs and reran full suites: 2,636 server tests and 190 client tests passed, no skips. Both Release builds passed (server zero warnings/errors). No accepted defect was deferred. Two rare administrative presentation findings were rejected as low-impact complexity; see their individual rows. Runtime evidence and limits are recorded in [verification](discipline-availability-verification.md).

## Verification

- Run both Release builds and relevant server/client tests; expand to suites after integration.
- In an isolated copied save, test ordinary and staff characters, direct spell/skill requests, scroll/wand and poison routes, both skill UIs, macro choices and restored hotbars.
- Capture client visibility and reconnect/restart evidence separately from automated results. Preserve the active world session until a coordinated reload.
