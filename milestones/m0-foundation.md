# M0: documentation and reproducible foundation

Updated: November 29, 2026.



## Objective

Establish a documented server/client/data combination that builds, connects two ordinary clients to one development world, and preserves world state through save and restart. Keep the first custom survival/rescue scope bounded.

## Completed evidence

- The handoff was reviewed and expanded into this linked documentation baseline.
- BastionDocs was explicitly selected as the documentation home.
- File and Git-metadata writes were verified for the three repositories; GitHub dry-run pushes succeeded. No actual push was performed.
- .NET SDK 11.0.100 is installed and selected by the server directory.
- BMAD 6.12.4 and uv are installed; BMAD effective configuration resolves to BastionDocs.
- Current checkout revisions and the client net472 default are recorded in [architecture](../architecture.md).
- Both Release builds and existing test suites passed: server 0 warnings/errors and 2,479 tests; client 34 warnings, 0 errors and 160 tests. See [foundation build evidence](../operations/foundation-build.md).
- Required managed client submodules were initialized at their pinned revisions; no game-source edits were necessary.

- F03–F07 passed: data 7.0.118.46, stock EJ startup, two ordinary clients, shared equipment state after restart, and isolated backup restore. [Runtime evidence](../operations/foundation-runtime.md).

## Remaining bounded work

1. Initial entry-point inspection and a bounded [M1 plan](../planning-artifacts/m1-implementation-plan.md) are complete; extend the [audit](../planning-artifacts/m1-source-audit.md) for every system enabled by implementation.
2. D005–D007 resolve attribute representation, prototype learning direction, and the main session-eligibility rule. D008–D009 resolved the 20/20/20 prototype baseline; M1-01 verified session handling and M1-04 delivered bounded repair learning. The essential roster, broader adapters and final survival/pacing tuning remain unfinished. See the [completed register](completed-work.md).

## Scope boundary

This milestone does not deliver a playable custom region, full NPC simulation, complete pause implementation, or tested custom asset pipeline. Those outcomes require their own evidence. Existing checkouts are inputs; no claim is made that all Bastion gameplay is absent until audited.

## Open inputs

O12 local data/protocol compatibility is verified; remote hosting and custom assets remain open. O15, O07, O01, and O09 require focused choices as their implementation approaches. Useful build and source inspection can proceed before answering game-balance questions.

## Exit evidence

A reproducible operations record, exact tested revisions and assets, successful build logs, two ordinary connected clients, and observed save/reload. Record failures and limitations honestly. M0 is not complete today.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), Sections 1.3, 12, 14 M0, 16, and session observations. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
