<h1 align="center">A Link to the Past 3DS</h1>

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Festebanpdn.github.io%2Fdata%2Fport-downloads.json&amp;query=%24.alttp.versions%5B0%5D.tag&amp;label=release&amp;color=207451&amp;cacheSeconds=3600" alt="Latest release including prereleases" height="22"></a>
  <a href="#download-and-installation"><img src="https://img.shields.io/badge/dynamic/xml?url=https%3A%2F%2Festebanpdn.github.io%2Fforge-store.html&amp;query=%28%2F%2F%2A%5B%40data-store-repo%3D%27EstebanPdN%2Fzelda-alttp-3ds%27%5D%2F%2F%2A%5B%40class%3D%27store-chip+is-console%27%5D%29%5B1%5D&amp;label=platform&amp;color=466982" alt="3DS compatibility in the Forge catalog" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases"><img src="https://img.shields.io/github/downloads/EstebanPdN/zelda-alttp-3ds/total?label=downloads&amp;color=29698A" alt="Downloads of all GitHub release assets, including checksums and QR codes" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/issues"><img src="https://img.shields.io/github/issues/EstebanPdN/zelda-alttp-3ds?label=issues&amp;color=7559A2" alt="Open issues" height="22"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds"><img src="https://img.shields.io/github/stars/EstebanPdN/zelda-alttp-3ds?style=flat&amp;color=a56c19&amp;label=stars" alt="GitHub stars" height="22"></a>
</p>

<p align="center">
  <img width="1200" alt="A Link to the Past on two Nintendo 3DS screens" src="docs/images/showcase-rounded.webp" />
</p>

<p align="center">
  <strong>A native port of <em>The Legend of Zelda: A Link to the Past</em> for Old and New Nintendo 3DS.</strong>
</p>

<p align="center">
  <a href="#download-and-installation">Download</a> ·
  <a href="#features">Features</a> ·
  <a href="#controls">Controls</a> ·
  <a href="#building">Build guide</a> ·
  <a href="#credits">Credits</a> ·
  <a href="#community-and-bug-reports">Bug reports</a>
</p>

<p align="center">
  <a href="https://estebanpdn.github.io/"><img src="docs/images/website.svg" alt="Website" width="142" height="46"></a>
  <a href="https://estebanpdn.github.io/discord"><img src="docs/images/discord-official.svg" alt="Join Discord" width="166" height="46"></a>
  <a href="https://www.youtube.com/@EstebansForge"><img src="https://raw.githubusercontent.com/EstebanPdN/CitroGX/1954162cdf331aaa0b5793b4b95fcc43497b8c1d/docs/images/youtube.svg" alt="YouTube" width="142" height="46"></a>
  <a href="https://www.patreon.com/c/EstebanPdN"><img src="docs/images/patreon.svg" alt="Support on Patreon" width="216" height="46"></a>
</p>

<p align="center">This project was developed with the help of <a href="https://openai.com/codex/">OpenAI Codex</a> and <a href="https://claude.com/product/claude-code">Claude Code</a>.</p>

<a id="feature-details"></a>

## Features

Explore Hyrule on the upper screen. The touch screen follows Link on the world map and shows dungeon floors, equipment and items.

<p align="center">
  <img src="https://raw.githubusercontent.com/EstebanPdN/estebanpdn.github.io/8a0bf8b0bfa7a591c1e2abbf6f262931583fd488/public/assets/captures/a-link-to-the-past/v4-light-world.webp" alt="The Light World on the upper screen and the live map on the lower screen" width="720">
</p>

- Switch between widescreen, stretched and original proportions. Each ROM keeps its own settings.
- Load `.zspr` character skins and generate randomizer seeds on the console.
- Set turbo from 2× to 5×. On New 3DS, hold ZL or the C-Stick to use it.

<p align="center">
  <img src="https://raw.githubusercontent.com/EstebanPdN/estebanpdn.github.io/8a0bf8b0bfa7a591c1e2abbf6f262931583fd488/public/assets/captures/a-link-to-the-past/17-mods.webp" alt="Character mods on the 3DS" width="48%">
  <img src="https://raw.githubusercontent.com/EstebanPdN/estebanpdn.github.io/8a0bf8b0bfa7a591c1e2abbf6f262931583fd488/public/assets/captures/a-link-to-the-past/19-randomizer.webp" alt="Randomizer settings on the 3DS" width="48%">
</p>

<a id="controls"></a>

<details>
<summary>Controls and shortcuts</summary>

Move with the D-Pad or Circle Pad. Tap the map, gear and inventory tabs to change the lower screen. Use **Settings** to save controls, zoom and turbo speed for each ROM. See the [3DS controls guide](platform/3ds/README.md).

</details>

<a id="installation"></a>
<a id="releases"></a>

## Download and installation

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.1"><strong>v4.1 files and release notes</strong></a> · <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/latest">Latest stable release</a>
</p>

<p align="center">
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/download/v4.1/zelda3-3ds-v4.1.cia"><img src="docs/images/download-cia.svg" alt="Download A Link to the Past 3DS CIA" width="210" height="46"></a>
  <a href="https://github.com/EstebanPdN/zelda-alttp-3ds/releases/download/v4.1/zelda3-3ds-v4.1.3dsx"><img src="docs/images/download-3dsx.svg" alt="Download Homebrew Launcher 3DSX" width="210" height="46"></a>
</p>

Use your own **USA, unheadered SNES ROM**. Both downloads support Old and New 3DS.

1. Install the CIA with FBI or put the 3DSX in `sdmc:/3ds/` for the Homebrew Launcher.
2. Put `zelda3.sfc` in `sdmc:/3ds/Zelda 3DS/`. Other `.sfc` and `.smc` filenames also work.
3. Start the game. It creates `zelda3_assets.dat` from your ROM on the SD card.

**No sound?** Open the Luma3DS Rosalina menu and choose **Miscellaneous options → Dump DSP firmware**. This creates `sdmc:/3ds/dspfirm.cdc`.

<a id="updates"></a>

Save before opening **Settings → Update**. Choose **Stable** or **Pre-release**, read the changes, then select **Download Update**. Reopen the game when it finishes.

[Stable v4.1](docs/v4.1.md) adds Japanese and direct skin loading. [Experimental v4.2-E2](https://github.com/EstebanPdN/zelda-alttp-3ds/releases/tag/v4.2-E2) adds Simplified Chinese and [widescreen fixes](docs/v4.2-E2.md). [Changelog](CHANGELOG.md)

## Powered by CitroGX

The development build uses [CitroGX](https://github.com/EstebanPdN/CitroGX) to draw the SNES backgrounds, sprites and overlays on the 3DS GPU. The stable v4.1 download uses the earlier renderer. [Rendering notes](https://github.com/EstebanPdN/CitroGX/pull/5)

## Building

Install devkitARM, libctru and 3ds-cmake under `DEVKITPRO`. The build uses the included SDL2 source in `third_party/SDL2` and the prebuilt HOME Menu banner in `platform/3ds/assets`.

```sh
platform/3ds/build.sh
```

The script writes `zelda3-3ds.3dsx` to `build-3ds/game/`. Set `MAKEROM` and
`BANNERTOOL` to the corresponding executables to build the CIA as well.

<a id="documentation"></a>

<details>
<summary>Documentation and guides</summary>

| Guide | Purpose |
| --- | --- |
| [Repository map](docs/REPOSITORY.md) | Source layout and maintenance conventions. |
| [3DS controls and diagnostics](platform/3ds/README.md) | Platform setup, input and bug-report captures. |
| [Updates](#updates) | Channels, release notes, installation and restart behavior. |
| [Building](#building) | Toolchain, SDL2 source and CIA packaging. |
| [Changelog](CHANGELOG.md) | Version history and changes. |

</details>

[Development notes](docs/development.md) · [How I developed this project](AI_DEVELOPMENT.md)

<a id="license-and-legal-notice"></a>

## License

The Zelda3 engine retains the **MIT license** and copyright notices in
[engine/LICENSE.txt](engine/LICENSE.txt), which also contains the Opus notice.
SDL2, SDL2_mixer and other dependencies retain their own licenses. These
component licenses do not grant rights to Nintendo game content.

This repository contains only source code, build scripts, redistributable port
assets and patch/extraction logic. It does not include a ROM, extracted game
assets, or `zelda3_assets.dat`.

Users are responsible for providing their own legally obtained compatible ROM.

## Credits

This port builds on [snesrev](https://github.com/snesrev/zelda3), [Waterdish](https://github.com/Waterdish/zelda3-android), [samyost1](https://github.com/samyost1/zelda3-android) and **JeodC**.
Thanks to [999sian](https://github.com/999sian), [arth78](https://github.com/arth78), [Archaistic](https://github.com/Archaistic) and everyone who submitted
patches, tested builds, opened issues or suggested improvements.

Special thanks to [Snipy44300](https://github.com/Snipy44300) for the community
pack and French Canadian work, and to the original mod, skin and translation
authors. 3D banner work is by [Phibonacci](https://github.com/Phibonacci), based
on the model by [TiraArt](https://sketchfab.com/TiraArt).

See **[full credits and contribution links](CREDITS.md)** for the PR authors,
reporters, the community pack's original creators, the six bundled skin artists,
translation teams, randomizer sources and other reused work.

<a id="bug-reports"></a>

## Community and bug reports

[Join the Discord](https://estebanpdn.github.io/discord) for help. [Open an issue](https://github.com/EstebanPdN/zelda-alttp-3ds/issues) with your console model, version and steps to reproduce the problem.

Press **L + R + A** while the issue is visible. Wait for **DUMP SAVED**. Reports under `sdmc:/3ds/Zelda 3DS/dumps/` include memory, screenshots and a checkpoint. Keep full dumps private. Review screenshots and logs before sharing them.
