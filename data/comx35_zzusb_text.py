"""BASIC 2 BASIC - COMX-35 Superboard V1.2: text of the USB statements (data for comx35_zzusb.py; writes nothing).

One item per row of the command table of the card ROM (COMX_SB_usb_command_table.csv, 112 rows): the entry of the Superboard layer
(`USB NAME` or `DOS NAME`), its forms, the description of what the command does, the actions, and the name of the firmware command.
Source of the texts: Superboard V1.2 manual (FW Build 200), chapters PC Disk Access to Other Commands, rewritten here.
The syntax strings use the grammar of the dialect entries: `[ ]` optional, words in lower case are parameters, upper case are
literals, `Bx` is the letter B followed by a bank number. The `[STR =]` / `INT =` prefix of the manual is not part of the syntax:
it is the third element of a form (what the form returns).
"""

# parameter descriptions shared by the entries (an entry can override them with its own `par`)
PD = {
    "filename": "Name of the file on the PC, between quotation marks and without extension: the PC program adds `.comx`, `.bin`, `.ram`, `.img` or `.txt`.",
    "dirname": "Name of a sub directory of the current PC directory, between quotation marks.",
    "start": "First address of the block (16-bit, decimal or hexadecimal, or a variable expression).",
    "end": "Last address of the block (16-bit, decimal or hexadecimal, or a variable expression).",
    "exec": "Address where a machine-code program starts when it is loaded with the `R` option.",
    "x": "0 or 1: off or on. Any other odd value counts as 1 and any other even value as 0.",
    "port": "Port number, 1 to 7.",
    "value": "The value to send or store.",
    "id": "Software identification number in the NVRAM software area, 1 to 255.",
    "bank": "RAM bank number, 8 to 14 (A for all the banks).",
    "drive": "Drive number, 1 or 2.",
    "state": "0 or 1: off or on.",
    "address": "Address in the memory named by the command.",
    "color": "Colour number, 1 (black) to 8 (white), as in the screen colours of the COMX.",
}

STR_PARAMS = {"filename", "filename1", "filename2", "dirname", "url", "command", "date", "time", "shape_string", "diskname"}

# (key) -> dict(name, cmd, forms=[(syntax, title, returns)], descr, page, actions=[(code, coverage, note)], par={}, notes)
ITEMS = {}


def item(key, entry, cmd, forms, descr, page=None, actions=(), par=None, notes=None, ev="MANUAL"):
    ITEMS[key] = dict(entry=entry, cmd=cmd, forms=forms, descr=descr, page=page, actions=list(actions), par=par or {}, notes=notes, ev=ev)


# ---- PC disk access -------------------------------------------------------------------------------
item("PLOAD", "USB PLOAD", "Load a program from the PC",
     [("USB PLOAD,filename [,start] [,S] [,R] [,Bx]", "Load a program file", "STR"),
      ("USB PLOAD,filename,start,B [,Bx]", "Load a binary file", "STR")],
     "Loads a program from a `.comx` file of the PC into the memory of the COMX. A BASIC program goes to the usual start of the user area unless a start "
     "address is given (it is rounded down to a multiple of 256); a machine-code file goes back to the addresses it was saved from. `S` shows what the file holds "
     "(start, end and execution address, or only BASIC), `R` runs the program when it is loaded, and a bank (`Bx`) also loads the `.ram` file of the same name into "
     "that RAM bank or into all of them. A binary file (`.bin`) needs the `B` option and a start address. With a RAM bank or a 32 KB RAM card selected, the program is loaded "
     "straight into it (it must run in the card window and have been saved from its start; `R` does not work there). With a string variable in front, "
     "an error does not stop the program: the string holds the message (`File not found in directory` or `RAM bank file not found`) and is empty when all went well.",
     "p. 8", [("LINK_PROG_LOAD", "FULL", "From a file of the PC.")],
     par={"start": "First address to load to (rounded down to a multiple of 256); a variable expression cannot start with R, S or B.",
          "x": None})
item("PSAVE", "USB PSAVE", "Save a program to the PC",
     [("USB PSAVE,filename [,start] [,Bx]", "Save the BASIC program", None),
      ("USB PSAVE,filename,start,end [,exec] [,B] [,D] [,Bx]", "Save a block of memory", None)],
     "Saves the program in memory to a `.comx` file of the PC: the BASIC program and any assembler code below the start of the BASIC (with F&M BASIC 2.0 only "
     "the BASIC part). With a start address only the memory from there on is saved, which is a way to save only the BASIC part. With a start and an end address "
     "that block is saved, with an optional execution address that `USB PLOAD` with `R` uses to start the machine-code program. `B` saves the block as a `.bin` file "
     "and `D` as a text dump (`.txt`); `Bx` also saves a RAM bank, or all of them, to the `.ram` file of the same name. A card selected with `CARD Sx` can be saved "
     "directly by giving the range of its window.",
     "p. 8", [("LINK_PROG_SAVE", "PARTIAL", "The BASIC program, to a file of the PC."), ("LINK_MEMORY_SAVE", "PARTIAL", "A block of memory, with start and end.")],
     par={"start": "First address to save (a variable expression cannot start with B or D).", "end": "Last address to save.",
          "exec": "Address where `USB PLOAD` with `R` starts the program."})
item("DLOAD", "USB DLOAD", "Load the variables from the PC",
     [("USB DLOAD,filename", None, "STR")],
     "Loads the data area for strings and arrays from a `.comx` file of the PC. With a string variable in front, a missing file does not stop the program: the string holds "
     "`File not found in directory` (and is empty if the file was found).", "p. 9", [("LINK_DATA_LOAD", "FULL", "From a file of the PC.")])
item("DSAVE", "USB DSAVE", "Save the variables to the PC",
     [("USB DSAVE,filename", None, None)],
     "Saves the data area for strings and arrays to a `.comx` file of the PC.", "p. 9", [("LINK_DATA_SAVE", "FULL", "To a file of the PC.")])
item("BLOAD", "USB BLOAD", "Load a RAM bank from the PC",
     [("USB BLOAD,filename [,Bx]", None, "STR")],
     "Loads a `.ram` file of the PC straight into RAM bank x (8 to 14, at most 8 KB), or into all the banks (up to 64 KB) when x is `A` or the bank is left out. "
     "With a string variable in front, a missing file does not stop the program: the string holds `RAM bank file not found`.", "p. 9")
item("BSAVE", "USB BSAVE", "Save a RAM bank to the PC",
     [("USB BSAVE,filename [,Bx]", None, None)],
     "Saves RAM bank x (8 to 14, 8 KB) to a `.ram` file of the PC, or all the banks (a 64 KB file) when x is `A` or the bank is left out.", "p. 9")
item("DEL", "USB DEL", "Delete a file on the PC",
     [("USB DEL,filename [,A] [,B] [,I] [,R] [,T] [,X]", None, "STR")],
     "Deletes a file of the PC. Without an option it is the `.comx` file; `A` deletes the file of all five types (`.comx`, `.bin`, `.img`, `.ram`, `.txt`), `B`, `I`, `R` and `T` "
     "the binary, image, RAM bank and text file, and `X` also the back-up files. With a string variable in front, a failure does not stop the program: the string holds `Could not delete file`.",
     "p. 10", [("DOS_DELETE", "FULL", "A file of the PC.")])
item("COMP", "USB COMP", "Compare two files on the PC",
     [("USB COMP(filename1,filename2 [,B] [,I] [,R] [,T])", None, "INT")],
     "Compares two files of the PC and gives 0 when they are identical, or the position of the first difference. Without an option the two `.comx` files are compared; "
     "`B`, `I`, `R` and `T` choose binary, image, RAM bank or text files.", "p. 10",
     par={"filename1": "Name of the first file.", "filename2": "Name of the second file."})
item("CD", "USB CD", "Change the PC directory",
     [("USB CD [,dirname]", None, "STR")],
     "Changes to a sub directory of the PC and gives back the current path (the last 127 characters if it is longer). Without a name nothing changes and the path is given; "
     "`..` goes up one level, and only one name per command is allowed.", "p. 10")
item("MKDIR", "USB MKDIR", "Create a PC directory", [("USB MKDIR,dirname", None, None)], "Creates a sub directory on the PC.", "p. 10")
item("RMDIR", "USB RMDIR", "Remove a PC directory", [("USB RMDIR,dirname", None, None)], "Removes a sub directory on the PC.", "p. 11")
item("CAT", "USB CAT", "List the PC directory",
     [("USB CAT [/W]", None, None)],
     "Shows the content of the current PC directory in the format of the COMX DOS catalogue. With `/W` the list is condensed to two names per line and the directories are marked with `*`.",
     "p. 11", [("DOS_DIRECTORY", "FULL", "The directory of the PC.")])

# ---- RAM banks -------------------------------------------------------------------------------------
item("RLOAD", "USB RLOAD", "Load a program from a RAM bank",
     [("USB RLOAD (bank)", None, None)],
     "Loads the program stored in RAM bank 8 to 14 into the main memory, in the first 8 KB of the user area. Together with `USB RSAVE` and `USB OLD` it lets a program "
     "swap pieces in and out of that area, so that a program can be much larger than the 32 KB of the machine. The program loaded must be continued: the main program can only "
     "go on after a `USB OLD`. Strings and arrays set in the swapped program before the main program has run are lost when it starts.", "p. 12",
     par={"bank": "Bank number, 8 to 14."})
item("RSAVE", "USB RSAVE", "Save a program to a RAM bank",
     [("USB RSAVE (bank)", None, None)],
     "Saves the program in the first 8 KB of the user area to RAM bank 8 to 14. See `USB RLOAD` for how the two are used to build programs larger than 32 KB.", "p. 13",
     par={"bank": "Bank number, 8 to 14."})
item("MOVE", "USB MOVE", "Move or copy a block of memory",
     [("USB MOVE (start, end, destination [,force [,slot, bank]])", None, None)],
     "Copies the memory from start to end to the destination; source and destination may overlap. A warning is given when the destination is ROM or an unsafe RAM area "
     "(the system area at the start of RAM, the top page and the stack), unless the force parameter is not zero; a copy into the card window always warns unless force is 1. "
     "A source in the card window comes from the slot and bank selected with `CARD Sx` and `CARD Bx`; the destination slot and bank can be given.", "p. 13",
     [("MEM_MOVE", "FULL", None)],
     par={"destination": "First address of the copy.", "force": "Not zero: do the move without any warning.", "slot": "Destination slot of a copy into the card window.",
          "bank": "Destination bank of a copy into the card window."})

# ---- clock ------------------------------------------------------------------------------------------
item("CLOCK", "USB CLOCK", "Show the clock on the screen",
     [("USB CLOCK (x)", None, None)],
     "Controls the clock at the top right of the screen: 0 removes and stops it, 1 shows it when no program is running, 2 shows it also while a program runs "
     "(software with its own interrupt routine may switch it off), 3 is the same as 0.", "p. 14", par={"x": "0 to 3: off, shown when idle, always shown, off."})
item("RTCFT", "USB RTCFT", "Set the FT bit of the clock chip",
     [("USB RTCFT (x)", None, None)],
     "Sets the FT bit of the real-time clock chip (an M48T58) to 0 or 1. Any other odd value counts as 1 and any other even value as 0.", "p. 14",
     par={"x": "0 or 1."})
item("RTCPC", "USB RTCPC", "Set the clock from the PC",
     [("USB RTCPC", None, None)],
     "Reads the date and time of the PC and sets the clock chip to it. The date format and the 12 or 24 hour format of the PC are stored in the NVRAM for `USB DATE` and `USB TIME`.", "p. 14")
item("DATE", "USB DATE", "Read or set the date",
     [("USB DATE", "Read the date", "STR"), ("USB DATE,date", "Set the date", None)],
     "Gives the current date as a string, in the format received from the PC with `USB RTCPC`, or sets it from a string in that format. The separator comes from the PC too "
     "(for example `/` or `-`; `PR USB DATE` shows it). The date is checked for format, month and day (also leap years) and an error is given if it is wrong.", "p. 14",
     par={"date": "The date as text, in the format of the PC."})
item("TIME", "USB TIME", "Read or set the time",
     [("USB TIME", "Read the time", "STR"), ("USB TIME,time", "Set the time", None)],
     "Gives the current time as a string, or sets it. The string follows the format of the PC given with `USB RTCPC`: 24 hours, or 12 hours with AM or PM at the end.", "p. 14",
     par={"time": "The time as text, `hh:mm:ss`."})
item("TIMEAM", "USB TIMEAM", "Set the time, AM",
     [("USB TIMEAM,time", None, None)], "Sets the time from a string, read as AM time. It works whatever the clock format.", "p. 15", par={"time": "The time as text, `hh:mm:ss`."})
item("TIMEPM", "USB TIMEPM", "Set the time, PM",
     [("USB TIMEPM,time", None, None)], "Sets the time from a string, read as PM time. It works whatever the clock format.", "p. 15", par={"time": "The time as text, `hh:mm:ss`."})

# ---- configuration -----------------------------------------------------------------------------------
item("LINE", "USB LINE", "Use the line editor, or draw a line",
     [("USB LINE", "Use the COMX line editor", None), ("USB LINE (x, y, color, x2, y2)", "Draw a line", None)],
     "Without arguments it switches off the F&M screen editor and uses the line editor of the COMX. With five arguments it draws a line from one point to another on the graphic screen, "
     "with the origin at the bottom left (unlike the text positions). The colour is one of 1 to 8; only one colour per 6 pixels of a row and per character cell can show.", "p. 16; p. 40",
     [("PLOT_LINE", "PARTIAL", "The form with arguments.")],
     par={"x": "Horizontal position of the start.", "y": "Vertical position of the start.", "x2": "Horizontal position of the end.", "y2": "Vertical position of the end."})
item("SCREEN", "USB SCREEN", "Use the screen editor, or set the start-up background",
     [("USB SCREEN", "Use the F&M screen editor", None), ("USB SCREEN (x)", "Set the start-up background colour", None)],
     "Without an argument it activates the F&M screen editor and clears the screen. With a colour number (1 black, 2 green, 3 blue, 4 cyan, 5 red, 6 yellow, 7 magenta, 8 white) it sets the "
     "background colour now and at start-up: unlike `SCREEN`, the value is kept in the NVRAM. The start-up colour is black unless set.", "p. 16",
     [("SCREEN_BACKGROUND", "PARTIAL", "The form with a colour; it is also kept for the next start.")],
     par={"x": "Colour number, 1 (black) to 8 (white)."})
item("COLOR", "USB COLOR", "Set the start-up character colours",
     [("USB COLOR (x)", None, None)],
     "Sets the colours of the characters now and at start-up; unlike `COLOR`, the value is kept in the NVRAM. The number 1 to 12 chooses a pair: the colour of normal text and the colour of "
     "the high characters (URL links); the start-up value is 12 (cyan and white).", "p. 16", [("SCREEN_COLOR", "PARTIAL", "Also kept for the next start.")],
     par={"x": "Colour pair, 1 to 12."})
item("CTONE", "USB CTONE", "Set the start-up colour mode",
     [("USB CTONE (x)", None, None)],
     "Sets the colour mode of the characters now and at start-up: 0 is colour and 1 is black and white. Unlike `CTONE`, the value is kept in the NVRAM.", "p. 17",
     [("SCREEN_COLOR_MODE", "PARTIAL", "Also kept for the next start.")], par={"x": "0 colour, 1 black and white."})
item("CHAR", "USB CHAR", "Choose the character set",
     [("USB CHAR [(x)]", None, None)],
     "Re-shapes the character set. Values 0 to 3 are kept in the NVRAM and used at the next start; 4 to 7 are not. The set is the standard COMX characters (0, 4), lower case by default and upper "
     "case on [[SHIFT]] (1, 5), upper case by default and lower case on [[SHIFT]] (2, 6) or the other way round (3, 7). Without a value the last set is shaped again. `COLOR` colours only part of "
     "the characters; a `USB CHAR` after it colours them all.", "p. 17", [("SCREEN_DEFINE_CHAR", "PARTIAL", "The whole character set.")],
     par={"x": "0 to 7: the character set; 4 to 7 are not kept."})
item("FLASH", "USB FLASH", "Switch the screen flash on or off",
     [("USB FLASH (x)", None, None)],
     "Since FW build 196 the screen is no longer switched off while `SHAPE`, `COLOR` and `USB CHAR` run. This command brings the old behaviour back (1) or removes it (0); the state is kept in the NVRAM.", "p. 17")
item("LOGOTUNE", "USB LOGOTUNE", "Switch the start-up tune on or off",
     [("USB LOGOTUNE (x)", None, None)], "Switches the tune of the start-up screen on (1) or off (0); the state is kept in the NVRAM.", "p. 17")
item("BOOTMSG", "USB BOOTMSG", "Switch the warm-start message on or off",
     [("USB BOOTMSG (x)", None, None)], "Switches the warm-start message of the start-up screen on (1) or off (0); the state is kept in the NVRAM.", "p. 18")
item("GO", "USB GO", "Switch between 40 and 80 columns",
     [("USB GO40", "Back to 40 columns", None), ("USB GO80 [(x)]", "Use the 80-column card", None)],
     "`USB GO40` switches the 80-column card off and goes back to the normal 40-column video; BASIC commands after a colon on the same line are ignored. `USB GO80` switches the 80-column card on. "
     "With x it sets the automatic start of the card: on (1) or off (0); no start-up screen is shown, and on a reset the machine asks for a warm (W) or cold (other key) start.", "p. 18",
     par={"x": "0 or 1: automatic start of the 80-column card off or on."})
item("SYSDISP", "USB SYSDISP", "Show the system settings",
     [("USB SYSDISP", None, None)],
     "Shows the settings kept in the NVRAM system area. The printer settings are shown only if the card and printer type are connected.", "p. 18")
item("SYSDEF", "USB SYSDEF", "Reset the system settings",
     [("USB SYSDEF", None, None)],
     "Writes the default values to the NVRAM system area: boot message and logo tune on, screen editor on, standard characters, clock display off, date format dd/mm/yy, 24-hour time, "
     "80-column auto boot off, colours screen 1, colour 12 and tone 0, volume 4, online on, flash off, and the printer settings (serial printer: 600 baud, 8 bits, no parity, LF, 2 stop bits, "
     "CR pause 5). The screen is cleared if the screen editor is not active; the start of the NVRAM software area is not changed (use `USB NVSTART`).", "p. 18")

# ---- NVRAM -------------------------------------------------------------------------------------------
item("NVLOAD", "USB NVLOAD", "Restore the NVRAM from the PC",
     [("USB NVLOAD", None, None)], "Restores the user and software part of the NVRAM from the back-up file `nvram.bin` in the root directory set in the PC program.", "p. 20")
item("NVSAVE", "USB NVSAVE", "Back up the NVRAM to the PC",
     [("USB NVSAVE", None, None)], "Saves the user and software part of the NVRAM to the back-up file `nvram.bin` in the root directory set in the PC program.", "p. 20")
item("SYSLOAD", "USB SYSLOAD", "Restore the system settings from the PC",
     [("USB SYSLOAD", None, None)], "Restores the NVRAM system area from the back-up file `system.bin` in the root directory of the PC program. The screen is cleared if the screen editor is not active.", "p. 20")
item("SYSSAVE", "USB SYSSAVE", "Back up the system settings to the PC",
     [("USB SYSSAVE", None, None)], "Saves the NVRAM system area to the back-up file `system.bin` in the root directory of the PC program.", "p. 20")
item("NVLIST", "USB NVLIST", "List the NVRAM software area",
     [("USB NVLIST", None, None)],
     "Lists the software area of the NVRAM: the user area defined, the space used and free, and the identification number, size and name (when known) of each stored item. "
     "The NVRAM has four areas: the user area, free for any use with `USB NVPOKE` and `PEEK`; the software area, managed with `USB NVPUT`, `NVGET`, `NVIGET`, `NVSGET`, `NVCLR` and `NVDEL`; "
     "the system area, reserved to the firmware; and the clock registers.", "p. 20")
item("NVPOKE", "USB NVPOKE", "Store a byte in the NVRAM",
     [("USB NVPOKE (address, value)", None, None)],
     "Stores a byte in the NVRAM: it enables the writing, stores the value and protects the NVRAM again. The address must be in the NVRAM range.", "p. 21",
     [("MEM_POKE", "PARTIAL", "NVRAM only.")], par={"address": "NVRAM address, within the NVRAM window.", "value": "The byte to store."})
item("NVPUT", "USB NVPUT", "Store data in the NVRAM software area",
     [("USB NVPUT (id, source, bytes)", "Store a block of memory", "STR"), ("USB NVPUT (id, integer, string)", "Store an integer and a string", "STR")],
     "Stores data in the NVRAM software area under an identification number: either a block of memory (from the source address, the given number of bytes) or the value of an integer "
     "variable together with a string. The returned string is empty when it worked, or says why not: `NVRAM full, data not stored`, `No rtc or nvram found, or nvram not inititiated`, "
     "`Nvram write enable error`. Without a string variable an error stops the program. A machine-code program can call the block form through a subroutine of the firmware.", "p. 21",
     par={"source": "First address of the block to store.", "bytes": "Number of bytes to store.", "integer": "An integer variable.", "string": "A string variable."})
item("NVGET", "USB NVGET", "Get data from the NVRAM software area",
     [("USB NVGET (id, destination)", None, "STR")],
     "Copies the block stored under an identification number back to memory, starting at the destination address. The returned string is empty when it worked, or `Software ID not found` "
     "or the NVRAM error. Without a string variable an error stops the program. A machine-code program can call it through a subroutine of the firmware.", "p. 22",
     par={"destination": "First address where the block is put."})
item("NVSGET", "USB NVSGET", "Get a stored string",
     [("USB NVSGET (id)", None, "STR")], "Gives the string stored under an identification number by the second form of `USB NVPUT`; the string is empty if the number is not found or there is no NVRAM.", "p. 23")
item("NVIGET", "USB NVIGET", "Get a stored integer",
     [("USB NVIGET (id)", None, "INT")], "Gives the integer stored under an identification number by the second form of `USB NVPUT`; the value is 0 if the number is not found or there is no NVRAM.", "p. 23")
item("NVSTART", "USB NVSTART", "Set the start of the NVRAM software area",
     [("USB NVSTART (start)", None, None)],
     "Moves the start of the software area, which also sets how much NVRAM is left to the user area. The address goes from the start of the NVRAM upwards in steps of 4 bytes; the stored "
     "data are moved, and the command is refused if the new area is too small to hold them. It is better not to use it in programs, so as not to change the setup of other users.", "p. 23",
     par={"start": "New start address of the software area, a multiple of 4."})
item("NVCLR", "USB NVCLR", "Clear the NVRAM software area", [("USB NVCLR", None, None)], "Clears the whole software area of the NVRAM.", "p. 23")
item("NVDEL", "USB NVDEL", "Delete a stored item",
     [("USB NVDEL (id)", None, None)], "Deletes the data stored under an identification number from the NVRAM software area.", "p. 24")

# ---- I/O ----------------------------------------------------------------------------------------------
item("JOY", "USB JOY", "Read a joystick",
     [("USB JOY (x)", None, "INT")], "Reads joystick 1 or 2 and gives the value, or prints it.", "p. 25", [("IO_JOYSTICK", "FULL", None)],
     par={"x": "1 or 2: the joystick."})
item("INP", "USB INP", "Read an input port",
     [("USB INP (port)", None, "INT")], "Reads an input port and gives the value, or prints it.", "p. 25", [("IO_PORT_IN", "FULL", None)])
item("OUT", "USB OUT", "Write to an output port",
     [("USB OUT (port, value)", None, None)], "Sends a value to an output port. The value is 8 bits for ports 1 to 3 and 16 bits for ports 4 to 7.", "p. 25", [("IO_PORT_OUT", "FULL", None)])
item("Q", "USB Q", "Read or set the Q line",
     [("USB Q (value)", "Set the Q line", None), ("USB Q", "Read the Q line", "INT")], "Sets the Q output line of the processor to the value, or reads it and gives the value.", "p. 25",
     par={"value": "The new state of Q."})
item("EF", "USB EF", "Read an EF line",
     [("USB EF (x)", None, "INT")], "Reads one of the EF input flags of the processor and gives the value, or prints it.", "p. 25", par={"x": "Number of the flag, 1 to 4."})

# ---- internet -----------------------------------------------------------------------------------------
item("ONLINE", "USB ONLINE", "Switch the online features on or off",
     [("USB ONLINE (x)", None, None)],
     "Switches the online features (`USB HSWEB`, `URL`, `URLGET`, `URLDISP` and `BROWSER`) off (0) or on (1). Off also stops the built-in games from syncing their high scores, and removes the "
     "delays when the machine runs without a PC.", "p. 26")
item("URL", "USB URL", "Set the URL to fetch",
     [("USB URL,url", "Set the address from a string", "STR"), ("USB URL (link)", "Set the address from a link on the screen", "STR")],
     "Sets the address used by `USB URLGET`, from a string or from a numbered link on the screen shown. The returned string is the address for the first form and empty for the second, "
     "or one of the errors `USB transfer timeout`, `USB transfer error`, `Online features disabled`.", "p. 26", par={"url": "The address, as text.", "link": "Number of the link on the screen."})
item("URLGET", "USB URLGET", "Fetch a screen of the set URL",
     [("USB URLGET (screen)", None, "STR")],
     "Fetches screen number x of the page at the address set with `USB URL`, from the PC. The returned string is empty if it worked, or an error: `USB transfer timeout`, `USB transfer error`, "
     "`Online features disabled`, `Network error`, `No more data found`, `URL not found`.", "p. 26", par={"screen": "Number of the screen of the page."})
item("URLDISP", "USB URLDISP", "Show the fetched screen",
     [("USB URLDISP", None, None)],
     "Shows the last screen fetched with `USB URLGET`, with the character set of `USB CHAR (7)` and the colours of the page. If no valid data were fetched the machine will most likely crash.", "p. 26")
item("BROWSER", "USB BROWSER", "Start the text browser",
     [("USB BROWSER [,url]", None, None)],
     "Opens an address in the text browser, or the home page if none is given. The joystick moves between the links and follows them, `+` and `-` scroll, `G` goes to an address, `H` to the "
     "home page, the digits to the bookmarks, `?` shows the help and [[CNTL + B]] goes back to BASIC.", "p. 27",
     par={"url": "Address to open, as text; the home page when omitted."})
item("EMAIL", "USB EMAIL", "Start the e-mail editor",
     [("USB EMAIL", None, None)],
     "Starts the e-mail editor: a form is filled in with the keys and the joystick, and aliases defined in the PC program can be used as recipients. [[CNTL + B]] goes back to BASIC.", "p. 30")
item("HSWEB", "USB HSWEB", "Send the high scores to the server",
     [("USB HSWEB", None, "STR")],
     "Synchronises the high scores stored in the NVRAM with the Superboard high-score server, for the games that have a score stored. The player name and location come from the PC program. "
     "The returned string is empty if it worked, or an error (`USB transfer timeout`, `USB transfer error`, `Network error`, `Server error`, `Online features disabled`); without a string variable an error stops the program.", "p. 30")

# ---- turbo tape ---------------------------------------------------------------------------------------
for _k, _n, _what in [("TLOAD", "Load a program from tape, turbo", "loads a program from tape"), ("TSAVE", "Save a program to tape, turbo", "saves a program to tape"),
                      ("TDLOAD", "Load the variables from tape, turbo", "loads the strings and arrays from tape"),
                      ("TDSAVE", "Save the variables to tape, turbo", "saves the strings and arrays to tape")]:
    item(_k, "USB " + _k, _n, [("USB %s [+]" % _k, None, None)],
         "The F&M turbo tape routine that %s like the normal command but much faster. The `+` form is the improved version with a different recording format: files made by the normal form "
         "load with both, files made by the `+` form load only with the `+` form." % _what, "p. 32")

# ---- printer ------------------------------------------------------------------------------------------
item("PON", "USB PON", "Switch the printer on",
     [("USB PON", None, None)],
     "Looks for a standard printer card and, if there is none, for the thermal printer card, selects it and sends the text output to the printer; control characters are suppressed. "
     "`USB POFF` switches it off. Most `USB` and `DOS` commands also switch the printer off, except `USB CAT`, `VER`, `CD`, `HEX`, `BIN`, `NVLIST`, `HELP`, `SYSDISP` and `HISTORY`.", "p. 33",
     [("HW_PRINTER_ON", "FULL", None)])
item("POFF", "USB POFF", "Switch the printer off", [("USB POFF", None, None)], "Switches the printer output off.", "p. 33", [("HW_PRINTER_OFF", "FULL", None)])
item("PTV", "USB PTV", "Show the text on the screen while printing",
     [("USB PTV (x)", None, None)],
     "Chooses what happens to the screen after `USB PON`: with 0 (the default) the text goes to the printer only, with 1 to the screen and the printer. With 1 the clock is switched off while the printer is on.", "p. 33",
     par={"x": "0 printer only, 1 screen and printer."})
item("PCNTL", "USB PCNTL", "Choose how control characters are printed",
     [("USB PCNTL (x)", None, None)],
     "Chooses what is printed for control characters: suppressed (1) or as hexadecimal values (0). The value is kept in the NVRAM and used by `USB PON`, `PTEST`, `PLIST` and `PPR`.", "p. 33")
item("PKB", "USB PKB", "Send the keyboard to the printer",
     [("USB PKB (x)", None, None)], "Chooses whether the keys typed are also sent to the printer: yes (1, the default) or no (0).", "p. 33")
item("PMEMDUMP", "USB PMEMDUMP", "Print a memory dump",
     [("USB PMEMDUMP (start, end)", None, None)],
     "Prints a memory dump on the printer. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are printed.", "p. 33", [("PRINTER_DUMP", "PARTIAL", None)])
item("PTEST", "USB PTEST", "Run the printer test", [("USB PTEST", None, None)], "Runs the printer test routine.", "p. 34", [("HW_PRINTER_TEST", "PARTIAL", None)])
item("PSET", "USB PSET", "Set the serial printer",
     [("USB PSET", None, None)], "Sets the configuration of the serial printer; it is kept in the NVRAM and used by the other printer commands.", "p. 34")
item("PLIST", "USB PLIST", "List the program on the printer",
     [("USB PLIST", None, None)], "Does the same as `LIST`, with the output sent to the printer.", "p. 34", [("PRINTER_LIST", "FULL", None)])
item("PPR", "USB PPR", "Print on the printer",
     [("USB PPR", None, None)], "Does the same as `PRINT`, with the output sent to the printer.", "p. 34", [("PRINTER_PRINT", "FULL", None)],
     notes="The manual [30102] writes `USB PPR / USB PPRINT`; the command table of the ROM holds the word `PPR` (da verificare whether `PPRINT` is also accepted).")

# ---- F&M monitor, games ---------------------------------------------------------------------------------
item("MON", "USB MON", "Start the F&M monitor",
     [("USB MON", None, None)],
     "Starts the F&M machine-code monitor. Its program start value is kept in the first bytes of the user area, so it is saved with the program by `USB PSAVE` and must never be set below the "
     "end of that area, or the monitor crashes. A machine-code program can call the register read function of the monitor through a subroutine of the firmware.", "p. 35", [("SYS_MONITOR", "FULL", "The menu keys of the monitor are in the firmware section Superboard monitor (USB MON).")],
     notes="A menu program, not a command-line monitor: the options (change memory, hexdump, move, auto-store, read registers, auto-increment, increment and decrement, delete, insert, clear, program start, text colour, back) are chosen with the keys named on the screen and no command is typed, so it adds no row to the table of firmware commands: its keys are in the firmware section of the monitor. TESTED by the user on the Emma 02; the names of the options are the texts of the card ROM (INFERRED).")
item("DMON", "USB DMON", "Start the F&M disk monitor",
     [("USB DMON", None, None)], "Starts the F&M disk monitor. It uses some BASIC RAM: the command saves these areas to RAM bank 15 and restores them on the way back to BASIC (key 3).", "p. 35", [("SYS_MONITOR", "FULL", "The disk monitor. Its menu keys are in the firmware section Superboard disk monitor (USB DMON).")],
     notes="A menu program, not a command-line monitor: the options (address, increment and decrement, speed, track, side, save track, load track, text colour, back) are chosen with the keys named on the screen and no command is typed, so it adds no row to the table of firmware commands: its keys are in the firmware section of the monitor. TESTED by the user on the Emma 02; the names of the options are the texts of the card ROM (INFERRED).")
item("TENNIS", "USB TENNIS", "Play Tennismania",
     [("USB TENNIS", None, None)], "Starts the game Tennismania. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit ([[CNTL + B]]); the high scores are kept in the NVRAM under software number 11.", "p. 36")
item("SPACE", "USB SPACE", "Play Space Invaders",
     [("USB SPACE", None, None)], "Starts Space Invaders. [[CNTL + B]] goes back to BASIC and `S` switches the sound on and off; the high score and the sound setting are kept in the NVRAM under software number 4. "
     "The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.", "p. 36")
item("WORM", "USB WORM", "Play Eat a Worm",
     [("USB WORM", None, None)], "Starts Eat a Worm, a version without the bonus and level features but with a counter of the worms to eat before a wall forms, and a speed that grows the longer you play. "
     "[[CNTL + B]] goes back to BASIC and `S` switches the sound on and off; the high score and sound setting are kept in the NVRAM under software number 5. The BASIC RAM it uses is saved to RAM bank 15 and restored on exit.", "p. 36")

# ---- COMX DOS and images -----------------------------------------------------------------------------------
item("IMGTEST", "USB IMGTEST", "Check a disk image on the PC",
     [("USB IMGTEST,filename", None, None)], "Checks the format of a disk image file of the PC and tells whether the floppy disk must be formatted single or double sided and single or double density.", "p. 37")
item("IMGTODISK", "USB IMGTODISK", "Copy a disk image to a floppy disk",
     [("USB IMGTODISK,filename [/drive]", None, None)],
     "Copies an image file (`.img`, the extension is not typed) of the PC to a floppy disk, showing the side and track being written. The disk must have been formatted with `DOS INIT` with the same parameters "
     "as the image (`USB IMGTEST` tells which). A long press of ESC stops the command, but the disk is then unusable.", "p. 37")
item("DISKTOIMG", "USB DISKTOIMG", "Copy a floppy disk to an image file",
     [("USB DISKTOIMG,filename [/drive]", None, None)],
     "Copies the floppy disk to an image file (`.img`, the extension is not typed) of the PC, showing the side and track being read. A long press of ESC stops the command, but the image is then unusable.", "p. 37")
item("BOOT", "DOS BOOT", "Boot the DOS from ROM", [("DOS BOOT", None, None)], "Forces the COMX DOS 1.4 to be booted again from the ROM. The startup program of a disk is not used.", "p. 48")
item("INIT", "DOS INIT", "Format a disk",
     [("DOS INIT", None, None)], "Formats a disk, with the same questions as the INIT program of the DOS disk. The DOS is booted afterwards.", "p. 48")
item("STARTUP", "DOS STARTUP", "Format a disk with a startup program",
     [("DOS STARTUP", None, None)],
     "Formats a disk like `DOS INIT`, but with an F&M boot sector that loads and runs a program called `STARTUP` when the DOS is booted from that disk after a power-up. Right afterwards "
     "the next DOS command fails with `File not found in directory`, because the DOS boots and finds no `STARTUP` yet; a `DOS NEW` clears it.", "p. 48")
item("LABEL", "DOS LABEL", "Change the disk name",
     [("DOS LABEL,diskname [/drive]", None, None)], "Changes the name of the disk to a string of at most 8 characters.", "p. 49", par={"diskname": "The new name, at most 8 characters."})
item("LOCK", "DOS LOCK", "Protect files",
     [("DOS LOCK [,filename] [,D] [,W] [/drive]", None, None)],
     "Protects a file of the disk, or all the files if no name is given: `D` against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.", "p. 49")
item("UNLOCK", "DOS UNLOCK", "Remove file protection",
     [("DOS UNLOCK [,filename] [,D] [,W] [/drive]", None, None)],
     "Removes the protection of a file of the disk, or of all the files: `D` the protection against deletion and `W` against writing; with neither, both. Drive 1 is used unless a drive is given.", "p. 49")
item("DISKCOPY", "DOS DISKCOPY", "Copy a whole disk",
     [("DOS DISKCOPY", None, None)],
     "Makes an exact copy of a disk, formatting the destination first. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.", "p. 49")
item("FILECOPY", "DOS FILECOPY", "Copy a file",
     [("DOS FILECOPY", None, None)],
     "Copies one file of a disk. It destroys RAM banks 13 and 14, which hold the BASIC memory in use during the copy; that memory is restored only if the command ends well.", "p. 49")

# ---- graphics -----------------------------------------------------------------------------------------------
item("GRAPH", "USB GRAPH", "Choose a graphic screen",
     [("USB GRAPH", "Back to the text screen", None), ("USB GRAPH (screen)", "Choose a graphic screen", None)],
     "Without an argument it goes back to the normal text screen (clears it and shapes the character set again); this also happens when a program ends. With a number from 0 to 7 it sets the graphic "
     "screen: bit 0 makes characters 6 by 16 pixels, bit 1 double width and height pixels, bit 2 the NTSC resolution. The graphics are simulated with 127 characters, so only part of the area can be addressed "
     "and `USB PLOT`, `LINE`, `CIRCLE` and `ELLIPSE` stop drawing when the characters run out; screen 7 is the one where they never run out.", "p. 38",
     par={"screen": "0 to 7: the graphic screen; 0, 2, 4 and 6 also allow PRINT and CPOS."})
item("PLOT", "USB PLOT", "Plot a pixel or a character",
     [("USB PLOT (x, y, color)", "Plot a pixel", None), ("USB PLOT (x, y, color, character)", "Plot a character", None)],
     "Plots a pixel at x, y with the origin at the bottom left of the screen (not like CPOS). The colour is 1 (black) to 8 (white); only one colour is possible for each 6 pixels of a row and "
     "only colours 1 to 4 or 5 to 8 on one character cell, so a new colour can change pixels already drawn. With a fourth argument it draws a character as defined in the ROM set, with x, y at its top left corner.", "p. 40",
     par={"x": "Horizontal position.", "y": "Vertical position, from the bottom.", "character": "Character number (A is 65, lower case 97 to 122)."})
item("CIRCLE", "USB CIRCLE", "Draw a circle",
     [("USB CIRCLE (x, y, color, radius)", None, None)], "Draws a circle with its centre at x, y, with the origin at the bottom left of the screen.", "p. 40", [("PLOT_CIRCLE", "FULL", None)],
     par={"x": "Horizontal position of the centre.", "y": "Vertical position of the centre.", "radius": "Radius in pixels."})
item("ELLIPSE", "USB ELLIPSE", "Draw an ellipse",
     [("USB ELLIPSE (x, y, color, a, b)", None, None)], "Draws an ellipse with its centre at x, y, horizontal radius a and vertical radius b, with the origin at the bottom left of the screen.", "p. 40", [("PLOT_ELLIPSE", "FULL", None)],
     par={"x": "Horizontal position of the centre.", "y": "Vertical position of the centre.", "a": "Horizontal radius.", "b": "Vertical radius."})
item("DCHAR", "USB DCHAR", "Double the character lines",
     [("USB DCHAR (state)", None, None)],
     "Bit 0 chooses 16 lines per character instead of 9 (8 on NTSC); bit 1 clears the new lines. With 1 or 3 the graphic capacity almost doubles; lines 10 to 16 show random shapes until `USB SHAPE` sets them, "
     "unless bit 1 is set. With 3 the screen editor is switched off and a `USB GRAPH` is run on return to the BASIC prompt. With 1 half of the lines are no longer shown: give state 0 to go back.", "p. 41",
     par={"state": "0 to 3: bit 0 sixteen lines, bit 1 clear the new lines."})
item("SHAPE", "USB SHAPE", "Shape a character, extended",
     [("USB SHAPE (character, shape_string)", None, None)],
     "Like `SHAPE`, but the string can hold 16 bytes so that the lines 10 to 16 of the character can be shaped too (for use with `USB DCHAR (1)`). The screen editor reads the character number from line 10 of the "
     "shape, so after such a shape the character can no longer be typed; `USB LINE` at the start of the program and `USB GRAPH` and `USB SCREEN` at the end avoid this.", "p. 41",
     [("SCREEN_DEFINE_CHAR", "FULL", None)], par={"character": "Character number.", "shape_string": "The shape bytes as hexadecimal digits, two per line."})
item("TV", "USB TV", "Switch the picture on or off",
     [("USB TV (state)", None, None)], "Switches the TV picture off (0) or on (1). Printing a screen with the picture off and then switching it on shows it very fast; the keyboard is disabled while the picture is off.", "p. 41")
item("PPOKE", "USB PPOKE", "Store a byte in the page memory",
     [("USB PPOKE (address, value)", None, None)],
     "Stores a value in the page RAM of the video chip (addresses 0 to 1023, higher ones wrap). Unlike printing a character, it can put any character on the screen, including the line feed and carriage return codes. "
     "Where address 0 sits on the screen depends on the scrolling done; the system variables hold the current top of the screen.", "p. 42",
     [("MEM_POKE", "PARTIAL", "Page memory of the video chip.")], par={"address": "Page RAM address, 0 to 1023."})
item("CPOKE", "USB CPOKE", "Store a byte in the character memory",
     [("USB CPOKE (address, value)", "By address", None), ("USB CPOKE (character, line, value)", "By character and line", None)],
     "Stores a value in the character RAM of the video chip, which holds 16 bytes per character and one byte per line (address 0 to 2047, higher ones wrap). The address is the character number times 16 plus the line; "
     "the second form gives character and line apart.", "p. 42", [("MEM_POKE", "PARTIAL", "Character memory of the video chip.")],
     par={"address": "Character RAM address, 0 to 2047.", "character": "Character number.", "line": "Line of the character, 0 to 15."})
item("CPEEK", "USB CPEEK", "Read a byte of the character memory",
     [("USB CPEEK (address)", "By address", "INT"), ("USB CPEEK (character, line)", "By character and line", "INT")],
     "Reads a value from the character RAM of the video chip, by address or by character and line (as `USB CPOKE`).", "p. 42", [("MEM_PEEK", "PARTIAL", "Character memory of the video chip.")],
     par={"address": "Character RAM address, 0 to 2047.", "character": "Character number.", "line": "Line of the character, 0 to 15."})
item("DWIDTH", "USB DWIDTH", "Double the pixel width",
     [("USB DWIDTH (state)", None, None)], "Sets the pixel width to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL + S]] or state 0 goes back.", "p. 43")
item("DHEIGHT", "USB DHEIGHT", "Double the pixel height",
     [("USB DHEIGHT (state)", None, None)], "Sets the pixel height to double (1) or normal (0). Half of the lines are no longer shown and the screen editor copes badly: [[CNTL + S]] or state 0 goes back.", "p. 43")
item("LIGHTRM", "USB LIGHTRM", "Highlight a REM line",
     [("USB LIGHTRM line", None, None)], "Changes the colour of the text of the `REM` on that line from the output colour to the input colour; a second time on the same line goes back.", "p. 44", par={"line": "Line number of the REM."})
item("HIDERM", "USB HIDERM", "Hide the number of a REM line",
     [("USB HIDERM line", None, None)],
     "Hides the line number of a `REM` line: the text after the `REM` is written over the number, so it can be used to place text on the screen. A second time on the same line goes back. "
     "Hidden lines cannot be edited from the screen.", "p. 44", par={"line": "Line number of the REM."})

# ---- other ---------------------------------------------------------------------------------------------------
item("VER", "USB VER", "Show the version", [("USB VER", None, None)], "Shows the version, copyright and date of the firmware.", "p. 50")
item("OLD", "USB OLD", "Restore the old program",
     [("USB OLD [,address]", None, None)], "Recalls the program at the given start-of-program address, or at the default one. At the default address the recall works only if the original program began with `10 REM`.", "p. 50",
     par={"address": "Start address of the program to recall."})
item("HELP", "USB HELP", "Show the help for a command",
     [("USB HELP [,command]", None, None)],
     "Shows the format of a command, or of every command that contains the given text (`USB HELP \"USB\"` shows all `USB` commands). `*` shows all the BASIC commands, and with no text a short explanation is shown. "
     "A page of more than 24 lines waits for a key; Q quits.", "p. 50", par={"command": "Text to look for, between quotation marks."})
item("HISTORY", "USB HISTORY", "Show the last commands",
     [("USB HISTORY", None, None)], "Shows the last 8 commands, which the screen editor can recall with [[CNTL + R]].", "p. 50")
item("HEX", "USB HEX", "Convert a number to hexadecimal",
     [("USB HEX (value)", None, "STR")], "Gives the hexadecimal text of a number or variable; the largest value is 8388607 (7FFFFF).", "p. 50")
item("BIN", "USB BIN", "Convert a number to binary",
     [("USB BIN (value)", None, "STR")], "Gives the binary text of a number or variable, in 8, 16 or 24 bits; the largest value is 8388607.", "p. 50")
item("POS", "USB POS", "Read a character from the screen",
     [("USB POS (row, column)", None, "INT")], "Gives the character code at a screen position; row 0, column 0 is the top left corner.", "p. 50", [("SCREEN_READ_CHAR", "FULL", None)],
     par={"row": "Row, from 0 at the top.", "column": "Column, from 0 at the left."})
item("MEMDUMP", "USB MEMDUMP", "Show a memory dump",
     [("USB MEMDUMP (start, end)", None, None)], "Shows a memory dump on the screen. If the card window is included, the slot and bank selected with `CARD Sx` and `CARD Bx` are shown.", "p. 51")
item("CLS", "USB CLS", "Clear the screen",
     [("USB CLS", None, None)], "Clears the screen.", "p. 71", [("SCREEN_CLS", "FULL", None)],
     notes="It is in the command table of the ROM but not described in the manual [30102]: the effect is from the name and the start-up code, da verificare.",
     ev="INFERRED")
item("AIBO", "USB AIBO", "Tribute text",
     [("USB AIBO", None, None)],
     "Scrolls the screen clear and prints a tribute to a dog named Aibo: the meaning of the name in Japanese and a farewell from the authors. With an argument (`USB AIBO X`) it answers `INVALID PARAMETER`.",
     None,
     notes="A word of the command table that the manual [30102] does not describe. TESTED on the Emma 02 with Super Board V1.2; the ROM shows the same: it scrolls the screen with nine blank lines and then prints the text.",
     ev="TESTED")


# ---- descriptive names for the single `x` parameters (answer of Organizzazione, 2026-12-14): `x`/`y` stay only for pixel coordinates ----
import re as _re
_XNAMES = {"USB CLOCK": ("mode", "0 to 3: off, shown when idle, always shown, off."),
           "USB RTCFT": ("state", "Value of the FT bit of the real-time clock, 0 or 1."),
           "USB SCREEN": ("color", "Colour number, 1 (black) to 8 (white)."),
           "USB COLOR": ("color_pair", "Colour pair, 1 to 12."),
           "USB CTONE": ("mode", "0 colour, 1 black and white."),
           "USB CHAR": ("character_set", "0 to 7: the character set; 4 to 7 are not kept."),
           "USB FLASH": ("state", None), "USB LOGOTUNE": ("state", None), "USB BOOTMSG": ("state", None),
           "USB GO": ("state", "0 or 1: automatic start of the 80-column card off or on."),
           "USB JOY": ("joystick", "1 or 2: the joystick."),
           "USB EF": ("flag", "Number of the flag, 1 to 4."),
           "USB ONLINE": ("state", None), "USB PTV": ("mode", "0 printer only, 1 screen and printer."),
           "USB PCNTL": ("state", None), "USB PKB": ("state", None)}
for _it in ITEMS.values():
    if _it["entry"] in _XNAMES:
        _new, _d = _XNAMES[_it["entry"]]
        _it["forms"] = [(_re.sub(r"\bx\b", _new, f[0]),) + tuple(f[1:]) for f in _it["forms"]]
        _old = _it["par"].pop("x", None)
        _it["par"][_new] = _d or _old or PD["state"]
for _k, _d in (("USB CPEEK", "Code of the character whose shape is read."), ("USB CPOKE", "Code of the character whose shape is changed."),
               ("USB SHAPE", "Code of the character whose shape is defined.")):
    for _it in ITEMS.values():
        if _it["entry"] == _k:
            _it["par"]["character"] = _d

