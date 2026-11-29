# First meaningful-learning prototype

> Historical prototype profile: D026 supersedes the finite learning allowance and permits completed supply-pile build learning; D027 uses ordinary wood. Preserve the original comparison formulas, but use [current progression rules](../specs/progression.md) for eligibility and material behavior. D028 requires gathering-to-production pacing measurement.


November 29, 2026. **Prototype implemented and narrowly verified; final balance remains open.** D006 confirms useful server-verified outcomes and meaningful failures, excluding manufactured repetition. D011 selects the repair activity and initial mappings; D012 selects a finite per-need allowance shared by successful work and meaningful failures. This document makes a concrete candidate for remaining O07 choices; it does not add a finished progression system or canon.

## Recommended first activity

Repair a damaged wooden supply container using finite salvaged material. This gives the first prototype a mundane, visibly useful result that can connect to shared supplies without requiring combat. The fixture is an engineering test object, not the final opening quest or a new starting grant. A fresh Survivor must be able to attempt it with the dagger and obtain the needed material in the test area.

**Confirmed by the owner (D011):** use repair of a wooden supply container as the first activity, with existing Carpentry and Dexterity as initial tunable mappings. This is not a final discipline catalog.

## Proposed eligibility rules

1. The server creates a repair need with a durable identity, finite required work and a record of its origin. A client click cannot create a need or invent a successful outcome.
2. A successful attempt qualifies only if it consumes the required real material and increases useful condition toward that recorded need. Work on an already restored container produces no learning event and consumes no repair material.
3. A meaningful failure may qualify when the attempt was valid, used real material and encountered an appropriate challenge, but failed its result check. Invalid targets, missing material, canceled actions and impossible tasks do not qualify.
4. **Confirmed direction (D012):** each genuine need has a finite learning allowance shared by success and eligible failure; player-created damage does not replenish it. Proposed implementation: failures spend that allowance rather than creating additional opportunities, and actual repair remains possible after learning is exhausted. How much credit failure gives remains a balance choice.
5. Player-created damage, repairs reversed by the player, moving the same item between containers, and salvaging/recrafting the same material do not mint fresh learning needs. A later genuine world event can create a new need; the server must record its origin. An activity without reliable origin evidence does not award prototype learning.
6. Repeating the same discipline on genuinely new useful needs can teach. Do not impose daily quotas, compulsory activity rotation or login-time bonuses. Challenge relevance should eventually limit trivial work for experts; the first zero-skill fixture is not evidence for a complete high-skill curve.

## Durable outcome contract

Proposed server outcome fields: need ID, attempt ID, actor serial, activity kind, useful change or failure reason, consumed-resource evidence, associated skill/attribute, policy version and applied credit. Clients request actions; only the server emits outcomes.

On the game loop, validate eligibility, apply resource/condition changes and record any credited attempt consistently. A repeated handler or replayed attempt ID must not award again. Persist remaining need/learning allowance and personal earned credit with the world. Reconnect, pause and restart must not reset these records. After a crash, reload one coherent saved state; no claim of durability beyond the server's completed save boundary.

Keep learning separate from action success. Disabling learning does not silently disable ordinary repair or make failed actions succeed. There is no offline learning. Any timed work uses the existing active-time clock; staff grants remain explicit administrative actions outside earned learning.

## Feedback and bounded test configuration

D014 establishes the pace: crafting progresses faster than combat, attributes advance slowly, and crafting mastery still requires sustained meaningful play. Tune the repair fixture against that longer development journey; it must not become an easy route to maximum Carpentry or rapid Dexterity gains. D015 removes the combined skill-point cap while retaining individual mastery ceilings; their exact values and a possible limit on grandmaster disciplines remain unselected. The authoritative [pace and mastery rules](../specs/progression.md#progression-pace-and-mastery) govern numeric choices here.

Show a concise result such as “Repair improved,” “The repair failed,” or “This work no longer teaches you,” alongside the normal resource/result feedback. Show earned skill/stat credit distinctly from base attributes. Avoid claiming the entire progression UI is covered by this prototype.

D016 additionally forbids faster advancement than base UO and prefers slower advancement. Establish the comparison baseline before adopting repair-learning gains; illustrative flat gains from discussion are not approved tuning. Do not label a gain multiplier “slower” without accounting for opportunity frequency, success/failure credit and stat-gain timing.

D017 selects provisional rate ratios; final caps, success probabilities, material cost, useful condition per attempt and failure credit are **not adopted as game balance**. The linked test profile supplies disposable engineering inputs. Use deterministic test configuration to prove award/no-award and persistence before playtest tuning; those fixtures must not silently become production balance. Existing stock low-skill, regular skill and stat gains must not award a second time for this activity. The implementation must explicitly state which other gain routes remain enabled or blocked before ordinary playtesting.

## Acceptance examples for the eventual spec

| Situation | Expected result |
| --- | --- |
| Fresh ordinary Survivor performs valid useful repair | Real material consumed, condition improves, eligible personal learning recorded. |
| Valid challenging attempt fails | No fabricated useful result; configured failure credit spends existing allowance. |
| Same attempt callback fires twice | At most one resource/result mutation and one credit. |
| Player damages and repairs the same object repeatedly | No newly minted learning allowance; ordinary repair behavior remains separate. |
| Two players act on one remaining unit of work | Only valid remaining work resolves; no duplicate material use, completion or credit. |
| Save/restart or reconnect before retry | Need state and credited IDs persist; no replay gain. |
| Final eligible player leaves during timed work | Work pauses; restart does not finish it through elapsed wall-clock time. |
| Further genuinely needed work in the same discipline | Eligible within challenge/need policy; no forced task rotation. |

## Selected prototype and remaining balance work

- Resolved by D011: repair/Carpentry/Dexterity is the first fixture.
- Resolved by D012: use a finite allowance per genuine need shared by successful work and meaningful failures; manufactured damage does not mint more allowance.
- D017 selects provisional half-reference Carpentry and one-tenth-reference Dexterity rates plus isolated Survivor learning. The [test profile](m1-04-repair-test-profile.md) specifies disposable fixture inputs and a pinned comparison; final ceilings, failure credit and world pacing remain balance work. No grandmaster-count limit or respecialization policy is implied.

Authority: [progression specification](../specs/progression.md), [D006 and O07](../decisions.md), and [bounded M1 plan](m1-implementation-plan.md). Implementation is tracked in the [bounded M1-04 build spec](../implementation-artifacts/spec-m1-04-repair-learning.md); tests and live evidence must be recorded before it is called verified.
