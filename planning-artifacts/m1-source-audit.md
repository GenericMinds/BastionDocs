# M1 source audit and implementation boundaries

November 29, 2026. Status: source inspection completed for the entry points below; implementation and gameplay tests not run. This is an initial integration audit, not an exhaustive inventory of every inherited timer, grant, or startup hook.

Baseline: server `bf2b19d2009e6940c3fff5f9fb45ce3457b018da`, client `2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef`. [Runtime evidence](../operations/foundation-runtime.md) establishes stock compatibility only. Paths below are relative to their named repository; line anchors refer to these commits. No source code was changed during this audit.

## Findings that determine the first implementation

### Character creation must change on both sides

| Source | Observed behavior | Bastion implication |
| --- | --- | --- |
| Server `Projects/UOContent/Network/Packets/IncomingAccountPackets.cs`, CreateCharacter, lines 78–201 | Registers creation packets 0x00 and 0xF8, validates a city index, then dispatches CharacterCreatedEvent. | Preserve packet/account validation; exercise both accepted creation forms. A client screen change cannot enforce the rules. |
| Server `Projects/UOContent/Engines/Character Creation/CharacterCreation.cs`, AddBackpack / OnCharacterCreated, lines 163–292 | Adds book, 1,000 gold, dagger, candle; young players receive a bank ticket; profession/skill equipment and optional TestCenter bank supplies follow. Staff take a separate boosted path. | Replace ordinary-player grants explicitly, including bank contents, young status, and test-center access. Keep staff tests distinguishable. Retain the container infrastructure without treating it as a starter kit. |
| Same file, SetStats / ValidateSkills / SetSkills, lines 402–499 | Stock allocations total 80/90 stats, with invalid allocations falling back to 10/10/10; skill allocations total 100/120 and invoke AddSkillItems. | Neither stock allocation nor its fallback defines Bastion's baseline. Set explicit server-owned functional attributes and zero earned advancement; zero all trained skills without calling stock skill grants. |
| Same file, GetStartLocation, lines 307–399 | Submitted city and profession/era routes determine arrival. | Replace ordinary arrival with one validated configured location; do not trust client city/profession to choose geography. |
| Server `Projects/UOContent/Mobiles/PlayerMobile.cs`, RacialSkillBonus, line 261; `Projects/Server/Skills.cs`, Value, line 230 | ML-era humans have a hidden effective skill floor of 20, distinct from trained Base. NonRacialValue also incorporates attribute contributions. | Zero Base alone is insufficient evidence of an untrained start. Override the content-level racial bonus for Survivors and audit effective-value presentation/action formulas. Do not secretly rely on trained-equivalent bonuses to make beginners viable. |
| Server PlayerMobile.cs, MaxWeight line 232 and HitsMax line 541; engine Mobile.cs, StamMax line 2114 | Strength affects health/carrying; stamina follows Dexterity. | Functional attributes are necessary under retained formulas. D005 chooses base functionality plus separately displayed earned advancement; exact values still need tuning. |
| Client `src/ClassicUO.Client/Game/UI/Gumps/CharCreation/CharCreationGump.cs`, SetCharacter / SetProfession / SetStep | Flow is appearance → profession → optional allocations → city. Selected profession supplies attributes and skills. | Replace with appearance/name → Survivor summary/confirmation. Keep UI truthful about zero training and fixed arrival. |
| Client `src/ClassicUO.Client/Network/OutgoingPackets.cs`, Send_CreateCharacter, line 334; LoginScene.cs, CreateCharacter, line 473 | Serializes profession, stats, top selected skills, and city using existing wire formats. | Retain compatible packet shape; submitted allocation fields confer no authority. Test the actual packet, not only the screen. |

Appearance-only clothing, exact base attributes, and final race presentation remain open. The original single-dagger rule is unchanged. Do not infer these choices from the temporary human stock templates used in M0.

### Success checks and learning need distinct paths

Server `Projects/UOContent/Skills/SkillCheck.cs` owns the standard skill-check delegates (Initialize, line 32). CheckSkill (line 114) rolls success, then considers gains. Skills below 10 call Gain without the normal private AllowGain/anti-macro check, though the region gate still applies. LegacyGain can award stats independently of a successful skill gain; the Pub45 route awards stats inside Gain. GainStat uses Core.Now for cooldowns. Setting Skills.Cap to zero returns failure from CheckSkill and would break actions, so it is not a suitable way to disable inherited advancement.

`Skills/AntiMacroSystem.cs` creates settings with Enabled=false, tracks selected targets/locations in memory, expires them by Core.Now, and schedules logout cleanup. Its WorldSave handler cleans the table rather than serializing learning history. Enabling it does not establish Bastion's permanent outcome deduplication or meaningful-work policy. These are differences from Bastion requirements, not claims of upstream defects.

Other inspected mutation routes bypass the main gain check: `Mobiles/BaseCreature.cs` teaching sets BaseFixedPoint (line 4832); `Items/Special/Special Scrolls/ScrollofTranscendence.cs` adds directly to Base (line 128); TestCenter assigns skills directly. Creation is another direct route. This list is a starting inventory, not proof all routes have been found.

Recommended integration: keep ordinary action results functional; route player advancement through a content-level eligibility service with a persisted outcome identity, actor, discipline, reason, and applied result. Meaningful failures require evidence of a legitimate attempt and its world context, not an award for every failed button press. D006 approves useful outcomes and meaningful failures as the prototype direction; rates, caps, challenge rules, and repetition scope are still open. Apply skill and stat learning together under that policy; do not accidentally change NPC training rules.

### Session hooks exist; empty-world pause does not

| Source | Observation | Required treatment |
| --- | --- | --- |
| Engine `Projects/Server/Main.cs`, main loop, lines 981–1007 | Updates UTC/ticks, processes entity deltas, Timer.Slice, networking, and loop continuations without an eligible-human condition. | Do not freeze Core.Now or the whole loop. Login, save, network timeout, and administration must continue. |
| Engine `Projects/Server/Mobiles/Mobile.cs`, NetState setter, lines 1265–1324 | Connected fires before restoration from Map.Internal; Disconnected precedes delayed logout. | Count established in-world sessions, not sockets or delayed Logout. Reconcile after world entry; test event ordering and duplicate notifications. |
| Content `Network/Packets/IncomingAccountPackets.cs`, line 347; `Mobiles/PlayerMobile.cs`, lines 944–946 and 1552–1613 | PlayerLoginEvent is invoked after entry packets; connected/disconnected hooks already maintain individual session time. | Reuse lifecycle hooks and an idempotent eligible-player set. Individual GameTime is not the shared world clock. |
| Content `Misc/FoodDecay.cs`, lines 7–31 | A repeating five-minute timer decrements hunger/thirst only for NetState mobiles. | Not shared player/NPC survival and not preserved partial active-time scheduling. Replace or exclude when custom needs enter the slice. |
| Content `Mobiles/AI/BaseAI/AITimer.cs` | AI scheduling uses Core.TickCount. | Each enabled creature requires explicit pause behavior, including movement/combat; a new custom clock alone cannot stop inherited AI. |
| Content `Engines/Harvest/Core/HarvestBank.cs`, CheckRespawn / Consume | Resource refill is checked lazily against Core.Now. | Stopping timers alone cannot prevent resource catch-up. Convert enabled resources to active-time deadlines or exclude them. |
| Content `Items/Misc/Corpses/Corpse.cs`, line 122 | Decay timer uses DeserializeTimer; runtime decay still uses ordinary timers. | Anchored restore helps preserve downtime remainder, but it does not pause an empty running world. Audit decay and loot deadlines together. |
| Content `World Saves/AutoSave.cs` | Saves use real-time scheduling and configuration. | Keep operating while gameplay is paused. |

D007 selects connected, in-world ordinary players, including AFK, as eligible. Staff-only sessions and character-selection screens do not advance gameplay. NPCs do not count. Disconnect should stop that player's eligibility immediately; a lingering logout body does not keep time moving. Ghost/dead ordinary players are proposed to count while connected in-world, but that edge case has not separately been selected by the owner.

Recommended first implementation: a persisted accumulated-active-time clock and participant scheduler in UOContent, updated on the game loop. Store operation deadlines in active-time units and stable operation identities. Reconcile presence at transitions; account for elapsed time up to the transition before changing eligibility. Restore with zero eligible sessions, no downtime catch-up, and no duplicated completion. Keep wall-clock administrative jobs separate. Validate save-boundary accounting and crash recovery; a connection event alone is not the final eligibility boundary.

The content layer has `GenericPersistence` and generated entity serialization to build on. `Projects/Server/Serialization/GenericPersistence.cs` integrates payloads into world save/snapshot/load. Prefer that lifecycle over an unrelated JSON save. Follow server serialization guidance and keep live game-state access on the game loop. Do not serialize timer execution tokens.

### Stock content must be controlled on fresh and saved worlds

| Source / family | Verified issue for Bastion | First boundary |
| --- | --- | --- |
| `Engines/ML Quests/MLQuestSystem.cs`, Configure/Initialize, lines 144–174 | ML enable defaults to Core.ML; enabled initialization calls Generate for quests not deserialized. | Explicitly disable stock quest generation for the custom baseline and inspect existing instances separately. This source path does not prove the M0 world generated every quest. |
| `Regions/GuardedRegion.cs`, AllowHousing, line 151 | Housing is forbidden even when GuardsDisabled is true. | Use deliberate custom region rules; disabling guards alone is insufficient. |
| Server map/region loaders and Distribution/Data definitions | Terrain/map registration and region behavior are separate inputs. | Keep server/client dimensions consistent and preserve internal/reserved infrastructure. Original geography needs its own asset proof. |
| Creation, trainers, scrolls, TestCenter | Stock gear, currency, and advancement can enter through multiple routes. | Explicit allowlist for the first accessible content, plus server-side enforcement. |
| Hiding.cs OnUse; Stealth.cs HidingRequirement / OnUse | Hiding has combat/LOS and house rules; Stealth requires trained Hiding 30 under ML, 50 under SE, otherwise 80, and checks Base. | A zero-trained beginner route cannot be obtained merely by lowering a later success roll. Define readable detection/cover and test it at the actual start; no temporary skill grants. |

Not yet exhaustively audited: vendors/restocking, all loot and reward generators, travel/teleporters, spell entry points, combat/regeneration, house maintenance, spawn systems, every expiry deadline, all direct stat/skill writes, and every startup initializer. They remain explicit W05/K06/P04 work. A fresh blank save is useful as a fixture but cannot substitute for saved-world exclusion/migration evidence.

## Implementation recommendation and limits

Begin with the active-time/persistence foundation, followed by server-enforced Survivor creation and matching client UI. Then integrate one bounded useful-work scenario with real supplies and persisted learning. Details and tests are in the [M1 implementation plan](m1-implementation-plan.md).

The inspected seams support starting in UOContent and the client. No engine edit is authorized or made by this plan. If complete pause coverage requires changes under Projects/Server, first produce a concrete scoped proposal under the server repository's explicit-request rule. Do not claim an isolated clock test proves a paused world.

K01's initial integration audit is complete. K06's full enabled-system timer inventory, P04's comprehensive gain-route enforcement, W05's isolation, and all implementation/acceptance tasks remain unfinished.

## D010 cleanup follow-up after Survivor replacement

The owner now requires removal of orphaned inherited code alongside replacement work; see the [cleanup standard](../specs/stock-content.md#cleanup-sequence). M1-03 removes the client profession/trade/city screens and their exclusive profession loader, retaining shared cosmetic data and required city metadata.

Next server cleanup candidate: `Projects/UOContent/Engines/Character Creation/CharacterCreation.cs` still contains the ordinary-player stock-grant branch after the new Survivor early return. The factory now creates SurvivorMobile for ordinary accounts, so that branch appears unreachable. Audit its private grant/stat/skill helpers and profession data consumers, remove the orphaned subset, and verify staff creation plus existing-save loading. This follow-up is not a claim that all profession data or stock item types are unused; M1-03 changes no server code.
