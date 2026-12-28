# Third-party notices

These references identify sources and dependencies. They do not convey permission to redistribute them or imply endorsement.

## Crusader Kings III

Jōsha Hissui is an unofficial mod. Under the [Paradox Interactive User Agreement](https://legal.paradoxplaza.com/eula?locale=en) (updated 21 January 2026):

- **§1 — License.** Paradox and its licensors retain rights in the game and services. The standard license is personal and non-commercial.
- **§5 — User Generated Content.** Unless otherwise agreed, mods must be non-commercial, free and freely available when published. Creators are responsible for clearing the material they use. Their rights extend only to their original contributions. Making UGC available grants Paradox and its affiliates broad, perpetual, irrevocable rights as described in §5.

Review the current agreement before sharing anything. The clean ZIP contains no game GUI files. Optional startup and save-loading layouts are generated locally from the player's own CK3 installation. Keep those layouts and any game-derived templates private.

## Literary passages

The Japanese passages in `sources/hogen.json`, `sources/heiji.json` and `sources/heike.json` come from *Kokubun Taikan*, vol. 8 (国文大観. ８　歴史部２雑), edited by Maruoka Katsura and Matsushita Daisaburō, Itakuraya Shobō, 1904. Each entry cites its chapter and scan.

Source: 国立国会図書館 National Diet Library, JAPAN. The [IIIF manifest for item 991360](https://dl.ndl.go.jp/api/iiif/991360/manifest.json) records **PDM** (Public Domain Mark) for this edition. That designation does not cover the modern English and Simplified Chinese translations. No page images are bundled.

## Music and artwork

`tools/build.py` uses 13 disc-two titles to sort tracks when disc tags are missing. The reference album is Kensuke Ushio's *The Heike Story* soundtrack, PCCG-02079 ([Pony Canyon catalogue](https://www.ponycanyon.co.jp/music/PCCG000002079); [VGMdb track listing](https://vgmdb.net/album/115421)). The titles are identification metadata, not a license to the compositions or recordings.

The seasonal README banners in `docs/banners/` were generated with Gemini Omni Flash and retouched and animated locally. They are illustrations, not gameplay footage. The ZIP includes the two silent loops and their still frames for offline reading.

Use only media you have permission to use. Keep personal audio, imported track lists, illustrations, screenshots, cover art and converted textures local. The clean ZIP excludes those files.

## Development tools

[Python](https://www.python.org/) and [uv](https://docs.astral.sh/uv/) run the optional tools. Image conversion uses [Pillow](https://pypi.org/project/pillow/12.2.0/). Audio import uses [ffmpeg-binaries 1.1.0](https://pypi.org/project/ffmpeg-binaries/1.1.0/) for [FFmpeg and ffprobe](https://ffmpeg.org/legal.html). These tools and their dependencies are obtained separately, remain subject to their own terms and are not bundled in the ZIP.
