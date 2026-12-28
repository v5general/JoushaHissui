# Contributing to Jōsha Hissui

Submit only material you have permission to contribute. Identify its source and flag any uncertain rights. Read the [component licenses](LICENSE.md) and [third-party notices](THIRD_PARTY_NOTICES.md) before submitting changes.

By contributing original, separable Python code to the tools or tests, you agree to license it under MIT. Original contributions to the covered guides and badge artwork are under CC BY 4.0. Neither license automatically covers gameplay scripts, translations or game assets. Discuss permissions for those changes with the maintainer before submitting them.

## Making changes

- Write commit subjects and bodies, annotated tag messages, release titles and release notes in English. Use `vMAJOR.MINOR.PATCH` for release tags. Record changes under **Unreleased** in [the changelog](CHANGELOG.md).
- Keep player guides and gameplay text aligned in English, Simplified Chinese and Japanese. Preserve existing event IDs, saved variables and localization keys. Save CK3 localization as UTF-8 with BOM.
- Edit literary passages in `sources/*.json`, not the generated tips. Check the cited scan before setting `verified` to `true`, then regenerate all three languages with `uv run --no-project python tools/build_tips.py`.
- Edit shared metadata only in `distribution/descriptor.mod`. With CK3 and the launcher closed, run `uv run --no-project python tools/build_release.py --sync-local` to update the working descriptor, Windows registration, version badges and clean ZIP together. Commit badge changes with the template. Keep active descriptors, game-derived GUI, local media, generated media files, logs and saves out of Git.

## Local Git privacy checks

From the root of a trusted clone, run `uv run --no-project python tools/git_privacy.py install`. Git does not install hooks when cloning. The installer uses the current Python interpreter and refuses to replace other hooks. A commit checks the staged bytes, not the working copy. A push checks every reachable snapshot, including intermediate commits, annotated tags and commit messages. Deleting a private file in a later commit does not clear it from history.

Store the local album path only in `.work/music-source.txt`; never commit that file. The checks are local safeguards, not a guarantee: review staged changes and do not bypass hooks. They do not cover browser uploads, Workshop uploads or other clones.

The only GIF exceptions are the four reviewed README banners in `docs/banners/`. Both the hooks and the ZIP builder check their SHA-256 digests against `checksums.json` in that directory. Do not replace them with personal artwork or regenerate checksums to bypass review.

## Checks

Run from the project root with [uv](https://docs.astral.sh/uv/) and Python 3.11 or later. The image and audio tests use separate dependencies; no personal assets or game files are required.

```powershell
uv run --no-project python tests/test_chronicle.py
uv run --no-project python tests/test_gui.py
uv run tests/test_screens.py
uv run --no-project --with ffmpeg-binaries==1.1.0 python tests/test_build.py
uv run --no-project python tests/test_release.py
uv run --no-project python tests/test_git_privacy.py
uv run --no-project python tools/build_release.py
```

Report what changed, which checks ran and any untested behavior. For gameplay changes, use a separate test profile and disposable saves. Check a fresh start, save and reload, succession and all three languages. Automated checks do not exercise the CK3 engine.

## Preparing a release candidate

Inspect the ZIP in `dist/` in a clean directory. Check that it includes `LICENSE.md`, both texts in `LICENSES/` and `THIRD_PARTY_NOTICES.md`. Its root descriptor must match `distribution/descriptor.mod`, and the mod must work with stock backgrounds and no imported music. Review the archive contents and rights before requesting a publication decision.

Never upload the working directory, private Git history, a repository snapshot or a launcher copy with local assets. `.gitignore` does not control launcher uploads. Building the allowlisted ZIP neither publishes it nor grants permission to do so.
