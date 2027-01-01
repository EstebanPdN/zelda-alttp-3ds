<h1 align="center">A Link to the Past 3DS</h1>

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases"><img src="https://img.shields.io/github/v/release/EstebanPdN/zelda-alttp-3ds?include_prereleases&amp;sort=date&amp;display_name=tag&amp;label=release&amp;color=207451" alt="Newest release including prereleases" height="22"></a>
  <a href="#download-and-installation"><img src="https://img.shields.io/badge/dynamic/xml?url=https%3A%2F%2Festebanpdn.github.io%2Fforge-store.html&amp;query=%28%2F%2F%2A%5B%40data-store-repo%3D%27EstebanPdN%2Fzelda-alttp-3ds%27%5D%2F%2F%2A%5B%40class%3D%27store-chip+is-console%27%5D%29%5B1%5D&amp;label=platform&amp;color=466982" alt="3DS compatibility in the Forge catalog" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases"><img src="https://img.shields.io/github/downloads/EstebanPdN/zelda-alttp-3ds/total?label=downloads&amp;color=29698A" alt="Downloads of all GitHub release assets, including checksums and QR codes" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/latest"><img src="https://img.shields.io/github/v/release/EstebanPdN/zelda-alttp-3ds?label=stable&amp;display_name=tag" alt="Latest stable release" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds"><img src="https://img.shields.io/github/stars/EstebanPdN/zelda-alttp-3ds?style=flat&amp;color=a56c19&amp;label=stars" alt="GitHub stars" height="22"></a>
</p>

<p align="center">
  <img width="1200" alt="A Link to the Past on two Nintendo 3DS screens" src="docs/images/showcase-rounded.webp" />
</p>

<p align="center">
  <strong>Return to Hyrule. Keep the map close.</strong><br>
  A Link to the Past, adapted for two Nintendo 3DS screens.
</p>

<p align="center">
  <a href="#download-and-installation">Download</a> ·
  <a href="#features">Features</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="#community-and-bug-reports">Community</a>
</p>

<p align="center">
  <a href="https://estebanpdn.github.io/"><img src="docs/images/website.svg" alt="Website" width="142" height="46"></a>
  <a href="https://estebanpdn.github.io/discord"><img src="docs/images/discord-official.svg" alt="Join Discord" width="166" height="46"></a>
  <a href="https://www.youtube.com/@EstebansForge"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/youtube.svg" alt="YouTube" width="142" height="46"></a>
  <a href="https://www.patreon.com/c/EstebanPdN"><img src="docs/images/patreon.svg" alt="Support on Patreon" width="216" height="46"></a>
</p>

<!-- <a href="https://ko-fi.com/estebanpdn"><img src="docs/images/kofi.svg" alt="Support EstebanPdN on Ko-fi" width="190" height="46"></a> -->

Nintendo 3DS dual-screen port of Zelda3.

This project was developed with the help of [OpenAI Codex](https://openai.com/codex/) and [Claude Code](https://claude.com/product/claude-code). Learn more about the development process [here](AI_DEVELOPMENT.md).

This project is based on open-source work from:

- Original reverse-engineered Zelda3 engine: https://github.com/snesrev/zelda3
- Android port base: https://github.com/Waterdish/zelda3-android
- Dual-screen Android branch used as the 3DS source base:
  https://github.com/samyost1/zelda3-android

No ROM or extracted game asset package is distributed in this repository. Each
user must provide their own legally obtained USA, unheadered ROM on their own
3DS SD card.

Version [4.1](docs/v4.1.md) adds Japanese game and menus, direct `.zspr` skins,
language corrections and fixes for WIDE, maps, menus and new randomizer seeds.
Experimental [4.2-E2](docs/v4.2-E2.md) adds Simplified Chinese and revised WIDE scenery. Stable 4.1 remains available.
The development version supports ten languages (Korean included), character mods, a native randomizer and
fifteen quality-of-life options.
See [development and build boundaries](docs/development.md) for source organization
and the disabled developer scenarios.

## Features

<table>
  <tr>
    <td width="50%" valign="top"><strong>Return to Hyrule</strong><br>A native dual-screen adaptation based on Zelda3 and its Android ports.</td>
    <td width="50%" valign="top"><strong>Made for two screens</strong><br>400×240 gameplay above; live maps, gear, items and touch settings below.</td>
  </tr>
  <tr>
    <td width="50%" valign="top"><strong>Choose your view</strong><br>Wide, stretched and original presentation, with persistent per-ROM settings and turbo options.</td>
    <td width="50%" valign="top"><strong>Keep it current</strong><br>Stable / Pre-release updates, on-device ROM extraction and quick diagnostic checkpoints.</td>
  </tr>
</table>

### Feature details

- Top screen: 400x240 gameplay.
- Bottom screen: 320x240 live map, dungeon map, gear view, item selection and
  touch settings.
- First launch extracts `zelda3_assets.dat` locally from the user's ROM.
- Display modes: wide mod, stretched original and original aspect.
- Turbo speed: off, x2, x3, x4 or x5.
- New 3DS: ZL or C-stick can hold turbo when turbo is enabled.
- Quick diagnostics: press `L + R + A` to create a dump with memory files,
  physical 400x240/320x240 screen captures, raw display framebuffers and a
  validated `load-state.bin` checkpoint. Audio pauses during capture and a
  `DUMP SAVED` notice confirms complete success on the top screen.
- Developer settings can load the newest dump checkpoint for the active ROM
  profile and optionally show the current FPS on the top screen.
- PICA200/Citro2D presentation for both screens with nearest-neighbor sampling
  and RGB565 display output.
- PICA200 GPU rendering on Old 3DS, with automatic software fallback for
  unsupported effects. New 3DS uses its existing CPU renderer.
- Native 400x240 WIDE mode, fixed-camera edge corrections and persistent
  per-ROM display, zoom, turbo and control settings.
- Responsive map controls and independent heart updates on Old 3DS.
- Fixed-step 60 Hz gameplay timing with bounded catch-up instead of making
  game speed depend on when a VBlank wait returns.
- Parallel PPU scanline rendering on Core 0 and Core 1, plus Core 2 on New 3DS,
  with persistent tile-row caches and frame-time diagnostics in quick dumps.
- HOME Menu banner uses a lightweight custom CGFX 3D logo model with the
  supplied hover sound converted to a short PCM WAV.

<a id="installation"></a>

## Download and installation

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.1"><strong>Stable v4.1</strong></a> · <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/latest">Latest stable release</a>
</p>

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/download/v4.1/zelda3-3ds-v4.1.cia"><img src="docs/images/download-cia.svg" alt="Download A Link to the Past 3DS CIA" width="210" height="46"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/download/v4.1/zelda3-3ds-v4.1.3dsx"><img src="docs/images/download-3dsx.svg" alt="Download Homebrew Launcher 3DSX" width="210" height="46"></a>
</p>

Install the CIA, then create this directory on the SD card:

```text
sdmc:/3ds/Zelda 3DS/
```

Place a legally obtained USA, unheadered ROM there. The preferred filename is
`zelda3.sfc`, but the setup also accepts other `.sfc` or `.smc` filenames.

Audio requires:

```text
sdmc:/3ds/dspfirm.cdc
```

Luma3DS can create this file from the console's own firmware through Rosalina's
`Dump DSP firmware` command.

## Releases

[Stable v4.1](https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.1) · [Experimental v4.2-E2](https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.2-E2) · [Changelog](CHANGELOG.md)

The v4.1 release includes a CIA, a 3DSX, checksums and an FBI QR code.

## Documentation

| Guide | Purpose |
| --- | --- |
| [Repository map](docs/REPOSITORY.md) | Source layout and maintenance conventions. |
| [3DS controls and diagnostics](platform/3ds/README.md) | Platform setup, input and bug-report captures. |
| [Updates](#updates) | Channels, release notes, installation and restart behavior. |
| [Building](#building) | Toolchain, SDL2 source and CIA packaging. |
| [Changelog](CHANGELOG.md) | Version history and changes. |

## Building

Requirements:

- devkitARM, libctru and 3ds-cmake under `DEVKITPRO`
- `makerom` and `bannertool` for CIA packaging
- the vendored SDL2 source in `third_party/SDL2`
- `banner.cgfx` is prebuilt in `platform/3ds/assets`; it was generated from
  the supplied 2.0 Blender logo model.

Build:

```sh
platform/3ds/build.sh
```

The script writes `zelda3-3ds.3dsx` to `build-3ds/game/`. Set `MAKEROM` and
`BANNERTOOL` to the corresponding executables to build the CIA as well.

## Use of AI

Everyone has explicit permission to let AI tools and agents access, clone and index this repository. You may provide EstebanPdN’s original code and documentation in this repository to any AI system for context, training or fine-tuning. You may also use AI to adapt and reuse those contributions in new projects, including commercial ones, without asking for further permission. Follow the licenses that apply to the code you use and keep all required notices. This permission excludes game data, game images and other third-party materials.

## License and legal notice

The Zelda3 engine retains the **MIT license** and copyright notices in
[engine/LICENSE.txt](engine/LICENSE.txt), which also contains the Opus notice.
SDL2, SDL2_mixer and other dependencies retain their own licenses. These
component licenses do not grant rights to Nintendo game content.

This repository contains only source code, build scripts, redistributable port
assets and patch/extraction logic. It does not include a ROM, extracted game
assets, or `zelda3_assets.dat`.

Users are responsible for providing their own legally obtained compatible ROM.

## Credits

This port builds on **snesrev**, **Waterdish**, **samyost1** and **JeodC**.
Thanks to [999sian](https://github.com/999sian), [arth78](https://github.com/arth78), [Archaistic](https://github.com/Archaistic) and everyone who submitted
patches, tested builds, opened issues or suggested improvements.

Special thanks to [Snipy44300](https://github.com/Snipy44300) for the community
pack and French Canadian work, and to the original mod, skin and translation
authors. 3D banner work is by [Phibonacci](https://github.com/Phibonacci), based
on the model by [TiraArt](https://sketchfab.com/TiraArt).

See **[full credits and contribution links](CREDITS.md)** for the PR authors,
reporters, the community pack's original creators, the six bundled skin artists,
translation teams, randomizer sources and other reused work.

## Updates

In Settings > Update, choose Stable or Pre-release. Tap the release name to
read its changelog on the top screen, with Prev/Next below for more pages.
Choose Download Update and confirm installation, then reopen the game.
Save in-game before installing. Startup checks also indicate newer releases.

Version [v4.1](https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.1)
is the latest stable release. Select the Stable channel to install it.

Settings is Screen, Turbo Speed, Developer, Update, Restart. Restart returns to
the startup home and starts the game fresh; existing saves remain.

Version 3.1 uses the native HID contact flag for touch press and release detection,
including startup and releases with residual coordinates. Physical coordinates
remain protected from SDL viewport transforms. The last 32 touch selections
are included in diagnostic dumps. Use the FBI QR if touch controls prevent
opening Update.

<a id="bug-reports"></a>

## Community and bug reports

[Join the project Discord](https://estebanpdn.github.io/discord) for updates, testing,
suggestions and support. Use [GitHub issues](https://github.com/EstebanPdN/zelda-alttp-3ds/issues)
for reproducible reports, including your version, console model and steps to
reproduce the problem.

Press `L + R + A` while the issue is visible. Captures go to
`sdmc:/3ds/Zelda 3DS/dumps/`. They include memory and a loadable game state.
Keep full dumps private. Review screenshots and logs before sharing them.

---

<p align="center">
  <a href="https://estebanpdn.github.io/">Esteban’s Forge</a> ·
  <a href="https://estebanpdn.github.io/discord">Discord</a> ·
  <a href="#documentation">Documentation</a> ·
  <a href="#license-and-legal-notice">License and notices</a><br>
  <sub>An independent fan project. Game names and content belong to their respective owners.</sub>
</p>
