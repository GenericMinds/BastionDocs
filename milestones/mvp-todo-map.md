# MVP todo map

Updated: November 29, 2026.

The [current projects and epics](../current-projects.md) view summarizes active work, including Carpentry Overhaul and MVP Worldmap. This checklist retains the detailed task IDs and release-wide scope.

This is the working delivery backlog for the [M0–M4 milestones](plan.md). Task grouping and dependency order are engineering proposals; they do not resolve open game-design decisions. The [decision register](../decisions.md) owns requirements and unresolved choices, and the [acceptance catalog](acceptance.md) owns A01–A36.

An unchecked parent task means its full outcome has not been demonstrated; completed bounded subitems are recorded below and in the [completed register](completed-work.md). Audit existing code before assuming an unchecked capability needs to be built from scratch. Check a task only with evidence, not merely because its code compiles. Retain task IDs when refining this map.

## The finished MVP, from the player's perspective

Either brother can enter the same persistent world as an unknown, untrained Survivor with one dagger. He can obtain scarce necessities, develop useful capabilities, rescue someone, build at a chosen site, support and equip residents, and prepare a militia. Those people can work and defend themselves during his absence while another human plays. Attacks can cause lasting losses. Players can die, lose their possessions, return safely, and recover. When everyone leaves, consequential gameplay pauses. Reconnecting and restarting preserve the same people, supplies, progress, and aftermath.

One compact region, a small construction catalog, a handful of people, a small enemy roster, and one complete threat/assault loop are the proposed first scope. The forest chapel and food expedition remain the current opening proposal. Full continent development and later supernatural player paths are outside this release.

## Dependency map

Arrows mean an integration prerequisite, not that all design work must wait. Persistence and time are tested throughout, then verified across the complete game before release.

```mermaid
flowchart TD
    F[01: Build, assets, connect, save] --> K[02: Clock and persistent state]
    F --> W[03: Custom region and content baseline]
    F --> P[04: Survivor and progression]
    K --> S[05: Food, water and scarcity]
    W --> S
    P --> S
    W --> O[06: Opening and readable play]
    P --> O
    S --> O
    K --> N[07: Rescue and residents]
    S --> N
    K --> C[08: Construction and shared control]
    W --> C
    N --> M[09: Work, training and militia]
    C --> M
    S --> M
    M --> T[10: Threats and consequences]
    W --> T
    K --> D[11: Death and recovery]
    P --> D
    W --> D
    O --> R[12: Full-loop verification and delivery]
    T --> R
    D --> R
```

## 01 — Prove the foundation

**Milestone:** M0. **Depends on:** available source and game data. **Unblocks:** every playable deliverable.

- [x] **F01** Establish the documentation baseline, repository roles, and decision/acceptance registers. Evidence: [documentation index](../README.md).
- [x] **F02** Verify server SDK discovery and planning-tool configuration. Evidence: [M0 observations](m0-foundation.md); this is not a build pass.
- [x] **F03** Inspect both build configurations and client release lineage; identify required SDKs, native libraries, protocol version, and game-data files. Resolve the observed client `net472` default before choosing a build configuration. Completed 2026-11-29: [runtime evidence](../operations/foundation-runtime.md).
- [x] **F04** Locate and validate available client data; record exact paths privately and a reproducible asset/version manifest in project documentation. Completed 2026-11-29: [runtime evidence](../operations/foundation-runtime.md).
- [x] **F05** Restore and build both repositories; record exact commands, revisions, outputs, and any blockers. Completed 2026-11-29: both Release builds passed; server 0 warnings, client 34 warnings, no errors. Existing tests also passed. [Evidence](../operations/foundation-build.md).
- [x] **F06** Start an isolated development server and connect one ordinary client, then two clients to the same world. Record the working configuration and pin the tested combination. Completed 2026-11-29: [runtime evidence](../operations/foundation-runtime.md).
- [x] **F07** Save one controlled world change, stop, restart, and observe it from both clients. Demonstrate backup and restore into an isolated development location. Completed 2026-11-29: [runtime evidence](../operations/foundation-runtime.md).

**Done when:** another session can reproduce build, connection, and save/reload from the [operations record](../operations.md). O12 local compatibility is verified; remote hosting and custom assets remain open. F07 is baseline evidence, not proof of custom-system persistence.

## 02 — Establish shared time and persistent state

**Milestone:** audit in M0; implement incrementally through M1–M4. **Depends on:** F06–F07 for runtime verification.

- [x] **K01** Initial audit of inherited timers, expiry, initialization, serialization, and session transitions completed 2026-11-29. [Findings and limits](../planning-artifacts/m1-source-audit.md). Content-level seams identified; exhaustive enabled-system coverage remains K06, and no engine change is authorized by this audit.
- [x] **K02** First session policy specified and verified: ordinary in-world players including AFK/dead count; staff-only and selection do not. [Evidence](../implementation-artifacts/m1-01-verification.md).
- [ ] **K03** Implement a persisted gameplay clock and pause/resume behavior while networking, saving, and administration remain available.
  - [x] M1-01 clock/probe implemented and tested; see [verification](../implementation-artifacts/m1-01-verification.md). K03 remains open for integration into consequential gameplay timers.
- [ ] **K04** Establish stable identity/reference and repeat-safe initialization patterns for custom people, structures, resources, and events; document version/migration handling.
- [x] **K05** Representative clock/probe disconnect and restart verified: unchanged remaining work and no catch-up/duplicate completion. [Evidence](../implementation-artifacts/m1-01-verification.md). All-system coverage remains K06.
- [ ] **K06** Maintain a timer audit as systems are enabled, including movement, combat, AI, hunger/thirst, production, training, learning, resource replenishment, and corpse/object expiry.

**Done when:** each enabled system uses the agreed time and persistence contracts. Full coverage is required at release, even if early verification uses only a small operation. **Acceptance:** A11–A13, A17–A19, A26–A27. [Specification](../specs/world-time.md).

## 03 — Create a controlled custom region

**Milestone:** M1. **Depends on:** working assets/client/server; K04 for persistent population.

- [ ] **W01** Define a compact original region layout, map dimensions/slot, arrival coordinates, paths, resource opportunities, danger areas, and expansion boundaries. Keep proposed geography and names labeled.
  - [x] Authored 256×256 prototype layout, arrival, routes, resources and danger locations delivered. Expansion-boundary design remains open. [Evidence](../implementation-artifacts/mvp-starting-world-verification.md).
- [ ] **W02** Prove terrain, statics, collision, regions, and movement match on server and both clients.
- [ ] **W03** Establish a repeatable asset pipeline: import one custom visual asset and one original animated creature; verify directions, frames, offsets, and client delivery.
- [ ] **W04** Populate the hidden, desperate encampment and peasant guards with pitchforks and torches. If adopted, use the concealed forest chapel arrangement.
- [ ] **W05** Audit and disable conflicting active stock destinations, spawns, initialization, quests, vendors, loot, magic access, travel, guards, housing safety, and starter grants. Verify fresh and saved worlds separately.
  - [x] Initial 18-discipline server locks/client hiding verified, including Cartography. Broader stock-content audit and main-runtime rollout remain. [Evidence](../implementation-artifacts/discipline-availability-verification.md).
- [ ] **W06** Add and test the minimum ambience and visual danger cues for the region; distinguish static scenery from structures intended to change.

**Done when:** ordinary players enter the intended world, can navigate it, and cannot use inherited content to bypass its rules. **Acceptance:** A02–A03, A18, A28–A29, A33. [World design](../lore/starting-region.md), [content isolation](../specs/stock-content.md).

## 04 — Make the fresh Survivor playable and progression meaningful

**Milestone:** M1, tuning in M4. **Depends on:** foundation; K03–K04 for timed/persisted learning; W02 for field testing.

- [ ] **P01** Prototype baseline and clothing resolved by D008–D009: human 20/20/20, zero earned advancement, built-in undergarments without clothing items. Client presentation is verified in M1-03; survival-resource tuning remains open (O15).
- [x] **P02** Survivor-only ordinary creation verified in [M1-02 server](../implementation-artifacts/m1-02-verification.md) and [M1-03 client](../implementation-artifacts/m1-03-verification.md): zero trained skills, no allocation/profession bonuses or starting reputation, one ordinary dagger and no other gameplay supplies. Functional base attributes and zero earned advancement are shown separately. This is creation evidence, not full A01 gameplay acceptance.
- [ ] **P03** Specify the first skill/stat advancement policy, including failed attempts, repeated useful work, trivial loops, caps, and feedback (O07). Do not silently adopt daily quotas or forced activity rotation.
  - [x] Repair policy and provisional rates implemented; final pace and broader disciplines remain. [Evidence](../implementation-artifacts/m1-04-verification.md).
- [ ] **P04** Audit all gain routes and enforce that policy on the server, separating action results from learning eligibility. Persist any required eligibility/deduplication state.
  - [x] Original repair eligibility, finite allowance and inherited-gain isolation implemented; D026 subsequently replaces the quota with resource-backed learning. [Evidence](../implementation-artifacts/m1-04-verification.md).
- [ ] **P05** Demonstrate basic mundane interaction/combat and useful survival work from the actual start; demonstrate both skill and stat development and open development across disciplines.
- [ ] **P06** Verify representative manual/automated repetition, low-skill paths, trainers, scripted rewards, reconnect, and restart cannot bypass the policy. Define the first visible recognition behavior without starting hero status (O18).
  - [x] Repair repeat/reconnect/restart safeguards verified; broader action routes and recognition remain. [Evidence](../implementation-artifacts/m1-04-verification.md).

**Done when:** a normal player can help immediately and earn understandable development without artificial training loops. **Acceptance:** A01, A04, A21–A26. [Specification](../specs/progression.md).

## 05 — Make necessities, crafting, and scarcity real

**Milestone:** M1 baseline; M2 shared provisioning; M4 tuning. **Depends on:** clock, functional start, controlled resource routes.

- [ ] **S01** Specify initial food/water access, needs, warning stages, shortages, reserves, and consumption for players and NPCs (O08).
- [ ] **S02** Implement actual scarce provisions, needs, storage, transfer, and consumption; keep beginner acquisition possible without unavailable tools or skills.
- [ ] **S03** Implement a small useful gathering/cooking/crafting/repair loop with real inputs, outputs, and infrastructure. Distinguish production from advancement eligibility.
  - [x] Finite-material repair and shared storage verified in the prototype; ordinary starting-world hammer acquisition remains. [Evidence](../implementation-artifacts/m1-04-verification.md).
- [ ] **S04** Define crude early equipment and later quality-gear boundaries, plus scarce gold sources/sinks and any vendor behavior (O16). Audit every acquisition route.
- [ ] **S05** Verify concurrent transfers, repeat deliveries, crafting/salvage, loot, vendor sales, restart, and empty-world time conserve resources and do not create supply/gold farming loops.

**Done when:** scarcity affects decisions without making the dagger-only start unwinnable. **Acceptance:** A08, A12, A24, A27, A29–A31, A36 if the opening is adopted. [Economy](../specs/economy.md), [needs/provisions](../specs/survivors-communities.md).

## 06 — Deliver an understandable opening

**Milestone:** M1; refine in M4. **Depends on:** playable region, Survivor, necessities, and authoritative state.

- [ ] **OPE01** Resolve the opening proposal's NPC, location, supply opportunity, dialogue, and beginner concealment/detection behavior (O19).
- [ ] **OPE02** If adopted, implement the food request, village warning, and viable avoidance route outside the lesser commander's territory without temporary trained skills or mandatory boss combat.
- [ ] **OPE03** Implement enough UI/feedback to understand needs, useful actions, learning eligibility, inventory transfers, danger, and retreat. Exact UI form remains an implementation choice.
- [ ] **OPE04** Verify optional participation, independent exploration, later arrivals, concurrent deliveries, and persistent depleted supplies/changed enemies. No per-character world reset or unlimited rewards.

**Done when:** a new ordinary player understands a useful next action and can act on danger information. **Acceptance:** A01, A04, A28, A30, conditional A34–A36. If the chapel proposal changes, retain equivalent immediately playable survival and record the replacement design. [Specification](../specs/opening.md).

## 07 — Rescue persistent people and support residents

**Milestone:** M1 essential roster; M2 rescue loop. **Depends on:** K04, basic needs, and reachable world locations.

- [ ] **N01** Define the essential starter roster and what staying alive means for injury, capture, displacement, and service availability (O01).
- [ ] **N02** Implement protection on those identities across combat, hunger/thirst, restart, and membership changes without duplicate people or farmable corpses.
- [ ] **N03** Specify ordinary NPC lifecycle, loss, captivity/recovery, and replacement boundaries (O10); implement the first bounded subset.
- [ ] **N04** Rescue one named survivor, move the same person to a community, preserve identity/history, and prevent simultaneous/repeated rescue duplication.
- [ ] **N05** Support residents with reachable stores and save needs, membership, location, assignment, and equipment. Provide understandable status and commands.

**Done when:** both players observe the same person and responsibilities before and after restart; ordinary losses remain possible. **Acceptance:** A05–A06, A08, A14, A18–A19, A30, A32. [Specification](../specs/survivors-communities.md).

## 08 — Build at player-selected sites with explicit control

**Milestone:** M2. **Depends on:** region/collision, K04, and real resource accounting.

- [ ] **CST01** Define the first shelter/storage/workstation/defense catalog and terrain/support/reachability rules (O05). Full eventual freedom remains the destination.
- [ ] **CST02** Define shared membership, command, storage, building, demolition, theft, and PvP permissions before enabling conflicting actions (O06).
- [ ] **CST03** Implement placement and resource costs at valid player-chosen locations, with persistent condition and ownership/control references.
  - [x] Supply-pile valid placement, costs and persisted condition verified. [Evidence](../implementation-artifacts/construct-lifecycle-verification.md).
- [ ] **CST04** Implement repair, damage, destruction, and selected salvage behavior; ensure residents and enemies can interact with defenses and access required spaces.
  - [x] Supply-pile three-state art, hostile damage, spill and rebuild verified. General enemies and protected-origin wreck clearing remain. [Evidence](../implementation-artifacts/construct-lifecycle-verification.md).
- [ ] **CST05** Test invalid placement, unauthorized actions, duplicate placement/retry, reload, and destruction/rebuilding. Do not resurrect destroyed structures through initialization.
  - [x] Bounded construction placement/retry/restart/destruction checks verified; wider permissions/catalog remain. [Evidence](../implementation-artifacts/construct-lifecycle-verification.md).

**Done when:** a functional community can exist away from preset hubs and its construction has persistent consequences. **Acceptance:** A07–A08, A10, A14, A18–A19. [Specification](../specs/construction.md).

## 09 — Make work, training, and militia useful

**Milestone:** M2 first job; M3 defense. **Depends on:** residents, reachable resources, constructed/authored workplaces, and command policy.

- [ ] **MIL01** Assign a resident one useful job tied to real supplies and infrastructure; persist its inputs, output, and progress.
- [ ] **MIL02** Specify and implement militia training with equipment, saved individual progress, and time competing with other work.
- [ ] **MIL03** Equip actual defenders and implement a bounded set of standing orders for ordinary defense, shelter, or retreat; define which orders are supported.
- [ ] **MIL04** Demonstrate that supplies, equipment, training, and placement change defense outcomes while the owner is absent and another human remains online.

**Done when:** prepared residents can contribute and defend without constant player direction. **Acceptance:** A08–A10, A19, A32. [Specification](../specs/survivors-communities.md).

## 10 — Introduce threats that can reverse progress

**Milestone:** M3; tune in M4. **Depends on:** timed persistent state, defenders, resources, mutable structures, and ordinary loss rules.

- [ ] **T01** Choose the first threat/source and enemy roster, pressure/replenishment policy, warnings, and concrete hunting/captivity scope (O11, O17). A portal-opening threat is proposed, not selected by this checklist.
- [ ] **T02** Implement one bounded corruption/source model and one complete assault with persistent participants, targets, progress, and aftermath.
- [ ] **T03** Let appropriate attackers damage defenses and cause real resident/supply losses; preserve the essential-identity exception without protecting whole communities.
- [ ] **T04** Demonstrate both a prepared defense and a meaningful defeat, including owner absence. Persist destroyed or occupied state and the supported recovery route.
- [ ] **T05** Pause/restart mid-assault and resume without healing, duplicated attackers, reset progress, or arbitrary observer-dependent outcomes.

**Done when:** threats are understandable, preparation matters, and losses persist. **Acceptance:** A09–A14, A18–A20, A32–A33; A35–A36 for the proposed commander. [Specification](../specs/threats.md).

## 11 — Make death and recovery consistent

**Milestone:** implement before serious gameplay tests; final verification in M4. **Depends on:** character flow, safe region choices, persistent inventory, and clock.

- [ ] **DTH01** Specify valid safe return and fallback if the preferred refuge is unsafe (O03); choose corpse access, decay, delay, post-death aid, and retention/penalty details (O04).
- [ ] **DTH02** Transfer all equipped and carried gameplay possessions, including currency and nested contents, to the death location; override inappropriate blessed/insured/newcomer retention without damaging bookkeeping objects.
- [ ] **DTH03** Return the same character alive to a validated safe destination, with no automatic replacement dagger/supplies unless separately decided.
- [ ] **DTH04** Verify inventory conservation, safe fallback, nested containers, loot permission, corpse expiry/pause, and save/reload around death/return.

**Done when:** dying has the intended loss and a viable route back into play, with no duplicate/lost inventory from the transition. **Acceptance:** A15–A17, A19. [Specification](../specs/death.md).

## 12 — Verify, tune, and make the MVP reproducible

**Milestone:** M4. **Depends on:** integrated workstreams 01–11, with the opening's conditional scope resolved.

- [ ] **R01** Run a complete solo session and a two-player session: survive, progress, rescue, provision, build, train, defend, lose, recover, and reclaim. Use ordinary accounts.
- [ ] **R02** Execute A01–A36, recording conditional applicability and actual evidence; fix failures and retain retest history. Cover retries, concurrent actions, reconnect, initialization, pause, and restart across systems.
- [ ] **R03** Resolve the multi-day endurance interpretation and expected pressure (O02); tune provisions/training/pressure against that explicit target rather than assuming 48–72 active hours.
- [ ] **R04** Measure responsiveness for the agreed two-client population, navigation, AI, and saves; set and verify practical targets (A20).
- [ ] **R05** Playtest clarity, opening viability, scarcity, useful repetition, progression, defeat, and rebuilding; distinguish enjoyment findings from automated correctness.
- [ ] **R06** Document/package the tested server/client/asset versions and repeatable setup, shutdown, backup, restore, and update steps for both players. Record known limitations without calling failed acceptance complete.

**Done when:** the [acceptance catalog](acceptance.md) has evidence for the agreed release scope, the full loop is practically playable, and the tested setup can be reproduced. Final balance remains tunable, but confirmed behavior cannot be silently removed to declare completion.

## Recommended next work packet

1. Integrate finite carpentry-hammer acquisition into the authored starting world, retaining the dagger-only start. Verify ordinary Survivors can obtain wood/tools, build, store supplies and repair together.
2. Use the [gathering-to-production baseline](../planning-artifacts/lumberjacking-carpentry-pacing.md) to integrate harvesting learning, active-time depletion and persistence. Measure wood-gathering effort/yield and Carpentry/Dexterity gains over active playtime against the agreed inherited baseline (D028); provisional rates are implemented, final pacing is not proven.
3. Implement the approved clearing of player-built wrecks with persistent origin protection for authored/procedural objects. Integrate appropriate world enemies separately from the isolated hostile fixture.
4. Continue the worldmap stream with the full ordinary-player route and cooperative supply return. Then connect needs/provisioning and the opening before broader rescue, militia, assaults and death/recovery.

A next wooden recipe and quality progression still need design. This proposed order adds no new gameplay decisions. See [completed work](completed-work.md) and [current projects](../current-projects.md); do not reschedule M1-01–M1-04 as unimplemented.

## Maintenance

Keep this file as the task-status home; avoid duplicating checkboxes in each specification. Add evidence links and dates when tasks complete. Record design answers in decisions.md and update the owning specification before checking dependent implementation tasks. Refine tasks into smaller units as source inspection reveals the work; do not estimate completion dates from an unverified foundation.
