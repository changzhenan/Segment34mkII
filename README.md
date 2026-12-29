# Crisp34 MIP

An independent edition of [Segment34 MkII 4.6.2](https://github.com/ludw/Segment34mkII/tree/4a463100322ed33653c826dae702b74c04324054) for Forerunner 255 and Forerunner 255 Music. It uses its own application ID and icon. The original watch face and its settings remain separate.

Crisp34 MIP 保留 MkII 的 34 段时间和日期。顶部默认显示三行 16 px 实线字。第一行只显示一个居中字段，默认显示下一次日出（↑）或日落（↓）。第二行显示气温、风向风速和降水概率，第三行显示天气状况。底部所有数值默认使用实线大字（20 px）。原版设置不会自动迁移。

| Dots · 点阵 | Blended · 混合 | Lines · 实线（默认） |
| --- | --- | --- |
| ![Dots](docs/store/dots.png) | ![Blended](docs/store/blended.png) | ![Lines](docs/store/lines.png) |

Offline renders with sample values and background dots disabled. 图片为关闭底纹后的离线位图示例。

## Settings

- **Top Part shows** defaults to **Three rows (one field at the top)**. The first row shows just one centered value. **Top field (three rows)** defaults to the next sunrise (↑) or sunset (↓). Without location data it shows `--`.
- **Line 1 above clock shows** and **Line 2 above clock shows** control the middle and lower rows. Their defaults are temperature, wind and precipitation chance together, then weather conditions. The rows use 16 px solid strokes and shrink long readings to fit.
- **Two large fields only (no weather rows)** keeps separate left and right choices with 22 px digits and 10 px labels. Set one to **Hidden** to center the other. The classic layouts are also available.
- **Bottom field font style** changes all lower values together. Choose Dots, Blended or Lines (highest contrast).
- **Bottom field font size** switches between Large (20 px) and Small (13 px).
- **Lines (highest contrast)** and **Large** are the defaults for all lower values. Turn **Show data fields background** off to remove the background pattern.

在 **Top field (three rows)** 更换最上方的单个字段。其余两行分别由 **Line 1 above clock shows** 和 **Line 2 above clock shows** 控制，长内容会自动缩小。也可在 **Top Part shows** 切回 22 px 大字双栏或带月相的原版布局，双栏的左右字段独立保存。

底部首次安装即为 **Lines (highest contrast)** 和 **Large**。如需隐藏底纹，可关闭 **Show data fields background**。两档字号都支持三种样式。底部标签、数据项和顶部布局彼此独立。

MIP 设置保留白底配色、夜间主题和休眠秒数开关（默认关闭）。已移除 AMOLED 专用的常亮显示、时钟描边和渐变选项。

## Build and verification

Install the Connect IQ SDK and both device profiles. Put the SDK bin directory on PATH and set CIQ_DEV_KEY to your private signing key outside the repository. The offline checks use Python 3 and Pillow.

```sh
python3 tools/font-gen/top.py  # Rebuild the top fonts from the MkII bitmaps
python3 tests/verify_mip.py
bash scripts/package.sh
# With Connect IQ Simulator running
monkeydo bin/Crisp34-fr255-test.prg fr255 -t
monkeydo bin/Crisp34-fr255m-test.prg fr255m -t
```

Only use the PRG for the corresponding device. Store submission uses the signed IQ export. See [release checks](docs/store/release.md), [store copy](docs/store/listing.md) and [privacy notice](docs/store/privacy.md).

## Credits and license

Based on the Monkey C source and bitmap fonts of Segment34 MkII by ludw. Copyright (c) 2025 Ludvig Wadenstein. Distributed under the [MIT License](LICENSE). The upstream notice is included in the watch face settings. Keep the license with any separately distributed build. This project is independently maintained.
