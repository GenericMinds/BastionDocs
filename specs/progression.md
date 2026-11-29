# Survivor creation and meaningful progression

Updated: November 29, 2026.

Server creation is implemented and narrowly verified in M1-02. The opt-in M1-04 repair-learning fixture now has automated and two-player/restart evidence; broader progression, world pacing and gameplay acceptance remain unverified. Confirmed requirements, proposals, and open details retain the statuses stated below. Numerical balance and undecided policies are not silently selected by this document.

## Contract summary

| Concern | Contract |
| --- | --- |
| Purpose | Start untrained, remain immediately useful, and develop open builds through meaningful survival activity. |
| State | Character identity, truthful zero trained skills, earned stats, equipment, recognition, and proposed persistent gain eligibility. |
| Inputs / outputs | Meaningful activity may develop skill/stat capabilities under an explicit policy; useful action results remain separate from learning eligibility. |
| Shared / personal | Progress is personal; shared world events must not reset or award duplicate gains. |
| Time / persistence | Timed learning uses gameplay time; retained eligibility survives reconnect/restart. |
| Failure / recovery | Reject creation bypasses and replayed gains; prevent repetition farming without making repeated useful work unplayable. |

D008 and the approved M1-02 spec select prototype functional Strength/Dexterity/Intelligence 20/20/20, with zero earned advancement, human-only creation; D009 supersedes the clothing choice with built-in body undergarments and no clothing item. These values remain tunable. O07 governs the unfinished gain policy and O18 recognition. Early and late equipment acquisition is governed jointly with [economy](economy.md).

Governing decisions: C04, C23, C30–C34, C36–C37, C40. See the [confirmed register](../decisions.md) and [acceptance catalog](../milestones/acceptance.md).

## Initial boundary

Keep player-accessible abilities mundane at launch. Do not allow stock Magery, Chivalry, Necromancy, demonic powers, magical starting equipment, scrolls, trainers, or rewards to bypass this restriction. Audit apparently mundane systems for supernatural actions, such as any inherited resurrection ability.

Demons, empowered hostile cultists, mutations, abominations, and their supernatural effects remain part of the setting. Ordinary friendly NPC clergy can provide care, organization, and comfort without possessing reliable divine powers.

## Story-locked disciplines

**Confirmed (D024–D025); implemented with bounded verification.** Ordinary players cannot use or advance the following initially unavailable disciplines. The matching client hides their skill entries, spell/ability controls and macro choices; the server rejects requests independently of client presentation. See [verification and limits](../implementation-artifacts/discipline-availability-verification.md).

| Family | Locked disciplines |
|---|---|
| Spellcasting | Magery, Chivalry, Necromancy, Mysticism, Spellweaving |
| Magical support/crafting | Evaluating Intelligence, Meditation, Spirit Speak, Inscription, Imbuing |
| Bard | Musicianship, Peacemaking, Discordance, Provocation |
| Martial disciplines | Bushido, Ninjitsu, including special moves |
| Poison | Poisoning; player poison production, application and offensive effects |
| Mapping | Cartography, pending a redesigned mapping concept |

The Cartography restriction does not hide the world map, minimap or ordinary navigation UI. Mapping redesign remains deferred; inherited mapmaking and undecoded treasure-map decoding are blocked.

Resisting Spells and Focus remain available. Mundane combat, hiding, crafting and first aid retain their existing availability. Enemy supernatural powers and incoming poison hazards remain dangerous; staff retain testing access. Do not erase stored skill values, renumber skill/spell IDs or corrupt saved shortcuts. Skill-list lock arrows control ordinary advancement preference and are not an unlock mechanism.

Later stories may reveal these disciplines and grant access to the character who earns it. The initial implementation supplies availability policy and client synchronization, not story content, a grant command or persistent story entitlements. Reviewed passive Meditation, Bushido, Ninjitsu and Spirit Speak paths also honor availability without erasing stored training. General magical equipment properties still require their own content audit; discipline locks are not proof those broader systems have been removed. See the [implementation specification](../implementation-artifacts/spec-story-locked-disciplines.md) for scope and evidence status.

## Confirmed Survivor starting experience

MVP character creation offers Survivor as its only class. The character is a nobody peasant, with no established fame, glory, renown, or special standing. Remove selectable combat, crafting, magical, and advanced profession templates from the player flow. There is no starting skill allocation, stat allocation, or background package that grants a developed build. Appearance and naming choices can remain, subject to the setting.

Grant exactly one dagger as starting gameplay gear. No armor, additional weapon, profession tools, food, water, gold, potions, or other supplies are included. D009 selects built-in human body undergarments with no granted clothing item. Engine-required bookkeeping objects and a valid container root are not permission to insert a starter kit.

Start all player-trained skills at zero and award no earned stat advancement at creation. Survivor is a starting condition, not a permanent exclusive skill tree. A player can later combine mundane disciplines according to their needs and interests without choosing another class or recreating the character.

**Confirmed prototype direction (D005, November 29, 2026): retain functional base attributes and show earned advancement separately, starting at zero.** The owner's requirement is “no stats or skills at start.” D008 subsequently selects tunable raw Strength/Dexterity/Intelligence 20/20/20; M1-03 creation presentation is verified; survival-resource tuning remains unfinished. The selected representation separates minimum human functionality from earned advancement: zero earned stat development, while basic health, movement, stamina, carrying, and interaction remain usable. If a nonzero engine baseline or independent base resource value is necessary, document it explicitly and apply it equally. Do not silently accept stock starting allocations, profession bonuses, or unexplained trained stats. Do not blindly zero fields in a way that makes the character unable to act.

The fresh Survivor must be able to enter the actual survival loop: obtain basic supplies, use simple equipment, attempt appropriate introductory crafting or repairs, help refugees, and contribute to basic safety. Exact recipes and success rates remain balance work. Basic participation must not require hours of preliminary practice, staff-granted skills, or a high-stat template.

Enforce the resulting creation state on ModernUO as well as in TazUO's presentation. Hiding a profession or allocation screen alone is insufficient. Normal player accounts, alternative creation routes, and submitted creation values must all produce the intended Survivor state. Administrative test characters must remain distinguishable from ordinary starts.

## Implemented creation boundary

M1-02 enforces the approved server creation baseline through a persisted Survivor subtype, zero trained Base, no hidden racial skill floor, fixed disposable arrival, single ordinary dagger and no clothing item (D009; built-in body undergarments only). Staff and existing stock characters retain their paths. See [verification and limitations](../implementation-artifacts/m1-02-verification.md). The approved spec supersedes earlier numeric/race/clothing open questions only for this tunable prototype. M1-03 originally presented human appearance/name followed by Survivor confirmation; D031 removes the redundant confirmation page so Create Character on the appearance screen submits directly, with functional base attributes distinct from zero earned advancement; obsolete client profession templates are removed under D010. See [client verification](../implementation-artifacts/m1-03-verification.md). The repair-learning ledger is implemented; broader discipline adapters remain unfinished.

## Confirmed progression philosophy

Stats and skills develop during the game. Progression should reflect the activities a character meaningfully undertakes while surviving, gathering, crafting, exploring, rescuing, building, maintaining defenses, and fighting. This preserves the open-build goal and lets a character's capabilities reflect the life they have led.

The first session must already contain worthwhile choices and consequences. Beginner activities, rescue opportunities, useful work, and appropriately scaled threats belong in the starting region. Higher capability can broaden options, improve reliability, or permit more demanding work; it must not be the admission requirement for all meaningful play. Avoid designing a compulsory max-skill or max-stat preparation phase.

The owner explicitly rejected the familiar behavior of repeatedly spamming actions to farm advancement. Meaningless repetition, trivial target abuse, and manufactured loops must not be effective paths to farming either skills or stats. This requirement concerns the behavior and incentives of advancement, not only whether an action is performed by a macro.

Repeated useful work is still part of survival. Cooking genuinely needed food, supplying an encampment, producing usable equipment, and repairing damaged defenses can naturally repeat. Anti-farming rules must not make those activities pointless or prohibit the player from remaining a crafter, gatherer, or defender. An action may continue to produce its ordinary useful result even when it no longer qualifies for advancement. Whether a repeated useful action also teaches must follow the explicit progression policy.

## Progression pace and mastery

**Confirmed direction (D014):** leveling and progression are central to the game. Combat skills advance more slowly than crafting skills, and attributes take sustained play to increase. Crafting must provide rewarding, useful progress while mastery remains difficult to earn; faster than combat does not mean easy to maximize. Preserve immediate beginner usefulness while giving the player a long development journey. Exact ratios, hours, gain amounts and curves are not yet adopted.

Compare progression through representative meaningful play, not only gain per click: combat and crafting have different action frequencies, resource costs and opportunities. A lower per-action combat award alone does not establish slower combat advancement. This is the verification approach for D014, not a selected numeric balance formula.

**Confirmed upper bound (D016):** no skill or attribute advancement should be faster than base UO; slower progression is preferred. Crafting being faster than combat is a relative Bastion relationship, not permission to speed crafting up above the base game. Pin the comparison rules/configuration and measure representative elapsed active play before claiming this bound is met. No flat per-action award, early-progress boost or illustrative number is approved merely by earlier examples.

**Confirmed cap policy (D015):** no combined skill-point limit across the character; each individual skill retains a mastery ceiling. Developing one discipline does not consume a shared skill-point budget that forces another discipline down. Exact individual ceilings are not yet selected. D026 removes D012’s separate per-need learning allowance; material costs and legitimate work eligibility constrain the prototype instead.

**Proposed, not confirmed:** limit how many disciplines a character can attain grandmaster status in. No number, threshold, prerequisite, grandfathering, switching or loss rule is selected. Grandmaster specialization may distinguish expertise while preserving broad useful skill development; it must not silently become a fixed class system. Attribute ceilings remain a separate unresolved choice.

## Proposed advancement model and anti-farming controls

**Confirmed isolated prototype (D017):** compare against inherited ModernUO defaults and provisionally target half expected Carpentry gain and one-tenth expected Dexterity gain. Validate active-playtime pacing before claiming a slowdown. While the opt-in repair prototype is enabled, ordinary Survivors receive no inherited automatic skill/stat gains; actions retain their normal results and validated repair is the first implemented learning adapter. Other disciplines need their own meaningful-learning implementation. This is a bounded test configuration, not final balance. See [fixture and comparison contract](../planning-artifacts/m1-04-repair-test-profile.md).

The philosophy above is confirmed. D006 (November 29, 2026) selects server-verified useful outcomes and meaningful failures where appropriate for the first prototype, excluding manufactured repetition. Exact eligibility criteria, rates, caps, and build-change policy remain open. The earlier idea of use-based improvement, with instruction and discoveries opening techniques, remains a proposal; it must not be read as approval for unrestricted gains on every action.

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

Open decisions include eligible activities and outcomes; which meaningful failed attempts qualify and how they are validated; stat-to-activity relationships; gain rates; repetition scope; caps; respecialization; learning feedback; and the numerical starting baseline. Record the selected policy before balancing it.

## Proposed initial disciplines

D011 selected wooden-container repair as the first Carpentry/Dexterity activity. **D026 supersedes D012’s finite learning allowance:** resource-consuming repairs of genuine needs, including eligible failures, keep teaching while relevant. Completed useful supply-pile builds also teach. D017’s provisional ratios and inherited-gain isolation remain; no faster rate or additional mastery ceiling is introduced. Replay, cancellation, resource ownership and completion validation remain server-owned.

The implementation uses ordinary boards/logs (D027), combined one unit per wood, with the existing costs: one per repair attempt and ten per build. New caches provide boards; previously saved custom wood stays usable solely for compatibility. Special wood is not consumed automatically. A carpentry hammer remains required and is not starter gear.

Player-built pile repair/rebuild remains non-teaching because the isolated enemy adapter cannot distinguish a genuine hostile incident from player-arranged damage. New building can teach without making damaged piles a repeatable repair-training source. Other recipes and disciplines need their own adapters. See [resource-backed change](../implementation-artifacts/spec-resource-backed-carpentry.md); previous [repair](../implementation-artifacts/m1-04-verification.md) and [construction](../implementation-artifacts/construct-lifecycle-verification.md) records describe the earlier quota-based implementation.

**D028: gathering effort is part of progression balance.** Lumberjacking should demand substantial effort, and its material yield, tool access, depletion/recovery and active gathering time must be assessed with Carpentry’s resource consumption and gains. Do not claim scarcity is effective merely because a recipe consumes wood. Broader harvesting integration and balance remain open; D030 subsequently targets an expected minute for the first ten beginner wood through timing alone; harvesting learning and active-time depletion are still unfinished. Preserve a viable fresh-Survivor route to first tools and wood.

Melee weapons, ranged weapons, defense, first aid, medicine, tracking, gathering, cooking, crafting, construction, maintenance, and practical survival are appropriate candidates. The latest opening proposal also introduces hiding and sneaking as mundane survival behaviors. Their mapping to named skills remains open. Exact disciplines, names, numbers, caps, and progression rates remain open.

Preserve open development across mundane disciplines. Future exceptional callings should add choices and commitments without requiring a conventional fixed class or a complete character reroll. The difficult future Hallowed journey remains a separate requirement, not a generic shortcut to maximum ordinary stats or skills.

NPC militia training remains the system described in Section 6.5. The player anti-farming requirement does not cancel autonomous NPC training or redefine it as player action spam.

## Combat design proposals

Prefer small encounters with distinct enemy roles, useful terrain, preparation, readable danger, resource consequences, and viable retreat. Rescue, escort, holding an escape route, recovering supplies, and stopping a corruption source can give fights a purpose.

The precise balance between positioning, target selection, active abilities, stamina, timing, companion coordination, and equipment is unresolved. Test these qualities in the first playable encounters before specifying a large combat catalog.

For the proposed first food expedition, the fresh Survivor must be able to approach supplies and withdraw through an understandable avoidance route without defeating the village's lesser demon or clearing its minions. Basic concealment and cautious movement must be viable before trained Hiding/Stealth mastery. Do not grant temporary trained skills, make the player grind first, or assume unconditional disappearance in front of enemies. Exact detection, cover, movement, pursuit, and feedback rules remain proposed and require playtesting.

## Equipment scarcity and late access to quality gear

Plate armor and good weapons and armor are scarce and rare, and the player must not obtain them until much later. Initial equipment progression uses scraps, salvage, and crude or improvised gear. This applies to the world economy and acquisition routes, not only the starting inventory.

Proposed early examples include damaged tools repurposed as weapons, crude wooden implements, improvised protection, and usable fragments recovered from ruins. The exact catalog is open. These examples do not grant anything beyond the single starting dagger.

Audit every route to equipment: placed world objects, containers, creature and cultist loot, guards and other NPC inventories, vendors, crafting recipes, rewards, and inherited treasure systems. Good weapons and plate must not leak into the starting zone through ordinary stock UO content or a tiny but accessible early drop chance. Starting peasant guards carry pitchforks and torches.

Define later acquisition requirements through a coherent combination of access, supplies, infrastructure, knowledge, and hardship. Specific requirements and whether a rare item is recovered, restored, crafted, or traded remain open. A universal maximum-skill gate is not a substitute for designing the progression. The player must have a useful and enjoyable early game with crude equipment.

Quality equipment should remain valuable after it becomes obtainable. Exact durability, repair, loss, and replacement rules are balance decisions. Full carried-item loss on death still applies; late equipment is not implicitly insured or protected.

## Earned status and recognition

The player starts without fame or renown. Glory, respect, trust, reputation, and recognized capability must come from hardship and consequential actions. Any numeric reputation model, faction distinctions, titles, thresholds, and relationship effects remain open.

Rescuing people, sustaining a holdout, surviving a difficult expedition, or protecting others are candidate foundations for recognition. They are proposals, not a fixed reward checklist. Avoid granting automatic heroic authority at arrival or equating recognition with a mandatory payout of scarce gold. Fame, glory, and renown do not require three separate meters merely because all three words were used.

## Verification scope

Acceptance coverage: A01, A04, A21–A26, A29, A34. All are **Not run**. Verify ordinary player behavior, shared outcomes, repeat operations, reconnect, save/reload, and empty-world pause where applicable. A successful compilation alone does not pass these checks.

Use the [playtest record](../playtests.md) for observed outcomes. Resolve referenced open questions before implementing behavior that depends on their answers.

## Source and maintenance

Derived from [handoff v0.3](../BASTION_CODEX_HANDOFF.md), the source section beginning “10. Survivor”. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](../decisions.md). Technical reference labels T1–T35 resolve in [technical references](../references.md); inherited research claims are not verification of the local checkout.
