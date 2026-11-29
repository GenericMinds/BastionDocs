---
title: 'Target one minute for ten beginner wood'
type: 'feature'
created: '2026-11-29'
status: 'done'
route: 'oneshot'
review_loop_iteration: 0
---

<frozen-after-approval reason="owner superseded fifteen-percent reduction with one-minute beginner target">

## Intent

The owner superseded the initial 15% reduction with about one minute to obtain ten wood for a fresh Survivor. Keep wood yield, success chance, recipe costs and Carpentry gains unchanged. Scale chopping timing by 1/0.375: nominal EJ attempts take 2.4 seconds; at the baseline 4% success chance, the expected time to the first ten-log success is 60 seconds. The occasional human eleventh log remains. The ten-second build is additional. This is an expected chopping-only target, not a guaranteed countdown or a rule for higher skills. Travel, tool acquisition and depletion remain separate.

</frozen-after-approval>

## Implementation Notes

- Two timing expressions in content-side `Engines/Harvest/Lumberjacking.cs`: effect interval and final sound/completion delay. Apply consistently to existing lumberjacking, including staff/stock characters; no engine, mining, fishing, schema, player-state migration or live deployment.
- Existing EJ baseline remains selected. Scaling both timing components also preserves the same ratio for inherited multi-effect chopping. Actual playtime includes retargeting, travel, depletion and scheduling overhead; only nominal timer-controlled throughput is reduced by 62.5% relative to the inherited timer-controlled baseline.
- Update source-derived calculation/report and decision register. Existing harvesting learning, tool acquisition and active-time/persistence integration remain unfinished.
- Verify source arithmetic, rerun the analysis, build Release and run existing relevant tests. No implementation-mirroring test for two constant timing changes.

- Owner amendment during implementation: “how about 1 minute to obtain 10 wood” supersedes the earlier fifteen-percent instruction before deployment.

## Review triage and verification

Independent blind review; no additional layers configured for this one-shot change.

| Finding | Verdict/evidence | Resolution |
|---|---|---|
| Approval metadata names old percentage | Low: metadata contradicted owner amendment. | Updated reason to D030; intent follows the explicit owner amendment. |
| Specs call all timings unselected | Low: general open wording contradicted the selected beginner timing. | Narrowed open scope to yield, recovery, learning and further balance. |
| Source-check script omits multi-effect interval | Low: report covers both timings but script guarded only completion. | Added interval expression assertion. |
| Final validation outcomes missing | Low: review occurred while validation was running. | Recorded completed results below. |
| Preliminary: generated JSON missing new scenario | Low: output was stale during amendment. | Regenerated; approved row yields 70 seconds gathering/build. |
| Preliminary: baseline table/prose says current/no code change | Low: historical baseline was insufficiently labeled. | Explicit inherited-baseline labels and D030 follow-up boundary. |
| Preliminary: stochastic time varies substantially | No defect: intent and report explicitly target expected time. | Retained random-failure and overhead caveats; no guaranteed countdown claim. |

- Release solution build passed, zero warnings/errors.
- Existing UOContent suite: 1,537 passed, zero failed/skipped.
- Source-derived model rerun and spot-checked: 2.4-second attempts, 4% beginner success, 60-second expected first batch, 70 seconds including build. Multi-effect interval scales by the same factor.
- Relative links and Git whitespace checks passed. No new persistence behavior, live playtest or deployment is claimed. Existing harvesting integration gaps remain documented in the baseline report.
