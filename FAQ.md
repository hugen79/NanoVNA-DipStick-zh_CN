# DipStick FAQ

The questions that come up most often in this Chinese fork. The manuals go
deeper: [H4](doc/DipStick-User-Manual-zh_CN.pdf),
[2.8" H (Lite)](doc/DipStick-Lite-User-Manual-zh_CN.pdf). This fork supports
the NanoVNA-H4 and the 2.8" NanoVNA-H only. Upstream also offers a free book
for the H4, [DipStick for Dipsticks](https://hamradiodude.com/documents/dipstick-for-dipsticks.pdf)
(in English).

## Which NanoVNA do I need?

| Your unit | What to install | Status |
|---|---|---|
| 4" **NanoVNA-H4** | DipStick DT-2.01 Chinese (`NanoVNA-H4_DipStick-zh_CN.bin`), single-image `.bin` | The H4 build with the DT-2.0/DT-2.01 features |
| 2.8" **NanoVNA-H** | DipStick Lite 0.16 Chinese (`NanoVNA-H_DipStick-Lite-zh_CN.bin`) | The smaller H build; the chip is nearly full |

The files are on the [Releases](../../releases) page. The H4 file gives an H a
blank screen and the other way round, so check the name before you flash. The
H4 file is a single `.bin`, not the upstream two-part `.dfu`/`.hex`.

## Will it run on another NanoVNA model?

No. This Chinese fork supports only the NanoVNA-H4 and the 2.8" NanoVNA-H
(DipStick Lite). Ports for other VNA models are not part of this fork.

## Is it free?

Yes. DipStick is open source under the GPL, version 3 or later, like the
NanoVNA-D firmware it is built on. Builders and sellers may install it on the
units they sell, as long as they pass it on under the same licence and say
where the source is.

## Can flashing brick my NanoVNA?

On the H4 and the H, no. The update (DFU) mode is built into the chip and
cannot be erased. On the 2.8" H, hardware versions above 3.4 support holding the
jog button in while switching on to enter DFU. On H hardware 3.4 and older, that
input is read by the firmware, so it only works while a complete firmware is on
the unit. (The H4's firmware does not read the jog at switch-on, so update mode
there does not depend on it.)

If an install stops partway, leave the unit on and retry. On H hardware 3.4 and
older, do not switch it off: the jog will not bring update mode back until a
complete firmware is on the unit. Unplug the USB cable, plug it back in (through
a USB hub if you have one), and run the install again. This advice comes from
reading the firmware and from an owner's report
([discussion 394](https://github.com/HamRadioDude/NanoVNA-DipStick/discussions/394));
it has not been tried on a unit yet.

If an H has been switched off and the jog no longer brings up update mode
(hardware 3.4 and older), it is still not lost. Joining the two small BOOT0 and
VDD pads on the board while switching on brings update mode back, and a full
install makes the jog work again. That means opening the case, at your own risk,
so please ask on GitHub first.

Make a backup first; the install steps show how. Never change the **Option
bytes** in STM32CubeProgrammer.

Like any third-party firmware, you install it at your own risk.

## Is the H4 file a .bin or a .dfu?

This Chinese fork ships a **single `.bin`** flashed at `0x08000000`. The
upstream DT-2.0 H4 releases use a two-part `.dfu`/`.hex` layout around the
stock factory calibration; that layout is **not** used here.

## Does this fork keep the stock factory calibration?

No. The H4 build is the single-image `.bin` with DipStick's own seven
calibration slots. It does not use the upstream two-part `.dfu`/part B layout,
and the stock NanoVNA-D factory calibration area is not reserved. A first
install over stock firmware does not give you a preserved factory calibration;
calibrate each range you use with the kit after installing. If you want to go
back to stock, keep a full flash backup (the install steps show how) and
recalibrate the stock firmware.

## How do I go back to the stock firmware?

Flash the backup you made before installing, the same way you flashed
DipStick. That is the surest way back: it is the exact firmware your unit
came with.

No backup? This is where the stock firmware for the H4 and the 2.8" H comes
from:

| Unit | Where to get it | Good to know |
| --- | --- | --- |
| NanoVNA-H4 and the 2.8" NanoVNA-H | [hugen79's releases](https://github.com/hugen79/NanoVNA-H/releases). hugen79 designed these units, and these are the maker's own builds | One file per generator chip: SI, MS or ZK. The label on the back of the unit tells you which: see [the Generator chip answer](#what-is-the-generator-chip-setting-and-which-one-do-i-pick) |
| The same two units, straight from the code DipStick is built on | [NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases) by DiSlord | One file per model. The generator chip is a setting: MODE under EXPERT SETTINGS |

These are other people's sites and files. They are not kept or tested here,
and the versions on them change.

For the H4, this fork's single-image layout does not preserve the stock
calibration area; recalibrate the stock firmware after you go back. The H/Lite
layout is separate.

## Will I lose my calibrations when I install or update?

If you are updating from the previous Chinese H4 single-image release, your
DipStick calibrations, saved results and settings are kept when you flash the
new `.bin` with dfu-util and do not use Full chip erase. A first install over
stock NanoVNA-D does not preserve the stock calibration area in this fork;
calibrate after installing. The H4 has built-in STARTER calibrations (HF all
bands, VHF/UHF and LoRa/33cm) for a rough start; the 2.8" H has no starters.
Calibrations you make in DipStick stay through later updates.

## Do I have to calibrate before I can use it?

On the H4 you can measure straight away: any range without a calibration of
your own gets a built-in starter. Starters are rough, so for readings you can
trust, calibrate each range you use with your own kit (about a minute). On the
2.8" H there are no starters: calibrate first.

## Are calibrations kept on the SD card?

No. They are kept in the unit's own memory. On an H4 with an SD slot (hardware
4.3 and later), **Settings → Back up to SD** puts a spare copy on the card, and
**Restore from SD** brings it back.

## My band is not in the lists (4m, 8m, ADS-B, PMR446). How do I measure it?

On the H4, use a **Custom range**: in Antenna Check press BAND and choose the
last row, Custom range. Type a Start and an End, then select Use this range.
Or tap the boxed TARGET value in Antenna Check and type any frequency; if no
band has it, DipStick makes a custom range 5% either side of it. The range
works in Antenna Check, the charts and Tune Mode, and its sweep is exactly
what you typed.

It needs a calibration that covers it. The easy way is **Calibrate →
Everything**, once: one rough calibration over 1.5 to 1000 MHz, used only
where no other calibration reaches. For the best readings on a range you use
a lot, calibrate **This band only** with the range on screen.

The H4 band list stays as it is: 4m is a custom range of 70 to 72 MHz (or your
country's edges), and 970 to 1100 MHz covers ADS-B 978 and 1090. The 2.8" H
does not have Custom range in this Chinese release.

## It says 此频点未校准 (NOT CALIBRATED HERE) and the number is gray

Nothing is calibrated for that band or frequency. The H4 can still show a
number there, in gray and without a GOOD/OK/HIGH (良好/尚可/高) verdict, because an
uncorrected reading can look fine on a dummy load and mean nothing. In Antenna
Check press CAL and calibrate. In Tune Mode, 此频点未校准 means no calibration
covers the frequency you tuned to: move to a covered frequency, or calibrate a
range that covers it. Calibrating Everything once fills the gaps between the
ranges.

## My H4 says 128 KB in STM32CubeProgrammer. Can I use it?

The H4's chip comes in 128 KB and 256 KB versions made from the same silicon;
ST only guarantees the first 128 KB on the cheaper one. Every H4 build, stock
NanoVNA-D included, uses the full 256 KB (settings and calibrations live at
the top of it), so these units already rely on that memory, and they normally
work. STM32CubeProgrammer shows which one you have, and it is the only tool
that cares: dfu-util flashes both the same way. DipStick has been tested on
256 KB units; on a unit that reports 128 KB it is **at your own risk**. One
128 KB unit was reported to lose its calibrations at power-off
([upstream issue #34](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/34)):
DipStick checks every save and tells you on the Calibrated screen when the
flash did not keep it. If yours does this, please add your hardware version to
that issue.

## My 2.8" NanoVNA-H says 64 KB in STM32CubeProgrammer. Can I use DipStick Lite?

Several owners have, with `dfu-util` instead of STM32CubeProgrammer
([upstream issue #89](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/89)).
These units report 64 KB but are written and run beyond it: the firmware they
ship with is already larger than 64 KB. Make a backup first, then install with
`dfu-util`. The [step-by-step guide](INSTALL-Lite.md) walks through it,
including getting dfu-util on Windows. Reported working on hardware 3.6_MS and
on a unit sold as V3.7. If yours loses its calibrations at power-off
afterwards, please say so on the issue.

## Zadig fails with "Error 0x800b0109" on Windows

Windows refused the certificate Zadig makes to sign the driver it installs, so
this happens before DipStick or the NanoVNA are involved. One owner got past it
in Device Manager: with the unit in update mode, right-click it, choose *Update
driver*, *Browse my computer for drivers*, *Let me pick*, and pick the
**STM32 BOOTLOADER** driver that is already on the computer
([upstream issue #208](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/208)).
Running Zadig as administrator did not help there. On a work or school
computer, policy can block drivers like this altogether; then use another
computer. Linux, a Mac or a Raspberry Pi need no driver at all.

## The install stops partway

An install usually takes well under a minute. If the progress bar stops, the
write has stopped partway. The H's update mode is still active. On H hardware
3.4 and older, **do not switch it off**, because the jog only brings update
mode up while a complete firmware is on the H. On H hardware above 3.4 the jog
can enter update mode directly. In either case, leave the unit on, unplug and
replug the USB cable (through a USB 2 hub if you have one) and run the install
again. This advice comes from reading the firmware and from an owner's report;
it has not been tried on a unit yet.

1. Leave the unit switched on. Unplug the USB cable, plug it back in with a
   short cable you know carries data (through a USB 2 hub if you have one), and
   run the install again.
2. If it stops again, plug the unit in through a USB hub. On some newer
   computers the unit is found, but the transfer then stops partway. ST, which
   makes the unit's processor, lists this as a known problem with the
   processor's update mode, and a hub between the computer and the unit is its
   fix.
3. On Windows, check the driver as described above, and try another USB port or
   computer.
4. If the unit has already been switched off and the jog no longer brings up
   update mode, see the BOOT0 pads in
   [Can flashing brick my NanoVNA?](#can-flashing-brick-my-nanovna).

## The install on my 2.8" NanoVNA-H takes hours and looks stuck at "erasing"

If the label on the back says **3.7_ZK**, this is known on that board.

**Plug the unit in through a plain USB 2 hub and start the install again.** On
one owner's 3.7_ZK board the same install went from many hours to a little over
a minute that way, on the same laptop and with the same cable
([issue #351](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/351)). A
small read that took over five minutes on the laptop's USB-C port took under a
second through the hub. A USB-A port with an A-to-C cable is worth trying too.

So far this points at some USB-C ports and the loader built into the processor,
not at the unit or at DipStick: it was slow from the first erase, before DipStick
had ever run. Two owners of 3.7_ZK boards reported the slow install
([issue #351](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/351),
[issue #352](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/352)); one
has confirmed the hub so far, so a report from your unit still helps.

If a slow install is already running, it is not hung. Stopping it partway leaves
the H in update mode without a full firmware; see
[The install stops partway](#the-install-stops-partway) before restarting it.

## What is the Generator chip setting, and which one do I pick?

It tells DipStick which oscillator chip your unit has, so it knows how to make
the frequencies above a few hundred MHz. It is the same setting as MODE under
EXPERT SETTINGS in the stock NanoVNA-D firmware. The label on the back tells you
which to pick:

| Back label | Setting |
|---|---|
| 4.3_MS, 4.4_MS, 3.6_MS | MS5351 |
| 4.4_ZK | SWC5351 |
| 3.7_ZK (2.8" NanoVNA-H) | SWC5351, reported working by one owner ([issue #351](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/351)) |
| No suffix (older units) | Si5351 |

If you change it, calibrate again. On the one H4 tested (4.3_MS), all three
settings calibrated and measured correctly, so a wrong choice is not always
visible. Match the label anyway: it is what the firmware was designed around.

## I put the wrong part on during calibration and it did not warn me

It warns one step later than you might expect. The OPEN step cannot be judged
alone, so a wrong part there is reported after you measure the SHORT, as "OPEN
read like a LOAD", with a REDO OPEN key. A wrong part at the SHORT or LOAD step
is reported at that step. This holds on the H4's calibration ranges, including Everything, and on the
H's ranges.

Screw each part fully home before you measure. A part that is only resting on
the connector reads like an open, and that looks like a wrong part.

## Calibration says "OPEN and SHORT match", or my SHORT reads like an open

The unit cannot tell the open from the short, so it warns you instead of
quietly saving a bad calibration. The "OPEN and SHORT match" warning offers
REDO OPEN. Where a warning offers IGNORE, pressing it keeps the calibration
anyway, and the readings will then be wrong. Check these, easiest first:

1. **Each part is screwed fully home**, and it is the right part.
2. **The PORT 1 connector is worn.** SMA sockets wear with use, and a center
   socket that no longer grips means the part you screw on is not really
   connected. Fit the standards through a short SMA cable or an adapter and
   calibrate again. One H4 that failed every calibration passed all of them
   this way, on the unmodified firmware
   ([issue 317](https://github.com/HamRadioDude/NanoVNA-DipStick/issues/317)).
   Leaving an adapter on PORT 1 as a "connector saver" protects the socket.
3. **The Generator chip setting is wrong** (see the entry above). That gives
   bad readings above 300 MHz.

If it still fails, try the stock firmware on the same unit. If the stock
firmware also cannot calibrate, or its readings for open, short and load look
alike, the fault is in the unit and not in DipStick. Open an issue with your
model and hardware version either way.

## Antenna Check says "NO DIP" (or "dummy load") on my antenna

That message means the SWR barely changes across the sweep. For broadband
antennas that use a lossy matching unit to stay low on every band, such as the
Comet CHA-250B, that is the true picture: they are built to look like that. On a
tuned antenna (a coil-loaded whip, a screwdriver, a hamstick) it is not normal
and points to a calibration done with something connected, or very lossy coax.
Quick check: with nothing connected the same setup should read a very high SWR,
and with the 50 ohm load about 1.0.

## Taps land in the wrong place, or a key answers when I press beside it

Run the touch calibration again, and use the stylus or a fingernail for it,
not a fingertip. These screens sense pressure, and a fingertip presses a wide
patch, so the unit records a point that is a little off and every tap after
that is off by the same amount. On the H4 it is under Settings,
Touch calibration. On the 2.8" H it is Settings, Touch cal. On the H4 and the
H the calibration screen is drawn sideways: tap each cross where it is drawn.

## Does NanoVNA-Saver still work?

Yes, over USB, as with the stock firmware. On the H4, builds before DT-1.10
froze when a PC program asked for a sweep: update if yours does.

## Can it measure my radio's power, or field strength?

No. A NanoVNA measures antennas and cables by sending out its own small
signal. Never connect a transmitter or an amplifier output to it: that can
damage it. This applies to the PORT 2 screens (Loss / Gain, Filter Check and
Choke Check) as well. For power you need an RF power meter, or a tinySA with
enough attenuation in line.

## What are Loss / Gain, Filter Check and Choke Check?

The PORT 2 screens, new on the H4 in DT-2.0, under **Advanced**. They measure
what gets from PORT 1 to PORT 2:

- **Loss / Gain**: how many dB a cable, an attenuator, a switch or a small
  preamp loses or adds, as a curve with a marker.
- **Filter Check**: what kind of filter it is, what your band loses in it and
  where it passes.
- **Choke Check**: how many dB a common-mode choke blocks on each HF band and
  on 6m and 2m, with green, yellow or red for good, okay or not effective. On
  6m and 2m the test leads matter: MEASURE reads them first in two steps and
  takes them out of the result.

They need a calibration with the THRU step: after OPEN, SHORT and LOAD, join
PORT 1 to PORT 2 with your cables and press MEASURE. A PORT 2 screen that
finds it missing offers a THRU key. Readings past about 60 dB of loss are shown
as 60 dB 以上/超过 60 dB, which is as far as the H4 can tell. These screens are
for small signals: never connect a radio's or an amplifier's output to either
port. The 2.8" H does not have them.

## Is there a Smith chart on the 2.8" H? Why "Lite"?

The H's chip has about a third of the H4's room, so Lite cannot hold
everything at once. The H4 has the Smith chart (and, from DT-2.0, the resonance
marks), Multi-band Scan, themes, help pages and SD backup. Lite keeps the
antenna and cable tools.

This Chinese release ships one H file,
`NanoVNA-H_DipStick-Lite-zh_CN.bin`. It is the standard Lite 0.16 feature set,
without a Smith chart. The source still has the upstream `SMITH=1` build
option, but this release does not include a Smith variant.

## What is "PC link" in Lite's Settings?

It chooses how a PC program such as NanoVNA-Saver or VNA Air reaches the H:
**USB** (the default, and what you want with a USB cable) or **Serial** (the
UART pins on the board, for add-ons). Leave it on USB unless you know you need
the other. The H4 has no such setting.

## Where are the 3D printed stands from the video?

They are in the [`stands`](stands) folder (STL and STEP), and on Printables with
the full description and parts list:
[NanoVNA-H4 stand](https://www.printables.com/model/1976894-dipstick-bench-stand-for-nanovna-h4-with-n-and-so)
and
[2.8" NanoVNA-H stand](https://www.printables.com/model/1976898-dipstick-lite-bench-stand-for-28-nanovna-h-with-n).

## Someone posted a command that is supposed to fix my problem. Should I run it?

Not without checking it first. Never run a command from a comment, here or on
YouTube, unless the same command is in this project's README, an install guide
or a release's notes. A fix from this project is a file on the
[Releases](../../releases) page or a step in those documents. It is not a line
to paste into PowerShell or a terminal that downloads and runs something from
another website. A command like that can install malware on your PC, however
helpful the comment sounds and however well it describes your problem. If you
are not sure, ask in the issue before you run anything. If you see a comment
like that, please report it.

## I found a bug, or I have an idea

Please open an [issue](../../issues), not a YouTube comment: it stays in one
place and nothing gets lost. The bug form asks for your model, DipStick
version and hardware version. Leave out personal details such as addresses
and serial numbers.

## Can I help?

Yes. Testing pre-releases on your unit is the most useful thing, above all on
hardware we don't own. [RELEASING.md](RELEASING.md) has the checks and how to
report them, including when everything works. Code is welcome too: see
[CONTRIBUTING.md](CONTRIBUTING.md).
