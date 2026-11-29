# Isolated starting-world profile

November 29, 2026. Implemented prototype under the approved [starting-world spec](../implementation-artifacts/spec-mvp-starting-world.md). Names are descriptive; population and encounter values are disposable tuning. See [verification](../implementation-artifacts/mvp-starting-world-verification.md) for the distinction between automated checks, runtime persistence and unrun client playtests.

## Prepare and activate

Build BastionServer and BastionClient in Release first. The client must include the custom-map initialization-order correction (map dimensions assigned before asset loading); older binaries show black terrain even with the correct settings. From the Bastion workspace, run:

```powershell
dotnet build BastionServer/ModernUO.slnx -c Release
dotnet build BastionClient/ClassicUO.sln -c Release
powershell -NoProfile -ExecutionPolicy Bypass -File BastionAssets/tools/prepare_starting_world.ps1 -Python <python-executable> -Destination <new-isolated-directory> -Port 2598
```

Preparation requires Python 3 and the existing ignored `BastionAssets/vendor/uo-client` baseline. `-Baseline` selects another local copy. Destination must not already exist. The script checks the listening port, independently copies assets, creates a fresh runtime without saves/accounts, replaces only map slot 1 with the authored 256×256 map, removes its UOP/diff alternatives and stock Trammel regions, and writes matching client dimensions. It does not launch anything or touch the original installation or progression runtime. No stock town-generation command is involved.

Start `Server/ModernUO.exe` with `Server` as the working directory. For the existing tested rules select Endless Journey and include Trammel. Complete the fresh owner-account prompt if desired. At the **server console**, explicitly run:

```text
bastion-world-seed
bastion-world-status
save
```

Console commands marshal to the game loop. Console access is administrative authority; this entry point permits bootstrap before any character can enter. In-game alternatives are Owner-only `[BastionWorldSeed` and `[BastionWorldEnter`. Ordinary new characters cannot enter the enabled world before it is seeded. A second seed always refuses, including after deletion, consumption or enemy death. There is no reset command.

Launch a separate BastionClient with its `-settings` argument pointing to the generated `client-settings.json`. It contains no saved username/password. Its map layout is `7168,4096;256,256;2304,1600;2560,2048;1448,1448;1280,4096`. Do not use regular client settings with this server. The preparation profile pins baseline client data 7.0.118.46 and uses a separate UDP ping port 12598 (`-PingPort`), alongside TCP 2598. Other map slots retain baseline dimensions/assets. Keep ping enabled: the current inherited engine throws on shutdown when its ping listener was disabled; this scope does not change engine code.

At startup the content checks map dimensions, exact MUL checksums, absence of map-1 UOP/diffs, repair integration and an occupiable arrival tile. A mismatch throws rather than falling back to New Haven. Validated assets are cached for arrival checks; the actual arrival surface is checked again for each new character. Disabled profiles retain the previous disposable creation behavior.

The generator emits both primary and X MUL variants with identical hashes. TazUO can select X maps through the character-list feature flags; omitting them can silently use the stock map0x fallback. Preparation removes the baseline map1x UOP and replaces all three X MUL files, while the server validator checks their matching content too.

For asset and route regression checks run `python BastionAssets/tools/build_starting_world.py` and `python BastionAssets/tools/test_starting_world.py`. Generate before running the server's StartingWorldTests: its file-contract test reads the ignored generated six-file pack and checks corruption/override rejection.

## Places and supplies

| Location | Coordinates (Trammel, Z=0) | Contents |
| --- | --- | --- |
| Chapel | 48,64 | Arrival; two residents; damaged repair crate at 43,57; separate usable shared storage at 45,57 |
| Woodland salvage | 82,72 | Broken-cart-labelled crate containing 30 existing SalvagedWood |
| Forest verge | 122,64 | Frightened peasant lookout, broken wall/rocks, directions and route choice |
| Farm | 160,100 | Eight edible bread loaves at 160,98; two water pitchers, five measures each, at 162,98 |
| Southern hollow route | 96,152 | Split-rock landmark and alternate approach to the chapel |
| Optional village | 186,48 | Burned ruin/fire art; one scavenger and the lesser commander |

Food delivery is ordinary inventory transfer into shared storage; there is no hand-in, quest token, reward or duplicated provision. Double-click residents/signs for directions. Double-click bread to eat; use the stock pitcher interaction and target yourself to drink. These are finite usable objects, not a completed hunger/thirst survival system. Open camp storage works before repairing the separate supply crate. Use the existing dagger/salvage repair interaction; this implementation does not change learning rates or progression.

Scavengers use imp body/sound with new mundane melee behavior, no stock Imp loot/magic/taming/resource yields. Their prototype home radius is nine tiles, perception five tiles, active/passive movement cadence 0.6/1.0 seconds. They target ordinary player characters and camp residents, never other starting-world threats or staff. Movement, acquisition, attacks and natural regeneration require an eligible ordinary session. These bounded enemies do not establish a general concealment or pursuit system. No inhabitant receives an immortality flag and the region is a BaseRegion, not a guarded town.

All numeric settings below are under `bastion.startingWorld.` and are prototype inputs. Entity values persist once seeded; changing configuration is not a population migration.

| Setting | Default |
| --- | --- |
| `enabled` | false |
| `salvagedWood` | 30 |
| `bread` | 8 |
| `waterPitchers` | 2 |
| `scavengerHits` / `scavengerDamage` | 18 / 2 |
| `commanderHits` / `commanderDamage` | 45 / 5 |

`bastion.repairLearningEnabled=true` is required, using the concurrent repair implementation and its existing tuning. This does not grant combat progression or select final balance.

## Persistence and limits

Restore the whole isolated save together, including its `BastionStartingWorld` registry and entity files. The registry stores the once-seeded marker plus root object/mobile references; entity serializers own inventories, hit points, positions and repair state. Missing references remain missing. A partial bootstrap claims the seed before creating objects to prevent duplication; recover a failed isolated setup using a new destination, not by resetting the marker in an existing save.

The prototype has no ongoing resupply, essential-NPC designation, starvation policy, new death/respawn policy or corpse-recovery guarantee. Terrain is a simple authored blockout, with baseline artwork and sparse landmarks. Solo navigation, visual readability, combat balance, actual concealment, cooperative delivery and death/recovery still need ordinary-player playtests. This is not an independent redistributable asset pack.

The disabled New Haven creation path remains intentionally supported for existing test profiles; it is not orphaned. Existing item classes, baseline art, legacy maps and prior save types remain shared dependencies. No engine code or concurrent progression implementation was changed.
