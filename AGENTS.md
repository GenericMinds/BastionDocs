# BastionDocs guidance

- Start with README.md, vision.md, decisions.md, and the relevant system specification. BASTION_CODEX_HANDOFF.md is the preserved historical v0.3 baseline.
- This repository is the authoritative home for Bastion specifications, lore, world decisions, architecture, operations, milestones, and playtest evidence.
- Keep C01–C46, O01–O19, and A01–A36 stable. Record subsequent decisions with dated D-identifiers; preserve superseded history.
- Separate Confirmed, Proposed, Open, and Deferred design status from observed implementation and test status. Do not promote a proposal to canon or choose numeric balance silently.
- Canon, inhabitants' beliefs, and unresolved mysteries are distinct. Working names remain provisional unless adopted by the owner.
- Keep one maintained home per rule. Link related documents; preserve the original handoff for provenance rather than maintaining two competing versions.
- For a system change, update its specification, affected decision entries, acceptance coverage, and evidence as appropriate. Do not claim gameplay verification from a build or tooling check.
- BMAD's project root is the parent Bastion directory. Planning output belongs in planning-artifacts/ and implementation tracking in implementation-artifacts/. Generated proposals do not supersede owner decisions.
- Validate relative links, stable-ID coverage, and Markdown diffs before finishing documentation changes. Code guidance remains in the respective server/client repository.
- Apply the owner's orphaned-code cleanup standard in [stock-content.md](specs/stock-content.md); record compatibility exceptions and removal evidence with the affected implementation.
