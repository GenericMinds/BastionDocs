# Development and operations

Updated: November 29, 2026.



## Current state

The workspace is C:/Gaming/Bastion on Windows with three separate Git repositories. The server requests and selects .NET SDK 11.0.100. BMAD tooling is documented in [its setup guide](operations/bmad.md). A stock local server/client baseline is now demonstrated; see [runtime evidence](operations/foundation-runtime.md). Custom gameplay remains unverified.

## Repository responsibilities

| Repository | Purpose |
| --- | --- |
| BastionServer | ModernUO fork, authoritative game behavior and persistence. |
| BastionClient | TazUO fork, rendering, input, UI, and compatible communication. |
| BastionDocs | Specifications, lore, decisions, plans, setup records, and playtests. |

Use Git inside the intended repository. The parent workspace is not itself a repository. In the sandbox, Git may report different repository ownership; a command-scoped safe.directory for the exact inspected repository has worked without changing global configuration.

## Verified setup checks

From BastionServer, dotnet --version returned 11.0.100. File-write probes succeeded in the workspace and each repository, including Git metadata. User identity is configured. Dry-run pushes to the three GenericMinds origins succeeded after network access approval. These checks do not prove an actual commit, upload, build, or game session.

## Verified build and test commands

Both Release solution builds and their existing tests passed. The [foundation build record](operations/foundation-build.md) owns the exact commands, dependency initialization steps, output locations, warnings, and runtime prerequisites. Server: 0 warnings/errors and 2,479 tests passed. Client: 34 warnings, 0 errors and 160 tests passed. Subsequent launch, connection, and baseline persistence passed; see [runtime evidence](operations/foundation-runtime.md). Publication remains unverified.

## Launch and connection record required by M0

Record server working directory and executable, sanitized configuration location, private data path, UO protocol version, asset/map revision, client executable and arguments, endpoint, normal test accounts, and graceful stop procedure. Store credentials outside project documents. Do not infer game-data availability from the source checkout.

## Proposed save and recovery practice

Use a separate development world. Before a save-changing implementation or migration, preserve a coherent save plus matching configuration, build revision, and asset manifest. Follow the inspected server save/shutdown mechanism; do not assume an arbitrary copy of files during an active save is consistent. Restore into a separate development location and verify identity/reference integrity before replacing a useful world. The stopped-world copy and isolated restore procedure was validated in the runtime record.

An isolated restore of disposable test saves was performed. No production world was migrated; the original test checkpoint remains separate.

## Evidence levels

Record dependency discovery, restore, compilation, startup, one-client connection, two-client shared state, save/reload, and gameplay acceptance separately. Keep actual commands, revision identifiers, exit results, and limitations with the relevant milestone or playtest record.

## Source and maintenance

Derived from [handoff v0.3](BASTION_CODEX_HANDOFF.md), Sections 12.2, 15, 19 and session observations. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](decisions.md). Technical reference labels T1–T35 resolve in [technical references](references.md); inherited research claims are not verification of the local checkout.
