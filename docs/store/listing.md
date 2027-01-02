# Crisp34 MIP

## 中文介绍

在 Forerunner 255 的 MIP 屏上，抬腕看时间很容易，顶部的小字和底部的点阵数字却常常看不清。这就是我们制作 Crisp34 MIP 的原因。

Crisp34 MIP 基于 ludw 的开源表盘 Segment34 MkII（GitHub 项目 ludw/Segment34mkII），面向 Forerunner 255 和 255 Music 独立维护。感谢原作者以 MIT 许可分享代码和位图字体。我们保留了原版标志性的 34 段大时间、日期和可自定义的数据栏。

**针对 MIP 屏做了哪些调整？**

这两款手表使用 260 × 260 像素的 64 色圆屏。顶部空间窄，日出、月相和日落并排时，数字只能做得很小。底部的点阵笔画又容易和底纹混在一起，跑步时很难一眼读准心率和步数。

- 顶部默认三行，使用 16 px 加粗实线字。第一行只放一个居中字段，白天显示下一次日落（↓），夜间显示下一次日出（↑）。第二行显示温度、风向风速和降水概率，第三行显示天气状况。三行内容均可自选，长文本会缩小显示。
- 想同时看日出和日落，可在 **Top Part shows** 切换到 22 px 大字双栏。隐藏一栏后，另一栏自动居中。也可切回带月相的经典布局。
- 新安装时，底部默认三栏使用 20 px Logo 七段数字。超过十位的多栏布局会自动使用 13 px 数字，避免重叠。**Bottom field font style** 还可以切换为点阵、混合或实线。主时间和底部数据分别提供经典、轻量、轮廓底纹，也可以各自关闭。
- 新增原创 **7 段斜切（Logo 同款）** 80 px 主时间字体并设为默认，无杂乱内部细切缝，配套数码管底纹，在 260 × 260 MIP 屏上反差更高；仍可在 **Clock Font** 中随时切回经典 34 段或 17 段。
- 中间日期与秒数行升级为 2 px 加粗实线字库；底部字段标签从 5 px 升级为 8 px 加粗字库；最顶部居中字段跟随主题色；底部电池外框按深浅底自动提亮；左右压力与身体电量条加宽至 4 px 并内收防圆边裁切。
- 默认配色切换为橙黑纯白（Orange），并新增 4 套为 64 色 MIP 反射屏设计的高反差配色（黑底白青、黑底纯白、白底黑红、白底黑蓝），推荐白天白底黑字 + 夜间日落自动切黑底。
- 设置中移除了 AMOLED 专用的常亮显示、时钟描边和渐变选项，保留夜间主题和 MIP 休眠秒数开关。

本版独立维护，可与原版同时安装，设置各自保存。中文系统使用英文界面。日出日落和天气依赖可用的位置与天气数据，部分运动和健康指标需要设备传感器或手机同步。

### 本版改动

1.3.0

- 底部新增 Logo 七段字，标签与数字默认居中，电池上移。升级后可在 Bottom field font style 中选用 Logo。
- 主时间默认保留经典底纹，数据栏默认使用轻量底纹。两处可独立设置。
- 天气读数用空格分隔，长天气描述缩写显示。秒数局部刷新，减少重复读取天气和活动数据。
- 移除简繁中文设置翻译，保留英文及原有欧洲语言。

## English description

On the Forerunner 255's MIP screen, the time is easy to see at a glance, but the small text above it and the dotted digits below can be hard to read. That's why we built Crisp34 MIP.

This independently maintained edition for Forerunner 255 and 255 Music is based on Segment34 MkII by ludw (GitHub project ludw/Segment34mkII). Thanks to ludw for sharing the code and bitmap fonts under the MIT License. We kept the distinctive 34-segment clock, date and customizable data fields.

**Changes for MIP displays**

Both watches have a round 260 × 260 pixel display with 64 colors. Fitting sunrise, the moon phase and sunset across the narrow top leaves little room for digits. Below the clock, dots can blend into the background pattern, making heart rate and steps hard to read on a run.

- The default layout uses three rows of bold 16 px solid text. A single centered field shows the next sunset (↓) by day or sunrise (↑) at night. The second row shows temperature, wind and precipitation chance. The third shows weather conditions. Customize each row independently. Long readings use smaller text to fit.
- To see sunrise and sunset together, choose the 22 px two-field layout under **Top Part shows**. Hide one field to center the other, or return to the classic moon layout.
- New installations use 20 px Logo digits in the default three-field row. Layouts with more than ten digit positions use 13 px digits to prevent overlap. Choose Logo, Dots, Blended or Lines under **Bottom field font style**. The clock and data fields each support Classic, Light or Outline backgrounds and separate on/off switches.
- The default 80 px clock uses seven segments inspired by the Crisp34 logo. You can also choose 34 or 17 segments under **Clock Font**.
- Date and seconds use a bold 14 px (2 px stroke) solid font; bottom field labels are enlarged and bolded from 5 px to 8 px; top centered field follows the theme color; the battery outline automatically adapts to high-contrast silver/black; stress and body battery side bars are widened to 4 px and tucked safely inside the 260 px bezel.
- Sets Orange (amber clock with crisp white data and dates) as the default theme, and adds 4 dedicated 64-color MIP High Contrast themes at the top of the theme picker (Arctic Cyan, Pure White, Paper Red, Paper Blue).
- The settings omit AMOLED-only always-on display, clock outline and gradient controls. Night themes and the MIP option to show seconds during sleep remain available.

This edition installs alongside the original and saves its settings separately. Watches set to Chinese use the English interface. Sun times and weather depend on available location and weather data. Some activity and health readings require sensors or phone synchronization.

### What's new

1.3.0

- Added Logo digits for the lower fields. Labels and values default to centered alignment. The battery now sits farther from the bezel. After updating, choose Logo under Bottom field font style to try the new digits.
- The clock uses Classic background segments and the data fields use Light by default. Choose each pattern independently.
- Compact weather text keeps more readings at full size. Seconds redraw locally between data updates. Weather and daily totals are cached within each minute.
- Removed the Chinese settings translations. English and existing European languages remain available.
