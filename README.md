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

The foundation and several bounded prototypes are complete: Survivor creation, active time, repair learning, supply-pile construction, the authored starting region, chapel dressing, and initial discipline locks. See the [completed-work register](milestones/completed-work.md) for evidence and limits, and [current projects](current-projects.md) for active work.

MVP remains in progress. Next for Carpentry: finite hammer acquisition in the starting world, then ordinary-player testing of salvage/build/repair and active-playtime learning pace. Rescue, resident needs/work, militia, assaults, death/recovery and full-loop acceptance remain unfinished. Latest recorded suites passed 2,636 server and 190 client tests; these do not prove gameplay acceptance. Main-runtime rollout of the latest discipline locks remains separate.

## World and lore

The region and chapel have bounded visual, population and persistence evidence in the completed register. The full expedition remains unfinished. BastionAssets has a GitHub repository; installed UO data remains an ignored local dependency, not an independent redistributable art pack.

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
