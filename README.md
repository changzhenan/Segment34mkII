# Crisp34 MIP

An independent edition of [Segment34 MkII 4.6.2](https://github.com/ludw/Segment34mkII/tree/4a463100322ed33653c826dae702b74c04324054) for Forerunner 255 and Forerunner 255 Music. It uses its own application ID and icon. The original watch face and its settings remain separate.

Crisp34 MIP 为底部指标和最下方的五位数栏增加独立字体设置。保留 MkII 的 34 段时间、顶部信息和日期样式。底部所有数值默认使用实线大字（20 px），原版设置不会自动迁移。

| Dots · 点阵 | Blended · 混合 | Lines · 实线（默认） |
| --- | --- | --- |
| ![Dots](docs/store/dots.png) | ![Blended](docs/store/blended.png) | ![Lines](docs/store/lines.png) |

Offline renders with sample values and background dots disabled. 图片为关闭底纹后的离线位图示例。

## Settings

- **Bottom field font style** changes all lower values together. Choose Dots, Blended or Lines (highest contrast).
- **Bottom field font size** switches between Large (20 px) and Small (13 px).
- **Lines (highest contrast)** and **Large** are the defaults for all lower values. Turn **Show data fields background** off to remove the background pattern.

首次安装即为 **Lines (highest contrast)** 和 **Large**。如需隐藏底纹，可关闭 **Show data fields background**。两档字号都支持三种样式。底部标签、数据项和上方的小字设置彼此独立。

## Build and verification

Install the Connect IQ SDK and both device profiles. Put the SDK bin directory on PATH and set CIQ_DEV_KEY to your private signing key outside the repository. The offline checks use Python 3 and Pillow.

```sh
python3 tests/verify_mip.py
bash scripts/package.sh
# With Connect IQ Simulator running
monkeydo bin/Crisp34-fr255-test.prg fr255 -t
monkeydo bin/Crisp34-fr255m-test.prg fr255m -t
```

Only use the PRG for the corresponding device. Store submission uses the signed IQ export. See [release checks](docs/store/release.md), [store copy](docs/store/listing.md) and [privacy notice](docs/store/privacy.md).

## Credits and license

Based on the Monkey C source and bitmap fonts of Segment34 MkII by ludw. Copyright (c) 2025 Ludvig Wadenstein. Distributed under the [MIT License](LICENSE). The upstream notice is included in the watch face settings. Keep the license with any separately distributed build. This project is independently maintained.
