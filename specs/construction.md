# Construction and site selection

Updated: November 29, 2026.

The bounded supply-pile prototype is implemented, reviewed and verified through automated tests and isolated two-player/restart checks. Broader construction acceptance and final balance remain unverified. Confirmed requirements, proposals, and open details retain the statuses stated below.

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

### Approved supply-pile prototype

The [construction implementation spec](../implementation-artifacts/spec-player-construct-lifecycle.md) defines the completed bounded slice. [Verification](../implementation-artifacts/construct-lifecycle-verification.md) separates automated checks, actual client observations and remaining integration limits; [operations](../operations/construction-prototype.md) explains activation and tool provisioning.

- Build a three-piece wooden supply pile at a valid player-selected location without a plot. Use the installed matching intact, damaged and destroyed art for this prototype.
- Use a carpentry hammer for building, repairing and rebuilding, including the existing repair activity. Survivors still start with their dagger and required backpack; hammers must be acquired in the world.
- Storage and repair remain shared. Destruction spills the actual stored items onto the ground once and leaves a wreck that players can rebuild using materials. Rebuilding does not recreate spilled goods.
- Hostiles prefer fighting players, then attack nearby constructs within their existing territory restrictions. Each attack deals **5% of maximum condition**, not remaining condition. The prototype interval is five active seconds. Twenty hits destroy a fully repaired pile; multiple enemies can shorten the time to destruction.
- D026 removes the per-need learning allowance. Completed resource-consuming supply-pile builds can teach at the provisional Carpentry/Dexterity rates. Player-pile repair/rebuild still does not teach until trusted hostile incidents can be distinguished from player-arranged damage. Genuine authored repair needs teach without a quota. D027 uses ordinary boards/logs and accepts saved legacy wood; see [progression](progression.md).

Provisional test costs are 10 ordinary wood (combined regular boards/logs, with legacy wood accepted) and 10 active seconds to build. Repair/rebuild attempts cost one wood and five active seconds; successful work restores 20 condition points. These are disposable prototype settings, not final construction economy or siege balance. Private ownership, demolition, the wider catalog and long-term tool economy remain open.

### Clearing ruins and preserving generated geography

**Confirmed target:** other players may clear destroyed player-built constructs, allowing demolished or abandoned player settlements to be reclaimed. Authored and procedurally generated structures must never be permanently cleared by players; preserve the original world layout. Removal eligibility must use persistent construction origin, not current condition or visual appearance. Damage and repair are separate from permanent removal.

Recommended first clearing interaction: a timed hammer action on a player-built wreck, leaving spilled goods untouched and producing no materials or learning. Exact action timing and handling of intact abandoned player buildings remain open. Do not infer an abandonment timeout or permission to demolish intact structures from the wreck-clearing requirement. Clearing is a follow-up to the current lifecycle implementation and is not yet implemented or verified.

**Confirmed visual target (D019):** provide distinct destroyed, damaged and repaired sprites for these constructs. Their condition must be recognizable in the world without opening a status UI. Select an appropriate asset for each state, preserve the same state for every viewer, and restore the matching visual after save/restart. Exact thresholds, art assets, damaged variants and destroyed-object rebuilding/salvage behavior remain open. The M1-04 single-sprite repair fixture is not completion of this requirement.

Player-established resistance can be completely destroyed. Preserve the consequences and allow rebuilding from what remains under the agreed recovery rules. Proposed remains include ruins, damaged workstations, salvage, abandoned goods, displaced residents, captives, and hostile occupation.

Do not instantly restore a destroyed community because its owner logs in. Protection of the starting camp beyond the confirmed essential-NPC survival exception, and the recovery route after widespread destruction, remain open in Section 16.

## Verification scope

Acceptance coverage: A07–A08, A10, A14, A18–A19. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “7. Construction”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
