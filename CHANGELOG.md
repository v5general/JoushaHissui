# Changelog

## Unreleased

- Pair the three player guides with spring and autumn biwa monk banners. Readers who prefer reduced motion see still images instead.
- Keep the optional album directory local and add Git checks for private files, paths and common credential formats.
- License original, separable Python tooling and tests under MIT and original guides and badges under CC BY 4.0. Include both license texts in the ZIP. These grants do not cover the playable mod as a whole.
- Maintain one checkout: `tools/build_release.py --sync-local` synchronizes shared metadata and badges while keeping local settings out of the ZIP.
- Show Japanese and English names together in the launcher. Use `JoushaHissui.mod` for new registrations and recognize paths without a trailing newline.
- Prefer revised artwork and allow a fixed startup image separate from the rotating loading screens. Generate optional GUI layouts locally from CK3 instead of distributing game-derived files.
- Add English, Simplified Chinese and Japanese player guides and a clean ZIP builder. The packaged descriptor leaves the game's backgrounds in place by default.

## v2.0.0

- Introduced a dynasty chronicle with two decisions and five endings across generations.
- Added loading tips in English, Simplified Chinese and Japanese drawn from 60 passages in three Japanese war tales.
- Added local loading-screen conversion and an option to restore the original image pool.

## v1.0.0

- Introduced local music import for the CK3 player, with two-disc ordering, incremental Vorbis conversion and a category in all three languages. No soundtrack was included.
