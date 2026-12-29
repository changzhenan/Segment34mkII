# Crisp34 MIP

## 中文介绍

Crisp34 MIP 是为 Forerunner 255 和 255 Music 制作的独立表盘，基于 ludw 在 GitHub 上以 MIT 许可开源的 Segment34 MkII。感谢原作者分享代码和位图字体。我们保留了原版标志性的 34 段大时间、日期和可自定义的数据栏，重点改进时间上下两块区域的可读性。

**为什么专门为 MIP 屏做一版？**

在 255 的 260 × 260 像素、64 色 MIP 圆屏上，主时间很醒目，但表盘越靠近顶部，可用宽度就越窄。日出、月相和日落挤在一起时，只能用很小的字。底部数字的点阵笔画又容易和底纹混在一起，运动中抬腕看心率、步数时尤其费眼。

**顶部留出空间，底部用实线大字**

- 顶部默认三行，使用 16 px 加粗实线字。第一行只放一个居中字段，白天显示下一次日落（↓），夜间显示下一次日出（↑）。第二行显示温度、风向风速和降水概率，第三行显示天气状况。三行内容均可自选，长文本会缩小显示。
- 想同时看日出和日落，可在 **Top Part shows** 切换到 22 px 大字双栏。隐藏一栏后，另一栏自动居中。也可切回带月相的经典布局。
- 底部三个数据栏和最下方的五位数栏默认使用 20 px 实线数字。**Bottom field font style** 提供点阵、混合和实线三种样式，**Bottom field font size** 可选 20 px 或 13 px。关闭 **Show data fields background** 可去掉底纹。
- 设置中移除了 AMOLED 专用的常亮显示、时钟描边和渐变选项，保留夜间主题和 MIP 休眠秒数开关。

本版独立维护，可与原版同时安装，设置各自保存。设置菜单暂未提供中文翻译。日出日落和天气依赖可用的位置与天气数据，部分运动和健康指标需要设备传感器或手机同步。

### 本版改动

基于 Segment34 MkII，新增顶部三行布局，首行只显示一个居中字段。另可选 22 px 大字双栏。底部数字默认采用 20 px 实线，支持三种样式、两档字号和可选底纹。移除 AMOLED 专用设置，保留原版主时间和日期样式，未增加数据权限。

## English description

Crisp34 MIP is an independently maintained watch face for Forerunner 255 and 255 Music. It builds on Segment34 MkII, released on GitHub by ludw under the MIT License. Thanks to ludw for sharing the code and bitmap fonts. We kept the distinctive 34-segment clock, date and customizable data fields and focused on the smaller readings above and below the time.

**Why a MIP edition?**

The main clock stands out on the 255's round MIP display, which has 260 × 260 pixels and 64 colors. The screen narrows near the top, leaving little room for sunrise, the moon phase and sunset side by side. Below the clock, dotted digits can blend into the background pattern, making heart rate and steps harder to read at a glance during a run.

**What changed**

- The default layout uses three rows of bold 16 px solid text. A single centered field shows the next sunset (↓) by day or sunrise (↑) at night. The second row shows temperature, wind and precipitation chance. The third shows weather conditions. Customize each row independently. Long readings use smaller text to fit.
- To see sunrise and sunset together, choose the 22 px two-field layout under **Top Part shows**. Hide one field to center the other, or return to the classic moon layout.
- The three lower fields and the five-digit field at the bottom default to 20 px solid digits. Choose Dots, Blended or Lines under **Bottom field font style** and 20 px or 13 px under **Bottom field font size**. Turn off **Show data fields background** to remove the pattern.
- The settings omit AMOLED-only always-on display, clock outline and gradient controls. Night themes and the MIP option to show seconds during sleep remain available.

This edition installs alongside the original and saves its settings separately. The settings menu is not yet translated into Chinese. Sun times and weather depend on available location and weather data. Some activity and health readings require sensors or phone synchronization.

### What's new

Based on Segment34 MkII. Choose three rows with one centered top field or two large 22 px fields. Lower values default to 20 px solid digits with three styles, two sizes and optional background patterns. AMOLED-only controls have been removed. The clock and date retain their original styling. No additional data permissions are required.
