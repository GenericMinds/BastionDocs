# Opening food expedition and beginner concealment

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Status and purpose

The owner approved the compact chapel–salvage–lookout–farm–hollow layout and optional village edge for implementation in the [starting-world spec](../implementation-artifacts/spec-mvp-starting-world.md). Its opt-in blockout, finite shared objects and seed-once population are implemented; [verification](../implementation-artifacts/mvp-starting-world-verification.md) records automated and isolated persistence results. This authorizes the bounded prototype without adopting final names, lore, numeric balance, stealth, death or survival policies. The broader gameplay acceptance below remains not run.

The hidden encampment and untrained dagger-only start are confirmed (C14, C30–C37, C41, C44–C45). The forest chapel, food request, supply site, and lesser village commander are the current proposed arrangement. Full geographic and atmospheric context is maintained in [starting region](../lore/starting-region.md).

## Proposed playable sequence

1. Arrive among starving, frightened peasants in concealed shelter; receive no heroic authority.
2. Hear a request for food and a warning that a lesser demon commands minions in the burning village.
3. Choose a viable supply opportunity outside that territory; observe enemies, use understandable concealment, obtain real provisions, and withdraw.
4. Return food to shared storage or consumption. Both players observe the resulting supply state.

The request is optional. The player can help elsewhere, retreat, or enter the village at their own risk. Do not require a boss kill or make the boss invulnerable to enforce a sequence.

## Beginner capability

Define basic hiding/sneaking separately from trained mastery. The route must work at zero trained skill with the actual normal player start. Temporary skill grants, staff invisibility, forced practice, or unexplained disappearance in enemy view do not satisfy it. Detection, cover, noise, reveal, movement, pursuit, and feedback remain O19 decisions.

The handoff reports inherited Hiding/Stealth prerequisites and movement/reveal paths that need local inspection; see [architecture](../architecture.md). Lowering a later success roll may leave an earlier prerequisite intact.

## State and resources

Proposed entities are request-giver identity, shared need/stockpile, supply location and contents, commander/minions, and optional personal journal knowledge. Food leaves one inventory and enters another once. Personal instructions do not create personal copies of supplies, survivors, or a defeated commander. No guaranteed gold, renown, food refill, or task-based progression loop is implied.

## Time, persistence, and recovery

Needs, patrols, combat, replenishment if any, and expiry follow gameplay time. Persist real provisions and world outcomes; rebuild presentation from saved state. Later arrivals see current shortages and changed territory. Death follows [death](death.md); depleted supplies require an explicit recovery/replenishment policy rather than resetting the tutorial for each character. Simultaneous deliveries must conserve inventory.

## Decisions before playtesting

O19: exact NPC, dialogue, geography, food source, and concealment rules. O15/O07: functional start and learning policy. O08: viable survival urgency. O01: protected starter identities. O11: commander/minion replenishment.

## Acceptance

A01, A04, A21, A23, A28, A30, A34–A36: **Not run**. Test with a normal new character, another player who joins after a delivery, simultaneous/replayed hand-ins, restart after supply removal, and voluntary entry into warned territory. Record whether the warning and escape routes are understandable, separately from whether the state saved correctly.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Sections 4.2–4.3, 10.6, 12.7, and A34–A36. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
