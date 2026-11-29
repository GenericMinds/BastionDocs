---
title: 'M1-02: Server-owned Survivor creation'
type: 'feature'
created: '2026-11-29'
status: 'done'
baseline_commit: '64180becf35b3a0c79a23de2378b9c982cf7fc7a'
route: 'dispatch'
review_loop_iteration: 0
context:
  - '{project-root}/BastionServer/CLAUDE.md'
  - '{project-root}/BastionDocs/specs/progression.md'
---

<frozen-after-approval reason="human-owned intent — do not modify unless human renegotiates">

## Intent

**Problem:** Ordinary character creation currently accepts stock templates and grants trained skills, equipment, money and newcomer privileges. It does not enforce Bastion's untrained, single-dagger Survivor start.

**Approach:** Enforce a server-owned creation policy for new ordinary characters, retaining validated appearance/name inputs and the network/account infrastructure. Persist their functional baseline distinctly from subsequent raw advancement. Matching client presentation follows in M1-03.

## Boundaries & Constraints

**Always:** Zero trained skill Base, zero initial earned stat advancement, zero initial fame/karma and no profession grant. Exactly one ordinary dagger as the only granted wearable/carried item, apart from the required container root; no gold, book, candle, ticket, armor, food, water, tools, magical books, or TestCenter supplies. Preserve the container root and staff creation behavior. Remove the hidden human effective-skill floor for Survivors. Fixed server-owned arrival ignores accepted submitted city/profession choices. Appearance choices must be validated for the selected body/race.

**Never:** Change the engine or client; migrate/delete existing characters; rewrite stock save formats; claim full progression enforcement, custom geography, survival balance, or full A01 acceptance. Do not treat the temporary test arrival as canonical refuge geography. No temporary trained-skill boosts.

**Owner-approved prototype choices:** Strength/Dexterity/Intelligence 20/20/20 as functional base attributes with zero earned advancement; no granted clothing items: use built-in human body undergarments; human-only creation, retaining documented base carrying/regeneration formulas but removing the hidden skill floor. Values remain tunable through playtesting. Mana does not grant player magic.

## I/O & Edge-Case Matrix

| Scenario | Input / state | Expected result | Error handling |
| --- | --- | --- | --- |
| Ordinary creation | Either supported creation packet; stock/altered allocations and profession | Same Survivor baseline and permitted appearance; single dagger; fixed arrival | Preserve upstream account/packet validation |
| Invalid request | Invalid city index, full account, account already in world | No new usable character or duplicate grants | Existing failure path remains |
| Privileged creation | Staff account creates a character | Existing distinguishable staff path | No ordinary-player promotion |
| Reconnect/restart | Existing Survivor or old stock character | Persist same character/baseline/items; no re-grants or automatic conversion | Broken baseline references must not create a second character |
| Functionality | Fresh ordinary Survivor | Can move, equip/carry dagger and perform a basic mundane interaction at zero trained Base | Record actual failures; never hide them with staff skill grants |

</frozen-after-approval>

## Code Map

Paths relative to BastionServer; baseline `64180becf35b3a0c79a23de2378b9c982cf7fc7a`.

- `Projects/UOContent/Engines/Character Creation/CharacterCreation.cs`: CreateMobile allocates account slot; OnCharacterCreated owns all grants, skill/stat assignment and arrival. Branch before ordinary stock grants, preserving staff behavior and failure checks.
- `Projects/UOContent/Network/Packets/IncomingAccountPackets.cs`: 0x00 and 0xF8 share CreateCharacter; skill count follows negotiated capability. Preserve account/city validation and exercise both packet forms.
- `Projects/UOContent/Mobiles/PlayerMobile.cs`: manual version-34 persistence; RacialSkillBonus supplies hidden 20 floor. Avoid broad serialization changes.
- `Projects/Server/Skills.cs`: effective values include attribute contributions independently of Base; read only. Zero training is not a claim of zero functional ability.
- `Projects/UOContent/Items/Weapons/Knives/Dagger.cs`, `BaseWeapon.cs`: ordinary dagger weighs one and needs Strength 10 in the tested expansion. No trained-skill equip prerequisite.
- `Projects/UOContent.Tests/Tests/Bastion/BastionTimeIntegrationTests.cs`: reusable ordinary/staff account and NetState test setup; sequential fixtures and cleanup conventions.

## Tasks & Acceptance

**Execution:**
- [x] `Projects/UOContent/Bastion/Creation/SurvivorCreation.cs` — explicit creation policy and validated configured test arrival. Retain New Haven Trammel `(3503,2574,14)` only as the already-tested disposable baseline. Put the dagger in the backpack; equip ability is verified separately.
- [x] `Projects/UOContent/Bastion/Creation/SurvivorMobile.cs` — content-level PlayerMobile subtype with generated persistence for versioned starting baseline and overridden racial skill floor. Audit exact-type assumptions before selecting this approach. Native raw attributes persist through base serialization; expose initial baseline and net raw advancement without temporary modifiers. This is not the later learning-eligibility ledger.
- [x] `Projects/UOContent/Engines/Character Creation/CharacterCreation.cs` — instantiate Survivor subtype for ordinary accounts and apply policy before stock grants; preserve staff creation. Validate arrival before allocating an ordinary character.
- [x] `Projects/UOContent/Bastion/Creation/SurvivorRags.cs` — no clothing grant. Retain only if needed to load prior disposable prototype saves; never add to new Survivors.
- [x] `Projects/UOContent.Tests/Tests/Bastion/SurvivorCreationTests.cs` — packet-boundary tests, malformed/altered requests, staff separation, all carried/bank grants, young state, base/effective skills, attributes, appearance, dagger use and save round trips.
- [x] `BastionDocs/implementation-artifacts/m1-02-verification.md` — isolated ordinary-client creation and restart evidence, unchanged old-character behavior, limitations, and updates to decisions/specs/backlog.

**Acceptance Criteria:**
- Given accepted ordinary creation requests with different allocations/professions/cities, when processed, then each resulting character satisfies the same documented Survivor starting contract.
- Given a fresh Survivor, when inspected and used without staff assistance, then trained skills and initial earned advancement are zero, grants are bounded, and basic movement/dagger use work.
- Given a saved Survivor and existing stock character, when restarted, then identity/baseline/inventory survive without duplicate grants or converting the stock character.

## Implementation Notes

Implemented ordinary Survivor branch, generated baseline persistence, plain Item rags, validated disposable coordinates and 11 automated regression cases. Narrowly updated AnimateDeadSpell exact-player-type exclusion for subclass compatibility. See [verification](m1-02-verification.md) for actual client movement/equip/restart evidence and explicit limits; successful resource acquisition and full A01 remain unverified.

Review fixes completed and verified: supported/clear arrival geometry, creation logging, all-three-stat persistence assertions and AnimateDead subtype regression. D009 removes the rags grant; current client evidence confirms built-in undergarments and a sole dagger through restart. Final build clean and 2,533 tests passed. No findings deferred; successful resource acquisition remains later gameplay verification.

## Spec Change Log

Owner revision during implementation: replace the cosmetic-rags grant with built-in body undergarments. New characters receive only the dagger plus necessary container infrastructure. Preserve earlier test evidence as historical; re-run creation/inventory and restart checks against revised behavior. Baseline attributes and human-only policy remain approved.


## Review Triage Log

| Finding | Verdict | Evidence / disposition |
| --- | --- | --- |
| Blind 1: in-bounds blocked/unsupported arrival | medium | Configured coordinates pass without geometry validation and are used before any movement test. Add existing map fit/surface check before account allocation, ignoring other mobiles so a player at arrival does not deny creation. Patch and test. |
| Blind 2: missing successful creation audit log | low | Survivor early return bypasses stock log. Restore equivalent logging in the ordinary branch; retain no stock welcome grants. Patch. |
| Blind 3: round-trip test shares existing item references | low | Accurate limitation of the unit test, which checks field persistence/no constructor grants. Independent isolated runtime reload already restored Survivor and inventory with stock players. Additional automated whole-world fixture is not needed for this narrow change; no corrupt result demonstrated. Reject extra fixture complexity. |
| Blind 4: all baseline defaults equal; only Strength advancement tested | medium | Distinct generated fields/properties could be miswired without test failure. Patch test with distinct raw values and all three advancement assertions across reload. |
| Blind 5: AnimateDead subclass regression not tested | medium | Inheritance assertion cannot detect a reverted spell predicate. Add qualifying Survivor, creature and ownerless target cases. Patch. |
| Edge 1: configured unsupported/blocked arrival | medium | Same verified creation-allocation problem as Blind 1; same patch. |
| Verification 1: AnimateDead target rejection regression gap | medium | Filed gap accepted; exercise actual spell target path with a qualifying Survivor corpse. Same patch as Blind 5. |

## Design Notes

Use additive content persistence, not a rewrite of PlayerMobile's manual save contract. Character creation is this story's enforcement boundary: stock learning routes and other acquisition systems remain unfinished work. Existing physiological defaults remain compatibility scaffolding until the needs policy is implemented; do not advertise starvation balance or an opening supply loop. Client screens may still offer stock choices until M1-03, but those choices cannot confer grants.

## Verification

- From BastionServer: `dotnet build ModernUO.slnx -c Release --nologo -v minimal`.
- `dotnet test ModernUO.slnx -c Release --no-build --no-restore --nologo -v minimal`.
- Use a new isolated runtime and ordinary test account to create, inspect, move, equip dagger, save/restart and inspect again. Preserve M0/M1-01 worlds and distinguish packet tests from actual client observations.
