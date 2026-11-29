# Discipline availability verification

November 29, 2026. Implementation under [the approved specification](spec-story-locked-disciplines.md), including the owner's Cartography amendment. Three independent review passes completed; accepted findings were fixed and verified. This is not a whole-MVP acceptance report.

## Automated evidence

- Server Release solution build: zero warnings/errors after Cartography integration.
- Final server full suite: 1,109 engine + 1,527 content = **2,636 tests passed**, none skipped. Includes eleven focused availability tests after review fixes and Cartography integration.
- Client Release build passed; final full suite: **190 tests passed**, none skipped, including nine focused availability tests.
- Tests cover exact catalogs/IDs, ordinary legacy-player rejection without erasing trained values, staff/NPC exemptions, spell/scroll/wand rejection, direct instrument use, poison abilities, poison-versus-healing potion production, skill-gain scroll rejection, packet byte layout, invalid/truncated/wrong-character snapshots, reset to restricted defaults, mixed mastery filtering, stale local requests and Cartography decoding.
- Review regressions exercise actual server login-event packet emission/access changes, client packet dispatch and World.Clear reset, filtered macro selection and retained IDs, empty dropdown avoidance, combat-book navigation, passive skill reads, hidden skill-loss prevention, valid unrestricted item controls and poison-trap acquisition/completion.

## Isolated runtime and client checks

Copied the existing chapel world's server files and save into a separate ignored runtime on TCP 2599 / UDP 12599. Reused its asset files read-only. The main world and accounts were not modified. The copied world's previous test credentials did not authenticate, so a fresh ordinary test account was created only in that copy.

The updated server loaded the copied population. A new ordinary Survivor entered the existing chapel, then saved and reconnected after the server restarted with the Cartography amendment. It retained its identity and zero trained values.

Client presentation checks:

- Classic skill view loaded and empty Bard category was removed after a follow-up correction. An automation attempt to expand a specific classic group selected another group; source inspection did not establish a filtering regression. Precise classic group-click behavior remains a manual follow-up.
- Advanced flat view omitted locked entries, including Cartography between Carpentry and Cooking and magical disciplines between mundane entries. Resisting Spells remained visible.
- Advanced grouped view omitted Bard and showed only Resisting Spells under the inherited Magic category. Category names have not been redesigned.
- An isolated saved-profile fixture contained Poisoning, Magery and Hiding shortcuts. On restore, only Hiding appeared. After a normal client close, its saved XML still contained all three original IDs (skill 30, spell 1, skill 21) and positions: hiding did not delete their mappings.

Screenshots: [restored shortcuts and Cartography omission](../playtests/evidence/discipline-locks/advanced-restored-shortcuts.png), [magical entries absent](../playtests/evidence/discipline-locks/advanced-magic-absent.png), [resistance retained](../playtests/evidence/discipline-locks/advanced-resistance-retained.png), [grouped view](../playtests/evidence/discipline-locks/advanced-grouped.png).

After all review patches, the final assemblies loaded the same isolated save and the client reconnected as the same Survivor. [Final classic-view reconnect](../playtests/evidence/discipline-locks/final-classic-reconnect.png) again shows no Bard category and only the permitted Hiding shortcut. The isolated client and server were then saved/closed; the main runtime was not restarted.

## Coverage boundaries

No story arcs or persistent unlock entitlements were added. Server availability is recomputed on login and access-level changes; future story work must supply server-owned entitlements and resend snapshots. Stored skill values, identifiers and item identities remain intact. NPC/staff exemptions have automated evidence; a live enemy-spell encounter was not run. Live spellbook/macro dropdown rendering, every weapon poison path, and every item subtype have not each been exercised in the client. Reviewed passive Meditation/Bushido/Ninjitsu/Spirit Speak paths now honor availability; general magical equipment properties remain a separate content audit.

The main playtest runtime was not replaced. It needs a coordinated server/client update to run this revision; isolated testing is not a production deployment.

Retained spell classes and definitions serve NPCs, staff, supported saves and future availability; no newly orphaned implementation was identified. No engine files or save schema were changed.
