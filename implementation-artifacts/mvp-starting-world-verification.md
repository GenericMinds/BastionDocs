# MVP starting world: verification evidence

November 29, 2026. Implementation of [approved spec](spec-mvp-starting-world.md); operational instructions are in [starting-world operations](../operations/starting-world.md). This records bounded technical evidence, not completed gameplay acceptance or adopted lore.

## Changed

- BastionAssets: original JSON layout, deterministic Python MUL generator and PowerShell isolated-profile preparation. Original baseline files remain in ignored vendor storage.
- BastionServer: new `Bastion/World` content/registry, explicit administrative bootstrap and entry commands, six residents/threats, directions, finite physical food/water/salvage, separate camp storage and existing repair integration. One enabled-world creation hook; starter inventory and progression code unchanged.
- Tests: `StartingWorldTests` covers authority/configuration/profile refusal, seed-once behavior, immutable reference snapshots, missing/deleted entities, finite supplies, physical food/container serialization, arrival blocking and empty-world/territory behavior.

## Automated evidence

| Check | Observed result |
| --- | --- |
| Python generation, repeated in process | Identical bytes; 256×256 map, 1,024 blocks, expected 196-byte land blocks and 12-byte static index entries |
| Encoded format validation | Every land record decodes to its source tile/Z; all static index spans and 7-byte records are valid, local offsets under eight |
| Navigation model | Conservative four-neighbor flood fill treats every static as blocked, excludes village territory and reaches all five required sites plus every required interaction coordinate; 45,184 reachable tiles |
| Baseline collision metadata | Grass/path dry and passable; boundary wet; stone wall blocks at height 22; oak tree blocks at height 20; rock/fire names and flags recorded in generated manifest |
| Release build | Passed, zero warnings/errors |
| Targeted starting-world tests | Nine passed after review fixes |
| Full server suite | Final root run: Server.Tests 1,109 and UOContent.Tests 1,489 passed; 2,598 total, zero failures/skips |
| Authored route regression tests | Five passed, including independently blocked outward/return routes and doorway/interactions |
| Client build/tests | Release passed (five existing incremental-build warnings, zero errors); 181 tests passed |

Generated map SHA-256:

```text
map1.mul     5f4338c7837e848ecf9c411cb309521798a999b790de2106d7b3e0172e7c92e8
staidx1.mul  094051cc4a58106ce9b750297b858d45b0de4554baeb7cc8a818950944da01cd
statics1.mul baeee61fee7ef064f93dc34160f541cd7b1df264b1a6226063eea189db6ecf83
```

Checksums are pinned in the server profile validator. The generated manifest records tile IDs, baseline metadata, coordinate contract and provenance. Connectivity is algorithmic evidence; it does not prove that an ordinary player recognizes the routes or sees correctly rendered art.

The generated `map1x.mul`, `staidx1x.mul` and `statics1x.mul` respectively have the same hashes as their primary files. Both variants are validated; the derived pack excludes both map1 UOP variants.

## Actual isolated runtime (before session restart)

Prepared `BastionAssets/local/starting-world-verified/`, with server under `Server/`, independent assets under `Assets/` and generated client settings at the profile root. Existing progression runtime/client processes and settings were not reused or stopped. TCP port 2598. No existing save/accounts copied; owner-account prompt declined for console-only verification.

1. **15:30:21–15:30:28 local:** ModernUO loaded all seven map definitions without failures, loaded zero items/zero mobiles, validated the authored map and listened on 127.0.0.1:2598.
2. **15:30:36:** explicit `bastion-world-seed` reported True. Status: seeded=True, 11 root items, six mobiles, repair serial `0x40000003`. Immediate second seed reported False. `save` completed snapshot writing.
3. **15:31:32:** orderly console shutdown.
4. **15:31:48:** separate process loaded the saved world: 24 total items and six mobiles (root objects plus inventories/equipment). Client data version explicitly pinned to 7.0.118.46.
5. **15:32:15:** restored status: seeded=True, 11 root references, six mobile references, same repair serial `0x40000003`. Another seed refused. This verifies real full-world reload and registry-to-entity reference restoration, beyond in-memory snapshot tests.

The first preparation attempt exposed Windows PowerShell 5 JSON array wrapping. The script was corrected and a new isolated destination was used; no save was rewritten to hide that failure. The first successful boot also attempted an already-used optional ping port; this listener failed without changing the existing listener. Disabling ping avoided that conflict but exposed an inherited `PingServer.Shutdown` null-listener exception after the saved world had been written. No engine code was changed; the final preparation script assigns a separate enabled UDP ping port 12598. It also pins the data version, copies native runtime dependencies when present, and confines generated recorder/backup/archive paths to the isolated runtime.

The parent attempted a separate client and created ordinary Rowan (`0x00000007`) at the chapel, `(48,64,0)` on Trammel, at 15:36:07. The first screenshot showed mobile/UI art but black terrain/statics. Inspection found TazUO's character-list feature flag selects X-map files, with a stock map0x fallback if the authored X variant is absent. Generator/preparation now supply matching X MUL files and startup validates all six hashes. The derived pack was refreshed with the client closed. At that checkpoint, post-fix client rendering had not yet been observed; see the resumed-session results below. Rowan and the initial population were saved at 15:38:53 and a subsequent restart loaded 26 items/seven mobiles; the world registry still reported its original 11/six references and repair identity.

## Resumed session: rendering, review and final runtime

Three independent review layers ran against the world/asset diff. Triage is in the [spec](spec-mvp-starting-world.md). Fixed resident offline regeneration, missing-registry protection, misleading farm warning, and gaps in active AI, production asset validation and route tests. The asset-file tests require generating `BastionAssets/build/starting-world` first. Current coordinates and generated hashes did not change.

The X-map correction alone did not resolve black terrain. A second client launch reproduced it. Tracing found `Client.Load()` loaded maps before `GameController.LoadContent()` assigned custom dimensions: the chapel block was indexed beyond the end of the small file. Moved the assignment immediately before `UOFileManager.Load` in `Client.cs` and removed the late assignment. **Post-fix rendering passed** with the rebuilt client: ordinary Survivor Mira reconnected, terrain/path/walls and residents appeared, right-click movement changed position, and double-clicking the hungry resident displayed the food-route directions. Evidence: [chapel render](../playtests/evidence/mvp-starting-world/chapel-render.png), [resident directions](../playtests/evidence/mvp-starting-world/chapel-directions.png). This is an intentionally sparse blockout, not finished environmental art or a complete expedition playtest.

At 15:43:24 the X-validating runtime loaded 26 items/seven mobiles and listened on TCP2598/UDP12598. Mira was created at the chapel at 15:46:03. An automatic save completed at 15:50:00. After the client was closed, the isolated server received CTRL+C and stopped. The final reviewed server assembly was copied into this same isolated profile while stopped. At 15:52:01 it loaded 28 items/eight mobiles; at 15:52:15 status again showed the original 11 roots, six population mobiles and repair `0x40000003`, and reseed returned False. An explicit save finished, then console shutdown at 15:52:23 exited successfully. All world test processes are stopped.

## Not run / remaining risks

| Check | Status |
| --- | --- |
| Client appearance and real navigation | Chapel rendering, short ordinary movement and resident directions passed after initialization-order fix; full-route navigation remains unrun |
| Fresh ordinary dagger-only food expedition and retreat on both routes | Not run; movement/encounter tuning is provisional |
| Shared player food delivery followed by actual runtime save/restart | Not run; physical transfer and entity serialization covered by tests, population reload covered separately |
| Live repair completion and reload in this geography | Not run; existing repair serializer/interaction reused without edits |
| Ordinary-player kill/depletion followed by actual runtime reload | Not run; missing references/depletion and reseed refusal covered by automated tests |
| Death, safe return, corpse access and lost-dagger recovery | Not run; separate death-policy dependency |
| Sustained hunger/thirst, essential inhabitants, depleted-world recovery | Not implemented by this scope; policies remain separate |
| All inherited game timers pause | Not claimed; this scope gates its new encounter movement/attacks/regeneration and reuses active repair time |

No new gameplay acceptance A01–A36 is marked passed from these technical checks. No lore, final numeric balance, safe-camp guarantee, resupply policy or production migration is inferred.
