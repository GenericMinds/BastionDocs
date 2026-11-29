# Current projects and epics

Updated: November 29, 2026.

This is the current work overview. The owner identified **Crafting Overhaul** and **MVP Worldmap** as epics in progress, then suggested **Carpentry Overhaul** as the more accurate name for the present crafting scope. Related work is grouped below for tracking; these groups do not introduce new gameplay requirements or replace the [MVP task IDs](milestones/mvp-todo-map.md). An active epic can contain completed prototypes and unfinished integration.

| Epic | Current state | Delivered or verified | Next unfinished work |
|---|---|---|---|
| **Carpentry Overhaul** | In progress; first useful-work prototype verified | Ordinary wood and hammer-based supply repair/building; shared storage; resource-backed useful outcomes can teach Carpentry and Dexterity under provisional rates. | Integrate finite hammer acquisition into the starting world, test the existing salvage/build/repair loop with ordinary Survivors, and measure learning over active playtime. Then define the next useful wooden recipe, material sourcing and quality progression. These details still need design; other crafting disciplines are not included merely by the former umbrella name. |
| **MVP Worldmap** | In progress; authored region and chapel pass verified within bounded checks | Reproducible 256×256 chapel–farm region; salvage, lookout, return route and optional occupied village; finite persistent population; ruined chapel furnishings and seated residents. | Ordinary-player expedition through the full route, cooperative supply return, encounter/readability checks and further world dressing. Full survival and death/recovery acceptance remain unverified. |
| **Progression and Learning** | In progress; repair-learning adapter verified | Untrained Survivor start, functional base attributes, resource-backed genuine repair and supply-pile build learning (D026), provisional slower gains and stock-gain isolation for the prototype. | Measure gathering effort, wood consumption and progression over active playtime together (D028); add meaningful mundane learning adapters. Combat must advance more slowly than crafting, with neither faster than the agreed inherited baseline. |
| **Player Construction and Ruins** | In progress; supply-pile lifecycle verified | Plot-free valid placement, hammer building/repair, three visual states, hostile damage, contents spill, rebuilding and persistence. | Implement clearing of destroyed player-built structures while protecting authored/procedural origins. Intact dismantling/abandonment rules remain open; general world-enemy integration remains unfinished. |

## Completed components

[Direct character creation](implementation-artifacts/spec-skip-survivor-page.md) now submits from appearance/name and removes the redundant Survivor page. Automated flow verification passed; final visual/live-flow acceptance remains to be checked.

Initial Story-Locked Disciplines is complete: [verification](implementation-artifacts/discipline-availability-verification.md). Story unlocks are deferred; main-runtime rollout remains separate. See the [completed-work register](milestones/completed-work.md) for all delivered prototypes and limits.

## Work records

Cartography is temporarily locked/hidden alongside the current availability work (D025). A redesigned mapping concept is deferred, not an implemented part of MVP Worldmap; world-map/minimap navigation remains available.

- **Carpentry Overhaul:** [progression specification](specs/progression.md), [economy specification](specs/economy.md), [repair-learning implementation](implementation-artifacts/spec-m1-04-repair-learning.md), [repair verification](implementation-artifacts/m1-04-verification.md). Backlog: S03–S05 and P03–P06.
- **MVP Worldmap:** [worldspace plan](planning-artifacts/mvp-starting-worldspace.md), [world implementation](implementation-artifacts/spec-mvp-starting-world.md), [world verification](implementation-artifacts/mvp-starting-world-verification.md), [chapel verification](implementation-artifacts/rundown-chapel-verification.md), [startup operations](operations/starting-world.md). Backlog: W01–W06 and opening workstream 06.
- **Progression and Learning:** [progression specification](specs/progression.md), [provisional test profile](planning-artifacts/m1-04-repair-test-profile.md), [repair evidence](implementation-artifacts/m1-04-verification.md). Backlog: P01–P06.
- **Player Construction and Ruins:** [construction specification](specs/construction.md), [lifecycle implementation](implementation-artifacts/spec-player-construct-lifecycle.md), [verification](implementation-artifacts/construct-lifecycle-verification.md). Backlog: construction workstream 08.
- **Story-Locked Disciplines:** [approved implementation specification](implementation-artifacts/spec-story-locked-disciplines.md), [stock-content boundary](specs/stock-content.md). Backlog: W05 and progression workstream 04.

## Gathering and production pacing

The [lumberjacking-to-Carpentry baseline](planning-artifacts/lumberjacking-carpentry-pacing.md) records inherited yield/timing, missing learning and active-time depletion integration, and a proposed experiment. The analysis is source-derived, not a live playtest. D030 now targets an expected minute for the first ten beginner wood through chopping timing alone; harvesting learning, tool access and active-time depletion remain unfinished.

## Coordination

Crafting owns useful production outcomes; progression owns whether those outcomes teach and how quickly. Construction uses both but must not award repair learning through player-created damage or repeated arranged damage/rebuilds. Worldmap work supplies the places, finite resources and encounters in which these mechanics are tested.

Server rules live in BastionServer, presentation in BastionClient, map sources/tools in BastionAssets, and decisions/specifications/evidence here in BastionDocs. Keep build results, automated tests, persistence checks and actual playtests distinct. A completed component does not close its entire epic.

The [resource-backed Carpentry update](implementation-artifacts/spec-resource-backed-carpentry.md) removes the repair quota and uses ordinary wood, with automated verification; live integration and gathering balance remain. The initial Story-Locked Disciplines implementation is complete; its later story content remains deferred. Carpentry/progression development and the worldmap work remain active streams; clearing player-built wrecks is approved pending work. Rescue, provisioning, militia, assaults and complete death/recovery remain on the [MVP todo map](milestones/mvp-todo-map.md), rather than being presented as already active implementations.
