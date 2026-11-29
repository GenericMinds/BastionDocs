# Survival resources and acquisition controls

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

Governing decisions: C18, C36, C40, C44, C46. [Survivors and communities](survivors-communities.md) owns player/NPC needs and shared provisions. [Progression](progression.md) owns the untrained start and equipment progression boundary. This document owns the audit across acquisition routes.

## Required behavior

Food and drinkable water are necessities for players and ordinary NPCs. Both are rare. Gold remains currency and is scarce. New characters receive none of these. Crude and improvised gear defines the opening; good weapons, good armor, and plate must be obtainable only much later.

Actual inventories and world stores must account for inputs and outputs. A delivery moves food once; a workshop requires real ingredients and infrastructure. Essential NPC survival does not create provisions. A river is not proof of abundant potable water.

## Wood acquisition and progression

D027 uses ordinary wood for building and repair. D028 requires substantial lumberjacking effort, measured with material consumption and Carpentry gains; yields, further timing balance, tool requirements and replenishment remain open. Resource costs constrain progression only if acquiring the resource actually costs effort. See [progression](progression.md) for the authoritative learning rules. D030 targets an expected minute to obtain the first ten wood at the fresh-Survivor baseline through longer chopping timings. Yield, success chance and recipe costs stay unchanged; harvesting learning and persisted active-time depletion remain separate work.

## Proposed acquisition ledger

Before enabling a content source, document its item/resource, quantity, eligibility, source stock, replenishment, progression phase, and consumption or transfer destination. Do not treat a small early drop chance as a late-access gate.

| Route | Boundary to verify |
| --- | --- |
| Character creation and respawn | Dagger only at creation; no automatic replacement or extra supplies on death. |
| Placed objects and containers | Deliberate contents and one persistent state; bootstrap/restart must not refill them. |
| Harvesting and water sources | Explicit access, yield, safety, and replenishment; zero-skill survival must remain possible. |
| NPC and enemy inventories | Starter guards do not leak quality gear; enemy loot respects progression. |
| Crafting and salvage | Real inputs/outputs; no manufactured learning or gold loop. |
| Vendors and sales | Explicit stock/cash/restock rules; shortages cannot be bypassed by an unlimited shop. |
| Requests and rewards | Real hand-ins, no duplicate rewards, no automatic gold or heroic status. |
| Treasure and inherited content | Exclude sources that grant unwanted equipment, money, or supernatural access. |

## State, time, and recovery

Proposed state comprises inventories, stockpiles, needs, production jobs, source depletion, and any reward deduplication records. Supplies and production are shared; carried inventories belong to characters. Replenishment and production, if enabled, obey the [world clock](world-time.md). Save quantities, ownership/location, job inputs, and remaining work. Retried transfers must not duplicate resources, and failed operations must not consume inputs without their agreed result.

## Open decisions

O08 governs needs, shortages, reserves, and production; O16 governs gold and equipment boundaries. Preservation, contamination, purification, durability, prices, yields, and rates remain open. No default numeric balance is adopted here.

## Acceptance

A01, A08, A12, A24, A27, A29–A32, A36: **Not run**. Verify a fresh Survivor can obtain necessities, then inspect repeat requests, vendor sales, crafting/salvage, restart, empty-world time, and loot routes for supply or money inflation.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Sections 6.4, 6.7–6.8, 10.7, and 13. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
