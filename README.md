> **简体中文版 / Simplified Chinese fork:** this branch adds a Chinese UI and a
> pixel CJK font for the NanoVNA-H4 and the 2.8" NanoVNA-H (DipStick Lite). The
> H4 now carries the DT-2.0/DT-2.01 feature set in this fork's single-image
> `.bin` build. 中文说明见 [README-zh_CN.md](README-zh_CN.md)，中文手册见
> [H4](doc/DipStick-User-Manual-zh_CN.pdf) /
> [H](doc/DipStick-Lite-User-Manual-zh_CN.pdf)，固件见
> [Releases](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases)。
> The upstream project is
> [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick).
>
> Current Chinese release: [v1.1 (H4 DT-2.01 + H)](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases/tag/v1.1-zh_CN).

# DipStick: Dude Tested and Friends firmware for the NanoVNA

DipStick makes a NanoVNA easy to use: hold it with the connectors on top, pick
a band, and read one big number. It is free.

## Start here

### 1. Find your unit

| Your unit | Does DipStick run on it? | What to do |
|---|---|---|
| **NanoVNA-H4** (4" screen) | **Yes** — the DT-2.0/DT-2.01 feature set in this fork's single-image build | [Install it on an H4](#install) |
| **NanoVNA-H** (2.8" screen) | **Yes.** It is called DipStick Lite | [Install DipStick Lite](#dipstick-lite-for-the-28-nanovna-h) |
| Anything else | No | This Chinese fork only supports the H4 and the 2.8" H. |

Not sure which one you have? The name is printed on the back of the unit, and
it shows on the screen when you switch on. The
[FAQ](FAQ.md#which-nanovna-do-i-need) has more.

### 2. Install it

Download the Chinese firmware for your unit from
[Releases](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases), check
that the file name matches your unit, and follow [Install](#install). The
current release is [v1.1](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases/tag/v1.1-zh_CN):
the H4 file `NanoVNA-H4_DipStick-zh_CN.bin`, the 2.8" H file
`NanoVNA-H_DipStick-Lite-zh_CN.bin`, and both Chinese manuals.

### 3. Learn it

- The Chinese manuals have a picture of every screen:
  [H4](doc/DipStick-User-Manual-zh_CN.pdf),
  [2.8" H](doc/DipStick-Lite-User-Manual-zh_CN.pdf).
- The book, [DipStick for Dipsticks](https://hamradiodude.com/documents/dipstick-for-dipsticks.pdf),
  is a free PDF written for DipStick on the H4, in English.
- Quick answers are in the [FAQ](FAQ.md).
- The upstream project is
  [HamRadioDude/NanoVNA-DipStick](https://github.com/HamRadioDude/NanoVNA-DipStick).

### Stuck, or found a problem?

Open [Issues](../../issues) and press the green "New issue" button. A form asks
the questions for you. That part needs a free GitHub account. Please use it
instead of YouTube comments or email: everything stays in one place, nothing
gets forgotten, and others can see what is already reported or planned.

DipStick is free software with no warranty. You install it at your own risk.

Built on [NanoVNA-D](https://github.com/DiSlord/NanoVNA-D) by DiSlord, which is
based on the original [NanoVNA](https://github.com/ttrftech/NanoVNA) by edy555.

## DipStick for the 4" NanoVNA-H4

Turn a NanoVNA-H4 into an easy, handheld antenna analyzer: hold it with the
ports on top, pick a band, read the SWR. Calibration walks you through it with
an arrow pointing at the right connector.

From DT-1.0 every screen is DipStick's own; for the full stock NanoVNA-D
screens, flash stock NanoVNA-D.

**Current Chinese release: [v1.1 (H4 DT-2.01 + H)](../../releases/tag/v1.1-zh_CN).**
The H4 now carries the DT-2.0/DT-2.01 feature set in this fork's single-image
build: a `.bin` flashed at `0x08000000` with DipStick's own 7 calibration
slots. The upstream DT-2.0 two-part `.dfu`/part B layout is not used, and the
stock NanoVNA-D factory calibration area is not reserved. After a first
install, calibrate the ranges you use. Upstream history is in
[CHANGELOG-DT.md](CHANGELOG-DT.md).

**New in this release (H4):**
- **Custom range**: type a start and end frequency in BANDS; it works like a
  band in Antenna Check, the charts and Tune Mode.
- **Everything**: one rough calibration over 1.5 to 1000 MHz, used only where
  no other calibration covers the range; a custom range can open without its
  own calibration.
- **PORT 2 screens** under Advanced: **Loss / Gain**, **Filter Check** and
  **Choke Check**. They need the THRU step of the calibration.
- **THRU calibration step**: after OPEN, SHORT and LOAD, connect PORT 1 to
  PORT 2 with a short cable and press MEASURE (it can be skipped).
- **Resonance marks** on the Smith and R + jX charts.
- **About** shows the firmware version and build date/time.

The H4 file is still a single `NanoVNA-H4_DipStick-zh_CN.bin`; there is no
part A/B `.dfu`. The 2.8" H keeps the smaller DipStick Lite 0.16 feature set.

**User manual:** [DipStick User Manual, Chinese (PDF)](doc/DipStick-User-Manual-zh_CN.pdf),
with annotated pictures of every screen.

**Quick answers:** the [FAQ](FAQ.md) covers which unit takes which file,
calibrations, the PORT 2 screens and the questions asked most often.

| Main menu | Calibrate | Antenna Check | Multi-band scan |
|---|---|---|---|
| ![Main menu](doc/cn/images/h4_01_menu_first_run.png) | ![Calibrate](doc/cn/images/h4_03_cal_setup.png) | ![Antenna Check](doc/cn/images/h4_02_check_starter.png) | ![Multi-band scan](doc/cn/images/h4_26_multi_hf.png) |

| SWR chart | Smith chart | Cable Check | Coax Test |
|---|---|---|---|
| ![SWR chart](doc/cn/images/h4_35_chart_swr.png) | ![Smith chart](doc/cn/images/h4_36_chart_smith.png) | ![Cable Check](doc/cn/images/h4_40_cable_start.png) | ![Coax Test](doc/cn/images/h4_49_coaxt_result.png) |

| Loss / Gain | Filter Check | Choke Check | Custom range |
|---|---|---|---|
| ![Loss / Gain](doc/cn/images/h4_104_loss_band.png) | ![Filter Check](doc/cn/images/h4_109_filter_bandpass.png) | ![Choke Check](doc/cn/images/h4_118_choke_measured.png) | ![Custom range](doc/cn/images/h4_78_custom_typed.png) |

## DipStick Lite for the 2.8" NanoVNA-H

Got the smaller **2.8" NanoVNA-H** instead of the H4? **DipStick Lite** puts
DipStick's antenna tools on it: Antenna Check, Tune Mode, SWR Chart, Cable
Check, Coax Test and the calibration wizard, in portrait with the ports on top,
in DipStick's smooth Chinese fonts.

**Included in this Chinese release: DipStick Lite 0.16 中文版.** One file:
`NanoVNA-H_DipStick-Lite-zh_CN.bin`. The H's chip is full, so Lite keeps its
own feature set; the H4's DT-2.0 PORT 2 screens and Custom range are not on the
2.8" H.

**User manual:** [DipStick Lite User Manual, Chinese (PDF)](doc/DipStick-Lite-User-Manual-zh_CN.pdf).

| Menu | Antenna Check | Tune Mode | SWR Chart | Cable Check | Coax Test | Calibrate |
|---|---|---|---|---|---|---|
| ![Menu](doc/cn/images/lite_01_menu.png) | ![Antenna Check](doc/cn/images/lite_07_check_20m.png) | ![Tune Mode](doc/cn/images/lite_17_tune.png) | ![SWR Chart](doc/cn/images/lite_12_chart.png) | ![Cable Check](doc/cn/images/lite_18_cable_start.png) | ![Coax Test](doc/cn/images/lite_26_coax_result.png) | ![Calibrate](doc/cn/images/lite_02_cal_setup.png) |

**Coax Test:** measure a cable with its far end open, then shorted, and it
works out the cable's impedance (Z0), with no length or VF needed. Enter the
real length first and it also works out the velocity factor. Handy for odd or
home-made transmission lines.

- **Install:** new to this? Follow the [step-by-step guide](INSTALL-Lite.md). In short, the same steps as on the H4 (below), with `NanoVNA-H_DipStick-Lite-zh_CN.bin` and the two dfu-util lines given here. Both files are `.bin`, flashed at `0x08000000`; only the file names differ.
  From the stock firmware, update (DFU) mode is under CONFIG → EXPERT SETTINGS → DFU.
  **Use dfu-util on the H.** Many H units show *NVM size 64 KB* in
  STM32CubeProgrammer even though they have the full 128 KB, and
  STM32CubeProgrammer won't write a file bigger than the size it shows. dfu-util
  doesn't check, and Lite installs and keeps its work on these units. If
  STM32CubeProgrammer shows 128 KB you can use it instead: back up 128 KB (size
  `0x20000`). The two dfu-util commands for the H are:
  ```
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:131072 -U h-backup.bin
  dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H_DipStick-Lite-zh_CN.bin
  ```
  Never flash the H4 file onto an H, or the Lite file onto an H4.
- **Update mode**: Menu → Settings → Firmware (press twice). On H hardware
  above 3.4, holding the jog button in while switching on also works; on
  hardware 3.4 and older, the jog is read by firmware and needs complete
  firmware, so use the menu while the H is running.
- **Calibration**: DipStick Lite uses four slots: HF ALL (1.5 to 31 MHz),
  VHF/UHF, LoRa/33cm and ADS-B (940 to 1120 MHz, for 978 and 1090). Calibrate
  each range you use before trusting a reading.
- **Screen** and **Jog** under Settings turn the picture the other way up or
  reverse the jog, if your H is built differently.
- **Sweep points:** 101 per sweep (Antenna Check, SWR Chart, Cable Check, Coax
  Test, calibration), the same as stock firmware on the H; the H4 version uses
  201. Tune Mode measures one frequency over and over.
- **Features:** DipStick Lite is essentially feature-complete for the 2.8" H.
  The H's chip is nearly full, so from here Lite gets bug fixes and small
  tweaks; new features go to the H4 version first.

## Supported hardware

This Chinese fork supports the **NanoVNA-H4** (STM32F303) and the 2.8"
**NanoVNA-H** (STM32F072, DipStick Lite) only. Ports for other VNA models were
removed from this fork. The H4 uses the DT-2.0/DT-2.01 feature set in the
single-image build; the H uses the Chinese DipStick Lite 0.16 build.

## Features

- **Portrait, ports on top**, like a handheld analyzer. Big, smooth text
  (Atkinson Hyperlegible) that's easy to read at arm's length.
- **Calibration wizard**: an arrow points at PORT 1, then OPEN, SHORT, LOAD.
  If you attach the wrong part it tells you ("That reads like an OPEN").
  After LOAD the H4 offers an optional THRU step for the PORT 2 screens.
  Calibrations are saved by range: HF all bands, VHF/UHF, LoRa/33cm,
  Everything, or one band.

- **Antenna Check**: large SWR at your target frequency with a five-square rating,
  the best SWR and where it is (flagged when the dip is past the sweep edge),
  impedance at the target, 2:1 bandwidth, SWR at both band edges, and a
  **lengthen / shorten** hint. **MODE** (tap it or push the jog) moves the
  target to the CW, digital, SSB, AM or FM part of the band plan for your
  ITU region (Settings → ITU region).
- **Band presets**: 160m to 23cm, LoRa 433/868/915, Airband, MURS, Marine,
  GMRS/FRS and CB. Each shows which saved calibration covers it.
- **Custom range** (from DT-2.0): the last row of BANDS. Type a
  start and an end frequency and it works like a band of your own, for
  anything the lists do not have. The sweep is exactly what you typed.
  **Calibrate → Everything** is one rough calibration over 1.5 to 1000 MHz, used
  only where no other calibration reaches, so a custom range opens without
  calibrating first. Or tap TARGET in Antenna Check and type any frequency:
  it goes to that band, or to a range around the frequency.
- **Band ▲ / ▼**: the arrow keys either side of BAND in Antenna Check step to
  the next band (30m → 20m, 10m → 6m), no menus.
- **Charts**: SWR, Smith (with the 2:1 circle) and R + jX across the band, with
  a marker you move with the jog or a tap: frequency, SWR, impedance and
  return loss at the marker. From DT-2.0 the Smith and R + jX charts also mark
  where the antenna is resonant.

- **Cable Check**: coax length (feet or metres, from the coax type's velocity
  factor: pick a cable from the list, or type your own), loss on the band you're using, a loss table for every band from
  160m to 70cm plus LoRa 868 and 915 (with a LoRa calibration), also per
  100 ft / 100 m, and whether the far end is open or
  shorted, with the distance to a short.
- **Coax Test**: a cable's impedance (Z0), measured with the far end open and
  then shorted (Z0 = square root of Z open x Z short, so no length or VF
  needed). Enter the real length and it also works out the velocity factor;
  USE VF saves it as Cable Check's custom VF. Handy for unmarked coax and
  home-made transmission lines.
- **PORT 2 screens** (H4, from DT-2.0), under Advanced. They measure
  what gets from PORT 1 to PORT 2:
  - **Loss / Gain**: the curve in dB with a marker, across the band or wide (a
    third of the band's frequency to three times it). For filters, attenuators,
    amplifiers, cable loss and chokes.
  - **Filter Check**: connect a filter between the ports and it says what kind
    it is (band-pass, low-pass, high-pass, notch), how much your band loses in
    it, where it passes at 3 dB, and what it does at half, twice and three
    times your frequency.
  - **Choke Check**: how many dB a common-mode choke blocks on every HF band,
    160m to 10m, with a rating and its impedance.

  They need the **THRU step** of the calibration: one more reading with a cable
  joining the two ports. The calibration steps offer it after LOAD (it can be
  skipped), and a PORT 2 screen that finds it missing asks for it. These are
  small-signal measurements: never connect a radio's or an amplifier's output
  to either port.
- **Multi-band scan**: best SWR and frequency in every band of a group, for
  multiband antennas, each with a rating of up to five squares.
- **Tune Mode**: one frequency, live. Big SWR with a five-square rating, impedance, series L or C, return
  loss, |Z|, phase and Q, and an SWR meter with a best-seen mark, for adjusting a tuner, a whip or
  a matching network. Jog or the - / + keys move the frequency, or press FREQ
  to type one in (e.g. 14.074 MHz).
- **SD card backup** (H4 hardware 4.3 and later): Settings > Back up to SD saves
  every calibration to the card's `DIPSTICK` folder; Restore from SD brings them
  back. With nothing calibrated, DipStick loads them from the card on first start.
- **Saved Results**: SAVE a reading in Antenna Check (the newest 10 are kept),
  then COMPARE draws it under a live sweep of the same band: before and after
  a trim, a storm or a new feedline.
- **Starter calibrations built in** (HF, VHF/UHF, LoRa/33cm), so a freshly
  flashed H4 measures straight away. They are approximate and say STARTER;
  calibrating a range with your own kit replaces its starter. (Before DT-1.03
  they had OPEN and SHORT swapped; see the changelog. Always do your own.)
- **Help pages**: tap a screen title with a **?** for what the screen does.
- **75 Ω reference** (Settings) for TV coax and 75 Ω antennas.
- Powers up on the **last band you used**.
- **Five themes**: DT (black and yellow), Night red, Daylight, Phosphor green,
  Colorblind-safe. Plus brightness, screen orientation, jog direction, touch
  calibration, generator chip and firmware update mode in Settings.
- Warns when nothing is connected, when the response is flat (dummy load or
  lossy coax), and when there is no calibration.
- A small easter egg, hidden on the About screen.

DT-2.0/DT-2.01 features are H4-only in this fork. DipStick Lite 0.16 on the
2.8" H keeps its smaller feature set.

## Install

Hardware: **NanoVNA-H4** (STM32F303, 4" screen). For the 2.8" NanoVNA-H, see
*DipStick Lite* above.

This Chinese fork builds the H4 as a **single `.bin`**: it is flashed at
`0x08000000` and uses DipStick's own 7 calibration slots. The upstream DT-2.0
two-part `.dfu`/`.hex` layout (part A and part B around the stock factory
calibration) is **not** used. The stock NanoVNA-D factory calibration area is
not reserved; calibrate after installing.

Flashing can't damage an H4: the update (DFU) mode is built into the chip and
can't be erased, so a flash that goes wrong is always recoverable (see
*If it won't start* below). DipStick is third-party firmware, and like any
third-party firmware you install it **at your own risk**.

**Before you start**

1. Download `NanoVNA-H4_DipStick-zh_CN.bin` from [Releases](../../releases).
   Check its SHA-256 against the one on the release page, and make sure it is
   the **H4** file (the NanoVNA-H Lite file gives an H4 a blank screen).
2. Charge the H4 and use a good USB data cable. Don't unplug it while flashing.
   Not sure the cable carries data? Plug the unit in while it is running
   normally and look for a new serial port. Nothing new means a charge-only cable.
   - Windows: a new COM port in Device Manager → Ports.
   - Mac: `ls /dev/cu.usbmodem*`
   - Linux: `ls /dev/ttyACM*`
3. Put the H4 in update (DFU) mode. The screen stays dark.
   - From DipStick: Settings → Firmware update (press twice).
   - From the stock firmware, for a first install: CONFIG → EXPERT SETTINGS →
     DFU → RESET AND ENTER DFU.
   - Or hold the jog button in while switching on.
   - Or, with it plugged in and running, open its serial port in a terminal
     program (for example `screen /dev/cu.usbmodem*` on a Mac) and type
     `reset dfu`, then Enter. This works from stock NanoVNA-D and from DipStick.

**Choose a flashing tool**

| | dfu-util | STM32CubeProgrammer |
|---|---|---|
| Runs on | Linux, Mac, Windows | Windows, Mac, Linux |
| Works on | every H4 | every H4 |
| How | three commands | point and click |

Not sure? Use dfu-util: it works on every H4.

**dfu-util**

1. Install it:
   - **Linux**: `sudo apt install dfu-util` (Debian, Ubuntu, Raspberry Pi OS),
     `sudo dnf install dfu-util` (Fedora) or `sudo pacman -S dfu-util` (Arch).
   - **Mac**: `brew install dfu-util`.
   - **Windows**: unpack the
     [dfu-util binaries](https://dfu-util.sourceforge.net/releases/dfu-util-0.11-binaries.tar.xz)
     (7-Zip opens `.tar.xz`) and run the commands below in its `win64` folder.
2. With the H4 in update mode, check that dfu-util sees it:
   ```
   dfu-util -l
   ```
   It should list a device `[0483:df11]`. If it doesn't:
   - **Linux**: if it lists the device but can't open it (`LIBUSB_ERROR_ACCESS`
     or a permission error), put `sudo` in front of this command and the two
     below.
   - **Windows**: install the WinUSB driver for "STM32 BOOTLOADER" with
     [Zadig](https://zadig.akeo.ie/), then try again.
   - **Any system**: check the cable carries data and the screen is dark
     (update mode).
3. Back up (firmware, settings and calibrations):
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:262144 -U h4-backup.bin
   ```
4. Flash:
   ```
   dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D NanoVNA-H4_DipStick-zh_CN.bin
   ```
   On a Mac, dfu-util can stop at `Transitioning to dfuMANIFEST state` and not
   return. If it shows `File downloaded successfully` and the screen has come
   back on, the flash is done: press Ctrl-C.

**STM32CubeProgrammer** (free from ST)

1. Choose **USB**, then **Connect**.
2. **Back up**: on the Device memory tab, address `0x08000000`, size `0x40000`
   (256 KB), **Read**, then **Save as** `h4-backup.bin`.
3. **Erasing & Programming**: the `.bin`, start address `0x08000000`,
   **Start Programming**. Leave "Full chip erase" unticked if you are updating
   from the previous Chinese DipStick release and want to keep DipStick's own
   calibrations; tick it for a clean first install (it clears settings and all
   calibrations). Never change the **Option bytes** (that can lock the chip).

**After flashing**: switch it off and on. Check Settings → Generator chip
matches your H4's oscillator chip; updates can reset it. Most new units are
MS5351; hardware version **4.4_ZK** (on the back label) is **SWC5351**.

**Updating to a newer DipStick** is the same thing again: download the newer
file from [Releases](../../releases), put the H4 in update mode (Settings →
Firmware update) and flash it the same way. Your DipStick calibrations, saved
results and settings are kept when you use the usual dfu-util command. A stock
NanoVNA-D calibration is not part of this layout.

### 128 KB units

The H4's chip comes in a 128 KB and a 256 KB version made from the same silicon;
ST only guarantees the first 128 KB on the cheaper one. Every H4 build, stock
NanoVNA-D included, uses the full 256 KB (settings and calibrations live at the
top of it), so these units already rely on that memory, and they normally work.
STM32CubeProgrammer shows which one you have, and it is the only tool that
cares: dfu-util flashes both the same way, so with dfu-util you don't need to know.
DipStick has been tested on 256 KB units; on a unit that reports 128 KB it is
**at your own risk**. One 128 KB unit has been reported to lose its
calibrations when switched off (issue #34): DipStick checks every save, and
tells you on the Calibrated screen when the flash did not keep it. If yours
does this, please add your hardware version to that issue.

### If it won't start

Hold the jog button in while switching it on: the screen stays dark and the H4
is in update mode. Install DipStick again, or flash your backup, or the H4 file
from [NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases).
The backup is a plain `.bin`, so like any `.bin` it is flashed with the address:
```
dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D h4-backup.bin
```

### Do I need to load calibrations?

No: you can measure straight away. If you are updating from the previous
Chinese single-image release, DipStick's own calibrations, saved results and
settings are kept. A clean install uses the built-in STARTER
calibrations (HF all bands, VHF/UHF and LoRa/33cm) for ranges without your own
calibration. They are approximate; for
real readings, calibrate each range you use with the OPEN, SHORT, LOAD and, for
the PORT 2 screens, THRU.

Bands outside the starter ranges (for example 23cm) show **NO CAL** until you
calibrate them. Press **CAL** on the band (or Main menu → Calibrate) and follow
the arrow. About a minute per range; every band in the range is then ready.
For a custom range, use **This band only** or **Everything**; Everything is a
rough 1.5–1000 MHz calibration used only where no other calibration covers.

This fork uses its own single-image calibration slots and does not reserve the
stock NanoVNA-D factory calibration. A stock calibration is not something to
rely on after installing this firmware; do your own with the kit. Calibrations
you make in DipStick stay through updates when you flash with the usual
dfu-util command (do not use Full chip erase). Settings → Back up to SD keeps a
copy on the card.

To go back to stock, flash your full backup or the H4 file from
[NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases), then
calibrate the stock firmware again.

**What's different from stock in the H4 build:** from DT-1.0 there is no
Classic Mode: the NanoVNA-D graph screens, menus and keypads are not built, and
DipStick draws everything (that freed about 30 KB for the features above).
Sweeps go up to 201 points instead of 401 (plenty for antennas; Multi-band Scan
uses 51 per band, Tune Mode one frequency), and the serial
console on the internal header pins is off. USB is unchanged, so PC programs
like NanoVNA-Saver and NanoVNA-App connect as usual and can still drive full
sweeps. For the stock screens or 401-point lab work, flash stock NanoVNA-D.

## Quick start

1. **Main menu → Calibrate → HF all bands.** Follow the arrow: OPEN, SHORT,
   LOAD on PORT 1 (top right with the ports facing up). After LOAD, the H4
   offers the optional THRU step: join PORT 1 to PORT 2 with a short cable and
   press MEASURE, or press SKIP. The THRU step is needed for the PORT 2 screens.
   About a minute, once. (You can skip calibration at first: the STARTER
   calibration gives rough readings.)
2. **Antenna Check → BAND → HF → 20m.** Read the big number. The ▲ / ▼ keys
   either side of BAND step to the next band.
3. Turn the jog to move the target frequency, follow the SHORTEN / LENGTHEN
   hint, sweep again.
4. For **Loss / Gain**, **Filter Check** and **Choke Check**, open **Advanced**;
   they need the THRU step. Connect the device under test between PORT 1 and
   PORT 2.

Calibrate at the point where your antenna connects (the end of your cable or
adapter). Redo it when you change cables or adapters.

## Controls

| | Jog up / down | Jog press | Jog long press |
|---|---|---|---|
| Lists | move selection | open | back |
| Antenna Check | move target frequency | main menu | main menu |
| Tune Mode | move frequency | next step size | main menu |
| Frequency pad | | enter as MHz | back to Tune Mode |
| Charts | move marker | next chart | main menu |
| Cable Check | coax type | measure | main menu |
| Help pages | | back | back |

Hold the jog up or down to keep moving; the longer you hold, the faster it
goes. The soft keys along the bottom and the list rows also work by touch. In
Antenna Check, tap the boxed TARGET value to type any frequency; the keypad's
RESET returns the target to the frequency for the current MODE. On a chart,
tap to put the marker there. Tap a title with a **?** for help.
(Holding the jog *in* at power-on enters DFU update mode on the H4.)

## Building

```
git clone https://github.com/hugen79/NanoVNA-DipStick-zh_CN.git
cd NanoVNA-DipStick-zh_CN
python3 tools/dtcjk.py          # H4 Chinese glyphs
python3 tools/dtcjk.py --lite   # H/Lite Chinese glyphs
make TARGET=F303                # build/H4.bin
make TARGET=F072                # build/H.bin
```
Needs `arm-none-eabi-gcc` (tested with 13.2 and 14.2.1) and Python 3 with
fontTools/Pillow for the glyph tools. Run `make clean` between the two targets.
With the unit in update mode, `make TARGET=F303 flash` (or `TARGET=F072`) writes
the build with dfu-util.

When you change a Chinese UI string, regenerate the glyph subset first: put the
complete Fusion Pixel 12px proportional zh_hans font somewhere and run
`FUSION_FULL_FONT=/path/to/fusion-pixel-12px-proportional-zh_hans.ttf python3
tools/resubset_cjk.py`, then `python3 tools/dtcjk.py` and
`python3 tools/dtcjk.py --lite`. The title font is subset by
`tools/subset_title_font.py`; run it after regenerating `dt_fonts.c` with
`tools/dtfont.py`. The full instructions are in
[README-zh_CN.md](README-zh_CN.md).

### Source map

| File | What it does |
|---|---|
| `vna_modules/dt_ui.c` | Portrait interface: navigation, jog/touch input, calibration wizard (including THRU), custom range, multi-band scan, PORT 2 screens, Cable Check, help |
| `vna_modules/dt_screens.c` | Draws each screen from a plain data model; themes |
| `vna_modules/dt_gfx.c` | Display list rendered in strips, anti-aliased text |
| `vna_modules/dt_analyzer.c` | SWR dip analysis, cable length / loss, 75 Ω reference, band presets, saved-calibration lookup, S21 helpers |
| `vna_modules/dt_plot.c` | What the H4 build keeps of `plot.c` (DipStick draws every screen) |
| `vna_modules/dt_starter.c` | Built-in starter calibrations (generated data) |
| `vna_modules/dt_fonts.c` | Generated font bitmaps (see `tools/dtfont.py`, `vna_modules/FONTS-LICENSE.md`); the title font is subset by `tools/subset_title_font.py` |
| `vna_modules/dt_cjk.c`, `dt_cjk_lite.c` | Chinese glyph tables generated by `tools/dtcjk.py` |
| `vna_modules/dt_i18n.c` | Chinese UI string translations |
| `vna_modules/dtl_ui.c` | DipStick Lite (NanoVNA-H): every screen, drawn with the stock LCD text and fill functions |
| `tools/sim/dt_sim.c` | PC simulator: runs the real UI and analyzer code against a simulated antenna, cal parts, jog, touch and LCD |
| `tools/sim/dtl_sim.c` | PC simulator for DipStick Lite |

### Testing on a PC

```
cd tools/sim
gcc -O1 -g -w -fsanitize=address,undefined -fno-sanitize=object-size \
    -fno-sanitize-recover=undefined -I../.. -I../../vna_modules \
    -o dt_sim dt_sim.c ../../vna_modules/dt_screens.c \
    ../../vna_modules/dt_gfx.c ../../vna_modules/dt_fonts.c \
    ../../vna_modules/dt_cjk.c ../../vna_modules/dt_i18n.c -lm
mkdir -p out && ASAN_OPTIONS=detect_leaks=0 ./dt_sim --check h4_golden.txt
```
It walks every screen and path (calibration with wrong parts, bands, multi-band
scan, charts, a simulated coax for Cable Check, settings, help, Custom range,
the THRU step and the PORT 2 screens) and saves screenshots to `out/`.

DipStick Lite has its own simulator:
```
cd tools/sim
gcc -O1 -g -w -fsanitize=address,undefined -fno-sanitize=object-size \
    -fno-sanitize-recover=undefined -o dtl_sim dtl_sim.c \
    ../../vna_modules/dt_cjk_lite.c -lm
mkdir -p out_lite && ASAN_OPTIONS=detect_leaks=0 ./dtl_sim --check lite_golden.txt
```

The CI also runs the storage and import tests in `tools/sim`, the host unit
tests, and the H4/H firmware size checks.

## Thanks, RigExpert

RigExpert wrote a careful review of DipStick:
[A close look at the DipStick firmware](https://rigexpert.com/news/a-poor-mans-rigexpert-a-close-look-at-the-dipstick-firmware-for-nanovna-h4-december-11-2026-%C2%B7-rigexpert-ukraine-dipstick-makes-the-nanovna-h4-much-easier-to-use-but-it-does-not-turn-it-i/).
Thank you. Their main point is right: DipStick changes the screen, not the
instrument. This project is not affiliated with RigExpert.

## Credits and licenses

- Firmware: GPL v3 or later, same as NanoVNA-D. See the source headers.
- NanoVNA-D by DiSlord; original NanoVNA by edy555 (ttrftech).
- Power-on band and CB / 23cm presets: ideas from
  [NanoAnalyzer](https://github.com/pcpackrat/NanoAnalyzer) by pcpackrat.
- Chinese UI, Chinese pixel-font integration, the Chinese manuals and this
  fork's single-image H4 layout: this fork's maintainers and contributors.
- Chinese pixel font: Fusion Pixel Font (SIL OFL 1.1), see
  `vna_modules/LICENSE-OFL-FusionPixel.txt`.

### Contributors

Thank you to everyone who has tested, reported and built DipStick. This
credit list is the upstream project's, kept for history; this fork only builds
the NanoVNA-H4 and the 2.8" H (DipStick Lite). Entries about other ports and
Windows kits describe upstream work, not this fork's build.

**Code and documents**

- **whelgeson**: the coax list and custom velocity factor in Cable Check
  (PR #8), the dfu-util fix for "Operation exceeds memory limits" (issue #7), and
  Antenna Check MODE targets with ITU region band plans (PR #12).
- **ukbodypilot**: the NanoVNA V2_2 port, the `DT_V2` build option (PR #14) and
  a port's own port picture (PR #21); and the same port brought into its own
  folder here, run on his unit (PR #225).
- **ruchirguitar**: on Lite, HF Overview (PR #43), hold the jog to keep moving
  (PR #41), the Power on setting (PR #42) and the hidden-row tap fix (PR #39);
  and USB screenshots that came out scrambled in portrait (PR #40).
- **raveofthewaves**: the calibration-screen overflow, found by running the
  simulators under sanitizers (PR #38); Lite's test and size tools (PR #58),
  smaller build (PR #59) and faster text drawing (PR #61); `touchcal` and
  `touchtest` over USB (PR #60); the `capture` hang reports (issue #80); and
  the project's housekeeping: current build actions pinned to exact versions,
  the storage tests run under sanitizers, pinned Python tools and the testing
  guide in CONTRIBUTING (PRs #171, #172, #222, #234 to #237).
- **olibob**: the NanoVNA-F V2 build for Rev.C units (PR #47) and the call sign
  on its main menu (PR #55), both run on a Rev.C unit.
- **tanganyika**: the UK 60m allocation for ITU Region 1 (PR #78), the main
  menu's missing Coax Test note (PR #75), and one dfu-util section for every
  system, with Linux steps (PR #81). In DT-2.0: 8 KB of memory freed on the
  H4 (PR #224), the resonance marks on the Smith and R + jX charts, and Choke
  Check on 6m and 2m with the lead readings that take the test leads out of
  the result (from PR #76; a JIG key in DT-2.0, part of MEASURE from DT-2.01).
- **Specter242**: the fix for PC programs freezing the H4 (pull request #35),
  the board name that lets NanoVNA-Saver sweep Lite to 1.5 GHz (PR #36), and the
  time limit on waiting for a touch to lift (from pull request #37).
- **pid1**: on Lite, the Settings submenu (PR #98) and list keys that move a
  page at a time (PR #96); finding, tracing and testing the `touch` and
  `release` hang (issue #93); hardware runs of Lite 0.13 and 0.14; and install
  and build fixes in this README (PRs #91, #92).
- **bazatheman0, rioent, R1ch1e-Lee, N7SIX, Flying-Pit, dylanmc**: ran the original
  NanoVNA-F hardware check and the first DipStick build for it on their own units,
  within hours, with photos and comparisons (issue #52).
- **chevybowtie**: ADS-B 978 and 1090 in Antenna Check, in the F V2 build from
  V0.17 (from pull request #104).
- **qetuo**: testing and issue reports (band arrows into uncalibrated bands,
  button outlines on the dark themes, SWR at target as the main reading,
  23cm calibration check) and generator chip research (PR #6).

- **KJ5HST**: a review of the H4 build by reading, simulating and testing on a
  4.4_ZK (issues #120 to #130), and the fixes that came from it, now in the
  DT-1.17 test builds: "This band only" picks a slot that does not overwrite
  another band's calibration and asks before replacing one (PR #140), band
  names in the calibration list, and the factory calibration kept through an
  install. In DT-2.0: the two-part layout that made room for it (issue #147),
  first tried on his own H4, the fixes for "No load" flickering, for band
  calibrations taking turns in one slot, for BACK before a band is chosen and
  for "Measuring..." after a PC program, and the THRU step's note (PR #306).
  Found, fixed and bench-tested in the last day before the release: Choke
  Check rows in orange for no reason (PR #330), Filter Check showing another
  band's result (PR #331), "No load" on every band straight after an update
  (PR #329) and Firmware update hanging about one time in ten (PR #332).
- **romeo-echo-mike**: the automatic build for the NanoVNA-F V2, V3 and
  NanoVNA-F (PR #169), and a series of NanoVNA-F V2 measurement and calibration
  fixes under review (PRs #161 to #205). The Tune Mode fix in DT-2.0, for a
  frequency that no calibration covers, comes from his PR #165.
- **slagathor34**: NanoVNA-F V2 Rev.D start-up hardening and synthesizer start
  fixes (PRs #153, #154), the Saved Results label overrun (PR #152), and the
  Rev.D brightness, landscape, call sign and USB console work (PR #160), all
  under review.
- **eriksalo**: the experimental port to the Zeenko LiteVNA 64, and its
  maintainer (PR #150, issue #25).
- **chrismyers2000**: a USB serial port and console for the NanoVNA-F V2,
  tested on a Rev.C unit (PR #211, under review).
- **robiaman**: knob and battery reports on a DeepVNA 101 with hardware 3.2,
  and his own improvements for that board (issue #52, PR #241).
- **Sidpatchy**: an experimental build of full DipStick for the 2.8" NanoVNA-H
  (PR #101). **Waffleslop**: an installer script for the H4 (PR #90).
  **thombowles**: a Signal Generator screen for the H4 (PR #114).
  **uzzambutt**: extended charts and themes for Lite (PR #112). All under
  review.

**Testing and reports**

- **NickLD**: found and measured the LoRa/33cm calibration fault on a 2.8" H,
  and confirmed the fix (issue #72).
- **Damien0505**: found and traced the OPEN-step warning on units with a small
  raw signal (issue #45).
- **cbyrdmo**: ran DT-1.14 and DT-1.15 on a real H4 (issue #73).
- **anribeson**: asked for the NanoVNA-F V3 port and was the first to run it on
  a real V3 (issues #50, #53). **DirtyOptics**: the first V0.2 report, on a
  Rev.D unit (issue #53).
- **sorensandvold-spec**, **SergiuEpure** and **M0MBN**: NanoVNA-F V2 screen and
  update reports, and tests on units with other screens and Rev.C boards
  (issues #30, #33, #49).
- **pelakuti**, **timborn** and **Steven80808**: working reports from other
  units (issues #85, #82, #46).
- **K7BUX**: NanoVNA-Saver failing on the H4 (issue #29).
- **dtpoirot-git**: the touch calibration tap fault (issue #19) and macOS
  install reports (issues #16 to #18, #57).
- **Diaz-762**: the battery percentage on Lite (issue #15).
- **Mesh Dealer Dave** (MeshedUpMeshHead): reporting the 128 KB flashing
  problem with a clear log (issue #7).
- **k2ece** and **ensjens**: reporting the upside-down touchscreen (issue #5).
- **Kalib-KN4V**: reporting the upside-down screen on ST7789 NanoVNA-Hs (issue #9).
- **coreymckay4433** (YouTube): the idea for Coax Test (impedance and velocity
  factor of a cable).
- **superLost2**: a DipStick Lite right-edge text-clipping regression check (PR #87).
- **TrashHauler**: round after round of DT-1.17 test builds on an H4 4.4_ZK,
  starting from a stock backup each time, and the band list that named the
  wrong slot (issue #176). In DT-2.0: the test builds from test 6 on, with
  the SD card checks on exFAT and FAT32, Choke Check compared with the stock
  firmware on a real choke, and the reports behind "no calibration, no
  verdict" and the Tune Mode calibration fix (issue #147).
- **smolz**, **genmce**, **2metertuesday-Albert** and **kb8fjo**: ran the
  DT-2.0 test builds on their own H4s. The read-backs from genmce and smolz
  showed both parts written and the factory calibration untouched
  (issue #147).
- **Slushy90**: found that Antenna Check could say ON TARGET at a very high
  SWR and fixed it on Lite (issue #324, PR #326). The same fix is in DT-2.0
  and in the F V2 test builds.
- **alekm**: a full run of the DT-1.17 test 4 checklist on hardware 4.2, and
  the finding that calibrations from older stock firmware are not imported
  (issue #176).
- **Flying-Pit**, **N7SIX**, **Mikahertz**, **fredzo** and **SP6VWN**: the
  battery reading and the knob on the original NanoVNA-F and DeepVNA 101,
  with probe runs, videos and measurements on hardware 3.1 and 3.2
  (issue #52).
- **G4KCM**: ran the two NanoVNA-F V2 Rev.D test files that narrowed down a
  start-up fault (issue #189).
- **AlainTH**: Lite reports on a 2.8" H, including the Smith chart freeze
  (issues #118, #180). **eto07eto-rgb**: the Lite freeze reports (issue #186).
- **BUSHA** and **apirkle**: ran the LiteVNA 64 port on a second and a third
  unit, and apirkle found a way back to the stock firmware that worked
  (PR #150).
- **WhiteElf**: hardware notes on the NanoVNA-F V2 Rev.C3 (issue #214).

Want to help? See [CONTRIBUTING.md](CONTRIBUTING.md).

### Supporters

DipStick is free. Thanks to everyone who supports the channel on
[Buy Me a Coffee](https://buymeacoffee.com/hamradiodude): you keep projects
like this going.

### Licenses and sources

DipStick is free software under the GNU General Public License, version 3 or
later ([LICENSE](LICENSE)), like NanoVNA-D. Firmware files on this fork's
[releases page](https://github.com/hugen79/NanoVNA-DipStick-zh_CN/releases) are
built from the tagged commit of their release.

What this fork builds on, and under which licence:

| Part | Licence | Where |
|---|---|---|
| NanoVNA-D by DiSlord, from the original NanoVNA by edy555 | GPL v3 or later | this repository (copyright headers kept in each file) |
| ChibiOS (H4 and Lite) | GPL v3 (RT) and Apache 2.0 (HAL) | `ChibiOS/` |
| FatFs (SD card) | FatFs licence (BSD style) | `FatFs/` |
| Text: Atkinson Hyperlegible by the Braille Institute, Ohm sign from DejaVu Sans | SIL Open Font License 1.1 | `vna_modules/FONTS-LICENSE.md` |
| Chinese pixel font: Fusion Pixel Font | SIL Open Font License 1.1 | `vna_modules/LICENSE-OFL-FusionPixel.txt` |
| Chinese manuals: Noto Sans SC | SIL Open Font License 1.1 | `doc/cn/` |
