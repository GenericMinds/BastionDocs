# First M1 implementation packet

November 29, 2026. Status: proposed engineering sequence grounded in the [source audit](m1-source-audit.md). M1-01 through M1-04 are implemented within recorded boundaries; see the [completed register](../milestones/completed-work.md). M1-05 has component evidence but integrated tool/supply access remains unfinished. M1-06 remains open for the complete ordinary-player slice. This packet is an intermediate part of [M1](../milestones/plan.md), not a reduction of its custom-map, inhabitants, art, or survival requirements.

## Intended first playable result

An ordinary Survivor enters a controlled test area with one dagger, no training or earned advancement, and functional base attributes. The player obtains a finite real supply and delivers it to shared storage. Another player sees the same stock. One legitimate action teaches, a meaningful failure can teach under explicit criteria, and manufactured repetition does not. Progress and supplies persist; enabled gameplay pauses when the final eligible player disconnects.

The test area and supply interaction are engineering fixtures until original geography and opening decisions are adopted. They do not establish chapel lore, a final food source, permanent safety, or a replacement for the later rescue loop.

## Recommended implementation order

| Story | Scope / likely files | Dependencies | Observable completion |
| --- | --- | --- | --- |
| M1-01 — Active time and saved operations | New UOContent Bastion clock/persistence module; existing login/disconnect hooks. K02–K05 subset. | D007; explicit treatment of dead players before shipping that edge case. | Two players → one keeps time moving; last disconnect freezes remaining work; staff-only/selection screens do not advance it; AFK ordinary player does. Save/restart with an unfinished test operation preserves its remainder and completes it once. Networking and saves work while paused. |
| M1-02 — Server-owned Survivor creation | CharacterCreation.cs, PlayerMobile.cs/content policy, configuration and tests. P01/P02 subset. | D005; tune and document numeric baseline; decide cosmetic clothing/race presentation and a safe configured test arrival. | Both supported creation packet forms produce zero trained skills/earned advancement, zero initial recognition, exactly one ordinary dagger as gameplay gear, no bank ticket/gold/kit, fixed arrival. Submitted professions/allocations cannot change this. Effective racial bonus is not a concealed starter build. A fresh player can move, carry the dagger, and perform the chosen basic action. |
| M1-03 — Survivor creation UI | CharCreationGump and related screens; existing packet writer/scene integration. | M1-02 contract. | Appearance/name and Survivor confirmation; no profession/skill/stat allocation or stock-city choice. Show functional attributes distinctly from earned advancement; cancel/back works; ordinary client/server creation agrees. |
| M1-04 — One learning policy and durable evidence | New UOContent learning service/persistence; SkillCheck and direct routes available in the slice. P03/P04/P06 subset. | D006; specify qualifying outcome/failure, skill/stat association, repetition scope, and provisional tunable rates/caps before implementation. | Legitimate useful result and an eligible meaningful failure can teach; rejected repetition still permits ordinary action results. Replay/relog/restart cannot re-award the same outcome. Low-skill, regular and alternative stat-gain routes cannot bypass policy. Staff grants remain explicit administrative actions. |
| M1-05 — Controlled shared supply fixture | Custom region/bootstrap, finite supply and storage, relevant configuration; no broad stock population. W02/W05/S01/OPE04 subsets. | M1-01/02/04; chosen test coordinates and explicit supply interaction. | Two clients see one quantity; concurrent delivery consumes/adds each item once; repeated bootstrap does not duplicate resources; persistence and empty-world pause hold. Fresh startup and loading an existing fixture are both tested. |
| M1-06 — Integrated ordinary-player playtest | Both repositories plus BastionDocs evidence. | M1-01–05; every enabled gameplay timer/deadline classified. | Run the complete fixture with ordinary accounts. Confirm creation, useful action, accepted/rejected learning, two-player observation, disconnect transitions, save/restart, and restore. Record limits and failures separately from build results. |

Each story should be split further if implementation exposes a larger dependency. Use BMAD build when implementing meaningful code; its root remains the parent workspace. All final product choices live in the decision register/specs, not only in a story.

## Verification required before calling the slice playable

- Clock tests use controllable elapsed time and session transitions, including duplicate notifications, abrupt disconnect, same-account reconnect, entry from Map.Internal, and save at a transition. Test the real integration path as well as pure clock arithmetic.
- Persistence tests verify saved operation identity, remaining duration, and exactly-once outcomes across reload. Include a save after completion and before the next operation; no boot-time resource or reward duplication.
- Creation tests submit ordinary and altered client values across both packet forms. Inspect backpack, equipment, bank, trained/effective skills, base/earned attributes, reputation, race behavior, and young protections.
- Learning tests cover successful useful work, a qualifying failed attempt, an ineligible failure, duplicate outcomes, manual/automated trivial repetition, direct available reward routes, and persistence of eligibility. Check both skill and stat changes.
- Pause tests must cover the systems actually enabled in the fixture: needs, NPC AI/combat if present, resource refill, expiry and production. An unused inherited system may be excluded with evidence; an active one cannot be ignored.
- Run appropriate server/client tests and Release builds after code changes. Then perform separate in-client tests with two ordinary characters and preserve evidence in BastionDocs. Do not mark whole A-checks passed from narrow unit tests.

## Scope decisions and remaining inputs

D005 chooses functional base attributes and separately shown zero earned advancement. D006 chooses useful outcomes and meaningful failures for prototype learning. D007 chooses connected in-world ordinary players, including AFK, with staff-only sessions excluded. These choices narrow O15/O07/O09; exact numbers, eligibility details, and edge cases remain explicit.

The original region, essential NPC roster/protection (O01), safe return (O03), food/water balance (O08), and opening mechanics (O19) remain necessary for full M1. Neither this packet nor the stock baseline resolves them. Preserve ordinary loss, no player magic, the single-dagger start, and no compulsory training grind.

## Immediate next action

Integrate finite hammer acquisition into the starting world and verify salvage, construction, repair and learning together with ordinary Survivors. Measure active-playtime progression before calling provisional rates slower.

### Component history

M1-02 server-owned creation is implemented with automated and ordinary-client restart evidence; see [verification and remaining limits](../implementation-artifacts/m1-02-verification.md). The approved prototype uses human 20/20/20 with zero earned advancement and no clothing grant (D009; built-in human body undergarments). **M1-03** matching client presentation is implemented and reviewed; see [client evidence](../implementation-artifacts/m1-03-verification.md). The [server orphan cleanup](../implementation-artifacts/m1-server-template-cleanup-verification.md) is complete. D011–D012 select repair and its shared per-need learning allowance; D017 selects provisional rates and isolated Survivor learning. M1-04 now has server code, automated tests and two-player/restart evidence; see [verification](../implementation-artifacts/m1-04-verification.md). Broader progression and world pacing remain unfinished. M1-01 is complete for the clock/probe only; connected dead ordinary players count under the owner-confirmed policy. Full-world timer integration remains unfinished.
