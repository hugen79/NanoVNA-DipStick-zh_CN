# NanoVNA-DipStick H4 简体中文界面

本工作副本基于 [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick) 的 `main` 分支，为 NanoVNA-H4（STM32F303）添加简体中文界面和中文字形支持。上游公开分支列表目前没有名为 `nanoVNA-H4` 的分支；H4 固件在项目中对应 `TARGET=F303`。

## 说明书

- [NanoVNA-H4 中文使用说明书](doc/DipStick-User-Manual-zh_CN.pdf)
- [NanoVNA-H（DipStick Lite）中文使用说明书](doc/DipStick-Lite-User-Manual-zh_CN.pdf)

两份手册的截图均由固件自身的屏幕代码通过模拟器生成；关于页的二维码区块已移除。

## 构建中文固件

需要 `arm-none-eabi-gcc`、GNU Make 和 Python Pillow。生成中文字库并编译：

```sh
python3 tools/dtcjk.py          # H4 字库
python3 tools/dtcjk.py --lite   # H（DipStick Lite）字库
make clean && make TARGET=F303  # H4 -> build/H4.bin
make clean && make TARGET=F072  # H  -> build/H.bin
```

H4 保持上游的 7 个校准槽和 Flash 布局；H 版为容纳字库使用 4 个校准槽（HF、VHF/UHF、LoRa/33cm、ADS-B 四个预设），Flash 数据区相应调整，其他设置不变。

模拟器（需要加入新的字库源码）：

```sh
# H4
cd tools/sim && gcc -O1 -w -I../.. -I../../vna_modules -o dt_sim dt_sim.c \
  ../../vna_modules/dt_screens.c ../../vna_modules/dt_gfx.c ../../vna_modules/dt_fonts.c \
  ../../vna_modules/dt_cjk.c ../../vna_modules/dt_i18n.c -lm && ./dt_sim
# H
gcc -O1 -w -o dtl_sim dtl_sim.c ../../vna_modules/dt_cjk_lite.c -lm && ./dtl_sim
```

中文字库采用 Fusion Pixel Font 12px 像素字体，仅嵌入界面所需字符，并以 1x/2x/3x 整数倍绘制，保证小屏上锐利无灰边。字体按 SIL Open Font License 1.1 许可；许可文本见 `vna_modules/LICENSE-OFL-FusionPixel.txt`。生成脚本为 `tools/dtcjk.py`，字体子集为 `tools/fusion-pixel-12px-subset.ttf`。

修改界面文字后需要重新生成字形：先用完整版 Fusion Pixel Font 重新裁出子集（覆盖新增字符），再运行 `tools/dtcjk.py`。脚本发现缺字会直接报错，避免固件里出现方框。字体来自 <https://github.com/TakWolf/fusion-pixel-font>（2026.11.10）。

## 中文用语

- OPEN / SHORT / LOAD：开路 / 短路 / 负载
- SWR：驻波比
- Z0：特性阻抗
- VF：速度因子
- PORT 1：端口 1

> 使用前请确认固件确实面向 NanoVNA-H4（STM32F303）构建；不要将 H4 固件刷入 NanoVNA-H（STM32F072）。
