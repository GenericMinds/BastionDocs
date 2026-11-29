# Lumberjacking to Carpentry: baseline and next experiment

November 29, 2026. **Source-derived analysis, not an in-client timing result.** D026–D028 authorize resource-backed progression, ordinary wood and substantial gathering effort. The original analysis below preserves the inherited baseline. D030 subsequently selects an expected one-minute beginner target for ten wood; no new learning formula is selected.

Server inspected: `fa6173c001a184da2c4bd3be1241b05108a568d6`. Assets: `3e073cc156fed5a669ddaa19f4f82f961d8ff3c4`. [Reproducible calculation](../implementation-artifacts/analysis/carpentry_pacing.py), [output](../implementation-artifacts/analysis/carpentry-pacing-results.json).

## Approved follow-up: one minute for ten beginner wood

D030 supersedes the intermediate D029 fifteen-percent adjustment before deployment. Scale both lumberjacking timings by 1/0.375. EJ completion delay changes from 0.9 to 2.4 seconds; the multi-effect interval changes from 1.6 to approximately 4.2667 seconds. Yield and success chance remain unchanged. At 4% success, the first ten-log success takes an expected 25 attempts × 2.4 seconds = 60 seconds. The occasional human bonus yields an eleventh log and slightly improves long-run throughput; it does not change time to the first successful batch. Gathering plus building is approximately 70 seconds under these assumptions.

This is an expected beginner chopping-time target, not a guaranteed countdown: the geometric distribution has long tails (roughly a 64% chance to succeed within 25 attempts, ignoring timer/input overhead). Higher Lumberjacking still improves the rate. These remain analytical estimates, not live benchmarks. See the [implementation record](../implementation-artifacts/spec-lumberjacking-rate-reduction.md).

## Findings at the inspected baseline

| Current behavior | Evidence in BastionServer | Implication |
|---|---|---|
| EJ harvesting has one immediate effect, with completion after the 0.9-second sound delay. The 1.6-second effect interval does not make this a 1.6-second attempt when effect count is one. | `Projects/UOContent/Engines/Harvest/Lumberjacking.cs`, `Core/HarvestTimer.cs`, `Core/HarvestSoundTimer.cs` | Immediate retargeting permits short attempts; actual latency, input and timer scheduling add overhead. |
| Ordinary Trammel successes normally yield 10 logs; humans can receive 11 when bank stock permits. | `Core/HarvestSystem.cs` | A single success supplies an entire ten-wood build. Lower success chance alone produces bursts rather than substantial work per log. |
| A fresh Survivor has zero trained Lumberjacking, but 20 Strength contributes an effective value of 4, giving 4% success on regular logs. | `Distribution/Data/skills.json`, `Projects/Server/Skills.cs`, `Projects/UOContent/Skills/SkillCheck.cs` | Beginner gathering is possible with a valid equipped axe, although many attempts fail. No hidden racial skill floor applies to Survivors. |
| Valid harvested results remain possible, but stock skill/stat learning is suppressed for ordinary Survivors while the prototype is enabled. | `Skills/SkillCheck.cs`, `Bastion/Learning/RepairLearningPolicy.cs` | Lumberjacking has no meaningful-learning adapter yet. Higher-skill projections below are hypothetical, not attainable progression through this adapter. |
| Banks contain 20–45 units per 4×3 area; regeneration is 20–30 minutes checked against `Core.Now`. Banks are held in an in-memory dictionary and created on demand. | `Core/HarvestBank.cs`, `Core/HarvestDefinition.cs` | These are not Bastion active-time, persisted depletion rules. Existing harvesting needs integration before full pause/restart scarcity can be accepted. |
| A hatchet requires 20 Strength; lumberjacking requires the axe equipped. A normal BaseAxe starts with 150 uses; harvested successes decrement use for tools exposing IUsesRemaining. | `Items/Weapons/Axes/Hatchet.cs`, `BaseAxe.cs`, `Lumberjacking.CheckHarvest`, `Core/HarvestSystem.cs` | The starting stats support a basic hatchet, but neither axe nor hammer acquisition is deliberately supplied by the current starting seed. Dagger-only creation remains unchanged. |
| Authored tree tile 3290 (0x0CDA) is in the harvest target list. | BastionAssets `sources/starting-world.json`; `Lumberjacking.cs` | Asset identity is compatible; reachability, targeting and the full ordinary-player route still need in-client verification. |

These are local integration findings, not an upstream bug report. The initial audit did not change or externally report inherited harvesting; D030 subsequently changes only the two lumberjacking timings.

## What the arithmetic shows

Assumptions: EJ, Trammel, raw stats 20/20/20, no modifiers, nominal ten-log yield, enough reachable undepleted banks, immediate retargeting, no travel/tool acquisition/competition. Omitting the occasional eleventh log slightly understates supply. Times are expected steady-state estimates, not guarantees or elapsed playtest measurements.

| Gathering profile | Expected logs/minute | Wood for a pile | Wood plus ten-second build |
|---|---:|---:|---:|
| Inherited baseline, zero trained Lumberjacking | 26.67 | 22.5 s | 32.5 s |
| Inherited baseline, hypothetical 20 Lumberjacking | 154.67 | 3.88 s | 13.88 s |
| Inherited baseline, hypothetical 50 Lumberjacking | 346.67 | 1.73 s | 11.73 s |
| **Proposed experiment only:** ten-second attempt, one log on success, 60% beginner success | 3.60 | 166.67 s | 176.67 s |

The proposed experiment reduces nominal beginner supply by about 7.4× while replacing rapid low-success clicking with fewer, longer attempts. It is a starting hypothesis, not an approved balance value or higher-skill curve. Skill gains for harvesting itself still need a matched inherited comparison.

At zero Carpentry, a successful build currently credits 0.125 Carpentry and 0.00125 Dexterity before display-unit accumulation. An eligible repair success credits the same amount for one wood; failure gets half. At 60% repair success, expected credit is 0.1 Carpentry per attempt. Thus repair is much more learning-efficient per wood than building. Slower lumberjacking alone does not equalize activities.

The current supply crate needs only five successful repairs and has no player reset. Player-pile repairs remain non-teaching. The model's hourly repair figures assume an unlimited supply of genuine needs, which the current world does not provide; they expose a future balance risk, not a currently available infinite repair loop.

The existing reference curve also changes sharply around 10 Carpentry and this introductory activity stops teaching at 20. Stationary hourly figures must not be multiplied into a claimed time to mastery. Actual progression changes the rate. These facts argue for measuring several skill bands rather than selecting one headline gain/hour.

## Recommended next implementation packet

1. Establish finite ordinary-world access to an axe and hammer without adding starter items or reseeding existing supplies. Verify availability for two players and recovery when a tool is lost. Placement/acquisition design remains open.
2. Add a bounded Bastion harvesting path with ordinary wood outputs, active-time work, shared persisted depletion and restart-safe recovery. Prevent parallel/replayed completions and resource refill on relog/restart. Keep broader inherited content outside the enabled slice.
3. Add server-verified Lumberjacking learning with rates compared to inherited defaults; no numerical gain rate is selected by this analysis. Decide recovery cadence and the first gathering experiment before deployment. The ten-second/one-log/60% row is a candidate to test.
4. Run ordinary-player gathering → carrying → building/repair, first solo and then with two players sharing a bank. Record tool acquisition, attempts, failures, wood obtained, depleted areas, travel, consumed wood and separate Carpentry/Lumberjacking/stat gains.
5. Compare new builds and genuine repairs per active minute and per wood at novice, around 10 and near 20 Carpentry. Include finite starting caches, inherited sources, resource refunds, interruption, logout, pause and reload. Reduce gains or adjust resource/work costs if the overall result is faster than the agreed baseline.

## Acceptance boundary

No live gathering loop, harvesting balance, full-world pause or time-to-mastery claim is made. The initial analysis changed no game code; the separately recorded D030 follow-up changes only chopping timings. The immediate goal is a complete measured beginner loop, not a quota system or a long artificial wait before the player can help.
