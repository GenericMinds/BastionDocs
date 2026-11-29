"""Reproduce the source-derived pacing estimate; this is not a gameplay benchmark.
Run from any directory with Python 3: python carpentry_pacing.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SERVER = ROOT / 'BastionServer'
# Assumptions: EJ/Trammel, raw stats 20/20/20, no modifiers, full regular banks,
# immediate retarget, no travel, no competing harvesters, nominal 10-log yield.
info = next(x for x in json.loads((SERVER / 'Distribution/Data/skills.json').read_text()) if x['Name'] == 'Lumberjacking')
scale = info['StrScale'] / 100
assert scale == .002
harvest = (SERVER / 'Projects/UOContent/Engines/Harvest/Lumberjacking.cs').read_text()
assert 'HarvestThroughput = 0.375;' in harvest
for expected in ('ConsumedPerHarvest = 10,', 'EffectDelay = TimeSpan.FromSeconds(1.6 / HarvestThroughput)', 'EffectSoundDelay = TimeSpan.FromSeconds(0.9 / HarvestThroughput)', 'EffectCounts = Core.AOS ? new[] { 1 }'):
    assert expected in harvest, 'Source changed; re-audit harvesting assumptions'


def reference(skill):
    chance = .6 + skill * .02
    if skill >= 20:
        return 0., 0.
    g0 = max(.01, min(1., ((1 - skill / 700) + (1 - skill / 100)) / 4))
    g1 = max(.01, min(1., ((1 - skill / 700) + (1 - skill / 100)) / 4 + (1 - chance) / 4))
    invocation = 1 if skill < 10 else chance * g1 + (1 - chance) * g0
    return invocation * (.25 if skill <= 10 else .1), invocation * .0125


def row(name, seconds, yield_count, success, carpentry=0):
    wood_seconds = seconds / (success * yield_count)
    stock_skill, stock_dex = reference(carpentry)
    build_skill, build_dex = stock_skill * .5, stock_dex * .1
    repair_success = min(1, .6 + carpentry * .02)
    factor = repair_success + (1 - repair_success) * .5
    build_seconds = 10 * wood_seconds + 10
    repair_seconds = wood_seconds + 5
    return dict(profile=name, carpentry=carpentry, logs_per_minute=60 / wood_seconds,
                seconds_per_pile=build_seconds, build_skill_per_hour=build_skill * 3600 / build_seconds,
                build_dex_per_hour=build_dex * 3600 / build_seconds,
                repair_skill_per_hour=build_skill * factor * 3600 / repair_seconds)

rows=[]
for lumber in (0,20,50):
    effective = lumber + 20 * scale * (100 - lumber)
    rows.append(row(f'inherited-lumber-{lumber}', .9, 10, effective/100))
rows.append(row('approved-one-minute-first-ten-wood', .9 / .375, 10, .04))
for carpentry in (0,10,10.1,19.9,20):
    rows.append(row('proposed-10s-one-log-60pct', 10, 1, .6, carpentry))
print(json.dumps({'kind':'analytical stationary-rate estimates, not measured playtime',
                  'limits':'No travel/tools/depletion/input latency; fixed skill and stats per row; repairs assume endless genuine needs, which do not exist in the current world; initial human yield bonus omitted.',
                  'rows':rows},indent=2))
