# Bastion

## Initial Codex Handoff and Design Baseline

**Version:** 0.3  
**Prepared:** November 29, 2026  
**Updated:** November 29, 2026  
**Audience:** Codex and the project owner  
**Selected foundation:** ModernUO server and TazUO client  
**Initial audience:** A private shard played by the project owner and his brother  
**Project title:** Bastion — confirmed by the owner. Other place, discipline, and expansion names remain working terminology unless explicitly identified otherwise.  
**Revision focus:** Latest opening proposal: the desperate encampment shelters in a forest-hidden chapel outside a burning village; an NPC food request introduces hiding and sneaking; a lesser demon commands the village's minor minions. Preserve the untrained start, scarcity, shared world, and earlier decisions.

## 1. Read this first

Build Bastion, an original medieval apocalypse sandbox survival overhaul using ModernUO and TazUO. Humanity has suffered a Rapture-like catastrophe. The player explores a ravaged landscape, rescues survivors, obtains supplies, crafts equipment, establishes pockets of resistance, trains defenders, and helps humanity recover. Demons can reverse that progress by assaulting refugees and destroying player-established communities.

The world is persistent and shared, while the game remains enjoyable and practically playable alone. If one brother rescues an NPC, the other sees that same person living in the refuge. The NPC is a persistent individual whose location, circumstances, work, and fate belong to the world. Shared outcomes must survive reconnects and server restarts.

The MVP is a private two-person shard. The world advances while at least one human player is online and pauses when nobody is online. A player's absence does not protect their communities while another player continues playing. Provisioning, equipment, militia training, and defensible construction should let a well-prepared community resist threats independently for a meaningful absence measured in a few real-world days. The precise calibration of that phrase remains open.

The initial player skill set and ordinary friendly survivor capabilities are mundane. Player magic, Chivalry, demonic powers, and necromancy are excluded from the MVP. Hostile cultists can receive supernatural gifts from their patrons. Later stories can introduce player magic, the Hallowed holy path, angels, and possibly a death-related discipline. Exceptional player power must be earned through a demanding personal journey.

Every new player starts as Survivor, the only class available during MVP character creation, with no trained skills or earned stat progression. Players develop open builds through meaningful play. The survival game begins immediately; reaching maximum skills or stats is never a prerequisite for entering its core loop. Repetitive action spam and artificial training loops must not provide a route to farming skill or stat advancement. Section 10 separates these confirmed requirements from proposed gain mechanics and the unresolved numeric representation of functional starting attributes.

The player begins as an unknown peasant with a dagger and no other gameplay gear or supplies. The fixed starting point is a pathetic, hidden encampment of starving, miserable, hopeless, frightened people. Its guards are scared peasants with pitchforks and torches. Usable food, drinkable water, gold, and proper equipment are scarce; food and water sustain both players and NPCs. Early equipment comes from scraps and improvised materials. Plate armor and good weapons or armor belong much later in progression. Fame, glory, renown, and skill are earned through hardship.

Demons hunt humans for food and slaves. Human cultists hunt other people for sacrifice and worship of their demon gods. Terrible acts against humanity can lead cultists to demonic ascension; their patrons can also grant mutations or transform them into abominations as gifts. These hostile powers do not open demonic or magical progression to MVP players.

A designated subset of starter NPCs must always remain alive for server purposes. This is an explicit gameplay exception for those identities, not proof that the whole encampment, all refugees, or later player communities are invulnerable. All other survival and loss rules must account for that narrow exception.

**Latest proposed opening:** retain the chapel, concealed in the forest outside a burning village, as the structure in and around which the desperate encampment has gathered. A starting NPC asks the player to obtain food, introduces hiding and sneaking, and warns against entering the village because a lesser demon resides there and commands its little minions. This refines the hidden-camp concept; it does not establish a prosperous or magically protected sanctuary. Section 4 records the proposal and its implementation boundaries.

### 1.1 How to interpret this handoff

Use four statuses consistently:

| Status | Meaning |
| --- | --- |
| **Confirmed** | A user decision or clearly established direction. Preserve it unless the owner changes it. |
| **Proposed** | A design or engineering recommendation discussed along the way. Preserve the idea without treating its details as approved requirements. |
| **Open** | A material question that has not been resolved. Do not silently invent an answer. |
| **Deferred** | A desired or possible future feature outside the initial implementation. Its underlying concept may still be confirmed. |

Distinguish design status from implementation status. An accepted feature can still be unimplemented. Working names are not evidence that a feature exists.

### 1.2 Current implementation state

This handoff consolidates design discussion and research. No project repository, running ModernUO server, working TazUO integration, playable custom map, or implemented survival or progression system has been established in this work. A conceptual starting-region schematic was discussed; it is not a UO map asset. An independently existing checkout supplied at handoff should be inspected before making assumptions about its state.

### 1.3 Initial instructions to Codex

1. Read the complete handoff and preserve both the confirmed decisions and the explicitly provisional ideas.
2. Create and maintain the long-term project documentation described in Section 15. Make unresolved decisions visible and keep future lore separate from current implementation.
3. Inspect the development environment, any supplied repository, and available client assets. Establish reproducible server/client startup and pin the versions that actually work together.
4. Create a controlled custom-world baseline: our map, regions, arrival point, population, Survivor-only creation, and enabled mechanics. Make the untrained starting character immediately playable and apply the progression policy to both skills and stats.
5. Implement and verify the small milestones in Section 14. Keep the larger vision available without implementing every expansion at once.
6. Resolve ordinary engineering choices autonomously and record them. Ask focused questions only when a remaining product choice or missing access materially blocks the current milestone. Do not repeatedly ask the owner to reconfirm decisions marked Confirmed.
7. Record actual results. Building successfully, running in a client, passing a persistence test, and being enjoyable in a playtest are different claims.

### 1.4 Revision history

| Version | Change |
| --- | --- |
| 0.1 | Initial consolidation of the world, lore, gameplay decisions, open questions, and technical research. |
| 0.2 | Adopted Bastion and ModernUO + TazUO; added Survivor-only creation, immediate meaningful progression, and the explicit cannot-spam-farm correction; incorporated the hidden peasant encampment, dagger-only start, predatory enemy motives and cultist transformations, earned recognition, scarce equipment/food/water/gold, and designated starter NPCs who always remain alive. Exact gain formulas, numeric baselines, protection details beyond those NPCs, and balance remain open. |
| 0.3 | Recorded the owner's latest proposed opening: a chapel hidden in the forest outside the burning village, housing the desperate encampment; a first food request teaching avoidance, hiding, and sneaking; and a warning about a resident lesser demon commanding minions. Added beginner-stealth integration requirements and shared-world acceptance scenarios. Exact layout, NPC, food source, and stealth mechanics remain proposed/open. |

## 2. Confirmed decision register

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

## 3. Setting, tone, and vocabulary

### 3.1 Established direction

Humanity is struggling after a medieval apocalyptic event. Ordinary civilization has broken apart. People gather where they can find shelter, provisions, companionship, and a chance to withstand the next threat. At the beginning, these people are starving, frightened, miserable, depressed, and without hope. The player is another unknown peasant among them, with a dagger and no inherited standing. The player's accomplishments are measured in people kept alive, functioning infrastructure, safer routes, and land made habitable again.

The opening must make rebuilding humanity feel like a hopeless endeavor. Any later hope becomes visible through hard-earned action and remains fragile. A refuge can grow into a bastion; it can also burn, empty, or become occupied. Rescued people give restoration a human meaning. Their survival matters beyond a population counter. The essential starter-NPC exception preserves necessary server functions and must not flatten the wider setting's danger.

Humans are prey and captives in this world. Demons seek food and slaves; cultists betray other humans through hunts and sacrifices offered to demon gods. Cultists can gain mutations, become abominations, or attain demonhood through atrocities and their patrons' intervention. Exact theology and transformation rules remain unresolved. Worship language does not by itself settle the metaphysical status of a demon god.

Fame, glory, and renown describe earned recognition. They do not yet require three separate numeric systems. No one treats the new character as a celebrated hero or established commander by default. A future reputation model should reflect consequential deeds and hardship; it must not substitute prewritten praise for those accomplishments.

The Diablo comparison is an atmospheric starting point. The precise catastrophe, cosmology, demon hierarchy, history of religion, and explanation for divine absence have not been established. Build original lore around the user's direction and label new lore proposals before promoting them to canon.

### 3.2 Post-Rapture vocabulary

The following vocabulary was developed in the discussion. The shift away from calling current communities villages is confirmed; the finer distinctions are a proposed style guide.

| Term | Proposed usage |
| --- | --- |
| Refugee band | People moving toward safety, carrying possessions and coping with injuries and shortages. |
| Encampment | A temporary gathering around tents, wagons, fires, and improvised shelter. |
| Refuge | A place offering shelter and some chance of survival, such as a chapel, manor, cellar complex, or secluded clearing. |
| Holdout | A defended position enduring isolation, siege, or sustained danger. |
| Haven | A community stable enough to provide food, shelter, and a future to others. |
| Bastion | A fortified center of resistance capable of protecting people and supporting reclamation beyond its boundaries. |
| Sanctuary | A refuge with spiritual significance. The term alone does not prove magical protection. |

These need not be compulsory upgrade tiers. Names can reflect identity and function. A small sanctuary can remain small; a fortress can become a bastion. Use survivor, refugee, resident, defender, artisan, or an actual role in player-facing language. Historical references to the ruins of a former village or city remain appropriate.

Retained examples of the intended objective language are: lead refugees to the Last Hearth; secure provisions for a holdout; recover survivors from a fallen sanctuary; defend a bastion until evacuation is complete; and rekindle an abandoned refuge. These illustrate tone rather than prescribe a fixed quest list.

### 3.3 Atmosphere and evidence of ordinary life

Preserve the visual direction: ash, damaged roads, abandoned carts, burning homes, interrupted meals, loose livestock, ruined shrines, hidden survivors, and infernal creatures exploiting the collapse. These specific environmental details are creative proposals, not a required asset checklist.

Corruption should be visible in patches and areas of influence. Quiet pockets and relatively intact natural areas can provide contrast and make improvement legible. The entire starting region need not look equally ruined or be equally dangerous.

The user requested screams and disturbing ambience. Proposed sound layers include distant bells and cries, wind through damaged structures, fire and collapsing timber, demonic chatter, claws on stone, and nearby human activity. Recognizable calls for help can point to actual rescue opportunities. Abstract infernal ambience can serve a different purpose; avoid making every background scream an implied reachable NPC.

Use variation and periods of relative quiet so important sounds remain legible. Constantly repeating the same screams would undermine the proposed contrast between danger, possible rescue, and recovered human life.

As a refuge recovers, tools, cooking, conversation, animals, and ordinary work can change its sound. Restoration should be perceptible through the environment as well as interfaces.

### 3.4 Lore that remains deliberately unresolved

- Whether Rapture is the literal cosmological event or the name survivors give the catastrophe.
- Whether people disappeared, the world ruptured, judgment occurred, or something else happened.
- How long ago the catastrophe began and whether new attacks are responsible for currently burning ruins.
- Why divine beings are absent initially and why their involvement changes later.
- The peasant Survivor's personal history and relationship to the region. The nobody-peasant starting identity is confirmed; an eventual backstory must not silently add heroic standing, profession templates, pre-trained skills, or starting stat bonuses.
- The goals, hierarchy, and relationships of demonic powers.
- The complete set of human cultures, religions, orders, and any nonhuman peoples.
- The in-world explanation, if any, for player respawning.

Lore documents must distinguish established truth, what inhabitants believe, and unresolved or deliberately unrevealed questions.

## 4. Proposed starting region and world expansion

### 4.1 Ashen Valley concept

**Ashen Valley** is the working name of the starting region. The user approved the direction of the custom ruined landscape; the name, exact layout, scale, and coordinates remain provisional.

The proposed region is a devastated rural valley with multiple paths between supplies, rescue opportunities, and defensible ground. It should feel like a connected place that once supported ordinary life. It is a sandbox region, not a mandatory sequence of six quests.

| Proposed feature | Position in the concept | Purpose and character |
| --- | --- | --- |
| Concealed chapel encampment | Proposed fixed site in the forest outside the burning village; exact coordinates and compass placement remain open | The latest proposal combines the chapel and the pathetic hidden encampment. Ruined shelter, starving inhabitants, frightened peasant guards, and scarce provisions; no automatic sanctuary protection. |
| Burning pre-Rapture habitation | Nearby beyond the forest; its former east-central placement is provisional | The proposed home of a lesser demon commanding minor minions. Dangerous rescue opportunities, exposed supplies, workshops, and recoverable infrastructure. Village describes the pre-catastrophe place and its ruins. |
| Abandoned farms and well | Central | Food, seeds, water, and land whose recovery supports a community. |
| Ashen woodland | West-central | Materials, alternative approaches, scattered danger, and corruption patches. |
| Quarry | Northwest/western high ground | Tools, stone, trapped workers, narrow approaches, and a route toward greater danger. |
| Infernal breach | Northeast | A local source of corruption and demonic pressure. |
| River and ruined crossing | Eastern edge | A movement constraint and an eventual connection into another region. |

The original proposed loop connected chapel, farms, eastern ruins, woodland, and chapel. The latest layout puts the chapel encampment in the forest, with concealed approaches, a viable early food opportunity outside the village, and routes that let the player observe and avoid more dangerous territory. Retain the wider connections where useful. An alternate northern route can link woodland, quarry, breach, and the eastern side. Later regions can connect through a northern mountain pass, a western woodland route, and an eastern crossing.

These landmarks do not define the only legal locations for player communities. C21 requires player-selected sites beyond the fixed arrival point.

### 4.2 The forest chapel and its encampment

**Confirmed foundation:** the fixed first spawn is a pathetic, hidden encampment. People are starving and hiding because discovery can mean being eaten, enslaved, or taken for sacrifice. Starting NPCs are miserable, hopeless, depressed, and afraid. The local militia consists of scared peasants with pitchforks and torches.

**Latest owner proposal:** keep the chapel, hidden in the forest outside a burning village, and place the encampment in and around its ruins. This combines shelter and concealment with the established poverty. It revises the version 0.2 idea of keeping the chapel separate from the starting camp.

Proposed details include a damaged roof, ragged bedding, makeshift shelter against surviving walls, concealed approaches, exhausted inhabitants, and signs of failed attempts to obtain food or water. Exact props, dialogue, and layout are open. There is no equipped professional garrison, stocked sanctuary, or heroic leader awaiting the player. The chapel does not grant magical protection or contradict the initial absence of reliable friendly divine powers.

**The Last Hearth** remains a proposed name for this refuge or another suitable place; no adoption is confirmed. The forest chapel arrangement is the current opening proposal, while its precise geography and name remain open.

Some specifically designated starter NPCs always remain alive for server purposes. Their identities and exact implementation are open. This does not establish protection for every resident, the whole chapel, surrounding structures, supplies, or later resistance. Rescues can still bring useful people, histories, needs, and responsibilities; their fate follows the ordinary rules unless explicitly designated otherwise.

The initial balance must reconcile the desperate fiction with immediate playability. A fresh, untrained, dagger-only Survivor must have meaningful ways to begin helping. Food/water scarcity and danger are real, but an unavoidable opening failure before the player can act is not a substitute for hardship.

### 4.3 Proposed opening food expedition

The character begins among the hidden encampment's inhabitants as an unknown peasant Survivor with one dagger, no trained skills, no earned stat advancement, and no fame or renown. In the latest proposal, the ruined forest chapel provides its shelter. Food and drinkable water are immediate human concerns; residents do not automatically appoint the newcomer a hero or leader.

A starting NPC asks the player to find food and return with what they can carry. This is a proposed introduction to observing danger, hiding, and sneaking because the new character cannot fight a crowd of enemies. The NPC warns against entering the burning village: a lesser demon lives there and commands its little minions. Lesser describes its place among demons, not a promise that an untrained peasant can defeat it.

Proposed sequence:

| Beat | Purpose and constraints |
| --- | --- |
| Ask for food | Establish a real shortage and a useful first action. The NPC, task name, dialogue, and quantity remain open. |
| Explain the danger | Warn about the village commander, its minions, and the risk of being seen or surrounded. Give information the player can act on. |
| Reach a small food opportunity | Provide a viable source outside the warned village, such as an abandoned cart, outlying store, or scattered provisions near the forest road. These are candidate locations, not confirmed replenishing caches. |
| Observe, hide, and move cautiously | Teach an understandable beginner avoidance route using the selected detection and movement rules. Basic participation must work with zero trained skills and the starting dagger. |
| Return with actual food | Transfer provisions into the relevant camp stockpile or consumption state, making a small concrete contribution. No free replacement supplies, guaranteed gold, or automatic heroic standing are implied. |

The player may accept the request, gather independently, help elsewhere, retreat, or investigate the village despite the warning. The request must not lock access to the sandbox or turn defeating the commander into a compulsory first quest. The commander's territory is a possible later undertaking after preparation and earned development; do not give it arbitrary invulnerability merely to enforce the intended order.

Preserve the world as shared and persistent. Food leaves an inventory and enters storage or consumption once. Later arrivals see the camp's current supplies and needs. Completed deliveries, lost inhabitants, changed scenery, and a defeated commander must not reset for each character. Exact threat replenishment follows the broader world rules. Repeated requests or hand-ins must not become unlimited food, gold, reputation, skill, or stat farming.

The NPC warning can be communicated through dialogue and visible evidence. Exact patrols, cover, noise, detection distances, pursuit behavior, UI feedback, and the quest journal remain design choices. Introduce the intended behavior without assuming that a finished stealth system already exists.

Retain the overturned refugee wagon as a possible food-run location or a separate early rescue encounter. Smoke hangs over the valley; a wounded survivor can hide near a wreck searched by two infernal scavengers. The irregular bell and a glimpse of the chapel roof from an appropriate approach remain atmospheric options, provided the final layout preserves concealment. Those NPCs, enemy counts, and rescue conditions remain proposals rather than mandatory steps in the food task.

### 4.4 Reclaimable scenery and infrastructure

A proposed example was a bakery progressing from burning, to secured but damaged, to restored and staffed by a rescued baker. Grain and fuel would then support real production. The purpose of the example is to connect rescue, repair, resources, and population.

Apply the same principle where appropriate to wells, farms, workshops, defenses, and roads. Static ruins can remain scenery. Places intended to change need explicit damage, repair, occupation, and production states.

### 4.5 Expansion recommendation

Use a larger fixed map canvas with reserved inaccessible areas, initially authoring a compact starting region. Add neighboring authored areas without shifting established coordinates or casually overwriting player structures. The visible boundaries can be mountains, woodland, rivers, or broken routes.

This is an engineering recommendation, not a promise of infinite maps or live terrain streaming. Select dimensions after a movement and navigation prototype. Distribute matching map data to server and clients and verify upgrades against existing world saves. The client documents configurable map layouts, but compatible map registration and selected-build assumptions still require inspection [T3][T4][T5].

Retained future-region hooks include better farmland, an iron mine, a larger population to rescue, and discoveries about the catastrophe. Expansions can therefore answer needs created by the recovering communities, as well as introduce new threats.

## 5. Shared world state and gameplay time

### 5.1 Shared consequences

Maintain one authoritative world. Rescued people, damaged structures, supplies, corruption, open or closed breaches, and the aftermath of assaults belong to that world.

Keep character identity and personal progress distinct from shared history. A character may have personal relationships, discoveries, or contribution credit, but a shared rescue is one event affecting one persistent NPC. Later arrivals see the current community, including progress and losses caused before they joined.

Proposed ongoing activities include provisioning, escorting, rescue expeditions, repairs, defense, scouting, and new generated encounters. These can give later characters meaningful work without resetting named survivors into their original captivity.

### 5.2 Online and empty-world behavior

| Human presence | Required behavior |
| --- | --- |
| Both brothers connected | World simulation advances. |
| One brother connected | World simulation advances for the whole world, including the absent player's communities. |
| Neither connected | Pause gameplay simulation. |

An NPC population does not itself keep the world active. Define the exact eligible human-session condition during implementation; a connected character in the world is the recommended initial rule. Character-selection screens, AFK behavior, administrative sessions, and disconnect handling should be explicitly recorded rather than accidental.

The pause applies consistently to consequential gameplay: hunger, thirst, production, militia training, timed learning state, wounds, disease, corruption, enemy buildup, travel, combat, assault progression, and corpse or gameplay-object expiry. Networking, login handling, saving, and administrative operation must remain functional.

Recommended continuation semantics: save an in-progress event and its remaining durations, then resume it. Disconnecting must not reset a raid, restore consumed supplies, duplicate attackers, or complete production. Restarting must not apply unplayed wall-clock time as catch-up.

### 5.3 The few-days endurance requirement

Preserve the user's wording and intent: provisioned encampments and refugees should resist demons for a few real-world days while the responsible player is offline.

The empty-world pause makes the exact timing interpretation important. **Proposed interpretation:** use actual elapsed seconds while at least one human is connected, excluding empty-world time. Do not convert the target to accelerated game-day units.

Under that interpretation, an owner absent for three calendar days while the other player plays six hours has exposed their community to six hours of simulation. If nobody plays, it has experienced none. A continuously active shard could expose it to the full elapsed period.

This interpretation has not been explicitly confirmed. The target number of hours and normal expected threat level also remain open. A few calendar days under typical short sessions is very different from multiple days of continuous active simulation. Keep the target configurable and surface this distinction before final balancing.

Recommended balance policy: endurance is an outcome of preparation under expected regional pressure. It is not an invulnerability countdown. A poorly located camp, a serious shortage, or an overwhelming invasion can cause earlier failure. Extra supplies extend endurance and support recovery; they do not guarantee victory.

## 6. Survivors, communities, provisions, and militia

### 6.1 Persistent individuals

Give named survivors a stable identity and lifecycle. Candidate states include endangered, being escorted, resident, working, defending, wounded, captured, displaced, missing, and dead. These are proposed implementation states, not a requirement to implement every one in the first milestone.

Rescue should move or update the same NPC. The original encounter must know that the person has already been rescued. Simultaneous interactions, retries, repeated initialization, and restarts must not create a second copy.

NPC loss must have consequences. Ordinary dead people should not be silently replaced by the original spawn. The exact incapacitation, death, captivity, escape, and replacement rules require specification. Captivity and evacuation are possible outcomes, not guaranteed protections against death.

**Confirmed exception: essential starter NPCs.** A specifically designated subset of starting-zone NPCs must always remain alive for server purposes. Give that exception explicit identity and persistent configuration. It must cover lethal damage and survival hazards such as starvation or thirst, rather than working only for combat deaths. The exact roster and treatment of injury, capture, displacement, and essential services remain open.

This exception does not apply automatically to all starters, rescued refugees, trained militia, player recruits, or later settlements. It does not imply infinite food, water, equipment, or gold. Preserve the same protected individual across saving and restart; do not implement protection by repeatedly spawning duplicate service NPCs or leaving farmable corpses. Protection beyond remaining alive must be specified separately.

### 6.2 Work and useful residents

Rescued people can bring skills the community needs. Proposed examples include a blacksmith who can work after a forge is restored, a baker who needs grain and fuel, a provisioner, a craft worker, a medic, a scout, and a defender.

An NPC's usefulness should connect to actual infrastructure, supplies, and available time. The blacksmith is another person to support as well as a source of capability. A workshop does not imply limitless production.

### 6.3 Autonomous survival and standing orders

Autonomous defense is required by the offline-endurance goal. Recommended initial capabilities are drawing provisions from reachable stores, performing an assigned job, using assigned equipment, responding to an alarm, taking a defensive position, sheltering vulnerable residents, and following a retreat or evacuation order.

The owner should be able to leave on an expedition and rely on preparation. Competent communities should handle ordinary pressure themselves. An outmatched group should have a credible opportunity to withdraw if circumstances and orders allow it.

Complex social simulation, families, politics, independent faction diplomacy, and detailed daily schedules can be deferred. A live LLM service is not a requirement of the NPC framework.

### 6.4 Stockpiles and endurance

Food and drinkable water are confirmed baseline survival needs for both players and NPCs, and both are rare. Weapons and other provisions must also matter mechanically. Proposed additional supply categories include medicine, ammunition, repair materials, and spare equipment. Armor and weapon availability must follow the early-scrap and late-quality-equipment rule in Section 10.7.

| Resource or preparation | Proposed mechanical role |
| --- | --- |
| Food and drinkable water | Required to keep players and NPCs alive; support work, travel, isolation, and siege. The essential starter-NPC life exception still applies. |
| Weapons and armor | Equip actual defenders and improve the capability of those using them. |
| Ammunition | Support continued ranged defense. |
| Spare equipment and repair materials | Replace losses and maintain defenses after repeated encounters. |
| Medicine and treatment | Support recovery and reduce avoidable lasting losses. |
| Fortifications and shelter | Shape defensive positions, protection, and recovery. |

Exact consumption rates, shortages, durability rules, production recipes, and recovery times remain open. Supplies should be reachable by the people consuming them. A stash of swords should matter through equipping people or replacing losses, rather than acting as an unexplained universal defense multiplier.

Initial reserves must convey starvation and scarcity. The multi-day autonomous-endurance aspiration applies to a community made capable through supplies, training, and preparation; it is not a promise that the original starving peasants already possess those reserves.

### 6.5 Militia training

Militia training is confirmed. Proposed implementation: assign suitable residents, provide appropriate equipment, allocate training time, and save individual progress. Training competes with gathering, production, and other work. Improvements can affect combat ability, coordination, and reactions to danger.

The starting encampment's guards are frightened peasants carrying pitchforks and torches. They do not begin as confident professional soldiers in good armor. Their exact combat competence is a balance decision; useful defensive capability and later equipment must be earned through the community's development. Scarce quality equipment must not appear on starter guards as an unintended loot source.

Training must obey the same world clock and persist through restart. Instructor requirements, skill ceilings, training injuries, and the exact relationship to player leadership are open.

### 6.6 Shared ownership and command

Proposed MVP default: cooperative play, personal character inventories, shared community stockpiles, and straightforward refuge membership/management permissions. PvP, theft, unilateral demolition, and the exact authority each brother has over the other's people are not explicitly decided.

Shared visibility is confirmed. Universal control over every shared object is not implied by visibility. Define permissions before implementing conflicting commands or destructive construction actions.

### 6.7 Player and NPC survival needs

Food and drinkable water are necessities for staying alive, not merely optional bonuses or crafting ingredients. Apply this rule to players and ordinary NPCs. The designated essential starter NPCs can remain hungry or thirsty in the fiction, but cannot die from those conditions.

Specify shared principles and any deliberate player/NPC differences for consumption, carrying and storage, direct use of a water source, access to supplies, and shortage consequences. Exact hunger/thirst meters, drain rates, warning stages, starting needs, contamination, purification, preservation, and recovery are open. The existence of a river does not establish an abundant source of safe drinking water.

The first survival loop must work with the untrained dagger-only start. Finding and using basic sustenance must not require equipment or mastery that the player cannot yet acquire. Test urgency and viable responses together. Essential-NPC protection is not permission to make food and water freely available or to protect all residents.

### 6.8 Gold and economic scarcity

Gold remains the currency and is very scarce. New players receive none at creation. Fame, recognition, or character advancement does not imply an automatic gold payment.

Audit stock starting money, creature loot, quest rewards, vendor inventories and cash, repeatable sales, treasure, and replenishment. Early access to gold must not defeat scarcity by allowing the player to buy good armor, plate, quality weapons, or unlimited sustenance. Exact sources, quantities, prices, restock behavior, and sinks remain open.

Proposed economic direction: connect the availability of supplies to the world's actual recovery and scarcity. Money can facilitate exchange, but a starving encampment should not function as an unlimited stocked shop. Preserve crafting and useful labor as meaningful activities without allowing a trivial production/sale loop to flood the game with gold.

## 7. Construction and strategic site selection

### 7.1 Long-term requirement

Support player-chosen community locations and eventual full construction freedom. The fixed refugee arrival point is a special starting condition, not a template requiring every later haven to occupy a predefined hub.

Location should create real tradeoffs. Proposed factors include water, food production, wood and stone, road exposure, distance to other refuges, defensible approaches, escape routes, and proximity to corruption or demonic strongholds.

### 7.2 Recommended first construction scope

Use a modest catalog of placeable shelters, beds, storage, workstations, camp equipment, and defensive pieces on valid terrain. This provides early choice of location while more extensive wall, floor, roof, and multi-level construction is developed later.

The exact MVP catalog is open. Earlier suggestions to begin chiefly by repairing fixed structures are superseded where they would restrict all new communities to preset locations. Repairing authored ruins remains useful optional content.

### 7.3 Construction lifecycle

Represent player structures as persistent entities or an equivalent mutable system with placement, ownership, health/condition, repair, destruction, and salvage semantics. Do not permanently bake destructible player structures into the base map without a deliberate replacement strategy.

Define support and placement checks for terrain, collision, reachable interiors, doors, supplies, and NPC navigation. Freedom of location does not require allowing geometry that makes people or enemies unable to interact with a camp.

Appropriate attackers should have credible interactions with fortifications. Exact wall damage, siege equipment, climbing, tunneling, flying, and portal placement are future design choices, not assumed abilities of every enemy.

### 7.4 Destruction and rebuilding

Player-established resistance can be completely destroyed. Preserve the consequences and allow rebuilding from what remains under the agreed recovery rules. Proposed remains include ruins, damaged workstations, salvage, abandoned goods, displaced residents, captives, and hostile occupation.

Do not instantly restore a destroyed community because its owner logs in. Protection of the starting camp beyond the confirmed essential-NPC survival exception, and the recovery route after widespread destruction, remain open in Section 16.

## 8. Demonic threats, corruption, and assaults

### 8.1 Confirmed demonic diversity

Demons have different forms and abilities with different effects on the world. Preserve these user-supplied directions:

Their predation has explicit motives: demons hunt people for food and slaves; human cultists hunt people for sacrifice and worship of demon gods. These motives explain hiding, missing people, captives, threatened routes, and the dread of being discovered. Specific capture, transport, feeding, and ritual mechanics remain to be scoped.

| Role | Confirmed concept | Proposed pressures and responses |
| --- | --- | --- |
| Corrupter | A demon worshipped by radical human fanatics. | Cult activity, corrupted sites, rituals, collaborators, captives, and disruption of human resistance; investigation and interference can weaken its influence. |
| Plague and undeath power | A demon that raises the dead and causes plagues. | Outbreaks, dangerous remains, undead forces, contaminated areas, treatment, burial practices, and confronting the source. |
| Portal-opener | A demon skilled at opening portals to hell that release legions of lesser demons. | Enemy buildup, raids, supply pressure, breach defenses, and attempts to close or weaken the portal. |

The role names are descriptive working terms. Specific bosses, names, statistics, faction structures, and full implementation order remain open. Restrictions on player magic do not prohibit supernatural demons, mutated cultists, or empowered hostile humans.

### 8.2 Cultist ascension and gifts

Cultists can ascend to demonhood through terrible acts against humanity. Demon gods can also grant mutations or transform followers into abominations as gifts. These are confirmed parts of the enemy lore.

Do not turn those outcomes into a guaranteed linear rank ladder. A cultist need not receive a mutation, then become an abomination, then inevitably become a demon. The conditions, patron choices, rarity, reversibility, and relationship between those outcomes remain open. A monstrous transformation can be treated as divine favor by the cult even when other humans regard it with horror.

Proposed gameplay uses include differentiated cultist enemies, signs of past atrocities, dangerous ritual sites, and opportunities to rescue intended victims or disrupt an emerging threat. Which of these becomes an MVP mechanic is a scope decision. Preserve the lore even if the first implementation uses only a small enemy roster.

This does not authorize player demonhood, mutation farming, a cultist starting class, or demonic skills in the MVP. Future player supernatural paths remain subject to the separately agreed story and progression rules.

### 8.3 Lesser enemy concepts retained from discussion

- **Ash imps:** proposed opportunistic scavengers that steal or disturb supplies, harass isolated people, and may retreat when confronted.
- **Cinder hounds:** proposed threats to exposed travel and escorts of injured people.
- **Blight tenders:** proposed enemies that maintain corruption around useful land, giving the player a practical reason to remove them.

These names and behaviors are proposals, not a required finished roster. Different enemy roles should affect decisions about routes, equipment, rescue, and defense. The first implementation can use a small set of roles and valid placeholder assets while custom art is developed.

### 8.4 Corruption as a changeable condition

The user requested areas of corruption and spreading influence. Proposed gameplay consequences include degraded food or water, altered travel risk, enemy attraction, damaged productivity, and conditions that make habitation difficult.

Destroying or suppressing a source can reduce pressure. Recovery can require clearing blight, repairing infrastructure, obtaining supplies, and bringing people back. Use a few connected areas or cells initially rather than assuming every tile needs its own active simulation.

Save the authoritative state of corruption. Reconstruct effects and audio from that state. A restart must not cleanse the world or recreate a destroyed source.

### 8.5 Assault behavior and consequences

Attacks should have understandable sources and persistent outcomes. Proposed sources include breaches, occupied locations, and regional demonic strongholds. Human hunting is confirmed: demons seek food or slaves and cultists seek sacrifices. A raid may also take supplies, and a larger assault can destroy or occupy a refuge. Detailed outcomes must follow the implemented scope rather than assuming every attack has a complete capture or ritual subsystem.

Proposed outcomes include damaged defenses, burned crops, lost provisions, injuries, deaths, captives, evacuation, scattered refugees, and hostile occupation. Everyone encounters the same resulting state.

Scouting, sightings, activity along roads, and visible buildup can communicate danger. Successful defense or destroying an attacking force should have a meaningful effect on pressure. Exact warning times, recovery windows, and escalation rules require balancing; they are not guarantees of safety.

### 8.6 Offscreen and offline resolution

Communities can be attacked while the owner is absent and another human is connected. Their actual residents, equipment, provisions, structures, location, and standing orders must influence the outcome.

A future lightweight distant-conflict model may be useful. If used, it must respect the same capabilities and constraints as nearby encounters. Do not make observation itself grant invulnerability or cause an arbitrary defeat. Record enough aftermath for players to understand what happened.

For the compact MVP region, begin with a bounded implementation that can be measured and explained. Large continuously simulated armies are not an assumed capability or a first-milestone requirement.

## 9. Player death, corpses, and safe return

### 9.1 Explicit gameplay requirement

The user's intended rule is full carried-item loss followed by a safe respawn. Specify it directly rather than saying only that death should be standard Ultima Online behavior.

Recommended exact implementation contract:

1. At death, create a corpse at the death location containing all actual equipped and carried gameplay possessions, including carried currency and nested bag contents.
2. Return the same persistent character alive at a valid safe spawn. Preserve identity and learned progress; specific additional stat penalties have not been requested.
3. Possessions stored elsewhere remain at those locations and are subject to the fate of those locations.
4. Corpse recovery, loot permissions, respawn delay, and expiry duration follow explicit project rules and the paused world clock.
5. If a preferred safe spawn is unavailable, use the agreed fallback. Do not respawn into an occupied or lethal location merely because its coordinates were once safe.

The all-carried-possession scope and safe respawn are confirmed. Skill retention and the exact recovery details above are proposed clarifications consistent with that intent, pending final specification.

The new-character dagger is an ordinary carried possession under this rule. It is not automatically blessed, retained, or replaced after death. Any post-death aid must be specified separately and must not become an unrequested source of free weapons, food, water, or gold.

### 9.2 Differences from stock behavior

Current UO can retain blessed or insured items [T15]. ModernUO also has item-retention rules and player/newcomer exceptions; its ordinary death path creates a corpse and changes the player into a ghost rather than universally performing automatic safe resurrection [T12][T13][T14].

Audit and override these behaviors so protected flags do not accidentally preserve gameplay inventory. Keep engine bookkeeping objects, character metadata, cosmetic/system layers, and the backpack root structurally valid; those are not loopholes for retaining actual carried possessions. A bank box is not carried inventory.

Order matters: place the corpse at the death site before moving the character. Preserve save consistency across corpse creation, transfer of possessions, and respawn so interruption cannot duplicate equipment or erase it unexpectedly.

### 9.3 Player respawn and future holy powers

Player respawning is a game mechanic. It does not automatically establish that ordinary human characters or NPCs can learn resurrection magic in the MVP. The relationship between this mechanic and the setting's cosmology remains open.

## 10. Survivor creation, meaningful progression, and initial combat

### 10.1 Initial boundary

Keep player-accessible abilities mundane at launch. Do not allow stock Magery, Chivalry, Necromancy, demonic powers, magical starting equipment, scrolls, trainers, or rewards to bypass this restriction. Audit apparently mundane systems for supernatural actions, such as any inherited resurrection ability.

Demons, empowered hostile cultists, mutations, abominations, and their supernatural effects remain part of the setting. Ordinary friendly NPC clergy can provide care, organization, and comfort without possessing reliable divine powers.

### 10.2 Confirmed Survivor starting experience

MVP character creation offers Survivor as its only class. The character is a nobody peasant, with no established fame, glory, renown, or special standing. Remove selectable combat, crafting, magical, and advanced profession templates from the player flow. There is no starting skill allocation, stat allocation, or background package that grants a developed build. Appearance and naming choices can remain, subject to the setting.

Grant exactly one dagger as starting gameplay gear. No armor, additional weapon, profession tools, food, water, gold, potions, or other supplies are included. Any appearance-only peasant clothing is a presentation decision to document and must not quietly grant armor or other gameplay benefits. Engine-required bookkeeping objects and a valid container root are not permission to insert a starter kit.

Start all player-trained skills at zero and award no earned stat advancement at creation. Survivor is a starting condition, not a permanent exclusive skill tree. A player can later combine mundane disciplines according to their needs and interests without choosing another class or recreating the character.

**Starting attribute representation is an implementation question, not a license to grant progression.** The owner's requirement is “no stats or skills at start.” Exact raw Strength/Dexterity/Intelligence values, their presentation, and base resource formulas have not been specified. A proposed representation separates minimum human functionality from earned advancement: zero earned stat development, while basic health, movement, stamina, carrying, and interaction remain usable. If a nonzero engine baseline or independent base resource value is necessary, document it explicitly and apply it equally. Do not silently accept stock starting allocations, profession bonuses, or unexplained trained stats. Do not blindly zero fields in a way that makes the character unable to act.

The fresh Survivor must be able to enter the actual survival loop: obtain basic supplies, use simple equipment, attempt appropriate introductory crafting or repairs, help refugees, and contribute to basic safety. Exact recipes and success rates remain balance work. Basic participation must not require hours of preliminary practice, staff-granted skills, or a high-stat template.

Enforce the resulting creation state on ModernUO as well as in TazUO's presentation. Hiding a profession or allocation screen alone is insufficient. Normal player accounts, alternative creation routes, and submitted creation values must all produce the intended Survivor state. Administrative test characters must remain distinguishable from ordinary starts.

### 10.3 Confirmed progression philosophy

Stats and skills develop during the game. Progression should reflect the activities a character meaningfully undertakes while surviving, gathering, crafting, exploring, rescuing, building, maintaining defenses, and fighting. This preserves the open-build goal and lets a character's capabilities reflect the life they have led.

The first session must already contain worthwhile choices and consequences. Beginner activities, rescue opportunities, useful work, and appropriately scaled threats belong in the starting region. Higher capability can broaden options, improve reliability, or permit more demanding work; it must not be the admission requirement for all meaningful play. Avoid designing a compulsory max-skill or max-stat preparation phase.

The owner explicitly rejected the familiar behavior of repeatedly spamming actions to farm advancement. Meaningless repetition, trivial target abuse, and manufactured loops must not be effective paths to farming either skills or stats. This requirement concerns the behavior and incentives of advancement, not only whether an action is performed by a macro.

Repeated useful work is still part of survival. Cooking genuinely needed food, supplying an encampment, producing usable equipment, and repairing damaged defenses can naturally repeat. Anti-farming rules must not make those activities pointless or prohibit the player from remaining a crafter, gatherer, or defender. An action may continue to produce its ordinary useful result even when it no longer qualifies for advancement. Whether a repeated useful action also teaches must follow the explicit progression policy.

### 10.4 Proposed advancement model and anti-farming controls

The philosophy above is confirmed. Its numerical and mechanical implementation remains open. The earlier idea of use-based improvement, with instruction and discoveries opening techniques, remains a proposal; it must not be read as approval for unrestricted gains on every action.

Candidate mechanisms to evaluate together:

| Proposed mechanism | Intended purpose |
| --- | --- |
| Contextual eligibility | Award learning for meaningful activity in the world, with a defined reason the action can teach. Client button presses alone are not learning events. |
| Appropriate challenge or relevance | Let introductory activities teach new Survivors; reduce or remove advancement from trivialized tasks. Safe, useful work can qualify without requiring every player to fight or seek lethal danger. |
| Diminishing or exhausted gains from artificial repetition | Prevent repeatedly farming the same easy action, target, or manufactured condition. The scope and recovery rule must be specified rather than hidden. |
| Outcome and event deduplication | Prevent a replayed completion, repeated handler, reconnect, or save/reload from awarding the same learning twice. |
| Instruction and discoveries | Offer coherent opportunities to learn techniques or deepen a chosen discipline without replacing open builds with compulsory class tracks. |

Examples that the chosen model should evaluate include repeatedly cycling an unchanged item through crafting/salvage purely for gains, arranging harmless combat or self-inflicted injury solely for skill/stat growth, and repeating trivial interactions after their learning value is exhausted. These are design test cases, not claims that every such loop already exists in our game.

Keep ordinary production and action success separate from advancement eligibility. A player whose practice no longer teaches should still be able to gather, craft, cook, repair, or defend according to the normal gameplay rules. Make lack of advancement understandable in the interface without making players discover a hidden optimal grind.

Do not silently introduce daily XP quotas, login streaks, mandatory task rotation, fixed real-time progression gates, or an achievement-only model. None has been approved. Do not require players to kill enemies to advance every peaceful discipline. Any retained learning or repetition state must persist as required and respect the world pause; relogging or restarting must not reset it into a farming opportunity.

Open decisions include eligible activities and outcomes; whether meaningful failed attempts can teach; stat-to-activity relationships; gain rates; repetition scope; caps; respecialization; learning feedback; and the numerical starting baseline. Record the selected policy before balancing it.

### 10.5 Proposed initial disciplines

Melee weapons, ranged weapons, defense, first aid, medicine, tracking, gathering, cooking, crafting, construction, maintenance, and practical survival are appropriate candidates. The latest opening proposal also introduces hiding and sneaking as mundane survival behaviors. Their mapping to named skills remains open. Exact disciplines, names, numbers, caps, and progression rates remain open.

Preserve open development across mundane disciplines. Future exceptional callings should add choices and commitments without requiring a conventional fixed class or a complete character reroll. The difficult future Hallowed journey remains a separate requirement, not a generic shortcut to maximum ordinary stats or skills.

NPC militia training remains the system described in Section 6.5. The player anti-farming requirement does not cancel autonomous NPC training or redefine it as player action spam.

### 10.6 Combat design proposals

Prefer small encounters with distinct enemy roles, useful terrain, preparation, readable danger, resource consequences, and viable retreat. Rescue, escort, holding an escape route, recovering supplies, and stopping a corruption source can give fights a purpose.

The precise balance between positioning, target selection, active abilities, stamina, timing, companion coordination, and equipment is unresolved. Test these qualities in the first playable encounters before specifying a large combat catalog.

For the proposed first food expedition, the fresh Survivor must be able to approach supplies and withdraw through an understandable avoidance route without defeating the village's lesser demon or clearing its minions. Basic concealment and cautious movement must be viable before trained Hiding/Stealth mastery. Do not grant temporary trained skills, make the player grind first, or assume unconditional disappearance in front of enemies. Exact detection, cover, movement, pursuit, and feedback rules remain proposed and require playtesting.

### 10.7 Equipment scarcity and late access to quality gear

Plate armor and good weapons and armor are scarce and rare, and the player must not obtain them until much later. Initial equipment progression uses scraps, salvage, and crude or improvised gear. This applies to the world economy and acquisition routes, not only the starting inventory.

Proposed early examples include damaged tools repurposed as weapons, crude wooden implements, improvised protection, and usable fragments recovered from ruins. The exact catalog is open. These examples do not grant anything beyond the single starting dagger.

Audit every route to equipment: placed world objects, containers, creature and cultist loot, guards and other NPC inventories, vendors, crafting recipes, rewards, and inherited treasure systems. Good weapons and plate must not leak into the starting zone through ordinary stock UO content or a tiny but accessible early drop chance. Starting peasant guards carry pitchforks and torches.

Define later acquisition requirements through a coherent combination of access, supplies, infrastructure, knowledge, and hardship. Specific requirements and whether a rare item is recovered, restored, crafted, or traded remain open. A universal maximum-skill gate is not a substitute for designing the progression. The player must have a useful and enjoyable early game with crude equipment.

Quality equipment should remain valuable after it becomes obtainable. Exact durability, repair, loss, and replacement rules are balance decisions. Full carried-item loss on death still applies; late equipment is not implicitly insured or protected.

### 10.8 Earned status and recognition

The player starts without fame or renown. Glory, respect, trust, reputation, and recognized capability must come from hardship and consequential actions. Any numeric reputation model, faction distinctions, titles, thresholds, and relationship effects remain open.

Rescuing people, sustaining a holdout, surviving a difficult expedition, or protecting others are candidate foundations for recognition. They are proposals, not a fixed reward checklist. Avoid granting automatic heroic authority at arrival or equating recognition with a mandatory payout of scarce gold. Fame, glory, and renown do not require three separate meters merely because all three words were used.

## 11. Later magic, the Hallowed, and angels

### 11.1 Confirmed expansion direction

Let humanity struggle before angels and paladin-like powers become involved. Later supernatural progression should arrive through story development. Holy power in particular must require a difficult personal journey and should be a recognizable achievement.

Potential later strands include a broader magic storyline and a death-related or necromancy-inspired discipline. Their forms, morality, costs, and relationships to demons or angels remain open. They are not MVP player abilities.

### 11.2 The First Light concept

**The First Light** is a proposed expansion title, not an established organization, person, or metaphysical force.

The proposed early era is one in which the heavens are silent. Faith persists through ruined shrines, banners, chapels, clergy, and ordinary acts of care. People can disagree about abandonment, judgment, testing, or the meaning of the catastrophe. The story does not need to settle those beliefs immediately.

A proposed turning point: during the evacuation or defense of a battered holdout, a survivor carries an old relic to the barricade to give people courage. For the first time it answers. The event leaves witnesses, a changed place, and a reason to seek lost sanctuaries.

The first miracle can become shared world history. That does not grant every character divine power. Later arrivals can encounter witnesses and sites while undertaking their own demanding progression.

The release date, trigger, eligibility, world milestones, and whether the event is unique or repeatable remain open. Do not require an arbitrary number of real-world months without a decision.

### 11.3 Angels

Proposed first appearances include a wounded messenger, a guardian holding a breach closed, or an angel bringing knowledge of a greater threat. Their presence should feel momentous and change what humanity believes possible.

Angelic involvement can create opportunities to reclaim previously unreachable territory. Humans still organize expeditions, provision communities, maintain defenses, and hold recovered ground. Angels should not automatically resolve all survival and resistance systems.

### 11.4 Current holy terminology and alternatives

| Calling or title | Discipline | Status and tone |
| --- | --- | --- |
| **The Hallowed** | **Covenant** | Preferred working bundle proposed in discussion. The user subsequently used Hallowed when describing later progression. Covenant remains a proposed discipline name. |
| Oathbearers | Benediction | Retained alternative emphasizing duty, sacrifice, and responsibility. |
| The Dawnsworn | Consecration | Retained alternative emphasizing hope after darkness. |
| The Anointed | Invocation | Retained alternative emphasizing divine recognition and entrusted power. |

**The Hallowing** is the proposed name for the ordeal of becoming Hallowed. Keep it distinct from the title of the people, the name of the discipline, and the title of the expansion. These words should not silently become unrelated factions or entities.

Paladin remains useful descriptive shorthand, but the user requested a setting-specific identity. Do not simply rename the stock Chivalry skill and consider the journey complete.

### 11.5 Proposed demanding journey

Retain the following outline as a proposal for the later path:

1. **Establish a consequential history.** Risky rescues, sustaining endangered people, and responsibility during loss can make witnesses recognize an aspirant. Begin recording meaningful deeds in the base game so later stories can acknowledge them.
2. **Recover a lost path.** Follow understandable clues through ruined sanctuaries and dangerous territory to find knowledge, relics, or surviving instruction.
3. **Endure an ordeal of responsibility.** Protect vulnerable people or complete a costly obligation under danger. One proposed example involved extracting captives from a desecrated sanctuary while an enemy hunted the group, making route choice, supplies, injuries, and companions matter.
4. **Enter the Covenant.** A commitment, consecration, and first manifestation open the discipline. Further learning and accomplishments unlock deeper capabilities.

The exact deeds, prerequisites, oath, trials, failure rules, resource costs, and abilities remain open. Rarity must express the substantial undertaking the user requested. A recommended design is a path available to qualified aspirants but difficult to complete, rather than a limited number of server slots claimed by the first players.

Recommended continuity rules: keep the path achievable without a mandatory human party; allow different viable builds and prepared NPC assistance; preserve completed accomplishments; let the death of a mentor change the route through disciples, writings, or another difficult source of knowledge instead of accidentally deleting the entire progression path.

### 11.6 Proposed holy capabilities and roles

Concepts previously discussed include protective vows, restoration of wounds or demonic afflictions, judgment against infernal enemies, consecration of ground, and sanctuary rites. These are future concepts, not an approved spell list.

An earned calling could support armored defenders, traveling healers, hunters, or craftsmen producing consecrated equipment. Exact overlap with other disciplines and equipment requirements remain open.

One retained character arc is a frightened chaplain rescued early, who spends the initial era binding wounds and caring for people, and much later becomes capable of consecrating a bastion. Clerical occupation alone must not automatically grant powers; the arc should have its own earned development.

## 12. Technical foundation and recommended architecture

### 12.1 Responsibilities

ModernUO is the authoritative server foundation. TazUO is the client foundation for rendering, input, presentation, and compatible communication. Our survival, rescue, community, corruption, construction, assault, character-creation, and progression rules are custom work built on those foundations [T1][T2].

TazUO originated from ClassicUO and now follows its own development path. Its documentation includes a ModernUO example for a custom map-area interface control [T2][T30]. This supports the choice but is not proof that our selected builds or custom systems have already been tested together. Client scripts and interface displays must not become the authority for survivor needs, gains, resources, reputation, or world outcomes.

Keep the project usable as a local/private server and client arrangement. The eventual hosting machine, operating system, repository location, network arrangement, and available asset paths remain to be established. The private two-human target does not imply public-server scale or infrastructure as an initial milestone.

### 12.2 Versions and reproducibility

Inspect and pin a tested ModernUO release/commit, TazUO release/commit, required SDK/toolchains, UO data/protocol baseline, and custom asset/map revision. TazUO's application version, its configured UO client version, and the runtime/toolchain versions are separate identifiers. Record the combination that builds and connects, and distribute the same custom asset package to both players [T5].

Use the current Modern TazUO release line as the starting candidate; the project distinguishes it from its Legacy line [T31]. The research sources describe upstream behavior, not a pinned implementation already proven for Bastion. Do not assume that every ClassicUO plugin, setting, patch, or future feature is interchangeable with TazUO.

Create separate development saves, preserve upstream history, and document build, launch, connection, shutdown, backup, and restore steps. Use a clean development world for the custom baseline; do not assume deleting source or spawn files removes instances already stored in a save.

### 12.3 World data model

Recommended persistent entities and relationships include character identity, learned skills and earned stats, any chosen progression-eligibility state, earned reputation, survivor identity, designated essential-NPC protection, player/NPC food and water needs, community membership, job and militia assignments, provisions and equipment, scarce currency, constructed objects and condition, refugee groups, threat sources, active assaults, corruption areas, important world events, and the gameplay clock.

A refuge must have a position and territory/claim representation that can be created at a player-chosen location. Avoid a schema that only permits named fixed hubs. Keep character-local journals and personal rewards distinct from shared world outcomes.

Use stable identifiers, versioned schemas, and appropriate migrations or aliases once a save matters. Preserve references among NPCs, communities, structures, stockpiles, and events. ModernUO provides serialization mechanisms for entities and global systems; our particular state and lifecycle rules must be implemented [T11].

Initialization must be safe to repeat. A restart, deployment, or content-bootstrap retry must not recreate rescued people, duplicate a stockpile, reopen a cleared breach, or restore demolished structures.

### 12.4 Explicit gameplay clock

Implement a consistent authoritative gameplay-time policy. Audit inherited expiry calculations and gameplay timers as well as new systems. Pausing only a new world manager does not establish that all stock timers have stopped.

Persist the gameplay clock and remaining durations or equivalent event state. Recreate transient timers, effects, and sound from authoritative saved state. Keep administrative saving and connection handling independent from the simulation pause.

Include thirst and any time-dependent advancement eligibility in the audit. A pause or restart must not grant unplayed learning, refill hunger/thirst, reset repetition controls into a farming opportunity, or replenish scarce stockpiles and currency.

### 12.5 Simulation and performance

Begin with two real clients, a small survivor population, and a bounded encounter population. Specific population counts are planning targets to establish, not verified capacity guarantees.

Detailed nearby behavior and lightweight distant state may later be useful. Measure movement, pathfinding, AI, saving, and construction updates before expanding population or army size. Preserve consistency between observed and unobserved outcomes.

### 12.6 Map and asset pipeline

Use coherent terrain, statics, index, art, tile metadata, animations, and client data. Matching visuals alone do not establish matching server collision or passability. Preserve compatible map slots and identifiers while replacing original geography [T3][T4][T5].

TazUO's asset loaders still expect compatible resource structures, including tile metadata and skill data [T16][T17]. Its source paths retain ClassicUO names; those directory names do not mean that the selected client is still ClassicUO. A new map does not automatically eliminate all UO asset dependencies.

TazUO supports PNG/BMP replacements for interface graphics, static/item/world art, and land tiles [T28]. This can simplify visual iteration, but does not author geography, collision, or a complete creature animation set. Its animation loader still consumes compatible UO animation resources [T32].

CentrED# and UOFiddler were identified as potential map and asset tools [T20][T21]. The exact pipeline and availability of suitable data are open. Prove one custom map area and one imported custom visual asset early, then document reproducible processing.

The user wants custom sprites and models. With the selected isometric client, a proposed way to use 3D models is to render them into the sprite/animation formats the client expects. Native arbitrary 3D model rendering is not an established capability or an MVP requirement. Validate directions, frames, scale, offsets, transparency, and equipment presentation for the selected pipeline.

Current reviewed TazUO source supports custom sound assets and distance-based sound playback foundations; ModernUO exposes sound events at world locations [T18][T19][T22]. Build our regional ambience logic on top and test the chosen client build. Cinematic occlusion, stereo positioning, reverb, and seamless long loops were not established as ready-made features.

TazUO's XML gumps and visual editor can help create custom interface windows [T29]. Proposed survival, refugee, stockpile, and holdout panels still require our own presentation work and server-supplied state. Existing XML character-stat placeholders do not automatically expose new hunger, thirst, threat, or community data.

### 12.7 Character creation and advancement integration

Implement the Survivor contract on the server and in the chosen client's creation flow. Current ModernUO creation code applies profession templates, validates stock starting allocations, and handles initial equipment. Its current stat validation falls back to 10/10/10 for invalid allocations, and its skill-allocation validation expects totals of 100 or 120 [T7]. Simply submitting zeros or hiding a client screen will not establish Bastion's intended start.

Audit normal-account creation, profession overrides, submitted skills/stats, starting inventory and currency, fame/standing, race or expansion bonuses, and staff-only setup separately. Verify an ordinary new character with only the dagger and the explicitly documented functional baseline. Do not validate the opening solely with an administrative character.

Separate success/failure checks for gameplay actions from eligibility to gain skills or stats. Current ModernUO SkillCheck has a low-skill branch that calls Gain before the normal AllowGain check; it also has a separate legacy stat-gain route. Setting the total skill cap to zero makes CheckSkill return false, so that is not an acceptable general way to prevent training spam [T33].

Audit every relevant advancement route in the pinned source: ordinary checks, low-skill gains, alternate stat-gain modes, direct awards, trainers, scripted rewards, and inherited progression helpers. Route player advancement through the chosen policy while preserving normal action results and the separate NPC militia-training design. Disabling client macros or configuring one anti-macro switch does not prove that all farmable skill and stat gains are controlled.

Persist any eligibility or deduplication state the selected model needs. Use the world-time policy for timed state, and document gain eligibility and rate decisions before tuning. These are implementation requirements and known integration risks, not completed code changes.

**Beginner concealment integration:** current ModernUO Stealth requires the actor to be hidden and to have trained Hiding of at least 30, 50, or 80 depending on enabled era rules [T34]. Lowering the later Stealth success roll alone does not remove that prerequisite. Hiding itself uses skill checks, combat/line-of-sight restrictions, and possible house-related bonuses [T35]. Audit ordinary-player movement/reveal behavior as well [T14]. These inherited rules do not by themselves establish a viable zero-trained-skill food-run tutorial.

Define the beginner hiding/sneaking contract separately from later mastery, then adapt the selected engine paths and encounter layout to meet it. Keep skill values truthful and unchanged by tutorial shortcuts. The engine's Hidden state is a technical representation, not automatically a spell; the intended ordinary concealment must have comprehensible limits. Repeated hide/unhide attempts, movement ticks, and food-task callbacks must pass the same no-spam advancement policy [T33]. Test with a normal player account.

## 13. Removing the stock setting and conflicting behavior

The intended result is our world and our rules. Use selective replacement and cleanup rather than deleting the engine or all of UOContent. UOContent includes reusable foundations as well as stock quests and setting-specific content [T6].

| Area | Treatment |
| --- | --- |
| Networking, movement, rendering, targeting, persistence | Retain useful foundations and extend where required. |
| Inventory, equipment, crafting, containers | Reuse useful components; revise recipes, resource rules, acquisition, and behavior. |
| Original geography, regions, population, quests, destinations | Replace or exclude from the active custom world. |
| Stock resurrection, item retention, trainers, spells, rewards | Audit against the explicit MVP rules, dagger loss, and ordinary-player progression. |
| Vendors, replenishment, resource harvesting, storage, currency | Preserve scarce food, drinkable water, and gold; prevent unlimited supply or easy money loops from bypassing the intended economy. |
| Loot, placed equipment, rewards, and crafting access | Enforce crude early equipment and late, rare access to good weapons, armor, and plate across every acquisition route. |
| Starter guards and essential NPCs | Use frightened peasants with pitchforks/torches; apply permanent survival only to explicitly designated starter identities. |
| Guards, protected regions, housing safety, repairs | Replace with rules supporting actual defenders and destructible player resistance. |
| Teleportation, recall, gates, travel items | Audit player access so travel, escorts, and supply movement remain meaningful. Generic administrative capabilities can remain. |
| Character creation, interface labels, skill presentation | Show Survivor only; remove stock allocation/templates and grants; retain zero trained skills/earned advancement, no starting reputation, and the dagger-only inventory. Keep client/server identifiers coordinated. |
| Skill gain, stat gain, training, and progression rewards | Enforce meaningful progression and prevent spam farming without disabling ordinary useful actions or closing open builds. |

### 13.1 Verified integration traps

- **Character creation:** current source contains stock starting cities, allocations, profession equipment, currency, and Chivalry-related items. Replace these with the fixed hidden encampment and Survivor contract; see Section 12.7 [T7].
- **Advancement:** low-skill, regular, and alternative stat-gain paths need coordinated treatment. Anti-macro settings alone do not establish the no-spam requirement, and action success must remain functional [T33].
- **Regions:** region data is separate from map terrain. GuardedRegion can still prohibit housing after its guards are disabled. Supply our region definitions and types [T8][T9].
- **Startup content:** enabled ML quest initialization can generate stock quest content. Avoiding original spawn imports alone is insufficient; audit Configure/Initialize and equivalent entry points [T10].
- **Map registrations:** preserve compatible reserved/internal definitions while replacing what players can visit. Current loaders contain legacy map assumptions [T3][T4].
- **Death:** stock protected-item and newcomer behavior can contradict full carried-item loss [T12][T13][T14].
- **Feature selection:** era settings and feature flags are controls, not a guarantee that all unwanted source, instances, startup behavior, or assets are gone. Changing an era also affects other mechanics [T23][T24].

### 13.2 Cleanup sequence

Establish a working baseline, replace world initialization, disable incompatible behavior, prove the custom gameplay loop, and then remove verified unused source in manageable groups. Check compile-time references, registration hooks, assets, and save compatibility together. Recheck fresh startup and representative save loading after meaningful removals.

## 14. Implementation milestones and acceptance criteria

These milestones are a proposed delivery sequence. The confirmed requirements remain the destination; scope reductions must not quietly replace them with fixed settlement hubs, personal copies of the world, magical or well-equipped starters, unrestricted training spam, or an already prosperous refuge.

### M0. Documentation and foundation

- Create the maintained documentation set and decision log.
- Resolve practical environment and asset access.
- Pin a server/client/toolchain/data combination that builds and connects.
- Run two TazUO clients against one private ModernUO world and verify ordinary world saving.
- Specify the functional starting baseline, first advancement policy, and essential starter-NPC roster without treating their currently open details as previously approved.
- Record actual setup and validation results.

### M1. Controlled custom starting area

- Load a small original terrain/scenery package with matching client/server dimensions.
- Create the fixed hidden encampment, its desperate inhabitants, and frightened peasant guards with pitchforks and torches. Apply permanent survival to the designated essential starter NPCs.
- Implement ordinary Survivor-only creation with no learned skills, earned stat advancement, fame, gold, or starter kit; give the single dagger and a documented functional baseline.
- Replace stock start locations, active regions, unintended content generation, equipment/money grants, and incompatible player progression.
- Validate movement, collision, basic interaction, mundane combat, one original animated creature, and a custom visual asset pipeline.
- Make a first food/water and useful-work loop playable at the actual untrained start, and demonstrate one legitimate advancement path plus one rejected spam loop.
- For the latest proposed opening, place the desperate camp in the concealed forest chapel, add the NPC food request and village warning, and prove a beginner avoidance route to supplies outside the commander's territory.

### M2. Persistent rescue and a player-chosen encampment

- Place a small set of construction objects at a valid player-selected site.
- Rescue one named survivor, escort or otherwise deliver them, and assign a useful role.
- Store scarce food, drinkable water, and other shared supplies with persistent membership/work and needs state.
- Observe the same survivor from both connected clients.
- Save, stop, reload, and repeat initialization without duplication or loss of state.

### M3. Independent defense, training, and consequences

- Train and equip a small militia group.
- Introduce one source of demonic pressure and an assault.
- Keep the community operating while its owner disconnects and the other player remains online.
- Resolve defense, damage, casualties, and recovery according to the implemented rules.
- Verify a loss case as well as successful defense; save and reload the aftermath.
- Keep protected starter identities alive while preserving ordinary loss elsewhere. Protection must not spread through membership or recruitment to other NPCs.

### M4. Complete the MVP loop and tune it

- Verify full carried-item loss and safe player respawn.
- Verify the empty-world pause across all active gameplay systems and across server restarts.
- Pause and resume an assault without resetting it.
- Tune provisions, training, pressure, and endurance toward the agreed absence target.
- Playtest rescue, provision, build, defend, lose, recover, and reclaim as one loop.
- Tune meaningful skill/stat development, basic food/water access, crude gear, and scarce gold together. Verify that the core loop is worthwhile before mastery and that early routes do not leak late equipment.
- Check representative manual and automated action loops, legitimate repeated work, and save/reconnect behavior under the chosen progression policy.

### 14.1 MVP scope recommendation

One compact authored region, the fixed hidden encampment, a dagger-only untrained peasant start, a small build catalog usable at player-chosen sites, a handful of survivors with an explicit essential-NPC subset, meaningful mundane progression, food/water survival, scarce gold and crude equipment, peasant militia, a small enemy roster, and one complete demonic threat/assault implementation form a useful first complete slice.

The portal-opening role is a proposed first threat implementation because its source, attackers, and interruption are easy to communicate. Preserve the other archetypes in architecture and design; do not imply all three are already implemented. Exact first-release inclusion remains a scope decision.

### 14.2 Acceptance checklist

| ID | Observable result |
| --- | --- |
| A01 | Ordinary character creation offers only Survivor and produces an unknown peasant at the fixed hidden encampment, with one dagger, no other gameplay gear/supplies, no gold, and no earned fame or renown. |
| A02 | Both TazUO clients show the custom terrain and scenery consistently with server collision and movement. |
| A03 | The intended custom world starts without unintended UO quests, destinations, population, or player-accessible supernatural acquisition routes. Hostile cultist powers remain allowed. |
| A04 | Either brother can play alone and make meaningful progress from the fresh untrained start without prior skill grinding or staff boosts; both can cooperate in the same world. |
| A05 | A named survivor rescued by one player appears exactly once at the correct location for the other player. |
| A06 | Simultaneous or repeated rescue interactions cannot duplicate the survivor or award contradictory world outcomes. |
| A07 | A valid player-selected construction site works without requiring a predetermined settlement hub. |
| A08 | Residents can reach and use their assigned work areas, equipment, and provisions. |
| A09 | Militia training, equipment, and supply changes persist and materially affect defense. |
| A10 | With the owner offline and another player online, the community continues working and can suffer damage or destruction. |
| A11 | With no humans online, consequential gameplay state and remaining durations do not advance. |
| A12 | Restarting an empty world does not apply unintended offline catch-up, regenerate supplies, or complete training. |
| A13 | An interrupted assault resumes without healing damage, duplicating attackers, or resetting progress. |
| A14 | Destruction and ordinary NPC loss remain visible after reconnect and restart; the explicit essential starter-NPC life exception does not respawn other dead people. |
| A15 | Player death leaves equipped items, currency, and nested carried items at the death site, with no unintended insured/blessed/newcomer retention. |
| A16 | The same player returns alive at a valid safe destination; an unavailable preferred destination uses the agreed fallback. |
| A17 | Corpse recovery and expiry obey the chosen loot policy and the paused gameplay clock. |
| A18 | Re-running content initialization does not duplicate NPCs, structures, stockpiles, or sources of threats. |
| A19 | Saving and loading preserve entity relationships, inventories, needs, essential-NPC designation, skills/stats, required progression state, structures, corruption, events, and gameplay time. |
| A20 | The agreed small population and two-client load meet measured responsiveness targets. No unmeasured large-army promise is substituted for testing. |
| A21 | Every ordinary creation route starts trained skills at zero and grants no earned stat advancement or profession bonuses. The functional raw-stat/resource baseline is explicit and still permits basic actions. |
| A22 | A representative early survival session produces understandable development in the relevant skills and/or stats under the defined policy while delivering meaningful world outcomes before mastery. Both skill and stat progression have validated routes. |
| A23 | Repeated trivial actions and artificial training loops do not produce farmable skill or stat advancement, whether performed manually or through automation. Low-skill and alternate gain routes cannot bypass the policy. |
| A24 | Repeated needed work remains useful and playable even when it does not qualify for additional gains; anti-farming rules do not require pointless activity switching. |
| A25 | A Survivor can develop more than one mundane discipline without selecting another fixed class or rerolling. |
| A26 | Eligible learning events cannot award duplicate gains through retries, reconnects, or restart; any retained repetition/eligibility state survives as the policy requires. |
| A27 | Empty-world time does not advance learning timers, grant progression, refill needs, or regenerate scarce resources. |
| A28 | The opening presents concealed, impoverished shelter, starving and frightened inhabitants, and peasant guards with pitchforks/torches. Dialogue and systems do not grant the newcomer heroic standing. |
| A29 | Early loot, vendors, placed items, crafting, rewards, and NPC inventories provide only the intended crude equipment; good weapons/armor and plate have a documented later acquisition boundary. |
| A30 | Players and ordinary NPCs need scarce food and drinkable water to remain alive. A fresh dagger-only Survivor has viable ways to begin meeting those needs. |
| A31 | Gold remains scarce across initial grants, rewards, loot, vendors, and repeatable economic interactions; no inherited stock system bypasses that rule. |
| A32 | Every designated essential starter NPC remains alive under combat and survival hazards and across restart, without duplicating the NPC or granting blanket immortality to other people or communities. |
| A33 | Implemented hostile content is consistent with demons hunting humans for food/slaves and cultists seeking sacrifices. Cultist gifts/ascension remain enemy lore and do not enable supernatural MVP player abilities. |
| A34 | For the proposed chapel opening, a normal fresh Survivor can obtain food and return through an understandable hiding/sneaking or avoidance route at zero trained skills, without staff privileges, temporary skill grants, or a mandatory fight against the village commander. |
| A35 | The proposed warning about a lesser demon commanding village minions matches the world. The player can heed it, withdraw, choose another activity, or enter at their own risk; the food task does not gate the sandbox or require a boss kill. |
| A36 | Food delivery and the proposed opening's shared outcomes persist once for both players. Retries, later arrivals, and repeat requests do not duplicate food/rewards, reset a defeated commander, or bypass anti-farming rules. |

Use automated checks for important persistence, timing, and state transitions where they provide real protection. Use client playtests for navigation, presentation, interaction, and whether decisions are understandable and enjoyable.

## 15. Long-term documentation that Codex should maintain

Keep the project documentation with the repository and version it alongside implementation. Preserve this handoff as the initial baseline. A recommended structure is:

| Document or area | Responsibility |
| --- | --- |
| README.md | Current project status, quick start, and links to authoritative documents. |
| AGENTS.md | Concise repository guidance, build/test expectations, documentation entry points, and confirmed invariants relevant to development. |
| docs/vision.md | Game identity, audience, design pillars, and intended experience. |
| docs/decisions.md | Confirmed decisions, proposals, open questions, rationale, and superseded choices. |
| docs/lore/ | Canon, terminology, working concepts, timelines, characters, factions, beliefs, and intentionally unresolved mysteries. |
| docs/specs/ | Behavior of world time, survivors, communities, provisioning, militia, construction, death, progression, corruption, and assaults. |
| docs/architecture.md | Actual versions, component responsibilities, persistent data, IDs, migration approach, and simulation boundaries. |
| docs/operations.md | Build/start/stop/connect, asset paths, configuration, saves, backups, recovery, and playtest setup. |
| docs/milestones/ | Bounded scope, dependencies, acceptance criteria, results, and outstanding defects for each playable build. |
| docs/roadmap.md | Later expansions and possibilities separated from current implementation. |
| docs/playtests.md | Observed behavior, balance feedback, reproducible problems, and decisions arising from tests. |

For each system specification, state purpose, governing decisions, entities and states, normal behavior, resource inputs/outputs, shared versus character-local data, clock behavior, failure/recovery behavior, persistence requirements, and acceptance scenarios. Avoid large prose documents that never become testable behavior.

Documentation rules:

1. Keep confirmed requirements, proposals, and implementation status distinct.
2. Give a fact or rule one authoritative home and link to it from related documents.
3. Update affected specifications when implementation changes; record why material design decisions changed.
4. Preserve the difference between lore truth, character belief, and an unresolved mystery.
5. Keep working names and future examples visible without turning them into mandatory content.
6. Record verification evidence and current limitations accurately. A plan is not a completed feature.
7. Keep AGENTS.md short and practical, pointing to relevant documents rather than copying the entire design into every context. This matches the documented use of durable repository guidance [T25].

## 16. Open decisions and recommended handling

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

## 17. Scope boundaries and conversation evolution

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

## 18. Technical references

These primary sources support the framework observations in this handoff. They describe existing facilities and code, not proof that our custom systems are implemented. Source branches can change; pin and verify the actual selected versions during setup. The user conversation is the authority for project decisions and creative direction.

- **T1 — ModernUO repository:** https://github.com/modernuo/ModernUO
- **T2 — TazUO repository and ClassicUO relationship:** https://github.com/PlayTazUO/TazUO
- **T3 — ModernUO map registrations and loader:** https://github.com/modernuo/ModernUO/blob/main/Projects/Server/Maps/MapLoader.cs
- **T4 — TazUO terrain and statics loader:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Assets/MapLoader.cs
- **T5 — TazUO connection, client version, and map layout arguments:** https://tazuo.org/wiki/commandline-arguments/
- **T6 — ModernUO content development:** https://modernuo.com/docs/development/items-and-mobiles/
- **T7 — Character creation:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Engines/Character%20Creation/CharacterCreation.cs
- **T8 — Region loading:** https://github.com/modernuo/ModernUO/blob/main/Projects/Server/Regions/RegionJsonSerializer.cs
- **T9 — Guarded regions:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Regions/GuardedRegion.cs
- **T10 — ML quest initialization:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Engines/ML%20Quests/MLQuestSystem.cs
- **T11 — Persistence and serialization:** https://modernuo.com/docs/development/serialization/
- **T12 — Mobile death flow:** https://github.com/modernuo/ModernUO/blob/main/Projects/Server/Mobiles/Mobile.cs
- **T13 — Item death behavior:** https://github.com/modernuo/ModernUO/blob/main/Projects/Server/Items/Item.cs
- **T14 — Player death and resurrection behavior:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Mobiles/PlayerMobile.cs
- **T15 — UO insured and blessed item behavior:** https://uo.com/wiki/ultima-online-wiki/player/insurance/
- **T16 — TazUO tile metadata loader:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Assets/TileDataLoader.cs
- **T17 — TazUO skill data loader:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Assets/SkillsLoader.cs
- **T18 — TazUO sound assets:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Assets/SoundsLoader.cs
- **T19 — TazUO sound playback:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Client/Game/Managers/AudioManager.cs
- **T20 — CentrED# map editor:** https://github.com/kaczy93/centredsharp
- **T21 — UOFiddler asset tools:** https://uofiddler.polserver.com/
- **T22 — ModernUO effects and sound events:** https://github.com/modernuo/ModernUO/blob/main/Projects/Server/Effects.cs
- **T23 — ModernUO configuration and feature controls:** https://modernuo.com/docs/getting-started/configuration/
- **T24 — ModernUO era-dependent mechanics:** https://modernuo.com/docs/development/era-and-expansions/
- **T25 — Codex repository guidance and scoped tasks:** https://learn.chatgpt.com/guides/best-practices.md
- **T26 — ModernUO startup and external game-data requirements:** https://modernuo.com/docs/getting-started/starting/
- **T27 — Current map definitions:** https://github.com/modernuo/ModernUO/blob/main/Distribution/Data/map-definitions.json
- **T28 — TazUO PNG/BMP artwork replacement:** https://tazuo.org/wiki/png-replacer/
- **T29 — TazUO XML interfaces and visual editor:** https://tazuo.org/wiki/xml-gumps/
- **T30 — TazUO custom server controls and ModernUO map-area example:** https://tazuo.org/wiki/custom-server-gump-controls/
- **T31 — TazUO Modern and Legacy release lines:** https://tazuo.org/introduction/modern-vs-legacy/
- **T32 — TazUO animation loader:** https://github.com/PlayTazUO/TazUO/blob/main/src/ClassicUO.Assets/AnimationsLoader.cs
- **T33 — ModernUO skill checks and skill/stat gain routes:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Skills/SkillCheck.cs
- **T34 — ModernUO Stealth prerequisites and movement allowance:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Skills/Stealth.cs
- **T35 — ModernUO Hiding checks and restrictions:** https://github.com/modernuo/ModernUO/blob/main/Projects/UOContent/Skills/Hiding.cs

## 19. Expected first Codex deliverable

Produce a maintained documentation baseline that carries forward this decision register, setting, working concepts, technical findings, and open questions. Then establish an inspected, reproducible foundation and a bounded implementation plan for the first shared rescue-and-persistence loop.

The first report should identify actual repository/environment state, chosen tested dependencies, documentation created, immediate implementation scope, verification performed, and the smallest remaining questions or access needs. Continue useful independent work while those questions are resolved.

The long-term identity to preserve is consistent throughout: ordinary peasants begin amid starvation and despair, struggle through meaningful survival, rescue and sustain one another, create resistance wherever they judge it viable, and face enemies that hunt humanity and can take its progress away. Capabilities, equipment, recognition, and fragile hope are earned. Later supernatural player power must grow from that history through difficult personal journeys. The essential starter-NPC life exception serves the game without erasing ordinary human vulnerability.
