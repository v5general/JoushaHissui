<h1 align="center">Jōsha Hissui — The Impermanence of All Things</h1>

<p align="center">
  A dynasty chronicle for Crusader Kings III, inspired by <em>The Tale of the Heike</em>.
</p>

<p align="center"><strong>English</strong> &nbsp;·&nbsp; <a href="README.zh-CN.md">简体中文</a> &nbsp;·&nbsp; <a href="README.ja.md">日本語</a></p>

<p align="center">
  <a href="distribution/descriptor.mod"><img src="docs/badges/version.svg" alt="Mod version"></a>
  <a href="#quick-start"><img src="docs/badges/ck3.svg" alt="Supported CK3 version"></a>
  <a href="#five-endings"><img src="docs/badges/endings.svg" alt="5 endings"></a>
  <a href="#literature-and-media"><img src="docs/badges/passages.svg" alt="60 passages"></a>
</p>

<p align="center"><a href="#quick-start">Quick start</a> &nbsp;·&nbsp; <a href="#the-dynasty-chronicle">The dynasty chronicle</a> &nbsp;·&nbsp; <a href="#five-endings">Five endings</a> &nbsp;·&nbsp; <a href="#literature-and-media">Literature and media</a> &nbsp;·&nbsp; <a href="#compatibility">Compatibility</a> &nbsp;·&nbsp; <a href="#development">Development</a> &nbsp;·&nbsp; <a href="LICENSE.md">Licenses</a></p>

---

> The visitor lays his biwa across his knees and asks which ancestor I wish to hear about. I lay a blank sheet before him.

Three generations after your grandfather won the crown, another family wears it. The old capital is gone, but two cadet branches still hold land across the strait. Do you close the book here, or give your heirs a chance to take the city back?

**Josha Hissui** follows your entire dynasty across generations. Start with any character who belongs to a dynasty, on any map, in any culture. The biwa player records what happens. He won't start a war or kill a ruler to give the story a tragic ending.

## Quick start

**The chronicle and literary loading tips work without Python, music or images.** These instructions cover a local installation on Windows for CK3 1.21.2 (Florin).

1. Close CK3 and the Paradox Launcher. Extract the clean ZIP to a permanent location such as `C:\Mods\JoushaHissui`. The mod folder contains `common/` and `events/`.
2. The ZIP already has a `descriptor.mod` that uses the game's backgrounds. **For a fresh source checkout only**, copy [distribution/descriptor.mod](distribution/descriptor.mod) to the project root as `descriptor.mod`. Never overwrite an existing local descriptor.
3. Copy the root `descriptor.mod` to `Paradox Interactive\Crusader Kings III\mod` under Windows Documents. Rename that copy `JoushaHissui.mod`.
4. Append a new line to **the copy** pointing to your actual mod folder. Use forward slashes:

   ```text
   path="C:/Mods/JoushaHissui"
   ```

5. Under **All installed mods**, search for **Josha Hissui**. The launcher shows a bilingual title in every language. Add the mod to your active playset and enable it. In game, choose **Decisions → Begin Josha Hissui → Invite the biwa player**.

**The First Note** marks the start of your chronicle. If you only want the loading tips, skip the decision.

**Continuing a campaign?** Keep your working folder, descriptor filename, media and playset order. Don't extract a clean ZIP over that installation or enable both copies. Existing saves keep their event IDs and dynasty variables. A save made before a descriptor rename may list the old filename as missing. Check the active mods before loading; save to a new slot after checking your chronicle.

## The dynasty chronicle

### Whose story is it?

The record belongs to **the dynasty, including its cadet branches**. Your heir may be down to a single county while a distant cousin still rules a kingdom. Both count. A successor of the same dynasty picks up the story; switching dynasties leaves the record behind. In multiplayer, members of the same dynasty share one chronicle and any of them can end it.

| Chapter | What the chronicle records |
| --- | --- |
| The First Note | The starting date, counties, rulers, highest landed rank, core troops and dynasty splendour. |
| The Height of Splendour | Your dynasty's strength, principal title and capital at its peak. A powerful dynasty can reach this chapter on day one. |
| Signs of Change | The first crisis after the peak, such as a ruler's death, a succession struggle, a defeat or a loss of land. The last peak before the crisis becomes the benchmark for future generations. |
| The Flight from the Capital | Two consecutive annual counts find the old capital outside dynastic rule. If you retake it, the record remembers both the flight and the return. |

### When do you close the book?

Choose **Decisions → Review the Rise and Fall of Our Line** at any time. There is no cost or cooldown.

- **Compare generations.** The first page shows the dynasty at the start, at its peak and today. Check the old capital, principal title, largest realm and share of territory lost.
- **Look for a turning point.** Open **Crises and Endings** to review past events, control of the capital and consecutive years towards each ending. Reviewing updates the figures without adding a year.
- **Finish or carry on.** When an ending is available, choose **Let this be the final chapter** or keep playing. Today's ending may no longer be available next year. Finishing the chronicle doesn't end your campaign.
- **Start afresh.** Select **Abandon the Chronicle** on the first page and confirm. No ending is awarded. A new chronicle starts from the dynasty's circumstances on the day you open it.

<details>
<summary>Counting land, reaching a peak and recognising a major crisis</summary>

**Territory.** The census counts landed rulers of count rank or higher. A duke serving a king of the same dynasty counts as a ruler, but their counties count only once. Separate realms follow the chain of allegiance, not the number of houses in the family tree.

**The political centre** is the ruler of the largest such realm, not necessarily your character. At the peak, that ruler's capital and primary title become the old capital and principal title. Core troops come from the largest realm alone. The highest landed rank is dynasty-wide: 2 count, 3 duke, 4 king, 5 emperor, 6 hegemon. Zero means no qualifying landed ruler, not extinction.

**The peak** requires either:

- a king or higher and at least 20 counties across the dynasty; or
- a duke or higher, at least three qualifying landed rulers and at least 15 counties.

Before the first crisis, a new count replaces the peak if it still qualifies, neither rank nor county count has fallen and at least one has risen. All figures come from that one count, never from a mix of different years.

**Crises** include the death of the ruler recorded at the peak or the holder of the principal title, civil war, a dynastic claimant's challenge, defeat as a war leader, loss of the principal title or capital, and a drop of at least 25% in counties or 40% in core troops from the peak. One defeat, death or military setback cannot by itself trigger a downfall ending.

**A major crisis** means losing the principal title, confirmed flight from the capital or a loss of at least 40% of peak counties. The capital is lost only when neither its holder nor any liege above them belongs to the dynasty. Moving court, temporary occupation and granting the county to an outsider who remains under dynastic rule do not count.

**Annual counts** happen at most once per dynasty per year. With no player in the dynasty, wars and deaths can still leave a mark, but annual counts pause. Missing a full year resets consecutive counts; there is no catch-up. A review can reset a streak if its conditions no longer hold. When the last living member dies, the chronicle records the date of extinction without awarding a political ending.

</details>

## Five endings

You can lose the crown and build a new power base in exile. Or keep the realm intact for so long that the biwa player gives up waiting for your fall.

<details>
<summary>Reveal ending names and requirements (spoilers)</summary>

Shares refer to counties held now as a percentage of peak counties unless stated otherwise. Years are consecutive annual counts. Conditions are checked again when you finish.

| Ending | Years | Requirements |
| --- | ---: | --- |
| The Mighty Must Fall | 3 | The old capital is lost, at most 20% remains and nobody holds a landed kingdom or higher. Flight must be confirmed by the time you finish. A surviving but landless dynasty qualifies. |
| A House Scattered | 3 | The principal title is lost. At least two separate realms remain and the largest holds at most half of **current** counties. The Mighty Must Fall takes precedence if both are available. |
| The Afterglow of Glory | 3 | Some land remains, but no more than 50%. Rank has fallen or flight is confirmed and the capital is still lost. Neither downfall nor fragmentation conditions apply. |
| Those Who Defy Impermanence | 5 | After a major crisis, recover at least 80% of peak counties, regain at least the peak rank and cease to meet the fragmentation conditions. |
| The Biwa Player’s Defeat | 30 | Never suffer a major crisis. Keep the capital, principal title, at least the peak rank and at least 80% of peak counties. |

For example, falling from 30 counties to 18 is a major crisis. Return to 24, recover your peak rank and keep the dynasty from fragmenting for five consecutive counts to earn **Those Who Defy Impermanence**.

</details>

## Literature and media

### Tales of war

When you start a scenario or load a save, a passage appears on the loading screen with its book and chapter. The initial startup screen stays clear. Switch the game language to read the classical Japanese or the Simplified Chinese and English translations.

The 151 loading tip slots draw on 60 passages: 15 from [The Tale of Hōgen](sources/hogen.json), 15 from [The Tale of Heiji](sources/heiji.json) and 30 from [The Tale of the Heike](sources/heike.json). The chronicle events are original stories written for your dynasty.

The source is [Kokubun Taikan, vol. 8](https://dl.ndl.go.jp/pid/991360), edited by Maruoka Katsura and Matsushita Daisaburō (Itakuraya Shobō, 1904). Each entry records the chapter, scan number, original text, translations and verification status. [Library record and public domain notice](https://dl.ndl.go.jp/api/iiif/991360/manifest.json).

### Custom backgrounds and music

Both are optional. Install [uv](https://docs.astral.sh/uv/getting-started/installation/), close the game and launcher, then open PowerShell in the project root. On first run, uv prepares Python 3.11+ and the script's dependencies.

**Optional right-aligned tips and fixed startup image.** To prepare these layouts, point the command below at your own CK3 `game` folder (the one containing `gui/`). It reads the game's files without editing them. Run it before building a fixed startup image, or after a CK3 update. Existing working layouts need no rebuild. Without it, tips use the game's layout and rotating backgrounds still work.

```powershell
uv run --no-project python tools/build_gui.py --game "D:\SteamLibrary\steamapps\common\Crusader Kings III\game"
```

<details>
<summary>Set a fixed startup image and a rotating set of loading screens</summary>

1. Put PNG, JPEG, WebP, BMP or TIFF files under `assets/revise/`. Subfolders are included. Only if that directory is absent will the script use `assets/loading/`. It never mixes the two.
2. For a fixed startup image, name it `平家一门.png` at the top of the active image folder. Supply at least one other distinct image for scenarios and saves. Without a designated image, startup and loading share the same random pool.
3. Run the command below. On success, the script updates the project descriptor and any installed copy pointing to this folder.

```powershell
uv run tools/build_screens.py
```

To choose another startup image, give its path relative to the active image folder. Repeat the option on every rebuild:

```powershell
uv run tools/build_screens.py --first "月下一门.png"
```

The script respects EXIF orientation, fits images into 3840 × 2160 with black padding where needed and writes DXT1 DDS files. The startup image and its duplicates stay out of the random pool. Other unique images have equal weight and may repeat. If the pool would be empty, the script exits with code `2` and keeps the previous build.

Restore the game's or another mod's backgrounds without deleting your source images:

```powershell
uv run tools/build_screens.py --remove
```

For a private launcher cover, put `thumbnail.png` (1024 × 1024) in the project root. Add `picture="thumbnail.png"` to the root `descriptor.mod` only, then [sync the installation](#development).

</details>

<details>
<summary>Import local music into the native CK3 player</summary>

Use a dedicated album folder outside the project. Supply independently playable files you have permission to use, such as FLAC, MP3, WAV, OGG or M4A. The script scans subfolders without filtering by artist. It does not download music or decrypt NCM files.

Use the first command after the quick start. Use the second instead to register `JoushaHissui.mod` during import. Replace the example folder with your own.

```powershell
uv run tools/build.py "$HOME\Music\CK3-OST"

uv run tools/build.py "$HOME\Music\CK3-OST" --install
```

Pass your album folder explicitly, or save its absolute path as one unquoted UTF-8 line in `.work/music-source.txt` (create `.work/` if needed). This setting stays on your machine. An explicit folder takes priority. Without either, the importer stops before scanning.

Check `Valid` and review skips and warnings in `.work/report.json`. A first import with no usable tracks won't create an empty album. Exit code `2` can mean no valid tracks or invalid arguments.

In the native player, enable the category or individual tracks. Events can interrupt automatic playback. The list order doesn't force playback order, and the main menu music is unchanged.

**Always supply the full library when updating.** Unchanged tracks are reused. If any valid tracks are found, the new list replaces the old one, dropping missing or damaged tracks. If none are valid, the previous build stays intact. Source files are never modified.

- Only the first audio stream is used. OGG Vorbis is copied, Vorbis in other containers is remuxed, and other audio is encoded with FFmpeg `libvorbis -q:a 6`. The script does not request a new sample rate, channel count or gain.
- Titles come from `title` or the filename without its `Artist - ` prefix. Sorting uses disc number, track number and natural relative filename order. Missing disc tags use the [PCCG-02079 track list](https://vgmdb.net/album/115421) to identify the 13 tracks on disc two.
- Matching sample rate, channel count and decoded PCM indicate a duplicate. Different recordings with the same title get a warning. Decode failures, silence, format mismatches and duration differences over 0.25 seconds are skipped. Unusual length or volume prompts a listening check.
- `.work/tracks.json` stores probe results, hashes and levels. Don't edit `.work/`, `music/heike2021/`, `heike2021_*.txt` or `heike2021_l_*.yml` by hand.

</details>

> [!IMPORTANT]
> The repository includes no soundtrack, screenshots or cover art. Use only local assets you have permission to use. Do not bundle them with the mod or upload them to the Steam Workshop. `.gitignore` cannot prevent launcher uploads.

## Compatibility

Neither All Under Heaven nor Shogunate is required. If you use either, place **Josha Hissui** below it in the playset so it loads later. Check the order of any mods that replace entire music or loading screen directories.

| Symptom | What to check |
| --- | --- |
| The launcher can't find the mod | The external file must be `JoushaHissui.mod`, not `.mod.txt`. Update `path` after moving the folder. The scripts will not overwrite a descriptor pointing elsewhere. |
| No decision to begin | Enable the playset and choose a character with a dynasty. If someone has already started the chronicle, look for **Review the Rise and Fall of Our Line** instead. |
| Blank or unchanging backgrounds | Without custom images, check `replace_path` in both descriptors. Otherwise check the random pool and look for conflicts with `gui/preload/frontend_loadingscreen.gui`. |
| Missing literary passages | Check for other mods replacing `LOADING_TIP_*` or `gui/frontend_loadingscreen_savegame.gui`. |
| No music category | Confirm valid tracks in the report, then check load order and overrides of music definitions or categories. |

**To uninstall**, remove the mod from the playset and move the external `JoushaHissui.mod` out of the Documents mod folder. Leave the game installation alone.

## Development

Original, separable Python tools and tests use [MIT](LICENSES/MIT.txt). Original guides and badge artwork use [CC BY 4.0](LICENSES/CC-BY-4.0.txt). **Neither license covers the mod as a whole**, its gameplay scripts, literary translations or third-party assets. See [Licenses](LICENSE.md) for attribution and reuse terms.

This unofficial, non-commercial mod is not affiliated with or endorsed by Paradox Interactive. [Third-party notices](THIRD_PARTY_NOTICES.md) · [Contributing](CONTRIBUTING.md) · [Changelog](CHANGELOG.md)

**One checkout for play and distribution.** Edit the gameplay files in place. Change the mod version, name, tags and supported CK3 version only in [distribution/descriptor.mod](distribution/descriptor.mod). Close CK3 and its launcher, then run:

```powershell
uv run --no-project python tools/build_release.py --sync-local
```

This updates the local descriptor, Windows launcher registration and version badges, then builds a clean ZIP in `dist/`. It leaves local media and saves alone. Omit `--sync-local` to package only. Review rights before sharing; never upload the working directory or private Git history.

Write commit subjects and bodies, annotated tag messages, and GitHub release titles and notes in English. Use `vMAJOR.MINOR.PATCH` for release tags. Keep the player guides and in-game text in all three languages.

| Area | Files |
| --- | --- |
| Decisions and narrative | [Decisions](common/decisions/heike_decisions.txt) · [Events](events/heike_chronicle.txt) · [English text](localization/english/heike_chronicle_l_english.yml) |
| Dynasty records | [Annual and wartime hooks](common/on_action/heike_chronicle.txt) · [Census](common/scripted_effects/heike_census.txt) · [Chapters](common/scripted_effects/heike_chronicle.txt) |
| Balance | [Thresholds](common/script_values/heike_values.txt) · [Endings](common/scripted_triggers/heike_outcomes.txt) |
| Literature and media | [Sources](sources/) · [Tips](tools/build_tips.py) · [Backgrounds](tools/build_screens.py) · [Music](tools/build.py) |

<details>
<summary>Rebuild the tips in all three languages and run offline tests</summary>

Scan numbers refer to digital images, not printed pages. Set `verified: true` only after checking the original. The generator rejects duplicates and unverified entries but cannot proofread quotations.

```powershell
# Regenerate all three languages after editing the sources
uv run --no-project python tools/build_tips.py

# Test ending thresholds, background installation and removal, and audio import
uv run --no-project python tests/test_chronicle.py
uv run tests/test_screens.py
uv run --no-project --with ffmpeg-binaries==1.1.0 python tests/test_build.py
```

The ending tests read the actual triggers without simulating the game engine. The image and audio tests use temporary folders and don't install test assets.

</details>

<details>
<summary>In-game checks and log search</summary>

Start with a separate test save and only this mod enabled. Repeat with your usual playset, All Under Heaven and Shogunate separately.

- [ ] Start, save, reload and pass the title to a dynastic heir. The start date must persist. Repeated reviews must not add years. Abandon and restart to clear past crises.
- [ ] Check temporary military losses, loss and recovery of the capital, fragmentation, a playable landless dynasty, restoration and long stability. Extinction must not grant a political ending.
- [ ] Check the startup image, random backgrounds, tips and progress bar. Restart as prompted when switching among English, Simplified Chinese and Japanese.
- [ ] Check category, count, titles and ordering in the native player. Try the first and last tracks, pause, skip, automatic playback and category toggles.

After exiting, search the latest `error.log`:

```powershell
$ck3 = Join-Path ([Environment]::GetFolderPath('MyDocuments')) 'Paradox Interactive\Crusader Kings III'
Select-String -LiteralPath "$ck3\logs\error.log" -Pattern 'heike|JoushaHissui|LOADING_TIP|loading_screens|music_player_categories|music/in_game|\.ogg|FMOD'
```

</details>
