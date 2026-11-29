# BastionDocs

Bastion is an original medieval apocalypse survival game built with **BastionServer (ModernUO)** and **BastionClient (TazUO)**. This repository is the authoritative home for its specifications, lore, world decisions, architecture, and development evidence.

## Start here

See [Current projects and epics](current-projects.md) for Carpentry Overhaul, MVP Worldmap and the other active workstreams, with current evidence and next steps.

1. [Vision](vision.md): the game we are building and the experience to preserve.
2. [Decision register](decisions.md): 46 confirmed decisions, 19 open choices, and subsequent session decisions.
3. [Delivery plan](milestones/plan.md) and [M0 foundation](milestones/m0-foundation.md): current scope and next evidence needed.
4. [Acceptance catalog](milestones/acceptance.md): 36 observable checks, all currently Not run.
5. [MVP todo map](milestones/mvp-todo-map.md): concrete workstreams, dependencies, and the recommended next work packet.

## Current status — November 29, 2026

Documentation baseline established; M0 is in progress. Both Release builds passed, with 2,479 server tests and 160 client tests passing. The client has 34 build warnings. [Build evidence and commands](operations/foundation-build.md) are recorded. UO data 7.0.118.46, two ordinary clients, shared equipment state through restart, and isolated backup restore are now verified; see [runtime evidence](operations/foundation-runtime.md). F01–F07 are complete. The [initial source audit](planning-artifacts/m1-source-audit.md) and [M1 implementation packet](planning-artifacts/m1-implementation-plan.md) are recorded. D005–D007 select starting-attribute representation, prototype learning direction, and session eligibility. M1-01 is implemented and reviewed: persisted active time and a timed probe passed 39 new tests and two-client save/restart checks; total server tests now 2,518. See [verification](implementation-artifacts/m1-01-verification.md). M1-02 server-owned Survivor creation is also implemented and reviewed: human, 20/20/20, zero trained skills, one dagger and built-in undergarments with no clothing item. Final server suite: 2,533 passed. [Creation evidence](implementation-artifacts/m1-02-verification.md). M1-03 client creation is implemented and reviewed: appearance/name followed by Survivor confirmation, orphaned profession screens removed, and disconnect recovery fixed. Final client suite: 181 passed; live creation, save/restart and reconnect evidence is recorded in [client verification](implementation-artifacts/m1-03-verification.md). D010 establishes ongoing orphaned-code cleanup. Numeric tuning and broader gameplay verification remain. No Bastion gameplay acceptance is claimed.

## World and lore

The [rundown chapel pass](implementation-artifacts/rundown-chapel-verification.md) adds worn stone flooring, damaged furnishings, bedding, rubble and seated living residents. Client appearance, both residents' dialogue and seated poses after reconnect are verified; prone poses remain unsupported by the inspected baseline.

The opt-in [starting-world implementation](implementation-artifacts/mvp-starting-world-verification.md) now supplies a reproducible 256×256 chapel–farm loop and finite persistent population. Review fixes, 2,598 server tests, 181 client tests and five route checks passed. Isolated seed/save/restart preserved the population; chapel rendering, short ordinary movement and NPC directions passed after fixing client map initialization order. [Activation instructions](operations/starting-world.md). The full expedition, encounter balance and complete death/needs gameplay remain unverified.

Subsequent work: server orphaned starter-template cleanup passed a zero-warning build, all 2,544 tests and isolated world loading/save/restart; see [evidence](implementation-artifacts/m1-server-template-cleanup-verification.md). D011–D012 select the first repair-learning activity and finite per-need allowance, with rates/caps still open. D013 establishes the ignored local UO asset baseline in the new BastionAssets repository; client login/rendering from that copy passed. No independent asset pack or GitHub asset remote is claimed.

- [World, tone, vocabulary, and unresolved truths](lore/world.md)
- [Starting region and proposed forest chapel opening](lore/starting-region.md)
- [MVP starting worldspace and encounter plan](planning-artifacts/mvp-starting-worldspace.md): original layout and first-session checklist; see implementation evidence for the delivered subset.
- [Demons and cultists](lore/enemies.md)
- [Later magic, the Hallowed, and angels](lore/future-supernatural.md)

## System specifications

| Specification | Owns |
| --- | --- |
| [World time](specs/world-time.md) | Shared simulation, empty-world pause, remaining durations. |
| [Survivors and communities](specs/survivors-communities.md) | Identity, rescue, needs, provisions, work, militia, essential starter protection. |
| [Construction](specs/construction.md) | Player-selected sites, placement, condition, destruction, rebuilding. |
| [Progression](specs/progression.md) | Survivor creation, functional starting baseline, meaningful learning, anti-farming. |
| [Economy](specs/economy.md) | Cross-system food/water/gold/gear acquisition controls. |
| [Death](specs/death.md) | Carried-item loss, corpse, safe return, and unresolved recovery rules. |
| [Threats](specs/threats.md) | Corruption, pressure, assaults, distant outcomes, and aftermath. |
| [Opening](specs/opening.md) | Proposed food request, beginner avoidance, and shared delivery state. |
| [Stock-content isolation](specs/stock-content.md) | Controlled world baseline and removal of conflicting inherited behavior. |

## Engineering and delivery

- [Bastion worldbuilding skill and learned techniques](operations/skills/bastion-worldbuilding/SKILL.md): reusable map authoring, art selection, NPC staging and verification workflow; invoke as `$bastion-worldbuilding` after installation.
- [BastionAssets local baseline and replacement plan](planning-artifacts/bastion-assets-plan.md)
- [First learning policy: confirmed choices and remaining proposals](planning-artifacts/m1-04-learning-policy-proposal.md)
- [Server orphaned-template cleanup evidence](implementation-artifacts/m1-server-template-cleanup-verification.md)
- [Architecture and inspected revisions](architecture.md)
- [Operations and verification boundaries](operations.md)
- [BMAD setup and recovery](operations/bmad.md)
- [Roadmap and deferred work](roadmap.md)
- [Playtest records and evidence format](playtests.md)
- [Technical research bibliography](references.md)
- [Documentation maintenance guidance](AGENTS.md)

## Source and authority

[BASTION_CODEX_HANDOFF.md](BASTION_CODEX_HANDOFF.md) remains the unchanged initial v0.3 baseline. These topic documents are its maintained successors. If interpretation conflicts with an explicit confirmed handoff decision, preserve that decision until the owner changes it; log later changes in the decision register.

Confirmed, Proposed, Open, and Deferred describe design status, not implementation progress. Lore proposals are not canon. Research references are not local compatibility tests. BMAD planning artifacts belong in planning-artifacts/ and implementation tracking in implementation-artifacts/; neither automatically overrides these decisions.
