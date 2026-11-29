# Sharp BASIC Keyword Tokens

→ [README](README.md) · [PC-1500 Command Index](PC-1500-Command-Index.md) · [PC-1600 Command Index](PC-1600-Command-Index.md)

Every BASIC keyword of the Sharp PC-1500 (with CE-150 and CE-158) and PC-1600, with its keyboard
abbreviation and the 2-byte token code the ROM stores in a program line. In program memory, a
keyword is stored as its two code bytes, high byte first: `PRINT` is `F0 97`.

**Abbreviation:** the shortest prefix the ROM accepts when it is followed by a dot (`P.` for
`PRINT`). An empty cell means the keyword has no shorter form.

**Kind:** `Statement`, `Function`, `Operator`, or `Modifier` (a clause word such as `THEN` or
`STEP` that only appears inside a statement).

## Machine-readable

[sharpdx / `sde`](https://github.com/tinue/Sharp-Data-Exchange) builds its tokenizer and
de-tokenizer from this file. A change to a table below changes what `sde` produces. The build
checks these rules and fails with the line number when one is broken:

* A table starts with a heading ``## Table `Id`: title``. `Id` is a name made of letters and digits.
* Each row has 5 columns: **Keyword** and **Abbrev** in backticks (Abbrev may be empty, and must be
  a prefix of Keyword), **Code** as 4 hex digits, **Kind** as one of the four kinds above, and
  free-text **Notes**.
* No keyword name or code appears twice in one table. The row order is kept.
* The **Sets** table names the tables each machine uses. When two tables in a set have the same
  name or code, the one listed later wins.
* Anything else in the file (like this text) is ignored.

To add a BASIC dialect, add a table and a row in the Sets table.

## Sets

| Set | Tables, in lookup order (later wins) |
|-----|--------------------------------------|
| `PC1500_SET` | `Pc1500`, `Ce150`, `Ce158` |
| `PC1600_SET` | `Ce150`, `Ce158`, `Pc1600` |

## Table `Pc1500`: PC-1500 core BASIC

The built-in BASIC of the PC-1500 and PC-1500A (Tandy PC-2).

Sources: keyword names and abbreviations from the *Sharp PC-1500 Technical Reference Manual*, page 115;
token codes from the ROM token table at `$C054`. The CE-150 and CE-158 keywords are in their own tables
below, although the PC-1500 accepts them once the peripheral is attached.

95 keywords.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `ABS` | `AB` | F170 | Function |  |
| `ACS` | `AC` | F174 | Function |  |
| `ASC` |  | F160 | Function |  |
| `ASN` | `AS` | F173 | Function |  |
| `ATN` | `AT` | F175 | Function |  |
| `CHR$` | `CH` | F163 | Function |  |
| `COS` |  | F17E | Function |  |
| `DEG` |  | F165 | Function |  |
| `DMS` | `DM` | F166 | Function |  |
| `ERL` |  | F053 | Function |  |
| `ERN` |  | F052 | Function |  |
| `EXP` | `EX` | F178 | Function |  |
| `INKEY$` | `INK` | F15C | Function |  |
| `INT` |  | F171 | Function |  |
| `LEFT$` | `LEF` | F17A | Function |  |
| `LEN` |  | F164 | Function |  |
| `LN` |  | F176 | Function |  |
| `LOG` | `LO` | F177 | Function |  |
| `MEM` | `M` | F158 | Function |  |
| `MID$` | `MI` | F17B | Function |  |
| `PEEK` |  | F16F | Function |  |
| `PEEK#` | `PE` | F16E | Function |  |
| `PI` |  | F15D | Function |  |
| `POINT` | `POI` | F168 | Function |  |
| `RIGHT$` | `RI` | F172 | Function |  |
| `RND` | `RN` | F17C | Function |  |
| `SGN` | `SG` | F179 | Function |  |
| `SIN` | `SI` | F17D | Function |  |
| `SPACE$` |  | F061 | Function |  |
| `SQR` | `SQ` | F16B | Function |  |
| `STATUS` | `STA` | F167 | Function |  |
| `STR$` | `STR` | F161 | Function |  |
| `TAN` | `TA` | F17F | Function |  |
| `TIME` | `TI` | F15B | Function |  |
| `VAL` | `V` | F162 | Function |  |
| `AREAD` | `A` | F180 | Statement |  |
| `ARUN` | `ARU` | F181 | Statement |  |
| `BEEP` | `B` | F182 | Statement |  |
| `BREAK` |  | F0B3 | Statement |  |
| `CALL` | `CA` | F18A | Statement |  |
| `CHAIN` | `CHA` | F0B2 | Statement |  |
| `CLEAR` | `CL` | F187 | Statement |  |
| `CLOAD` | `CLO` | F089 | Statement |  |
| `CLS` |  | F088 | Statement |  |
| `CONSOLE` |  | F0B1 | Statement |  |
| `CONT` | `C` | F183 | Statement |  |
| `CSAVE` | `CS` | F095 | Statement |  |
| `CURSOR` | `CU` | F084 | Statement |  |
| `DATA` | `DA` | F18D | Statement |  |
| `DEGREE` | `DE` | F18C | Statement |  |
| `DIM` | `D` | F18B | Statement |  |
| `END` | `E` | F18E | Statement |  |
| `ERROR` | `ER` | F1B4 | Statement |  |
| `FEED` |  | F0B0 | Statement |  |
| `FOR` | `F` | F1A5 | Statement |  |
| `GOSUB` | `GOS` | F194 | Statement |  |
| `GOTO` | `G` | F192 | Statement |  |
| `GRAD` | `GR` | F186 | Statement |  |
| `IF` |  | F196 | Statement |  |
| `INPUT` | `I` | F091 | Statement |  |
| `LET` | `LE` | F198 | Statement |  |
| `LF` |  | F0B6 | Statement |  |
| `LIST` | `L` | F090 | Statement |  |
| `LOCK` | `LOC` | F1B5 | Statement |  |
| `MERGE` | `MER` | F08F | Statement |  |
| `NEW` |  | F19B | Statement |  |
| `NEXT` | `N` | F19A | Statement |  |
| `OFF` |  | F19E | Statement |  |
| `ON` | `O` | F19C | Statement |  |
| `OPN` |  | F19D | Statement |  |
| `PAUSE` | `PA` | F1A2 | Statement |  |
| `POKE` |  | F1A1 | Statement |  |
| `POKE#` | `PO` | F1A0 | Statement |  |
| `PRINT` | `P` | F097 | Statement |  |
| `RADIAN` | `RAD` | F1AA | Statement |  |
| `RANDOM` | `RA` | F1A8 | Statement |  |
| `READ` | `REA` | F1A6 | Statement |  |
| `REM` |  | F1AB | Statement |  |
| `RESTORE` | `RES` | F1A7 | Statement |  |
| `RETURN` | `RE` | F199 | Statement |  |
| `RUN` | `R` | F1A4 | Statement |  |
| `STOP` | `S` | F1AC | Statement |  |
| `TAB` |  | F0BB | Statement |  |
| `TROFF` | `TROF` | F1B0 | Statement |  |
| `TRON` | `TR` | F1AF | Statement |  |
| `UNLOCK` | `UN` | F1B6 | Statement |  |
| `USING` | `U` | F085 | Statement |  |
| `WAIT` | `W` | F1B3 | Statement |  |
| `ZONE` |  | F0B4 | Statement |  |
| `AND` | `AN` | F150 | Operator |  |
| `NOT` | `NO` | F16D | Operator |  |
| `OR` |  | F151 | Operator |  |
| `STEP` | `STE` | F1AD | Modifier |  |
| `THEN` | `T` | F1AE | Modifier |  |
| `TO` |  | F1B1 | Modifier |  |

## Table `Ce150`: CE-150 printer/plotter and cassette interface

Keywords added by the CE-150 color printer/plotter and cassette interface.

Source: *Sharp PC-1500 Technical Reference Manual*.

14 keywords.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `COLOR` | `COL` | F0B5 | Statement |  |
| `CSIZE` | `CSI` | E680 | Statement |  |
| `GCURSOR` | `GCU` | F093 | Statement |  |
| `GLCURSOR` | `GL` | E682 | Statement |  |
| `GPRINT` | `GP` | F09F | Statement |  |
| `GRAPH` | `GRAP` | E681 | Statement |  |
| `LCURSOR` | `LCU` | E683 | Statement |  |
| `LINE` | `LIN` | F0B7 | Statement |  |
| `LLIST` | `LL` | F0B8 | Statement |  |
| `LPRINT` | `LP` | F0B9 | Statement |  |
| `RLINE` | `RL` | F0BA | Statement |  |
| `ROTATE` | `RO` | E685 | Statement |  |
| `SORGN` | `SO` | E684 | Statement |  |
| `TEXT` | `TEX` | E686 | Statement |  |

## Table `Ce158`: CE-158 RS-232C/parallel interface

Keywords added by the CE-158 RS-232C and parallel interface.

Source: *Sharp PC-1500 Technical Reference Manual*. `PROTOCOL` is not documented there, but it is in
the ROM and the CE-158 firmware uses it.

13 keywords.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `COM$` |  | E858 | Function |  |
| `DEV$` |  | E857 | Function |  |
| `INSTAT` |  | E859 | Function |  |
| `OUTSTAT` |  | E880 | Function |  |
| `RINKEY$` |  | E85A | Function |  |
| `DTE` |  | E884 | Statement |  |
| `PROTOCOL` |  | E881 | Statement | Not in the Technical Reference Manual, but present in the ROM and used by the CE-158 firmware. |
| `RMT` | `RM` | E7A9 | Statement |  |
| `SETCOM` |  | E882 | Statement |  |
| `SETDEV` |  | E886 | Statement |  |
| `TERMINAL` |  | E883 | Statement |  |
| `TEST` | `TE` | F0BC | Statement |  |
| `TRANSMIT` |  | E885 | Statement |  |

## Table `Pc1600`: PC-1600 native BASIC

The built-in BASIC of the PC-1600. Most keywords match the PC-1500, but some have different codes,
and many file, communication and graphics keywords are new. The table is complete on its own: it also
lists keywords that share a name (but not a code) with the PC-1500.

Sources: *Sharp PC-1600 Technical Reference Manual*, pages 157 ff.; codes cross-checked against
SharpCommunicator's `SharpPc1600BasicKeywords`.

* **Abbreviations:** the available manuals don't document PC-1600 abbreviations, so none are listed.
* **`MODE`** (F2B3): the source material spelled it `MOOE`. The ROM token table (P2-B6 B6DEH, NEW and
  OLD revision) settles it.
* **`WIDTH`** (F087) is left out: the NEW ROM has it only masked (`W\0DTH`), the OLD ROM not at all,
  so it can't be typed on a real PC-1600.
* **`PROTOCOL`** is not a PC-1600 keyword. It is a CE-158 keyword that only exists when a CE-158 is
  attached, so it is left out here.
* **`PEEK`, `PEEK#`, `POKE`, `CALL`** have their own PC-1600 codes. The PC-1500 codes for them tokenize
  as `XPEEK`, `XPEEK#`, `XPOKE` and `XCALL`.
* **`LCURSOR`:** the PC-1600 Technical Reference Manual says that a PC-1500 program loaded onto a
  PC-1600 has its keywords rewritten to the PC-1600 equivalents, except `LCURSOR`, which has to be
  renamed to `TAB` by hand: the PC-1500 code (E683, shared with the CE-150) doesn't work as `LCURSOR`
  on a plain PC-1600. So `LCURSOR` tokenizes only to the PC-1600 code F0A5. E683 is not in this table;
  in the PC-1600 set it still comes from the CE-150 table and detokenizes as `LCURSOR`, even though it
  won't run.

186 keywords.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `ABS` |  | F170 | Function |  |
| `ACS` |  | F174 | Function |  |
| `AIN` |  | F25A | Function |  |
| `ALARM$` |  | F25C | Function |  |
| `ASC` |  | F160 | Function |  |
| `ASN` |  | F173 | Function |  |
| `ATN` |  | F175 | Function |  |
| `CHR$` |  | F163 | Function |  |
| `COM$` |  | E858 | Function | Native to the PC-1600's built-in serial port; same code as CE-158 `COM$`. Listed again so the PC-1600 table is complete on its own. |
| `COS` |  | F17E | Function |  |
| `DATE$` |  | F257 | Function |  |
| `DEG` |  | F165 | Function |  |
| `DEV$` |  | E857 | Function | Native to the PC-1600's built-in serial port; same code as CE-158 `DEV$`. Listed again so the PC-1600 table is complete on its own. |
| `DMS` |  | F166 | Function |  |
| `DSKF` |  | F274 | Function |  |
| `EOF` |  | F271 | Function |  |
| `ERL` |  | F053 | Function |  |
| `ERN` |  | F052 | Function |  |
| `EXP` |  | F178 | Function |  |
| `HEX$` |  | F265 | Function |  |
| `INKEY$` |  | F15C | Function |  |
| `INP` |  | F266 | Function |  |
| `INSTAT` |  | E859 | Function |  |
| `INSTR` |  | F267 | Function |  |
| `INT` |  | F171 | Function |  |
| `KBUFF$` |  | F284 | Function |  |
| `KEYSTAT` |  | F286 | Function |  |
| `LEFT$` |  | F17A | Function |  |
| `LEN` |  | F164 | Function |  |
| `LN` |  | F176 | Function |  |
| `LOC` |  | F272 | Function |  |
| `LOG` |  | F177 | Function |  |
| `LOF` |  | F273 | Function |  |
| `MEM` |  | F158 | Function |  |
| `MID$` |  | F17B | Function |  |
| `OUTSTAT` |  | E880 | Function |  |
| `PEEK` |  | F26D | Function |  |
| `PEEK#` |  | F26E | Function |  |
| `PI` |  | F15D | Function |  |
| `POINT` |  | F168 | Function |  |
| `RCVSTAT` |  | F2A4 | Function |  |
| `RIGHT$` |  | F172 | Function |  |
| `RINKEY$` |  | E85A | Function |  |
| `RND` |  | F17C | Function |  |
| `RXD$` |  | F256 | Function |  |
| `SGN` |  | F179 | Function |  |
| `SIN` |  | F17D | Function |  |
| `SNDSTAT` |  | F2A2 | Function |  |
| `SPACE$` |  | F061 | Function |  |
| `SQR` |  | F16B | Function |  |
| `STATUS` |  | F167 | Function |  |
| `STR$` |  | F161 | Function |  |
| `TAN` |  | F17F | Function |  |
| `TIME` |  | F15B | Function |  |
| `TIME$` |  | F258 | Function |  |
| `VAL` |  | F162 | Function |  |
| `WAKE$` |  | F261 | Function |  |
| `XPEEK` |  | F16F | Function | PC-1500 `PEEK` code. The PC-1600 `PEEK` above has its own code. |
| `XPEEK#` |  | F16E | Function | PC-1500 `PEEK#` code. The PC-1600 `PEEK#` above has its own code. |
| `ADIN` |  | F280 | Statement |  |
| `AOFF` |  | F2BC | Statement |  |
| `AREAD` |  | F180 | Statement |  |
| `ARUN` |  | F181 | Statement |  |
| `AUTO` |  | F2B6 | Statement |  |
| `BEEP` |  | F182 | Statement |  |
| `BLOAD` |  | F290 | Statement |  |
| `BREAK` |  | F0B3 | Statement |  |
| `BSAVE` |  | F291 | Statement |  |
| `CALL` |  | F282 | Statement |  |
| `CHAIN` |  | F0B2 | Statement |  |
| `CLEAR` |  | F187 | Statement |  |
| `CLOAD` |  | F089 | Statement |  |
| `CLOSE` |  | F292 | Statement |  |
| `CLS` |  | F088 | Statement |  |
| `COLOR` |  | F0B5 | Statement |  |
| `COM` |  | F2A3 | Statement |  |
| `CONSOLE` |  | F0B1 | Statement |  |
| `CONT` |  | F183 | Statement |  |
| `COPY` |  | F293 | Statement |  |
| `CSAVE` |  | F095 | Statement |  |
| `CSIZE` |  | E680 | Statement |  |
| `CURSOR` |  | F084 | Statement |  |
| `DATA` |  | F18D | Statement |  |
| `DEGREE` |  | F18C | Statement |  |
| `DELETE` |  | F2B9 | Statement |  |
| `DIM` |  | F18B | Statement |  |
| `DTE` |  | E884 | Statement |  |
| `END` |  | F18E | Statement |  |
| `ERASE` |  | F2B7 | Statement |  |
| `ERROR` |  | F1B4 | Statement |  |
| `FEED` |  | F0B0 | Statement |  |
| `FILES` |  | F098 | Statement |  |
| `FOR` |  | F1A5 | Statement |  |
| `GCURSOR` |  | F093 | Statement |  |
| `GLCURSOR` |  | E682 | Statement |  |
| `GOSUB` |  | F194 | Statement |  |
| `GOTO` |  | F192 | Statement |  |
| `GPRINT` |  | F09F | Statement |  |
| `GRAD` |  | F186 | Statement |  |
| `GRAPH` |  | E681 | Statement |  |
| `IF` |  | F196 | Statement |  |
| `INIT` |  | F294 | Statement |  |
| `INPUT` |  | F091 | Statement |  |
| `KEY` |  | F285 | Statement |  |
| `KILL` |  | F287 | Statement |  |
| `LCURSOR` |  | F0A5 | Statement | PC-1600 native code. CE-150 `LCURSOR` is E683, see the table notes. |
| `LET` |  | F198 | Statement |  |
| `LF` |  | F0B6 | Statement |  |
| `LFILES` |  | F0A0 | Statement |  |
| `LINE` |  | F099 | Statement | Different code from CE-150 `LINE` (F0B7). |
| `LIST` |  | F090 | Statement |  |
| `LLINE` |  | F0B7 | Statement |  |
| `LLIST` |  | F0B8 | Statement |  |
| `LOAD` |  | F295 | Statement |  |
| `LOCK` |  | F1B5 | Statement |  |
| `LPRINT` |  | F0B9 | Statement |  |
| `MAXFILES` |  | F288 | Statement |  |
| `MERGE` |  | F08F | Statement |  |
| `MODE` |  | F2B3 | Statement | Older sources spell it `MOOE`; the ROM token table settles it. |
| `NAME` |  | F297 | Statement |  |
| `NEW` |  | F19B | Statement |  |
| `NEXT` |  | F19A | Statement |  |
| `OFF` |  | F19E | Statement |  |
| `ON` |  | F19C | Statement |  |
| `OPEN` |  | F296 | Statement |  |
| `OPN` |  | F19D | Statement |  |
| `OUT` |  | F28A | Statement |  |
| `PAPER` |  | E381 | Statement |  |
| `PASS` |  | F2B8 | Statement |  |
| `PAUSE` |  | F1A2 | Statement |  |
| `PCONSOLE` |  | F2B1 | Statement |  |
| `PHONE` |  | F2A0 | Statement |  |
| `PITCH` |  | F0A4 | Statement |  |
| `POKE` |  | F28C | Statement |  |
| `POWER` |  | F28B | Statement |  |
| `PRESET` |  | F09A | Statement |  |
| `PRINT` |  | F097 | Statement |  |
| `PSET` |  | F09B | Statement |  |
| `PZONE` |  | F2B4 | Statement |  |
| `RADIAN` |  | F1AA | Statement |  |
| `RANDOM` |  | F1A8 | Statement |  |
| `READ` |  | F1A6 | Statement |  |
| `REM` |  | F1AB | Statement |  |
| `RENUM` |  | F2B5 | Statement |  |
| `RESTORE` |  | F1A7 | Statement |  |
| `RESUME` |  | F28D | Statement |  |
| `RETI` |  | F28E | Statement |  |
| `RETURN` |  | F199 | Statement |  |
| `RLINE` |  | F0BA | Statement |  |
| `RMT` |  | E7A9 | Statement |  |
| `ROTATE` |  | E685 | Statement |  |
| `RUN` |  | F1A4 | Statement |  |
| `SAVE` |  | F299 | Statement |  |
| `SET` |  | F298 | Statement |  |
| `SETCOM` |  | E882 | Statement |  |
| `SETDEV` |  | E886 | Statement |  |
| `SNDBRK` |  | F2A1 | Statement |  |
| `SORGN` |  | E684 | Statement |  |
| `STOP` |  | F1AC | Statement |  |
| `TAB` |  | F0BB | Statement |  |
| `TERMINAL` |  | E883 | Statement |  |
| `TEST` |  | F0BC | Statement |  |
| `TEXT` |  | E686 | Statement |  |
| `TITLE` |  | F2BA | Statement |  |
| `TRANSMIT` |  | E885 | Statement |  |
| `TROFF` |  | F1B0 | Statement |  |
| `TRON` |  | F1AF | Statement |  |
| `UNLOCK` |  | F1B6 | Statement |  |
| `USING` |  | F085 | Statement |  |
| `WAIT` |  | F1B3 | Statement |  |
| `XCALL` |  | F18A | Statement | PC-1500 `CALL` code. The PC-1600 `CALL` (F282) has its own code. |
| `XPOKE` |  | F1A1 | Statement | PC-1500 `POKE` code. The PC-1600 `POKE` (F28C) has its own code. |
| `XPOKE#` |  | F1A0 | Statement | PC-1500 `POKE#` code. The PC-1600 has no native `POKE#`. |
| `ZONE` |  | F0B4 | Statement |  |
| `AND` |  | F150 | Operator |  |
| `MOD` |  | F250 | Operator |  |
| `NOT` |  | F16D | Operator |  |
| `OR` |  | F151 | Operator |  |
| `XOR` |  | F251 | Operator |  |
| `APPEND` |  | F2BF | Modifier |  |
| `AS` |  | F2BD | Modifier |  |
| `ELSE` |  | F283 | Modifier |  |
| `OUTPUT` |  | F2BE | Modifier |  |
| `STEP` |  | F1AD | Modifier |  |
| `THEN` |  | F1AE | Modifier |  |
| `TO` |  | F1B1 | Modifier |  |
