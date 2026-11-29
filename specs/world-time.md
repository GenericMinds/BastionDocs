# Shared world and gameplay time

Updated: November 29, 2026.

Design baseline with the bounded M1-01 active clock and disposable probe implemented. See [verification](../implementation-artifacts/m1-01-verification.md) for automated and isolated runtime evidence. Inherited gameplay timers remain unchanged; complete gameplay pause and A01–A36 acceptance have not been verified. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

| Concern | Contract |
| --- | --- |
| Purpose | Advance one shared simulation while any eligible human is online; pause when none are. |
| State | Proposed saved gameplay clock, event identifiers, remaining durations, and current event states. |
| Inputs / outputs | Session transitions and elapsed active time advance eligible systems; save/login services continue independently. |
| Shared / personal | Time is world-wide, including absent players' communities and timed personal learning state. |
| Failure / recovery | Resume remaining work after reconnect or restart; never catch up unplayed wall time or reset an assault. |

Audit inherited hunger, thirst, combat, movement, AI, corpses, resources, and expiry timers as well as custom systems. O09 determines eligible sessions. O02 governs the interpretation of multi-day endurance; no numeric target is selected.

Governing decisions: C07–C09, C15–C17. See the [confirmed register](../decisions.md) and [acceptance catalog](../milestones/acceptance.md).

## Shared consequences

Maintain one authoritative world. Rescued people, damaged structures, supplies, corruption, open or closed breaches, and the aftermath of assaults belong to that world.

Keep character identity and personal progress distinct from shared history. A character may have personal relationships, discoveries, or contribution credit, but a shared rescue is one event affecting one persistent NPC. Later arrivals see the current community, including progress and losses caused before they joined.

Proposed ongoing activities include provisioning, escorting, rescue expeditions, repairs, defense, scouting, and new generated encounters. These can give later characters meaningful work without resetting named survivors into their original captivity.

## Online and empty-world behavior

| Human presence | Required behavior |
| --- | --- |
| Both brothers connected | World simulation advances. |
| One brother connected | World simulation advances for the whole world, including the absent player's communities. |
| Neither connected | Pause gameplay simulation. |

Confirmed first-implementation policy (D007 and the approved M1-01 spec, November 29, 2026): connected in-world ordinary players keep the active clock advancing, including while AFK or dead. Current character access level determines eligibility, not account ownership. Staff-only sessions, character-selection screens, and NPC populations do not. A disconnected character lingering for delayed logout does not count. Entry through the internal map, map/access changes, deletion, disconnect, and replacement session notifications are covered by the lifecycle adapter tests.

M1-01 stores accumulated monotonic milliseconds, a monotonically increasing probe operation ID, remaining duration, status, and completion count in the normal world snapshot. Live session references and process timestamps are not saved. Loading starts paused without downtime catch-up. The loop captures the immutable payload before serialization workers run. Console commands `bastion-time` and `bastion-probe <seconds>` expose the clock and one disposable operation; the command accepts integer seconds from 1 through 86,400. This bound is an engineering limit for the probe, not a gameplay endurance decision. It awards no items or progression.

A completion occurs once within the restored state. A crash can roll back to the last coherent snapshot and replay work performed after that snapshot; the probe provides no external exactly-once delivery guarantee.

The pause applies consistently to consequential gameplay: hunger, thirst, production, militia training, timed learning state, wounds, disease, corruption, enemy buildup, travel, combat, assault progression, and corpse or gameplay-object expiry. Networking, login handling, saving, and administrative operation must remain functional.

Recommended continuation semantics: save an in-progress event and its remaining durations, then resume it. Disconnecting must not reset a raid, restore consumed supplies, duplicate attackers, or complete production. Restarting must not apply unplayed wall-clock time as catch-up.

## The few-days endurance requirement

Preserve the user's wording and intent: provisioned encampments and refugees should resist demons for a few real-world days while the responsible player is offline.

The empty-world pause makes the exact timing interpretation important. **Proposed interpretation:** use actual elapsed seconds while at least one human is connected, excluding empty-world time. Do not convert the target to accelerated game-day units.

Under that interpretation, an owner absent for three calendar days while the other player plays six hours has exposed their community to six hours of simulation. If nobody plays, it has experienced none. A continuously active shard could expose it to the full elapsed period.

This interpretation has not been explicitly confirmed. The target number of hours and normal expected threat level also remain open. A few calendar days under typical short sessions is very different from multiple days of continuous active simulation. Keep the target configurable and surface this distinction before final balancing.

Recommended balance policy: endurance is an outcome of preparation under expected regional pressure. It is not an invulnerability countdown. A poorly located camp, a serious shortage, or an overwhelming invasion can cause earlier failure. Extra supplies extend endurance and support recovery; they do not guarantee victory.

## Verification scope

Acceptance coverage: A10–A13, A17–A19, A26–A27. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “5. Shared”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
