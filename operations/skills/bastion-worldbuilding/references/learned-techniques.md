# Techniques learned from Bastion's starting world

Verified November 29, 2026 against the local UO 7.0.118.46 baseline, ModernUO fork and TazUO 3.24.3.0 client. These are concrete examples, not promises about other asset packs or future versions. Recheck changed code and art. All project paths are workspace-relative.

## Source of truth and reusable tools

| Path | What to reuse |
| --- | --- |
| `BastionAssets/sources/starting-world.json` | Original layout, fixed site/interaction coordinates, tile IDs, authored chapel placements and roles |
| `BastionAssets/tools/build_starting_world.py` | Seeded generation, metadata checks, route validation, MUL packing and manifest generation |
| `BastionAssets/tools/test_starting_world.py` | Decoded geometry and independent baseline collision checks; metadata tests clearly skip if local baseline is absent |
| `BastionAssets/tools/prepare_starting_world.ps1` | Fresh isolated asset/server profile; rejects an existing destination |
| `BastionServer/Projects/UOContent/Bastion/World/StartingWorldSystem.cs` | Arrival, map validator, seed-once registry, real resources and resident positions |
| `BastionServer/Projects/UOContent/Bastion/World/StartingWorldPeople.cs` | Living residents, directions and bounded threats |
| `BastionClient/src/ClassicUO.Client/Client.cs` | Custom map dimensions assigned before `UOFileManager.Load` |

Keep the workflow in these maintained tools. Current generated hashes come from the manifest and validator, not from copying a historical verification report. Existing gameplay numbers and fixtures can change independently; inspect their current implementation before describing an interaction.

## What went wrong, and what established the fix

| Symptom or assumption | What we learned | Check to repeat |
| --- | --- | --- |
| Grass inside a stone chapel | Wall placement does not change underlying terrain; the first generator left grass/path inside an unfurnished rectangle | Define an explicit floor region and inspect it in-client |
| Buildings technically reachable but visually empty | Connectivity says nothing about identity, shelter or scarcity | Add purposeful fixtures and evidence of habitation/damage; judge a normal player view |
| Mobiles/UI visible over black terrain | Client loaded the small map before assigning custom dimensions; it indexed beyond the available blocks | Ensure dimensions are set before asset loading; a settings file alone is insufficient |
| Correct primary map files but wrong/black terrain | Client feature flags can select X variants and fall back to stock map0x | Supply identical primary/X terrain, index and static files; exclude conflicting overrides in the derived pack |
| A tile named altar seemed suitable | Inspected stock altar IDs were bloody ritual-floor pieces | Inspect the actual art; tile names are search clues, not visual specifications |
| Every static treated as an obstacle | Passable benches/bedding made preserved resident coordinates appear blocked | Exempt only explicitly metadata-verified passable decor; leave unknown tiles conservative |
| NPCs all standing | Client already recognizes certain seat graphics at the living mobile's tile | Use supported seats and verify interaction and reconnect, without animation timers |

## Map and collision details

The current starting facet is Trammel, 256×256, with arrival `(48,64,0)`. This is a prototype contract, not a general map-size limit. Changing its dimensions or sites also affects server validation, client settings, routes and persistence assumptions.

The generator packs 8×8 blocks in X-major block order. A land block is a 4-byte header plus 64 three-byte records (`ushort tile ID`, `signed byte Z`), totaling 196 bytes. The static index uses 12-byte entries (`offset`, `length`, `extra`); static records are 7 bytes (`ushort tile ID`, local X, local Y, signed Z, ushort hue). Empty static blocks use offset −1 and length 0. The implementation decodes the output to verify spans, tile records and block coordinates.

For map slot 1, the matching files are:

```text
map1.mul       map1x.mul
staidx1.mul    staidx1x.mul
statics1.mul   statics1x.mul
```

`map1LegacyMUL.uop`, `map1xLegacyMUL.uop`, and the map1/static1 diff files can override these. The preparation tool excludes those conflicts from its independent derived copy. Never strip them from the imported baseline or another running installation.

`tiledata.mul` describes collision separately from art. Relevant masks used by this profile: impassable 0x40, wet 0x80, surface 0x200. Height matters as well. Do not infer collision from whether an image looks flat, and do not whitelist raised surfaces as flat walkable decorations. The current conservative model verifies only selected dry, nonsurface decor as passable; more complex elevations need a richer model and actual movement checks.

The current parser expects modern 64-bit tile flags. Use its inspected layout rather than copying offsets from an older UO format. Check both the outward and alternate return corridor independently; a global flood fill can succeed even when the advertised return route is obstructed.

## Visually inspected starting-chapel palette

Land IDs and static/item IDs are separate namespaces. Numbers below refer to the local baseline.

| Role | IDs | Evidence/placement consideration |
| --- | --- | --- |
| Stone interior | Land 0x201–0x204 | Varied flagstone; dry/passable at Z0; explicit floor overrides grass and dirt path |
| Living seats / pews | Static 0xB2C,0xB2D | Wooden backed benches; supported client seats; baseline height 1, no impassable/surface flags |
| Makeshift bedding | Static 0xA55,0xA56 | Unrolled worn bedding; scenery only, no sleeping or needs behavior |
| Broken furniture | Static 0xC10,0xC19 | Fallen broken chairs; physical obstacles |
| Fallen timber | Static 0xC2D,0xC2E | Different debris images/flags; do not assume identical collision |
| Sparse candles | Static 0xB1A,0xA26 | Lit/unlit variants; inspect actual client lighting, not only sprite appearance |
| Weeds | Static 0xCC7 | Small vegetation suitable at cracked edges; passability verified locally |
| Plain altar substitute | Static 0x1205,0x1206,0x1204 | Three-piece stone table along X at offsets 0,1,2; candle at table Z+6 |

The stone-table assembly is established in `BastionServer/Projects/UOContent/Items/Addons/LargeStoneTableSouthAddon.cs`. Don't scatter multipart graphics independently: verify offsets and draw order. Avoid 0x120E–0x1216 for this chapel's altar: their inspected bloody ritual imagery conveyed the wrong place.

Art-inspection method: locate IDs through `tiledata.mul` and existing item/addon definitions, decode or preview their actual art, assemble multipart candidates, then inspect the final game view. The baseline art container is `artLegacyMUL.uop`; the client's maintained readers are `BastionClient/src/ClassicUO.IO/UOFileUop.cs` and `BastionClient/src/ClassicUO.Assets/ArtLoader.cs`. For static art, the archive resource index is the static ID+0x4000. Reuse those readers or a verified asset viewer rather than guessing compressed-file layout. Past scratch contact-sheet scripts under `.local/` are optional local diagnostics, not required installed dependencies.

## Living NPC seating and its limits

Inspect `Mobile.TryGetSittingInfo` in `BastionClient/src/ClassicUO.Client/Game/GameObjects/Mobile.cs`, rendering in `Game/GameObjects/Views/MobileView.cs`, and `Game/Data/ChairTable.cs`.

The pinned client detects compatible furniture at a stationary human mobile's tile, with mobile/seat Z difference at most 1, provided the mobile is not mounted/flying. It recognizes items, statics and multis. A bench at `(49,60,0)` and another at `(51,68,0)` seated the existing chapel residents without changing their positions, serializers, identities or dialogue. The lookout remained standing.

The deployed `Data/Client/chair.txt` can take precedence over defaults in source. Confirm it contains the seat IDs when code inspection and visuals disagree. A source-text test alone does not prove facing, clothing, layering or deployed seating. Double-click each resident and reconnect in the actual client.

No persistent living prone/sleep state was established in the inspected human animation set. It has fidgets, bow/salute and death animations; do not loop a death animation or substitute a corpse and call that a sleeping survivor. A future living prone feature needs its own evidence for interaction, clothing, reconnect and state behavior. This limitation is not a claim that UO can never support such poses.

## Build, refresh and prove the result

Resolve an installed Python executable; don't depend on the Windows Store `python` alias. If uv is installed but absent from the inherited shell PATH, the already-verified recovery is to refresh PATH in the same invocation:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
uv --version
```

From the workspace, use the installed Python to run `BastionAssets/tools/build_starting_world.py`, then `BastionAssets/tools/test_starting_world.py`. Generate before server `StartingWorldTests`, which reads the generated ignored pack. If only map hashes changed, the existing targeted file-contract tests are relevant; don't claim the whole server suite was rerun. Inspect the tests' skip counts when local baseline files are missing.

Use `BastionDocs/operations/starting-world.md` for exact fresh-profile and existing-save procedures. Existing scenery updates require matching map pack and content assembly while clients/server are stopped. Back up the targeted profile, check new furnishing cells against saved occupants/player constructs, retain saves and never reseed. The current profile uses separate TCP 2598 and UDP 12598; verify availability instead of taking over another session. Those are example ports, not global reservations.

Capture a useful client viewport: the original 600×480 view inside a large window hid much of the result. A larger isolated test-character viewport made the chapel composition inspectable. Don't modify another player's profile merely for screenshots. Mouse input can silently hit another window if foreground activation fails; confirm the target window and resulting UI response before treating a click as evidence.

Record separately: generated bytes/hashes, route checks, code build, real movement/interactions, reconnect, full save/restart and end-to-end gameplay. Show ordinary-player evidence where relevant. Chapel screenshots are maintained in `BastionDocs/playtests/evidence/rundown-chapel/`; their report is `BastionDocs/implementation-artifacts/rundown-chapel-verification.md`.
