---
title: 'Resource-backed Carpentry learning'
type: 'feature'
created: '2026-11-29'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
---

<frozen-after-approval reason="owner-approved resource-backed progression and ordinary wood">

## Intent

Replace the repair prototype's finite per-need learning quota with resource-backed meaningful progression. Valid resource-consuming repairs of genuine needs can keep teaching, including eligible failures; useful new supply-pile builds can teach. Preserve slow provisional skill/stat rates, relevance/individual ceilings, replay protection and exclusion of player-manufactured damage. Existing hostile-damaged piles remain ineligible for repair/rebuild learning until trusted incident validation exists; this prevents arranging an enemy damage loop. Ordinary crafting recipes still require adapters.

Use ordinary wood for repair and building instead of requiring a special repair-only resource. Regular logs and boards count one unit each and can be combined; special wood is not silently consumed. New caches contain ordinary boards. Existing saved salvaged wood remains usable through compatibility handling. Do not reset finite world caches, replenish materials, grant starting tools, or update the running server.

Lumberjacking must require substantial effort so material acquisition supports demanding Carpentry progression. Record this confirmed direction; exact gathering rates and harvesting changes require measured gathering-to-production pacing and are outside this patch. Preserve beginner access, existing material quantities/work durations, and no-faster-than-base progression requirements.

</frozen-after-approval>

## Implementation Notes

- Small bounded code change; no schema migration, deployment or destructive save conversion. Existing allowance wire field and legacy wood class remain only for save compatibility, not active quota behavior or new production.
- Code map: Learning/RepairSupplyCrate.cs resolution; RepairProgressGump.cs feedback; Construction/ConstructionSystem.cs successful build; PlayerSupplyPile.cs explicit repair exclusion; Learning/WoodMaterials.cs shared ordinary/legacy material accounting; RepairFixtureSystem.cs and World/StartingWorldSystem.cs new cache material.
- Tests: continued learning after five failures, once-only costs/credit, old exhausted saves, mixed ordinary/legacy materials, insufficient/rare-material rejection, construction credit, non-teaching damage/rebuild, persisted progress and cancellation. Keep existing formula tests.
- Documentation: supersede D012 quota and relevant construction restriction explicitly; preserve dated evidence as history. Record wood/lumberjacking direction and pending pacing verification.

- Baseline server: `e42d3e9f1ac0d5a5e1405a3b384b4a95a35dd44a`; docs: `6891d29f01aac35079f392e56063e09b17008590`.

## Review Triage Log

Independent blind review; six findings retained. No additional review layers configured for this one-shot workflow.

| Finding | Verdict and evidence | Resolution |
|---|---|---|
| Maintained construction cost still says salvaged wood | Low: two current instructions retained obsolete material wording. | Updated operations/spec to ordinary wood and compatibility boundary. |
| Legacy test only round-trips current serializer | Medium verification gap: unchanged schema was inspected, but current serializer alone cannot prove old ordering. | Added independent version-zero crate and wood writers; exhausted need, pending callback, field values and material use verified. |
| Mixed material build lacks integration coverage | Medium verification gap: helper coverage alone does not verify successful build credit/cost integration. | Added nested boards/logs/legacy build, special-log exclusion and repeated-poll assertions. |
| Special logs lack exclusion coverage | Low verification gap: both log and board resource branches exist. | Added OakLog and resource-mutated Log; neither satisfies or contributes to cost. |
| Build cancellation checks only fractional skill credit | Medium verification gap: complete skill/stat state must stay unchanged now builds can teach. | Added Base, earned Dexterity and remainder checks for all seven interruption cases. |
| New build learning lacks policy-boundary coverage | Medium verification gap: policy helper is tested, integration newly awards learning. | Added disabled, locked, capped and irrelevant completed-build cases; physical result/cost still occur without credit. |

## Verification

- Release solution build passed with zero warnings/errors.
- Final focused Bastion tests: 166 passed, none skipped, including independent old save layouts, mixed materials, quota removal, policy boundaries and replay/cancellation.
- Full server suite: 1,109 engine + 1,537 content = 2,646 passed, none skipped.
- Relative documentation links and Git whitespace checks passed.
- Persistence evidence here is automated serialization/load-hook testing, not a new live world restart. No new client playtest, harvesting balance measurement or main-runtime deployment was performed. Saved resident dialogue remains persisted; corrected hammer directions apply to newly seeded residents, without reseeding existing worlds.
- Saved legacy wood and the old allowance wire field are retained solely for compatibility; no new custom repair wood is seeded. Rates, work durations and resource quantities are unchanged. General crafting, trusted enemy repair provenance, finite starting-world tool acquisition and lumberjacking tuning remain follow-up work.
