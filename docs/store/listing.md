# Crisp34 MIP

## 中文介绍

在 Forerunner 255 的 MIP 屏上，抬腕看时间很容易，顶部的小字和底部的点阵数字却常常看不清。这就是我们制作 Crisp34 MIP 的原因。

Crisp34 MIP 基于 ludw 的开源表盘 Segment34 MkII（GitHub 项目 ludw/Segment34mkII），面向 Forerunner 255 和 255 Music 独立维护。感谢原作者以 MIT 许可分享代码和位图字体。我们保留了原版标志性的 34 段大时间、日期和可自定义的数据栏。

**针对 MIP 屏做了哪些调整？**

这两款手表使用 260 × 260 像素的 64 色圆屏。顶部空间窄，日出、月相和日落并排时，数字只能做得很小。底部的点阵笔画又容易和底纹混在一起，跑步时很难一眼读准心率和步数。

- 顶部默认三行，使用 16 px 加粗实线字。第一行只放一个居中字段，白天显示下一次日落（↓），夜间显示下一次日出（↑）。第二行显示温度、风向风速和降水概率，第三行显示天气状况。三行内容均可自选，长文本会缩小显示。
- 想同时看日出和日落，可在 **Top Part shows** 切换到 22 px 大字双栏。隐藏一栏后，另一栏自动居中。也可切回带月相的经典布局。
- 底部三个数据栏和最下方的五位数栏默认使用 20 px 实线数字，保留经典数码管底纹（可在设置中单独关闭主时间或数据栏底纹）。**底部字段字体样式** 提供点阵、混合和实线三种样式，**底部字段字号** 可选 20 px 或 13 px。
- 新增原创 **7 段斜切（Logo 同款）** 80 px 主时间字体并设为默认，无杂乱内部细切缝，配配套数码管底纹，在 260 × 260 MIP 屏上反差更高；仍可在 **主时间字体** 中随时切回经典 34 段或 17 段。
- 中间日期与秒数行升级为 2 px 加粗实线字库；底部字段标签从 5 px 升级为 8 px 加粗字库；最顶部居中字段跟随主题色；底部电池外框按深浅底自动提亮；左右压力与身体电量条加宽至 4 px 并内收防圆边裁切。
- 默认配色切换为在 FR255 实机 MIP 屏上更稳更耐看的橙黑纯白（Orange），并新增 4 套专为 64 色 MIP 反射屏校准的高反差配色（黑底白青、黑底纯白、白底黑红、白底黑蓝），推荐白天白底黑字 + 夜间日落自动切黑底。
- 设置中移除了 AMOLED 专用的常亮显示、时钟描边和渐变选项，保留夜间主题和 MIP 休眠秒数开关。

本版独立维护，可与原版同时安装，设置各自保存。设置菜单已支持简体中文与繁体中文，会根据 Connect IQ App 语言自动切换（国外用户保持英文及原有欧洲语言）；表盘屏幕标签沿用清晰等宽英文字库。日出日落和天气依赖可用的位置与天气数据，部分运动和健康指标需要设备传感器或手机同步。

### 本版改动

- 新增原创 **7 段斜切（Logo 同款）** 主时间字体并设为默认（带配套数码管底纹），仍可自由切回 34 段或 17 段。
- 日期与秒数行使用 14 px（2 px 粗笔画）实线字库；底部小标签 8 px 加粗；最顶部居中字段跟随主题色；电池外框自动高反差提亮；左右进度条加宽至 4 px 防圆边裁切。
- 默认配色为 FR255 实机表现更稳的橙黑纯白（Orange），另含 4 套 MIP 高反差配色（黑底白青、黑底纯白、白底黑红、白底黑蓝）与完整简/繁体中文设置自动适配。

## English description

On the Forerunner 255's MIP screen, the time is easy to see at a glance, but the small text above it and the dotted digits below can be hard to read. That's why we built Crisp34 MIP.

This independently maintained edition for Forerunner 255 and 255 Music is based on Segment34 MkII by ludw (GitHub project ludw/Segment34mkII). Thanks to ludw for sharing the code and bitmap fonts under the MIT License. We kept the distinctive 34-segment clock, date and customizable data fields.

**Changes for MIP displays**

Both watches have a round 260 × 260 pixel display with 64 colors. Fitting sunrise, the moon phase and sunset across the narrow top leaves little room for digits. Below the clock, dots can blend into the background pattern, making heart rate and steps hard to read on a run.

- The default layout uses three rows of bold 16 px solid text. A single centered field shows the next sunset (↓) by day or sunrise (↑) at night. The second row shows temperature, wind and precipitation chance. The third shows weather conditions. Customize each row independently. Long readings use smaller text to fit.
- To see sunrise and sunset together, choose the 22 px two-field layout under **Top Part shows**. Hide one field to center the other, or return to the classic moon layout.
- The three lower fields and the five-digit field at the bottom default to 20 px solid digits while keeping the classic LCD ghost-segment background (both clock and data backgrounds can be toggled off anytime in settings). Choose Dots, Blended or Lines under **Bottom field font style** and 20 px or 13 px under **Bottom field font size**.
- Introduces a custom **7 Segments (Logo style)** 80 px main clock font as the new default with matching LCD ghost segments and cleaner strokes on 260 × 260 MIP screens; classic 34 Segments and 17 Segments remain selectable under **Clock Font**.
- Date and seconds use a bold 14 px (2 px stroke) solid font; bottom field labels are enlarged and bolded from 5 px to 8 px; top centered field follows the theme color; the battery outline automatically adapts to high-contrast silver/black; stress and body battery side bars are widened to 4 px and tucked safely inside the 260 px bezel.
- Sets Orange (amber clock with crisp white data and dates) as the default theme for true-to-life FR255 MIP contrast, and adds 4 dedicated 64-color MIP High Contrast themes at the top of the theme picker (Arctic Cyan, Pure White, Paper Red, Paper Blue).
- The settings omit AMOLED-only always-on display, clock outline and gradient controls. Night themes and the MIP option to show seconds during sleep remain available.

This edition installs alongside the original and saves its settings separately. The settings menu supports Simplified and Traditional Chinese automatically based on your Connect IQ app language, while keeping English and existing European languages for international users. On-watch labels remain crisp Latin bitmap fonts. Sun times and weather depend on available location and weather data. Some activity and health readings require sensors or phone synchronization.

### What's new

- Added a custom **7 Segments (Logo style)** main clock font with matching ghost segments as the new default (classic 34 Segments and 17 Segments remain selectable in Clock Font).
- Includes bold 14 px date/seconds, 8 px bold bottom labels, theme-colored top field, high-contrast battery frame, and 4 px unclipped side bars.
- Default Orange theme plus 4 FR255-calibrated MIP High Contrast themes (Arctic Cyan, Pure White, Paper Red, Paper Blue) and automatic Simplified/Traditional Chinese settings.
