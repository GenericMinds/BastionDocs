# BMAD for Bastion

Installed and verified November 29, 2026.

## Installation

BMAD Method **6.12.4**, with the built-in `core` and `bmm` modules and **29 Codex skills**, is installed in the shared `C:/Gaming/Bastion` workspace. The installer is pinned to this stable version; preview v7 was not installed.

| Purpose | Workspace-relative location |
| --- | --- |
| BMAD runtime and configuration | `_bmad/` |
| Codex skills | `.agents/skills/` |
| Project knowledge | `BastionDocs/` |
| Planning artifacts | `BastionDocs/planning-artifacts/` |
| Implementation artifacts | `BastionDocs/implementation-artifacts/` |

Use the shared workspace root as the BMAD project root. Server and client remain separate code repositories. The workspace root is not a Git repository, so generated runtime/skill files are local tooling; the pinned installation command below is their recovery recipe. Commit project documentation in BastionDocs.

## Use

Invoke `bmad-help` for orientation, `bmad-prd` for requirements work, `bmad-architecture` for architecture, or `bmad-build` for implementation. Newly installed skills should be available on the next turn. Restart the app if its shell has not picked up the new uv PATH entry.

Read the existing handoff before starting a workflow. Carry confirmed decisions forward without reopening them by default. Keep proposed names, lore, mechanics, and numeric balance separate from accepted decisions. Record actual verification; generated plans do not establish working features.

BMAD installation does not start a planning or implementation workflow automatically. No game source was changed during setup.

## Dependencies and recovery

Verified Node.js 26.10.0, uv 0.13.10, and uv-managed CPython 3.15.2. BMAD's configuration helper ran successfully using uv. Its complete implementation workflow has not yet been exercised.

Install uv if absent using the [official installation instructions](https://docs.astral.sh/uv/getting-started/installation/):

```powershell
winget install --id astral-sh.uv --exact --source winget
```

From the shared Bastion root, install the pinned BMAD configuration:

```powershell
npx.cmd --yes bmad-method@6.12.4 install --directory . --modules bmm --tools codex --user-name Torrance --communication-language English --document-output-language English --output-folder BastionDocs --set core.project_name=Bastion --set bmm.project_knowledge=BastionDocs --set bmm.planning_artifacts=BastionDocs/planning-artifacts --set bmm.implementation_artifacts=BastionDocs/implementation-artifacts --no-shims --yes
```

Use `npx.cmd` on Windows to avoid PowerShell's npm script execution-policy restriction. Refresh the shell after installing uv. Verify effective settings:

```powershell
uv --version
uv run --no-cache _bmad/scripts/resolve_config.py --project-root . --key core.project_name --key core.user_name --key core.output_folder --key modules.bmm
```

Expected project is `Bastion`, user is `Torrance`, and all three documentation paths resolve under `BastionDocs`. Personal answers are held in `_bmad/config.user.toml`; durable custom overrides belong in `_bmad/custom/config.toml`, rather than editing installer-managed configuration.

Official source: [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD). Inspect release changes before upgrading the pinned setup.

## Existing shell cannot find uv

Verified November 29, 2026: uv 0.13.10 was installed, but the agent's inherited PATH predated installation. Refresh the environment in the same PowerShell invocation that runs BMAD:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable('Path', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('Path', 'User')
uv --version
```

Then run the skill launcher in that shell. Independent tool invocations may inherit the older parent environment again; refresh there too, or restart the parent application. Reinstallation and permanent PATH changes were unnecessary. The BMAD build launcher succeeded after this refresh.
