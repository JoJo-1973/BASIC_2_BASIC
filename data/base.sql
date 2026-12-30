-- =====================================================================
--  BASIC 2 BASIC - Base data
--  Vocabularies shared by all dialects: type classes, categories,
--  operator classes, table kinds (the tables that always exist), action
--  groups and actions.
--  Loaded by build_database.py right after schema.sql.
--  Action ids 1-9 and group ids 1-3 are also used by test_data.sql:
--  do not change them.
-- =====================================================================

PRAGMA foreign_keys = ON;
BEGIN;

INSERT INTO type_class (id, code, description) VALUES
 (1,'NUMERIC','Any numeric type'),
 (2,'INTEGER','Integers only'),
 (3,'REAL','Floating point'),
 (4,'STRING','Strings'),
 (5,'ANY','Any type'),
 (6,'BOOLEAN','Native boolean: TRUE or FALSE (few dialects; most use numbers, see the features TRUE_VALUE, FALSE_VALUE, TRUTH_TEST)');

INSERT INTO standard_type (id, code, name, family, bits, mantissa_bits, description) VALUES
 (1,'BOOLEAN','Boolean','NUMERIC',NULL,NULL,'Truth value; almost always emulated by INTEGER (0 = false, 1 or -1 = true: features TRUE_VALUE, FALSE_VALUE).'),
 (2,'CHAR','Character','NUMERIC',8,NULL,'8-bit value; almost always emulated by INTEGER.'),
 (3,'INTEGER','Integer','NUMERIC',16,NULL,'16-bit integer: in every BASIC dialect.'),
 (4,'LONG','Long integer','NUMERIC',32,NULL,'32-bit integer: the more advanced dialects.'),
 (5,'LONGLONG','64-bit integer','NUMERIC',64,NULL,'64-bit integer: no 8-bit dialect known.'),
 (6,'SINGLE','Single precision','NUMERIC',32,23,'Floating point with a 23-bit mantissa; formats of 40 bit (Applesoft, Commodore, Spectrum) are equivalent.'),
 (7,'DOUBLE','Double precision','NUMERIC',64,52,'Floating point with a 52-bit mantissa: the more advanced dialects.'),
 (8,'STRING_FIXED','String of fixed length','STRING',NULL,NULL,'Declared with DIM (its length is part of the declaration).'),
 (9,'STRING_DYNAMIC','String of dynamic length','STRING',NULL,NULL,'No declaration: the length changes with the value.');

-- No SYSTEM_VARIABLE category either (removed 2026-12-13: BASIC has no named system variables; the Sinclair ones are memory cells).
-- No COMMAND category (removed 2026-11-27): commands are statements with entry.usage_mode = DIRECT.
INSERT INTO category (id, code, name) VALUES
 (1,'STATEMENT','Statement'),
 (3,'FUNCTION','Function'),
 (4,'OPERATOR','Operator'),
 (6,'RESERVED_VARIABLE','Reserved variable');

INSERT INTO operator_class (id, code, name, position, description) VALUES
 (10,'FUNCTION_CALL','Function call',1,'Call of an intrinsic function (SIN, ASC...) or of a function defined by the user (FN...): not an operator, but it has a precedence in the table'),
 (8,'GROUPING','Grouping',2,'Parentheses'),
 (9,'UNARY_ARITHMETIC','Unary arithmetic',3,'Change of sign and unary plus'),
 (1,'ARITHMETIC','Arithmetic',4,'+, -, *, /, power, MOD, integer division'),
 (7,'STRING','String',5,'Concatenation (+ or &) and slicing (, or TO)'),
 (4,'LOGICAL','Logical',6,'AND, OR, XOR, NOT, IMP, EQV when they work on boolean expressions'),
 (2,'BITWISE','Bitwise',7,'AND, OR, NOT and similar when they work on single bits'),
 (3,'CONDITIONAL','Conditional',8,'With TRUE = -1 and FALSE = 0: TRUE AND e = e, FALSE AND e = FALSE, TRUE OR e = TRUE, FALSE OR e = e, NOT TRUE = FALSE, NOT FALSE = TRUE; in general NOT e = -e-1'),
 (6,'RELATIONAL','Relational',9,'Comparisons: =, <, >, <=, >=, <>, #'),
 (5,'INDIRECTION','Indirection',10,'Access to memory through an address (? ! $ in BBC BASIC): byte, word, string');

-- The tables that always exist (see table_status), in display order.
INSERT INTO table_kind (id, code, name, scope, position, description) VALUES
 (3,'GLYPHS','Glyphs','MACHINE',1,'Bitmaps of the character sets (tables charset, glyph)'),
 (4,'CHARACTER_CODES','Character codes','DIALECT',2,'ASCII, PETSCII, ATASCII, ...: what each code means (table character_code)'),
 (5,'SCREEN_CODES','Screen codes','MACHINE',3,'Values in video memory and the glyph they show (table screen_code)'),
 (6,'KEYBOARD_CODES','Keyboard codes','DIALECT',4,'Codes given by the keys, keywords entered by the keys (table key_code)'),
 (2,'ERRORS','Error messages','DIALECT',5,'Table error'),
 (7,'OPERATOR_PRECEDENCE','Operator precedence','DIALECT',6,'From syntax_form.precedence and associativity (view v_operator_precedence)'),
 (8,'VARIABLE_LAYOUT','Variables in memory','DIALECT',7,'Fields of each variable type (table variable_layout_field)'),
 (9,'PROGRAM_LAYOUT','Program in memory','DIALECT',8,'Fields of a program line (table program_layout_field)'),
 (1,'COLORS','Color codes and attributes','MACHINE',9,'Tables color and attribute'),
 (10,'MUSICAL_NOTES','Musical notes','DIALECT',10,'Value of each note in the sound statements (table musical_note)'),
 (11,'FIRMWARE_COMMANDS','Firmware commands','MACHINE',11,'Commands of the monitor or loader of the machine (tables firmware, firmware_command)'),
 (12,'CONTROL_STRUCTURES','Structures in memory','DIALECT',12,'How the state of FOR, GOSUB and the other control structures is kept (tables control_structure, control_structure_field)'),
 (14,'EDITING','Editing','DIALECT',14,'Line entry and line editing, one pair of tables per configuration of the editor (tables editor_config, editor_row)'),
 (13,'DEVICE_CODES','Device codes','DIALECT',13,'Names or codes with which the dialect addresses the devices: printer, tape, disk, joystick... (table device_code)');

-- Closed list of the editing operations (standard names). context: ENTRY = table "Line entry", EDIT = table "Line editing".
INSERT INTO editor_operation (id, code, name, context, position, description) VALUES
 (1,'DELETE_CHAR','Delete the character','BOTH',1,'Erase the character before the cursor (or under it)'),
 (2,'CANCEL_LINE','Cancel the line','BOTH',2,'Throw away the line being typed or edited'),
 (3,'END_LINE','End the line','BOTH',3,'Accept the line and store it or execute it'),
 (4,'AUTO_NUMBER','Automatic line numbers','ENTRY',4,'Command or mechanism that supplies the next line number (an entry aid, not an editor)'),
 (5,'MOVE_CURSOR','Move the cursor','EDIT',5,'Left, right, up, down, start or end of the line'),
 (6,'INSERT','Insert','EDIT',6,'Insert characters at the cursor'),
 (7,'REPLACE_CHAR','Replace the character','EDIT',7,'Overwrite the character at the cursor'),
 (8,'RECALL_LINE','Recall a line','EDIT',8,'Bring an existing line (or the last line typed) back for editing'),
 (9,'CHOOSE_LINE','Choose the line','EDIT',9,'Select which line to edit (by number, by cursor position, by scrolling)'),
 (10,'PUT_BACK','Put the line back','EDIT',10,'Store the edited line in the program'),
 (11,'DELETE_LINE','Delete a line','EDIT',11,'Remove a whole line of the program'),
 (12,'COPY','Copy','EDIT',12,'Copy text'),
 (13,'PASTE','Paste','EDIT',13,'Paste copied text'),
 (14,'FIND','Find','EDIT',14,'Search a string in the program'),
 (15,'REPLACE_TEXT','Replace','EDIT',15,'Search and replace a string'),
 (16,'UNDO','Undo','EDIT',16,'Undo the last change'),
 (17,'CLEAR_SCREEN','Clear the screen','EDIT',17,'Clear the screen and put the cursor at the top left');

-- The Unicode release the glyphs were checked against (content by the chat Unicode).
INSERT INTO unicode_release (version, released, checked_on) VALUES ('18.0.0', NULL, '2026-12-20');

-- Closed list of the intrinsic attributes of a code (table code_attribute).
INSERT INTO attribute_kind (id, code, name, value_type, description) VALUES
 (1,'INVERSE','Inverse video','BOOLEAN','Foreground and background exchanged'),
 (2,'FLASH','Flashing','BOOLEAN','The glyph blinks'),
 (3,'BRIGHT','Bright','BOOLEAN','Higher luminosity'),
 (4,'COLOR','Colour','COLOR','A fixed colour of the glyph (foreground)'),
 (5,'BACKGROUND_COLOR','Background colour','COLOR','A fixed colour of the background of the cell'),
 (6,'PALETTE','Palette','PALETTE','A particular palette of colours'),
 (7,'UNDERLINE','Underline','BOOLEAN','The glyph is underlined'),
 (8,'CONCEAL','Conceal','BOOLEAN','The glyph is hidden'),
 (9,'DOUBLE_HEIGHT','Double height','BOOLEAN','The glyph is twice as tall'),
 (10,'DOUBLE_WIDTH','Double width','BOOLEAN','The glyph is twice as wide');

-- Optional tables (no rows is not a gap): colors, musical notes, device codes.
UPDATE table_kind SET is_optional = 1 WHERE code IN ('COLORS','MUSICAL_NOTES','DEVICE_CODES');

INSERT INTO action_group (id, code, name) VALUES
 (1,'GRAPHICS','Graphics'),
 (2,'IO','Input/output'),
 (3,'MATH','Mathematics'),
 (4,'FLOW','Flow control'),
 (5,'PROGRAM','Program management'),
 (6,'VARIABLES','Variables and arrays'),
 (7,'SCREEN','Screen'),
 (8,'MEMORY','Memory and machine code'),
 (9,'STORAGE','Storage and devices'),
 (10,'RANDOM','Random numbers'),
 (11,'STRING','Strings'),
 (12,'LOGIC','Logical operators'),
 (13,'COMPARE','Comparisons'),
 (14,'MATRIX','Matrices'),
 (15,'FUNCTIONS','User functions'),
 (16,'SESSION','Session'),
 (17,'SYSTEM','System'),
 (18,'TIME','Time and timers'),
 (19,'SOUND','Sound');

INSERT INTO action (id, code, name, group_id, description) VALUES
 (1,'PLOT_LINE','Draw a line',1,NULL),
 (2,'PLOT_ARC','Draw an arc',1,NULL),
 (3,'PLOT_RECT','Draw an empty rectangle',1,NULL),
 (4,'PLOT_BOX','Draw a filled rectangle',1,NULL),
 (5,'PLOT_CIRCLE','Draw a circle',1,NULL),
 (6,'PLOT_ELLIPSE','Draw an ellipse',1,NULL),
 (7,'DOS_DIRECTORY','Show the directory',9,'Disk operating system command.'),
 (8,'IO_INPUT','Read values from the keyboard',2,NULL),
 (9,'MATH_SIN','Sine',3,NULL),
 -- input/output
 (20,'IO_PRINT','Write to the screen',2,NULL),
 (21,'IO_KEY','Read a key without waiting',2,'Gives the character of the key pressed, or nothing'),
 (22,'IO_FORMAT','Format of the displayed numbers',2,'Number of significant digits or decimal places'),
 (24,'IO_POSITION','Output from a given position',2,'Position of the next item on the display'),
 -- flow control
 (30,'FLOW_GOTO','Jump to a line',4,NULL),
 (31,'FLOW_GOSUB','Subroutine call',4,NULL),
 (32,'FLOW_RETURN','Return from subroutine',4,NULL),
 (33,'FLOW_IF','Conditional execution',4,NULL),
 (34,'FLOW_FOR','Start of a counted loop',4,'With start value, end value and step'),
 (35,'FLOW_NEXT','End of a counted loop',4,NULL),
 (36,'FLOW_STOP','Stop the program',4,NULL),
 (37,'FLOW_CONTINUE','Resume after a stop',4,NULL),
 (38,'FLOW_END','End the program',4,NULL),
 -- program
 (40,'PROG_LIST','List the program',5,NULL),
 (41,'PROG_RUN','Run the program',5,NULL),
 (42,'PROG_NEW','Erase the program',5,NULL),
 (43,'PROG_REM','Comment',5,NULL),
 -- variables
 (50,'VAR_LET','Assignment',6,NULL),
 (51,'VAR_CLEAR','Clear all variables',6,NULL),
 (52,'VAR_DIM','Declare an array',6,'With one or more dimensions, of any type'),
 (53,'VAR_RESERVE','Reserve memory for variables',6,'Turns program memory into variable memory'),
 -- screen
 (60,'SCREEN_CLS','Clear the screen',7,NULL),
 -- memory
 (70,'MEM_POKE','Write a byte to memory',8,NULL),
 (71,'MEM_PEEK','Read a byte from memory',8,NULL),
 (72,'MEM_CALL','Call a machine code routine',8,NULL),
 -- tape
 -- random numbers
 (90,'RND_SEED','Seed the random numbers',10,NULL),
 (91,'RND_VALUE','Random number',10,NULL),
 -- mathematics
 (100,'MATH_ABS','Absolute value',3,NULL),
 (101,'OP_POWER','Raise to a power',3,NULL),
 (102,'OP_NEG','Change of sign',3,NULL),
 (103,'OP_MUL','Multiplication',3,NULL),
 (104,'OP_DIV','Division',3,NULL),
 (105,'OP_ADD','Addition',3,NULL),
 (106,'OP_SUB','Subtraction',3,NULL),
 (107,'MATH_ANGLE_UNIT','Choose the angle unit',3,'Degrees, radians or gradians'),
 -- strings
 (110,'STR_CHR','Character from its code',11,NULL),
 (111,'STR_CODE','Code of a character',11,NULL),
 (112,'STR_FROM_NUM','Number converted to a string',11,NULL),
 (113,'STR_SUBSTRING','Part of a string',11,'Extracts any substring'),
 (114,'STR_LEN','Length of a string',11,NULL),
 (115,'STR_TO_NUM','String converted to a number',11,NULL),
 (116,'STR_CONCAT','Join two strings',11,NULL),
 -- logic and comparisons
 (120,'OP_NOT','Logical negation',12,NULL),
 (121,'OP_AND','Logical conjunction',12,NULL),
 (122,'OP_OR','Logical disjunction',12,NULL),
 (130,'OP_EQ','Equal (numbers)',13,'Comparison of two numbers; strings are OP_STR_EQ'),
 (131,'OP_GT','Greater than (numbers)',13,NULL),
 (132,'OP_LT','Less than (numbers)',13,NULL),
 (133,'OP_NE','Not equal (numbers)',13,NULL),
 (134,'OP_GE','Greater than or equal (numbers)',13,NULL),
 (135,'OP_LE','Less than or equal (numbers)',13,NULL),
 (136,'OP_STR_EQ','Equal (strings)',13,'Comparison of two strings: dialects whose relations take only numbers have no equivalent'),
 (137,'OP_STR_GT','Greater than (strings)',13,NULL),
 (138,'OP_STR_LT','Less than (strings)',13,NULL),
 (139,'OP_STR_NE','Not equal (strings)',13,NULL),
 -- more mathematics
 (140,'MATH_COS','Cosine',3,NULL),
 (141,'MATH_TAN','Tangent',3,NULL),
 (142,'MATH_ASN','Arc sine',3,NULL),
 (143,'MATH_ACS','Arc cosine',3,NULL),
 (144,'MATH_ATN','Arc tangent',3,NULL),
 (145,'MATH_SQR','Square root',3,NULL),
 (146,'MATH_EXP','Exponential',3,'e raised to a power'),
 (147,'MATH_LN','Natural logarithm',3,NULL),
 (148,'MATH_LOG','Common logarithm',3,NULL),
 (149,'MATH_INT','Integer part',3,'Largest integer not greater than the value'),
 (150,'MATH_FRAC','Fractional part',3,NULL),
 (151,'MATH_SGN','Sign',3,NULL),
 (152,'MATH_ROUND','Round to a given digit',3,NULL),
 (153,'MATH_PI','The constant pi',3,NULL),
 -- data in the program, user functions, more flow control (Dartmouth BASIC)
 (160,'DATA_READ','Read values from the data list',6,'Takes the next values of the DATA statements'),
 (161,'DATA_DEFINE','Data list in the program',6,'Values written in the program for READ'),
 (162,'DATA_RESTORE','Restart the data list',6,'The next READ takes the first value again'),
 (163,'FN_DEFINE','Define a function',15,NULL),
 (164,'FN_CALL','Call a user function',15,NULL),
 (165,'FN_END','End of a multi-line function',15,NULL),
 (166,'FLOW_ON_GOTO','Computed jump',4,'Jump to the n-th line of a list'),
 (167,'MATH_COT','Cotangent',3,NULL),
 (168,'STR_TO_CODES','String converted to character codes',11,'All the characters at once, e.g. into an array'),
 (169,'STR_FROM_CODES','String built from character codes',11,'All the characters at once, e.g. from an array'),
 -- program, disk and session
 (170,'PROG_BREAK','Interrupt the running program',5,NULL),
 (173,'SESSION_START','Start a session',16,'Sign on to a time-sharing system'),
 (174,'SESSION_END','End a session',16,NULL),
 (175,'PROG_LENGTH','Size of the program',5,NULL),
 (176,'SYSTEM_SELECT','Choose the language system',16,'e.g. BASIC or ALGOL on a time-sharing system'),
 (177,'IO_NEW_PAGE','Start a new page',2,'On a printer'),
 -- matrices
 (180,'MAT_READ','Read a matrix from the data list',14,NULL),
 (181,'MAT_PRINT','Print a matrix',14,NULL),
 (182,'MAT_INPUT','Read a matrix from the keyboard',14,NULL),
 (183,'MAT_ADD','Matrix addition',14,NULL),
 (184,'MAT_SUB','Matrix subtraction',14,NULL),
 (185,'MAT_MUL','Matrix multiplication',14,NULL),
 (186,'MAT_SCALAR','Multiply a matrix by a number',14,NULL),
 (187,'MAT_ZERO','Zero matrix',14,NULL),
 (188,'MAT_ONES','Matrix of ones',14,NULL),
 (189,'MAT_IDENTITY','Identity matrix',14,NULL),
 (190,'MAT_TRANSPOSE','Transpose of a matrix',14,NULL),
 (191,'MAT_INVERSE','Inverse of a matrix',14,NULL),
 (192,'MAT_COPY','Copy a matrix',14,NULL),
 (193,'MAT_DET','Determinant of a matrix',14,NULL),
 (194,'MAT_INPUT_COUNT','Number of values read by a matrix input',14,NULL),
 -- more comparisons and grouping
 (195,'OP_STR_GE','Greater than or equal (strings)',13,NULL),
 (196,'OP_STR_LE','Less than or equal (strings)',13,NULL),
 (197,'OP_GROUP','Evaluate first (parentheses)',3,'The expression in parentheses is computed before what surrounds it'),
 (198,'STR_ASSIGN_FROM','Replace a string from a position',11,'A$(m) = expression: the characters from position m on are replaced (Apple I BASIC); extracting a substring is STR_SUBSTRING'),
 -- Apple I BASIC
 (199,'PROG_DELETE','Erase program lines',5,'DEL n,m: erases the lines from n to m'),
 (200,'PROG_AUTO','Automatic line numbering',5,'AUTO n,m: the interpreter supplies the line numbers'),
 (201,'MEM_SET_HIMEM','Set the high memory limit',8,NULL),
 (202,'MEM_SET_LOMEM','Set the low memory limit',8,NULL),
 (203,'OP_MOD','Remainder of a division',3,NULL),
 (204,'OP_POS','Unary plus',3,NULL),
 (205,'IO_PORT_OUT','Write a byte to an I/O port',2,'OUT p,v'),
 (206,'IO_PORT_IN','Read a byte from an I/O port',2,'INP(p)'),
 (207,'IO_PORT_WAIT','Wait for bits on an I/O port',2,'WAIT p,m[,x]: the program waits until the port value, XORed with x and ANDed with m, is not zero'),
 (208,'IO_PADDING','Characters sent after each new line',2,'NULL n: n NUL characters are sent after each line, for slow terminals'),
 (209,'MEM_FREE','Free memory',8,'FRE(x): with a numeric argument the free memory, with a string argument the free string space'),
 (210,'SYS_NO_EFFECT','Token accepted with no effect, or rejected',17,'For tokens that exist in the interpreter but do nothing or are refused (undocumented or unimplemented): it gives the form an action without making it equivalent to anything. Never an equivalence: v_equivalence, v_uncovered_action and their procedure/firmware versions leave it out.'),
 (211,'MEM_GET_HIMEM','Read the high memory limit',8,'Function that gives the current upper limit of the memory used by BASIC (counterpart of MEM_SET_HIMEM)'),
 (212,'MEM_GET_LOMEM','Read the low memory limit',8,'Function that gives the current lower limit of the memory used by BASIC  (counterpart of MEM_SET_LOMEM)'),
 -- COMX BASIC V1.00
 (123,'OP_XOR','Exclusive disjunction',12,'Exclusive OR of two values'),
 (213,'VAR_TYPE_DECLARE','Declare the numeric type of variables',6,'Sets which variable names are integer or floating point (DEFINT and similar)'),
 (214,'PROG_EDIT','Edit a program line',5,'Brings an existing line back for correction'),
 (215,'PROG_RENUMBER','Renumber the program',5,'Renumbers the lines and the references to them'),
 (216,'PROG_TRACE','Trace the execution',5,'Shows each line number as it is executed'),
 (217,'MEM_PROGRAM_END','Address of the end of the program',8,'First free address after the program'),
 (218,'MEM_DATA_END','Address of the end of the data',8,'End of the variables and strings area'),
 (219,'TIME_WAIT','Wait for a given time',18,'Pauses the program for a number of time units'),
 (220,'TIME_SET_TIMER','Set an alarm timer',18,'Starts a countdown'),
 (221,'TIME_ON_TIMEOUT','Subroutine called when the timer ends',18,'Line called when the countdown ends'),
 (222,'SOUND_NOTE','Play a musical note',19,'Note by number, octave and amplitude'),
 (223,'SOUND_TONE','Play a tone',19,'Tone by frequency step, octave and amplitude'),
 (224,'SOUND_NOISE','Play noise',19,'Noise with a range and an amplitude'),
 (225,'SOUND_VOLUME','Set the volume',19,'Volume of the sound statements that follow'),
 (226,'SCREEN_COLOR','Choose the color of the characters',7,'Color used for what is printed afterwards'),
 (227,'SCREEN_BACKGROUND','Choose the background color',7,'Selects the screen background'),
 (228,'SCREEN_COLOR_MODE','Choose the color mode',7,'Whole-screen color effect (e.g. one hue with luminance steps)'),
 (229,'SCREEN_DEFINE_CHAR','Redefine a character',7,'Replaces the dot pattern of a character'),
 -- COMX DOS (moved here from comx35_dos.py: generic, not only COMX)
 (230,'FILE_CREATE','Create a text file',9,'Creates a new text file on the disk and opens it.'),
 (231,'FILE_OPEN','Open a text file',9,'Opens an existing text file under a work number.'),
 (232,'FILE_CLOSE','Close a text file',9,'Closes a text file and writes out its buffer.'),
 (233,'FILE_WRITE','Write arrays to a text file',9,'Writes the elements of arrays to a text file.'),
 (234,'FILE_READ','Read arrays from a text file',9,'Reads the elements of arrays from a text file.'),
 (235,'FILE_APPEND','Append to a text file',9,'Opens an existing text file with the pointers at its end.'),
 (236,'FILE_SET_READ_POINTER','Set the read pointer',9,'Sets the read pointer of a random-access text file.'),
 (237,'FILE_SET_WRITE_POINTER','Set the write pointer',9,'Sets the write pointer of a random-access text file.'),
 (238,'FILE_GET_READ_POINTER','Get the read pointer',9,'Puts the read pointer in a variable.'),
 (239,'FILE_GET_WRITE_POINTER','Get the write pointer',9,'Puts the write pointer in a variable.'),
 -- COMX expansion box (CARD command)
 (242,'SYS_CARD_SELECT','Select an expansion card slot',17,'Makes the card in a given slot (1-4) the current one: printer, RAM, 80-column or disk interface; an empty slot is an error'),
 (243,'MEM_BANK_SELECT','Select a memory bank',8,'Chooses one of the banks of a bank-switched RAM card'),
 (244,'SCREEN_80COL_QUIT','Give up the 80-column display',7,'Goes back to the standard (40-column) display'),
 (245,'MEM_MOVE','Move a block of memory',8,'Copies a block given its origin, its destination and its length'),
 (246,'MEM_COMPARE','Compare two blocks of memory',8,'Compares two blocks given their addresses and length; the result says whether they match'),
 -- COMX F&M BASIC
 (247,'SCREEN_READ_CHAR','Read the character shown at a screen position',7,'Function that gives the code of the character displayed at given coordinates'),
 (248,'DATA_NEXT_TYPE','Type of the next DATA item',6,'Function that tells whether the next value of the data list is a number, a string or if the list is finished'),
 (249,'STR_SORT','Sort string arrays',11,'Sorts an array of strings in alphabetical order, optionally rearranging other arrays in the same way'),
 (250,'SYS_QUIT_BASIC','Leave this BASIC',17,'Leaves the interpreter and goes back to another one or to the monitor of the machine'),
 (251,'IO_JOYSTICK','Read a joystick',2,'Function that gives the state of a joystick (direction and fire button)'),
 (252,'SYS_MONITOR','Enter the machine-code monitor',17,'Calls the monitor program of the machine'),
 (253,'SCREEN_CASE_MODE','Choose how upper and lower case are used',7,'Selects whether letters are typed and shown in upper or lower case, and which of the two is obtained with the shift key'),
 (254,'IO_FUNCTION_KEYS_ON','Switch the function keys on',2,'Activates the keys that type a whole word each'),
 (255,'IO_FUNCTION_KEYS_OFF','Switch the function keys off',2,'Deactivates the keys that type a whole word each: they give their normal characters again');

-- Storage and devices (2026-12-12): TAPE_/DISK_/LINK_ x PROG/DATA/MEMORY x SAVE/LOAD/VERIFY (27), DOS_*, HW_*.
INSERT INTO action (id, code, name, group_id, description) VALUES
 (257,'TAPE_PROG_SAVE','Save the program on tape',9,'Save the program to a sequential-access device (cassette, punched tape). Family PROG_SAVE.'),
 (258,'TAPE_PROG_LOAD','Load the program from tape',9,'Load the program from a sequential-access device (cassette, punched tape). Family PROG_LOAD.'),
 (259,'TAPE_PROG_VERIFY','Verify the program on tape',9,'Verify the program from a sequential-access device (cassette, punched tape). Family PROG_VERIFY.'),
 (260,'TAPE_DATA_SAVE','Save the variables on tape',9,'Save the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) to a sequential-access device (cassette, punched tape). Family DATA_SAVE.'),
 (261,'TAPE_DATA_LOAD','Load the variables from tape',9,'Load the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a sequential-access device (cassette, punched tape). Family DATA_LOAD.'),
 (262,'TAPE_DATA_VERIFY','Verify the variables on tape',9,'Verify the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a sequential-access device (cassette, punched tape). Family DATA_VERIFY.'),
 (263,'TAPE_MEMORY_SAVE','Save the memory on tape',9,'Save a range of memory to a sequential-access device (cassette, punched tape). Family MEMORY_SAVE.'),
 (264,'TAPE_MEMORY_LOAD','Load the memory from tape',9,'Load a range of memory from a sequential-access device (cassette, punched tape). Family MEMORY_LOAD.'),
 (265,'TAPE_MEMORY_VERIFY','Verify the memory on tape',9,'Verify a range of memory from a sequential-access device (cassette, punched tape). Family MEMORY_VERIFY.'),
 (266,'DISK_PROG_SAVE','Save the program on disk',9,'Save the program to a random-access device (floppy, microdrive, hard disk). Family PROG_SAVE.'),
 (267,'DISK_PROG_LOAD','Load the program from disk',9,'Load the program from a random-access device (floppy, microdrive, hard disk). Family PROG_LOAD.'),
 (268,'DISK_PROG_VERIFY','Verify the program on disk',9,'Verify the program from a random-access device (floppy, microdrive, hard disk). Family PROG_VERIFY.'),
 (269,'DISK_DATA_SAVE','Save the variables on disk',9,'Save the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) to a random-access device (floppy, microdrive, hard disk). Family DATA_SAVE.'),
 (270,'DISK_DATA_LOAD','Load the variables from disk',9,'Load the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a random-access device (floppy, microdrive, hard disk). Family DATA_LOAD.'),
 (271,'DISK_DATA_VERIFY','Verify the variables on disk',9,'Verify the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a random-access device (floppy, microdrive, hard disk). Family DATA_VERIFY.'),
 (272,'DISK_MEMORY_SAVE','Save the memory on disk',9,'Save a range of memory to a random-access device (floppy, microdrive, hard disk). Family MEMORY_SAVE.'),
 (273,'DISK_MEMORY_LOAD','Load the memory from disk',9,'Load a range of memory from a random-access device (floppy, microdrive, hard disk). Family MEMORY_LOAD.'),
 (274,'DISK_MEMORY_VERIFY','Verify the memory on disk',9,'Verify a range of memory from a random-access device (floppy, microdrive, hard disk). Family MEMORY_VERIFY.'),
 (275,'LINK_PROG_SAVE','Save the program on link',9,'Save the program to a device that is neither (network, modem, PC link). Family PROG_SAVE.'),
 (276,'LINK_PROG_LOAD','Load the program from link',9,'Load the program from a device that is neither (network, modem, PC link). Family PROG_LOAD.'),
 (277,'LINK_PROG_VERIFY','Verify the program on link',9,'Verify the program from a device that is neither (network, modem, PC link). Family PROG_VERIFY.'),
 (278,'LINK_DATA_SAVE','Save the variables on link',9,'Save the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) to a device that is neither (network, modem, PC link). Family DATA_SAVE.'),
 (279,'LINK_DATA_LOAD','Load the variables from link',9,'Load the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a device that is neither (network, modem, PC link). Family DATA_LOAD.'),
 (280,'LINK_DATA_VERIFY','Verify the variables on link',9,'Verify the variables area, unstructured (like SAVE ... DATA of the ZX Spectrum, not file access) from a device that is neither (network, modem, PC link). Family DATA_VERIFY.'),
 (281,'LINK_MEMORY_SAVE','Save the memory on link',9,'Save a range of memory to a device that is neither (network, modem, PC link). Family MEMORY_SAVE.'),
 (282,'LINK_MEMORY_LOAD','Load the memory from link',9,'Load a range of memory from a device that is neither (network, modem, PC link). Family MEMORY_LOAD.'),
 (283,'LINK_MEMORY_VERIFY','Verify the memory on link',9,'Verify a range of memory from a device that is neither (network, modem, PC link). Family MEMORY_VERIFY.'),
 (284,'DOS_DELETE','Delete a file',9,'Disk operating system command.'),
 (286,'DOS_RESET','Reset the disk system',9,'Disk operating system command.'),
 (287,'DOS_RENAME','Rename a file',9,'Disk operating system command.'),
 (288,'HW_PRINTER_ON','Switch the printer on',9,'Switches the printer on, so that the output goes to it; variants (line feed, TV display, special characters) in the notes of the form.'),
 (289,'HW_PRINTER_OFF','Switch the printer off',9,'Switches the printer off; variants (with or without line feed) in the notes of the form.'),
 (290,'HW_PRINTER_MODE','Set the mode of the printer',9,'Selects a mode of the printer (text, special characters, TV display).'),
 (291,'HW_PRINTER_TEST','Test the printer',9,'Runs the self-test of the printer.'),
 (292,'HW_JOYSTICK_ENABLE','Switch the joysticks on',9,'Activates the joystick interface so that the joystick functions can be read');
INSERT INTO action (id, code, name, group_id, description) VALUES
 (293,'PRINTER_PRINT','Print text on the printer',9,'Writes values to the printer (LPRINT, PRINT# to the printer), as IO_PRINT does on the screen.'),
 (294,'PRINTER_LIST','List the program on the printer',9,'Prints the listing of the program (LLIST, LIST# to the printer).'),
 (295,'PRINTER_DUMP','Dump memory on the printer',9,'Prints the contents of a range of memory.'),
 (296,'PRINTER_COPY_SCREEN','Copy the screen to the printer',9,'Hardcopy of the screen on paper (COPY).');
-- Actions requested by the COMX-35 chat for the Superboard 2.0 (2026-12-12).
INSERT INTO action (id, code, name, group_id, description) VALUES
 (297,'DOS_CHDIR','Change the current directory',9,'Disk or PC file system.'),
 (298,'DOS_MKDIR','Create a directory',9,NULL),
 (299,'DOS_RMDIR','Remove a directory',9,NULL),
 (300,'DOS_PROTECT','Protect files against writing and deletion',9,NULL),
 (301,'DOS_UNPROTECT','Remove the protection of files',9,NULL),
 (302,'DOS_FORMAT','Format a disk',9,NULL),
 (303,'DOS_LABEL','Set the name of a disk',9,NULL),
 (304,'DOS_COPY_FILE','Copy a file',9,NULL),
 (305,'DOS_COPY_DISK','Copy a whole disk',9,NULL),
 (306,'DOS_COMPARE_FILES','Compare two files',9,NULL),
 (307,'PROG_RECALL','Restore the program erased by NEW or by a reset',5,NULL),
 (308,'PLOT_POINT','Plot a point',1,NULL),
 (309,'MEM_DUMP','Show a dump of memory on the screen',8,NULL),
 (310,'NVRAM_PUT','Store a value under a key in the non-volatile RAM',9,'Keyed storage in the non-volatile RAM of a card.'),
 (311,'NVRAM_GET','Read a value from the non-volatile RAM',9,NULL),
 (312,'NVRAM_DELETE','Delete a key from the non-volatile RAM',9,NULL),
 (313,'NVRAM_CLEAR','Clear the non-volatile RAM',9,NULL),
 (314,'NVRAM_LIST','List the contents of the non-volatile RAM',9,NULL),
 (315,'NVRAM_SET_START','Choose what the non-volatile RAM starts at power-on',9,NULL),
 (316,'NVRAM_BACKUP','Save the non-volatile RAM to a file',9,NULL),
 (317,'NVRAM_RESTORE','Restore the non-volatile RAM from a file',9,NULL),
 (318,'NET_URL_GET','Fetch the contents of a URL',9,NULL),
 (319,'NET_URL_SHOW','Show a URL',9,NULL),
 (320,'NET_BROWSER','Open the browser',9,NULL),
 (321,'NET_EMAIL','Send or read e-mail',9,NULL),
 (322,'NET_ONLINE','Set or read the online state',9,NULL),
 (323,'TIME_CLOCK_SHOW','Show the clock on the screen',18,NULL),
 (324,'TIME_DATE_SET','Set the date',18,NULL),
 (325,'TIME_DATE_GET','Read the date',18,NULL),
 (326,'TIME_TIME_SET','Set the time of day',18,NULL),
 (327,'TIME_TIME_GET','Read the time of day',18,NULL),
 (328,'SYS_HELP','Show the help',17,NULL),
 (329,'SYS_HISTORY','Show or recall the lines typed before',17,NULL),
 (330,'SYS_SETTINGS_SHOW','Show the system settings',17,NULL),
 (331,'SYS_SETTINGS_SET','Change a system setting',17,'Display, start-up message, tune, character set.'),
 (332,'SYS_SETTINGS_RESET','Restore the default system settings',17,NULL),
 (333,'SYS_RUN_PROGRAM','Run a program built into the firmware',17,'A game or a utility held in the ROM.'),
 (334,'SYS_EASTER_EGG','Print a hidden text',17,'A token that only prints a message of the authors.'),
 (335,'IO_Q_SET','Set the Q output line of the processor',2,NULL),
 (336,'IO_Q_GET','Read the Q output line of the processor',2,NULL),
 (337,'IO_EF_READ','Read an EF input flag of the processor',2,NULL),
 (338,'SCREEN_REM_LIGHT','Change the colour of the REM lines',7,NULL),
 (339,'SCREEN_REM_HIDE','Hide the numbers of the REM lines',7,NULL),
 (340,'SCREEN_FLASH_MODE','Choose whether the screen is switched off while the display is changed',7,NULL);
INSERT INTO action (id, code, name, group_id, description) VALUES
 (341,'NET_HIGHSCORE_SYNC','Synchronise the high scores with the server',9,NULL),
 (342,'DOS_IMAGE_WRITE','Write a disk image to a floppy',9,NULL),
 (343,'DOS_IMAGE_READ','Read a floppy into a disk image',9,NULL),
 (344,'DOS_IMAGE_CHECK','Check a disk image',9,NULL),
 (345,'HW_CLOCK_SET_BIT','Set a bit of the register of the clock chip',9,NULL),
 (346,'SYS_VERSION_SHOW','Show the version of the firmware',17,NULL),
 (347,'SYS_FUNCTION_SELECT','Run a function of a card chosen by a number',17,'Selector call: the number says which routine of the card runs.'),
 (348,'SYS_CARD_START','Start the firmware of a card',17,'Initialises the card or starts its handler.'),
 (349,'SCREEN_GRAPHIC_MODE','Choose the graphic screen or go back to text',7,NULL),
 (350,'SCREEN_VIDEO_SWITCH','Switch the TV picture on or off',7,NULL),
 (351,'MEM_BANK_GET','Read the number of the selected memory bank',8,NULL),
 (352,'FLOW_ON_GOSUB','Computed subroutine call',4,'Call the subroutine at the n-th line of a list'),
 (353,'ERR_TRAP','Trap errors',4,'Set a handler that takes control when an error occurs (ON ERROR GOTO, ONERR GOTO)'),
 (354,'SYS_OS_COMMAND','Pass a command to the operating system or an extension',17,'Hand the rest of the line to the operating system or to a ROM extension, which interprets it (BBC *, OSCLI; Amstrad |; MSX CALL _)'),
 (356,'OP_INTDIV','Integer division',3,'Division of two numbers that gives the integer part (\ or DIV)'),
 (357,'OP_IMP','Logical implication',12,'IMP: false only if the first is true and the second false'),
 (358,'OP_EQV','Logical equivalence',12,'EQV: true if both are true or both false'),
 (359,'INDIRECT_BYTE','Byte at an address',8,'Indirection operator ? : the byte at the address'),
 (360,'INDIRECT_WORD','Word at an address',8,'Indirection operator ! : the word (4 bytes in BBC BASIC) at the address'),
 (361,'INDIRECT_STRING','String at an address',8,'Indirection operator $ : the string at the address'),
 (355,'MEM_EDIT','Examine and change memory interactively',8,'Show a memory address and let the user type a new value for it, one address after another (the examine/change routine of a card or monitor, not a full monitor)');
UPDATE action SET family = 'PROG_SAVE' WHERE id = 257;
UPDATE action SET family = 'PROG_LOAD' WHERE id = 258;
UPDATE action SET family = 'PROG_VERIFY' WHERE id = 259;
UPDATE action SET family = 'DATA_SAVE' WHERE id = 260;
UPDATE action SET family = 'DATA_LOAD' WHERE id = 261;
UPDATE action SET family = 'DATA_VERIFY' WHERE id = 262;
UPDATE action SET family = 'MEMORY_SAVE' WHERE id = 263;
UPDATE action SET family = 'MEMORY_LOAD' WHERE id = 264;
UPDATE action SET family = 'MEMORY_VERIFY' WHERE id = 265;
UPDATE action SET family = 'PROG_SAVE' WHERE id = 266;
UPDATE action SET family = 'PROG_LOAD' WHERE id = 267;
UPDATE action SET family = 'PROG_VERIFY' WHERE id = 268;
UPDATE action SET family = 'DATA_SAVE' WHERE id = 269;
UPDATE action SET family = 'DATA_LOAD' WHERE id = 270;
UPDATE action SET family = 'DATA_VERIFY' WHERE id = 271;
UPDATE action SET family = 'MEMORY_SAVE' WHERE id = 272;
UPDATE action SET family = 'MEMORY_LOAD' WHERE id = 273;
UPDATE action SET family = 'MEMORY_VERIFY' WHERE id = 274;
UPDATE action SET family = 'PROG_SAVE' WHERE id = 275;
UPDATE action SET family = 'PROG_LOAD' WHERE id = 276;
UPDATE action SET family = 'PROG_VERIFY' WHERE id = 277;
UPDATE action SET family = 'DATA_SAVE' WHERE id = 278;
UPDATE action SET family = 'DATA_LOAD' WHERE id = 279;
UPDATE action SET family = 'DATA_VERIFY' WHERE id = 280;
UPDATE action SET family = 'MEMORY_SAVE' WHERE id = 281;
UPDATE action SET family = 'MEMORY_LOAD' WHERE id = 282;
UPDATE action SET family = 'MEMORY_VERIFY' WHERE id = 283;

COMMIT;

-- Feature catalogue: the questions every dialect answers (table feature).
INSERT INTO feature_section (id, code, name, position) VALUES
 (1,'PROGRAM','Program lines and statements',1),
 (2,'TRUTH_VALUES','Truth values',2),
 (3,'NUMBERS','Numbers',3),
 (4,'LOOPS','FOR loops',4),
 (5,'KEYBOARD','Keyboard',5),
 (6,'OUTPUT','Screen output',6),
 (7,'ARRAYS','Arrays',7),
 (8,'STRINGS','Strings',8),
 (9,'SUBROUTINES','Subroutines',9),
 (10,'OPERATORS','Operators',10),
 (11,'TYPES','Variable types',11),
 (12,'USER_FUNCTIONS','User functions',12);

INSERT INTO feature_kind (id, code, section_id, position, name, answers, description) VALUES
 (1,'LINE_NUMBERS',1,1,'Range of line numbers','e.g. 1-9999, 0-63999',NULL),
 (2,'MULTIPLE_STATEMENTS',1,2,'Multiple statements per line','No / Yes',NULL),
 (3,'STATEMENT_SEPARATOR',1,3,'Statement separator','None / : / & / ::','Character written between two statements on the same line.'),
 (4,'LET',1,4,'LET keyword','Mandatory / Optional','Whether an assignment must start with LET.'),
 (5,'TRUE_VALUE',2,1,'Value produced by a true comparison','-1 / 1 / TRUE',NULL),
 (6,'FALSE_VALUE',2,2,'Value produced by a false comparison','0 / FALSE',NULL),
 (7,'TRUTH_TEST',2,3,'How a value used as a condition is read','NONZERO / ...','NONZERO: a number is true if it is not 0. Some dialects also read the empty string as false.'),
 (8,'INTEGER_CONVERSION',3,1,'Conversion of non-integer values to integers','Truncate / Floor / Round','What happens to a floating-point value given where an integer is required (the parameter of a statement or an operator that takes an integer). It says nothing about the functions of the dialect that convert numbers, such as INT, FIX, CINT or ROUND; implementations usually use the same rule everywhere.'),
 (9,'FOR_RUNS_ONCE',4,1,'The body of a FOR loop is always executed at least once','Yes / No',NULL),
 (10,'FOR_VARIABLE_CHANGEABLE',4,2,'The loop variable can be changed inside the loop','Yes / No',NULL),
 (11,'MODAL_KEYBOARD',5,1,'Modal keyboard for entering keywords','Key enters the keyword / Typed in full (both can hold)','How a keyword is entered: a single key enters the whole keyword, depending on the current mode (e.g. the K cursor); or the keyword is typed letter by letter. Both ways can be available together: one row per way.'),
 (12,'TAB_ZONE_WIDTH',6,1,'Width of the fixed tabulation zones','e.g. 8 columns, 10 columns','The separator that moves to the next zone is described in the PRINT entry.'),
 (13,'VARIABLE_TAB_STOPS',6,2,'Variable tab stops','No / Yes','Tab stops that can be set and changed (e.g. with control codes), alongside the fixed zones.'),
 (14,'ARRAY_BASE',7,1,'Lowest array subscript','0 / 1 / Configurable','The subscript of the first element of an array. Configurable: a statement chooses it (e.g. OPTION BASE 0 or 1).'),
 (16,'FOR_STEP',4,3,'FOR has a STEP','Yes / No','Whether the increment can be given (and negative). No: it is always +1.'),
 (17,'NEXT_VARIABLE',4,4,'The variable after NEXT','Required / Optional','Whether NEXT must name the loop variable.'),
 (18,'FOR_LIMIT_EVALUATED',4,5,'When the limit (and the step) are evaluated','Once, at FOR / At each NEXT','Once: the value is saved when the loop starts, so changing the variables used in it has no effect.'),
 (19,'FOR_VALUE_AFTER_LOOP',4,6,'Value of the loop variable after the last iteration','e.g. limit + 1',NULL),
 (20,'FOR_NESTING_CHECK',4,7,'NEXT must match the innermost open loop','Yes / No','Yes: a NEXT for an outer loop closes the inner ones or gives an error. No: NEXT looks only at its own variable.'),
 (21,'FOR_REENTRY',4,8,'FOR on a variable that already is a loop variable','Restarts the loop / Opens a nested loop / Error','What happens when a second FOR uses the variable of a loop that is still open.'),
 (22,'GOSUB_NESTING',9,1,'Nested subroutine calls','Yes / No','Whether a subroutine can call another; the depth is in the table Structures in memory.'),
 (23,'GOSUB_RECURSION',9,2,'A subroutine can call itself','Yes / No',NULL),
 (24,'RELATIONAL_COMPOUND',10,1,'How <=, >= and <> are written','One token each / Sequence of the single tokens / None','One token each: the interpreter has a token for each of them (or one character, e.g. a single key). Sequence of the single tokens: the text is the sequence of the tokens of <, > and =, so the order and the spaces between them depend on the parser (see RELATIONAL_REVERSED). None: the dialect has only the single operators.'),
 (26,'DEFAULT_NUMERIC_TYPE',11,1,'Type of a simple numeric variable at start','e.g. Floating point / 16-bit integer','The type a variable has when nothing says otherwise: no suffix in the name and no declaration (DEFINT ...). The data types are in the table Data types.'),
 (27,'TYPE_DECLARATION',11,2,'Declaring the type of the variables','None / By initial letter (DEFxxx) / Other','By initial letter: statements such as DEFINT, DEFSNG, DEFDBL, DEFSTR give a type to the variables whose names start with the given letters (table Type declarations). The suffix of the name, when there is one, always wins.'),
 (28,'MIXED_NUMERIC_MODES',11,3,'Operations between different numeric types','Automatic conversion / Error / Not applicable','What happens when an expression mixes, for example, an integer and a floating point value. Not applicable: the dialect has one numeric type.'),
 (25,'RELATIONAL_REVERSED',10,2,'Reversed forms are accepted (=<, =>, ><)','Yes / No / Not applicable','Whether the compound operators can also be written with the characters in the other order. Say in the notes whether spaces between the characters are accepted. Not applicable: each compound operator is a single token or does not exist.'),
 (15,'STRING_STORAGE',8,1,'How string variables are stored','None / Dynamic / Fixed / Declared','Dynamic: any length, the space follows the value; Fixed: a capacity set by the machine; Declared: the capacity is set with DIM (e.g. DIM A$(20)). The notes give the maximum and the rule for a string without DIM.'),
 (29,'STRING_TERMINATOR',8,2,'String terminator character','Code of the character / None / Not applicable','Character that ends a string variable in memory (answer: its code, e.g. 0). None: the string has a fixed capacity or its length is stored, so no character ends it. Not applicable: the dialect has no string variables. The notes say where the character applies (stored string, input); the closing quote of a literal is not a terminator.'),
 (30,'LINE_MAX_CHARS',1,5,'Maximum length of a program line, in characters','e.g. 72 characters / Not limited','Characters that can be typed in one program line (line number included or not: say it in the notes of the value). The limit of the line as typed, before the keywords are turned into tokens.'),
 (31,'LINE_MAX_TOKENS',1,6,'Maximum length of a program line, in tokens','e.g. 255 tokens / Not limited / Not applicable','Limit of the line after the interpreter has stored it, keywords counted as the dialect stores them (a keyword is one token). Not applicable: the line is stored as typed. Say in the notes of the value whether the line number is counted.'),
 (32,'DIM_REQUIREMENT',7,2,'DIM requirement of arrays','Always / Only above a size / Never','Always: an array must be declared with DIM before use. Only above a size: an array of up to a given size exists without DIM (say the size in the notes). Never: arrays need no declaration.'),
 (33,'MAX_ARRAY_DIMENSIONS',7,3,'Maximum array dimensions','e.g. 1, 2, 255','The largest number of subscripts of an array of the dialect (the maximum of the variable kinds).'),
 (34,'STRINGS_AS_ARRAYS',8,3,'Strings as arrays of characters','No / Yes / Yes, with slicing','Whether a string is also an array of characters (A$="BASIC" has 5 elements; DIM A$(10,5) can be an array of 10x5 characters). To be verified by tests.'),
 (35,'SHARED_NAME_SPACE',11,4,'Scalars, arrays and user functions share the name space','Yes / No','Yes: the same name denotes the same variable (A and A(1) are the same variable). The notes of the variable kind say how far the sharing goes.'),
 (36,'FORMAL_PARAMETER_SCOPE',12,1,'Scope of the formal parameters of a user function','Local / Global','Local: the formal parameter of DEF FN keeps its own value outside the definition. Global: it is the variable of the program with the same name.');

-- Rules that link actions to the tables an entry uses (view v_entry_table_kind).
-- Transcoding -> character codes; variable assignment, creation and deletion
-- (also the FOR loop variable) -> variables in memory; jumps to program lines
-- (also RUN n, LIST n, CONTINUE, RETURN) and saving/loading programs (not
-- generic memory blocks) -> program in memory. Operators are found from their precedence;
-- colors, musical notes and redefined characters from parameter.table_kind_id.
INSERT INTO action_table_kind (action_id, table_kind_id)
SELECT a.id, k.id FROM action a JOIN table_kind k ON
     (a.code IN ('STR_CHR', 'STR_CODE') AND k.code = 'CHARACTER_CODES')
  OR (a.code IN ('VAR_LET', 'IO_INPUT', 'FLOW_FOR', 'FLOW_NEXT', 'VAR_DIM', 'VAR_CLEAR', 'DATA_READ')
      AND k.code = 'VARIABLE_LAYOUT')
  OR (a.code IN ('FLOW_GOTO', 'FLOW_GOSUB', 'FLOW_ON_GOTO', 'FLOW_ON_GOSUB', 'PROG_RUN', 'PROG_LIST', 'FLOW_CONTINUE', 'FLOW_RETURN',
                 'TAPE_PROG_SAVE', 'TAPE_PROG_LOAD', 'DISK_PROG_SAVE', 'DISK_PROG_LOAD', 'LINK_PROG_SAVE', 'LINK_PROG_LOAD') AND k.code = 'PROGRAM_LAYOUT')
  OR (a.code IN ('FLOW_FOR', 'FLOW_NEXT', 'FLOW_GOSUB', 'FLOW_ON_GOSUB', 'FLOW_RETURN', 'FN_DEFINE', 'FN_CALL', 'FN_END')
      AND k.code = 'CONTROL_STRUCTURES')
  OR (a.code IN ('SYS_MONITOR', 'SYS_OS_COMMAND') AND k.code = 'FIRMWARE_COMMANDS')
  OR (a.code = 'ERR_TRAP' AND k.code = 'ERRORS');

-- Hand-curated sets of related actions (at most 10 each; see v_action_collection_problem).
INSERT INTO action_collection (id, code, name) VALUES
 (1,'TRIGONOMETRIC','Trigonometric functions'),
 (2,'TRANSCENDENTAL','Exponential and logarithmic functions'),
 (3,'ROUNDING','Rounding and sign'),
 (4,'GRAPHIC_PRIMITIVES','Graphic primitives');
INSERT INTO action_collection_member (collection_id, action_id, position)
SELECT c.id, a.id, m.p FROM (
          SELECT 'TRIGONOMETRIC' AS c, 'MATH_SIN' AS a, 1 AS p UNION ALL SELECT 'TRIGONOMETRIC','MATH_COS',2
    UNION ALL SELECT 'TRIGONOMETRIC','MATH_TAN',3 UNION ALL SELECT 'TRIGONOMETRIC','MATH_COT',4
    UNION ALL SELECT 'TRIGONOMETRIC','MATH_ASN',5 UNION ALL SELECT 'TRIGONOMETRIC','MATH_ACS',6
    UNION ALL SELECT 'TRIGONOMETRIC','MATH_ATN',7 UNION ALL SELECT 'TRIGONOMETRIC','MATH_ANGLE_UNIT',8
    UNION ALL SELECT 'TRANSCENDENTAL','MATH_EXP',1 UNION ALL SELECT 'TRANSCENDENTAL','MATH_LN',2
    UNION ALL SELECT 'TRANSCENDENTAL','MATH_LOG',3 UNION ALL SELECT 'TRANSCENDENTAL','MATH_SQR',4
    UNION ALL SELECT 'ROUNDING','MATH_INT',1 UNION ALL SELECT 'ROUNDING','MATH_FRAC',2
    UNION ALL SELECT 'ROUNDING','MATH_ROUND',3 UNION ALL SELECT 'ROUNDING','MATH_SGN',4
    UNION ALL SELECT 'ROUNDING','MATH_ABS',5
    UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_POINT',1 UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_LINE',2
    UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_RECT',3 UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_BOX',4
    UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_CIRCLE',5 UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_ELLIPSE',6
    UNION ALL SELECT 'GRAPHIC_PRIMITIVES','PLOT_ARC',7
) m JOIN action_collection c ON c.code = m.c JOIN action a ON a.code = m.a;

-- Closed lists of feature values (feature_kind.value_mode = 'LIST'). Pilot: TRUTH_TEST (user decision 2026-12-27). The other
-- kinds stay FREE until the owners have agreed the list of each one with the user.
UPDATE feature_kind SET value_mode = 'LIST' WHERE code = 'TRUTH_TEST';
INSERT INTO feature_value (feature_kind_id, code, text)
SELECT k.id, v.code, v.text FROM feature_kind k JOIN (
          SELECT 'NONZERO' AS code, 'Any number: true when not 0' AS text
    UNION ALL SELECT 'COMPARISON_ONLY', 'Only a comparison (A=B, A<B ...)'
) v WHERE k.code = 'TRUTH_TEST';

-- Group A (yes/no kinds, user decision 2026-12-27): the same four values for every kind of the group.
UPDATE feature_kind SET value_mode = 'LIST' WHERE code IN ('MULTIPLE_STATEMENTS','FOR_RUNS_ONCE','FOR_VARIABLE_CHANGEABLE',
    'VARIABLE_TAB_STOPS','FOR_STEP','GOSUB_NESTING','GOSUB_RECURSION','RELATIONAL_REVERSED','STRINGS_AS_ARRAYS','SHARED_NAME_SPACE');
INSERT INTO feature_value (feature_kind_id, code, text)
SELECT k.id, v.code, v.text FROM feature_kind k JOIN (
          SELECT 'YES' AS code, 'Yes' AS text
    UNION ALL SELECT 'NO', 'No'
    UNION ALL SELECT 'NOT_STATED', 'Not stated (to verify)'
    UNION ALL SELECT 'NOT_APPLICABLE', 'Not applicable'
) v WHERE k.code IN ('MULTIPLE_STATEMENTS','FOR_RUNS_ONCE','FOR_VARIABLE_CHANGEABLE','VARIABLE_TAB_STOPS','FOR_STEP',
    'GOSUB_NESTING','GOSUB_RECURSION','RELATIONAL_REVERSED','STRINGS_AS_ARRAYS','SHARED_NAME_SPACE');

-- Group C (choices; user decision 2026-12-27): one closed list per kind, plus NOT_STATED. TRUE_VALUE, FALSE_VALUE and
-- STRING_TERMINATOR stay FREE (a number or a keyword). Group B (numbers) stays FREE.
UPDATE feature_kind SET value_mode = 'LIST' WHERE code IN ('LET', 'STATEMENT_SEPARATOR', 'INTEGER_CONVERSION', 'NEXT_VARIABLE', 'FOR_LIMIT_EVALUATED', 'FOR_VALUE_AFTER_LOOP', 'FOR_NESTING_CHECK', 'FOR_REENTRY', 'DIM_REQUIREMENT', 'STRING_STORAGE', 'RELATIONAL_COMPOUND', 'DEFAULT_NUMERIC_TYPE', 'MIXED_NUMERIC_MODES', 'FORMAL_PARAMETER_SCOPE');
-- TYPE_DECLARATION, MODAL_KEYBOARD: several mechanisms can hold together (one feature row per code; NONE and NOT_STATED alone).
UPDATE feature_kind SET value_mode = 'MULTI' WHERE code IN ('TYPE_DECLARATION', 'MODAL_KEYBOARD');
INSERT INTO feature_value (feature_kind_id, code, text)
SELECT k.id, v.code, v.text FROM feature_kind k JOIN (
          SELECT 'LET' AS kind, 'MANDATORY' AS code, 'Mandatory' AS text
    UNION ALL SELECT 'LET' AS kind, 'OPTIONAL' AS code, 'Optional' AS text
    UNION ALL SELECT 'LET' AS kind, 'ABSENT' AS code, 'Absent' AS text
    UNION ALL SELECT 'LET' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'STATEMENT_SEPARATOR' AS kind, 'NONE' AS code, 'None' AS text
    UNION ALL SELECT 'STATEMENT_SEPARATOR' AS kind, 'COLON' AS code, 'Colon (:)' AS text
    UNION ALL SELECT 'STATEMENT_SEPARATOR' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'INTEGER_CONVERSION' AS kind, 'TRUNCATE' AS code, 'Truncation: the decimal part is cut off (towards zero)' AS text
    UNION ALL SELECT 'INTEGER_CONVERSION' AS kind, 'FLOOR' AS code, 'Rounding down: the largest integer not above the value' AS text
    UNION ALL SELECT 'INTEGER_CONVERSION' AS kind, 'ROUND' AS code, 'Rounding to the nearest integer' AS text
    UNION ALL SELECT 'INTEGER_CONVERSION' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'NEXT_VARIABLE' AS kind, 'REQUIRED' AS code, 'Required' AS text
    UNION ALL SELECT 'NEXT_VARIABLE' AS kind, 'OPTIONAL' AS code, 'Optional' AS text
    UNION ALL SELECT 'NEXT_VARIABLE' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'FOR_LIMIT_EVALUATED' AS kind, 'ONCE_AT_FOR' AS code, 'Once, when the loop starts' AS text
    UNION ALL SELECT 'FOR_LIMIT_EVALUATED' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'FOR_VALUE_AFTER_LOOP' AS kind, 'FIRST_PAST_LIMIT' AS code, 'The first value past the limit (limit + step)' AS text
    UNION ALL SELECT 'FOR_VALUE_AFTER_LOOP' AS kind, 'LAST_PASSAGE' AS code, 'The value of the last passage' AS text
    UNION ALL SELECT 'FOR_VALUE_AFTER_LOOP' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'FOR_NESTING_CHECK' AS kind, 'YES' AS code, 'Yes' AS text
    UNION ALL SELECT 'FOR_NESTING_CHECK' AS kind, 'NO' AS code, 'No' AS text
    UNION ALL SELECT 'FOR_NESTING_CHECK' AS kind, 'TOP_FRAME_ONLY' AS code, 'Yes: NEXT checks only the top frame' AS text
    UNION ALL SELECT 'FOR_NESTING_CHECK' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'FOR_REENTRY' AS kind, 'NESTED' AS code, 'Opens a nested loop' AS text
    UNION ALL SELECT 'FOR_REENTRY' AS kind, 'RESTARTS' AS code, 'Restarts the loop' AS text
    UNION ALL SELECT 'FOR_REENTRY' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'MODAL_KEYBOARD' AS kind, 'KEY_ENTERS_KEYWORD' AS code, 'A single key enters the whole keyword' AS text
    UNION ALL SELECT 'MODAL_KEYBOARD' AS kind, 'TYPED_IN_FULL' AS code, 'The keyword is typed letter by letter' AS text
    UNION ALL SELECT 'MODAL_KEYBOARD' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'DIM_REQUIREMENT' AS kind, 'ALWAYS' AS code, 'Always' AS text
    UNION ALL SELECT 'DIM_REQUIREMENT' AS kind, 'NEVER' AS code, 'Never' AS text
    UNION ALL SELECT 'DIM_REQUIREMENT' AS kind, 'ABOVE_SIZE' AS code, 'Only above a size' AS text
    UNION ALL SELECT 'DIM_REQUIREMENT' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'STRING_STORAGE' AS kind, 'DYNAMIC' AS code, 'Dynamic' AS text
    UNION ALL SELECT 'STRING_STORAGE' AS kind, 'FIXED' AS code, 'Fixed' AS text
    UNION ALL SELECT 'STRING_STORAGE' AS kind, 'DECLARED' AS code, 'Declared' AS text
    UNION ALL SELECT 'STRING_STORAGE' AS kind, 'NONE' AS code, 'None (no strings)' AS text
    UNION ALL SELECT 'STRING_STORAGE' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'RELATIONAL_COMPOUND' AS kind, 'ONE_TOKEN' AS code, 'One token each' AS text
    UNION ALL SELECT 'RELATIONAL_COMPOUND' AS kind, 'SEQUENCE' AS code, 'Sequence of the single tokens' AS text
    UNION ALL SELECT 'RELATIONAL_COMPOUND' AS kind, 'NONE' AS code, 'None' AS text
    UNION ALL SELECT 'RELATIONAL_COMPOUND' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'DEFAULT_NUMERIC_TYPE' AS kind, 'INTEGER_16' AS code, '16-bit integer' AS text
    UNION ALL SELECT 'DEFAULT_NUMERIC_TYPE' AS kind, 'FLOATING_POINT' AS code, 'Floating point' AS text
    UNION ALL SELECT 'DEFAULT_NUMERIC_TYPE' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'TYPE_DECLARATION' AS kind, 'NONE' AS code, 'None' AS text
    UNION ALL SELECT 'TYPE_DECLARATION' AS kind, 'BY_INITIAL_LETTER' AS code, 'By initial letter (DEFxxx)' AS text
    UNION ALL SELECT 'TYPE_DECLARATION' AS kind, 'BY_SUFFIX' AS code, 'By suffix character of the name ($ string, % integer ...)' AS text
    UNION ALL SELECT 'TYPE_DECLARATION' AS kind, 'BY_DECLARATION' AS code, 'Explicit declaration of each variable (e.g. DIM A AS INTEGER)' AS text
    UNION ALL SELECT 'TYPE_DECLARATION' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'MIXED_NUMERIC_MODES' AS kind, 'AUTOMATIC' AS code, 'Automatic conversion' AS text
    UNION ALL SELECT 'MIXED_NUMERIC_MODES' AS kind, 'ERROR' AS code, 'Error' AS text
    UNION ALL SELECT 'MIXED_NUMERIC_MODES' AS kind, 'NOT_APPLICABLE' AS code, 'Not applicable' AS text
    UNION ALL SELECT 'MIXED_NUMERIC_MODES' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
    UNION ALL SELECT 'FORMAL_PARAMETER_SCOPE' AS kind, 'LOCAL' AS code, 'Local' AS text
    UNION ALL SELECT 'FORMAL_PARAMETER_SCOPE' AS kind, 'GLOBAL' AS code, 'Global' AS text
    UNION ALL SELECT 'FORMAL_PARAMETER_SCOPE' AS kind, 'NOT_STATED' AS code, 'Not stated (to verify)' AS text
) v ON v.kind = k.code;

-- Notes derived from the dialect features (view v_entry_feature_note).
INSERT INTO feature_note_rule (feature_kind_id, selector, selector_value, target)
SELECT k.id, r.selector, r.selector_value, r.target
FROM feature_kind k JOIN (
          SELECT 'LINE_NUMBERS' AS code, 'LINE_PARAMETER' AS selector, NULL AS selector_value, 'ALLOWED' AS target
    UNION ALL SELECT 'LET', 'ACTION', 'VAR_LET', 'NOTE'
    UNION ALL SELECT 'TRUE_VALUE', 'OPERATOR_CLASS', 'RELATIONAL', 'RETURN'
    UNION ALL SELECT 'FALSE_VALUE', 'OPERATOR_CLASS', 'RELATIONAL', 'RETURN'
    UNION ALL SELECT 'TRUE_VALUE', 'OPERATOR_CLASS', 'LOGICAL', 'RETURN'
    UNION ALL SELECT 'FALSE_VALUE', 'OPERATOR_CLASS', 'LOGICAL', 'RETURN'
    UNION ALL SELECT 'TRUTH_TEST', 'OPERATOR_CLASS', 'LOGICAL', 'NOTE'
    UNION ALL SELECT 'TRUE_VALUE', 'OPERATOR_CLASS', 'CONDITIONAL', 'RETURN'
    UNION ALL SELECT 'FALSE_VALUE', 'OPERATOR_CLASS', 'CONDITIONAL', 'RETURN'
    UNION ALL SELECT 'TRUTH_TEST', 'OPERATOR_CLASS', 'CONDITIONAL', 'NOTE'
    UNION ALL SELECT 'TRUE_VALUE', 'OPERATOR_CLASS', 'BITWISE', 'NOTE'
    UNION ALL SELECT 'FALSE_VALUE', 'OPERATOR_CLASS', 'BITWISE', 'NOTE'
    UNION ALL SELECT 'TRUTH_TEST', 'OPERATOR_CLASS', 'BITWISE', 'NOTE'
    UNION ALL SELECT 'TRUTH_TEST', 'PARAMETER_NATURE', 'CONDITION', 'ALLOWED'
    UNION ALL SELECT 'FOR_RUNS_ONCE', 'ACTION', 'FLOW_FOR', 'NOTE'
    UNION ALL SELECT 'FOR_VARIABLE_CHANGEABLE', 'ACTION', 'FLOW_FOR', 'NOTE'
    UNION ALL SELECT 'FOR_RUNS_ONCE', 'ACTION', 'FLOW_NEXT', 'NOTE'
    UNION ALL SELECT 'FOR_VARIABLE_CHANGEABLE', 'ACTION', 'FLOW_NEXT', 'NOTE'
    UNION ALL SELECT 'TAB_ZONE_WIDTH', 'ACTION', 'IO_PRINT', 'NOTE'
    UNION ALL SELECT 'VARIABLE_TAB_STOPS', 'ACTION', 'IO_PRINT', 'NOTE'
    UNION ALL SELECT 'ARRAY_BASE', 'ACTION', 'VAR_DIM', 'NOTE'
    UNION ALL SELECT 'ARRAY_BASE', 'ACTION', 'VAR_LET', 'NOTE'
    UNION ALL SELECT 'STRING_STORAGE', 'ACTION', 'VAR_DIM', 'NOTE'
    UNION ALL SELECT 'STRING_STORAGE', 'ACTION', 'VAR_LET', 'NOTE'
    UNION ALL SELECT 'FOR_STEP', 'ACTION', 'FLOW_FOR', 'NOTE'
    UNION ALL SELECT 'NEXT_VARIABLE', 'ACTION', 'FLOW_NEXT', 'NOTE'
    UNION ALL SELECT 'FOR_LIMIT_EVALUATED', 'ACTION', 'FLOW_FOR', 'NOTE'
    UNION ALL SELECT 'FOR_VALUE_AFTER_LOOP', 'ACTION', 'FLOW_NEXT', 'NOTE'
    UNION ALL SELECT 'FOR_NESTING_CHECK', 'ACTION', 'FLOW_NEXT', 'NOTE'
    UNION ALL SELECT 'FOR_REENTRY', 'ACTION', 'FLOW_FOR', 'NOTE'
    UNION ALL SELECT 'GOSUB_NESTING', 'ACTION', 'FLOW_GOSUB', 'NOTE'
    UNION ALL SELECT 'GOSUB_RECURSION', 'ACTION', 'FLOW_GOSUB', 'NOTE'
) r ON r.code = k.code;


-- ---------------------------------------------------------------------
-- Standard names of the ASCII control codes (ascii_control): the standard, no machine. The Teletype Model 33 names
-- (WRU, TAPE ON, ALT MODE, RUBOUT...) are in the character codes of the ASR-33 module (data/asr33.py), not here: a machine that has
-- nothing to do with the Teletype must not show them (user, 2026-12-24).
-- ---------------------------------------------------------------------
INSERT INTO ascii_control (code, abbreviation, name, aliases) VALUES
    (0, 'NUL', 'Null', NULL),
    (1, 'SOH', 'Start of Heading', NULL),
    (2, 'STX', 'Start of Text', NULL),
    (3, 'ETX', 'End of Text', NULL),
    (4, 'EOT', 'End of Transmission', NULL),
    (5, 'ENQ', 'Enquiry', NULL),
    (6, 'ACK', 'Acknowledge', NULL),
    (7, 'BEL', 'Bell', NULL),
    (8, 'BS', 'Backspace', NULL),
    (9, 'HT', 'Horizontal Tab', 'TAB'),
    (10, 'LF', 'Line Feed', NULL),
    (11, 'VT', 'Vertical Tab', NULL),
    (12, 'FF', 'Form Feed', NULL),
    (13, 'CR', 'Carriage Return', 'RETURN'),
    (14, 'SO', 'Shift Out', NULL),
    (15, 'SI', 'Shift In', NULL),
    (16, 'DLE', 'Data Link Escape', NULL),
    (17, 'DC1', 'Device Control 1', 'XON'),
    (18, 'DC2', 'Device Control 2', NULL),
    (19, 'DC3', 'Device Control 3', 'XOFF'),
    (20, 'DC4', 'Device Control 4', NULL),
    (21, 'NAK', 'Negative Acknowledge', NULL),
    (22, 'SYN', 'Synchronous Idle', NULL),
    (23, 'ETB', 'End of Transmission Block', NULL),
    (24, 'CAN', 'Cancel', NULL),
    (25, 'EM', 'End of Medium', NULL),
    (26, 'SUB', 'Substitute', NULL),
    (27, 'ESC', 'Escape', NULL),
    (28, 'FS', 'File Separator', NULL),
    (29, 'GS', 'Group Separator', NULL),
    (30, 'RS', 'Record Separator', NULL),
    (31, 'US', 'Unit Separator', NULL),
    (127, 'DEL', 'Delete', NULL);

-- Control structures: the kinds a dialect can have (table control_structure_kind).
INSERT INTO control_structure_kind (id, code, name, description, position) VALUES
 (1,'FOR','Counted loop','FOR ... NEXT: loop variable, limit, step, return line.',1),
 (2,'GOSUB','Subroutine call','GOSUB ... RETURN: the return address of each open call.',2),
 (3,'WHILE','Loop with a test at the start','WHILE ... WEND.',3),
 (4,'DO','Loop with a test at either end','DO ... LOOP (WHILE or UNTIL at the start or at the end).',4),
 (5,'REPEAT','Loop with a test at the end','REPEAT ... UNTIL.',5),
 (6,'USER_FUNCTION','Single-line user function','DEF FN: the call of a function defined in one line, with its parameter.',6),
 (7,'PROCEDURE','Procedure or multi-line function','DEF PROC / DEF FN ... FNEND: parameters, local variables, return.',7),
 (8,'ON_ERROR','Error handler','ON ERROR GOTO / GOSUB / RESUME: the handler in force and the place to resume.',8),
 (9,'BLOCK','Multi-line conditional block','BEGIN ... BEND (Commodore BASIC 7.0), IF ... ENDIF and similar: the statements of a THEN or ELSE part spread over several lines, and what happens to them when the test is false.',9),
 (10,'CASE','Multi-way choice','CASE ... WHEN ... OTHERWISE ... ENDCASE (BBC BASIC), ON ... GOTO and similar: how the value is compared with the alternatives, whether more than one branch can run, and the block of each branch.',10);

-- fact_table: nature and path of each table of facts (draft of 2026-12-29, to be confirmed by the user and the chats Test and Emulatori).
INSERT INTO fact_table (table_name, area, nature, reaches, parent_table, parent_column, notes) VALUES
  ('entry','Statements','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('syntax_form','Statements','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('parameter','Statements','BEHAVIOUR','FORM',NULL,NULL,NULL),
  ('parameter_limit','Statements','BEHAVIOUR','FORM','parameter','parameter_id','the parameter belongs to a form, a construct, a firmware command or a macro command'),
  ('allowed_value','Statements','BEHAVIOUR','FORM','parameter','parameter_id','the parameter belongs to a form, a construct, a firmware command or a macro command'),
  ('parameter_kind','Statements','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('parameter_kind_base_mark','Statements','BEHAVIOUR','LAYER','parameter_kind','parameter_kind_id',NULL),
  ('form_action','Statements','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('form_conversion','Statements','BEHAVIOUR','FORM',NULL,NULL,NULL),
  ('entry_error','Statements','BEHAVIOUR','FORM',NULL,NULL,NULL),
  ('error_rule','Statements','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('example','Statements','BEHAVIOUR','MACHINE',NULL,NULL,NULL),
  ('function_call_precedence','Statements','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('type_declaration','Statements','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('syntax_difference','Statements','BEHAVIOUR','FORM',NULL,NULL,NULL),
  ('control_structure','Control structures and constructs','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('control_structure_field','Control structures and constructs','BEHAVIOUR','LAYER','control_structure','control_structure_id',NULL),
  ('block_structure','Control structures and constructs','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('block_structure_part','Control structures and constructs','BEHAVIOUR','FORM',NULL,NULL,NULL),
  ('construct','Control structures and constructs','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('macro_language','Control structures and constructs','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('macro_command','Control structures and constructs','BEHAVIOUR','LAYER','macro_language','macro_language_id',NULL),
  ('keyword','Keywords and tokens','STATIC','LAYER',NULL,NULL,NULL),
  ('test_limit','Machines and modules','BEHAVIOUR','MACHINE',NULL,NULL,'reference limits of a machine: a run can show a limit of the means (TESTED)'),
  ('token','Keywords and tokens','STATIC','MACHINE',NULL,NULL,NULL),
  ('internal_token','Keywords and tokens','STATIC','LAYER',NULL,NULL,NULL),
  ('abbreviation','Keywords and tokens','STATIC','MACHINE',NULL,NULL,NULL),
  ('error','Errors','STATIC','LAYER',NULL,NULL,NULL),
  ('data_type','Data and variables','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('variable_kind','Data and variables','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('variable_layout_field','Data and variables','BEHAVIOUR','LAYER','variable_kind','variable_kind_id',NULL),
  ('program_layout_field','Data and variables','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('procedure','Procedures','BEHAVIOUR','MACHINE',NULL,NULL,NULL),
  ('procedure_action','Procedures','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('procedure_step','Procedures','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('editor_config','Editor','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('editor_config_switch','Editor','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('editor_row','Editor','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('character_code','Character codes','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('character_mode','Character codes','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('charset_display','Character codes','BEHAVIOUR','CHARSET','charset','charset_id','the charset has machine_id or hardware_module_id (a module reaches machines through machine_hardware_module)'),
  ('attribute','Character codes','BEHAVIOUR','MACHINE',NULL,NULL,NULL),
  ('code_attribute','Character codes','BEHAVIOUR','LAYER','character_code','character_code_id','a row may name a screen_code instead (machine_id): then it reaches the machine'),
  ('screen_code','Character codes','STATIC','MACHINE',NULL,NULL,NULL),
  ('card_code','Character codes','STATIC','LAYER',NULL,NULL,NULL),
  ('glyph','Glyphs','STATIC','CHARSET','charset','charset_id','the charset has machine_id or hardware_module_id (a module reaches machines through machine_hardware_module)'),
  ('key_code','Keyboard','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('key_read_method','Keyboard','BEHAVIOUR','MACHINE',NULL,NULL,NULL),
  ('keyboard_no_key','Keyboard','BEHAVIOUR','MACHINE','keyboard','keyboard_id',NULL),
  ('keyboard','Keyboard','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('key_position_evidence','Keyboard','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('color','Colours','STATIC','MACHINE',NULL,NULL,NULL),
  ('color_space','Colours','STATIC','MACHINE',NULL,NULL,NULL),
  ('palette','Colours','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('palette_entry','Colours','BEHAVIOUR','LAYER','palette','palette_id',NULL),
  ('palette_selector','Colours','BEHAVIOUR','ENTRY',NULL,NULL,NULL),
  ('musical_note','Sound','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('musical_note_rule','Sound','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('musical_note_divisor','Sound','STATIC','LAYER','musical_note_rule','rule_id',NULL),
  ('memory_area','Memory and hardware','STATIC','LAYER',NULL,NULL,NULL),
  ('memory_pointer','Memory and hardware','STATIC','LAYER',NULL,NULL,NULL),
  ('device_code','Memory and hardware','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('feature','Memory and hardware','BEHAVIOUR','LAYER',NULL,NULL,NULL),
  ('layer','Machines and modules','DOCUMENT','LAYER',NULL,NULL,'the row is the layer itself'),
  ('machine','Machines and modules','DOCUMENT','MACHINE',NULL,NULL,'the row is the machine itself'),
  ('machine_dialect','Machines and modules','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('machine_market','Machines and modules','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('machine_hardware_module','Machines and modules','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('machine_peripheral','Machines and modules','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('hardware_module','Machines and modules','DOCUMENT','MACHINE','machine_hardware_module','hardware_module_id','the link goes the other way: machine_hardware_module.hardware_module_id points at this table and holds machine_id'),
  ('firmware','Firmware','DOCUMENT','MACHINE',NULL,NULL,NULL),
  ('firmware_rom_area','Firmware','STATIC','FIRMWARE',NULL,NULL,NULL),
  ('firmware_access','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_command','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_command_action','Firmware','BEHAVIOUR','FIRMWARE','firmware_command','firmware_command_id',NULL),
  ('firmware_command_state','Firmware','BEHAVIOUR','FIRMWARE','firmware_command','firmware_command_id',NULL),
  ('firmware_error_command','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_ignored_code','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_input_key','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_language_command','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL),
  ('firmware_state','Firmware','BEHAVIOUR','FIRMWARE',NULL,NULL,NULL);
