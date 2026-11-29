# Technical research references

Updated: November 29, 2026.

Preserved handoff bibliography. URLs and source-branch observations have not been revalidated during this documentation expansion. Verify against the selected local revision before relying on an implementation claim.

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

## Source and maintenance

Derived from [handoff v0.3](BASTION_CODEX_HANDOFF.md), Section 18. The handoff remains an immutable historical baseline. Maintain this document for subsequent changes and record material decisions in the [decision register](decisions.md). Technical reference labels T1–T35 resolve in [technical references](references.md); inherited research claims are not verification of the local checkout.
