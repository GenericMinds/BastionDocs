# MVP starting worldspace and encounter plan

November 29, 2026. **Proposed authoring plan; not approved lore, an implemented map, or playtest evidence.**

This is the smallest starting-area draft for testing exploration, useful work, danger, death, and recovery while progression is developed separately. It proposes a connected forest loop around the hidden encampment: recover salvage, repair a supply container, venture to an exposed food source, and return by a different approach. It does not specify progression formulas, rewards or reward amounts, skill gates, implementation, map coordinates, or numeric encounter balance.

## Authority and boundaries

The [decision register](../decisions.md) and maintained system documents remain authoritative. This draft applies them without changing them:

| Status | Foundation used here |
| --- | --- |
| Confirmed | A fixed, hidden, desperate encampment; starving and frightened inhabitants; peasant guards with pitchforks and torches (C14, C35, C41). |
| Confirmed | A fresh Survivor starts untrained with a dagger and must be useful immediately; food, drinkable water, gold, and quality equipment are scarce (C30–C37, C40, C44, C46). |
| Confirmed | Shared persistent outcomes, solo viability, and an empty-world pause (C07–C09, C16). Death drops all carried possessions and returns the same player safely (C20). |
| Confirmed | Only designated essential starter identities always remain alive (C45). This does not protect the camp, stores, every resident, or later communities. No friendly divine protection is implied (C23). |
| Confirmed prototype activity | Repair a damaged wooden supply container using finite salvaged material (D011). Its location and narrative role here are proposals. The separate [repair draft](../implementation-artifacts/spec-m1-04-repair-learning.md) owns the activity contract. |
| Proposed, retained | The chapel in the forest, food request, and lesser demon commanding the burning village, from [starting-region lore](../lore/starting-region.md) and the [opening specification](../specs/opening.md). |
| Proposed in this plan | The topology, placements, minimal roster, encounter staging, and session sequence below. Labels are descriptive authoring labels, not adopted place or character names. |
| Open | Exact geography, essential roster, concealment/pursuit, safe-return policy, corpse access, depleted-world recovery, and supply availability. See the dependency table below. |

The separate repair test profile contains **unapproved** fixture values and controls. None is imported here or converted into world lore. This plan creates somewhere meaningful to exercise useful work; it does not decide how that work teaches.

This first area is smaller than the complete MVP. Rescue, player-selected construction, militia, assaults, and reversible community loss remain required broader work. Their absence from this first-session roster does not remove them from the [delivery plan](../milestones/plan.md).

## Proposed layout: a short loop with an optional dangerous branch

Keep the first playable footprint small enough that distinct landmarks, rather than a minimap or verbal directions alone, explain the return journey. Exact distances and compass orientation await a navigation pass. The diagram shows connections, not scale.

```mermaid
flowchart LR
    A[Hidden chapel encampment\nArrival and repair container] --- B[Woodland salvage pocket\nBroken handcart]
    B --- C[Forest verge\nLookout and route choice]
    C --- D[Outlying farm store\nExposed provisions]
    D --- E[Hollow return path\nAlternate approach]
    E --- A
    C --- F[Burning village edge\nCommander territory]
```

Every connection is traversable in both directions. The food site sits outside the village's occupied core. The return path is discoverable from both ends and does not require completing the repair or request. A player may reverse the outward route, use the hollow, or abandon the excursion. Neither route is promised permanently safe.

| Location | Minimum authored contents | Player purpose and readable character |
| --- | --- | --- |
| **A — Hidden chapel encampment** | Arrival space; damaged wooden supply container beside a surviving wall; temporary provision receptacle; request-giver; frightened lookout; another exhausted resident. | See poverty and an immediate need. The damaged container visibly cannot yet serve its intended storage purpose. Separate temporary storage prevents repair from becoming a prerequisite to feeding people. Proposed safe-return candidate, subject to O03; arrival alone does not establish safety after an attack. |
| **B — Woodland salvage pocket** | Broken handcart with recoverable wood; tree cover; visible signs leading back toward the camp approach. | Collect finite material for a concrete repair without being forced into combat first. Taking salvage changes the shared site. A wreck is a resource source, not a container that refills whenever a player visits. |
| **C — Forest verge** | Broken field wall, a readable opening toward the farm, smoke/fire visible toward the village, and a view of enemy movement before stepping into exposure. | Choose approach, wait, withdraw, or investigate the warning. Visual cover must correspond to actual concealment/passability; a decorative bush is not a promised hiding mechanic. |
| **D — Outlying farm store** | Damaged lean-to or field store; real food container; separate clearly identified drinkable-water vessel; infernal scavenger presence nearby. | Risk exposure to bring back useful provisions. Food and water remain separate scarce resources. An intact vessel is the proposed water source; no river, well, or scenery implies unlimited potable water. |
| **E — Hollow return path** | Low ground with a bend and recognizable fallen tree or split rock; an approach to the camp concealed from the road. | A longer-looking alternative to exposed ground, usable for retreat and later corpse approach. Keep exits readable and avoid a one-way drop or blind dead end. Geometry provides choices; it does not grant automatic pursuit cancellation. |
| **F — Burning village edge** | Short optional approach; burned habitation, visible corruption, minion presence, and a readable sign or sighting of the commander. | Demonstrate why the warning matters. Accessible at the player's risk, without an invisible quest gate or an invulnerable boss. The first food task never requires entry, clearing minions, or killing the commander. |

The village edge needs enough accessible space to make a voluntary investigation and retreat meaningful; it does not require an entire town. Reserve the quarry, breach, river crossing, restored bakery, and larger farm network for expansion of this area. Surrounding woodland and broken routes can bound the authored footprint without defining all future legal community sites.

## Minimum people, enemies, resources, and usable objects

Counts here describe a proposed content minimum, not approved spawn or balance values.

| Category | Initial authoring minimum | Function and limits |
| --- | --- | --- |
| Friendly people | One request-giver, one peasant lookout, one exhausted resident. | The request-giver can point out both food shortage and the damaged container. The lookout demonstrates fear and warns about the village; the resident makes the need human. Names, histories, and essential designation remain open. Do not infer that these three are all protected. |
| Lesser infernal scavengers | One enemy role reused at the farm approach and village edge. | A visible threat with an approach the player can observe and avoid. “Ash imp” is an existing proposed label, not canon. Use the smallest presence that tests exposure, retreat, and optional combat; exact population and behavior await encounter work. |
| Village commander | One proposed lesser-demon identity in the village territory. | Makes the warning truthful and gives the area a source of dread. No bespoke boss phase, required fight, reward table, or new demon hierarchy is needed for this draft. A distant silhouette alone cannot prove a functioning encounter. |
| Repair resource | Finite salvaged wood at B. | Gathered from the world, never added to the starter kit. No recipe, consumption amount, learning allowance, or automatic refill is selected here. |
| Sustenance | Recoverable food and a separate finite potable-water supply at D. | Actual usable provisions for the survival loop, with visible depletion. Exact food form, water carrying/use rules, reserves, and shortages remain O08. Neither is merely a quest token. |
| Repair target | One damaged wooden supply container at A. | Make the useful before/after result legible: damaged storage becomes usable storage. It is not a newly invented repair system or repeatable training prop. |
| Provision receptacles | Temporary camp storage at A; recoverable provision containers at D. | Permit food return independently of repair. Shared visibility does not settle withdrawal rights; O06 controls access. No limitless camp stock or vendor is proposed. |
| Recovery object | The player's death-site remains and dropped possessions, under the death policy. | Necessary to test recovery, including the lost starting dagger. Exact corpse access and expiry remain open. |

The dagger remains the only starting gameplay gear. Broken carts, walls, trees, bedding, smoke, and corruption are scenery unless separately identified as usable. Clearly distinguish usable salvage and provisions from decorative wreckage. No shop, gold source, quality equipment, magical healer, resurrection altar, cultist roster, or resource-harvesting profession is necessary for this first loop.

## Proposed first-session encounters

1. **Arrive and choose.** The request-giver describes hunger and points toward the farm store, then mentions the damaged storage and nearby salvage. The lookout warns about the village. These are useful directions, not mandatory quest acceptance. The player can start with salvage, food, scouting, or simply exploring.
2. **Do useful work close to shelter.** Recover material at B and bring it to A. A repair result changes what the container can do, making contribution visible independently of any progression display. Do not require this result to unlock movement, the food request, or the return route.
3. **Observe danger before committing.** At C, see a scavenger's presence and the exposed approach to D. Allow time and space to identify a withdrawal route before entering danger. Exact detection and movement rules are a dependency, not assumed working stealth.
4. **Take a risk for supplies.** Approach D, obtain actual provisions, and leave. Waiting, avoidance, retreat, and optional combat are possible responses. Test whether both direct retreat and the hollow return route are understandable with an ordinary fresh Survivor.
5. **Return and see the difference.** Deliver provisions to the camp's current stores. The repaired container may now help with storage, but food delivery was possible without it. The world should show a modest practical contribution, not instantly become a prosperous haven or confer heroic status.
6. **Recover after a separate deliberate loss test.** After the first natural excursion, exercise death in the exposed approach. Return safely, then attempt to recover the lost possessions using route knowledge and avoidance. Do not prescribe death as the successful tutorial ending.

Death must not be solved by a free replacement dagger, food kit, or a hidden staff rescue. Proposed recovery relies first on a viable unarmed approach to dropped possessions. If the corpse becomes inaccessible, expires, or is emptied, the fallback for continuing to play is an unresolved product dependency. Record that failure rather than quietly spawning replacements. A buddy-assisted attempt is useful supplementary evidence; it cannot substitute for solo viability.

The second player's first arrival may find the wood gone, storage already repaired, and provisions moved or consumed. Show the current world and current needs. Do not reset a completed repair, duplicate food, or resurrect a defeated commander to replay the opening. A remaining finite supply opportunity can support a bounded test; it is not a long-term replenishment policy. A fully depleted world needs an explicit ongoing-work and resupply decision before this area is considered a repeatable opening.

## First-session playtest checklist

**All checks below: Not run.** Use ordinary fresh Survivors and record actual initial supplies and world state. Follow the [playtest record format](../playtests.md), including build/map revisions, save, procedure, expected versus actual, evidence, verdict, and follow-up. Do not reset between players in the shared-state checks. A consciously prepared isolated session is test setup, not proof that the live world can replenish itself.

| Check | Procedure and observation | Related acceptance |
| --- | --- | --- |
| Exploration | Arrive without instructions from the tester. Ask the player to identify shelter, useful work, the route outward, and the warned territory. Record wrong turns and which world cues they used. | A01–A02, A28 |
| Freedom | Decline the request, visit B/C, and return. Confirm repair and food delivery do not lock routes or force village entry. | A04, A35 |
| Useful work | Collect salvage and attempt the repair. Record whether the damaged state, required action, result, and newly usable storage are understandable. Check actual material movement and usefulness; progression credit is outside this session's assessment. | A04, A24; bounded useful-work coverage only |
| Survival | Obtain and use food and drinkable water, and return provisions. Record whether the source and safe-use distinction are readable and whether a fresh character can act before unavoidable deprivation. Mark blocked if needs or use behavior are absent. | A30, A34 |
| Danger and retreat | Approach the farm without staff advantages; observe, avoid, and withdraw. On a separate approach, draw attention and attempt retreat by each route. Record what signaled danger, where pursuit ended, and whether enemies can be dragged into arrival. | A04, A34–A35 |
| Optional village risk | Voluntarily approach F and retreat. Confirm the warning matches a real threat and the food route remains outside it. Do not require a commander kill. | A35 |
| Death | In a separate intentional test, die carrying the dagger and recovered provisions. Confirm actual carried possessions are left at death and the same character returns alive to a valid safe location. No replacement kit. | A15–A16; nested/flagged inventory cases need separate coverage |
| Recovery | From safe return, attempt the route unarmed and recover possessions under the selected loot policy. Record a second death, corpse obstruction, or inability to continue. Exercise unavailable preferred spawn and lost-corpse cases only after their policies are decided. | A16–A17 |
| Shared arrival | Have the other brother join after salvage, repair, and delivery. Confirm both see the current objects and supplies. Ask the later arrival to find useful work without a personal reset. Then examine the depleted-world case. | A04, A36 |
| Shared persistence | Save/restart after repair and delivery, and separately with dropped possessions outstanding. Compare supplies, container condition, enemies, and recoverable items. Test empty-world pause separately from restart. | A11–A12, A17, A19, A36; only exercised entities |
| Player account | Ask what felt useful, what was frightening, why they chose a route, whether loss felt understandable, and what they would do next. Record clarity/enjoyment separately from correct state. | Qualitative evidence; no automatic acceptance pass |

A blocked death/stealth/survival check is not passed by a navigation mockup. These rows provide partial coverage of the catalog and do not certify all of A01–A36, broader survival balance, all pause timers, or progression pacing.

## Dependencies and open decisions

These questions do not block this draft. They identify what must be settled or verified before dependent playtest claims are possible.

| Dependency / decision | Proposed treatment and point of need |
| --- | --- |
| O19 — opening geography and concealment | Use this topology as a candidate. Confirm chapel arrangement, food site, visual threat cues, and beginner avoidance/pursuit behavior before the danger session. No trained skill requirement is selected. |
| Map and object readability | Establish traversable paths, matching visuals/collision, usable-object distinction, and a readable camp return. Coordinate with the [asset plan](bastion-assets-plan.md). This draft contains no map package or asset implementation. |
| D011 — repair behavior | The progression/work owner supplies the approved useful interaction and its result. Fit the container and salvage into A/B without importing provisional tuning or changing that workstream. |
| O01 — essential identities and camp vulnerability | Designate the necessary individuals and their services explicitly. Resolve danger reaching arrival; do not turn route design or a living request-giver into blanket camp invulnerability. |
| O03–O04 — death and continued play | Select the safe-return location and fallback, corpse access/expiry, and how a player continues after losing access to all possessions. The chapel is only a candidate. Required before claiming death/recovery playable. |
| O08 / O16 — sustenance and depletion | Set viable availability, use/carry behavior, shortages, and what happens when initial sources are exhausted. No quantities, automatic replenishment, or reward schedule are adopted here. |
| O06 — shared storage and looting | Decide access to camp supplies and another player's remains before cooperative recovery or withdrawals are treated as supported. Shared visibility alone grants neither. |
| O11 — threat continuity | Define pursuit, encounter recovery, and any replenishment separately from this placement sketch. Later arrivals see persistent outcomes; the commander does not reset on login. |
| Shared state and time | Verify actual repair, provisions, enemies, and corpse behavior against [world time](../specs/world-time.md), [opening](../specs/opening.md), and [death](../specs/death.md). Earlier clock or creation evidence does not verify these encounters. |
| O13 — names and lore | Keep authoring labels until adopted. Chapel belief, demonic theology, and the explanation for player respawn remain unresolved; no new canon is needed to author the loop. |

Deferred from this initial area: the wounded-wagon rescue, quarry, breach, wider village, restored production buildings, community-building tests, militia, and assault scenario. They can extend the same geography after this loop works; their broader MVP priorities remain in the delivery documents. No change to confirmed lore or acceptance status is made by this proposal.
