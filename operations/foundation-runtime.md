# M0 runtime baseline

Recorded November 29, 2026. Run ID: M0-RUNTIME-001. F03–F07 passed for the tested stock baseline. No Bastion gameplay acceptance is claimed.

## Tested combination

- Server commit `bf2b19d2009e6940c3fff5f9fb45ce3457b018da`, Release, SDK 11.0.100.
- Client commit `2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef`, TazUO 3.24.3, Release x64/net472. This is the existing legacy checkout; adopting a newer Modern release remains a separate decision.
- Official Classic Client data: executable version **7.0.118.46**. `Version.txt` reports an older version and was not used for the protocol setting. The [manifest](../playtests/evidence/m0-runtime/uo-assets-manifest.json) records sizes and SHA256 for ten key files; it is a sampled baseline, not a hash inventory of every installed asset.
- Owner approved the default expansion and stock maps for disposable testing. Server default: **Endless Journey (EJ)**; startup loaded seven map definitions and 371 regions. No stock-world generation command was run.
- Loopback game endpoint `127.0.0.1:2593`, ping `127.0.0.1:12000`, server name `Bastion Development`. No public listener or firewall change.
- Client encryption `0`, plugins `[]`; server accepts both encrypted and unencrypted clients. Graphics, map rendering, login, and ordinary movement/equipment state worked. Audio quality was not assessed.

See [build baseline](foundation-build.md) for dependency pins and commands. No server/client game-source changes were needed.

## Local configuration and reproduction

Machine-specific paths, saved client settings, credentials, test saves, and console automation are outside the repositories in workspace `.local/`, or ignored runtime folders. Do not publish these files. Client saved-password encoding is not secure secret storage.

1. Install/patch Classic Client data and compare the manifest. Set server `Configuration/modernuo.json` `dataDirectories` and client `ultimaonlinedirectory` to the same installation. The tested machine uses `C:/Gaming/Ultima Online Classic`.
2. Build as recorded, then run `ModernUO.exe` with `BastionServer/Distribution` as working directory. Restrict the listener to loopback and use the default EJ expansion for this baseline. Complete each bootstrap prompt separately, waiting for the next prompt; pre-sending answers can misassign them.
3. Create an owner account separately from ordinary test accounts. The test configuration uses `accountHandler.maxAccountsPerIP = "3"` to allow one owner and two ordinary accounts on this machine. This is not a final account policy.
4. Run `BastionClient/bin/Release/ClassicUO.exe` from its output directory with `-settings <absolute-settings-path> -skipupdatecheck -skiploginscreen`. Use separate settings files and ordinary accounts. Set `ip` to `127.0.0.1`, `port` to `2593`, `clientversion` to `7.0.118.46`, `encryption` to `0`, and `plugins` to `[]`.
5. Local saved settings are `.local/client-1.json` and `client-2.json`. Test accounts are `bastiontest1` and `bastiontest2`; their credentials are retained privately. Characters are **Bastion One** and **Bastion Two**, stock human templates in New Haven, Trammel. These are not compliant Survivor starts.
6. At the server console enter `save`; wait for **Writing world save snapshot done**, then enter `shutdown` and wait for process exit. Close the clients gracefully.

For this automated session, a private `.local/server-console.py` helper provided a real console through pywinpty; the ordinary terminal tool could not allocate a Windows pseudoterminal. It starts the normal executable and submits console commands without modifying server code. Its default runtime is Distribution; `BASTION_SERVER_DIR` selects an isolated copy.

## Procedure and observed results

| Check | Observation | Result |
| --- | --- | --- |
| Native startup and data | Server loaded data and bound loopback; both client windows rendered the map and paperdolls. | Pass |
| Two ordinary players | Both accounts authenticated; both characters appeared together in New Haven. | Pass |
| Initial save | Console save at 12:55:29 completed; server shut down at 12:55:38. | Pass |
| Isolated backup restore | Copied stopped-world Saves and Configuration to `.local/m0-backup`, then into `.local/restore-validation` with matching runtime files, Assemblies, Data, and runtimes. Every restored save file hash matched its backup. Original server remained stopped. | Pass |
| Reloaded world | Isolated copy loaded 48 items and two mobiles at 12:56:11. Both ordinary accounts reconnected to their existing characters. | Pass |
| Controlled equipment change | Removed Bastion Two's helmet using the client. Saved at 12:59:29; snapshot completed in 0.04 seconds. Shut down at 12:59:38. | Pass |
| Restart and shared observation | Restarted the isolated copy at 12:59:46; both accounts reconnected at 13:00:04. Bastion Two remained bareheaded in its paperdoll and in both clients' world views; Bastion One remained helmeted. | Pass |

Times are local server log times on November 29. Evidence: [before save](../playtests/evidence/m0-runtime/equipment-before-save.png), [client one after restart](../playtests/evidence/m0-runtime/client-1-after-restart.png), [client two after restart](../playtests/evidence/m0-runtime/client-2-after-restart.png), and [selected console events](../playtests/evidence/m0-runtime/console-events.txt).

The original Distribution world and frozen `.local/m0-backup` retain the first two-character checkpoint. The equipment change belongs to `.local/restore-validation`. These disposable worlds are deliberately separate; do not silently copy one over the other. Both clients and the test server were stopped after verification.

## Limits and next work

This proves baseline connection, shared equipment visibility, save/restart, and an isolated restore. It does not prove custom NPC references, migrations, offline pause, Survivor creation, scarcity, progression, or any A01–A36 acceptance check. No exhaustive stock-content population, audio validation, remote-brother connection, or WAN deployment was tested.

Next: inspect inherited creation, gains, timers/session transitions, and stock initialization. Use that evidence to bound M1 and resolve O15, O07, and O09. O12 is resolved for this local compatibility baseline; remote hosting and the custom asset pipeline remain open.
