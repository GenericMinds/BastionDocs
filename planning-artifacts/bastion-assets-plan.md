# Bastion asset workspace and replacement plan

November 29, 2026. The owner agreed to a local copy of the original installed art/data as a bootstrap baseline, excluded from Git. GitHub creation/publication and redistribution of original game assets are separate steps, not completed by the local copy.

## Current local baseline

`BastionAssets/vendor/uo-client/` contains 230 asset/data/music files totaling 2,727,515,899 bytes copied from the tested official 7.0.118.46 installation. Every source/destination SHA-256 matched. The ignored `vendor/import-manifest.json` records individual names, sizes and hashes. Import includes MUL/IDX/UOP/DEF/RLE, localization, supporting data and Music; excludes executables, patcher, account settings and logs. The original installation remains intact.

The tracked repository contains original Bastion sources and build metadata as they are authored. The imported baseline is not a new independent asset pack. Keep its files outside commits and releases unless redistribution rights are established.

**Verified:** the final cleanup server loaded the existing test world with `dataDirectories` pointing only to the copied folder. A separately configured client used that same folder, authenticated, selected Alden and rendered the character/world/UI. [In-world screenshot](../playtests/evidence/assets-baseline/alden-local-data.png). This establishes the tested local login/render path; it is not exhaustive asset coverage or a clean-machine independence test. Only isolated test settings changed; regular launch settings still point to the original installation.

## Why copying art does not yet remove the dependency

The pinned client loads much more than pictures. `BastionClient/src/ClassicUO.Assets/UOFileManager.cs` starts map, tile, animation, art, gump, font, hue, skill, localization, multi, light and sound loaders. Maps use terrain/statics/index data; animations use compatible frames and body/equipment mappings. Server terrain and collision data must match the client.

Upstream TazUO supports replacing selected UI and item artwork with PNG/BMP files, which can help incremental replacement, but it does not establish a complete independent data pack. Validate capabilities against our pinned Legacy fork before relying on newer behavior. [TazUO PNG replacer documentation](https://tazuo.org/wiki/png-replacer/).

## Recommended repository contents

- Original editable sources grouped by UI, items, terrain, characters/animations and audio.
- Provenance/license records and stable asset-ID manifests.
- Reproducible conversion/packing tools and validation rules.
- Small original previews and reference sheets; no copied personal runtime settings.

Use Git LFS for large editable binaries when needed; it stores pointers in Git and content separately. Publish generated packs as release artifacts rather than committing successive packed files. Confirm the actual account limits before large uploads. [Git LFS](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-git-large-file-storage), [large binary distribution](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).

## Replacement milestones

1. Verify the copied baseline with the current server/client using isolated local settings.
2. Create one original replacement, such as a supply-container graphic, and validate its ID, dimensions, positioning and server tile properties.
3. Inventory every resource used by the bounded starting area, including UI/fonts/audio and animations. Replace or deliberately disable each dependency; do not assume unused world geography means its files are unnecessary at startup.
4. Produce a versioned pack with checksums, server/client version compatibility and clear asset provenance.
5. Prove independence on a clean machine with no official UO installation: install only BastionClient and the authorized asset pack, connect, create a character, play the slice and restart successfully.

Until step 5 passes, say “local copied baseline” or “custom replacements over a UO baseline,” not “no UO data dependency.” BastionDocs remains the home of art direction and world decisions.
