# Acceptance catalog

Updated: November 29, 2026.

Catalog imported verbatim from the handoff; no acceptance result is claimed.

| ID | Observable result |
| --- | --- |
| A01 | Ordinary character creation offers only Survivor and produces an unknown peasant at the fixed hidden encampment, with one dagger, no other gameplay gear/supplies, no gold, and no earned fame or renown. |
| A02 | Both TazUO clients show the custom terrain and scenery consistently with server collision and movement. |
| A03 | The intended custom world starts without unintended UO quests, destinations, population, or player-accessible supernatural acquisition routes. Hostile cultist powers remain allowed. |
| A04 | Either brother can play alone and make meaningful progress from the fresh untrained start without prior skill grinding or staff boosts; both can cooperate in the same world. |
| A05 | A named survivor rescued by one player appears exactly once at the correct location for the other player. |
| A06 | Simultaneous or repeated rescue interactions cannot duplicate the survivor or award contradictory world outcomes. |
| A07 | A valid player-selected construction site works without requiring a predetermined settlement hub. |
| A08 | Residents can reach and use their assigned work areas, equipment, and provisions. |
| A09 | Militia training, equipment, and supply changes persist and materially affect defense. |
| A10 | With the owner offline and another player online, the community continues working and can suffer damage or destruction. |
| A11 | With no humans online, consequential gameplay state and remaining durations do not advance. |
| A12 | Restarting an empty world does not apply unintended offline catch-up, regenerate supplies, or complete training. |
| A13 | An interrupted assault resumes without healing damage, duplicating attackers, or resetting progress. |
| A14 | Destruction and ordinary NPC loss remain visible after reconnect and restart; the explicit essential starter-NPC life exception does not respawn other dead people. |
| A15 | Player death leaves equipped items, currency, and nested carried items at the death site, with no unintended insured/blessed/newcomer retention. |
| A16 | The same player returns alive at a valid safe destination; an unavailable preferred destination uses the agreed fallback. |
| A17 | Corpse recovery and expiry obey the chosen loot policy and the paused gameplay clock. |
| A18 | Re-running content initialization does not duplicate NPCs, structures, stockpiles, or sources of threats. |
| A19 | Saving and loading preserve entity relationships, inventories, needs, essential-NPC designation, skills/stats, required progression state, structures, corruption, events, and gameplay time. |
| A20 | The agreed small population and two-client load meet measured responsiveness targets. No unmeasured large-army promise is substituted for testing. |
| A21 | Every ordinary creation route starts trained skills at zero and grants no earned stat advancement or profession bonuses. The functional raw-stat/resource baseline is explicit and still permits basic actions. |
| A22 | A representative early survival session produces understandable development in the relevant skills and/or stats under the defined policy while delivering meaningful world outcomes before mastery. Both skill and stat progression have validated routes. D014 adds representative-session pacing checks: combat develops more slowly than crafting, attributes rise slowly, and crafting mastery requires sustained meaningful play. Numeric targets must be selected before claiming this pacing passes. |
| A23 | Repeated trivial actions and artificial training loops do not produce farmable skill or stat advancement, whether performed manually or through automation. Low-skill and alternate gain routes cannot bypass the policy. |
| A24 | Repeated needed work remains useful and playable even when it does not qualify for additional gains; anti-farming rules do not require pointless activity switching. |
| A25 | A Survivor can develop more than one mundane discipline without selecting another fixed class or rerolling. Under D015, no combined skill-point budget forces other skills down or blocks learning another discipline; individual mastery ceilings remain. Any grandmaster-count restriction requires a separate adopted rule. |
| A26 | Eligible learning events cannot award duplicate gains through retries, reconnects, or restart; any retained repetition/eligibility state survives as the policy requires. |
| A27 | Empty-world time does not advance learning timers, grant progression, refill needs, or regenerate scarce resources. |
| A28 | The opening presents concealed, impoverished shelter, starving and frightened inhabitants, and peasant guards with pitchforks/torches. Dialogue and systems do not grant the newcomer heroic standing. |
| A29 | Early loot, vendors, placed items, crafting, rewards, and NPC inventories provide only the intended crude equipment; good weapons/armor and plate have a documented later acquisition boundary. |
| A30 | Players and ordinary NPCs need scarce food and drinkable water to remain alive. A fresh dagger-only Survivor has viable ways to begin meeting those needs. |
| A31 | Gold remains scarce across initial grants, rewards, loot, vendors, and repeatable economic interactions; no inherited stock system bypasses that rule. |
| A32 | Every designated essential starter NPC remains alive under combat and survival hazards and across restart, without duplicating the NPC or granting blanket immortality to other people or communities. |
| A33 | Implemented hostile content is consistent with demons hunting humans for food/slaves and cultists seeking sacrifices. Cultist gifts/ascension remain enemy lore and do not enable supernatural MVP player abilities. |
| A34 | For the proposed chapel opening, a normal fresh Survivor can obtain food and return through an understandable hiding/sneaking or avoidance route at zero trained skills, without staff privileges, temporary skill grants, or a mandatory fight against the village commander. |
| A35 | The proposed warning about a lesser demon commanding village minions matches the world. The player can heed it, withdraw, choose another activity, or enter at their own risk; the food task does not gate the sandbox or require a boss kill. |
| A36 | Food delivery and the proposed opening's shared outcomes persist once for both players. Retries, later arrivals, and repeat requests do not duplicate food/rewards, reset a defeated commander, or bypass anti-farming rules. |

Use automated checks for important persistence, timing, and state transitions where they provide real protection. Use client playtests for navigation, presentation, interaction, and whether decisions are understandable and enjoyable.

## Execution status

**A01–A36: Not run.** The statements above describe required observable outcomes, not results. A34–A36 apply if the proposed chapel opening is adopted. SDK/tooling checks do not count as gameplay acceptance.

For each execution record the A-ID, build commits, asset revision, configuration, ordinary/staff account status, initial save, steps, expected/actual results, evidence, and verdict in [playtests](../playtests.md). Retain failed results when a later run passes.

## Coverage by document

| Area | Acceptance IDs |
| --- | --- |
| Creation/progression | A01, A04, A21–A26 |
| Custom world/assets/content | A02–A03, A20, A28–A29, A33 |
| Rescue, work, construction, militia | A05–A10 |
| Clock, loss, restart, initialization | A11–A14, A17–A19, A26–A27 |
| Death | A15–A17 |
| Survival, economy, essential identities | A08, A29–A32 |
| Proposed opening | A34–A36 |

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Section 14.2. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
