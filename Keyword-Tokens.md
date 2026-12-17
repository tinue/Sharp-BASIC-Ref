# Sharp BASIC Keyword Tokens

→ [README](README.md) · [PC-1500 Command Index](PC-1500-Command-Index.md) · [PC-1600 Command Index](PC-1600-Command-Index.md) · [PC-1403 Command Index](PC-1403-Command-Index.md) · [PC-1401/1402/1421 Command Index](PC-1401-Command-Index.md)

Every BASIC keyword of the Sharp PC-1500 (with CE-150 and CE-158), PC-1600, PC-1403/1403H, PC-1401/1402,
PC-1421 and PC-1360, with its keyboard abbreviation and the token code the ROM stores in a program line. The PC-1500 and PC-1600
store every keyword as two code bytes, high byte first: `PRINT` is `F0 97`. The PC-1403 stores most
keywords as one byte (`PRINT` is `DE`) and the keywords of its second table as two bytes, the prefix
`EF` first (`RENUM` is `EF A8`). The PC-1401 and PC-1402 store every keyword as one byte, with the
PC-1403's codes; so does the PC-1421, except for `MDF`, and it adds codes of its own. The PC-1360 stores every
keyword as two bytes, the prefix `FE` first (`PRINT` is `FE 60`).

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
  a prefix of Keyword), **Code** as 2 or 4 hex digits, **Kind** as one of the four kinds above, and
  free-text **Notes**. **Code** is the bytes the ROM stores in a program line: a one-byte token as 2
  digits, a two-byte token (prefix first) as 4.
* No keyword name or code appears twice in one table. The row order is kept.
* The **Sets** table names the tables each machine uses. When two tables in a set have the same
  name or code, the one listed later wins.
* Anything else in the file (like this text) is ignored.

To add a BASIC dialect, add a table and a row in the Sets table.

`sde` pins this file as a submodule: a change takes effect there when `sde` moves its pin.

## Sets

| Set | Tables, in lookup order (later wins) |
|-----|--------------------------------------|
| `PC1500_SET` | `Pc1500`, `Ce150`, `Ce158` |
| `PC1600_SET` | `Ce150`, `Ce158`, `Pc1600` |
| `PC1403_SET` | `Pc1403` |
| `PC1401_SET` | `Pc1401` |
| `PC1421_SET` | `Pc1421` |
| `PC1360_SET` | `Pc1360` |
| `PC1360K_SET` | `Pc1360`, `Pc1360K` |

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

## Table `Pc1403`: PC-1403 and PC-1403H BASIC

The built-in BASIC of the PC-1403 and PC-1403H. Both use the same ROMs. The PC-1403 keeps two keyword
tables in ROM bank 08: the main table (97 keywords, one-byte tokens 80–E5) and a second table (17
keywords) whose tokens are stored behind the prefix `EF`. The rows below are in the ROM's table order:
first the main table, then the second one. The order decides the abbreviations.

Sources: names, codes and order from the keyword tables [ROM 08:446E](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L1346) and
[ROM 08:485A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L1525) (PC-1403-Ref, `PC-140x/PC-140x-BASIC.md` § Keyword tables and
abbreviations); the `EF` prefix from the tokenizer [ROM 08:6F9B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L11102); codes cross-checked
against PC-1403-Ref `Shared/data/tokens-new.csv` and `tokens-new-ef.csv` (no difference); the
PC-1403-only words from those files; every abbreviation and every shorter prefix typed in the Calc-U-1403
emulator on a PC-1403H (194 prefixes, each followed by a dot, read back with `LIST`), and the stored bytes
of `REN.:P.:X.:MD.` read with `PEEK` (`EF A8`, `DE`, `EF A1`, `80`).

114 keywords.

* **Abbreviations:** the tokenizer [ROM 08:6E0E](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L10763) looks up the first letter in a
  per-letter index, then tries the entries of that letter in table order, the main table first and the
  second table only when no main entry matches. A dot takes the first entry whose name starts with the
  letters typed so far. So `D.` is `DIM`, `DE.` is `DEGREE` (not `DEG` or `DELETE`), `CO.` is `CONT`,
  `RE.` is `RETURN` (`REN.` is `RENUM`), and `S.` is `STOP`. Letters without a main entry go straight
  to the second table: `K.` is `KILL`, `X.` is `XOR`. The emulator gives the same keyword for every one
  of the 194 prefixes.
* **No longest match:** a keyword is taken as soon as its whole name has matched, whatever follows, and
  spaces inside a keyword are skipped. `TOTAL` is stored as `TO` + `TAL`, `P R I N T` as `PRINT`, and
  `AS N` as `ASN`.
* **Kind:** the length byte's high nibble does not give the kind (`COS` and `SIN` differ there). The
  statement dispatcher [ROM 08:668B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK08.asm#L9159) takes main tokens 80–AF and `EF` tokens 80–A7 as
  expression words, the rest as statements. Of the statements, the ones whose handler is 0D77 (ERROR 1
  when they start a statement: `TO`, `STEP`, `THEN`, `OUTPUT`, `APPEND`, `AS`) are modifiers. Of the
  expression words, `AND`, `OR`, `NOT` and `ROT` are operators by the operation manual's operator table,
  `XOR` by its name; the others are functions.
* **PC-1403 only:** not in the PC-1401/1402 ROM.
* **`OPEN`, `CLOSE`, `SAVE`, `LOAD`:** the commands of the CE-140F disk drive (the PC-1460's serial-port
  versions are in the ROM, but no keyword reaches them) [ROM 0A:7B12](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L12658)
  [ROM 0A:7BF8](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L12819) [ROM 0A:729B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L11031) [ROM 0A:6E41](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK0A.asm#L10230). Schulze
  (*PC-1403/PC-1404 System- und Programmbuch*, printed page 228) writes that most of them are blocked with
  error messages: that is what they do without a drive. In the emulator `OPEN`, `SAVE` and `LOAD` typed
  alone give ERROR 1 and `LOAD "A"` ERROR 8 (no drive), but `CLOSE` and `SAVE "A"` end without an error.
* **Second table:** only `DELETE` and `RENUM` are in the operation manual. `XOR` is an operator; the other
  words are CE-140F disk commands and functions, read from the ROM and not yet run with a drive.

Each keyword is described in the [PC-1403 BASIC Reference](PC-1403-BASIC-Reference.md#command-dictionary).

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `AREAD` | `A` | E1 | Statement |  |
| `AND` | `AN` | A1 | Operator |  |
| `ABS` | `AB` | 99 | Function |  |
| `ATN` | `AT` | 9F | Function |  |
| `ASN` | `AS` | 9D | Function |  |
| `ACS` | `AC` | 9E | Function |  |
| `ASC` |  | A4 | Function |  |
| `AHS` | `AH` | 8D | Function |  |
| `AHC` |  | 8E | Function |  |
| `AHT` |  | 8F | Function |  |
| `BEEP` | `B` | C4 | Statement |  |
| `CONT` | `C` | B2 | Statement |  |
| `CLEAR` | `CL` | C9 | Statement |  |
| `CLOAD` | `CLO` | B7 | Statement |  |
| `CSAVE` | `CS` | B6 | Statement |  |
| `COS` |  | 96 | Function | `CO.` is `CONT` |
| `CHR$` | `CH` | A8 | Function |  |
| `CLOSE` | `CLOS` | BC | Statement | PC-1403 only; CE-140F disk |
| `CUR` | `CU` | 89 | Function |  |
| `CALL` | `CA` | CC | Statement |  |
| `CHAIN` | `CHA` | E5 | Statement | PC-1403 only |
| `DIM` | `D` | CB | Statement |  |
| `DEGREE` | `DE` | C1 | Statement |  |
| `DEG` |  | 9B | Function | `DE.` is `DEGREE` |
| `DMS` | `DM` | 9C | Function |  |
| `DECI` | `DEC` | 84 | Function |  |
| `DATA` | `DA` | DC | Statement |  |
| `END` | `E` | D8 | Statement |  |
| `EXP` | `EX` | 93 | Function |  |
| `FOR` | `F` | D5 | Statement |  |
| `FACT` | `FA` | 90 | Function |  |
| `GOTO` | `G` | C6 | Statement |  |
| `GOSUB` | `GOS` | E0 | Statement |  |
| `GRAD` | `GR` | C3 | Statement |  |
| `HEX` | `H` | 85 | Function |  |
| `HSN` | `HS` | 8A | Function |  |
| `HCS` | `HC` | 8B | Function |  |
| `HTN` | `HT` | 8C | Function |  |
| `INPUT` | `I` | DF | Statement |  |
| `IF` |  | D4 | Statement |  |
| `INT` |  | 98 | Function |  |
| `INKEY$` | `INK` | AD | Function |  |
| `LIST` | `L` | B4 | Statement |  |
| `LLIST` | `LL` | B5 | Statement |  |
| `LPRINT` | `LP` | E2 | Statement |  |
| `LOG` | `LO` | 92 | Function |  |
| `LN` |  | 91 | Function |  |
| `LOAD` | `LOA` | BE | Statement | PC-1403 only; CE-140F disk |
| `LET` | `LE` | D6 | Statement |  |
| `LEN` |  | A6 | Function |  |
| `LEFT$` | `LEF` | AB | Function |  |
| `MEM` | `M` | AF | Function |  |
| `MID$` | `MI` | AA | Function |  |
| `MERGE` | `MER` | B8 | Statement | PC-1403 only |
| `MDF` | `MD` | 80 | Function | PC-1403 only |
| `NEXT` | `N` | D9 | Statement |  |
| `NOT` | `NO` | A3 | Operator |  |
| `NEW` |  | B1 | Statement |  |
| `ON` | `O` | D3 | Statement |  |
| `OPEN` | `OP` | BB | Statement | PC-1403 only; CE-140F disk |
| `OR` |  | A2 | Operator |  |
| `PRINT` | `P` | DE | Statement |  |
| `PASS` | `PA` | B3 | Statement |  |
| `PI` |  | AE | Function |  |
| `POL` | `PO` | 82 | Function |  |
| `PEEK` | `PE` | A7 | Function |  |
| `POKE` | `POK` | CD | Statement |  |
| `PAUSE` | `PAU` | DD | Statement |  |
| `RUN` | `R` | B0 | Statement |  |
| `RETURN` | `RE` | E3 | Statement |  |
| `READ` | `REA` | DB | Statement |  |
| `RESTORE` | `RES` | E4 | Statement |  |
| `RND` | `RN` | A0 | Function |  |
| `RANDOM` | `RA` | C0 | Statement |  |
| `RIGHT$` | `RI` | AC | Function |  |
| `RADIAN` | `RAD` | C2 | Statement |  |
| `REM` |  | D7 | Statement |  |
| `REC` |  | 81 | Function |  |
| `ROT` | `RO` | 83 | Operator | binary: `x ROT n` is the n-th root of x |
| `RCP` | `RC` | 87 | Function |  |
| `STOP` | `S` | DA | Statement |  |
| `SQR` | `SQ` | 94 | Function |  |
| `SIN` | `SI` | 95 | Function |  |
| `SGN` | `SG` | 9A | Function |  |
| `STR$` | `STR` | A9 | Function |  |
| `SAVE` | `SA` | BD | Statement | PC-1403 only; CE-140F disk |
| `STEP` | `STE` | D1 | Modifier |  |
| `SQU` |  | 88 | Function |  |
| `THEN` | `T` | D2 | Modifier |  |
| `TAN` | `TA` | 97 | Function |  |
| `TRON` | `TR` | C7 | Statement |  |
| `TROFF` | `TROF` | C8 | Statement |  |
| `TO` |  | D0 | Modifier |  |
| `TEN` | `TE` | 86 | Function |  |
| `USING` | `U` | CA | Statement |  |
| `VAL` | `V` | A5 | Function |  |
| `WAIT` | `W` | C5 | Statement |  |
| `APPEND` | `AP` | EFE1 | Modifier | PC-1403 only; part of `OPEN` |
| `AS` |  | EFE2 | Modifier | PC-1403 only; part of `OPEN` and `NAME`; `AS.` is `ASN`, and `AS N` with a space is `ASN` too |
| `COPY` | `COP` | EFB6 | Statement | PC-1403 only; CE-140F disk |
| `DSKF` | `DS` | EF81 | Function | PC-1403 only; CE-140F disk |
| `DELETE` | `DEL` | EFA9 | Statement | PC-1403 only; `DE.` is `DEGREE` |
| `EOF` | `EO` | EF80 | Function | PC-1403 only; CE-140F disk |
| `FILES` | `FI` | EFB0 | Statement | PC-1403 only; CE-140F disk |
| `INIT` | `INI` | EFB2 | Statement | PC-1403 only; CE-140F disk |
| `KILL` | `K` | EFB3 | Statement | PC-1403 only; CE-140F disk |
| `LOF` |  | EF82 | Function | PC-1403 only; CE-140F disk |
| `LOC` |  | EF83 | Function | PC-1403 only; CE-140F disk |
| `LFILES` | `LF` | EFB1 | Statement | PC-1403 only; CE-140F disk |
| `NAME` | `NA` | EFB4 | Statement | PC-1403 only; CE-140F disk |
| `OUTPUT` | `OU` | EFE0 | Modifier | PC-1403 only; part of `OPEN` |
| `RENUM` | `REN` | EFA8 | Statement | PC-1403 only; `RE.` is `RETURN` |
| `SET` | `SE` | EFB5 | Statement | PC-1403 only; CE-140F disk |
| `XOR` | `X` | EFA1 | Operator | PC-1403 only; `5 XOR 3` gives 6 in the emulator |

## Table `Pc1401`: PC-1401 and PC-1402 BASIC

The built-in BASIC of the PC-1401 and PC-1402 (the later ROM; both use the same ROMs). Its keyword table
holds 90 keywords, one-byte tokens 81–E4, in the PC-1403's order and with its codes: it is the PC-1403's
main table without `MDF`, `MERGE`, `OPEN`, `CLOSE`, `SAVE`, `LOAD` and `CHAIN`, and there is no second
table (no `EF` tokens). The rules of the PC-1403's table (abbreviations, no longest match, kinds) hold
here too; the abbreviations come out the same.

Sources: names, codes and order from the keyword table at AA91–AD40 of the BASIC ROM
([`dumps/pc1401/sc613256.d30`](https://github.com/tinue/PC-1403-ROM/tree/main/dumps/pc1401), offset 2A91), compared with the PC-1403's
table entry by entry; every prefix of every keyword with a dot (150) typed in the Calc-U-1403 emulator
on a PC-1401 and read back with `LIST`.

90 keywords.

Each keyword is described in the [PC-1401/1402/1421 BASIC Reference](PC-1401-BASIC-Reference.md#command-dictionary).

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `AREAD` | `A` | E1 | Statement |  |
| `AND` | `AN` | A1 | Operator |  |
| `ABS` | `AB` | 99 | Function |  |
| `ATN` | `AT` | 9F | Function |  |
| `ASN` | `AS` | 9D | Function |  |
| `ACS` | `AC` | 9E | Function |  |
| `ASC` |  | A4 | Function |  |
| `AHS` | `AH` | 8D | Function |  |
| `AHC` |  | 8E | Function |  |
| `AHT` |  | 8F | Function |  |
| `BEEP` | `B` | C4 | Statement |  |
| `CONT` | `C` | B2 | Statement |  |
| `CLEAR` | `CL` | C9 | Statement |  |
| `CLOAD` | `CLO` | B7 | Statement |  |
| `CSAVE` | `CS` | B6 | Statement |  |
| `COS` |  | 96 | Function | `CO.` is `CONT` |
| `CHR$` | `CH` | A8 | Function |  |
| `CUR` | `CU` | 89 | Function |  |
| `CALL` | `CA` | CC | Statement |  |
| `DIM` | `D` | CB | Statement |  |
| `DEGREE` | `DE` | C1 | Statement |  |
| `DEG` |  | 9B | Function | `DE.` is `DEGREE` |
| `DMS` | `DM` | 9C | Function |  |
| `DECI` | `DEC` | 84 | Function |  |
| `DATA` | `DA` | DC | Statement |  |
| `END` | `E` | D8 | Statement |  |
| `EXP` | `EX` | 93 | Function |  |
| `FOR` | `F` | D5 | Statement |  |
| `FACT` | `FA` | 90 | Function |  |
| `GOTO` | `G` | C6 | Statement |  |
| `GOSUB` | `GOS` | E0 | Statement |  |
| `GRAD` | `GR` | C3 | Statement |  |
| `HEX` | `H` | 85 | Function |  |
| `HSN` | `HS` | 8A | Function |  |
| `HCS` | `HC` | 8B | Function |  |
| `HTN` | `HT` | 8C | Function |  |
| `INPUT` | `I` | DF | Statement |  |
| `IF` |  | D4 | Statement |  |
| `INT` |  | 98 | Function |  |
| `INKEY$` | `INK` | AD | Function |  |
| `LIST` | `L` | B4 | Statement |  |
| `LLIST` | `LL` | B5 | Statement |  |
| `LPRINT` | `LP` | E2 | Statement |  |
| `LOG` | `LO` | 92 | Function |  |
| `LN` |  | 91 | Function |  |
| `LET` | `LE` | D6 | Statement |  |
| `LEN` |  | A6 | Function |  |
| `LEFT$` | `LEF` | AB | Function |  |
| `MEM` | `M` | AF | Function |  |
| `MID$` | `MI` | AA | Function |  |
| `NEXT` | `N` | D9 | Statement |  |
| `NOT` | `NO` | A3 | Operator |  |
| `NEW` |  | B1 | Statement |  |
| `ON` | `O` | D3 | Statement |  |
| `OR` |  | A2 | Operator |  |
| `PRINT` | `P` | DE | Statement |  |
| `PASS` | `PA` | B3 | Statement |  |
| `PI` |  | AE | Function |  |
| `POL` | `PO` | 82 | Function |  |
| `PEEK` | `PE` | A7 | Function |  |
| `POKE` | `POK` | CD | Statement |  |
| `PAUSE` | `PAU` | DD | Statement |  |
| `RUN` | `R` | B0 | Statement |  |
| `RETURN` | `RE` | E3 | Statement |  |
| `READ` | `REA` | DB | Statement |  |
| `RESTORE` | `RES` | E4 | Statement |  |
| `RND` | `RN` | A0 | Function |  |
| `RANDOM` | `RA` | C0 | Statement |  |
| `RIGHT$` | `RI` | AC | Function |  |
| `RADIAN` | `RAD` | C2 | Statement |  |
| `REM` |  | D7 | Statement |  |
| `REC` |  | 81 | Function |  |
| `ROT` | `RO` | 83 | Operator | binary: `x ROT n` is the n-th root of x |
| `RCP` | `RC` | 87 | Function |  |
| `STOP` | `S` | DA | Statement |  |
| `SQR` | `SQ` | 94 | Function |  |
| `SIN` | `SI` | 95 | Function |  |
| `SGN` | `SG` | 9A | Function |  |
| `STR$` | `STR` | A9 | Function |  |
| `STEP` | `STE` | D1 | Modifier |  |
| `SQU` |  | 88 | Function |  |
| `THEN` | `T` | D2 | Modifier |  |
| `TAN` | `TA` | 97 | Function |  |
| `TRON` | `TR` | C7 | Statement |  |
| `TROFF` | `TROF` | C8 | Statement |  |
| `TO` |  | D0 | Modifier |  |
| `TEN` | `TE` | 86 | Function |  |
| `USING` | `U` | CA | Statement |  |
| `VAL` | `V` | A5 | Function |  |
| `WAIT` | `W` | C5 | Statement |  |

## Table `Pc1421`: PC-1421 BASIC

The built-in BASIC of the PC-1421, the financial model of the family (also sold as the EL-5510). Its keyword table
holds 118 keywords with one-byte tokens 81–F9. 91 of them are also in the PC-1403's table, with the same codes
except `MDF`. The other 27 belong to the financial functions and `ERASE`. There is no second table: the code EF is
not a prefix here but the token of `FV`. The PC-1403's `MERGE`, `OPEN`, `CLOSE`, `SAVE`, `LOAD` and `CHAIN` are
missing, and so are the 17 words of its second table.

Sources: names, codes and order from the keyword table at C0CF–C456 of the BASIC ROM
([`dumps/pc1421/bas-1421.rom`](https://github.com/tinue/PC-1403-ROM/tree/main/dumps/pc1421)), the rules from the
tokenizer ([ROM D378](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L19297)); the abbreviations typed in the Calc-U-1403 emulator on a PC-1421
and read back in PRO mode; what the 27 new words do from their routines in the ROM and chapter 6 of the instruction
manual.

118 keywords.

* **Abbreviations:** the rule is the PC-1403's: a dot takes the first keyword in the table that starts with the
  letters typed. The new words stand between the old ones, and among the old keywords this changes only `SIN`: it
  has no abbreviation here, because `SI.` is `SINTE`.
* **A point behind SIN or INT:** `SINTE` and `INTE` stand before `SIN` and `INT` in the table, so the point counts
  as an abbreviation dot even when a number was meant: `SIN .5` is stored as `SINTE 5` and `INT .7` as `INTE 7`.
  `INT E`, with the variable `E`, is stored as `INTE` too; write `INT (E)`.
  Type `SIN 0.5`.
* **No longest match** and **blanks inside keywords** as on the PC-1403: `TOTAL` is stored as `TO` + `TAL`. The new
  short words make this more frequent: `AMU` is stored as `A` + `MU`.
* **`DAYSI` and `DAYSII`** end in the Roman numerals I and II, which are characters of their own (7B, 7C) in the
  keyword table. The letters D A Y S I typed one by one stay five letters. The words come from their keys,
  **SHIFT** **0** and **SHIFT** **+/−**, or for `DAYSI` from `DAY.`; `DAYSII` has no abbreviation. This table
  writes them with the letter I.
* **`n` and `i`:** the number of periods and the interest rate are variables with a lower-case letter as name,
  stored as the single bytes 6E and 69. They are not in the keyword table, so they have no row. They come from the
  keys **n** and **i**; typed as letters, `N` and `I` are the ordinary variables.
* **Kind:** the financial variables (`PV`, `FV`, `PMT`, `NPV`, `IRR`, `CST`, `SEL`, `MAR`, `MU`, `PRN`, `INTE`,
  `BAL`, `SPRN`, `SINTE`) and the arrays `NI` and `CFI` are listed as functions, because they stand for a value in
  an expression. They can also be assigned to, as in `PV=1000`. `FIN` is a modifier: it is accepted only behind
  `ERASE`.

The keywords are described in the [PC-1401/1402/1421 BASIC Reference](PC-1401-BASIC-Reference.md#command-dictionary).

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `AREAD` | `A` | E1 | Statement |  |
| `AND` | `AN` | A1 | Operator |  |
| `ABS` | `AB` | 99 | Function |  |
| `ATN` | `AT` | 9F | Function |  |
| `ASN` | `AS` | 9D | Function |  |
| `ACS` | `AC` | 9E | Function |  |
| `ASC` |  | A4 | Function |  |
| `AHS` | `AH` | 8D | Function |  |
| `AHC` |  | 8E | Function |  |
| `AHT` |  | 8F | Function |  |
| `ACC` |  | B8 | Statement | PC-1421 only; `AC.` is `ACS` |
| `AMRT` | `AM` | B9 | Statement | PC-1421 only |
| `APR` | `AP` | BD | Function | PC-1421 only |
| `BEEP` | `B` | C4 | Statement |  |
| `BAL` | `BA` | F5 | Function | PC-1421 only; value |
| `BGNON` | `BG` | CE | Statement | PC-1421 only |
| `BGNOFF` | `BGNOF` | CF | Statement | PC-1421 only; `BGN.` is `BGNON` |
| `CONT` | `C` | B2 | Statement |  |
| `CLEAR` | `CL` | C9 | Statement |  |
| `CLOAD` | `CLO` | B7 | Statement |  |
| `CSAVE` | `CS` | B6 | Statement |  |
| `COS` |  | 96 | Function | `CO.` is `CONT` |
| `CHR$` | `CH` | A8 | Function |  |
| `CUR` | `CU` | 89 | Function |  |
| `CALL` | `CA` | CC | Statement |  |
| `COMP` | `COM` | BA | Function | PC-1421 only; `CO.` is `CONT` |
| `CST` |  | EA | Function | PC-1421 only; value; `CS.` is `CSAVE` |
| `CFI` | `CF` | F9 | Function | PC-1421 only; array of the cash flows; the **CFi** key |
| `DIM` | `D` | CB | Statement |  |
| `DEGREE` | `DE` | C1 | Statement |  |
| `DEG` |  | 9B | Function | `DE.` is `DEGREE` |
| `DMS` | `DM` | 9C | Function |  |
| `DECI` | `DEC` | 84 | Function |  |
| `DATA` | `DA` | DC | Statement |  |
| `DAYSI` | `DAY` | BE | Function | PC-1421 only; the key **SHIFT** **0**; not the letters DAYSI, see above |
| `DAYSII` |  | BF | Function | PC-1421 only; the key **SHIFT** **+/−**; `DAYS.` is `DAYSI`, see above |
| `END` | `E` | D8 | Statement |  |
| `EXP` | `EX` | 93 | Function |  |
| `EFF` | `EF` | BC | Function | PC-1421 only |
| `ERASE` | `ER` | E5 | Statement | PC-1421 only |
| `FOR` | `F` | D5 | Statement |  |
| `FACT` | `FA` | 90 | Function |  |
| `FV` |  | EF | Function | PC-1421 only; value; `F.` is `FOR` |
| `FIN` | `FI` | E6 | Modifier | PC-1421 only; in `ERASE FIN` |
| `GOTO` | `G` | C6 | Statement |  |
| `GOSUB` | `GOS` | E0 | Statement |  |
| `GRAD` | `GR` | C3 | Statement |  |
| `HEX` | `H` | 85 | Function |  |
| `HSN` | `HS` | 8A | Function |  |
| `HCS` | `HC` | 8B | Function |  |
| `HTN` | `HT` | 8C | Function |  |
| `INPUT` | `I` | DF | Statement |  |
| `IF` |  | D4 | Statement |  |
| `INTE` | `INT` | F4 | Function | PC-1421 only; value |
| `IRR` | `IR` | F2 | Function | PC-1421 only; value |
| `INT` |  | 98 | Function | `INT.` is `INTE` |
| `INKEY$` | `INK` | AD | Function |  |
| `LIST` | `L` | B4 | Statement |  |
| `LLIST` | `LL` | B5 | Statement |  |
| `LPRINT` | `LP` | E2 | Statement |  |
| `LOG` | `LO` | 92 | Function |  |
| `LN` |  | 91 | Function |  |
| `LET` | `LE` | D6 | Statement |  |
| `LEN` |  | A6 | Function |  |
| `LEFT$` | `LEF` | AB | Function |  |
| `MEM` | `M` | AF | Function |  |
| `MID$` | `MI` | AA | Function |  |
| `MAR` | `MA` | EC | Function | PC-1421 only; value |
| `MU` |  | ED | Function | PC-1421 only; value; `M.` is `MEM` |
| `MDF` | `MD` | BB | Function | code 80 on the PC-1403 |
| `NEXT` | `N` | D9 | Statement |  |
| `NOT` | `NO` | A3 | Operator |  |
| `NEW` |  | B1 | Statement |  |
| `NPV` | `NP` | F1 | Function | PC-1421 only; value |
| `NI` |  | F8 | Function | PC-1421 only; array of the counts; the keys **SHIFT** **CFi**; `N.` is `NEXT` |
| `ON` | `O` | D3 | Statement |  |
| `OR` |  | A2 | Operator |  |
| `PRINT` | `P` | DE | Statement |  |
| `PASS` | `PA` | B3 | Statement |  |
| `PI` |  | AE | Function |  |
| `POL` | `PO` | 82 | Function |  |
| `PEEK` | `PE` | A7 | Function |  |
| `POKE` | `POK` | CD | Statement |  |
| `PAUSE` | `PAU` | DD | Statement |  |
| `PV` |  | EE | Function | PC-1421 only; value; `P.` is `PRINT` |
| `PMT` | `PM` | F0 | Function | PC-1421 only; value |
| `PRN` |  | F3 | Function | PC-1421 only; value; `PR.` is `PRINT` |
| `RUN` | `R` | B0 | Statement |  |
| `RETURN` | `RE` | E3 | Statement |  |
| `READ` | `REA` | DB | Statement |  |
| `RESTORE` | `RES` | E4 | Statement |  |
| `RND` | `RN` | A0 | Function |  |
| `RANDOM` | `RA` | C0 | Statement |  |
| `RIGHT$` | `RI` | AC | Function |  |
| `RADIAN` | `RAD` | C2 | Statement |  |
| `REM` |  | D7 | Statement |  |
| `REC` |  | 81 | Function |  |
| `ROT` | `RO` | 83 | Operator | binary: `x ROT n` is the n-th root of x |
| `RCP` | `RC` | 87 | Function |  |
| `STOP` | `S` | DA | Statement |  |
| `SQR` | `SQ` | 94 | Function |  |
| `SGN` | `SG` | 9A | Function |  |
| `STR$` | `STR` | A9 | Function |  |
| `STEP` | `STE` | D1 | Modifier |  |
| `SQU` |  | 88 | Function |  |
| `SEL` | `SE` | EB | Function | PC-1421 only; value |
| `SPRN` | `SP` | F6 | Function | PC-1421 only; value |
| `SINTE` | `SI` | F7 | Function | PC-1421 only; value |
| `SIN` |  | 95 | Function | `SI.` and `SIN.` are `SINTE` |
| `THEN` | `T` | D2 | Modifier |  |
| `TAN` | `TA` | 97 | Function |  |
| `TRON` | `TR` | C7 | Statement |  |
| `TROFF` | `TROF` | C8 | Statement |  |
| `TO` |  | D0 | Modifier |  |
| `TEN` | `TE` | 86 | Function |  |
| `USING` | `U` | CA | Statement |  |
| `VAL` | `V` | A5 | Function |  |
| `WAIT` | `W` | C5 | Statement |  |

## Table `Pc1360`: PC-1360 BASIC

The built-in BASIC of the PC-1360. It stores every keyword as two bytes, the prefix `FE` first and then the code:
`PRINT` is `FE 60`. The keyword table in ROM bank 0 holds 132 records; 124 of them are the PC-1360's keywords,
below, and 8 count only on the kanji model, in the table `Pc1360K`. The rows are in the ROM's table order, which
decides the abbreviations. Only the token list is written so far; there is no PC-1360 BASIC reference yet.

Sources: names, codes, order and record classes from the keyword table [ROM B0:58E9](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L4424), with its index by
first letter (B0:56B5) and by code (B0:56E9); the rules from the tokenizer [ROM B0:548A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L3852) and its keyword
search [ROM B0:55ED](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L4087). The tables are the same, byte for byte apart from three handler addresses, in ROM
versions 2 and 5. Codes cross-checked against PC-1403-Ref `Shared/data/tokens-ext-fe.csv` (no difference). Every
keyword, every dotted prefix and the rules below were also typed on the PC-1360 ROM (version 5) in the Calc-U-1403
emulator, and the program area read back agrees with this table (fixtures in Sharp-Data-Exchange,
`crates/sharpdx/tests/fixtures/pc1360/`).

124 keywords.

* **Abbreviations:** the tokenizer looks up the first letter in the per-letter index and tries the records of that
  letter in table order. A dot takes the first record whose name starts with the letters typed so far. So `C.` is
  `CONT`, `DE.` is `DEGREE` (not `DEG` or `DELETE`), `IN.` is `INPUT`, `RE.` is `RETURN` and `AS.` is `ASC`.
  `ASN`, `COS`, `INT`, `LEN` and the other words with an empty cell have no abbreviation.
* **No longest match:** a keyword is taken as soon as its whole name has matched, whatever follows, and blanks inside
  a keyword are skipped. `TOTAL` is stored as `TO` + `TAL`. Small letters are never a keyword, and outside strings
  they stay small letters. Unlike the PC-1403, the PC-1360 also drops every blank after `REM`.
* **`OPEN$`** is the record after `OPEN`, so the search finds `OPEN` first; the tokenizer then turns `OPEN`
  followed by `$` into `FE E8` [ROM B0:54C2](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L3887).
* **Line numbers:** behind `GOTO`, `GOSUB`, `THEN`, `RESTORE`, `ARUN` and `AUTOGOTO` (and behind each `,` of an
  `ON ... GOTO` or `ON ... GOSUB` list) a number from 1 to 65279 followed by `,`, `:` or the end of the line is
  stored as `1F`, high byte, low byte [ROM B0:54E8](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L3908). A number followed by anything else stays digits
  (`GOTO 10+1`), and so does 0. A listing shows the number in decimal.
* **Line length:** a line holds at most 78 bytes after tokenizing; a longer one gives `ERROR 3`.
* **Kind:** functions and operators have handler 0000 in their record; `AND`, `OR` and `NOT` are the operators.
  The statements whose handler is ERROR 1 (10C0: `TO`, `STEP`, `THEN`, `OUTPUT`, `APPEND`, `AS`) are modifiers.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `ASC` | `A` | FED0 | Function | `A.` and `AS.` are `ASC` (table order); on the PC-1403 `A.` is `AREAD` |
| `AND` | `AN` | FEA1 | Operator |  |
| `ABS` | `AB` | FE99 | Function |  |
| `ATN` | `AT` | FE9F | Function |  |
| `ASN` |  | FE9D | Function | `AS.` is `ASC` |
| `ACS` | `AC` | FE9E | Function |  |
| `AREAD` | `AR` | FE63 | Statement | `A.` is `ASC` |
| `APPEND` | `AP` | FE72 | Modifier | part of `OPEN` |
| `AS` |  | FE73 | Modifier | part of `OPEN` and `NAME`; `AS.` is `ASC` |
| `ARUN` | `ARU` | FE74 | Statement |  |
| `AUTOGOTO` | `AU` | FE75 | Statement |  |
| `BEEP` | `B` | FE29 | Statement |  |
| `BASIC` | `BA` | FE36 | Statement |  |
| `CONT` | `C` | FE12 | Statement |  |
| `CONSOLE` | `CONS` | FE24 | Statement |  |
| `CLEAR` | `CL` | FE2E | Statement |  |
| `CLOAD` | `CLO` | FE16 | Statement |  |
| `CSAVE` | `CS` | FE20 | Statement |  |
| `COS` |  | FE96 | Function | `CO.` is `CONT` |
| `CHR$` | `CH` | FEF0 | Function |  |
| `CLOSE` | `CLOS` | FE22 | Statement |  |
| `CALL` | `CA` | FE31 | Statement |  |
| `CLS` |  | FE50 | Statement |  |
| `CHAIN` | `CHA` | FE67 | Statement |  |
| `CURSOR` | `CU` | FE51 | Statement |  |
| `COPY` | `COP` | FE3D | Statement |  |
| `CSIZE` | `CSI` | FE43 | Statement |  |
| `COLOR` | `COL` | FE44 | Statement |  |
| `CROTATE` | `CR` | FE6E | Statement |  |
| `CIRCLE` | `CI` | FE6F | Statement |  |
| `DIM` | `D` | FE30 | Statement |  |
| `DEGREE` | `DE` | FE26 | Statement |  |
| `DEG` |  | FE9B | Function | `DE.` is `DEGREE` |
| `DMS` | `DM` | FE9C | Function |  |
| `DATA` | `DA` | FE5E | Statement |  |
| `DSKF` | `DS` | FEB1 | Function |  |
| `DELETE` | `DEL` | FE1B | Statement |  |
| `END` | `E` | FE5A | Statement |  |
| `EXP` | `EX` | FE93 | Function |  |
| `EOF` | `EO` | FEB0 | Function |  |
| `ERASE` | `ER` | FE3A | Statement |  |
| `FOR` | `F` | FE57 | Statement |  |
| `FILES` | `FI` | FE1C | Statement |  |
| `GOTO` | `G` | FE2B | Statement |  |
| `GOSUB` | `GOS` | FE62 | Statement |  |
| `GPRINT` | `GP` | FE33 | Statement |  |
| `GCURSOR` | `GC` | FE68 | Statement |  |
| `GRAD` | `GR` | FE28 | Statement |  |
| `GRAPH` | `GRAP` | FE41 | Statement |  |
| `GLCURSOR` | `GL` | FE6C | Statement |  |
| `INPUT` | `I` | FE61 | Statement |  |
| `IF` |  | FE56 | Statement |  |
| `INT` |  | FE98 | Function | `IN.` is `INPUT` |
| `INKEY$` | `INK` | FEE9 | Function |  |
| `INIT` | `INI` | FE1D | Statement |  |
| `KILL` | `K` | FE3C | Statement |  |
| `LIST` | `L` | FE14 | Statement |  |
| `LLIST` | `LL` | FE15 | Statement |  |
| `LPRINT` | `LP` | FE64 | Statement |  |
| `LOG` | `LO` | FE92 | Function |  |
| `LOF` |  | FEB2 | Function |  |
| `LOC` |  | FEB3 | Function |  |
| `LN` |  | FE91 | Function |  |
| `LOAD` | `LOA` | FE18 | Statement |  |
| `LINE` | `LIN` | FE69 | Statement |  |
| `LET` | `LE` | FE58 | Statement |  |
| `LEN` |  | FED2 | Function |  |
| `LEFT$` | `LEF` | FEEB | Function |  |
| `LFILES` | `LF` | FE3B | Statement |  |
| `LTEXT` | `LT` | FE40 | Statement |  |
| `LF` |  | FE42 | Statement | `LF.` is `LFILES` |
| `LLINE` | `LLIN` | FE6A | Statement |  |
| `MEM` | `M` | FEAF | Function |  |
| `MID$` | `MI` | FEEA | Function |  |
| `MERGE` | `MER` | FE17 | Statement |  |
| `MDF` | `MD` | FE80 | Function |  |
| `NEXT` | `N` | FE5B | Statement |  |
| `NAME` | `NA` | FE3E | Statement |  |
| `NOT` | `NO` | FEA3 | Operator |  |
| `NEW` |  | FE11 | Statement |  |
| `ON` | `O` | FE55 | Statement |  |
| `OPEN` | `OP` | FE21 | Statement |  |
| `OPEN$` |  | FEE8 | Function | typed as `OPEN` followed by `$` |
| `OR` |  | FEA2 | Operator |  |
| `OUTPUT` | `OU` | FE71 | Modifier | part of `OPEN` |
| `PRINT` | `P` | FE60 | Statement |  |
| `PASS` | `PA` | FE13 | Statement |  |
| `PI` |  | FEAE | Function |  |
| `PEEK` | `PE` | FEA4 | Function |  |
| `POKE` | `PO` | FE32 | Statement | no `POL` on the PC-1360, so `PO.` is `POKE` |
| `POINT` | `POI` | FEAD | Function |  |
| `PSET` | `PS` | FE34 | Statement |  |
| `PRESET` | `PRE` | FE35 | Statement |  |
| `PAUSE` | `PAU` | FE5F | Statement |  |
| `PAINT` | `PAI` | FE70 | Statement |  |
| `RUN` | `R` | FE10 | Statement |  |
| `RETURN` | `RE` | FE65 | Statement |  |
| `READ` | `REA` | FE5D | Statement |  |
| `RESTORE` | `RES` | FE66 | Statement |  |
| `RND` | `RN` | FEA0 | Function |  |
| `RANDOM` | `RA` | FE25 | Statement |  |
| `RIGHT$` | `RI` | FEEC | Function |  |
| `RADIAN` | `RAD` | FE27 | Statement |  |
| `REM` |  | FE59 | Statement |  |
| `RENUM` | `REN` | FE19 | Statement | `RE.` is `RETURN` |
| `RLINE` | `RL` | FE6B | Statement |  |
| `STOP` | `S` | FE5C | Statement |  |
| `SQR` | `SQ` | FE94 | Function |  |
| `SIN` | `SI` | FE95 | Function |  |
| `SGN` | `SG` | FE9A | Function |  |
| `STR$` | `STR` | FEF1 | Function |  |
| `SAVE` | `SA` | FE23 | Statement |  |
| `STEP` | `STE` | FE53 | Modifier |  |
| `SET` | `SE` | FE3F | Statement |  |
| `SORGN` | `SO` | FE6D | Statement |  |
| `THEN` | `T` | FE54 | Modifier |  |
| `TAN` | `TA` | FE97 | Function |  |
| `TEXT` | `TE` | FE37 | Statement |  |
| `TRON` | `TR` | FE2C | Statement |  |
| `TROFF` | `TROF` | FE2D | Statement |  |
| `TO` |  | FE52 | Modifier |  |
| `USING` | `U` | FE2F | Statement |  |
| `VAL` | `V` | FED1 | Function |  |
| `WAIT` | `W` | FE2A | Statement |  |
## Table `Pc1360K`: words of the kanji model in the PC-1360 ROM

Eight records of the PC-1360's keyword table carry the class bit b7: the keyword search skips them unless the
mode flag FFEC has bits 7 and 5 set, which marks the kanji model [ROM B0:5610](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L4114). The PC-1360K is told apart
from the PC-1360 by a key-strobe jumper (PC-1403-Ref, `PC-1350-1360/PC-1350-1360-Machine-Overview.md`); no PC-1360K
ROM has been dumped, so whether it holds the same table is not checked. On a PC-1360 these words are not
tokenized when typed, but the token-to-name lookup [ROM B0:5D34](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1360/PC1360-B0.asm#L4639) does not check the bit: a line that holds
one of these codes is listed with its name. Their abbreviations are worked out with all 132 records; they change none
of the abbreviations in `Pc1360`.

Sources: as for `Pc1360`.

8 keywords.

| Keyword | Abbrev | Code | Kind | Notes |
|---------|--------|------|------|-------|
| `AKCNV$` | `AK` | FEE0 | Function |  |
| `JIS$` | `J` | FEE2 | Function |  |
| `KLEN` | `KL` | FED3 | Function |  |
| `KMID$` | `KM` | FEED | Function |  |
| `KLEFT$` | `KLEF` | FEEE | Function |  |
| `KRIGHT$` | `KR` | FEEF | Function |  |
| `KACNV$` | `KA` | FEE1 | Function |  |
| `WIDTH` | `WI` | FE38 | Statement |  |