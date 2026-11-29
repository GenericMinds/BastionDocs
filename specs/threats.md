# Corruption, threats, and assaults

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

Governing decisions: C10, C13, C15–C19, C22, C38–C43. Enemy lore is maintained in [demons and cultists](../lore/enemies.md).

| Concern | Contract |
| --- | --- |
| Purpose | Threaten people and reverse reclamation through intelligible sources and persistent consequences. |
| State | Proposed source identities, corruption areas, attacker identities, assault progress, targets, damage, casualties, and aftermath. |
| Inputs / outputs | Sources generate pressure under a policy still to be specified; defense consumes real resources and affects outcomes. |
| Shared / personal | Defeat, cleared threats, damage, and losses belong to the world, regardless of which player witnessed them. |
| Time / persistence | Pause pressure, combat, and assaults with no humans online; persist remaining durations and current participants. |
| Failure / recovery | Resume an interrupted assault without duplicate attackers or healed damage; preserve a destroyed community. |

## Corruption as a changeable condition

The user requested areas of corruption and spreading influence. Proposed gameplay consequences include degraded food or water, altered travel risk, enemy attraction, damaged productivity, and conditions that make habitation difficult.

Destroying or suppressing a source can reduce pressure. Recovery can require clearing blight, repairing infrastructure, obtaining supplies, and bringing people back. Use a few connected areas or cells initially rather than assuming every tile needs its own active simulation.

Save the authoritative state of corruption. Reconstruct effects and audio from that state. A restart must not cleanse the world or recreate a destroyed source.

## Assault behavior and consequences

Attacks should have understandable sources and persistent outcomes. Proposed sources include breaches, occupied locations, and regional demonic strongholds. Human hunting is confirmed: demons seek food or slaves and cultists seek sacrifices. A raid may also take supplies, and a larger assault can destroy or occupy a refuge. Detailed outcomes must follow the implemented scope rather than assuming every attack has a complete capture or ritual subsystem.

Proposed outcomes include damaged defenses, burned crops, lost provisions, injuries, deaths, captives, evacuation, scattered refugees, and hostile occupation. Everyone encounters the same resulting state.

Scouting, sightings, activity along roads, and visible buildup can communicate danger. Successful defense or destroying an attacking force should have a meaningful effect on pressure. Exact warning times, recovery windows, and escalation rules require balancing; they are not guarantees of safety.

## Offscreen and offline resolution

Communities can be attacked while the owner is absent and another human is connected. Their actual residents, equipment, provisions, structures, location, and standing orders must influence the outcome.

A future lightweight distant-conflict model may be useful. If used, it must respect the same capabilities and constraints as nearby encounters. Do not make observation itself grant invulnerability or cause an arbitrary defeat. Record enough aftermath for players to understand what happened.

For the compact MVP region, begin with a bounded implementation that can be measured and explained. Large continuously simulated armies are not an assumed capability or a first-milestone requirement.

## Open decisions and acceptance

O11 defines threat replenishment, escalation, and distant resolution; O17 scopes hunting/captivity/ritual mechanics; O10 defines NPC outcomes; O02 defines endurance. The portal-opening role is a proposed first complete threat loop, not a selected implementation.

Acceptance: A09–A14, A18–A19, A20, A32–A33, A35–A36. **Not run.** Exercise both a successful defense and a loss, including last-player disconnect during active combat and restart before resolution.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Sections 8.4–8.6 and 14. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
