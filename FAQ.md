# DipStick FAQ

The questions that come up most in the YouTube comments and in Issues. The
manuals go deeper: [H4](doc/DipStick-User-Manual.pdf),
[2.8" H (Lite)](doc/DipStick-Lite-User-Manual.pdf).

## Which NanoVNA do I need?

| Your unit | What to install | Status |
|---|---|---|
| 4" **NanoVNA-H4** | DipStick (`NanoVNA-H4_DT-x.y.bin`) | The main version |
| 2.8" **NanoVNA-H** | DipStick Lite (`NanoVNA-H_DipStick-Lite-x.y.bin`, or the `-smith` file) | Full release from Lite 0.15; the chip is nearly full |

The files are on the [Releases](../../releases) page. The H4 file gives an H a
blank screen and the other way round, so check the name before you flash.

## Will it run on my LiteVNA, VNA Air or another model?

Not yet, unless it is in the table above. A LiteVNA 64 build is being worked on
([issue #25](../../issues/25)). Each board needs its own port, and a port needs someone with that
unit to test it. Look in [Issues](../../issues) for your model: if it is there,
add a thumbs-up or offer to test; if not, open a feature request.

## Is there a version for the tinySA?

Yes: [SpecStik](https://github.com/HamRadioDude/SpecStik), for the tinySA and
tinySA Ultra. It is an early pre-release and needs testers.

## Is it free?

Yes. DipStick is open source under the GPL, version 3 or later, like the
NanoVNA-D firmware it is built on. Builders and sellers may install it on the
units they sell, as long as they pass it on under the same licence and say
where the source is.

## Can flashing brick my NanoVNA?

On the H4 and the H, no. The update (DFU) mode is built into the chip and
cannot be erased, so a flash that goes wrong can always be redone: hold the
jog button in while switching on, and flash again. Make a backup first; the
install steps show how. Never change the **Option bytes** in
STM32CubeProgrammer.

Like any third-party firmware, you install it at your own risk.

## How do I go back to the stock firmware?

Flash the backup you made before installing, the same way you flashed
DipStick. No backup? On the H4 or H, use the file for your model from
[NanoVNA-D releases](https://github.com/DiSlord/NanoVNA-D/releases).

## Will I lose my calibrations when I install or update?

No, as long as you don't tick "Full chip erase" in STM32CubeProgrammer. On an H4 coming from the stock firmware, DipStick imports the calibrations saved there if that firmware keeps them where NanoVNA-D does, as stock 1.2.50 does. Older stock firmware keeps them elsewhere (1.1.01 does): nothing is imported from it, so calibrate each range you use after installing. Calibrations you make in DipStick stay through updates.

## Do I have to calibrate before I can use it?

On the H4 you can measure straight away: any range without a calibration of
your own gets a built-in starter. Starters are rough, so for readings you can
trust, calibrate each range you use with your own kit (about a minute). On the
2.8" H there are no starters: calibrate first.

## Are calibrations kept on the SD card?

No. They are kept in the unit's own memory. On an H4 with an SD slot (hardware
4.3 and later), **Settings → Back up to SD** puts a spare copy on the card, and
**Restore from SD** brings it back.

## My 2.8" NanoVNA-H says 64 KB in STM32CubeProgrammer. Can I use DipStick Lite?

Several owners have, with `dfu-util` instead of STM32CubeProgrammer
([issue #89](../../issues/89)). These units report 64 KB but are written and
run beyond it: the firmware they ship with is already larger than 64 KB.
Make a backup first, then install with `dfu-util`. The
[step-by-step guide](INSTALL-Lite.md) walks through it, including getting
dfu-util on Windows. Reported working on hardware 3.6_MS and on a unit sold as V3.7.
If yours loses its calibrations at power-off afterwards, please say so on the
issue.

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

An install usually takes well under a minute. If dfu-util's progress bar
stops, the write has stopped partway. The unit is not damaged: its update mode
is built into the chip, so an install that did not finish can always be done
again.

1. Unplug the unit, put it back in update mode, and run the same dfu-util
   command again, with a short cable you know carries data.
2. If it stops again, plug the unit in through a USB hub. On some newer
   computers the unit is found, but the transfer then stops partway. ST, which
   makes the unit's processor, lists this as a known problem with the
   processor's update mode, and a hub between the computer and the unit is its
   fix.
3. On Windows, check the driver as described above, and try another USB port or
   computer.

## What is the Generator chip setting, and which one do I pick?

It tells DipStick which oscillator chip your unit has, so it knows how to make
the frequencies above a few hundred MHz. It is the same setting as MODE under
EXPERT SETTINGS in the stock NanoVNA-D firmware. The label on the back tells you
which to pick:

| Back label | Setting |
|---|---|
| 4.3_MS, 4.4_MS, 3.6_MS | MS5351 |
| 4.4_ZK | SWC5351 |
| No suffix (older units) | Si5351 |

If you change it, calibrate again. On the one H4 tested (4.3_MS), all three
settings calibrated and measured correctly, so a wrong choice is not always
visible. Match the label anyway: it is what the firmware was designed around.

## I put the wrong part on during calibration and it did not warn me

It warns one step later than you might expect. The OPEN step cannot be judged
alone, so a wrong part there is reported after you measure the SHORT, as "OPEN
read like a LOAD", with a REDO OPEN key. A wrong part at the SHORT or LOAD step
is reported at that step. From DT-1.13 on the H4 and Lite 0.12 on the H this
holds on all three ranges; before that, the 800 to 1000 MHz range could miss it.

Screw each part fully home before you measure. A part that is only resting on
the connector reads like an open, and that looks like a wrong part.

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
signal. Never connect a transmitter to it: that can damage it. For power you
need an RF power meter, or a tinySA with enough attenuation in line.

## Is there a Smith chart on the 2.8" H? Why "Lite"?

The H's chip has about a third of the H4's room, so Lite cannot hold
everything at once. The H4 version has the Smith chart, Multi-band Scan,
themes, help pages and SD backup. Lite keeps the antenna and cable tools.

Lite comes as two files, and you install one or the other:

| File | Smith chart | SD card support |
|---|---|---|
| `NanoVNA-H_DipStick-Lite-x.y.bin` | No | Yes |
| `NanoVNA-H_DipStick-Lite-x.y-smith.bin` | Yes | No |

The Smith file makes room by leaving out SD card support, which Lite's screens
never used. What you lose is the `sd_list`, `sd_read` and `sd_delete` console
commands and running a `config.ini` from a card at power-on. If your H has a
card slot, take the card out for the Smith file. Both are DipStick Lite, and
you can swap between them without losing calibrations. Before Lite 0.15 the
Smith file had "experimental" in its name.

## What is "PC link" in Lite's Settings?

It chooses how a PC program such as NanoVNA-Saver or VNA Air reaches the H:
**USB** (the default, and what you want with a USB cable) or **Serial** (the
UART pins on the board, for add-ons). Leave it on USB unless you know you need
the other. The H4 has no such setting.

## Some builds say "experimental". What does that mean?

It means the build has passed the automatic tests and the PC simulator, but
has not yet been run on that hardware by us. The changelog and each release
page say which build was last tested on a real unit. If you try one, a short
"works on my unit" in Issues helps as much as a bug report.

## Where are the 3D printed stands from the video?

Coming. They will be posted when they are ready.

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
