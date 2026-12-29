# Crisp34 MIP

An independent edition of [Segment34 MkII 4.6.2](https://github.com/ludw/Segment34mkII/tree/4a463100322ed33653c826dae702b74c04324054) for Forerunner 255 and Forerunner 255 Music. It uses its own application ID and icon. The original watch face and its settings remain separate.

Crisp34 MIP 保留 MkII 的 34 段时间和日期。顶部默认只显示日出、日落，数字从 8 px 放大到 22 px，标签从 5 px 放大到 10 px。底部所有数值默认使用实线大字（20 px）。原版设置不会自动迁移。

| Dots · 点阵 | Blended · 混合 | Lines · 实线（默认） |
| --- | --- | --- |
| ![Dots](docs/store/dots.png) | ![Blended](docs/store/blended.png) | ![Lines](docs/store/lines.png) |

Offline renders with sample values and background dots disabled. 图片为关闭底纹后的离线位图示例。

## Settings

- **Top Part shows** defaults to **Two large fields only (no weather rows)**. Sunrise and sunset use solid 22 px digits with 10 px labels. Change **Top left field** and **Top right field** independently. Set one to **Hidden** to center the other. Long readings use a smaller font to fit.
- Select a classic layout to bring back both lines above the clock. Their settings are preserved while the large layout is active.
- **Bottom field font style** changes all lower values together. Choose Dots, Blended or Lines (highest contrast).
- **Bottom field font size** switches between Large (20 px) and Small (13 px).
- **Lines (highest contrast)** and **Large** are the defaults for all lower values. Turn **Show data fields background** off to remove the background pattern.

顶部左右两项可在 **Top left field** 和 **Top right field** 中更换。将一项设成 **Hidden**，另一项会自动居中。要恢复月相和两行天气，在 **Top Part shows** 中选择 **Two small data fields and Moon phase**。

底部首次安装即为 **Lines (highest contrast)** 和 **Large**。如需隐藏底纹，可关闭 **Show data fields background**。两档字号都支持三种样式。底部标签、数据项和顶部布局彼此独立。

## Build and verification

Install the Connect IQ SDK and both device profiles. Put the SDK bin directory on PATH and set CIQ_DEV_KEY to your private signing key outside the repository. The offline checks use Python 3 and Pillow.

```sh
python3 tools/font-gen/top.py  # Rebuild the two top fonts from the MkII bitmaps
python3 tests/verify_mip.py
bash scripts/package.sh
# With Connect IQ Simulator running
monkeydo bin/Crisp34-fr255-test.prg fr255 -t
monkeydo bin/Crisp34-fr255m-test.prg fr255m -t
```

Only use the PRG for the corresponding device. Store submission uses the signed IQ export. See [release checks](docs/store/release.md), [store copy](docs/store/listing.md) and [privacy notice](docs/store/privacy.md).

## Credits and license

Based on the Monkey C source and bitmap fonts of Segment34 MkII by ludw. Copyright (c) 2025 Ludvig Wadenstein. Distributed under the [MIT License](LICENSE). The upstream notice is included in the watch face settings. Keep the license with any separately distributed build. This project is independently maintained.
