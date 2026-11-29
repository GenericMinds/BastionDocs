# Construction and site selection

Updated: November 29, 2026.

Design baseline; gameplay implementation and acceptance have not been verified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

| Concern | Contract |
| --- | --- |
| Purpose | Build resistance at player-selected locations with meaningful terrain and logistical consequences. |
| State | Proposed persistent structures, placement, claim/permissions, condition, repair, destruction, and salvage. |
| Inputs / outputs | Materials and work produce or repair structures; destruction may leave remains according to the selected salvage policy. |
| Shared / personal | Structures are shared world entities; ownership and demolition permission await O06. |
| Time / persistence | Timed construction/repair obey gameplay time; save placement, condition, and relationships. |
| Failure / recovery | Reject invalid/unreachable placements; reload destroyed sites without restoring structures. Rebuild under explicit resource rules. |

O05 defines the first catalog and placement restrictions. The small initial catalog is proposed; eventual construction freedom and player-selected sites are confirmed.

Governing decisions: C13, C15, C21. See the [confirmed register](../decisions.md) and [acceptance catalog](../milestones/acceptance.md).

## Long-term requirement

Support player-chosen community locations and eventual full construction freedom. The fixed refugee arrival point is a special starting condition, not a template requiring every later haven to occupy a predefined hub.

**Confirmed placement policy (D020): no plots.** Players must be able to build repairable constructs at player-selected valid world locations. Do not require a housing plot, predefined lot, authored construction socket or fixed settlement build site. Terrain, collision, reachable access and other explicitly selected placement rules can reject invalid geometry; they are not plot ownership requirements. Exact permissions and restrictions remain O05/O06 work.

Location should create real tradeoffs. Proposed factors include water, food production, wood and stone, road exposure, distance to other refuges, defensible approaches, escape routes, and proximity to corruption or demonic strongholds.

## Recommended first construction scope

Use a modest catalog of placeable shelters, beds, storage, workstations, camp equipment, and defensive pieces on valid terrain. This provides early choice of location while more extensive wall, floor, roof, and multi-level construction is developed later.

The exact MVP catalog is open. Earlier suggestions to begin chiefly by repairing fixed structures are superseded where they would restrict all new communities to preset locations. Repairing authored ruins remains useful optional content.

## Construction lifecycle

Represent player structures as persistent entities or an equivalent mutable system with placement, ownership, health/condition, repair, destruction, and salvage semantics. Do not permanently bake destructible player structures into the base map without a deliberate replacement strategy.

Define support and placement checks for terrain, collision, reachable interiors, doors, supplies, and NPC navigation. Freedom of location does not require allowing geometry that makes people or enemies unable to interact with a camp.

Appropriate attackers should have credible interactions with fortifications. Exact wall damage, siege equipment, climbing, tunneling, flying, and portal placement are future design choices, not assumed abilities of every enemy.

## Destruction and rebuilding

**Confirmed visual target (D019):** provide distinct destroyed, damaged and repaired sprites for these constructs. Their condition must be recognizable in the world without opening a status UI. Select an appropriate asset for each state, preserve the same state for every viewer, and restore the matching visual after save/restart. Exact thresholds, art assets, damaged variants and destroyed-object rebuilding/salvage behavior remain open. The M1-04 single-sprite repair fixture is not completion of this requirement.

Player-established resistance can be completely destroyed. Preserve the consequences and allow rebuilding from what remains under the agreed recovery rules. Proposed remains include ruins, damaged workstations, salvage, abandoned goods, displaced residents, captives, and hostile occupation.

Do not instantly restore a destroyed community because its owner logs in. Protection of the starting camp beyond the confirmed essential-NPC survival exception, and the recovery route after widespread destruction, remain open in Section 16.

## Verification scope

Acceptance coverage: A07–A08, A10, A14, A18–A19. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “7. Construction”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
