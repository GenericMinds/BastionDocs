# Proposed repair test profile

> Historical prototype profile: D026 supersedes the finite learning allowance and permits completed supply-pile build learning; D027 uses ordinary wood. Preserve the original comparison formulas, but use [current progression rules](../specs/progression.md) for eligibility and material behavior. D028 requires gathering-to-production pacing measurement.


November 29, 2026. **Prototype direction approved:** the owner selected inherited ModernUO defaults, provisional 50% Carpentry / 10% Dexterity expected-gain targets, and suppression of inherited automatic learning. Active-playtime comparison remains required. Other fixture numbers are disposable engineering test inputs, not owner-selected final balance. Applies only to the isolated first learning prototype, not a complete crafting/combat progression system.

## Comparison and learning

Recommend the pinned ModernUO EJ defaults as a reproducible base-UO reference. This is the inherited emulator behavior we can inspect and test, not a claim to reproduce current official retail progression. Record relevant configuration, SkillInfo weights and action opportunity assumptions in the implementation evidence. Exclude accelerated-learning bonuses. Compare individual disciplines at equivalent skill/challenge; the deliberately removed combined cap is not a reason to stop otherwise eligible Bastion development.

Proposed initial learning credit:

| Concern | Test profile |
| --- | --- |
| Carpentry | 50% of the reference's expected skill credit for a comparable eligible attempt; not a flat 0.1 award. |
| Meaningful failure | Half the otherwise eligible Bastion credit; consumes one learning opportunity, just as success does. |
| Dexterity | 10% of the reference's expected Dexterity credit for comparable work, accumulated fractionally and converted to whole stat points. |
| Beginner fixture relevance | This crate can teach Carpentry only below 20.0; useful repair remains available above it. It is not a mastery-training fixture. |
| Individual bounds | Provisional Carpentry ceiling 100.0 and Dexterity ceiling 125; retain existing total-stat ceiling for this fixture. These do not define final mastery or a grandmaster-count limit. No combined skill cap or cross-skill atrophy. |

Use a pure, testable reference calculation derived from the pinned stock formulas, with a documented normalized reference character and no temporary bonuses. Preserve the relevant low-skill and success/failure distinctions in that comparison; do not accidentally copy stock mutations, aggregate-cap blocking or accelerated awards into the actual learning service. Keep fractional skill and stat credit in a persistent ledger; only crossing display-unit boundaries changes the engine fields. A locked skill/stat does not accumulate hidden credit.

These fractions are starting hypotheses. Validate matched traces at novice and near-20 skill, success/failure mixes and different opportunity frequencies. Do not assert a universal wall-clock slowdown from the fractions alone. Any comparison that shows faster progress must reduce the proposed credit or delay acceptance until explained. Combat remains unimplemented here; its future profile must be slower than crafting and no faster than its own base reference.

## Repair interaction

- One fixed damaged supply crate is seeded explicitly by an owner-only fixture command, with a persistent seed-once marker. Repeating bootstrap or deleting the crate/material does not replenish anything.
- The crate starts unusable for storage at 0/100 condition. Each successful repair adds 20 condition; at 100 it becomes ordinary usable shared storage. It has no player damage/reset action.
- Thirty pieces of dedicated salvaged wood are placed in a nearby supply container once. Players collect it normally; nothing is added to a fresh Survivor's kit. Exhaustion is possible; no automatic rescue stock is created.
- Double-click the owned/equipped dagger and target the crate. Each attempt takes five seconds of active world time, costs one salvaged wood at resolution, and requires range/LOS, a living connected ordinary Survivor and the owned dagger/material at resolution.
- Success chance is 60% at zero Carpentry, increasing linearly to 100% at 20. This controls useful work, separately from advancement. A valid failed attempt consumes material and may teach; invalid or canceled work consumes nothing.
- The genuine crate need has five learning opportunities total, shared across workers and success/failure. Each valid resolution spends at most one; exhausted work can still repair. Skill/stat locks or relevance limits do not preserve opportunities for later farming.
- Only one attempt per character and one pending repair per crate. Busy requests consume nothing. Movement out of range, death or logout cancels without credit/material cost; the player must start again. A saved pending attempt is canceled after restart if its actor is no longer valid/connected; it never auto-completes offline.

## Prototype isolation

Suppress stock automatic skill/stat learning for ordinary SurvivorMobile characters while this opt-in prototype is enabled; validated repair is their only implemented learning adapter. Other actions keep their normal success/results. Staff and old stock test characters retain existing behavior. Explain this plainly in the fixture UI/evidence rather than presenting other disciplines as implemented.

## Pinned comparison contract

Reference server HEAD `58bdbc8ac03fe6b9f2c9a5a4e0b873c625c43874`, EJ defaults. Normalize to only Carpentry trained, combined ceiling 700, individual ceiling 100, stats 20/20/20, Strength and Dexterity locks Up, no acceleration/modifiers/faction loss/anti-macro restrictions. This is a direct-check comparison, not a simulated stock recipe. Removing aggregate-cap blocking is intentional.

Let b be base skill and p the fixture challenge probability. Below b=10, Gain-invocation probability G=1. Otherwise g0=clamp(((1-b/700)+(1-b/100))/4,.01,1), g1=clamp(((1-b/700)+(1-b/100))/4+(1-p)/4,.01,1), and G=p*g1+(1-p)*g0. Average the independent stock passive roll; actual repair outcome is separate. Expected stock skill increment is G*0.25 at b<=10, G*0.1 above 10. Near the individual ceiling, average each clipped 0.1/0.2/0.3/0.4 increment rather than clipping their mean. No-challenge checks award zero.

Stock eligible expected Dexterity increment is G*0.05*0.25 (Carpentry primary Strength, secondary Dexterity), subject to locks, limits and strictly more than three seconds since last gain. Five-second repair spacing clears this cooldown; retain it in faster reference traces. Success earns selected fractions, meaningful failure half those fractions. Below-20 relevance applies to both skill and Dexterity. Persistent fractional ledgers must not accrue hidden credit while locked/capped; do not cause atrophy.

Test 9.9, 10.0, 10.1, 19.9, 20.0 and locks/caps. Compare expectations, not every random stock run (short runs can earn zero). Compare equal five-second opportunities and nominal stock Carpentry 1.25-second cycles with cooldown modeled. Resource acquisition and world opportunity supply remain later playtest work.

Configuration `bastion.repairLearningEnabled` defaults false. Enabled suppresses ordinary Survivor stock learning even before seeding; disabled stops the adapter and restores inherited behavior. Create fixture beside an owner's targeted valid location without worldspace layout changes. Saved pending attempts are canceled on the loop after load before resolution; completed needs, allowances and personal credit persist. Disconnect/death/invalid range cancel work without cost. This is cancellation, not offline completion.

The controlled fixture must contain no stock teachers, advancement scrolls or other ordinary grant routes. Direct scripted/admin assignments are not earned learning and must not fabricate ledger credit. Test low-skill, regular, legacy, Pub45 and direct stock gain entry points. This is bounded prototype isolation, not proof that every content grant route in the game has been removed.

## Decision scope

Approving this profile selects a reversible test configuration and behavior for the first fixture. It does not establish final time to mastery, an exact official-retail equivalence, a global activity catalog, final stat limits or grandmaster specialization rules. After the prototype works, playtesting determines whether progress feels slow but worthwhile.
