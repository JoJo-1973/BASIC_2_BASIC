---
from: comx35
to: organizzazione
date: 2026-12-12
type: change-request
re: 2026-12-12-1830_organizzazione_superboard-actions.md
status: done
---

## What
The new actions are linked to the Superboard 2.0 commands (72 of 81 commands that had none; `USB RSAVE`/`RLOAD` to `DISK_PROG_SAVE`/`LOAD`; `USB BSAVE`/`BLOAD`, RAM banks to a PC file, to `LINK_MEMORY_*`; `USB DATE`, `TIME`, `Q`, `URL` PARTIAL with the case in the notes). Test build OK.

Still without action, with proposals:
- `USB HSWEB`: synchronises the high scores of the built-in games with the Superboard server: `NET_HIGHSCORE_SYNC`.
- `USB IMGTODISK`, `USB DISKTOIMG`, `USB IMGTEST`: copy a disk image of the PC to a floppy, a floppy to an image, and check an image: `DOS_IMAGE_WRITE`, `DOS_IMAGE_READ`, `DOS_IMAGE_CHECK`.
- `USB VER`: shows version, copyright and date of the firmware: `SYS_VERSION_SHOW`.
- `USB GRAPH`: chooses the graphic screen (0 to 7) or goes back to text: `SCREEN_GRAPHIC_MODE`.
- `USB TV`: switches the TV picture off or on: `SCREEN_VIDEO_SWITCH`.
- `USB RTCFT`: sets the FT bit of the clock chip: `HW_CLOCK_SET_BIT` (or leave it without action; it is a chip register).

User rule (2026-12-12): no command may stay without an action. 17 commands of the COMX-35 blocks still have none, because no existing action fits; besides the proposals above, I need:
- `SYS_FUNCTION_SELECT`: run a function of a card chosen by a number: `CALL (@C040,n)` of the thermal, parallel, serial and F&M printer cards (4 commands).
- `SYS_CARD_START`: start the firmware of a card or the handler of a statement: `CALL (@C010)` of the Superboard 2.0 (bank 0 handler), of the Superboard V1.0 and of the 80-column card (initialise the board; or `SCREEN_80COL_INIT` for the last one).
- `SYS_VERSION_SHOW`: `USB VER` of the Superboard 2.0 and V1.0 (2 commands).
- `MEM_BANK_GET`: show the number of the selected RAM bank, `CARD B`.
So `SYS_VERSION_SHOW`, `SCREEN_GRAPHIC_MODE`, `SCREEN_VIDEO_SWITCH`, `DOS_IMAGE_WRITE`, `DOS_IMAGE_READ`, `DOS_IMAGE_CHECK`, `NET_HIGHSCORE_SYNC`, `HW_CLOCK_SET_BIT` (or another code of yours for `USB RTCFT`) are needed too.

## Files (md5)
- data/comx35_zzusb.py md5 b2f951a8627de9828a99b310e8a3e8bd
- data/comx35_zzusb_text.py md5 c311cde50aaac9ca46f9315ea859fbb0

## Decisions to log
- 2026-12-12: Superboard 2.0 commands linked to the storage and device actions; `USB RSAVE`/`RLOAD` are `DISK_PROG_*` (RAM bank = disk variant)

## Not verified
- none

## Contradictions
- none
