# Crisp34 MIP

An independent edition of [Segment34 MkII 4.6.2](https://github.com/ludw/Segment34mkII/tree/4a463100322ed33653c826dae702b74c04324054) for Forerunner 255 and Forerunner 255 Music. It uses its own application ID and icon. The original watch face and its settings remain separate.

The default Orange theme uses a seven-segment clock and matching 20 px lower digits. All examples below use the project’s bitmap fonts and synthetic data. Actual MIP colors depend on lighting.

| Logo · default | Lines | Blended | Dots |
| --- | --- | --- | --- |
| ![Logo](docs/store/logo.png) | ![Lines](docs/store/lines.png) | ![Blended](docs/store/blended.png) | ![Dots](docs/store/dots.png) |

## Settings

- **Top Part shows** defaults to **Three rows (one field at the top)**. The first row shows just one centered value. **Top field (three rows)** defaults to the next sunrise (↑) or sunset (↓). Without location data it shows `--`.
- **Line 1 above clock shows** and **Line 2 above clock shows** control the middle and lower rows. Their defaults are temperature, wind and precipitation chance together, then weather conditions. The rows use 16 px solid strokes and shrink long readings to fit.
- **Two large fields only (no weather rows)** keeps separate left and right choices with 22 px digits and 10 px labels. Set one to **Hidden** to center the other. The classic layouts are also available.
- **Clock font** offers the Logo, 34-segment and 17-segment faces. **Bottom field font style** offers Logo, Lines, Blended and Dots. Saved style IDs still select the same designs.
- **Bottom field font size** offers Large (20 px) and Small (13 px). Rows wider than ten digit cells use compact digits to prevent overlap. The last field keeps its selected size. Labels and values default to centered alignment.
- **Clock background pattern** and **Data field background pattern** independently select Classic, Light or Outline. Defaults are Classic and Light. Each background still has its own on/off switch.
- The default weather line uses spaces between temperature, wind and rain probability. The date, labels and weather use the original Latin bitmap fonts. The watch face and settings have no Chinese localization. Devices without a matching locale use the English resources.
- Weather, daily totals and sun events are cached within each minute. Side bars refresh at most once per 15 seconds during normal use. Active seconds reuse the retained MIP frame between data ticks. Sleep seconds are off by default. Battery impact has not been measured on hardware.

## Build and verification

Install the Connect IQ SDK and both device profiles. Put the SDK bin directory on PATH and set CIQ_DEV_KEY to your private signing key outside the repository. The offline checks use Python 3 and Pillow.

```sh
python3 tools/font-gen/top.py  # Rebuild the top fonts from the MkII bitmaps
python3 tools/font-gen/logo_clock.py
python3 tools/font-gen/mip.py
python3 tests/verify_mip.py
bash scripts/package.sh
# With Connect IQ Simulator running
monkeydo bin/Crisp34-fr255-test.prg fr255 -t
monkeydo bin/Crisp34-fr255m-test.prg fr255m -t
```

Only use the PRG for the corresponding device. Store submission uses the signed IQ export. See [release checks](docs/store/release.md), [store copy](docs/store/listing.md) and [privacy notice](docs/store/privacy.md).

## Credits and license

Based on the Monkey C source and bitmap fonts of Segment34 MkII by ludw. Copyright (c) 2025 Ludvig Wadenstein. Distributed under the [MIT License](LICENSE). The upstream notice is included in the watch face settings. Keep the license with any separately distributed build. This project is independently maintained.
