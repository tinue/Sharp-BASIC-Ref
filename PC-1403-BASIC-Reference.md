# Sharp PC-1403 BASIC Reference

→ [README](README.md) · [Command Index](PC-1403-Command-Index.md) · [Error Code Reference](PC-1403-Error-Codes.md) · [Keyword Tokens](Keyword-Tokens.md#pc-1403-and-pc-1403h)

> **Sources:** the PC-1403 Operation Manual (chapters 4–8 and the appendices), the CE-140F Pocket Disk
> Drive operation manual, the period books by Schulze and Laue, and the commented disassembly of the
> PC-1403 ROM in [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM). Where the ROM and the manual disagree,
> this reference follows the ROM. Behaviour read from the ROM that has not yet been tried on a machine carries
> a small marker such as <sup>[v1](#v1)</sup>, which leads to the list in [Not yet verified](#not-yet-verified).
> ROM references link to the disassembly: `ROM 0D77` is an address in the CPU ROM (0000–1FFF), `ROM 0A:5734` an
> address in ROM bank 0A (banks 08–0B appear at 4000–7FFF).
> The calculator functions of CAL mode (statistics, matrices) are not covered.

---

## Overview

The **Sharp PC-1403** (1986, also sold as the EL-5500III) is a scientific pocket computer built around the
8-bit CMOS CPU SC61860 (768 kHz). It combines a scientific calculator (CAL mode) with a BASIC interpreter. The
**PC-1403H** is the same machine with 32 KB of RAM instead of 8 KB; it has the same ROM, so everything in
this reference applies to both.

| Item | PC-1403 | PC-1403H |
|------|---------|----------|
| Display | 24 characters, one line, 5×7 dots | same |
| RAM | 8 KB (E000–FFFF) | 32 KB (8000–FFFF) |
| Program/data area (`MEM` after reset) | 6878 bytes | 31454 bytes |
| Fixed variables A–Z / A$–Z$ | 208 bytes, outside the program area | same |
| Numbers | 10-digit mantissa, 2-digit exponent; ±1E−99 … ±9.999999999E99 and 0 | same |
| Stacks | GOSUB 10 levels, FOR–NEXT 5, functions 16, data 8 | same |
| Line numbers | 1–65279 | same |
| Input line | 80 characters including ENTER; a stored line may not exceed 79 bytes | same |
| Ports | 11-pin port for the CE-126P printer/cassette interface and the CE-140F disk drive | same |

### Modes

The **BASIC** key switches between RUN and PRO mode; the **CAL** key selects CAL mode. The display shows the mode.

| Mode | Use |
|------|-----|
| **RUN** | Run programs and type direct commands and calculations. |
| **PRO** | Enter and edit program lines. `LIST`, `NEW`, `RENUM` and `DELETE` work here. |
| **CAL** | Scientific calculator (with the STAT and MATRIX sub-modes). Not covered here. |

In RUN mode a numeric expression typed without a line number is calculated and shown, e.g. `5*SIN 30`.

### Direct commands

A command typed without a line number is a **single statement**. Joining statements with `:` works only inside a
numbered program line: `POKE &FF01,&30,&E8: NEW` typed directly gives ERROR 1. Type each statement on its own
line.

Some keywords work only as direct commands, others only in a program. The ROM checks this before it runs the
statement and gives ERROR 1 otherwise<sup>[v6](#v6)</sup>
[ROM 08:66D3](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L9205):

| Permission | Keywords |
|------------|----------|
| Direct command only | `RUN`, `CONT`, `PASS`, `LIST`, `LLIST`, `CLOAD`, `MERGE`, `LOAD`, `DELETE`, `RENUM`, `COPY`, `INIT`, `KILL`, `NAME`, `SET`, `FILES`, `LFILES` |
| Program only | `ON`, `IF`, `FOR`, `NEXT`, `LET`, `REM`, `END`, `STOP`, `READ`, `DATA`, `PAUSE`, `GOSUB`, `RETURN`, `RESTORE`, `AREAD`, `CHAIN` |
| Both | all other statements, e.g. `PRINT`, `INPUT`, `GOTO`, `CSAVE`, `POKE`, `CALL`, `OPEN`, `SAVE` |

`GOTO` typed directly starts the program at a line, keeping all variables (see [GOTO](#goto)). `LET` cannot be
typed directly, but an assignment without `LET` (`A=5`) can.

### Keys used with BASIC

| Key | Function |
|-----|----------|
| **SHIFT** | Second function of a key (printed above it). |
| **SML** | Small letters on/off. Lower case outside strings and `REM` is stored as upper case. |
| **DEF** | With a letter key: starts the program at the line labelled with that letter (see [Labels and the DEF key](#labels-and-the-def-key)). |
| **ENTER** | Enters a line or command; continues after `PRINT`. |
| **C·CE** | Clears the entry or an error message. |
| **INS** **DEL** | Insert a space at the cursor / delete the character at the cursor. |
| **BRK** (ON) | Stops a running program (`BREAK IN n`); `CONT` resumes. |
| **◀** **▶** | Move the cursor in the input line. |
| **↑** **↓** | In PRO mode: show the previous / next program line. After an error: show the faulty line. In TRON mode: continue (↓) or show the last statement (↑). |

Typed keywords may be abbreviated with a dot: `P.` is `PRINT`, `I.` is `INPUT`. The rule is simple and exact: the
dot takes the first keyword in the ROM's table whose name starts with the letters typed. Each entry below shows
its shortest abbreviation; the full list is in [Keyword Tokens](Keyword-Tokens.md#pc-1403-and-pc-1403h).
Spaces inside a keyword are ignored, and a keyword is recognized as soon as its name is complete, even inside a
longer word: `TOTAL` is stored as `TO` + `TAL`.

---

## Concepts

### Program lines

A program line starts with a line number 1–65279, followed by one or more statements separated by `:`. Lines are
kept sorted by number. Entering a line with an existing number replaces the old line; a line number alone deletes
that line.

```
10 INPUT "RADIUS? ";R
20 PRINT "AREA=";PI*R*R
30 END
```

When the line is entered, the computer stores every keyword as a one-byte token (the disk and editing words of the
second keyword table as two bytes, `EF` + token), drops the spaces outside strings and `REM` text, and turns lower
case into upper case. A stored line costs 3 bytes (line number and length) plus one byte per token or character
and the closing CR.

Several programs may be in memory at once (see [MERGE](#merge)). End each with `END`, so that execution does not run
on into the next one.

### Labels and the DEF key

A line that starts with a one-character string is labelled. **DEF** followed by that key starts the program at the
labelled line, exactly like `GOTO`: variables, the `USING` format and `WAIT` are kept.

```
10 "A": INPUT "N=";N: PRINT N*N: END
20 "S": INPUT "N=";N: PRINT SQR N: END
```

The keys that can label a program are **A S D F G H J K L = Z X C V B N M** and **SPC**. Labels also work as jump
targets: `GOTO "A"`, `GOSUB "S"`, `RUN "A"`, `LIST "A"`. Longer label strings, e.g. `"CALC"`, can be used
with `GOTO` and `GOSUB` but not with DEF.

[AREAD](#aread) on the first line after the label takes the value typed before **DEF**.

### Constants

| Kind | Form | Example |
|------|------|---------|
| Number | up to 10 significant digits, optional `E` exponent | `3.5`, `-1.2E-5` |
| Hexadecimal | `&` and up to 4 hex digits (0–FFFF) | `&FF` = 255, `&E030` = 57392 |
| String | text in double quotes; cannot contain `"`; a missing closing quote is supplied at the end of the line | `"HELLO"` |

`PI` (or the π key, SHIFT EXP) is 3.141592654. The √ key is the same as `SQR`.

### Variables

| Kind | Names | Holds | Storage |
|------|-------|-------|---------|
| Fixed numeric | `A`–`Z` | one number | 8 bytes each in the fixed area; never freed |
| Fixed string | `A$`–`Z$` | **up to 7 characters**; longer values are cut | **the same 8 bytes as `A`–`Z`**: `A` and `A$` are one cell |
| Fixed as array | `A(1)`–`A(26)`, `A$(1)`–`A$(26)` | `A(1)` = `A`, `A(2)` = `B` … `A(26)` = `Z` | the fixed cells |
| Extended fixed | `A(27)`, `A(28)` … | created on first use | 7-byte header + 8 bytes per element |
| Simple | `AB`, `C1`, `XY$` … | a number, or a string of **up to 16 characters** | 7 bytes + 8 (numeric) or 16 (string); created on first assignment |
| Array | `DIM B(n)`, `DIM T(r,c)`, `DIM N$(n)*len` | numbers, or strings of `len` 1–80 characters (default 16) | 7 bytes + 8 or `len` per element |

Rules:

* A name is an upper-case letter followed by letters or digits; **only the first two characters count**:
  `ABC` and `ABD` are both `AB`. Keywords cannot be names, and a name must not contain a keyword (`TOTAL` holds
  `TO`).
* `AB` and `AB$` are different variables, but `A` and `A$` are the same cell. Reading a cell as the other type
  (`A=123` then `PRINT A$`) gives ERROR 9.
* `A(n)` with `n` up to 26 is the fixed variable. If an array `A` has been dimensioned, `A(n)` is its element
  instead. `A(27)` and up are created in one block; creating another variable between, for example, `A(28)` and
  `A(30)` makes the later one an error. `A(n)` and `A$(n)` share one cell.
* Arrays have at most 2 dimensions, each index 0–255; `DIM B(3)` gives `B(0)`–`B(3)`.
* The CAL-mode matrices X, Y and M are the BASIC arrays `X(,)`, `Y(,)` and `M(,)`. `RUN`, `CLEAR` and `NEW`
  erase them.
* `POL` and `REC` put their results into `Y` and `Z`.

### Operators and precedence

| Level (high → low) | Operators |
|--------------------|-----------|
| 1 | parentheses |
| 2 | variables and pseudovariables (`PI`, `MEM`, `INKEY$`) |
| 3 | functions |
| 4 | `^` (power) and `ROT` (root), evaluated right to left |
| 5 | unary minus |
| 6 | `*` `/` |
| 7 | `+` `-` |
| 8 | `<` `<=` `=` `<>` `>=` `>` |
| 9 | `AND` `OR` `XOR` (`NOT` binds like a function) |

Operators of the same level are evaluated left to right. For levels 3 and 4 the later entry binds tighter:
`-2^4` is −(2⁴) = −16. Inside level 3, `MDF`, `REC`, `POL`, `DECI` and `HEX` bind tighter than the other
functions [ROM 08:5F24](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L7395).

* Functions need no parentheses around a single argument: `LOG 100+100` is `(LOG 100)+100`. Functions with two
  or more arguments need them: `LEFT$(A$,2)`.
* A comparison gives 1 (true) or 0 (false). `IF` takes any value above 0 as true.
* `AND`, `OR`, `XOR` and `NOT` work bit by bit on 16-bit integers: `17 OR 22` is 23, `NOT X` is −X−1. Use
  them on values below 32768 in magnitude.
* Strings: `+` joins strings; strings and numbers cannot be mixed (`"15"+10` is an error). Strings compare
  character by character by their codes. The string work area holds 79 characters.

### Number display

A number is shown right-aligned with a trailing decimal point (`10.`). Numbers that do not fit in 10 digits use E
notation, with a space for a positive exponent (`1.23456789E 12`). [USING](#using) sets a fixed format.

---

## Command Dictionary

Every keyword of the PC-1403, alphabetically. **Format** shows the syntax: `[ ]` is optional, `|` separates
alternatives. **Abbr.** is the shortest abbreviation. Cassette commands need the **CE-126P** printer/cassette
interface and a tape recorder; disk commands need the **CE-140F** pocket disk drive (see
[The CE-140F disk drive](#the-ce-140f-disk-drive)). The words `TO`, `STEP`, `THEN`, `AS`, `APPEND` and `OUTPUT` are
parts of other statements (`FOR`, `IF`, `OPEN`, `NAME`, `COPY`); at the start of a statement they are ERROR 1.

### A

#### ABS
- **Format:** `ABS <x>` — **Abbr.** `AB.` — **See also:** SGN
- **Purpose:** Absolute value. `ABS -10` is 10.

#### ACS
- **Format:** `ACS <x>` — **Abbr.** `AC.` — **See also:** ASN, ATN, DEGREE
- **Purpose:** Arc cosine, in the current angle unit. `ACS .5` is 60 in DEGREE mode.

#### AHC / AHS / AHT
- **Format:** `AHC <x>` · `AHS <x>` · `AHT <x>` — **Abbr.** `AH.` (AHS) — **See also:** HCS / HSN / HTN
- **Purpose:** Inverse hyperbolic cosine, sine and tangent. `AHC 5` is 2.29243167; `AHS 6` is 2.491779853.

#### AND / OR / NOT / XOR
- **Format:** `<x> AND <y>` · `<x> OR <y>` · `<x> XOR <y>` · `NOT <x>` — **Abbr.** `AN.`, `NO.`, `X.` — **See also:** [Operators and precedence](#operators-and-precedence)
- **Purpose:** Bitwise logic on 16-bit integers. In conditions they combine comparisons:
  `IF A>0 AND B>0 THEN 100`.
- **Remarks:** `17 OR 22` = 23; `5 XOR 3` = 6; `NOT 1` = −2, not 0 (write `A=0` rather than `NOT A`).
  `IF NOT (X=2)` is never true, because `NOT` of a false comparison is −1 and `IF` takes only numbers above 0 as true:
  write `IF X<>2`. `XOR` binds like `AND` and `OR` [ROM 08:4CDD](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L2808).

#### AREAD
- **Format:** `AREAD <variable>` — **Abbr.** `A.` — **See also:** INPUT, [Labels and the DEF key](#labels-and-the-def-key)
- **Purpose:** Takes the value typed in RUN mode before **DEF** + label key. Must be on the first line after the
  label; elsewhere it is ignored. Strings need no quotes. One variable per program.

```
10 "X": AREAD N
20 PRINT N^2
30 END
```

Typing `7`, then **DEF** **X**, shows 49.
- **Remarks:** If the prompt `>` was showing when the program started, the variable is cleared. If a `PRINT` result
  was showing, AREAD takes it: after `PRINT A,B` the last item, after `PRINT A;B;…` with numbers the first
  (leftmost) one, with strings the last one.

#### ASC
- **Format:** `ASC <string>` — **Abbr.** none — **See also:** CHR$
- **Purpose:** Character code of the first character. `ASC "A"` is 65. `ASC ""` is 0.

#### ASN
- **Format:** `ASN <x>` — **Abbr.** `AS.` — **See also:** ACS, ATN
- **Purpose:** Arc sine, in the current angle unit. `ASN .5` is 30 in DEGREE mode.

#### ATN
- **Format:** `ATN <x>` — **Abbr.** `AT.` — **See also:** ASN, ACS
- **Purpose:** Arc tangent, in the current angle unit. `ATN 1` is 45 in DEGREE mode.

---

### B

#### BEEP
- **Format:** `BEEP <n>` — **Abbr.** `B.`
- **Purpose:** Sounds `n` beeps of about 4 kHz. Only the integer part counts; a negative `n` gives no beep and no
  error; a string gives ERROR 9.

```
30 BEEP 3
40 BEEP (A+4)/2
```

---

### C

#### CALL
- **Format:** `CALL <address>` — **Abbr.** `CA.` — **See also:** PEEK, POKE, [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Runs a machine-code routine at `address` (0–65535). The routine ends with `RTN` (opcode 37).
- **Remarks:** BASIC builds a `JP address` at FF60–FF62 and calls it, with X = the interpreter's text pointer
  (saved in FF2A–FF2B). The ROM bank at 4000–7FFF is **0B** when the routine starts, and the routine must leave
  bank 0B selected<sup>[v8](#v8)</sup>. The carry flag is cleared on return, and J must be 1 [ROM 0B:7937](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0B.asm#L14055).
  An address out of range is ERROR 3, a string ERROR 9.

#### CHAIN
- **Format:** `CHAIN [<line>]` · `CHAIN "<name>"[,<line>]` (tape) · `CHAIN "X:<name>[.<ext>]"[,<line> | "<label>"]` (disk) — **Abbr.** `CHA.` — **See also:** CLOAD, MERGE, LOAD
- **Purpose:** In a program: loads a program and runs it. Without a name it takes the next program on the tape.
  Without a line it starts at the first line.

```
400 CHAIN "PRO-2",410
```

- **Remarks:** Program only. The loaded program replaces the program in memory; variables are kept (on disk they are
  cleared, except A–Z, if the new program does not fit otherwise). A file name with a drive (`X:` or `Y:`) loads
  from the CE-140F, anything else from tape. An error during the load leaves the program in memory invalid.

#### CHR$
- **Format:** `CHR$ <code>` — **Abbr.** `CH.` — **See also:** ASC
- **Purpose:** The character with the given code. `CHR$ 65` is `"A"`. An illegal code is ERROR 9.

#### CLEAR
- **Format:** `CLEAR` — **Abbr.** `CL.` — **See also:** DIM, NEW
- **Purpose:** Erases all simple variables and arrays and frees their memory; sets `A`–`Z` to 0 and `A$`–`Z$` to
  empty.

#### CLOAD
- **Format:** `CLOAD ["<name>"]` — **Abbr.** `CLO.` — **See also:** CLOAD?, CSAVE, MERGE, PASS
- **Purpose:** Clears the program memory and loads a program from tape: the next one, or the one with the given
  name. An asterisk at the right of the display shows that loading is under way.
- **Remarks:** Direct command only. The tape is searched until the name is found; press **BRK** to give up.
  An error while loading leaves the program in memory invalid. The PC-1403 also reads programs saved by the
  PC-1245/1250/1251/1255 series and the PC-1211 and converts them<sup>[v9](#v9)</sup> [ROM 0A:5836](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L5554).

#### CLOAD?
- **Format:** `CLOAD? ["<name>"]` — **Abbr.** `CLO.?` — **See also:** CLOAD, CSAVE
- **Purpose:** Compares a program on tape with the program in memory (to check a recording). A difference gives
  ERROR 8.

#### CLOAD M
- **Format:** `CLOAD M ["<name>"][;<address>]` · `CLOAD M <address>` — **Abbr.** `CLO.M` — **See also:** CSAVE M, CALL, [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Loads a machine-code file saved with [CSAVE M](#csave-m): to the address stored in the file, or to
  `address`.

```
CLOAD M "MUSIC"
CLOAD M "MUSIC";&E100
```

- **Remarks:** Takes only machine-code files (tape ID 76). The target address is not checked: a file can be loaded
  over the system RAM or the BASIC program<sup>[v9](#v9)</sup>. Every full 120-byte block is checked; a checksum error is ERROR 8.
  [ROM 0A:5DE5](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L6819)

#### CLOSE
- **Format:** `CLOSE [#<n>[,#<n>…]]` — **Abbr.** `CLOS.` — **See also:** OPEN
- **Purpose:** Closes disk files 2–7. `CLOSE` alone closes all files; it is not an error when no drive is
  connected.
- **Remarks:** `END`, `RUN`, `NEW`, a binary `SAVE`/`LOAD`/`MERGE` and power-off also close all files. `#1` or
  a number outside 2–7 is ERROR 1; `n` must be a single digit, not an expression.

#### CONT
- **Format:** `CONT` — **Abbr.** `C.` — **See also:** STOP, RUN
- **Purpose:** Continues a program halted by `STOP`, by **BRK**, or waiting after `PRINT`. Direct command only.

#### COPY
- **Format:** `COPY "[X: | Y:]<file 1>" TO "[X: | Y:]<file 2>"` — **Abbr.** `COP.` — **See also:** NAME, KILL
- **Purpose:** Copies disk files, on one disk or from one disk to another. Wild cards copy several files:
  `COPY "X:*.*" TO "Y:*.*"` copies a whole disk.
- **Remarks:** Direct command only. A drive missing on one side is taken from the other. With `X:` and `Y:`, the
  single drive copies between two disks: the computer shows `INSERT DISK INTO Y:` and `INSERT DISK INTO X:` in
  turn; change the disk and press **ENTER** until the prompt returns. An existing target file is replaced. The
  extension can be left out only when it is blank. If **BRK** interrupts a two-disk copy, switch the drive off
  and on again.

#### COS
- **Format:** `COS <angle>` — **Abbr.** none (`CO.` is CONT) — **See also:** SIN, TAN, DEGREE
- **Purpose:** Cosine, in the current angle unit. `COS 60` is 0.5 in DEGREE mode.

#### CSAVE
- **Format:** `CSAVE ["<name>"][,"<password>"]` — **Abbr.** `CS.` — **See also:** CLOAD, CLOAD?, PASS
- **Purpose:** Saves all programs in memory to tape, with an optional name (up to 7 characters) and password.

```
CSAVE "PRO3","SECRET"
```

- **Remarks:** A password-protected program can be loaded by anyone but listed and changed only after `PASS` with
  the password. If the program in memory has a password, or there is no program, `CSAVE` saves nothing.
  Rewind and check the recording with `CLOAD?`. If `CLOAD?` gives ERROR 8 for every recording of one program, its length
  can be the reason: the ROM can't read back certain programs that fill their 120-byte tape blocks exactly. Make the
  program a little longer or shorter and save it again.

#### CSAVE M
- **Format:** `CSAVE M ["<name>";]<start>,<end>` — **Abbr.** `CS.M` — **See also:** CLOAD M, CALL, [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Saves the memory from `start` to `end` (inclusive) to tape as a machine-code file.

```
CSAVE M "MUSIC";&E030,&E1FF
```

- **Remarks:** Note the `;` after the name. The file (tape ID 76) stores the start address and the length; `CLOAD M`
  loads it back to the same place unless given another address. `end` below `start` is ERROR 9; nothing is saved
  when the BASIC program has a password. A 16 KB file takes about 7 min 18 s (about 26 ms per byte).
  [ROM 0A:5734](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L5324)

#### CUR
- **Format:** `CUR <x>` — **Abbr.** `CU.` — **See also:** SQR, ROT
- **Purpose:** Cube root. `CUR 8` is 2. SHIFT √ enters `CUR`.

---

### D

#### DATA
- **Format:** `DATA <item>[,<item>…]` — **Abbr.** `DA.` — **See also:** READ, RESTORE
- **Purpose:** Holds constants for `READ`. Execution passes over DATA lines.

```
70 DATA 10,20,30,"ABC"
```

- **Remarks:** Program only. Only a `DATA` at the start of a line (after an optional label and `:`) is found by
  `READ`<sup>[v3](#v3)</sup> [ROM 08:7392](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12161).

#### DECI
- **Format:** `DECI <hex digits>` · `DECI(<x>)` — **Abbr.** `DEC.` — **See also:** HEX
- **Purpose:** Reads hexadecimal digits as a number, like `&`: `DECI FF` is 255. With
  parentheses, the decimal digits of the value are read as hexadecimal ones: `DECI(100)` is 256<sup>[v10](#v10)</sup> [ROM 08:5CBA](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L6849).

#### DEG
- **Format:** `DEG <d.mmss>` — **Abbr.** none (`DE.` is DEGREE) — **See also:** DMS
- **Purpose:** Converts degrees-minutes-seconds to decimal degrees. 55°10'44.5" is written 55.10445;
  `DEG 55.10445` is 55.17902778.

#### DEGREE
- **Format:** `DEGREE` — **Abbr.** `DE.` — **See also:** RADIAN, GRAD
- **Purpose:** Sets the angle unit to decimal degrees for `SIN`, `COS`, `TAN`, `ASN`, `ACS`, `ATN`, `POL` and
  `REC`.

#### DELETE
- **Format:** `DELETE <from>` · `DELETE <from>,` · `DELETE ,<to>` · `DELETE <from>,<to>` — **Abbr.** `DEL.` — **See also:** NEW, RENUM
- **Purpose:** Deletes program lines in PRO mode: one line, from a line to the end, from the start to a line, or
  a range.

```
DELETE 100,
```

- **Remarks:** Direct command in PRO mode only (ERROR 9 in RUN mode). Both numbers must be existing lines
  (ERROR 4). `DELETE` alone, `,` alone or text after the numbers is ERROR 1. With a password, nothing is deleted.
  After `MERGE`, only the last merged program can be changed: `from,` runs to its end and `,to` starts at its first
  line<sup>[v5](#v5)</sup> [ROM 08:77C6](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L13289).

#### DIM
- **Format:** `DIM <name>(<n>[,<m>])[*<len>][,…]` — **Abbr.** `D.` — **See also:** CLEAR, [Variables](#variables)
- **Purpose:** Reserves an array of up to two dimensions, each 0–255. Numbers start as 0, strings as empty.
  `*len` sets the string length (1–80, default 16).

```
10 DIM B(10), C$(4,4)*10
```

- **Remarks:** `DIM A` is also ERROR 3 after an element such as `A(1)` has been used without `DIM`; `CLEAR` helps. An
  array cannot be dimensioned twice (ERROR 3): when a program is restarted with `GOTO` or DEF,
  `CLEAR` first. `DIM B(256)` is ERROR 3. A two-dimensional `DIM Z$(2,3)*10` costs 7 + 3·4·10 = 127 bytes.

#### DMS
- **Format:** `DMS <degrees>` — **Abbr.** `DM.` — **See also:** DEG
- **Purpose:** Converts decimal degrees to degrees-minutes-seconds. `DMS 55.17902778` is 55.10445.

#### DSKF
- **Format:** `DSKF(<drive>)` — **Abbr.** `DS.` — **See also:** FILES, LOF
- **Purpose:** Free bytes on the disk: `DSKF(1)` for X:, `DSKF(2)` for Y:. Space is used in 512-byte sectors, so
  a 200-byte program takes 512 bytes. A formatted side has 62464 bytes.
- **Remarks:** A value other than 1 or 2 is ERROR 2 [ROM 0A:7E63](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L13385).

---

### E

#### END
- **Format:** `END` — **Abbr.** `E.` — **See also:** STOP
- **Purpose:** Ends the program. Needed at the end of each program when several are in memory. Closes all disk
  files.

#### EOF
- **Format:** `EOF(<n>)` — **Abbr.** `EO.` — **See also:** OPEN, INPUT#
- **Purpose:** 1 when all data of disk file `n` (2–7) has been read, else 0.

```
50 IF EOF(2) THEN CLOSE #2: END
```

- **Remarks:** Right after `OPEN` of an empty file it is still 0: `INPUT #n` reads one empty item, then it is
  1<sup>[v15](#v15)</sup>. (On the PC-1600 it is 1 at once.) A file that is not open is an error; `n` outside 2–7 is ERROR 2 [ROM 0A:7E05](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L13295).

#### EXP
- **Format:** `EXP <x>` — **Abbr.** `EX.` — **See also:** LN, TEN
- **Purpose:** e to the power x. `EXP 1` is 2.718281828.

---

### F

#### FACT
- **Format:** `FACT <n>` — **Abbr.** `FA.`
- **Purpose:** Factorial. `FACT 5` is 120. n is an integer 0–69, else ERROR 2.

#### FILES
- **Format:** `FILES ["X:[<name>]"]` — **Abbr.** `FI.` — **See also:** LFILES, DSKF
- **Purpose:** Shows the disk directory one entry at a time: name, extension and attribute (`P` = protected).
  **↓** or **ENTER** shows the next entry, **↑** the previous one; **C·CE** or **BRK** ends. Wild cards `*` and
  `?` select files: `FILES "X:A*"`.
- **Remarks:** Direct command only. `FILES` alone uses the drive of the last `FILES` [ROM 0A:77A7](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11953).

#### FOR … TO … STEP
- **Format:** `FOR <var>=<start> TO <limit> [STEP <step>]` — **Abbr.** `F.`, `STE.` — **See also:** NEXT
- **Purpose:** Repeats the statements up to the matching `NEXT`, with `var` going from `start` to `limit` by `step`
  (default 1).

```
10 FOR N=10 TO 0 STEP -1
20 PRINT N
30 NEXT N
```

- **Remarks:** Program only. The test is made at `NEXT`, so the body always runs at least once. `STEP 0` loops
  forever. Up to 5 loops can be nested. Leave a loop only through `NEXT` (set the variable past the limit):
  jumping out leaves an entry on the FOR stack, and repeated jumps end in ERROR 5.

---

### G

#### GOSUB
- **Format:** `GOSUB <line> | "<label>"` — **Abbr.** `GOS.` — **See also:** RETURN, ON … GOSUB
- **Purpose:** Calls a subroutine; `RETURN` continues after the `GOSUB`. Up to 10 levels.
- **Remarks:** Program only. The target is an expression (1–65279, else ERROR 4) but may not contain a comma
  (`GOSUB A(1,2)` is not possible).

#### GOTO
- **Format:** `GOTO <line> | "<label>"` — **Abbr.** `G.` — **See also:** ON … GOTO, RUN
- **Purpose:** In a program: jumps to a line. As a direct command: starts the program at that line. Unlike `RUN`,
  `GOTO` keeps the variables and arrays, the `WAIT` time, the `USING` format, `PRINT=LPRINT` and the `DATA`
  pointer; like `RUN` it clears the FOR and GOSUB stacks. DEF + label works like `GOTO`.
- **Remarks:** The target may not contain a comma. In a program, the line must end right after the target:
  `10 GOTO 30:END` is ERROR 1<sup>[v1](#v1)</sup> [ROM 08:7321](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12024).

#### GRAD
- **Format:** `GRAD` — **Abbr.** `GR.` — **See also:** DEGREE, RADIAN
- **Purpose:** Sets the angle unit to grads (a right angle is 100 grads).

---

### H

#### HCS / HSN / HTN
- **Format:** `HCS <x>` · `HSN <x>` · `HTN <x>` — **Abbr.** `HC.`, `HS.`, `HT.` — **See also:** AHC / AHS / AHT
- **Purpose:** Hyperbolic cosine, sine and tangent. `HCS 5` is 74.20994852; `HSN 4` is 27.2899172;
  `HTN 1` is 0.761594156.

#### HEX
- **Format:** `HEX <digits>` · `HEX(<x>)` — **Abbr.** `H.` — **See also:** DECI
- **Purpose:** Shows an integer in hexadecimal: `PRINT HEX 255` shows `FF.`, with the decimal point of a number. Up to
  10 hex digits; a negative number appears as its 40-bit two's complement: `HEX(-1)` is `FFFFFFFFFF.`.
- **Remarks:** A variable, a negative number or an expression must stand in parentheses: `HEX(A)`. `HEX A` is ERROR 1.
  The result keeps its decimal value: as soon as it is used in a further operation it is turned
  back into the number<sup>[v10](#v10)</sup> [ROM 08:4A47](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L1825). `HEX(x)` with a fraction
  or |x| ≥ 10^10 is ERROR 2.

---

### I

#### IF … THEN
- **Format:** `IF <condition> THEN <statement> | <line>` · `IF <condition> <statement>` — **Abbr.** `T.` (THEN) — **See also:** GOTO
- **Purpose:** Executes the statement after THEN and the rest of the line only when the condition is true (a value
  above 0). There is no ELSE.

```
20 IF A$="Y" THEN 50
30 IF X>10 THEN LET Y=0
```

- **Remarks:** Program only. An assignment after THEN needs `LET`. The statement after THEN may be another `IF`.
  When the condition is false, the whole rest of the line is skipped and the program goes on with the next line
  [ROM 08:7465](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12371).

#### INIT
- **Format:** `INIT "X:"` · `INIT "Y:"` — **Abbr.** `INI.` — **See also:** FILES
- **Purpose:** Formats one side of a disk, erasing everything on it. A new disk must be formatted first; turn the
  disk over and repeat for the second side.
- **Remarks:** Direct command only. The drive must be written as a literal string [ROM 0A:7DB1](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L13224).

#### INKEY$
- **Format:** `INKEY$` — **Abbr.** `INK.` — **See also:** INPUT
- **Purpose:** The key held down at that moment, as a one-character string, without waiting. No key, **ENTER**,
  **SHIFT**, **DEF**, the arrow keys and the function keys give `""`.

```
10 A$=INKEY$: IF A$="" THEN 10
20 PRINT A$
```

- **Remarks:** The key must be down while INKEY$ runs; the ROM scans once and always reads the unshifted key
  value<sup>[v13](#v13)</sup> [ROM 08:5FFF](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L7634). In a program started with DEF, the first INKEY$ may
  return the start key.

#### INPUT
- **Format:** `INPUT [<prompt>{; | ,}]<var>[,[<prompt>{; | ,}]<var>…]` — **Abbr.** `I.` — **See also:** AREAD, INPUT#
- **Purpose:** Reads values from the keyboard. Without a prompt `?` is shown. After `"prompt";` the cursor waits
  after the prompt; after `"prompt",` the prompt disappears at the first key. **ENTER** alone keeps the old value.

```
10 INPUT A
20 INPUT "A=";A
40 INPUT "X=?";X,"Y=?";Y
```

- **Remarks:** **ENTER** alone also skips the rest of the line. In line 40, **ENTER** at `X=?` means that `Y=?` is never
  asked. Where an answer may be left out, give each `INPUT` a line of its own.

#### INPUT#
- **Format:** `INPUT# ["<name>";]<var list>` (tape) · `INPUT #<n>,<var list>` (disk) — **Abbr.** `I.#` — **See also:** PRINT#, OPEN, EOF
- **Purpose:** Reads variables from a data file.
  - **Tape:** reads a file written by `PRINT#` into the listed variables. `D*` fills `D` to `Z` and `A(27)` and up;
    `A(10)*` fills from `A(10)` on; `B(*)` fills the whole array `B`. Simple variables and arrays must exist
    (assign them or `DIM` them first), and their types and string lengths must match the file.
    A value saved from a fixed variable (`A`) can't be read into a simple one (`AB`), or the other way round (ERROR 8).
    What was saved with `D*` must be read with `D*`, and what was saved with `D,E,F` with single names.
  - **Disk:** reads items of the open file `n` (2–7, opened `FOR INPUT`). Variables may be fixed, simple, array
    elements or whole arrays (`B(*)`). Numbers are separated by `,`, space or CR LF; strings by `,` or CR LF; leading
    spaces are skipped, trailing spaces of a string are kept. A string that starts with `"` runs to the next `"`,
    commas included; text behind that is the next item (`"IJ"KL` gives `IJ` and `KL`). A `"` further inside a string is
    ordinary text. `,,` gives an empty item. An item has at most 80 characters; the rest is the next
    item<sup>[v15](#v15)</sup>.

```
INPUT# "DATA1";A,B,X,Y
60 INPUT #2,A$,B(*)
```

- **Remarks:** Tape: if the file has more items than the list, the rest is skipped; if fewer, the computer waits
  for more (press **BRK**). The PC-1403 also reads data files of the PC-1245/1250 series and the PC-1211. Disk: a
  missing simple variable is created [ROM 0A:6B78](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L9660). A list without variables is ERROR 1.

#### INT
- **Format:** `INT <x>` — **Abbr.** none
- **Purpose:** The largest integer not above x. `INT PI` is 3, `INT -2.5` is −3.

---

### K

#### KILL
- **Format:** `KILL "X:<name>.<ext>"` — **Abbr.** `K.` — **See also:** SET, NAME
- **Purpose:** Deletes a disk file.
- **Remarks:** Direct command only. The drive is required; no wild cards. A protected file (`SET … "P"`) cannot be
  deleted. The extension can be left out only when it is blank: `KILL "X:PRO1.BAS"` for a program.

---

### L

#### LEFT$
- **Format:** `LEFT$(<string>,<n>)` — **Abbr.** `LEF.` — **See also:** MID$, RIGHT$
- **Purpose:** The leftmost `n` characters. `LEFT$("ABCDEF",2)` is `"AB"`.

#### LEN
- **Format:** `LEN <string>` — **Abbr.** none
- **Purpose:** Number of characters. `LEN "ABCDEF"` is 6.

#### LET
- **Format:** `[LET] <var>=<expression>[,<var>=<expression>…]` — **Abbr.** `LE.`
- **Purpose:** Assigns a value. `LET` may be left out, except after `THEN`. Number and string types must match
  (use `STR$` and `VAL` to convert).

#### LFILES
- **Format:** `LFILES ["X:[<name>]"]` — **Abbr.** `LF.` — **See also:** FILES
- **Purpose:** Prints the disk directory on the printer (the CE-126P, or a serial printer).
- **Remarks:** Direct command only. Without a printer the command does nothing<sup>[v15](#v15)</sup> [ROM 0A:78CF](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L12183).

#### LIST
- **Format:** `LIST [<line> | "<label>"]` — **Abbr.** `L.` — **See also:** LLIST
- **Purpose:** In PRO mode: shows the program from its first line, from the given line (or the next one that
  exists), or from the labelled line. Then **↑** and **↓** move through the lines.
- **Remarks:** Direct command only. After `MERGE`, `LIST` works in the last merged program; `LIST "label"` searches all
  of them. Ignored when a password is set.

#### LLIST
- **Format:** `LLIST` · `LLIST <line>` · `LLIST <from>,<to>` · `LLIST <from>,` · `LLIST ,<to>` · `LLIST "<label>",` — **Abbr.** `LL.` — **See also:** LIST, LPRINT
- **Purpose:** Prints the program, one line, or a range of lines on the CE-126P (RUN or PRO mode).
- **Remarks:** Direct command only. After `MERGE` it prints the last merged program; use `LLIST "label",` for an
  earlier one. Ignored when a password is set.

#### LN
- **Format:** `LN <x>` — **Abbr.** none — **See also:** LOG, EXP
- **Purpose:** Natural logarithm. `LN 100` is 4.605170186.

#### LOAD
- **Format:** `LOAD "[X: | Y:]<name>[.<ext>]"[,R]` — **Abbr.** `LOA.` — **See also:** SAVE, LOAD M, MERGE, CHAIN
- **Purpose:** Loads a BASIC program from disk, replacing the one in memory. The extension defaults to `.BAS`, the
  drive to X:. `,R` runs it after loading.

```
LOAD "X:TEST"
```

- **Remarks:** Direct command only. Variables are kept unless the larger program needs their space (then all but
  A–Z are cleared). Loading a binary file closes all files. A read error leaves no binary program; an ASCII
  program is loaded up to the line before the error, and an ASCII line without a line number is ERROR 4. A file
  that is not a program is ERROR 9; no drive is ERROR 8 [ROM 0A:6E41](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L10230).

#### LOAD M
- **Format:** `LOAD M "X:<name>[.<ext>]"[,<address>]` — **Abbr.** `LOA.M` — **See also:** SAVE M, CLOAD M, CALL
- **Purpose:** Loads a machine-code file saved with [SAVE M](#save-m), to its own start address or to `address`.
- **Remarks:** Without `address`, a file that has an entry address is started at once (as if by `CALL`)
  <sup>[v16](#v16)</sup> [ROM 0A:74C7](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11442). A file that is not a `SAVE M` file is ERROR 9.

#### LOC
- **Format:** `LOC(<n>)` — **Abbr.** none — **See also:** LOF, EOF
- **Purpose:** Number of 256-byte records read or written since disk file `n` (2–7) was opened.

#### LOF
- **Format:** `LOF(<n>)` — **Abbr.** none — **See also:** LOC, DSKF
- **Purpose:** Size in bytes of the open disk file `n` (2–7).

#### LOG
- **Format:** `LOG <x>` — **Abbr.** `LO.` — **See also:** LN, TEN
- **Purpose:** Logarithm to base 10. `LOG 100` is 2.

#### LPRINT
- **Format:** `LPRINT <item>` · `LPRINT <item>,<item>` · `LPRINT <item>;<item>;…` — **Abbr.** `LP.` — **See also:** PRINT, USING
- **Purpose:** Prints on the CE-126P (24 columns). One item: number right-aligned, string left-aligned. Two items
  with `,`: two 12-column halves. Items with `;`: packed from the left, wrapped after 24 columns (at most 96
  characters). No wait follows.
- **Remarks:** `LPRINT` without an item is ERROR 1; `LPRINT " "` prints an empty line.

---

### M

#### MDF
- **Format:** `MDF <x>` — **Abbr.** `MD.` — **See also:** USING
- **Purpose:** Rounds `x` to the number of decimals of the current `USING` format (`USING` itself truncates).

```
10 USING "###.###"
20 A=MDF(5/9)
30 USING
40 PRINT A              ← shows 0.556
```

- **Remarks:** Rounds half up. Without a `USING` format, or with a format without a decimal point, `x` is kept. A
  value that does not fit the format is ERROR 2<sup>[v14](#v14)</sup> [ROM 08:5060](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L3713).

#### MEM
- **Format:** `MEM` — **Abbr.** `M.`
- **Purpose:** Free bytes in the program/data area. After `CLEAR`, `6878-MEM` (PC-1403) or `31454-MEM` (PC-1403H)
  is the size of the program.

#### MERGE
- **Format:** `MERGE ["<name>"]` (tape) · `MERGE "X:<name>[.<ext>]"` (disk) — **Abbr.** `MER.` — **See also:** CLOAD, CHAIN, [Several programs in memory](#several-programs-in-memory)
- **Purpose:** Loads a program and adds it behind the programs already in memory.
- **Remarks:** Direct command only. If the new program's first line number is above the last line in memory, the
  two become one program; otherwise they stay separate. Only the last merged program can be edited, and `RUN`,
  `RUN line` and `GOTO line` run the last one. A program with a password cannot be merged into a protected
  memory; merging into an unprotected one protects everything.

#### MID$
- **Format:** `MID$(<string>,<start>,<n>)` — **Abbr.** `MI.` — **See also:** LEFT$, RIGHT$
- **Purpose:** `n` characters from position `start` (the first is 1). `MID$("ABCDEF",2,3)` is `"BCD"`.

---

### N

#### NAME
- **Format:** `NAME "X:<old>" AS "[X:]<new>"` — **Abbr.** `NA.` — **See also:** COPY, KILL
- **Purpose:** Renames a disk file.
- **Remarks:** Direct command only. Both names on the same drive; no wild cards; extensions required unless blank.
  It fails when the old file is missing or protected, the new name exists, or either file is open.

#### NEW
- **Format:** `NEW` — **Abbr.** none — **See also:** CLEAR, PASS
- **Purpose:** In PRO mode: erases all programs and all variables. A password-protected program is not erased.
  In RUN mode NEW is ERROR 9.

#### NEXT
- **Format:** `NEXT <var>` — **Abbr.** `N.` — **See also:** FOR … TO … STEP
- **Purpose:** Ends a FOR loop. The variable must be named and match the `FOR`. Program only.

---

### O

#### ON … GOSUB
- **Format:** `ON <k> GOSUB <line>,<line>[,…]` — **Abbr.** `O.` — **See also:** GOSUB
- **Purpose:** Calls the subroutine at the k-th line of the list (`k` is cut to an integer). After its `RETURN`,
  execution continues after the ON statement.
- **Remarks:** Program only. The targets may not contain commas. If `k` is 0, negative or larger than the list,
  no subroutine is called and execution continues after the ON statement<sup>[v2](#v2)</sup> [ROM 08:7298](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L11853).

#### ON … GOTO
- **Format:** `ON <k> GOTO <line>,<line>[,…]` — **Abbr.** `O.` — **See also:** GOTO
- **Purpose:** Jumps to the k-th line of the list.

```
20 ON A GOTO 100,200,300
```

- **Remarks:** Program only. Out of range: as `ON … GOSUB`<sup>[v2](#v2)</sup>. The line must end right after the
  last target<sup>[v1](#v1)</sup>.

#### OPEN
- **Format:** `OPEN "X:<name>[.<ext>]" FOR INPUT | OUTPUT | APPEND AS #<n>` — **Abbr.** `OP.` — **See also:** CLOSE, PRINT#, INPUT#, EOF
- **Purpose:** Opens a disk data file under number `n` (2–7): `INPUT` reads an existing file, `OUTPUT` creates a new
  one (an old file of that name is replaced), `APPEND` writes behind the end of an existing file.

```
10 OPEN "X:SCORES.DAT" FOR OUTPUT AS #2
20 PRINT #2,A,B
30 CLOSE #2
```

- **Remarks:** The drive is required; `n` is a single digit, not an expression. The extension is not added
  automatically. Errors: the file is missing (INPUT, APPEND), protected (OUTPUT, APPEND), or `n` already in use
  [ROM 0A:7B12](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L12658).

---

### P

#### PASS
- **Format:** `PASS "<password>"` — **Abbr.** `PA.` — **See also:** CSAVE, NEW
- **Purpose:** Sets or removes a password (up to 7 characters; more are ignored). A protected program cannot be
  listed, edited, saved, deleted with `NEW` or `DELETE`, or renumbered. `PASS` with the same password removes the
  protection.
- **Remarks:** Direct command only; ERROR 1 when there is no program, ERROR 9 for a wrong password. Do not use a
  keyword as a password. Anything after the closing quote is wrong: `PASS "ABC":A=1` is ERROR 1.
  `PASS "<password>";` (with a `;` after the quote) also sets a **machine lock** (FF00 bit 0) that `PASS` cannot
  remove: from then on `RUN`, `CLOAD`, `CLOAD M`, `CSAVE M` and `CLEAR` in a program give ERROR 1, and `LOAD` and
  `SAVE` do nothing<sup>[v7](#v7)</sup> [ROM 0B:7887](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0B.asm#L13884).

#### PAUSE
- **Format:** as [PRINT](#print) — **Abbr.** `PAU.` — **See also:** PRINT, WAIT
- **Purpose:** Like `PRINT`, but shows the output for about 0.85 s and continues without waiting for **ENTER** or the
  `WAIT` time. `PRINT=LPRINT` does not redirect it. Program only.

#### PEEK
- **Format:** `PEEK <address>` — **Abbr.** `PE.` — **See also:** POKE, CALL
- **Purpose:** The byte at `address` (0–65535).
- **Remarks:** At 4000–7FFF PEEK reads ROM bank 08. The CPU ROM (0000–1FFF) cannot be read: PEEK returns
  INT(address/256) there.

#### PI
- **Format:** `PI` — **Abbr.** none
- **Purpose:** π = 3.141592654. Same as the π key (SHIFT EXP).

#### POKE
- **Format:** `POKE <address>,<byte>[,<byte>…]` — **Abbr.** `POK.` — **See also:** PEEK, CALL
- **Purpose:** Writes the bytes to `address`, `address+1`, …

```
POKE &FF01,&30,&E8
```

- **Remarks:** Values 0–255, addresses 0–65535 (else ERROR 3). Writes to ROM have no effect. A wrong POKE into
  the system RAM can hang the machine until it is reset.

#### POL
- **Format:** `POL(<x>,<y>)` — **Abbr.** `PO.` — **See also:** REC
- **Purpose:** Rectangular to polar coordinates: the distance goes to `Y`, the angle (current unit) to `Z`; the
  result shown is the distance. `POL(3,4)` sets Y = 5, Z = 53.13010235 (DEGREE).

#### PRINT
- **Format:** `PRINT <item>` · `PRINT <item>,<item>` · `PRINT <item>;<item>[;…]` · `PRINT USING "<mask>";<item>…` · `PRINT=LPRINT` · `PRINT=PRINT` — **Abbr.** `P.` — **See also:** PAUSE, LPRINT, USING, WAIT
- **Purpose:** Shows values on the display, then waits for **ENTER** (or the `WAIT` time).
  - One item: a number right-aligned, a string left-aligned.
  - Two items with `,`: two 12-column halves, each number right-aligned and each string left-aligned in its half;
    longer numbers lose low digits, longer strings are cut to 12.
  - Items with `;`: packed from the left with no spaces.
  - `PRINT=LPRINT` sends all later `PRINT` output to the printer; `PRINT=PRINT` and `RUN` restore the display.

```
10 A=123: B=456: X$="ABCDEF"
20 PRINT X$,B          ← shows ABCDEF              456.
30 PRINT A;B           ← shows 123.456.
```

- **Remarks:** At most 24 characters are visible. A `;` at the end of the list is ERROR 1.

#### PRINT#
- **Format:** `PRINT# ["<name>";]<var list>` (tape) · `PRINT #<n>,<item>[{, | ;}<item>…]` (disk) — **Abbr.** `P.#` — **See also:** INPUT#, OPEN
- **Purpose:** Writes data to a file.
  - **Tape:** saves variables under an optional name. `A`, `X$`, `A(26)`: single fixed variables; `C*`: from `C` to
    `Z` and on into `A(27)`…; `AB`, `XY$`: simple variables; `B(*)`: a whole array. Single array elements cannot be
    saved.
  - **Disk:** writes text to file `n` (opened `FOR OUTPUT` or `APPEND`). Without a separator after the last item the
    line ends with CR LF. A `,` after an item writes it into a 20-character field (numbers right-aligned, strings
    left-aligned); a `;` writes it with no space. Numbers are written as sign (space if positive), digits and a
    trailing space. `B(*)` writes all elements, each followed by CR LF.

```
PRINT# "DATA1";A,B,X,Y
20 PRINT #2,A$;",";B
```

- **Remarks:** Variables, simple variables and arrays must exist before `PRINT#` (else ERROR 3). Disk: write strings
  with a separator between them (`PRINT #2,A$;",";B$`), or they run together and cannot be read back separately.

---

### R

#### RADIAN
- **Format:** `RADIAN` — **Abbr.** `RAD.` — **See also:** DEGREE, GRAD
- **Purpose:** Sets the angle unit to radians. `ASN 1` is then 1.570796327.

#### RANDOM
- **Format:** `RANDOM` — **Abbr.** `RA.` — **See also:** RND
- **Purpose:** Sets a new random seed. Without it, `RND` gives the same sequence after each power-on.

#### RCP
- **Format:** `RCP <x>` — **Abbr.** `RC.`
- **Purpose:** Reciprocal 1/x. `RCP 5` is 0.2.

#### READ
- **Format:** `READ <var>[,<var>…]` — **Abbr.** `REA.` — **See also:** DATA, RESTORE
- **Purpose:** Assigns the next `DATA` values to the variables, in program order. No more data is ERROR 5. Program only.

```
10 DIM B(10)
20 FOR I=1 TO 10: READ B(I): NEXT I
30 DATA 10,20,30,40,50,60,70,80,90,100
```

#### REC
- **Format:** `REC(<r>,<angle>)` — **Abbr.** none — **See also:** POL
- **Purpose:** Polar to rectangular coordinates: x goes to `Y`, y to `Z`. `REC(7,60)` sets Y = 3.5, Z = 6.062177826
  (DEGREE).

#### REM
- **Format:** `REM <text>` — **Abbr.** none
- **Purpose:** A comment to the end of the line. The text is stored as typed. Program only.

#### RENUM
- **Format:** `RENUM [<new>][,[<old>][,<step>]]` — **Abbr.** `REN.` — **See also:** DELETE
- **Purpose:** In PRO mode: renumbers the lines from line `old` (default: the first line) so that it becomes `new`
  (default 10), in steps of `step` (default 10). Line numbers after `GOTO`, `GOSUB`, `THEN`, `ON … GOTO/GOSUB`,
  `RESTORE` and so on are changed to match.

```
RENUM
RENUM 100,50,10
```

- **Remarks:** Direct command in PRO mode only. A computed target (`GOTO 2*A`) is ERROR 9 and stops RENUM: turn such
  a line into a `REM` first. RENUM cannot change the order of lines (`RENUM 15,30` with lines 10, 20, 30 is
  ERROR 9). It needs 4 bytes per line as a work area; `CLEAR` may free enough. While one `*` shows at the right,
  **BRK** cancels and leaves the program unchanged; with `**` it can no longer be stopped. The full error list is in
  [Errors of RENUM](PC-1403-Error-Codes.md#errors-of-renum).

#### RESTORE
- **Format:** `RESTORE [<line> | "<label>"]` — **Abbr.** `RES.` — **See also:** READ, DATA
- **Purpose:** Resets the `DATA` pointer to the first `DATA` of the program, or of the given line.
- **Remarks:** Program only. Line `n` must exist (else ERROR 4), and the next `READ` starts with the `DATA` of line
  `n` itself (or the first DATA line after it)<sup>[v3](#v3)</sup> [ROM 08:740D](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12271).

#### RETURN
- **Format:** `RETURN` — **Abbr.** `RE.` — **See also:** GOSUB
- **Purpose:** Returns from a subroutine to the statement after the `GOSUB`. Without a `GOSUB` it is ERROR 5.
- **Remarks:** Program only. Nothing may follow `RETURN` on its line<sup>[v1](#v1)</sup>.

#### RIGHT$
- **Format:** `RIGHT$(<string>,<n>)` — **Abbr.** `RI.` — **See also:** LEFT$, MID$
- **Purpose:** The rightmost `n` characters. `RIGHT$("ABCDEF",3)` is `"DEF"`.

#### RND
- **Format:** `RND <x>` — **Abbr.** `RN.` — **See also:** RANDOM
- **Purpose:** A random number: for 0 ≤ x < 1, a value 0 ≤ r < 1; for an integer x ≥ 1, an integer 1 … x; for a
  non-integer x ≥ 1, an integer 1 … the next integer above x.

#### ROT
- **Format:** `<x> ROT <n>` — **Abbr.** `RO.` — **See also:** CUR, SQR
- **Purpose:** The n-th root of x. `125 ROT 3` is 5. It binds like `^`.

#### RUN
- **Format:** `RUN [<line> | "<label>"]` — **Abbr.** `R.` — **See also:** GOTO, CONT
- **Purpose:** Runs the program from its first line or from the given line. Before it starts, `RUN` clears all
  variables except `A`–`Z`, resets `WAIT`, `USING` and `PRINT=LPRINT`, sets the `DATA` pointer to the first DATA,
  clears the FOR and GOSUB stacks and closes all disk files.
- **Remarks:** Direct command only. After `MERGE`, `RUN` and `RUN line` run the last merged program; `RUN "label"`
  searches all programs.

---

### S

#### SAVE
- **Format:** `SAVE "[X: | Y:]<name>[.<ext>]"[,A]` — **Abbr.** `SA.` — **See also:** LOAD, SAVE M
- **Purpose:** Saves the program to disk: in the compact binary (tokenized) form, or with `,A` as ASCII text that
  other computers can read. The extension defaults to `.BAS`, the drive to X:.

```
SAVE "X:TEST"
```

- **Remarks:** An existing file is replaced, unless it is protected (error). Saves the last merged program block. A
  binary save closes all files. A protected or empty program is not saved, without an error
  [ROM 0A:729B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11031). A disk side holds at most 48 files.

#### SAVE M
- **Format:** `SAVE M "X:<name>[.<ext>]",<start>,<end>[,<entry>]` — **Abbr.** `SA.M` — **See also:** LOAD M, CSAVE M
- **Purpose:** Saves the memory from `start` to `end` to disk as a machine-code file. With `entry`, `LOAD M` starts
  the code at that address after loading<sup>[v16](#v16)</sup>.
- **Remarks:** `end` below `start` is ERROR 9, an address out of range ERROR 3. With a BASIC password nothing is
  saved [ROM 0A:7633](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11687).

#### SET
- **Format:** `SET "X:<name>.<ext>","P"` · `SET "X:<name>.<ext>"," "` — **Abbr.** `SE.` — **See also:** KILL, FILES
- **Purpose:** Protects a disk file (`"P"`) against deletion and overwriting, or removes the protection (`" "`).
  Wild cards are allowed, but the extension must be given.
- **Remarks:** Direct command only. The attribute must be a literal upper-case `"P"` or `" "`. An open file cannot
  be changed [ROM 0A:7D15](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L13090).

#### SGN
- **Format:** `SGN <x>` — **Abbr.** `SG.`
- **Purpose:** 1 for positive x, 0 for zero, −1 for negative x.

#### SIN
- **Format:** `SIN <angle>` — **Abbr.** `SI.` — **See also:** COS, TAN
- **Purpose:** Sine, in the current angle unit. `SIN 30` is 0.5 in DEGREE mode.

#### SQR
- **Format:** `SQR <x>` — **Abbr.** `SQ.` — **See also:** SQU, CUR
- **Purpose:** Square root, same as the √ key. `SQR 4` is 2.

#### SQU
- **Format:** `SQU <x>` — **Abbr.** none
- **Purpose:** Square. `SQU 3` is 9.

#### STOP
- **Format:** `STOP` — **Abbr.** `S.` — **See also:** CONT, END
- **Purpose:** Halts the program with `BREAK IN n`. `CONT` continues. Program only.

#### STR$
- **Format:** `STR$ <x>` — **Abbr.** `STR.` — **See also:** VAL
- **Purpose:** The number as a string. `STR$ 1.59` is `"1.59"`.

---

### T

#### TAN
- **Format:** `TAN <angle>` — **Abbr.** `TA.` — **See also:** SIN, COS
- **Purpose:** Tangent, in the current angle unit. `TAN 45` is 1 in DEGREE mode.

#### TEN
- **Format:** `TEN <x>` — **Abbr.** `TE.` — **See also:** LOG, EXP
- **Purpose:** 10 to the power x. `TEN 3` is 1000.

#### TROFF
- **Format:** `TROFF` — **Abbr.** `TROF.` — **See also:** TRON
- **Purpose:** Ends trace mode.

#### TRON
- **Format:** `TRON` — **Abbr.** `TR.` — **See also:** TROFF
- **Purpose:** Trace mode for debugging: the program stops and shows the line number; **↓** continues, **↑** shows
  the statement just executed. `TROFF` ends it.
- **Remarks:** It stops at the end of each line and after each jump, not at every `:` within a line<sup>[v4](#v4)</sup>
  [ROM 08:7470](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12400).

---

### U

#### USING
- **Format:** `USING ["<mask>"]` · as a clause: `PRINT USING "<mask>";…`, `PAUSE USING …`, `LPRINT USING …` — **Abbr.** `U.` — **See also:** MDF, [Formatting output](#formatting-output)
- **Purpose:** Sets the output format for all following `PRINT`, `PAUSE` and `LPRINT` output, until it is replaced.
  `USING` alone cancels it; `RUN` cancels it too. The formats for numbers and strings are
  replaced separately, see [Formatting output](#formatting-output).

```
10 USING "####.##"
20 PRINT 2.547          ← shows    2.54 (7 columns)
```

---

### V

#### VAL
- **Format:** `VAL <string>` — **Abbr.** `V.` — **See also:** STR$
- **Purpose:** The number written in the string. `VAL "1.59"` is 1.59. Reading stops at the first character that
  is not a digit, sign, point or `E`; a string that does not start with a number gives 0.
- **Remarks:** Spaces and any number of leading `+` and `-` are skipped; an odd count of `-` makes the value negative
  (`VAL "--5"` is 5)<sup>[v12](#v12)</sup> [ROM 08:4E1C](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L3161).

---

### W

#### WAIT
- **Format:** `WAIT [<n>]` — **Abbr.** `W.` — **See also:** PRINT, PAUSE
- **Purpose:** After `WAIT n`, `PRINT` shows its output for n/59 s and continues (n = 0–65535; 59 ≈ 1 s, 65535 ≈ 19
  min). `WAIT` alone restores the normal wait for **ENTER**. A value above 65535 is ERROR 3.

---

### X

#### XOR
See [AND / OR / NOT / XOR](#and--or--not--xor).

---
</content>

## Formatting output

`USING` sets a mask for `PRINT`, `PAUSE` and `LPRINT`. The mask may be a string constant or a string variable,
and it stays in force until it is replaced or until `RUN`.

| Character | Meaning |
|-----------|---------|
| `#` | One digit position. The number is right-aligned in the field. **One `#` is taken by the sign**, even for positive numbers: `"####"` holds −999 … 999. At most 11 `#` count for the integer part. |
| `.` | Decimal point. Missing decimals are filled with zeros; extra decimals are **cut, not rounded** (use [MDF](#mdf) to round). |
| `^` | Scientific notation: `#` and `.` before it give the mantissa. Use two `#` before the point (sign and one digit) and up to 9 after it. The smallest field is `"##^"` (`2E 99`), the largest `"##.#########^"`. |
| `&` | One character of a string field. The string is left-aligned, padded with spaces or cut. |

| Statement | Display (field between brackets) |
|-----------|------------------------------|
| `USING "####": PRINT 25` | `[  25]` |
| `USING "####": PRINT -350` | `[-350]` |
| `USING "####": PRINT 1000` | ERROR 7 |
| `USING "####.##": PRINT 2.547` | `[   2.54]` |
| `USING "###.##^": PRINT -365.278` | `[-3.65E 02]` |
| `USING "&&&&&&": PRINT "ABCDEFGHI"` | `[ABCDEF]` |
| `PRINT USING "###.##&&";25;"CR"` | `[ 25.00CR]` |

* A mask can hold several fields. Each switch between `#` and `&` characters starts the field for the next item:
  `"###.##&&"` is a number field followed by a string field.
* A numeric mask is ignored for a string, and a string mask for a number.
* The formats for numbers and for strings are kept separately. After `USING "##.##"` and `PRINT USING "&&&";"ABCDE"`,
  `PRINT 5` still shows `5.00`, and `PRINT 100` is ERROR 7. `USING` alone removes both.
* With `PRINT A,B` each number has only 12 columns. Decimals that don't fit are dropped without an error: after
  `USING "#######.######"`, `PRINT 1.23456,2.5` shows `1.2345` and `2.5000`.
* A value that does not fit is ERROR 7. A malformed mask (another character, or `#`, `.`, `^` in a wrong order)
  is ERROR 1 when the `USING` statement runs<sup>[v11](#v11)</sup>.

---

## Several programs in memory

`MERGE` adds a program from tape or disk behind those already in memory. The program blocks then behave as
follows:

* If the first line of the added program is above the last line in memory, the two form one program.
  Otherwise they are separate blocks, possibly with the same line numbers.
* `RUN`, `RUN line` and `GOTO line` run the **last** block. `RUN "label"`, `GOTO "label"` and DEF + key look
  for the label in the last block first, then in the others from the first one on.
* Only the last block can be edited (`LIST`, new lines, `DELETE`). Give each program a label before merging the
  next.
* `LIST` shows the last block; `LIST "label"` and `LLIST "label",` reach the others.

```
CLOAD "PRO-1"
MERGE "PRO-2"
MERGE "PRO-3"
```

---

## Cassette and printer (CE-126P)

The CE-126P printer/cassette interface plugs into the 11-pin port. It prints 24 columns on paper and connects a
cassette recorder (gray plug to EAR, black plug to MIC, the small plug to REM for the remote control).

### Commands

| Task | Command |
|------|---------|
| Save / load / verify a program | [CSAVE](#csave) · [CLOAD](#cload) · [CLOAD?](#cload-1) |
| Add a program to the one in memory | [MERGE](#merge) |
| Load and run the next program from a program | [CHAIN](#chain) |
| Save / load variables | [PRINT#](#print-1) · [INPUT#](#input-1) |
| Save / load machine code | [CSAVE M](#csave-m) · [CLOAD M](#cload-m) |
| Print | [LPRINT](#lprint) · [LLIST](#llist) · `PRINT=LPRINT` |

### Practical notes

* Use the same recorder for saving and loading. Set the volume and tone so that `CLOAD?` passes after every
  save.
* A load without a name takes the next file of the right kind. A load with a name skips other files until the
  name is found; if it never comes, the computer keeps searching: press **BRK**.
* An asterisk at the right of the display shows that a file is being loaded or verified.
* Tape names have up to 7 characters.
* ERROR 8 during a load is a checksum error. After a failed `CLOAD` or `CHAIN` the program in memory is invalid.

### Tape files

All files start with a leader tone of about 8 s, then an ID byte and a name block. The PC-1403 writes and reads
these IDs [ROM 0A:5BF0](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L6342):

| ID | Written by | Read by | After the name block |
|----|-----------|---------|----------------------|
| 70 | `CSAVE` | `CLOAD`, `CLOAD?`, `MERGE`, `CHAIN` | the program in 120-byte blocks with checksums, ending FF FF |
| 71 | `CSAVE` with a password | as 70 | a password block, then the program |
| 74 | `PRINT#` | `INPUT#` | one block per variable item, each with a 5-byte label |
| 76 | `CSAVE M` | `CLOAD M` | an address header, then the bytes in 120-byte blocks, ending FF FF |

`CLOAD`, `MERGE` and `CHAIN` also take the program files of the older PC-1245/1250/1251 series (IDs 20, 21) and
of the PC-1211 (80) and convert them; `INPUT#` takes their data files (24 and 8F)<sup>[v9](#v9)</sup>. The bytes go at
about 26 ms each, so a 6 KB program takes about 2½ minutes.

The `CSAVE M` header is 8 bytes: 4 bytes that the ROM never sets (they hold whatever the last calculation left in
a work register), the start address (high, low), and the length − 1 (high, low). Other programs that read PC-1403
tapes must not expect zeros in the first four bytes [ROM 0A:5734](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L5324). The full byte-level format
is in PC-1403-Ref, [`Shared/Tape-Format.md`](https://github.com/tinue/PC-1403-Ref/blob/main/Shared/Tape-Format.md).

### Programs from other models

Programs of the PC-1210/1211, PC-1245/1246/1247, PC-1250/1251, PC-1260/1261, PC-1350, PC-1401/1402, PC-1450,
PC-1460 and PC-2500 run on the PC-1403 with small changes. Check them before use: the PC-1403 shows 24 characters,
so `PRINT` layouts and `USING` masks may need changes, and `POKE`/`CALL` programs written for other models must not
be run (they can lock the keyboard). Tapes of the PC-1210, PC-1245 and PC-1250 series can be read, but these models
cannot read PC-1403 tapes. A tape of such a model that holds several merged programs must be loaded one program at a
time with `MERGE`.

---

## Machine code from BASIC

`PEEK`, `POKE` and `CALL` give access to the whole 64 KB address space; `CSAVE M`/`CLOAD M` and `SAVE M`/`LOAD M`
move machine code to and from tape and disk. The CPU is the SC61860; its instruction set and the ROM entry points
are documented in PC-1403-Ref.

### Memory map

| Address | PC-1403 | PC-1403H |
|---------|---------|----------|
| 0000–1FFF | CPU ROM (PEEK gives INT(address/256)) | same |
| 3000–30BF | display RAM and ROM scratch (image at 3100–31BF) | same |
| 3A00, 3C00, 3E00 | 11-pin port, ROM bank latch, key strobes | same |
| 4000–7FFF | ROM, four banks of 16 KB (08–0B) | same |
| 8000–DFFF | images of E000–FFFF | RAM |
| E000 / 8000 | small system RAM (48 bytes) | at 8000 |
| E030 / 8030 | start of BASIC (pointer FF01–FF02) | 8030 |
| up to FB0F | program and variables (6878 / 31454 bytes) | same |
| FB10–FBDF | fixed variables, Z at FB10 … A at FBD8 | same |
| FBE0–FFFF | system RAM | same |

Useful system addresses:

| Address | Content |
|---------|---------|
| FF01–FF02 | start of BASIC (low, high) |
| FF03–FF04 | end of BASIC |
| FF05–FF06 | start of the last merged program block |
| FF12 | `PRINT=LPRINT` flag (8 on, 0 off) |
| FF14 bit 5 | password set |
| FF57 bit 2 | CE-126P found |
| 3098–309F | RND seed |

A fixed variable `X` or `X$` takes 8 bytes at `&FDE0 - 8*ASC "X"` (64992 − 8·ASC). A number is stored as 8 bytes
of BCD: exponent, sign and a 10-digit mantissa.

### Reserving room for machine code

Move the start of BASIC up, then clear the program area. On a PC-1403, to free E030–E82F (2 KB):

1. In RUN mode type `POKE &FF01,&30,&E8` and press **ENTER**.
2. Switch to PRO mode, type `NEW` and press **ENTER**.

`MEM` drops from 6878 to 4830. On a PC-1403H the same 2 KB is `POKE &FF01,&30,&88` (frees 8030–882F). The two
steps must be separate entries: `POKE …: NEW` on one line is ERROR 1, and `NEW` works only in PRO mode.

### Calling machine code

* `CALL address` jumps to the routine; it ends with `RTN` (37). It runs with ROM bank 0B at 4000–7FFF and must return
  with bank 0B<sup>[v8](#v8)</sup>.
* To call a routine in another ROM bank, save the value at 3C00, write the bank number (08–0B) to 3C00, call, and
  write the saved value back. `CALL &1FD0` in the CPU ROM does this itself.
* Leave the interpreter's work registers in internal RAM 30–3F and the BASIC system RAM (FBE0–FFFF) as you
  found them.

### Saving and loading code

```
CSAVE M "SND";&E030,&E1FF          ← tape: name, start, end
CLOAD M "SND"                      ← back to E030
CLOAD M "SND";&E100                ← or to another address
SAVE M "X:SND.BIN",&E030,&E1FF,&E030   ← disk, with an entry address
LOAD M "X:SND.BIN"                 ← loads and starts at E030
LOAD M "X:SND.BIN",&E100           ← loads to E100, does not start
```

Neither `CLOAD M` nor `LOAD M` protects the system: code loaded over the system RAM or the BASIC program
destroys it.

---

## The CE-140F disk drive

The CE-140F is a 2.5-inch pocket disk drive on the 11-pin port; the CE-126P can be plugged in behind it. Each side
of a disk holds 62464 bytes in 512-byte sectors and up to 48 files. A new disk must be formatted with `INIT`. The
same drive serves the PC-1360, PC-1425 and PC-1460; data files and ASCII programs (`SAVE …,A`) can be exchanged
with all of them, binary programs with the PC-1425 and PC-1460. The PC-1403 has the full set of disk commands
built in<sup>[v15](#v15)</sup>:

| Task | Command |
|------|---------|
| Format | [INIT](#init) |
| Directory, free space | [FILES](#files) · [LFILES](#lfiles) · [DSKF](#dskf) |
| Programs | [SAVE](#save) · [LOAD](#load) · [MERGE](#merge) · [CHAIN](#chain) |
| Machine code | [SAVE M](#save-m) · [LOAD M](#load-m) |
| Data files | [OPEN](#open) · [PRINT#](#print-1) · [INPUT#](#input-1) · [CLOSE](#close) · [EOF](#eof) · [LOC](#loc) · [LOF](#lof) |
| File management | [COPY](#copy) · [NAME](#name) · [KILL](#kill) · [SET](#set) |

### File names

A file is written `"X:NAME.EXT"`: drive, file name of up to 8 characters, and an extension of up to 3 characters.
Allowed characters are `A`–`Z`, `a`–`z`, `0`–`9` and `# $ % & ' ( ) - @`; longer names are cut. The drive is `X:`;
`Y:` names a second disk in the same drive, which `COPY` uses to copy between two disks.

* `LOAD`, `SAVE` and `MERGE` assume `X:` and `.BAS` when they are left out. `OPEN`, `KILL`, `SET` and `NAME`
  need the drive, and the extension when it is not blank.
* Wild cards: `*` stands for any number of characters, `?` for one. `FILES`, `LFILES`, `COPY` and `SET` accept them;
  `"X:*.BAS"` is every program. A character after `*` is ignored (`"A*Z.*"` = `"A*.*"`).

### Data files

Up to six files are open at once, numbered 2–7. A typical write and read:

```
10 OPEN "X:A.DAT" FOR OUTPUT AS #2
20 PRINT #2,123,456,789
30 CLOSE
40 OPEN "X:A.DAT" FOR INPUT AS #2
50 INPUT #2,A,B
60 X=EOF(2)              ← 0: data left
70 INPUT #2,C
80 Y=EOF(2)              ← 1: all read
90 CLOSE: END
```

Files are text. `PRINT #n` writes a number as sign (space if positive), digits and a trailing space. An item followed
by `,` fills a 20-character field, by `;` nothing; the end of the list writes CR LF. `INPUT #n` separates numbers at
`,`, space or CR LF and strings at `,` or CR LF.

### When something goes wrong

Without a drive, most disk commands give ERROR 8; `CLOSE`, `SAVE`, `RUN` and `END` end quietly. Most refusals of the drive (file
missing, file open, protected, disk full) give ERROR 1. See
[Errors of the CE-140F disk drive](PC-1403-Error-Codes.md#errors-of-the-ce-140f-disk-drive).

---

## Character codes

The PC-1403 uses ASCII for codes 32–126 (space, digits, upper- and lower-case letters and symbols). Lower case is
typed with **SML**. Further codes used by the keyboard: FB is π, FC is √. `CHR$` of a code that has no character
is ERROR 9. The full chart with the special characters is in Appendix B of the operation manual.

---

## Not yet verified

The items below are read from the ROM disassembly but have not yet been tried on a PC-1403. Where they differ from
the operation manual, the manual is the less likely to be right, but each should be confirmed before it is relied
on. Each item names the ROM place and a test.

<a id="v1"></a>
**v1 — GOTO, ON … GOTO and RETURN end the line.** In a running program the CR must follow the target of `GOTO` and
`ON … GOTO`, and `RETURN`: `10 GOTO 30:END` is ERROR 1. `GOSUB` may be followed by `:`.
[ROM 08:7321](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12024) [ROM 08:730B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L11970) [ROM 08:7338](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12046).
*Test:* `10 GOTO 30:END`, `30 PRINT 1`, RUN; then `10 GOSUB 30:END`, `30 RETURN:END`.

<a id="v2"></a>
**v2 — ON with k out of range continues after the statement**, not on the next line as the manual says.
[ROM 08:7298](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L11853). *Test:* `10 ON 5 GOTO 100,200:PRINT "X"` must print X.

<a id="v3"></a>
**v3 — RESTORE n and DATA.** Line n must exist (else ERROR 4) and READ starts at line n itself; the manual says the first
DATA line after n. Only a DATA at the start of a line (after an optional label) is found.
[ROM 08:740D](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12271) [ROM 08:7392](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12161). *Test:* `RESTORE 30` with DATA in line 30; `RESTORE 25`
with no line 25; `20 A=1:DATA 5`.

<a id="v4"></a>
**v4 — TRON stops per line**, at each line end and after each jump, not after each statement.
[ROM 08:7470](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L12400). *Test:* TRON with `10 A=1:B=2:C=3`.

<a id="v5"></a>
**v5 — DELETE works in the last merged block only.** Also, when the bytes behind the deleted range (including the end
mark) are an exact multiple of 256, the ROM moves 256 bytes too many and the end pointer FF03 ends 256 bytes too high.
[ROM 08:77C6](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L13289). *Test:* DELETE after MERGE; DELETE with a 256-byte remainder, then `PEEK &FF03`, `&FF04`.

<a id="v6"></a>
**v6 — Direct-only and program-only keywords.** The permission bits in the keyword table make the listed keywords
ERROR 1 in the wrong place. Unlike the manual, `CSAVE` is also allowed in a program.
[ROM 08:66D3](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L9205) [ROM 08:67BE](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L9411). *Test:* `10 MERGE`, `10 CSAVE "A"`, a direct `CHAIN`.

<a id="v7"></a>
**v7 — The machine lock of `PASS "w";`.** A `;` after the password sets FF00 bit 0, which blocks `RUN`, `CLOAD`,
`CLOAD M`, `CSAVE M`, `CLEAR` in a program and the disk `LOAD`/`SAVE`, and which `PASS` cannot remove (ERROR 9). How
to remove it, short of a full reset, is not known.
[ROM 0B:7887](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0B.asm#L13884) [ROM 0A:5734](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L5324) [ROM 0A:4705](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L1826).
*Test (emulator first):* `PASS "AB";`, `PEEK &FF00`, `RUN`, `PASS "AB"`.

<a id="v8"></a>
**v8 — The ROM bank during CALL** is 0B, and user code must return with 0B selected.
[ROM 0B:7937](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0B.asm#L14055). *Test:* `CALL` a routine `LIDP 3C00; LDD; LIDP addr; STD; RTN`, then PEEK addr.

<a id="v9"></a>
**v9 — Tape reading details.** `CLOAD`, `MERGE`, `CHAIN` and `INPUT#` accept old-series and PC-1211 files.
`CLOAD M` does not check the target address and stops reading after the last byte (the end mark and the last block's
checksum are not read).
[ROM 0A:5836](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L5554) [ROM 0A:5DE5](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L6819). *Test:* load a PC-1251 and a PC-1211 recording;
`CLOAD M` of a file with a damaged last block.

<a id="v10"></a>
**v10 — HEX and DECI.** `HEX` shows up to 10 hex digits, negative numbers as 40-bit two's complement, and the result is
turned back into its value when used further. A variable or a negative number needs parentheses.
`DECI` followed by hex digits reads them like `&`.
[ROM 08:4A47](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L1825) [ROM 08:5CBA](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L6849) [ROM 08:5227](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L4191).
*Test:* `PRINT HEX 255`, `PRINT HEX(-1)`, `PRINT HEX 255+1`, `PRINT DECI FF`.

<a id="v11"></a>
**v11 — A bad USING mask is ERROR 1**, not ERROR 7 as the manual says; ERROR 7 is only a value that does not fit.
[ROM 09:52C4](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK09.asm#L3849) [ROM 09:515A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK09.asm#L3554). *Test:* `USING "##X"`, `USING "&#&"`.

<a id="v12"></a>
**v12 — VAL skips signs:** blanks and any number of leading `+` and `-` are skipped, an odd count of `-` makes the value
negative. [ROM 08:4E1C](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L3161). *Test:* `VAL "--5"`, `VAL " -+-3"`.

<a id="v13"></a>
**v13 — INKEY$ reads the key held at that moment**, once, without debouncing, and always as the unshifted key.
[ROM 08:5FFF](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L7634). *Test:* a loop printing `ASC INKEY$` while SHIFT + a key is held.

<a id="v14"></a>
**v14 — MDF rounding.** MDF rounds half up to the decimals of the USING format, keeps x when the format has no point,
and gives ERROR 2 when the value does not fit the format or would need more than 10 digits.
[ROM 08:5060](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L3713). *Test:* `USING "##.##"` with `MDF 2.345`, `MDF 99.999`, `MDF 1E10`.

<a id="v15"></a>
**v15 — The CE-140F commands.** Syntax, defaults and errors of all disk commands (`OPEN` … `SET`, `EOF`, `LOC`, `LOF`,
`DSKF`, `SAVE M`, `LOAD M`, `LFILES`) are taken from the CE-140F manual and the PC-1403 ROM; most have not been
run on a PC-1403 with a drive. Checked on a PC-1403H with a CE-140F: `OPEN` for input and output, `CLOSE`, `PRINT #n`,
`INPUT #n`, `EOF` and `LOF` (1 for an empty file: its end mark `&1A` counts). How `INPUT #n` splits items comes from
that test, which showed their number and lengths; the manual says instead that text after a `"` inside a string is
ignored. Without a drive, `LOAD "A"` gives ERROR 8 and `CLOSE` and `SAVE "A"` end quietly
(checked in an emulator).
[ROM 0A:6E41](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L10230) … [ROM 0A:7E6B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L13406). *Test:* the other commands with a CE-140F.

<a id="v16"></a>
**v16 — SAVE M entry address and LOAD M auto-start.** `SAVE M` stores an optional entry address; `LOAD M` without an
address calls it after loading when it is not zero.
[ROM 0A:7633](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11687) [ROM 0A:74C7](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11442). *Test:* `SAVE M` a routine that beeps, then `LOAD M`.

---

## See also

- [PC-1403 Command Index](PC-1403-Command-Index.md) · [PC-1403 Error Codes](PC-1403-Error-Codes.md) · [Keyword Tokens, table `Pc140x`](Keyword-Tokens.md#table-pc140x-pc-1401-pc-1402-pc-1403-pc-1403h-and-pc-1421-basic) (rows tagged `1403`)
- [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM): the PC-1403 ROM dumps and their commented disassembly.
- [PC-1403-Ref](https://github.com/tinue/PC-1403-Ref): hardware and firmware reference for the SC61860 pocket
  computers (memory maps, system RAM, ROM routines, tape and 11-pin formats).
- [PC-1401/1402/1421 BASIC Reference](PC-1401-BASIC-Reference.md): the sister machines with a 16-character display.
- [PC-1500 BASIC Reference](PC-1500-BASIC-Reference.md) · [PC-1600 BASIC Reference](PC-1600-BASIC-Reference.md)
