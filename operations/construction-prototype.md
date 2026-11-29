# Construction prototype

This is the bounded [supply-pile implementation](../implementation-artifacts/spec-player-construct-lifecycle.md), not final construction economy or a full raid system. See [verification](../implementation-artifacts/construct-lifecycle-verification.md) for observed behavior.

## Activation and tools

In an isolated server configuration, set `bastion.construction.enabled` to string `"true"`. Keep `bastion.repairLearningEnabled` enabled for the approved Survivor learning isolation. The construction switch defaults off.

An ordinary Survivor double-clicks a usable carpentry `Hammer` in their possession and selects Build or Repair/rebuild. Starting inventory remains dagger-only. New repair fixture seeding includes one finite hammer alongside its finite wood. Previously seeded worlds do not automatically receive another tool or replenish their supplies: an Owner must place a finite hammer in accessible world supplies for those disposable tests. Do not re-seed the fixture or add the tool to character creation.

The starting-world content currently has its own supply population. Its hammer acquisition placement and hostile integration are separate follow-up work; this feature does not silently change that population.

## Player interaction

Build costs 10 ordinary wood after 10 active seconds and validates the complete three-tile L-shaped footprint. No plot is required. Repair/rebuild costs one wood per five-active-second attempt, restoring 20 condition on success. A wreck remains visually destroyed and unavailable as storage until 100 condition. These are provisional test settings. Hammers are required but these actions do not yet consume hammer durability; the wider tool economy remains open.

Use the opened inventory window for reliable deposits and withdrawals. Clicking any pile piece routes interaction to the shared container; storage remains subject to the inherited two-tile distance from the southeast root, and the UI explains when to move closer. Dropping directly onto world art can select ground depending on the client target.

Destruction moves the actual stored objects onto nearby supported clear ground outside the footprint. If every candidate within the bounded two-tile search is blocked, goods remain at the destruction site rather than being deleted or duplicated. Object handles can help select small spilled items. Rebuilding never recreates spilled contents and remains non-teaching pending trusted damage provenance. D026 allows completed new builds to teach; genuine authored repairs have no per-need quota. Ordinary boards/logs and saved legacy wood cover the existing costs; special wood is excluded.

## Hostile integration

`ConstructDamageAdapter.TryAttack` is the content-side integration point. The host AI must apply its territory, pause and mobile-combat rules first and persist its next attack time. A separate `ConstructTestHostile` demonstrates the behavior without modifying the starting-world enemies. Its attacks remove 5 condition every five active seconds, prioritizing ordinary players; it respects an eight-tile home territory.

For isolated tests only, Owner may create `ConstructTestHostile` and explicitly set its Home to the intended test location. This is fixture administration, not automatic spawning or a player reward. Existing world enemies have not been globally given construct attacks.

## Clearing follow-up

The owner confirmed that other players may clear player-built wrecks, while authored/procedural structures cannot be permanently cleared. [D023 and the maintained policy](../specs/construction.md#clearing-ruins-and-preserving-generated-geography) are recorded. Clearing, persistent origin enforcement for removal, and intact-building abandonment rules are not implemented by this prototype.
