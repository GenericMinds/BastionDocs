# Architecture and inspected foundation

Updated: November 29, 2026.

Architecture baseline with explicitly separated observations, inherited research, and recommendations.

## Observed local state

Inspection date: November 29, 2026. These are observed checkout revisions, **not a tested compatible release pin**.

| Component | Observed evidence | Verification boundary |
| --- | --- | --- |
| BastionServer | Commit bf2b19d2009e6940c3fff5f9fb45ce3457b018da; ModernUO.slnx | Release build passed with 0 warnings/errors; 2,479 existing tests passed. Startup and baseline persistence verified; custom behavior unverified. |
| BastionClient | Commit 2dcc3d23a67a4f5ec0d0d98ccaf24d7fcf558aef; ClassicUO.sln; assembly version 3.24.3 | Release build passed with 34 warnings, 0 errors; 160 tests passed. Two-client connection verified with data 7.0.118.46. |
| Server SDK | global.json requests 11.0.100; SDK 11.0.100 used for both builds | Compilation and existing test execution verified. |
| Client default target | net472/x64 application; commit dated 2024-11-27; CI specifies SDK 8.0.x | Existing target built using SDK 11.0.100. Recommended Modern release-line selection remains unresolved. |
| Game data | Owner confirmed none installed; official Classic Client installation requested | Asset path, protocol version, and compatible data manifest remain open. |
| BMAD | 6.12.4, core and bmm, 29 Codex skills; configuration resolver passed | Planning tooling only. |

The handoff recommends Modern TazUO as a starting candidate. The observed client default makes release-line verification an explicit M0 task. Do not relabel or switch the checkout based on that property alone. Server README and CLAUDE guidance also differ on the named .NET version; use inspected project configuration and build evidence for the actual toolchain.

Exact build commands, dependency pins, warnings, and test evidence are recorded in the [foundation build baseline](operations/foundation-build.md). The subsequent [runtime evidence](operations/foundation-runtime.md) records the tested server/client/data combination; custom behavior remains unverified.

## Authority and boundaries

BastionServer owns gameplay decisions, validation, resources, time, progression, entity identities, and persistence. BastionClient owns input, rendering, presentation, and compatible communication. BastionDocs owns requirements, lore, decisions, and verification records. UI hiding alone never enforces a gameplay restriction.

Server game logic follows the repository's single-threaded game-loop rules. Read BastionServer/AGENTS.md and CLAUDE.md before code changes. Gameplay content is the default editing target; engine changes require their stated authorization.

## Handoff architecture recommendations and research

The following is preserved source guidance. Statements about upstream code describe handoff research, not a completed local source audit.

## Responsibilities

ModernUO is the authoritative server foundation. TazUO is the client foundation for rendering, input, presentation, and compatible communication. Our survival, rescue, community, corruption, construction, assault, character-creation, and progression rules are custom work built on those foundations [T1][T2].

TazUO originated from ClassicUO and now follows its own development path. Its documentation includes a ModernUO example for a custom map-area interface control [T2][T30]. This supports the choice but is not proof that our selected builds or custom systems have already been tested together. Client scripts and interface displays must not become the authority for survivor needs, gains, resources, reputation, or world outcomes.

Keep the project usable as a local/private server and client arrangement. The eventual hosting machine, operating system, repository location, network arrangement, and available asset paths remain to be established. The private two-human target does not imply public-server scale or infrastructure as an initial milestone.

## Versions and reproducibility

Inspect and pin a tested ModernUO release/commit, TazUO release/commit, required SDK/toolchains, UO data/protocol baseline, and custom asset/map revision. TazUO's application version, its configured UO client version, and the runtime/toolchain versions are separate identifiers. Record the combination that builds and connects, and distribute the same custom asset package to both players [T5].

Use the current Modern TazUO release line as the starting candidate; the project distinguishes it from its Legacy line [T31]. The research sources describe upstream behavior, not a pinned implementation already proven for Bastion. Do not assume that every ClassicUO plugin, setting, patch, or future feature is interchangeable with TazUO.

Create separate development saves, preserve upstream history, and document build, launch, connection, shutdown, backup, and restore steps. Use a clean development world for the custom baseline; do not assume deleting source or spawn files removes instances already stored in a save.

## World data model

Recommended persistent entities and relationships include character identity, learned skills and earned stats, any chosen progression-eligibility state, earned reputation, survivor identity, designated essential-NPC protection, player/NPC food and water needs, community membership, job and militia assignments, provisions and equipment, scarce currency, constructed objects and condition, refugee groups, threat sources, active assaults, corruption areas, important world events, and the gameplay clock.

A refuge must have a position and territory/claim representation that can be created at a player-chosen location. Avoid a schema that only permits named fixed hubs. Keep character-local journals and personal rewards distinct from shared world outcomes.

Use stable identifiers, versioned schemas, and appropriate migrations or aliases once a save matters. Preserve references among NPCs, communities, structures, stockpiles, and events. ModernUO provides serialization mechanisms for entities and global systems; our particular state and lifecycle rules must be implemented [T11].

Initialization must be safe to repeat. A restart, deployment, or content-bootstrap retry must not recreate rescued people, duplicate a stockpile, reopen a cleared breach, or restore demolished structures.

## Explicit gameplay clock

Implement a consistent authoritative gameplay-time policy. Audit inherited expiry calculations and gameplay timers as well as new systems. Pausing only a new world manager does not establish that all stock timers have stopped.

Persist the gameplay clock and remaining durations or equivalent event state. Recreate transient timers, effects, and sound from authoritative saved state. Keep administrative saving and connection handling independent from the simulation pause.

Include thirst and any time-dependent advancement eligibility in the audit. A pause or restart must not grant unplayed learning, refill hunger/thirst, reset repetition controls into a farming opportunity, or replenish scarce stockpiles and currency.

## Simulation and performance

Begin with two real clients, a small survivor population, and a bounded encounter population. Specific population counts are planning targets to establish, not verified capacity guarantees.

Detailed nearby behavior and lightweight distant state may later be useful. Measure movement, pathfinding, AI, saving, and construction updates before expanding population or army size. Preserve consistency between observed and unobserved outcomes.

## Map and asset pipeline

Use coherent terrain, statics, index, art, tile metadata, animations, and client data. Matching visuals alone do not establish matching server collision or passability. Preserve compatible map slots and identifiers while replacing original geography [T3][T4][T5].

TazUO's asset loaders still expect compatible resource structures, including tile metadata and skill data [T16][T17]. Its source paths retain ClassicUO names; those directory names do not mean that the selected client is still ClassicUO. A new map does not automatically eliminate all UO asset dependencies.

TazUO supports PNG/BMP replacements for interface graphics, static/item/world art, and land tiles [T28]. This can simplify visual iteration, but does not author geography, collision, or a complete creature animation set. Its animation loader still consumes compatible UO animation resources [T32].

CentrED# and UOFiddler were identified as potential map and asset tools [T20][T21]. The exact pipeline and availability of suitable data are open. Prove one custom map area and one imported custom visual asset early, then document reproducible processing.

The user wants custom sprites and models. With the selected isometric client, a proposed way to use 3D models is to render them into the sprite/animation formats the client expects. Native arbitrary 3D model rendering is not an established capability or an MVP requirement. Validate directions, frames, scale, offsets, transparency, and equipment presentation for the selected pipeline.

Current reviewed TazUO source supports custom sound assets and distance-based sound playback foundations; ModernUO exposes sound events at world locations [T18][T19][T22]. Build our regional ambience logic on top and test the chosen client build. Cinematic occlusion, stereo positioning, reverb, and seamless long loops were not established as ready-made features.

TazUO's XML gumps and visual editor can help create custom interface windows [T29]. Proposed survival, refugee, stockpile, and holdout panels still require our own presentation work and server-supplied state. Existing XML character-stat placeholders do not automatically expose new hunger, thirst, threat, or community data.

## Character creation and advancement integration

Implement the Survivor contract on the server and in the chosen client's creation flow. Current ModernUO creation code applies profession templates, validates stock starting allocations, and handles initial equipment. Its current stat validation falls back to 10/10/10 for invalid allocations, and its skill-allocation validation expects totals of 100 or 120 [T7]. Simply submitting zeros or hiding a client screen will not establish Bastion's intended start.

Audit normal-account creation, profession overrides, submitted skills/stats, starting inventory and currency, fame/standing, race or expansion bonuses, and staff-only setup separately. Verify an ordinary new character with only the dagger and the explicitly documented functional baseline. Do not validate the opening solely with an administrative character.

Separate success/failure checks for gameplay actions from eligibility to gain skills or stats. Current ModernUO SkillCheck has a low-skill branch that calls Gain before the normal AllowGain check; it also has a separate legacy stat-gain route. Setting the total skill cap to zero makes CheckSkill return false, so that is not an acceptable general way to prevent training spam [T33].

Audit every relevant advancement route in the pinned source: ordinary checks, low-skill gains, alternate stat-gain modes, direct awards, trainers, scripted rewards, and inherited progression helpers. Route player advancement through the chosen policy while preserving normal action results and the separate NPC militia-training design. Disabling client macros or configuring one anti-macro switch does not prove that all farmable skill and stat gains are controlled.

Persist any eligibility or deduplication state the selected model needs. Use the world-time policy for timed state, and document gain eligibility and rate decisions before tuning. These are implementation requirements and known integration risks, not completed code changes.

**Beginner concealment integration:** current ModernUO Stealth requires the actor to be hidden and to have trained Hiding of at least 30, 50, or 80 depending on enabled era rules [T34]. Lowering the later Stealth success roll alone does not remove that prerequisite. Hiding itself uses skill checks, combat/line-of-sight restrictions, and possible house-related bonuses [T35]. Audit ordinary-player movement/reveal behavior as well [T14]. These inherited rules do not by themselves establish a viable zero-trained-skill food-run tutorial.

Define the beginner hiding/sneaking contract separately from later mastery, then adapt the selected engine paths and encounter layout to meet it. Keep skill values truthful and unchanged by tutorial shortcuts. The engine's Hidden state is a technical representation, not automatically a spell; the intended ordinary concealment must have comprehensible limits. Repeated hide/unhide attempts, movement ticks, and food-task callbacks must pass the same no-spam advancement policy [T33]. Test with a normal player account.

## Integration ownership

| Concern | Behavioral authority |
| --- | --- |
| Clock and pause | [World time](specs/world-time.md) |
| People, work, essential protection, militia | [Survivors and communities](specs/survivors-communities.md) |
| Site selection and mutable structures | [Construction](specs/construction.md) |
| Creation and gain eligibility | [Progression](specs/progression.md) |
| Inventory loss and safe return | [Death](specs/death.md) |
| Resource acquisition and scarcity | [Economy](specs/economy.md) |
| Corruption and attacks | [Threats](specs/threats.md) |
| Controlled active world | [Stock-content isolation](specs/stock-content.md) |

## Recommended implementation order

Audit shared clock and persistence boundaries during M0, before independent systems accumulate incompatible timers or identities. Full pause acceptance remains part of M4, with earlier focused checks in each milestone. This is an engineering recommendation, not an implemented architecture.

## Source and maintenance

Derived from [handoff v0.3](BASTION_CODEX_HANDOFF.md), Section 12 and local read-only inspection. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](decisions.md). Technical reference labels T1–T35 resolve in [technical references](references.md); inherited research claims are not verification of the local checkout.

## Local source audit follow-up

The November 29 [M1 source audit](planning-artifacts/m1-source-audit.md) records pinned local paths, observed behavior, reusable hooks, and remaining coverage. It is source evidence, not gameplay acceptance.
