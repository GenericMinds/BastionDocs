# Controlled world and stock-content isolation

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

The intended result is our world and our rules. Use selective replacement and cleanup rather than deleting the engine or all of UOContent. UOContent includes reusable foundations as well as stock quests and setting-specific content [T6].

| Area | Treatment |
| --- | --- |
| Networking, movement, rendering, targeting, persistence | Retain useful foundations and extend where required. |
| Inventory, equipment, crafting, containers | Reuse useful components; revise recipes, resource rules, acquisition, and behavior. |
| Original geography, regions, population, quests, destinations | Replace or exclude from the active custom world. |
| Stock resurrection, item retention, trainers, spells, rewards | Audit against the explicit MVP rules, dagger loss, and ordinary-player progression. |
| Vendors, replenishment, resource harvesting, storage, currency | Preserve scarce food, drinkable water, and gold; prevent unlimited supply or easy money loops from bypassing the intended economy. |
| Loot, placed equipment, rewards, and crafting access | Enforce crude early equipment and late, rare access to good weapons, armor, and plate across every acquisition route. |
| Starter guards and essential NPCs | Use frightened peasants with pitchforks/torches; apply permanent survival only to explicitly designated starter identities. |
| Guards, protected regions, housing safety, repairs | Replace with rules supporting actual defenders and destructible player resistance. |
| Teleportation, recall, gates, travel items | Audit player access so travel, escorts, and supply movement remain meaningful. Generic administrative capabilities can remain. |
| Character creation, interface labels, skill presentation | Show Survivor only; remove stock allocation/templates and grants; retain zero trained skills/earned advancement, no starting reputation, and the dagger-only inventory. Keep client/server identifiers coordinated. |
| Skill gain, stat gain, training, and progression rewards | Enforce meaningful progression and prevent spam farming without disabling ordinary useful actions or closing open builds. |

## Verified integration traps

- **Character creation:** current source contains stock starting cities, allocations, profession equipment, currency, and Chivalry-related items. Replace these with the fixed hidden encampment and Survivor contract; see Section 12.7 [T7].
- **Advancement:** low-skill, regular, and alternative stat-gain paths need coordinated treatment. Anti-macro settings alone do not establish the no-spam requirement, and action success must remain functional [T33].
- **Regions:** region data is separate from map terrain. GuardedRegion can still prohibit housing after its guards are disabled. Supply our region definitions and types [T8][T9].
- **Startup content:** enabled ML quest initialization can generate stock quest content. Avoiding original spawn imports alone is insufficient; audit Configure/Initialize and equivalent entry points [T10].
- **Map registrations:** preserve compatible reserved/internal definitions while replacing what players can visit. Current loaders contain legacy map assumptions [T3][T4].
- **Death:** stock protected-item and newcomer behavior can contradict full carried-item loss [T12][T13][T14].
- **Feature selection:** era settings and feature flags are controls, not a guarantee that all unwanted source, instances, startup behavior, or assets are gone. Changing an era also affects other mechanics [T23][T24].

### Current discipline isolation work

D024 locks and hides the initial supernatural, bard and poison player disciplines listed in [progression](progression.md#story-locked-disciplines). The [implementation specification](../implementation-artifacts/spec-story-locked-disciplines.md) tracks enforcement and verification. Spell classes, skill IDs, item types and client definitions remain live dependencies for hostile NPCs, supported saves, staff tests and future story unlocks; they are not orphaned merely because ordinary players cannot currently use them.

## Cleanup sequence

**Confirmed engineering standard (D010):** remove inherited code when it becomes orphaned and no longer used. Replacement work includes deleting obsolete class/profession templates, unreachable screens, and their unused helpers once verified; do not leave them indefinitely merely because they came from upstream. Apply this as each affected feature is replaced, without waiting for the whole custom gameplay loop.

Check compile-time references, runtime registrations, reflection, assets, and save compatibility before declaring code unused. Retain shared foundations and types still needed by supported saves; record the concrete dependency and migration prerequisite with the affected implementation. For example, D009 retains SurvivorRags to load earlier disposable saves. Recheck builds and relevant behavior after removals, and fresh startup or representative save loading where affected. Remove unused source in manageable groups rather than treating an entire inherited subsystem as orphaned because one entry point was replaced.

## State and verification contract

Governing decisions: C01, C10–C11, C14, C20–C23, C30–C46. The input is an explicit enabled-content/configuration baseline and matching map/region assets. The output must be a custom playable world without inherited acquisition routes bypassing Bastion rules.

Active entities are shared persistent state. Removing a source registration is not evidence that existing saved instances disappeared. Use separate development saves, deliberate migration or exclusion, and repeated-initialization checks. Do not delete a populated save to conceal a migration failure. All retained timed gameplay follows [world time](world-time.md).

Acceptance A01–A03, A18–A19, A21, A29–A33: **Not run**. Inspect fresh startup and representative saved worlds separately. Record each enabled/disabled content family, reason, dependency, and observed result.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Section 13. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.

## Local source audit follow-up

The November 29 [M1 source audit](../planning-artifacts/m1-source-audit.md) records pinned local paths, observed behavior, reusable hooks, and remaining coverage. It is source evidence, not gameplay acceptance.
