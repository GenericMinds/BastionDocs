# Delivery milestones

Updated: November 29, 2026.



These milestones are a proposed delivery sequence. The confirmed requirements remain the destination; scope reductions must not quietly replace them with fixed settlement hubs, personal copies of the world, magical or well-equipped starters, unrestricted training spam, or an already prosperous refuge.

## Current tracking

The [MVP todo map](mvp-todo-map.md) owns the actionable task checklist and dependency map. This document retains the milestone-level delivery scope.

| Milestone | State | Evidence / next boundary |
| --- | --- | --- |
| M0 | In progress | Documentation/tooling baseline complete; both Release builds and existing tests passed. F01–F07 now complete: data compatibility, two-client connection, save/restart, and isolated restore passed. Initial source audit and M1 stories are recorded; D005–D007 narrow key choices. Prototype baseline and repair-learning policy are delivered; essential roster and broader tuning remain. See [M1 plan](../planning-artifacts/m1-implementation-plan.md). See [runtime evidence](../operations/foundation-runtime.md). |
| M1 | In progress | Persisted active-time probe and server-owned Survivor creation verified; matching client UI, repair learning, authored region and chapel are verified within bounded scope. Tool acquisition, full survival/opening integration and acceptance remain. See the [M1 plan](../planning-artifacts/m1-implementation-plan.md). |
| M2 | Partially implemented | Supply-pile construction and shared storage verified; rescue, community identities, needs, permissions and wider catalog remain. |
| M3 | Isolated damage prototype only | Construct-hostile damage verified; trained defenders, assaults and community loss remain. |
| M4 | Not started in this work | Full-loop evidence and endurance tuning follow working component tests. |

The [acceptance catalog](acceptance.md) owns A01–A36. A34–A36 are conditional on adopting the current opening proposal. [M0](m0-foundation.md) records the immediate bounded work.

Audit clock and save semantics in M0 and test them incrementally; do not postpone discovering incompatible inherited timers until M4. Preserve the original milestone sequence as a proposal rather than silently treating every implementation detail as approved.


### M0. Documentation and foundation

- Create the maintained documentation set and decision log.
- Resolve practical environment and asset access.
- Pin a server/client/toolchain/data combination that builds and connects.
- Run two TazUO clients against one private ModernUO world and verify ordinary world saving.
- Specify the functional starting baseline, first advancement policy, and essential starter-NPC roster without treating their currently open details as previously approved.
- Record actual setup and validation results.

### M1. Controlled custom starting area

- Load a small original terrain/scenery package with matching client/server dimensions.
- Create the fixed hidden encampment, its desperate inhabitants, and frightened peasant guards with pitchforks and torches. Apply permanent survival to the designated essential starter NPCs.
- Implement ordinary Survivor-only creation with no learned skills, earned stat advancement, fame, gold, or starter kit; give the single dagger and a documented functional baseline.
- Replace stock start locations, active regions, unintended content generation, equipment/money grants, and incompatible player progression.
- Validate movement, collision, basic interaction, mundane combat, one original animated creature, and a custom visual asset pipeline.
- Make a first food/water and useful-work loop playable at the actual untrained start, and demonstrate one legitimate advancement path plus one rejected spam loop.
- For the latest proposed opening, place the desperate camp in the concealed forest chapel, add the NPC food request and village warning, and prove a beginner avoidance route to supplies outside the commander's territory.

### M2. Persistent rescue and a player-chosen encampment

- Place a small set of construction objects at a valid player-selected site.
- Rescue one named survivor, escort or otherwise deliver them, and assign a useful role.
- Store scarce food, drinkable water, and other shared supplies with persistent membership/work and needs state.
- Observe the same survivor from both connected clients.
- Save, stop, reload, and repeat initialization without duplication or loss of state.

### M3. Independent defense, training, and consequences

- Train and equip a small militia group.
- Introduce one source of demonic pressure and an assault.
- Keep the community operating while its owner disconnects and the other player remains online.
- Resolve defense, damage, casualties, and recovery according to the implemented rules.
- Verify a loss case as well as successful defense; save and reload the aftermath.
- Keep protected starter identities alive while preserving ordinary loss elsewhere. Protection must not spread through membership or recruitment to other NPCs.

### M4. Complete the MVP loop and tune it

- Verify full carried-item loss and safe player respawn.
- Verify the empty-world pause across all active gameplay systems and across server restarts.
- Pause and resume an assault without resetting it.
- Tune provisions, training, pressure, and endurance toward the agreed absence target.
- Playtest rescue, provision, build, defend, lose, recover, and reclaim as one loop.
- Tune meaningful skill/stat development, basic food/water access, crude gear, and scarce gold together. Verify that the core loop is worthwhile before mastery and that early routes do not leak late equipment.
- Check representative manual and automated action loops, legitimate repeated work, and save/reconnect behavior under the chosen progression policy.

## MVP scope recommendation

One compact authored region, the fixed hidden encampment, a dagger-only untrained peasant start, a small build catalog usable at player-chosen sites, a handful of survivors with an explicit essential-NPC subset, meaningful mundane progression, food/water survival, scarce gold and crude equipment, peasant militia, a small enemy roster, and one complete demonic threat/assault implementation form a useful first complete slice.

The portal-opening role is a proposed first threat implementation because its source, attackers, and interruption are easy to communicate. Preserve the other archetypes in architecture and design; do not imply all three are already implemented. Exact first-release inclusion remains a scope decision.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Section 14. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
