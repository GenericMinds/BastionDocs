# Rundown chapel visual pass

November 29, 2026. Implemented under [the chapel spec](spec-rundown-chapel.md).

## Owner direction

The initial encampment is a pathetic gathering of remaining survivors in a rundown chapel. Its interior should show worn stone, broken furniture, a neglected altar and improvised sleeping places. Woodland should press close to the clearing. Scarcity and exhaustion remain visible; this is neither a prosperous church nor a protected sanctuary. These visual instructions do not establish new theology or survival rules.

## NPC poses

The pinned client supports seated living human mobiles through its chair table and static-tile detection. Wooden benches `0xB2C` and `0xB2D` are recognized. Seating at the existing chapel residents' coordinates permits ordinary interaction and persistence without fake corpses, population replacement or repeating animation timers. The lookout stays standing.

The inspected human animation enumeration contains standing, fidgets, bow/salute and death animations but no established persistent living sleep/prone state. Prone residents are therefore not implemented in this pass; a later art/client extension would need to prove living interactions, reconnect rendering and clothing compatibility.

## Asset provenance and compatibility

All arrangements are original Bastion map authoring over the ignored local UO baseline. No artwork is copied into tracked sources. Candidate stock art was visually inspected using a local contact sheet before selection. In particular, named stock altar graphics were rejected because they depict bloody ritual-floor pieces; the neglected chapel altar uses a plain stone table.

Coordinates and finite gameplay supplies stay unchanged. Client and server must use the same regenerated primary/X map set and matching validator checksums. Updating scenery does not require reseeding and must not replace any saved population or supplies.

## Verification evidence

Before the visual refresh, the stopped isolated `BastionAssets/local/starting-world-verified` runtime's saves, old map files and content assembly were backed up under ignored `.local/chapel-before-dressing`. Other construction test processes were left untouched.

| Check | Observed result |
| --- | --- |
| Deterministic generation | Independent generation runs produced identical six-file hashes; primary/X variants match |
| Asset/route regression suite | Final root run: 12 tests passed, zero skipped. Nine geometry/route checks are independent of proprietary tiledata; three baseline integration checks verify floor/seat metadata, independently derived collision and unsafe collision-exemption rejection |
| Server Release build | Passed with zero warnings/errors |
| StartingWorldTests | 9 passed, including actual file checksum/corruption checks and saved registry behavior |
| Existing save loaded with updated pack | At 16:20:34 local, loaded 28 items/eight mobiles; original 11 roots, six population references and repair serial0x40000003 retained |
| Visual appearance | Stone floor throughout interior; worn pews, broken chairs, altar/candle, five bedrolls, timber/masonry rubble, wall breaches, weeds and close trees observed |
| Living seated residents | Both chapel residents rendered seated at original coordinates; lookout placement unchanged |
| Interaction/navigation | Ordinary Survivor moved across the stone interior; both seated residents supplied their original directions when double-clicked |
| Reseed refusal | At16:23:38, repeated bootstrap returned False and save completed |
| Client reconnect | At16:24:23, separate client launch reconnected the same Survivor and both residents still rendered seated |
| Orderly shutdown | At16:25:30, original registry references were unchanged, explicit save completed and shutdown exited successfully; isolated test client/server stopped |

Screenshots: [chapel interior](../playtests/evidence/rundown-chapel/chapel-interior.png), [seated food directions](../playtests/evidence/rundown-chapel/seated-directions.png), [exhausted resident](../playtests/evidence/rundown-chapel/exhausted-resident.png), [reconnect](../playtests/evidence/rundown-chapel/reconnected.png).

Primary hashes (X variants identical):

```text
map1.mul     f09bb89553108b7f156fd92bab6950181775ea3d4bc4ae60f79ab8a339a1538d
staidx1.mul  68337e7cb17a7a9559ddd747d69215607db8c5bcc4e42ce72f878e9b18c9cc07
statics1.mul 62b1aadb9f7632b9f687e910e4f532b670d53aa93b306ef2f8649219d91d7206
```

This is a stock-art environmental dressing pass. It does not add sleeping simulation, injury behavior, new survivors, supplies, new lore or progression. Full food-route gameplay and combat/death acceptance remain separate from the observed chapel movement and interaction checks.

Three independent review layers completed. The actionable follow-ups were splitting baseline integration tests from geometry tests and documenting paired map/assembly rollout and rollback. Runtime screenshots settle deployed seating behavior beyond the structural chair-table test. Detailed dispositions are recorded in the spec.
