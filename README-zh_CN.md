# NanoVNA-DipStick 简体中文版（H4 + H / DipStick Lite）

本仓库是 [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick) 的简体中文分支，为 **NanoVNA-H4**（STM32F303）和 2.8 英寸 **NanoVNA-H**（STM32F072，DipStick Lite）提供中文界面和中文字形支持。其他机型的移植不包含在本分支中。

当前发布 **简体中文版 v1.1（H4 DT-2.01 + H）**：

- **H4**：把上游 DT-2.0 / DT-2.01 的功能合入本分支的**单镜像 `.bin`** 布局（`NanoVNA-H4_DipStick-zh_CN.bin`）。
- **H / DipStick Lite**：中文 DipStick Lite 0.16（`NanoVNA-H_DipStick-Lite-zh_CN.bin`）。
- 两份中文手册：[H4](doc/DipStick-User-Manual-zh_CN.pdf)、[H / Lite](doc/DipStick-Lite-User-Manual-zh_CN.pdf)。
- 固件、手册和 SHA-256 见 [Releases](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases/tag/v1.1-zh_CN)。
- 英文说明见 [README.md](README.md)，常见问题见 [FAQ.md](FAQ.md)。

## H4 的 DT-2.0 / DT-2.01 新功能

- **自定义范围**：在「频段」列表最后一行输入起始/结束频率，像频段一样用于天线检测、图表和调谐模式；也可以在天线检测中直接输入任意目标频率，自动建立该频率上下 5% 的范围。
- **全频段（Everything）校准**：一次覆盖 1.5–1000 MHz 的粗略校准，只在没有其他校准覆盖时使用；自定义范围因此可以不先单独校准就打开。
- **端口 2 屏幕**：「高级」中新增**损耗 / 增益**、**滤波器检查**、**扼流圈检查**，测量从端口 1 到端口 2 的信号。
- **直通（THRU）校准步骤**：开路、短路、负载之后，用短线缆连接端口 1 和端口 2 再按「测量」。该步骤可跳过；跳过不影响端口 1 测量，但端口 2 屏幕会提示缺少直通。
- **谐振标记**：史密斯圆图和 R+jX 曲线标出电抗过零的谐振点与频率。
- **关于页**显示固件版本和编译日期时间，便于区分不同构建。

## 校准、升级与校准槽

- H4 使用本中文版自己的 **7 个校准槽**，H 使用 **4 个校准槽**（HF、VHF/UHF、LoRa/33cm、ADS-B 四个预设）。
- **H4 固件是单镜像 `.bin`**：从 `0x08000000` 刷写。不采用上游 DT-2.0 的两段式 `.dfu` / part B 布局，**不保留原厂 NanoVNA-D 校准区**。首次安装后请按第 6 节用套件重新校准。
- 从上一版中文 H4 固件升级时，DipStick 自己的校准、已存结果和设置会保留；请用 `dfu-util` 正常刷写，不要勾选「Full chip erase」。上一版的校准可继续用于端口 1；要使用端口 2 屏幕，按屏幕提示补做直通（THRU），或重新校准。
- H4 的「全频段（Everything）」是粗略校准（201 点、约 5 MHz 间隔），只在没有更窄的校准时使用；频段内要准确测量，请用对应的准确范围或「仅此频段」。
- 端口 2 的测量只适合小信号：绝不要把电台、功放或发射天线的输出接到端口 1 或端口 2。

安装说明、备份和故障恢复见 [README.md](README.md#install) 与 [FAQ.md](FAQ.md)。

## 说明书

- [NanoVNA-H4 中文使用说明书](doc/DipStick-User-Manual-zh_CN.pdf)
- [NanoVNA-H（DipStick Lite）中文使用说明书](doc/DipStick-Lite-User-Manual-zh_CN.pdf)
- 上游另有一本面向 H4 的免费英文电子书（PDF）：[DipStick for Dipsticks](https://hamradiodude.com/documents/dipstick-for-dipsticks.pdf)。

两份手册的截图均由固件自身的屏幕代码通过模拟器生成；关于页的二维码区块已移除。H4 手册已加入自定义范围、端口 2 测量、直通步骤和谐振标记；H 手册保持 Lite 0.16 的功能范围。

## 构建中文固件

需要 `arm-none-eabi-gcc`、GNU Make，以及带 fontTools/Pillow 的 Python 3。生成中文字库并编译：

```sh
python3 tools/dtcjk.py          # H4 字库
python3 tools/dtcjk.py --lite   # H（DipStick Lite）字库
make clean && make TARGET=F303  # H4 -> build/H4.bin
make clean && make TARGET=F072  # H  -> build/H.bin
```

H4 采用单镜像 `.bin` 布局：`flash0` 结束于校准区之前，DipStick 使用 7 个 10 KB 校准槽；H 版使用 4 个校准槽，Flash 数据区相应调整。其他设置不变。

模拟器（H4 带中文字库、翻译和仿真测试；H 使用 Lite 字库）：

```sh
# H4
cd tools/sim && gcc -O1 -g -w -fsanitize=address,undefined \
  -fno-sanitize=object-size -fno-sanitize-recover=undefined \
  -I../.. -I../../vna_modules -o dt_sim dt_sim.c \
  ../../vna_modules/dt_screens.c ../../vna_modules/dt_gfx.c \
  ../../vna_modules/dt_fonts.c ../../vna_modules/dt_cjk.c \
  ../../vna_modules/dt_i18n.c -lm
mkdir -p out && ASAN_OPTIONS=detect_leaks=0 ./dt_sim --check h4_golden.txt

# H / Lite
gcc -O1 -g -w -fsanitize=address,undefined -fno-sanitize=object-size \
  -fno-sanitize-recover=undefined -o dtl_sim dtl_sim.c \
  ../../vna_modules/dt_cjk_lite.c -lm
mkdir -p out_lite && ASAN_OPTIONS=detect_leaks=0 ./dtl_sim --check lite_golden.txt
```

## 中文字库与字体子集

中文字库采用 Fusion Pixel Font 12px 像素字体，仅嵌入界面所需字符，并以 1x/2x/3x 整数倍绘制，保证小屏上锐利无灰边。字体按 SIL Open Font License 1.1 许可；许可文本见 `vna_modules/LICENSE-OFL-FusionPixel.txt`。生成脚本为 `tools/dtcjk.py`，字体子集为 `tools/fusion-pixel-12px-subset.ttf`。

修改界面文字后需要重新生成字形：先用完整版 Fusion Pixel Font 重新裁出子集（覆盖新增字符），再运行 `tools/dtcjk.py`：

```sh
FUSION_FULL_FONT=/path/to/fusion-pixel-12px-proportional-zh_hans.ttf \
  python3 tools/resubset_cjk.py
python3 tools/dtcjk.py
python3 tools/dtcjk.py --lite
```

脚本发现缺字会直接报错，避免固件里出现方框。字体来自 <https://github.com/TakWolf/fusion-pixel-font>（2026.11.10）。标题字体另外由 `tools/subset_title_font.py` 裁成 H4 界面实际使用的字形；如果重新运行 `tools/dtfont.py` 生成 `dt_fonts.c`，需要再运行一次该脚本以保持 H4 的 Flash 占用。

## 中文用语

- OPEN / SHORT / LOAD：开路 / 短路 / 负载
- THRU：直通
- SWR：驻波比
- Z0：特性阻抗
- VF：速度因子
- PORT 1 / PORT 2：端口 1 / 端口 2
- Everything：全频段
- Custom range：自定义范围
- Loss / Gain：损耗 / 增益
- Filter Check：滤波器检查
- Choke Check：扼流圈检查

## 支持

问题与建议请发到本仓库的 [Issues](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/issues)，并注明机型、固件版本与硬件版本。本分支只支持 NanoVNA-H4 和 2.8 英寸 NanoVNA-H；不要将 H4 固件刷入 H（STM32F072），也不要将 H 固件刷入 H4（STM32F303）。
