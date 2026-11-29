# M1-03 Survivor UI verification

November 29, 2026. Client baseline `2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef` plus this story; unchanged tested server `4c03280e5082780b6db2bec3a1f65dcfa29335d1`. This verifies character creation, not progression or the survival loop.

## Implementation

Creation now has two pages: retained human appearance/name and Survivor confirmation. There are no profession, allocation, race, clothing-color or city controls. The preview has only human body undergarments and cosmetic hair/facial hair. Returning from confirmation preserves the same appearance control and draft. Errors use a separate message page and return to the originating page.

The shared production policy applies human race, base 20/20/20 and zero trained skill values. The confirmation distinguishes functional base attributes from zero earned advancement and describes one dagger with no other supplies. The outgoing writer retains negotiated 0x00/0xF8 layouts and sends distinct skill IDs with zero values. The real login path checks connection, free slot, advertised city metadata, current login step and attempt identity. Submission consumes the attempt before sending; Back and repeated callbacks cannot reopen it. The server remains authoritative.

Following owner decision D010, removed the orphaned profession, trade/allocation and city gumps, their owner stubs and GetCity helper, and ProfessionLoader/ProfessionInfo plus startup/disposal hooks. Source reference searches found no remaining references to those types/helpers. CharacterCreationValues is retained because the live RaceChangeGump shares its cosmetic tables; CityInfo parsing remains necessary for server metadata. No server source or persistence types changed.

## Automated checks

From BastionClient:

```powershell
dotnet build ClassicUO.sln -c Release --nologo -v minimal
dotnet test tests/ClassicUO.UnitTests/ClassicUO.UnitTests.csproj -c Release -p:Platform=x64 --no-build --no-restore --nologo -v minimal
```

Final build passed with **24 inherited warnings, zero errors**. Warnings include the existing net7 utility target, generated type conflicts and existing client warnings. Final suite: **172 passed, zero failed/skipped**, including 12 new cases covering production normalization, draft identity through Back/forward, no send from appearance, invalid prerequisites with recovery, advertised city/free-slot selection, repeat submission and existing name validation. These tests use a mobile data fixture without constructing graphics services; they are not screenshot or socket integration tests.

## Live evidence

Used a new isolated copy `.local/m1-03-survivor-ui` of the stopped M1-02 dagger-only runtime. Prior saves stayed untouched. Same official 7.0.118.46 assets, loopback endpoint and ordinary `survivorverify` account. Credentials remain outside repositories. Final client was restarted after removing the old loader/screens to verify asset startup and creation again.

| Check | Observed evidence |
| --- | --- |
| Male preview | [Final male appearance](../playtests/evidence/m1-03/appearance-male-final.png): human undergarments, no granted clothing, hair/facial-hair choices. |
| Female preview | [Final female appearance](../playtests/evidence/m1-03/appearance-female-final.png): human undergarments, no facial-hair control. Color swatches retain their selected hue when changing sex. |
| Invalid name | [Empty-name rejection](../playtests/evidence/m1-03/invalid-name.png) uses the existing validation; OK returns to appearance. |
| Cancel | Appearance Back returned to [character selection](../playtests/evidence/m1-03/cancel-selection.png), without creating a character. |
| Confirmation | [Final confirmation](../playtests/evidence/m1-03/confirmation-final.png) fits the existing login layout and shows the complete starting contract. |
| Back | [Final retained draft](../playtests/evidence/m1-03/back-final.png): Alden's name/body/hair retained; forward returns directly to confirmation. |
| Ordinary creation | Final client created **Alden**, serial `0x00000006`, at 14:15:17. Double-click Create produced one creation audit event. [Starting male state](../playtests/evidence/m1-03/created-male-final.png) shows 20/20/20, human undergarments, a single backpack dagger and zero gold. |
| Persistence | Earlier in this run, ordinary female **UI SurvUI Suivor**, serial `0x00000005`, was created at 14:12:13. Saved at 14:12:46, stopped at 14:12:47, restarted at 14:13:06; loaded 55 items/5 mobiles. [Reconnected female state](../playtests/evidence/m1-03/persisted-female.png) shows the same appearance, 20/20/20 and single backpack dagger without duplicate grants. The odd test name resulted from automation typing and was preserved exactly. |

[Selected console events](../playtests/evidence/m1-03/console-events.txt) record both ordinary creations and saves/restarts. Final runtime saved at 14:15:49 and stopped at 14:15:50; test client stopped afterwards. No test processes remain running.

## Limits

Missing-city/full-slot prerequisite cases and repeated transitions are automated policy tests, not manipulated live server sessions. A real connection-loss/reconnect test is recorded below; explicit server rejection remains untested. Both packet formats are covered by the final loopback tests below; the graphical client/server run negotiates 0xF8. Zero trained skills are covered by the production normalization test and prior server M1-02 tests; no new direct persisted server-field audit was added. Female restart evidence predates the final removal of orphaned UI code; the final build's male creation independently passed. Survival balance, earned progression, custom geography and in-world status/skills redesign remain outside this story.


## Connection-drop recovery follow-up

A live graceful server shutdown while the UI was on confirmation uncovered an inherited hang: the network reader only called Read when Available was positive, so it missed EOF; the game-server relay also replaced the socket without reattaching the login disconnect handler. Clicking Create could then leave the client on Creating character indefinitely.

The minimal recovery fix detects readable EOF using socket Poll plus a fresh zero-Available check (idle connections are not closure), reattaches the handler after relay, and routes creation/creation-done disconnections to a readable reconnect message while invalidating the old attempt. Creation-done is set before sending so a synchronous send failure cannot have its error page overwritten. A loopback TCP regression test proves that idle reads stay connected, graceful peer shutdown disconnects once, and subsequent reads do not repeat the event. Full solution build and all **172 tests passed** after the fix (24 inherited warnings, zero errors).

Final live retest: opened confirmation for an ordinary draft named Drop Proof, shut down the isolated server at 14:20:09, then repeated the old Create click. The client showed [Connection lost](../playtests/evidence/m1-03/connection-lost.png), with no creation send/audit event. Restarted server, acknowledged the message, used Login and shard selection, and reached [the unchanged character list](../playtests/evidence/m1-03/reconnected-selection.png) at 14:20:37. Drop Proof was absent; existing Alden was present. New appearance and Cancel worked after reconnect. There was no automatic draft submission. [Drop/recovery events](../playtests/evidence/m1-03/drop-recovery-events.txt) retain the corresponding load, selection and shutdown events. The follow-up server and client were stopped afterwards; no earlier saves were replaced. This tests drop-before-submit recovery; a drop after server acceptance but before acknowledgement and explicit rejection are not separately injected.

## Final review verification

Three independent review layers completed; findings and dispositions are in the [spec triage log](spec-m1-03-survivor-ui.md#review-triage-log). All accepted fixes are complete; none deferred. The final patch extends the same disconnect recovery to character selection and clears stale city metadata.

Parent verification after patches: Release solution build passed (5 warnings in this incremental build, zero errors); **181 tests passed, zero failed/skipped**, including 21 Survivor cases. This does not mean all inherited warnings were removed: the preceding fuller compilation reported 24. Added tests capture actual creation packets over loopback for both 0x00 and 0xF8 and assert length, skills, attributes, profession, destination and slot. Actual replacement relay-socket tests assert recovery in creation, creation-done and selection; additional tests reject stale/wrong-step submissions without sending, preserve buffered bytes before EOF, and exercise invalid/mixed city metadata. Static test globals are isolated and restored.

These tests close the serializer and scene-integration regression gaps. They do not add a legacy-version graphical playtest, an after-acceptance server interruption, or a server rejection injection. Final selection recovery is tested through the real socket/scene integration; the earlier live screenshots predate this last small extension.
