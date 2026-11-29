# Decision register

Updated: November 29, 2026.



## How decisions are recorded

| Status | Meaning |
| --- | --- |
| Confirmed | Owner decision; preserve unless the owner changes it. |
| Proposed | Candidate design or engineering approach; not approved merely by being documented. |
| Open | Material choice still unresolved. |
| Deferred | Outside initial delivery; the underlying direction may still be confirmed. |

These design statuses are independent of implementation status. Use **Not implemented**, **Implemented / unverified**, or a specific verification result only when evidence supports it. The imported registers below preserve their original IDs and wording.

## Confirmed decisions C01–C46

The statements below carry forward the user's decisions. Detailed implementation proposals appear later.

| ID | Confirmed decision |
| --- | --- |
| C01 | Use ModernUO as the authoritative server and TazUO as the selected client, superseding the earlier ClassicUO client choice. Pin and validate the actual combination. |
| C02 | Make a substantial medieval Rapture/apocalypse sandbox survival overhaul with a grim atmosphere inspired by the kind of darkness found in Diablo lore. No specific Diablo characters, locations, or cosmology have been adopted. |
| C03 | Old-school isometric presentation is acceptable. Custom sprites and models are desired. The user originally had no first-person, third-person, or isometric preference; the selected client now determines the initial presentation. |
| C04 | Character builds should be open. Players should be able to develop their own combinations of skills and capabilities. |
| C05 | Combat matters, but the game centers on survival, crafting, building, protecting people, and restoring humanity rather than continuous disposable combat encounters. |
| C06 | Survivors must be rescuable and must require support to remain alive. An NPC framework is central to the game. |
| C07 | World changes are shared and persistent. A survivor rescued by one player appears in the new location for everyone in that world. |
| C08 | The game should function well for a person playing alone while retaining an MMO-style shared world. |
| C09 | The MVP is a small private shard for the owner and his brother. This is an audience and test target, not an instruction to hard-code a permanent two-account engine limit. |
| C10 | Create an original starting region: ravaged land, spreading or established patches of corruption, burning pre-catastrophe habitation, screams and other disturbing ambience, and lesser infernal creatures. |
| C11 | Begin with a proper starting zone and expand the playable world outward over time. |
| C12 | Use post-catastrophe language: refugees, refuges, encampments, holdouts, havens, bastions of hope, and similar terms. Villages belong to the pre-Rapture world. |
| C13 | Demons can assault refugee groups and pockets of resistance, with genuine destruction and lasting human losses. Reclamation is reversible. |
| C14 | The initial refugee arrival/spawn is a fixed hidden encampment. Its exact coordinates and overall protection policy remain open; the designated essential starter-NPC survival exception is confirmed separately in C45. |
| C15 | Other player-driven advances and pockets of resistance can be fully destroyed again, including while the responsible player is offline. |
| C16 | Pause the world when no human players are online. |
| C17 | Encampments and refugees should be able to resist demons independently for a while when a player is absent; the stated aspiration is a few real-world days. Exact timing and expected threat conditions remain open. |
| C18 | Food, weapons, and other provisions materially improve NPC resistance and endurance. |
| C19 | Humans should be able to train militia. |
| C20 | Player death drops everything carried and returns the player to a safe spawn. Player permadeath was not requested. |
| C21 | Construction should eventually provide full freedom. Encampments and havens are not restricted to predetermined sites; players strategically choose locations and face the consequences. |
| C22 | Demons should have different forms, capabilities, and roles. The user specifically proposed a corrupter worshipped by radical fanatics, a demon associated with raising the dead and plagues, and a portal-opening demon that brings forth legions of lesser demons. |
| C23 | Start player progression simply, with no magic, Chivalry, or demonic skills in the MVP. Hostile cultists and demons can possess supernatural powers; ordinary friendly survivors do not begin with reliable divine or magical abilities. |
| C24 | Introduce magic, the holy/Hallowed path, and possibly a necromancy-related alternative through later stories and expansions. The possible death-related path is not yet a fully specified commitment. |
| C25 | Angels and paladin-like powers should enter after humanity has struggled for a substantial period. The exact release schedule and world trigger remain undecided. |
| C26 | Holy power must be hard to obtain through a substantial personal journey. An ordinary trainer purchase or routine automatic unlock does not express the intended rarity. |
| C27 | Use setting-specific terminology for the future holy discipline rather than simply inheriting Chivalry or Paladin as the final in-world identity. Hallowed is the current working term used in discussion. |
| C28 | Have Codex generate and maintain long-term documentation, specifications, decisions, and lore so the project retains continuity. |
| C29 | The game is named Bastion. Earlier title suggestions are not active project names. |
| C30 | MVP character creation offers one class only: Survivor. This is the common starting identity; subsequent development remains open and does not require selecting a fixed profession or rerolling. |
| C31 | New Survivors start with no trained skills or earned stat progression. Creation provides no skill/stat allocation or profession-based advancement bonuses. The exact representation of minimum functional starting attributes is open; it must not conceal a trained starter build. |
| C32 | Both stat progression and skill progression are part of the game. Players develop capabilities while pursuing the survival activities and roles they need or choose. |
| C33 | Bastion is meaningfully playable immediately. The intended experience is not to grind to maximum skills and stats before the real game begins. |
| C34 | Players cannot spam-farm skills or stats. Repeated trivial actions and manufactured training loops must not provide a farmable route to mastery, whether performed manually or through automation. The owner explicitly corrected an earlier typing error from can to cannot. |
| C35 | The fixed starting point is a pathetic concealed encampment. Starting NPCs are miserable, hopeless, depressed, scared, starving, and hiding from demons. The opening should feel like an apparently hopeless endeavor. |
| C36 | The player begins as a nobody peasant Survivor with only a dagger as gameplay gear. No starting armor, profession kit, food, water, currency, or other supplies are granted by default. |
| C37 | Fame, glory, renown, recognition, and skill must be earned through hardship. The player has no preexisting heroic status or reputation advantage at creation. |
| C38 | Demons hunt humans for food and slaves. |
| C39 | Human cultists hunt other humans for sacrifice and worship of their demon gods. |
| C40 | Plate armor and good weapons and armor are scarce and rare, obtainable only much later. Early equipment consists of scraps and improvised or crude gear. |
| C41 | The initial encampment's militia guards are scared peasants armed with pitchforks and torches, not an established force of professional soldiers. |
| C42 | Cultists can ascend to demonhood through terrible acts against humanity. This is hostile-faction lore, not an MVP player advancement path. |
| C43 | Demon gods can gift cultists mutations or transform them into abominations. These outcomes are not confirmed as a mandatory linear ladder to demonhood. |
| C44 | Usable food and drinkable water are rare and form the baseline for both player and NPC survival. Exact needs, quantities, and rates remain to be designed. |
| C45 | A designated subset of starter NPCs in the starting zone is permanently kept alive for server purposes. Other inhabitants and later player-founded communities do not inherit this exception. |
| C46 | Gold remains the currency and is very scarce. Exact prices, rewards, sources, and sinks remain open. |

## Open decisions O01–O19

Proceed on independent foundation work while resolving these at the point they matter. Do not turn this list into a requirement to ask the owner every question before writing any useful code.

| ID | Open decision | Proposed treatment or timing |
| --- | --- | --- |
| O01 | Which starter NPCs are essential, and what protection exists beyond their permanent survival? | A designated subset must always remain alive. Specify those identities and server functions. Protection for the arrival area, structures, supplies, and other inhabitants remains open; the entire hidden camp is not automatically invulnerable. |
| O02 | What exactly does a few real-world days of autonomous endurance mean? | Clarify accumulated active real time versus calendar days under expected play sessions. Keep duration and expected enemy pressure configurable; do not silently assign 48 or 72 active hours. |
| O03 | Which safe spawn is chosen, and what if all friendly resistance falls? | Establish a valid fallback before enabling automatic respawn. A fixed camp and essential NPCs who remain alive do not by themselves prove the arrival area is safe. Do not silently create an invulnerable permanent haven. |
| O04 | What are corpse loot access, decay, respawn delay, post-death aid, and any additional death penalties? | Full carried-item loss and safe return are fixed. Skill retention is the recommended baseline, not permission to add permanent stat loss. The new-character dagger grant is not automatically repeated on every respawn. |
| O05 | What are the first buildable pieces and placement restrictions? | Recommend a small catalog at player-selected sites; extend structural freedom later without redesigning the world around fixed hubs. |
| O06 | What are shared command, storage, construction, demolition, theft, and PvP permissions? | Cooperative shared management is proposed. Confirm before interactions can take or destroy another player's assets. |
| O07 | What exact skill/stat advancement model, rates, caps, eligibility rules, and build-change policy should implement the confirmed philosophy? | Meaningful development, immediate playability, open builds, and prevention of spam farming are fixed. Use-based learning, instruction, discoveries, diminishing returns, and event-based gains remain candidate mechanisms; do not silently impose daily quotas or a final model. |
| O08 | How are food/water needs, initial reserves, shortage consequences, production, training, and defense balanced? | Food and drinkable water are confirmed necessities for players and NPCs. Define rates, early access, storage, and any additional needs. Essential starter NPCs remain alive; others use normal survival rules. |
| O09 | What counts as an online human, and how are AFK/disconnects treated? | Recommend connected in-world human characters for the initial two-person shard; record edge cases. NPCs alone must not advance time. |
| O10 | How are NPC injury, death, captivity, escape, and recruitment replacements resolved? | Preserve genuine loss and stable identity for ordinary NPCs; specify outcomes without assuming guaranteed evacuation. Essential starter identities must remain alive, with their treatment of capture/displacement specified separately. |
| O11 | What are the initial threat roles, escalation, source replenishment, and distant-conflict rules? | Implement one complete source/assault loop first, then broaden the archetypes. Avoid arbitrary offscreen outcomes. |
| O12 | What computer, OS, repository, server location, and client assets are available? | Establish during foundation setup. Pin the actual compatible build and asset combination. Placeholder art approval and custom asset workflow are practical decisions. |
| O13 | What are the final place names, holy terminology, cosmology, and timeline? | Bastion is the confirmed game title. Ashen Valley, The Last Hearth, and other working terms remain provisional. The latest proposal places the hidden encampment in and around a forest chapel outside the burning village; it remains impoverished and concealed. |
| O14 | What triggers later magic, the Hallowed, and angelic involvement in a shared world? | Defer detailed implementation; preserve personal-earned access and shared history. Do not make all characters receive powers when another character completes an event. |
| O15 | How are zero earned starting stats represented while the fresh character remains functional? | Specify raw attributes, base health/stamina/carrying, displayed progression, and basic success rules. No skill allocation, profession bonus, or concealed trained starter build is allowed. Appearance-only clothing treatment is also open; the only starting gameplay gear is the dagger. |
| O16 | What controls scarce gold and the transition from scraps to rare quality equipment? | Set acquisition sources, prices, recipes, infrastructure/access requirements, and the later equipment boundary. Keep exact numbers tunable; do not solve scarcity with a compulsory max-skill preparation phase. |
| O17 | Which human-hunting, captivity, sacrifice, mutation, abomination, or ascension mechanics enter the first release? | The motives and transformation possibilities are confirmed lore. Scope concrete mechanics without requiring every enemy form or ritual system in the MVP. No player cultist or demonic progression is implied. |
| O18 | How does earned recognition become visible? | Starting fame/renown is absent. Determine later dialogue, trust, titles, and any reputation values from consequential deeds; three separate numeric meters are not required by the wording. |
| O19 | What exact layout, NPC, food source, and beginner stealth rules implement the latest opening proposal? | Preserve the fixed hidden-camp requirement and zero-skill start. The forest chapel, food request, and lesser village commander are the current proposed arrangement. Choose a viable supply route outside the warned village; define detection/feedback and shared task state without forcing a class, boss kill, or training grind. |

### Current disposition

O12 is **partially resolved**: Windows workspace and all three repositories exist, .NET SDK 11.0.100 resolves, BMAD is installed, and both Release builds plus existing test suites passed. The owner subsequently installed Classic Client data 7.0.118.46. Local startup, two-client connection, persistence, and isolated restore passed; see [runtime evidence](operations/foundation-runtime.md). Remote hosting and custom assets remain unresolved. See [build evidence](operations/foundation-build.md). O15, O07, and O09 were subsequently narrowed by D005–D007 below. Other O-identities remain open; no numeric balance values were adopted.

## Priorities for decisions

| Before | Resolve or specify |
| --- | --- |
| Foundation and first playable character | O12 assets/build baseline; O15 functional attributes; O07 first advancement policy. |
| Clock implementation | O09 eligible sessions and disconnect/AFK semantics. |
| Opening population and supplies | O01 essential roster; O08 initial survival rates; O19 beginner avoidance and food route; O16 acquisition boundaries. |
| Shared construction and death handling | O05 placement/catalog; O06 permissions; O03 safe fallback; O04 corpse and recovery policy. |
| Defense and endurance tuning | O02 time interpretation; O10 NPC loss; O11 threat policy; O17 implemented enemy mechanics. |
| Recognition and later stories | O18 recognition; O13 final lore/names; O14 supernatural release conditions. |

This is an engineering ordering proposal, not a requirement to answer every question before foundation work.

## Session decisions after the handoff

| ID | Date | Status | Decision and rationale |
| --- | --- | --- | --- |
| D001 | 2026-11-29 | Confirmed | BastionDocs is the authoritative home for specifications, lore, and world decisions; explicitly directed by the owner. |
| D002 | 2026-11-29 | Confirmed | Install BMAD for this workspace; explicitly requested by the owner. BMAD 6.12.4 and root placement were implementation choices, not game design decisions. |
| D003 | 2026-11-29 | Recorded engineering choice | Expand the handoff into linked topic documents directly in BastionDocs, preserving C/O/A identifiers and the original handoff. Avoid an extra docs/ layer inside a documentation-only repository. |

| D004 | 2026-11-29 | Confirmed, test scope only | Owner approved default expansion and stock maps for the disposable compatibility test. Tested EJ/New Haven; this does not adopt stock rules or geography for Bastion. |

| D005 | 2026-11-29 | Confirmed, prototype direction | Owner selected functional base attributes with zero earned advancement shown separately. O15 is partially resolved; exact numbers, resource tuning and cosmetic clothing remain open. |
| D006 | 2026-11-29 | Confirmed, prototype direction | Owner selected learning from server-verified useful outcomes and meaningful failures where appropriate; manufactured repetition is excluded. O07 remains partially open for eligibility details, rates, caps and build-change policy. |
| D007 | 2026-11-29 | Confirmed, first pause implementation | Connected in-world ordinary players advance gameplay, including AFK. Staff-only sessions do not. Character selection and NPCs do not count. The approved [M1-01 spec](implementation-artifacts/spec-m1-01-active-time.md) further confirms connected dead players count and eligibility uses current character access, not account ownership. O09's first implementation policy is resolved; [verification](implementation-artifacts/m1-01-verification.md) covers the bounded clock/probe, not all gameplay timers. |

| D008 | 2026-11-29 | Confirmed, tunable creation prototype | Approved M1-02 spec selects human-only Survivors with functional raw Strength/Dexterity/Intelligence 20/20/20, zero earned advancement, and cosmetic peasant rags without protection or economic/material yield. Retain base carrying/regeneration formulas; remove hidden human effective-skill floor. New Haven remains disposable test geography. See [creation verification](implementation-artifacts/m1-02-verification.md); resource/survival balance and M1-03 presentation remain unfinished. |

| D009 | 2026-11-29 | Confirmed, supersedes D008 clothing choice | Owner removed the robe/rags grant. New Survivors receive only the dagger and required container; appearance uses the built-in human body undergarments. No equipment item represents those undergarments. Keep SurvivorRags only to load earlier disposable saves; do not migrate existing characters. Other D008 baseline choices remain. |

| D010 | 2026-11-29 | Confirmed, engineering standard | Owner requires removal of base code when it becomes orphaned and unused, including old class templates. Apply cleanup alongside replacements after reference, runtime-registration, and save-compatibility checks. Retain documented live dependencies until safely replaced or migrated. See the maintained [cleanup standard](specs/stock-content.md#cleanup-sequence). |

| D011 | 2026-11-29 | Confirmed, learning prototype activity | Owner selected repairing a damaged wooden supply container using finite salvaged material, initially teaching Carpentry and Dexterity as tunable prototype mappings. This does not approve learning allowances, rates/caps, failure credit, or final opening lore. See the [learning policy draft](planning-artifacts/m1-04-learning-policy-proposal.md). |
| D012 | 2026-11-29 | Superseded in part by D026; original learning eligibility direction | Each genuine repair need has a finite learning allowance shared by successful work and meaningful failures. Player-created damage does not create new allowance; genuinely new useful work in the same discipline can still teach. Rates/caps and the amount credited for failure remain open. See the [learning policy draft](planning-artifacts/m1-04-learning-policy-proposal.md). |

| D013 | 2026-11-29 | Confirmed, local asset baseline | Owner agreed to copy installed UO art/data into a local Bastion asset workspace as a temporary baseline, exclude originals from Git, and replace them incrementally. This does not establish an independent asset pack or approve redistribution. GitHub remote creation remains separate. See [asset plan](planning-artifacts/bastion-assets-plan.md). |

| D014 | 2026-11-29 | Confirmed, pacing direction | Progression is central to the game. Combat skills advance more slowly than crafting; attributes take sustained play to rise. Crafting must feel rewarding and meaningful, while mastery remains difficult to earn. No numeric rates, ratios or time-to-mastery adopted. Maintained in [progression](specs/progression.md#progression-pace-and-mastery). |
| D015 | 2026-11-29 | Confirmed cap policy; grandmaster limit proposed | Owner clarified: no combined skill-point cap, while individual skill mastery ceilings remain. Exact ceilings are unselected. A possible limit on the number of grandmaster disciplines remains a proposal; no count, qualification or switching rule is adopted. See [progression](specs/progression.md#progression-pace-and-mastery). |

| D016 | 2026-11-29 | Confirmed pacing constraint | Owner explicitly requires no advancement faster than base UO, with slower progression preferred. D014's crafting-faster-than-combat rule is relative within Bastion, not approval to accelerate crafting above the base game. Skills and stats must be tuned and compared against an explicit baseline; precise comparison configuration and numeric rates remain open. See [progression pace](specs/progression.md#progression-pace-and-mastery). |

| D017 | 2026-11-29 | Confirmed prototype rates and isolation | Owner selected inherited ModernUO defaults as the repair comparison, targeting half expected Carpentry gain and one-tenth expected Dexterity gain, subject to active-playtime verification. Owner also approved disabling inherited automatic skill/stat gains for prototype Survivors while retaining ordinary action results; validated repair is initially the only learning adapter. These are provisional rates, not final balance or final mastery ceilings. See [test profile](planning-artifacts/m1-04-repair-test-profile.md). |

| D018 | 2026-11-29 | Confirmed bounded world implementation | Owner approved proceeding with the compact chapel, salvage, lookout, farm, hollow-return and optional occupied-village plan in the [starting-world spec](implementation-artifacts/spec-mvp-starting-world.md). Deliver reproducible isolated map assets and opt-in once-per-save population, retaining the dagger-only start and finite shared resources. Names remain descriptive; death/needs/essential-roster policies and final encounter tuning are not selected. [Implementation evidence](implementation-artifacts/mvp-starting-world-verification.md) is separate from gameplay acceptance. |

## Corrections and superseded directions

### Story-locked disciplines — November 29, 2026

- **D025 — Confirmed Cartography deferral:** owner added Cartography to the locked/hidden skills while the mapping concept is redesigned. Preserve world-map/minimap navigation; no replacement mapping or exploration mechanics are selected. This extends D024's availability catalog without making mapmaking magical or defining a story-unlock requirement for it.
- **D026 — Confirmed resource-backed progression (2026-11-29):** owner approved replacing the finite per-repair-need learning allowance with real consumed-resource costs. Useful building, crafting and repair can teach at slow rates; repeated useful production is not inherently an exploit. Retain duplication/replay protection and exclusion of player-manufactured repair damage. Supersedes D012's finite quota and the earlier blanket exclusion of new builds from learning; existing rate, relevance and mastery policies remain. Current implementation covers genuine repair needs and completed supply-pile builds, not all recipes. Player-pile repair/rebuild remains excluded until trusted damage provenance exists.
- **D027 — Confirmed ordinary wood (2026-11-29):** building and repair do not need a custom repair-only wood resource. Use existing ordinary wood; the bounded implementation accepts regular boards/logs, combined at one unit each, and preserves old saved salvaged wood for compatibility. New finite caches provide boards without reseeding existing worlds. Special wood is not automatically consumed.
- **D028 — Confirmed lumberjacking effort direction (2026-11-29):** wood gathering should take substantial effort and support demanding Carpentry progression. Balance gathering time, tool acquisition, material yield/consumption and learning over active playtime together. Exact harvest yields, delays, depletion/recovery and lumberjacking gains remain unselected; this decision does not change inherited harvesting yet. Preserve beginner viability and the no-faster-than-base progression requirement.
- **D029 — Superseded by D030; original modest gathering reduction (2026-11-29):** owner requested making wood gathering 15% less generous after the ten-wood supply-pile estimate. Implement as 85% nominal wood throughput by scaling chopping timings by 1/0.85, with yield, success chance, recipe costs and Carpentry gains unchanged. Ideal novice gathering for ten wood becomes about 26.47 seconds instead of 22.5; complete gather/build becomes about 36.47 seconds. This does not adopt the earlier ten-second/one-log proposal or complete harvesting learning, depletion/pause or tool acquisition.
- **D030 — Confirmed one-minute beginner wood target (2026-11-29):** owner replaced D029’s 15% reduction with about one minute to obtain ten wood. Use the fresh Survivor baseline (zero trained Lumberjacking, raw 20/20/20) and chopping time only. Preserve existing yield/success chance and scale timing to a 2.4-second EJ attempt, giving an expected 60 seconds to the first successful ten-log batch at 4% success. Human bonus may yield an eleventh log. Build time remains ten additional seconds. Higher skill, random failures, travel/tools, finite banks and real client overhead change observed times; this is not a guaranteed one-minute timer or the proposed ten-second/one-log system.
- **D031 — Confirmed direct character creation (2026-11-29):** skip the redundant Survivor confirmation page. Appearance and valid name lead directly to Create Character; Back returns to character selection. Show the fixed untrained/dagger-only start and base versus earned attributes compactly on the appearance screen. Server starting rules and submission safeguards remain unchanged.





- **D024 — Confirmed initial discipline locks and presentation:** lock player Magery, Chivalry, Necromancy, Mysticism, Spellweaving, Poisoning, Musicianship, Peacemaking, Discordance, Provocation, Evaluating Intelligence, Meditation, Spirit Speak, Inscription, Imbuing, Bushido and Ninjitsu. Hide unavailable skills and related abilities in the client and enforce the restriction on the server. Resisting Spells and Focus remain available. Block player poison crafting, application and offensive effects; retain enemy powers and incoming poison hazards. Future story arcs can provide personally earned access; no story or unlock criteria are implemented by this decision. Preserve saved values and stable IDs. See [progression](specs/progression.md#story-locked-disciplines) and the [implementation record](implementation-artifacts/spec-story-locked-disciplines.md).

### Construction follow-ups — November 29, 2026

- **D019 — Confirmed visual target:** repairable/buildable constructs require distinct destroyed, damaged and repaired sprites so condition is visible in-world. The one-sprite repair fixture does not yet satisfy this target. State thresholds, asset selection and destruction/rebuild semantics remain open.
- **D020 — Confirmed placement policy:** players can build these constructs at player-selected valid world locations; there are no plots or predefined build-site requirements. Terrain, collision and access validation remain necessary. The fixed owner-seeded repair fixture is an engineering test, not the eventual player construction system. Maintained in [construction](specs/construction.md).
- **D021 — Confirmed bounded construction lifecycle:** owner selected a three-piece stock supply pile, shared storage/repair, contents spilled on destruction, and a material-rebuildable wreck. Hostiles prioritize players before nearby constructs. New builds, hostile damage and rebuilding do not create learning allowance; trusted incident eligibility is deferred. See [construction](specs/construction.md#approved-supply-pile-prototype).
- **D022 — Confirmed construction tool and test profile:** owner selected the carpentry hammer for building, repair and rebuilding, retaining the dagger-only starting inventory and world-acquired tools. Enemy attacks deal 5% maximum condition, superseding the proposed 20%. The approved [prototype spec](implementation-artifacts/spec-player-construct-lifecycle.md) uses five-active-second attacks, 10 wood / 10 active seconds to build, and one wood / five active seconds per repair attempt restoring 20 condition on success. These are test settings, not final balance.
- **D023 — Confirmed clearing boundary:** other players can clear destroyed player-built constructs to reclaim demolished or abandoned settlements. Authored and procedurally generated structures cannot be permanently cleared by players, preserving the original world layout. Track persistent construction origin separately from damage/repair state. Intact-building dismantling and abandonment rules remain open. See [clearing policy](specs/construction.md#clearing-ruins-and-preserving-generated-geography).

Preserve these corrections when converting the discussion into permanent specifications:

- The current foundation is ModernUO plus TazUO, superseding the earlier ClassicUO client selection. Earlier engine comparisons are background, not a standing instruction to restart them.
- Bastion is the confirmed game name. Earlier game-title suggestions do not remain competing project names.
- All new players are nobody peasant Survivors with one dagger, zero trained skills or earned stat development, and no fame, renown, gold, armor, or starter profession supplies. The functional numeric baseline remains an explicit implementation choice.
- Skill and stat development happen within meaningful survival play. The owner's initial can-spam-farm sentence was a typing error, explicitly corrected to cannot. Preserve the corrected rule.
- The initial refuge remains a pathetic hidden encampment of starving, miserable, depressed, hopeless, frightened people. Guards are scared peasants with pitchforks and torches. The latest owner proposal places that encampment in and around a chapel hidden in the forest outside the burning village, revising the version 0.2 separation of chapel and camp.
- The latest proposed first task is a food run introducing hiding and sneaking, accompanied by an NPC warning that a lesser demon commands minions in the village. Preserve beginner viability, optional exploration, scarce real provisions, and shared persistent outcomes. The wagon scene remains a possible associated or separate encounter.
- Food and drinkable water sustain both players and NPCs and are rare. Gold is still the currency and is also very scarce. Crude scraps define early equipment; good weapons, armor, and plate come much later.
- Demons hunt humans for food and slaves; cultists hunt humans for sacrifice. Cultists can receive mutations, become abominations, or ascend to demonhood through atrocities and patron gifts. These enemy possibilities do not open supernatural MVP player builds.
- The initial audience is now explicitly the owner and his brother. Public MMO deployment is not the MVP target.
- Earlier empty-world pause suggestions are now confirmed by the user. The exact multi-day endurance interpretation is still open.
- A fixed initial refugee point and permanent survival for a designated subset of starter NPCs are confirmed. Permanent invulnerability of the entire camp, its structures, every resident, or later communities is not confirmed.
- Current human communities should use post-Rapture language. References to old villages describe pre-catastrophe places or their ruins.
- Restoration can be reversed. Player-built resistance is not permanently safe just because its founder completed a rescue or construction objective.
- Free choice of future community locations is a requirement. The starting-region concept must not hard-code all resistance into its proposed landmarks.
- Earlier discussion of potential supernatural player build variety is superseded for the MVP by the explicit no-player-magic rule. Hostile supernatural cultists remain allowed.
- Angels and exceptional holy abilities remain later developments. The difficulty of the personal journey is central; a renamed stock Chivalry interface is insufficient.
- Hallowed is the current working holy term. Covenant, Hallowing, The First Light, Ashen Valley, and The Last Hearth remain working names, with alternative holy names retained in Section 11.
- Source cleanup should remove the wrong setting and behavior while retaining useful infrastructure. The user's question about ripping out source did not require indiscriminate deletion of engine systems.

Defer the full continent, complete custom art replacement, extensive social simulation, large faction wars, elaborate supernatural skill catalogs, and public-shard infrastructure until the core loop works. Deferred does not mean forgotten; keep these in the roadmap with their prerequisites.

## Change procedure

For a resolved O-item, retain its ID and record the dated answer, authority, rationale, affected specification, and related acceptance checks. For a changed confirmed rule, retain its history and explicitly identify the superseding decision. New working names and mechanics start as Proposed. Do not rewrite the baseline handoff to make later decisions look original.

## Source and maintenance

Derived from [handoff v0.3](BASTION_CODEX_HANDOFF.md), Sections 2, 16–17 and subsequent owner directions. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](decisions.md). Technical reference labels T1–T35 resolve in [technical references](references.md); inherited research claims are not verification of the local checkout.
