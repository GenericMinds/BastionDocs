# Survivors, communities, and militia

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

| Concern | Contract |
| --- | --- |
| Purpose | Rescue persistent individuals, sustain them, assign useful work, and develop autonomous defense. |
| State | Identity, location, lifecycle, needs, essential designation, community membership, work and equipment; exact states below are proposed. |
| Inputs / outputs | Real provisions, equipment, infrastructure, and active time support work and defense. |
| Shared / personal | People and stockpiles belong to the shared world; command permission is not implied by visibility. |
| Time / persistence | Needs, work, and training follow gameplay time; save identities, assignments, progress, and relationships. |
| Failure / recovery | Ordinary people may suffer lasting loss; protect only designated starter identities without duplicates or farmable corpses. |

This document owns NPC lifecycle, community membership, work, militia, and the essential-NPC exception. The separate [economy contract](economy.md) owns cross-system acquisition controls. O01, O06, O08, and O10 remain unresolved.

Governing decisions: C06–C07, C13–C19, C35, C41, C44–C46. See the [confirmed register](../decisions.md) and [acceptance catalog](../milestones/acceptance.md).

## Persistent individuals

Give named survivors a stable identity and lifecycle. Candidate states include endangered, being escorted, resident, working, defending, wounded, captured, displaced, missing, and dead. These are proposed implementation states, not a requirement to implement every one in the first milestone.

Rescue should move or update the same NPC. The original encounter must know that the person has already been rescued. Simultaneous interactions, retries, repeated initialization, and restarts must not create a second copy.

NPC loss must have consequences. Ordinary dead people should not be silently replaced by the original spawn. The exact incapacitation, death, captivity, escape, and replacement rules require specification. Captivity and evacuation are possible outcomes, not guaranteed protections against death.

**Confirmed exception: essential starter NPCs.** A specifically designated subset of starting-zone NPCs must always remain alive for server purposes. Give that exception explicit identity and persistent configuration. It must cover lethal damage and survival hazards such as starvation or thirst, rather than working only for combat deaths. The exact roster and treatment of injury, capture, displacement, and essential services remain open.

This exception does not apply automatically to all starters, rescued refugees, trained militia, player recruits, or later settlements. It does not imply infinite food, water, equipment, or gold. Preserve the same protected individual across saving and restart; do not implement protection by repeatedly spawning duplicate service NPCs or leaving farmable corpses. Protection beyond remaining alive must be specified separately.

## Work and useful residents

Rescued people can bring skills the community needs. Proposed examples include a blacksmith who can work after a forge is restored, a baker who needs grain and fuel, a provisioner, a craft worker, a medic, a scout, and a defender.

An NPC's usefulness should connect to actual infrastructure, supplies, and available time. The blacksmith is another person to support as well as a source of capability. A workshop does not imply limitless production.

## Autonomous survival and standing orders

Autonomous defense is required by the offline-endurance goal. Recommended initial capabilities are drawing provisions from reachable stores, performing an assigned job, using assigned equipment, responding to an alarm, taking a defensive position, sheltering vulnerable residents, and following a retreat or evacuation order.

The owner should be able to leave on an expedition and rely on preparation. Competent communities should handle ordinary pressure themselves. An outmatched group should have a credible opportunity to withdraw if circumstances and orders allow it.

Complex social simulation, families, politics, independent faction diplomacy, and detailed daily schedules can be deferred. A live LLM service is not a requirement of the NPC framework.

## Stockpiles and endurance

Food and drinkable water are confirmed baseline survival needs for both players and NPCs, and both are rare. Weapons and other provisions must also matter mechanically. Proposed additional supply categories include medicine, ammunition, repair materials, and spare equipment. Armor and weapon availability must follow the early-scrap and late-quality-equipment rule in Section 10.7.

| Resource or preparation | Proposed mechanical role |
| --- | --- |
| Food and drinkable water | Required to keep players and NPCs alive; support work, travel, isolation, and siege. The essential starter-NPC life exception still applies. |
| Weapons and armor | Equip actual defenders and improve the capability of those using them. |
| Ammunition | Support continued ranged defense. |
| Spare equipment and repair materials | Replace losses and maintain defenses after repeated encounters. |
| Medicine and treatment | Support recovery and reduce avoidable lasting losses. |
| Fortifications and shelter | Shape defensive positions, protection, and recovery. |

Exact consumption rates, shortages, durability rules, production recipes, and recovery times remain open. Supplies should be reachable by the people consuming them. A stash of swords should matter through equipping people or replacing losses, rather than acting as an unexplained universal defense multiplier.

Initial reserves must convey starvation and scarcity. The multi-day autonomous-endurance aspiration applies to a community made capable through supplies, training, and preparation; it is not a promise that the original starving peasants already possess those reserves.

## Militia training

Militia training is confirmed. Proposed implementation: assign suitable residents, provide appropriate equipment, allocate training time, and save individual progress. Training competes with gathering, production, and other work. Improvements can affect combat ability, coordination, and reactions to danger.

The starting encampment's guards are frightened peasants carrying pitchforks and torches. They do not begin as confident professional soldiers in good armor. Their exact combat competence is a balance decision; useful defensive capability and later equipment must be earned through the community's development. Scarce quality equipment must not appear on starter guards as an unintended loot source.

Training must obey the same world clock and persist through restart. Instructor requirements, skill ceilings, training injuries, and the exact relationship to player leadership are open.

## Shared ownership and command

Proposed MVP default: cooperative play, personal character inventories, shared community stockpiles, and straightforward refuge membership/management permissions. PvP, theft, unilateral demolition, and the exact authority each brother has over the other's people are not explicitly decided.

Shared visibility is confirmed. Universal control over every shared object is not implied by visibility. Define permissions before implementing conflicting commands or destructive construction actions.

## Player and NPC survival needs

Food and drinkable water are necessities for staying alive, not merely optional bonuses or crafting ingredients. Apply this rule to players and ordinary NPCs. The designated essential starter NPCs can remain hungry or thirsty in the fiction, but cannot die from those conditions.

Specify shared principles and any deliberate player/NPC differences for consumption, carrying and storage, direct use of a water source, access to supplies, and shortage consequences. Exact hunger/thirst meters, drain rates, warning stages, starting needs, contamination, purification, preservation, and recovery are open. The existence of a river does not establish an abundant source of safe drinking water.

The first survival loop must work with the untrained dagger-only start. Finding and using basic sustenance must not require equipment or mastery that the player cannot yet acquire. Test urgency and viable responses together. Essential-NPC protection is not permission to make food and water freely available or to protect all residents.

## Gold and economic scarcity

Gold remains the currency and is very scarce. New players receive none at creation. Fame, recognition, or character advancement does not imply an automatic gold payment.

Audit stock starting money, creature loot, quest rewards, vendor inventories and cash, repeatable sales, treasure, and replenishment. Early access to gold must not defeat scarcity by allowing the player to buy good armor, plate, quality weapons, or unlimited sustenance. Exact sources, quantities, prices, restock behavior, and sinks remain open.

Proposed economic direction: connect the availability of supplies to the world's actual recovery and scarcity. Money can facilitate exchange, but a starving encampment should not function as an unlimited stocked shop. Preserve crafting and useful labor as meaningful activities without allowing a trivial production/sale loop to flood the game with gold.

## Verification scope

Acceptance coverage: A05–A10, A14, A18–A19, A28, A30–A32. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “6. Survivors”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
