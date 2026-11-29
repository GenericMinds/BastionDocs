# Player death and safe return

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

| Concern | Contract |
| --- | --- |
| Purpose | Lose all carried gameplay possessions on death and return safely. |
| State | Same character, death-site corpse, equipped/nested inventories, safe-destination selection, expiry state. |
| Inputs / outputs | Carried possessions transfer once; a respawn does not automatically grant another dagger or supplies. |
| Shared / personal | Character identity is personal; corpse and possessions are world entities. Loot access awaits O04. |
| Time / persistence | Corpse expiry and respawn delays use gameplay time; preserve inventory conservation through save/reload. |
| Failure / recovery | Validate the destination and use an agreed fallback if unsafe. O03 must be resolved before enabling automatic return. |

Full carried-item loss and safe return are confirmed. The detailed sequence and retention of earned progress below remain proposed clarifications. Additional penalties must not be invented.

Governing decisions: C20, C36. See the [confirmed register](../decisions.md) and [acceptance catalog](../milestones/acceptance.md).

## Explicit gameplay requirement

The user's intended rule is full carried-item loss followed by a safe respawn. Specify it directly rather than saying only that death should be standard Ultima Online behavior.

Recommended exact implementation contract:

1. At death, create a corpse at the death location containing all actual equipped and carried gameplay possessions, including carried currency and nested bag contents.
2. Return the same persistent character alive at a valid safe spawn. Preserve identity and learned progress; specific additional stat penalties have not been requested.
3. Possessions stored elsewhere remain at those locations and are subject to the fate of those locations.
4. Corpse recovery, loot permissions, respawn delay, and expiry duration follow explicit project rules and the paused world clock.
5. If a preferred safe spawn is unavailable, use the agreed fallback. Do not respawn into an occupied or lethal location merely because its coordinates were once safe.

The all-carried-possession scope and safe respawn are confirmed. Skill retention and the exact recovery details above are proposed clarifications consistent with that intent, pending final specification.

The new-character dagger is an ordinary carried possession under this rule. It is not automatically blessed, retained, or replaced after death. Any post-death aid must be specified separately and must not become an unrequested source of free weapons, food, water, or gold.

## Differences from stock behavior

Current UO can retain blessed or insured items [T15]. ModernUO also has item-retention rules and player/newcomer exceptions; its ordinary death path creates a corpse and changes the player into a ghost rather than universally performing automatic safe resurrection [T12][T13][T14].

Audit and override these behaviors so protected flags do not accidentally preserve gameplay inventory. Keep engine bookkeeping objects, character metadata, cosmetic/system layers, and the backpack root structurally valid; those are not loopholes for retaining actual carried possessions. A bank box is not carried inventory.

Order matters: place the corpse at the death site before moving the character. Preserve save consistency across corpse creation, transfer of possessions, and respawn so interruption cannot duplicate equipment or erase it unexpectedly.

## Player respawn and future holy powers

Player respawning is a game mechanic. It does not automatically establish that ordinary human characters or NPCs can learn resurrection magic in the MVP. The relationship between this mechanic and the setting's cosmology remains open.

## Verification scope

Acceptance coverage: A15–A17, A19. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “9. Player”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
