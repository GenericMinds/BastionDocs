# M1-02 Survivor creation verification

November 29, 2026. Implementation baseline: server `64180becf35b3a0c79a23de2378b9c982cf7fc7a` plus this story's changes. This is bounded creation verification, not full A01, progression or survival acceptance.

## Implemented contract

Ordinary accounts allocate a `SurvivorMobile`, using additive generated version-0 persistence for initial Strength/Dexterity/Intelligence. Each is 20; net advancement is current raw value minus its persisted initial value, excluding temporary modifiers. Stock `PlayerMobile` version-34 persistence is unchanged. Existing players are not converted. Staff still receive the stock staff path.

Creation retains validated name, body sex, human skin/hair/facial-hair inputs; race is human regardless of the submitted race. Trained skill Base, fame, karma and profession are zero. Young privileges are not granted. Survivors remove the human 20 effective-skill floor but retain normal attribute contributions and the existing carrying/regeneration formulas. In EJ, carrying capacity at Strength 20 is 170; the observed resources are 60 health, 20 stamina and 20 mana. Mana does not authorize magic.

The backpack contains one ordinary dagger. D009 supersedes the earlier rags choice: new Survivors receive no clothing item and use the built-in human body undergarments. `SurvivorRags` remains solely for loading earlier disposable saves; existing characters are not migrated. There is no additional carried or bank kit and no TestCenter supply grant. The bank container itself may be created lazily by existing infrastructure.

The fixed disposable arrival is Trammel `(3503,2574,14)`. Configuration keys `bastion.creation.testArrivalX/Y/Z` retain those defaults. Validation checks the enabled Trammel map, coordinate bounds, protocol Z range and `Map.CanFit` geometry with a supporting surface before allocating an account slot. Other mobiles at arrival do not block creation. The final guard passed with official map/tile data in the fresh creation below. This is not canonical refuge geography.

Exact-type audit found one content check against `typeof(PlayerMobile)` in AnimateDeadSpell. Its player-corpse exclusion now accepts subclasses. Normal type-pattern checks already accept the Survivor subtype.

## Automated verification

- Release solution build passed with zero warnings/errors.
- Final full solution suite after review fixes and D009: **1,109 engine + 1,424 content = 2,533 tests passed**. Targeted creation/AnimateDead run: **15 cases passed**.
- Tests feed the common incoming creation handler with both negotiated three-skill (0x00) and four-skill (0xF8) layouts. They cover altered allocation/profession/race/city inputs, appearance clipping, zero Base and effective-floor removal, all carried/bank grants, staff separation, invalid city, occupied/full account, invalid arrival, TestCenter exclusion, dagger equip, and generated/base serialization round-trip.
- The test world's synthetic tile data lacks dagger layer metadata; the equip test supplies its OneHanded art layer. Actual equip with official tile data was independently observed below. Packet-layout tests are not socket/framing fuzz tests.
- Serialization tests retain raw advancement and baseline separately from a temporary stat modifier, and ensure loading does not grant more inventory. Real restart is separate evidence below.

## Current dagger-only runtime evidence

Final run used `.local/m1-survivor-dagger-only` with the final reviewed binaries and official assets, copying the previous isolated save without modifying it. Fresh ordinary character **Dagger Only**, serial `0x00000004`, was created at 13:59:49 through the Necromancer/Britain client choices. Creation succeeded through the new geometry guard at `(3503,2574,14)`, Trammel; the restored audit log recorded account/serial/arrival.

- [Fresh creation](../playtests/evidence/m1-02/creation-current.png): 20/20/20, no clothing item, built-in body undergarments, one backpack item (dagger), zero gold/resistance.
- [Equipped](../playtests/evidence/m1-02/equipped-current.png): ordinary drag equipped the dagger and left an empty backpack; no robe or other gear.
- [Moved](../playtests/evidence/m1-02/moved-current.png): ordinary movement away from the fountain with the dagger equipped, without staff assistance.
- Saved at 14:00:33, restarted at 14:00:56; loaded **53 items and 4 mobiles**, including the earlier rags prototype through its retained compatibility type.
- [Reconnected](../playtests/evidence/m1-02/restarted-current.png): same character, moved position, equipped dagger, empty backpack, 20/20/20 and no clothing item persisted; no duplicate grants.

[Final console events](../playtests/evidence/m1-02/console-events-current.txt) include the successful creation and save/restart. Saved once more and stopped the final runtime/client. The interrupted `.local/m1-survivor-final` verification runtime was also stopped safely before this run.

Review fixes additionally added blocked/unsupported/occupied arrival regression cases, restored creation audit logging, tested all three raw-stat advancement values against temporary modifiers, and exercised actual AnimateDead targeting against Survivor, ownerless and eligible creature corpses. Both sexes' creation cases assert that no equipped clothing or bonus items are granted.

## Superseded historical rags-prototype evidence

The following run and its screenshots predate D009 and the final geometry/audit fixes. Preserve them as historical evidence only; they do not show the current clothing contract. Current evidence is above.

Run used `.local/m1-survivor`, copied from the frozen M0 stock save/configuration checkpoint with current compiled assemblies. The original M0 and M1-01 runtimes/saves were not modified. Official client assets 7.0.118.46, TazUO 3.24.3 and default EJ match M0. Credentials and full runtime files remain private outside repositories.

| Check | Observed result |
| --- | --- |
| New ordinary account | Created Survivor Proof through the stock client, choosing Necromancer and Britain. Arrived at the fixed New Haven test point with cosmetic rags and a single backpack dagger. |
| Attributes and funds | Client status showed 20/20/20, 60/20/20 resources, zero gold and zero resistance. [Starting status](../playtests/evidence/m1-02/starting-stats.png). |
| Dagger and mundane interaction | Opened backpack, double-clicked dagger to invoke its normal blade target, and received the expected rejection on an unsuitable target. Dragged dagger onto paperdoll successfully; backpack then showed zero items. No staff skill/stat grants. [Equipped dagger](../playtests/evidence/m1-02/dagger-equipped.png). |
| Movement | Ordinary right-button movement moved the character away from the fountain while carrying/equipping the dagger. [Moved before save](../playtests/evidence/m1-02/moved-before-save.png). |
| Save/restart | Saved at 13:48:33; restarted at 13:48:51. Server loaded 51 items and 3 mobiles without load errors, including the two pre-existing stock players and new Survivor. |
| Reconnect | Reconnected to Survivor Proof; moved location, rags, equipped dagger, empty backpack and 20/20/20 persisted. No second dagger or reset to arrival. [After restart](../playtests/evidence/m1-02/after-restart.png). |
| Existing stock player | Bastion One reconnected before and after restart with stock sword, helmet, clothing and young status intact. It was not converted. [Stock player after restart](../playtests/evidence/m1-02/old-stock-after-restart.png). |

Selected non-sensitive server events: [console events](../playtests/evidence/m1-02/console-events.txt). Saved again after observation; isolated server and both clients stopped.

## Limits and follow-up

Actual resource acquisition, combat success, crafting and beginner hiding/stealth balance were not verified. The blade target rejection proves interaction plumbing, not a useful survival outcome. All skill Bases are covered by automated assertions; the default client skills UI did not expose the zero-valued list during this run. Baseline and raw-advancement fields are covered by serialization tests, not directly displayed by this stock client.

M1-03 must replace the misleading profession/allocation/city screens and present baseline versus earned advancement. Later work must enforce mundane-only actions and meaningful learning, apply needs policy and custom refuge geography, and test the real supply loop. Stock learning and acquisition routes remain available outside this story's creation boundary. Physiology defaults are scaffolding, not survival balance.

Local server commit: `4c03280e5082780b6db2bec3a1f65dcfa29335d1`. Nothing pushed.
