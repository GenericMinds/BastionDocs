# Server starter-template cleanup verification

November 29, 2026. Server baseline `4c03280e5082780b6db2bec3a1f65dcfa29335d1` plus this cleanup. Applies D010; no gameplay policy, serialized entity definition, engine code or client code changed.

## Removed and retained

Ordinary accounts are constructed as SurvivorMobile and return from the Survivor branch before the old stock-player grants. Removed that unreachable branch and its exclusive allocation/skill-validation/profession-gear helpers: approximately 1,024 net lines from CharacterCreation.cs. Source searches found no surviving references to the removed helpers.

Kept staff stats, all trained skills, blessed/human state, staff robe and its four-item backpack kit. Kept starting-city packet metadata and pre-SA staff arrival fallbacks. ProfessionInfo and profession data remain live: legacy PlayerMobile deserialization uses VerifyProfession, and the retained staff fallback uses GetProfession. Shared item classes, saved Profession values, quests and SurvivorRags compatibility remain intact.

## Automated evidence

From BastionServer:

```powershell
dotnet build -c Release --nologo -v minimal
dotnet test -c Release --no-build --no-restore --nologo -v minimal
```

Release build passed with zero warnings/errors. **2,534 tests passed:** 1,109 engine and 1,425 content; none failed or skipped. The existing staff regression now runs both creation packet formats and checks all attributes/skills, access, race, protection, exact kit and Green Acres arrival in the configured test expansion. Existing tests cover ordinary forged allocations/professions, dagger-only inventory, TestCenter exclusion, arrival/account constraints and Survivor serialization.

## Isolated process restart evidence

Copied stopped M1-03 test-world Saves and Configuration into a new private `.local/m1-template-cleanup` runtime, with rebuilt Distribution binaries/Assemblies/Data. The current Distribution has no separate runtimes directory; its top-level native dependencies were sufficient for successful startup. Prior saves were not overwritten.

- Loaded 57 items and 6 mobiles at 14:32:30, without missing-type/load errors.
- Saved at 14:33:43 and waited for completed snapshot writing; clean shutdown at 14:33:56.
- Restarted the changed server and loaded the same 57 items and 6 mobiles at 14:34:06; clean shutdown at 14:34:33.

[Selected console evidence](../playtests/evidence/m1-template-cleanup/console-events.txt). Test server stopped afterwards. No new graphical playtest was needed for this behavior-preserving deletion; creation coverage is through actual server packet handlers in the tests. Existing-save process loading is separate evidence from unit tests, and does not establish every historical migration or the full survival loop.

Review disposition is recorded in the [cleanup spec](spec-m1-server-template-cleanup.md).

## Final review patches

Removed the now-orphaned TestCenter bank-fill tree (482 lines), while preserving its live configuration, speech and help handlers. Expanded staff coverage to 12 cases spanning both packet forms, Counselor/GameMaster and default/valid/invalid profession IDs. Final build passed with zero warnings/errors; **2,544 tests passed** (1,109 engine, 1,435 content). No tests failed or skipped.

Final binaries loaded the existing 57-item/6-mobile world at 14:41:01 using the copied BastionAssets data folder. A temporary isolated configuration mistakenly represented dataDirectories as a scalar; startup rejected it before loading the world. Correcting it to the required array resolved startup. No source change or save migration was involved.

One pre-existing consideration is deferred: removing ordinary creation's dependence on profession parsing needs separate treatment of event arguments and retained staff/legacy behavior. No current defect was introduced by keeping the existing normalization.

The final client subsequently connected as existing Survivor Alden and rendered the world from the copied asset folder; see [asset verification](../planning-artifacts/bastion-assets-plan.md). That check covers existing-character login after cleanup, not a fresh graphical creation run.

Final runtime saved successfully at 14:42:52 and shut down cleanly; [final console events](../playtests/evidence/m1-template-cleanup/final-console-events.txt). Client and server processes are stopped. Local server commit: `58bdbc8ac`.
