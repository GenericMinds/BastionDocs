# Foundation build baseline

Recorded: November 29, 2026. Scope: F03 inspection and F05 build verification; existing unit tests added as baseline evidence. No game source changes were needed.

## Verified result

| Component | Revision / target | Result |
| --- | --- | --- |
| BastionServer | bf2b19d2009e6940c3fff5f9fb45ce3457b018da; net11.0, win-x64, Release | Build passed: 0 warnings, 0 errors. |
| Server.Tests | Same server build | 1,109 passed; 0 failed; 0 skipped. |
| UOContent.Tests | Same server build | 1,370 passed; 0 failed; 0 skipped. |
| BastionClient | 2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef; net472, x64, Release | Build passed: 34 warnings, 0 errors. |
| ClassicUO.UnitTests | Same client build | 160 passed; 0 failed; 0 skipped. |

Both builds used installed .NET SDK 11.0.100. The client application declares assembly/file version 3.24.3; its checked-out commit is dated November 27, 2024. Its checked-in CI uses SDK 8.0.x, but the supplied checkout built successfully with SDK 11.0.100 and its existing target configuration. This does not establish compatibility with current UO data or prove it is the handoff's recommended Modern TazUO release line. Do not upgrade the fork implicitly to resolve that distinction.

The client's ManifestCreator utility targets net7.0 and emitted NETSDK1138. Other warnings include inherited sign-extension, obsolete API, unused/unassigned field, and generated-type conflict warnings. No warnings were suppressed and no unrelated source fixes were applied. The utility compiled but was not executed.

## Reproduce the server build and tests

From `C:/Gaming/Bastion/BastionServer`:

```powershell
dotnet build ModernUO.slnx -c Release --nologo -v minimal
dotnet test ModernUO.slnx -c Release --no-build --no-restore --nologo -v minimal
```

The build restores NuGet dependencies. Outputs include `Distribution/ModernUO.dll`, `Distribution/ModernUO.exe`, `Distribution/Server.dll`, and `Distribution/Assemblies/UOContent.dll`. A solution build also builds the test assemblies and BuildTool. Building tests is separate from executing them.

## Reproduce the client dependencies, build, and tests

The first client build failed with MSB3202 because FNA and MP3Sharp submodules were not initialized. Fetch their recorded commits, not moving branch tips.

From `C:/Gaming/Bastion/BastionClient`:

```powershell
git submodule update --init -- external/FNA external/MP3Sharp
git -c url.https://github.com/.insteadOf=git://github.com/ -C external/FNA submodule update --init -- lib/SDL2-CS lib/FAudio lib/Theorafile
dotnet build ClassicUO.sln -c Release --nologo -v minimal
dotnet test tests/ClassicUO.UnitTests/ClassicUO.UnitTests.csproj -c Release -p:Platform=x64 --no-build --no-restore --nologo -v minimal
```

The targeted dependency recipe reproduces the dependency set used by the successful build. The original recursive attempt timed out on old `git://` transport; its HTTPS retry encountered an incomplete FNA3D source checkout. FNA.Core.csproj consumes the managed sources from SDL2-CS, FAudio, and Theorafile; FNA3D's native DLL is already bundled in `external/x64`. Its source checkout was not required for this managed build. Full recursive native-source initialization is not claimed complete.

| Dependency | Pinned commit used |
| --- | --- |
| FNA | 591b3a37cdeabf3ccbd6b66f6ce71e67a4407337 |
| MP3Sharp | db2d71d0aa2ed2fd1609d3ce06db0727ac63eecf |
| FAudio managed source | 4881db35a409bc8cafa774440f6e672425853bcc |
| SDL2-CS | 8c25be5b12e400566b594bc949bde0071b575dd8 |
| Theorafile managed source | 3f8bd6c77fccb45320de9af1f6b2ab55d2fca102 |

Client output is `BastionClient/bin/Release/ClassicUO.exe`, retaining upstream executable naming. Native files copied into the output include SDL2, FNA3D, FAudio, Theorafile, and zlib. Actual graphics/audio initialization remains untested.

## Environment permission findings

The initial sandboxed builds failed before compilation because .NET could not write its first-run sentinel under the user's .dotnet directory. Approved execution allowed first-run setup and package restoration. Reusable `dotnet build` and `dotnet test` approvals are now present in this session. These are environment permissions, not project code fixes.

## Runtime gate: game data

The owner confirmed there is no installed UO client data. The [official Classic Client download](https://uo.com/client-download/) was provided, with installation and patching requested. Suggested installation folder: `C:/Gaming/Ultima Online Classic`; this is a suggestion, not an existing verified path.

Before startup/connection:

1. Obtain the completed installation folder and inspect `client.exe` version plus map, statics, tile, art, animation, sound, and supporting data. Record the exact data revision instead of guessing a protocol number.
2. Configure a separate development world and local-only listener. Confirm a baseline expansion/map choice before setting era-dependent behavior; this does not decide Bastion's final rules.
3. Configure the server's `dataDirectories` and client's `ultimaonlinedirectory` to matching data. Client connection keys are `ip`, `port`, and `clientversion`; source can try reading client.exe when the configured version is absent/invalid, but that path is not yet runtime-tested.
4. Start the built server from its Distribution directory and verify native dependencies, configuration, and startup. Establish administrative setup separately from ordinary playtest accounts.
5. Connect one client, then two ordinary clients; observe one shared change, save, stop, restart, and confirm it from both clients.
6. Demonstrate an isolated backup/restore and record exact commands and results.

No server startup, client UI launch, network login, world save/reload, backup/restore, or custom-game acceptance was performed in this build baseline. F04, F06, and F07 remain pending; F03's asset/protocol compatibility portion remains open. All A01–A36 remain Not run.

## Subsequent runtime verification

The runtime gate above records the earlier build-only stage. The owner subsequently installed data and approved a stock testing baseline. F03–F07 are now complete; see [M0-RUNTIME-001](foundation-runtime.md) for startup, two-client state, save/restart, and isolated restore. A01–A36 remain Not run. Session permissions subsequently changed to unrestricted filesystem/network access with no approval prompts.
