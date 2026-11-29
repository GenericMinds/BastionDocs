---
name: bastion-worldbuilding
description: Build and dress playable Bastion world areas using the ModernUO server, TazUO client, and authored UO map assets. Use for terrain, ruined buildings, furnishings, NPC staging, route layout, map compatibility, or in-client world verification; not for unrelated progression or combat-system changes.
---

# Bastion worldbuilding

Create a place that reads correctly in the game and supports its intended activities. A connected map is only a blockout; it is not evidence of a convincing environment.

## Locate the project and its decisions

Use the active Bastion workspace containing `BastionDocs`, `BastionAssets`, `BastionServer`, and `BastionClient` (original workspace: `C:/Gaming/Bastion`). Paths below are relative to that workspace, not this skill's installation folder. Read workspace/scoped instructions and `BastionDocs/BASTION_CODEX_HANDOFF.md`, then current world/opening decisions and the area's spec. Preserve the distinction between confirmed decisions, proposals and verified behavior.

This skill supplements the active implementation workflow; it does not restart BMAD, add approval gates or grant permission to change unrelated systems. Continue within the user's existing authorization.

The maintained source of this skill lives at `BastionDocs/operations/skills/bastion-worldbuilding`. Its installed copy belongs under `$CODEX_HOME/skills` (or `~/.codex/skills`). Update the maintained source first and refresh the installed copy together with its references.

## Start from the actual map

Read `BastionAssets/sources/starting-world.json` and `BastionAssets/tools/build_starting_world.py` before changing the starting area. Inspect an actual client screenshot and current generated manifest. Read [the learned techniques](references/learned-techniques.md) for art selection, map formats, seating and failure diagnosis.

Identify arrival, doors, primary/return paths, usable objects, residents, hostile home areas and any saved occupants. Preserve these contracts unless changing them is part of the request. Sources and generated map files do not replace persistent server entities.

## Author a place, then check its play space

Work in three passes, sized to the request:

1. **Structure:** terrain, explicit interior floors, enclosing walls, thresholds, entrances and readable routes. A wall perimeter does not supply a floor or roof automatically.
2. **Identity:** choose furnishings and composition that explain the place. Inspect candidate baseline art and metadata before assigning it a role. For the starting chapel, the owner chose failing shelter for desperate survivors: broken seating, a neglected altar, ragged bedding, sparse light and encroaching vegetation. This is the chapel's direction, not a rule for every future building.
3. **Use:** keep movement and interaction approaches clear; distinguish scenery from usable resources; stage inhabitants using verified living poses. Do not imply that decorative containers contain supplies or that a static bedroll implements sleep.

Record authored placements and their roles in source data. Reuse the deterministic generator rather than hand-patching only an ignored runtime pack. Keep imported art in ignored `vendor/`; baseline IDs are references, not redistribution rights.

## Keep the map contract intact

Regenerate matching primary and X files, inspect the manifest, and update the server's pinned checksums together. Keep client and server facet dimensions consistent. The client must assign custom dimensions **before** asset loading. Remove conflicting map-slot UOP/diff overrides only from derived packs. Specific file names and prior failure causes are in the reference.

Run independent route, doorway and interaction checks, not only one flood fill. For passable scenery, verify actual tile flags and height; don't declare an obstacle harmless just to make connectivity pass. Also check neighboring approach cells for usable objects and live NPCs.

For fresh isolated profiles or an existing save, follow the applicable section of `BastionDocs/operations/starting-world.md`. Keep map files and matching content assembly paired, and preserve the existing saved population. A scenery update must not reseed finite supplies or resurrect dead residents.

## Verify what the player sees

Use the existing generator/tests and build only the touched code projects. Then inspect the real client with matching assets: flooring, furniture alignment, layering, lighting, seated poses, ordinary movement and interaction. For NPC staging, reconnect and confirm the pose persists and dialogue remains available. Check save/restart separately when population or persistence changes.

Save evidence in `BastionDocs/playtests/evidence/` and record results in `BastionDocs/implementation-artifacts/`. Separate generation, build, automated tests, observed client behavior and full gameplay acceptance. If a visual check cannot run, report it as unverified; a contact sheet or concept image is not a client screenshot.

Useful examples already verified:

- `BastionDocs/implementation-artifacts/mvp-starting-world-verification.md` — map-loading failures, matching assets and persistent population.
- `BastionDocs/implementation-artifacts/rundown-chapel-verification.md` — art selection, living seated residents, dialogue and reconnect screenshots.

When finished, summarize the visible change, verification, remaining limitations and where the user can see it. Do not equate a build passing with a finished or enjoyable world.
