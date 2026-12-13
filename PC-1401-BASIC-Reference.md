# Sharp PC-1401/1402/1421 BASIC Reference

→ [README](README.md) · [Command Index](PC-1401-Command-Index.md) · [Error Code Reference](PC-1401-Error-Codes.md) · Keyword Tokens: [PC-1401/1402](Keyword-Tokens.md#table-pc1401-pc-1401-and-pc-1402-basic), [PC-1421](Keyword-Tokens.md#table-pc1421-pc-1421-basic)

> **Sources:** the PC-1401/1402 and the PC-1421/EL-5510 Instruction Manual, and the ROMs of the PC-1401 and PC-1421.
> Where a ROM and the manuals disagree, this reference follows the ROM. An address such as ([ROM A391](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L8529)) is an address in
> the **PC-1421's** ROM: 0000–1FFF the CPU ROM, 8000–FFFF the BASIC ROM. The PC-1401's ROM does the same at other
> addresses. The dumps are in [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM/tree/main/dumps). The examples and the
> results shown were run on the ROMs in the Calc-U-1403 emulator.
> The keys and modes of the calculator (CAL) are not covered.

---

## Overview

The **Sharp PC-1401**, **PC-1402** and **PC-1421** are a calculator and a BASIC computer in one, built around the 8-bit
CMOS CPU SC61860. The PC-1402 is a PC-1401 with more memory. The PC-1421 (also sold as the EL-5510) is the financial
model: its BASIC has the 90 keywords of the PC-1401 and 28 more, for the financial functions of its calculator, for
deleting arrays and for rounding.

Everything here applies to all three computers unless a model is named. The additional keywords are marked **PC-1421
only** in their entries.

| Item | PC-1401 | PC-1402 | PC-1421 |
|------|---------|---------|---------|
| RAM | 4 KB (3800–47FF) | 10 KB (2000–47FF) | 4 KB (3800–47FF) |
| Program and variables (`MEM` after `NEW`) | 3534 bytes | 9678 bytes | 3454 bytes |
| Keywords | 90 | 90 | 118 |

| Item | All three |
|------|-----------|
| Display | 16 characters, one line, 5×7 dots |
| Variables A–Z / A$–Z$ | 208 bytes, outside the program area |
| Numbers | 10-digit mantissa, 2-digit exponent; ±1E−99 … ±9.999999999E99 and 0 |
| Nesting | 10 levels of `GOSUB`, 5 of `FOR` |
| Line numbers | 1–65279 |
| Input line | 80 characters including **ENTER** |
| Port | 11-pin port for the CE-126P printer and cassette interface |

**Moving programs.** A tape saved on one of the three computers can be loaded on the others. Before you move a program,
look for what the other model doesn't have or reads differently:

* **From the PC-1421 to the PC-1401/1402:** the additional keywords don't exist there, nor does the `,` in a
  [USING](#formatting-output) mask. Such lines must be
  rewritten, also if the program was loaded from tape. If they are typed in unchanged, the keywords are taken
  for variable names: some lines stop with an error, but `PRINT MDF A` just shows 0.
* **From the PC-1401/1402 to the PC-1421:** names such as `PV`, `NI` or `MU` are ordinary variables on the
  PC-1401/1402 and keywords on the PC-1421. Rename them. When a line is typed in, a variable can also form a keyword
  with the word behind it: `IF X=C STOP` becomes `CST OP`, and `INT E` becomes `INTE`, a wrong number without an
  error. See [IF … THEN](#if--then) for the way around it.

### Modes

The **BASIC** key switches between RUN and PRO mode, the **CAL** key goes to the calculator. A dash in the display
marks the mode. After switching on, the PC-1401 and PC-1402 are in CAL mode.

| Mode | Use |
|------|-----|
| **RUN** | Run programs, type direct commands and calculations |
| **PRO** | Enter and change program lines; `LIST` and `NEW` work here |
| **CAL** | Calculator, with the mode STAT and on the PC-1421 also FIN; not covered here |

Going to CAL mode and back has the same effect as **SHIFT** **CA**: `WAIT`, `USING`, `PRINT=LPRINT` and trace mode are
ended, and a halted program can't go on with `CONT`. Variables are kept, except in STAT mode, which uses `U` to `Z`:
on the PC-1401/1402 they are set to 0 as soon as STAT is switched on, on the PC-1421 they change when data are
entered.

**Switching off**, by hand or by itself after some minutes without a key, ends a program that is halted or waits for an
answer; `CONT` is ERROR 9 afterwards. The program, its password and all variables are kept, but `WAIT`, `USING`,
`PRINT=LPRINT`, trace mode and the place for `READ` are reset. Start the program again with `GOTO` to go on with the old
values; `RUN` would delete arrays and variables with longer names.

### Direct commands

A command or an expression typed without a line number is carried out at once. In RUN mode the result of an expression
is shown: `100/5+45` gives 65.

* **One command at a time:** `A=1:B=2` is ERROR 1. Only assignments and calculations can be joined, with
  commas: `A=1,B=2`. The result of the last one is shown.
* **Going on with a result:** if a line begins with an operator, the last number shown as a result is put in front of
  it. After `5+3`, typing `*2` gives 16. For the same reason `-2` is a subtraction then. Press **C·CE** first when you
  mean the negative number.
* **Not in PRO mode:** there, a line that begins with a digit is a program line. `5+3` is stored as line 5.

The entries in the dictionary say which keywords work only directly or only in a program. In the wrong place they are
ERROR 1:

| Allowed | Keywords |
|---------|----------|
| Only directly | `CLOAD`, `CONT`, `LIST`, `LLIST`, `PASS`, `RUN` |
| Only in a program | `AREAD`, `DATA`, `END`, `FOR`, `GOSUB`, `IF`, `INPUT`, `LET`, `LPRINT`, `NEXT`, `ON`, `PAUSE`, `PRINT`, `READ`, `REM`, `RESTORE`, `RETURN`, `STOP` |

`INPUT#`, `PRINT#` and `PRINT=LPRINT` work in both.

### Keys used with BASIC

| Key | Function |
|-----|----------|
| **SHIFT** | The second function of a key, printed above it. Some letter keys type a whole keyword, for example **SHIFT** **Z** for `PRINT`. On the PC-1401/1402 don't use such keys, or function keys like **sin**, between quotes: the line looks right, but is ERROR 1. Type the word letter by letter there. The same error comes when a forgotten opening quote is inserted later in front of a word like `TO`; type the text again. |
| **DEF** | With a key of the two lower letter rows: starts the program with this label, see [Labels and the DEF key](#labels-and-the-def-key). |
| **ENTER** | Ends a line; goes on after a `PRINT`. |
| Function keys, such as **√** | Type the function. If only a number has been typed in RUN mode, the result appears at once, without **ENTER**: `16` **√** shows 4. |
| **C·CE** | Clears the line or an error message. |
| **SHIFT** **CA** | Also ends `WAIT`, `USING`, `PRINT=LPRINT` and trace mode, and lets `READ` begin again; `CONT` is no longer possible. |
| **BRK** | Stops a program with `BREAK IN n`; `CONT` goes on. Also switches the computer on after it has switched itself off. |
| **◀** **▶** | Move the cursor. After a calculation they bring back what was typed; after an error the cursor stands where it was found. |
| **SHIFT** **INS**, **SHIFT** **DEL** | Insert a space at the cursor, delete the character under it. |
| **↑** **↓** | In PRO mode: the line before and the next one; after an error or **BRK** first the line where the program stopped. Otherwise **↓** begins with the first line, **↑** with the last. In RUN mode they bring back the last result, to calculate on with it. While a program is halted, **↓** executes its next line instead, and **↑**, held down, shows the line where it stands; after an error, **↑** held down shows the faulty line. |
| **SHIFT** **P↔NP** | Switches the printing of direct calculations on and off, see [Cassette and printer](#cassette-and-printer-ce-126p). |
| **ALL RESET** (on the back) | For a computer that no longer reacts. Pressed while any other key is held down it keeps programs and variables; pressed alone it clears everything. |

Keywords may be shortened with a point: `P.` is `PRINT`. Each entry shows the shortest form; the rules are in
Keyword Tokens, for the [PC-1401/1402](Keyword-Tokens.md#table-pc1401-pc-1401-and-pc-1402-basic) and the
[PC-1421](Keyword-Tokens.md#table-pc1421-pc-1421-basic).

---

## Concepts

### Program lines

A line has a number from 1 to 65279 and one or more statements separated by `:`. The lines are kept in the order of
their numbers. A line with an existing number replaces the old one; the number alone deletes it.

```
10 INPUT "RADIUS=";R
20 PRINT "AREA=";PI*R*R
30 END
```

The computer stores every keyword as one byte and removes the spaces outside quotes and `REM`. A line needs 3 bytes plus
one for each keyword or character, and one for the end.

**Keywords are recognised everywhere**, also inside a name and across spaces. `TOTAL=5` contains `TO` and is ERROR 1.
`SCORE=5` contains `OR`: it is stored as `SC OR E=5`, assigns nothing and is ERROR 9 in a program; typed directly, it
shows 0. If a line behaves strangely, look at it with `LIST`: an unexpected space gives it away.

**A new line can delete variables.** If it needs the memory they occupy, all variables except `A`–`Z` are deleted
without a message.

Several programs can be in memory at once, with different line numbers. End each with `END`.

### Labels and the DEF key

A string at the start of a line is a label. If it is one character long, **DEF** and this key start the program there:

```
10 "A":INPUT "N=";N:PRINT N*N
20 END
30 "S":INPUT "N=";N:PRINT SQR N
40 END
```

The keys **A S D F G H J K L ,** and **Z X C V B N M SPC** can be used. `GOTO`, `GOSUB`, `RUN`, `LIST` and `RESTORE`
accept labels in place of line numbers, also longer ones such as `"CALC"`. **DEF** starts a program like `GOTO`:
variables, `USING` and `WAIT` stay as they are (see the table at [RUN](#run)). `AREAD` directly behind the label takes
over a value typed before.

### Constants

| Kind | Form | Example |
|------|------|---------|
| Number | up to 10 digits, with an exponent after `E` | `3.5`, `1.2E-5` |
| Hexadecimal | `&` and hexadecimal digits | `&FF` is 255 |
| String | text in quotes; it can't contain a quote | `"HELLO"` |

### Variables

The name decides how much fits into a variable, and what happens to it at `RUN`:

| Kind | Names | Holds | Memory |
|------|-------|-------|--------|
| Fixed | `A`–`Z`, `A$`–`Z$` | a number, or **up to 7 characters** | none; a fixed place that is always there and survives `RUN` |
| Simple | `AB`, `C1`, `XY$` … | a number, or up to 16 characters | 15 or 23 bytes, from the first assignment on |
| Array | `B(3)`, `T(2,3)`, `N$(5)` after `DIM` | numbers, or strings of 1–80 characters | 7 bytes, plus 8 or the string length per element |
| Financial (PC-1421) | `PV`, `i`, `CFI(0)` … | numbers | 15 bytes each, `CFI` and `NI` together 167; see [The financial variables](#the-financial-variables) |

* Longer strings are cut without an error: after `A$="ABCDEFGHIJ"`, `A$` is `"ABCDEFG"`.
* **`A` and `A$` are the same variable.** It holds either a number or a string; reading the other kind is ERROR 9.
  `AB` and `AB$`, on the other hand, are two variables.
* Only the first two characters of a name count: `ABC` and `ABD` are both `AB`. A name begins with a letter and must
  not contain a keyword.
* **`A( )` without `DIM`** is another way to write the fixed variables: `A(1)` is `A`, `A(2)` is `B`, `A(26)` is `Z`.
  `A(27)` and above are created when first assigned. They must be created together: if another variable has been
  created after `A(28)`, `A(30)=9` is ERROR 3. `A(0)` doesn't exist. `A(30)` and `A$(30)` are the same variable, as
  with `A` and `A$`, and the string holds 7 characters too. With `DIM A(5)`, `A( )` is an ordinary array;
  the `DIM` must come before the first use of `A( )`.
* `POL` and `REC` store their results in `Y` and `Z`.

### Operators and precedence

An expression is calculated in this order:

| Level | Operators |
|-------|-----------|
| 1 | parentheses |
| 2 | variables, `PI`, `MEM`, `INKEY$` |
| 3 | functions |
| 4 | `^` and `ROT`, from right to left |
| 5 | minus as a sign |
| 6 | `*` `/` |
| 7 | `+` `-` |
| 8 | `<` `<=` `=` `<>` `>=` `>` |
| 9 | `AND` `OR` |

* **Functions take only the next value:** `SQR 4+5` is 7, `SQR (4+5)` is 3. Functions with several arguments always need
  parentheses: `LEFT$(A$,2)`.
* **Sign and power:** in a program `-2^4` is −16; write `(-2)^4` for 16. `2^3^2` is 2^9 = 512.
* **Whole powers can come out slightly too small**, and no error is shown. On the PC-1421 this begins with `3^2`,
  which the display still shows as 9: for X=3, `IF X^2=9` is false and `B(X^2)` is the element `B(8)`. On the
  PC-1401/1402 it begins with larger numbers: `INT (14^6)` is 7529535 instead of 7529536. Write `X*X` or `SQU X` for a
  square, and round other whole powers before you compare them or use them as an index or a position: `INT (X^Y+.5)`.
  `ROT` and `CUR` have the same fault on the PC-1421: `B(125 ROT 3)` is `B(4)`, `B(CUR 343)` is `B(6)`.
* **Comparisons** give 1 for true and 0 for false. `IF` takes any number above 0 as true. Typed directly, `A=3` is an
  assignment; `3=A` compares.
* **Comparing calculated values:** a calculation can have more digits than a variable keeps, so a stored result is not
  always equal to the same calculation. Store both sides before comparing them.
* **Strings** are joined with `+` and compared by their character codes: `"AB"<"ABC"` is true. A string result can
  have up to 80 characters, longer ones are ERROR 5.

### Number display

A number is shown on the right with a point behind it, `10.`. Very large and very small ones have an exponent:
`1.23456789E 10` is 1.23456789 · 10^10. `1/3` is shown as `3.333333333E-01`. [USING](#using) sets a fixed format.

---

## Command Dictionary

The keywords, alphabetically. **Format** shows the syntax: `< >` is a value, `[ ]` optional, `|` separates
alternatives, `…` repetition. **Abbr.** is the shortest abbreviation. A keyword works as a direct command and in a
program unless its entry says *Direct command only* or *Program only*; in the wrong place it is ERROR 1. In a program, a
function or variable needs a statement around it, such as `PRINT`. Typed directly, several assignments are separated
with commas, not colons: `A=5,B=2`. Entries marked **PC-1421 only** don't exist on the PC-1401 and PC-1402; how the
financial ones work together is the subject of the chapter [Financial functions](#financial-functions).

### A

#### ABS
- **Format:** `ABS <x>` — **Abbr.** `AB.` — **See also:** SGN
- **Purpose:** The absolute value. `ABS -10` is 10.

#### ACC
- **PC-1421 only.**
- **Format:** `ACC <p1>,<p2>` — **Abbr.** none (`AC.` is ACS) — **See also:** AMRT, SPRN, SINTE,
  [Loan repayment](#loan-repayment-amrt-and-acc)
- **Purpose:** Adds up the principal parts and the interest parts of the payments p1 to p2 of a loan, and stores the
  sums in `SPRN` and `SINTE`. `PRN`, `INTE` and `BAL` then hold the values of payment p2.

```
10 CLEAR :BGNOFF
20 PV=-70000:i=12.5/12:n=300
30 COMP PMT
40 ACC 13,24                    ← the second year
50 PRINT SPRN                   ← 490.6062901
60 PRINT SINTE                  ← 8668.368461
```

- **Remarks:** p1 must be smaller than p2; equal numbers are ERROR 2 too ([ROM 99D5](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L6323)), so use `AMRT` for a single
  payment. Payment numbers that are not whole or below 1 are ERROR 3, a string is ERROR 9.

#### ACS
- **Format:** `ACS <x>` — **Abbr.** `AC.` — **See also:** ASN, ATN, DEGREE
- **Purpose:** Arc cosine, in the current angle unit. `ACS 0.5` is 60 in degrees.
- **Remarks:** x must be between −1 and 1, else ERROR 2.

#### AHC / AHS / AHT
- **Format:** `AHC <x>` · `AHS <x>` · `AHT <x>` — **Abbr.** `AH.` (AHS); AHC and AHT have none — **See also:** HCS / HSN / HTN
- **Purpose:** Inverse hyperbolic cosine, sine and tangent. `AHC 5` is 2.29243167, `AHS 6` is 2.491779853.
- **Remarks:** `AHC` needs an x of at least 1, `AHT` one between −1 and 1 (both excluded), else ERROR 2.

#### AMRT
- **PC-1421 only.**
- **Format:** `AMRT <p>` — **Abbr.** `AM.` — **See also:** ACC, PRN, INTE, BAL,
  [Loan repayment](#loan-repayment-amrt-and-acc)
- **Purpose:** Splits payment number p of a loan into principal and interest. Uses `PV`, `i` and `PMT`, and stores
  the principal part in `PRN`, the interest part in `INTE` and the balance after the payment in `BAL`.
- **Remarks:** Nothing is shown; read the variables afterwards. `n` is not used: a payment behind the last one is
  calculated as if the loan went on ([ROM 9E64](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L7126)). p = 0, a negative p or one with decimals is ERROR 3, a string ERROR
  9.

#### AND / OR / NOT
- **Format:** `<x> AND <y>` · `<x> OR <y>` · `NOT <x>` — **Abbr.** `AN.`, OR none, `NO.` — **See also:** IF … THEN,
  [Operators and precedence](#operators-and-precedence)
- **Purpose:** Combine conditions: `IF A>0 AND B>0 THEN 100`. They work bit by bit on 16-bit integers, so they can also
  be used for calculations with bits: `17 OR 22` is 23, `17 AND 22` is 16.
- **Remarks:** The numbers must be between −32768 and 32767, else ERROR 3. `NOT X` is −X−1, so `NOT 1` is −2 and not
  0. `NOT` takes only the next value: `NOT X=2` compares `NOT X` with 2. There is no XOR.
- **NOT in IF:** `IF NOT (X=2)` is **never true**. `NOT` turns the 0 of a false comparison into −1, and `IF` takes only
  numbers above 0 as true. Write `IF X<>2`. Joined to a comparison with `AND` it works,
  `IF Y=1 AND NOT (X=2)`, but with `OR` the whole condition is false even if `Y=1` is true.

#### APR
- **PC-1421 only.**
- **Format:** `APR(<n>,<eff>)` — **Abbr.** `AP.` — **See also:** EFF, [Interest rates](#interest-rates-apr-and-eff)
- **Purpose:** Nominal annual rate in percent of the effective annual rate `eff`, with n compounding periods per
  year. `APR(4,5.35)` is 5.245896884.
- **Remarks:** n = 0 is ERROR 2. A third argument or a string is ERROR 9.

#### AREAD
- **Format:** `AREAD <variable>` — **Abbr.** `A.` — **See also:** INPUT
- **Purpose:** Gives a program started with the **DEF** key its first value, without an `INPUT`. The value is typed
  before **DEF** and the key of the label.

```
10 "X":AREAD N
20 PRINT N^2
30 END
```

Type `7`, then **DEF** **X**: the display shows 49. An expression such as `2+3` is accepted too, and a string needs no
quotes.

Often nothing is typed, because the result of the last program is still on the display. `AREAD` can use that as well, so
that one program works on with the result of another. The table shows what the variable gets:

| On the display when **DEF** is pressed | Value for `AREAD` |
|----------------------------------------|-------------------|
| A value just typed | this value |
| Result of `PRINT A` | the number or string shown |
| Result of `PRINT A,B` | the right one |
| Result of `PRINT A;B;C` with numbers | the first one |
| Result of `PRINT A$;B$;C$` with strings | the last one |
| Only the prompt `>` | 0 or an empty string |

- **Remarks:** Program only. `AREAD` must directly follow the label on the line. Elsewhere, and when the program is
  started with `RUN` or `GOTO`, it does nothing and the variable keeps its value.

#### ASC
- **Format:** `ASC <string>` — **Abbr.** none (`AS.` is ASN) — **See also:** CHR$, [Character codes](#character-codes)
- **Purpose:** The code of the first character. `ASC "A"` is 65, `ASC ""` is 0.

#### ASN
- **Format:** `ASN <x>` — **Abbr.** `AS.` — **See also:** ACS, ATN, DEGREE
- **Purpose:** Arc sine, in the current angle unit. `ASN 0.5` is 30 in degrees.
- **Remarks:** x must be between −1 and 1, else ERROR 2.

#### ATN
- **Format:** `ATN <x>` — **Abbr.** `AT.` — **See also:** ASN, ACS, DEGREE
- **Purpose:** Arc tangent, in the current angle unit. `ATN 1` is 45 in degrees.

---

### B

#### BAL
- **PC-1421 only.**
- **Format:** `BAL` — **Abbr.** `BA.` — **See also:** AMRT, ACC, [The financial variables](#the-financial-variables)
- **Purpose:** The variable with the balance of the loan after the payment that `AMRT` or `ACC` calculated last.

#### BEEP
- **Format:** `BEEP <n>` — **Abbr.** `B.`
- **Purpose:** Sounds n short tones of about 4 kHz. Decimals of n are ignored; below 1 there is no tone and no error.

#### BGNOFF / BGNON
- **PC-1421 only.**
- **Format:** `BGNOFF` · `BGNON` — **Abbr.** `BGNOF.` (BGNOFF), `BG.` (BGNON) — **See also:** COMP, AMRT,
  [Compound interest](#compound-interest)
- **Purpose:** `BGNON` sets payments at the beginning of each period, `BGNOFF` at the end. The display shows `BGN`
  while `BGNON` is in force. It affects `COMP` with `n`, `i`, `PV`, `FV` and `PMT`, and `AMRT` and `ACC`.

```
10 CLEAR :BGNOFF
20 n=4:i=2:PV=1000
30 PRINT COMP PMT               ← -262.6237527
40 BGNON
50 PRINT COMP PMT               ← -257.4742674
60 BGNOFF
```

- **Remarks:** **SHIFT** **CST** (labelled BGN) does the same by hand and switches back and forth. The setting
  survives `CLEAR`, `ERASE FIN`, `RUN`, `NEW` and switching the machine off. Pressing the **DEF** key in RUN or PRO
  mode, however, switches to payments at the end, whether a program is started or not, because the ROM clears the BGN
  symbol together with the SHIFT symbol ([ROM EDA2](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L26227)). So a program should set the mode itself, with `BGNON` or `BGNOFF`
  in one of its first lines.

---

### C

#### CALL
- **Format:** `CALL <address>` — **Abbr.** `CA.` — **See also:** POKE, CLOAD M, [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Runs the machine-code routine at the address. BASIC goes on when the routine ends with `RTN` (opcode 37).
- **Remarks:** The register J must be 1 on return ([ROM D92A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L20738)). An address outside 0–65535 is ERROR 3.

#### CFI
- **PC-1421 only.**
- **Format:** `CFI(<j>)` — **Abbr.** `CF.` — **See also:** NI, NPV, IRR, [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** Array of the cash flows for `COMP NPV` and `COMP IRR`, j = 0–19. `CFI(0)` is the flow at the
  beginning.

```
10 CFI(0)=-1000:CFI(1)=600:CFI(2)=600
20 PRINT COMP IRR               ← 13.06623863
```

- **Remarks:** The **CFi** key types the name. The array exists without `DIM`; `DIM CFI(5)` and an index outside 0–19
  are ERROR 3. An index with decimals is cut to the whole number. A flow that was never set reads 0. Without an index
  the name is ERROR 1; `CFI(*)` stands for the whole array in `PRINT #` and `INPUT #` (see
  [Cash flows](#cash-flows-npv-and-irr)).

#### CHR$
- **Format:** `CHR$ <code>` — **Abbr.** `CH.` — **See also:** ASC, [Character codes](#character-codes)
- **Purpose:** The character with the code. `CHR$ 65` is `"A"`.
- **Remarks:** Codes without a character, among them those of the small letters, are ERROR 9. `CHR$ 0` is an empty
  string.

#### CLEAR
- **Format:** `CLEAR` — **Abbr.** `CL.` — **See also:** DIM, ERASE, NEW
- **Purpose:** Deletes all variables, so that their memory is free again: `A`–`Z` become 0, `A$`–`Z$` empty, and arrays,
  variables with longer names are gone, on the PC-1421 also the financial variables and the cash flows. The program
  stays.

#### CLOAD
- **Format:** `CLOAD ["<name>"]` — **Abbr.** `CLO.` — **See also:** CSAVE, CLOAD?, PASS,
  [Cassette and printer](#cassette-and-printer-ce-126p)
- **Purpose:** Loads a program from tape in place of the one in memory: the next one, or the one with the name.
- **Remarks:** Direct command only. A `*` at the right of the display shows that the file has been found. If the name
  never comes, the search goes on until you press **BRK**. After an error the program in memory is no longer valid;
  load again or type `NEW`. A program with a password can be replaced too. Variables are kept, as long as the new
  program leaves room for them. If cash flows were in memory of a PC-1421, type `CLEAR` after loading, see the warning
  at the end of [Errors of the financial functions](#errors-of-the-financial-functions).

#### CLOAD?
- **Format:** `CLOAD? ["<name>"]` — **Abbr.** `CLO.?` — **See also:** CSAVE, CLOAD
- **Purpose:** Compares a program on tape with the one in memory, to check a recording. A difference is ERROR 8. The
  program in memory isn't changed.
- **Remarks:** Direct command only.

#### CLOAD M
- **Format:** `CLOAD M ["<name>"][;<address>]` · `CLOAD M <address>` — **Abbr.** `CLO.M` — **See also:** CSAVE M, CALL,
  [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Loads machine code saved with `CSAVE M`, to the place it was saved from or to the address given.

```
CLOAD M "CODE"
CLOAD M "CODE";&3900
```

- **Remarks:** Direct command only. Not in the manuals. The address isn't checked: code loaded over the program or the
  system memory destroys it ([ROM B5E1](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L13174)).
- **On the PC-1402** use other addresses, see [Room for machine code](#room-for-machine-code).

#### COMP
- **PC-1421 only.**
- **Format:** `COMP <variable>` · `COMP IRR(<start>)` — **Abbr.** `COM.` — **See also:**
  [What COMP calculates](#what-comp-calculates)
- **Purpose:** Calculates one financial variable from the others and stores the result in it. `COMP PMT` finds the
  payment from `n`, `i`, `PV` and `FV`. Works as a statement and as a function.

```
10 CLEAR :BGNOFF
20 PV=-200:PMT=-50:i=5.25/12:n=3*12
30 COMP FV                      ← as a statement
40 PRINT FV                     ← 2178.935143
50 PRINT 2*COMP FV              ← as a function: 4357.870286
```

- **Remarks:** The variable is one of `n`, `i`, `PV`, `FV`, `PMT`, `NPV`, `IRR`, `CST`, `SEL`, `MAR` and `MU`; any
  other name and a name in parentheses are ERROR 1. `COMP` binds to the name alone: `COMP CST*2` is twice the cost
  price. As a function it still stores its result. The result of `COMP i` should be checked, see
  [Compound interest](#compound-interest). If there is no solution, the error is ERROR 2 and the variable keeps its
  old value (see [Errors](#errors-of-the-financial-functions) for the exception, `COMP IRR` with a start value). After
  `IF` the statement needs `THEN`: `IF X=1 THEN COMP SEL`.

#### CONT
- **Format:** `CONT` — **Abbr.** `C.` — **See also:** STOP, TRON
- **Purpose:** Continues a program that was halted by `STOP` or with the **BRK** key, or that waits after a `PRINT`.
  In between, variables can be looked at and changed.
- **Remarks:** Direct command only. ERROR 9 when there is nothing to continue: after an error in the program, after its
  end, after a program line was entered, after CAL mode, **SHIFT** **CA** or switching off, and in PRO mode.

#### COS
- **Format:** `COS <angle>` — **Abbr.** none (`CO.` is CONT) — **See also:** SIN, TAN, DEGREE
- **Purpose:** Cosine, in the current angle unit. `COS 60` is 0.5 in degrees.

#### CSAVE
- **Format:** `CSAVE ["<name>"][,"<password>"]` — **Abbr.** `CS.` — **See also:** CLOAD, CLOAD?, PASS,
  [Cassette and printer](#cassette-and-printer-ce-126p)
- **Purpose:** Saves the program to tape, with a name of up to 7 characters. With a password, the program is protected
  when it is loaded again (see `PASS`).

```
CSAVE "PRO3"
CSAVE "PRO3","SECRET"
```

- **Remarks:** The computer can't tell whether the recording worked. Check it with `CLOAD?` before you change the
  program. **A protected program isn't saved, and no error is shown** ([ROM B2EA](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L12552)): remove the password with `PASS`
  first.

#### CSAVE M
- **Format:** `CSAVE M ["<name>";]<start>,<end>` — **Abbr.** `CS.M` — **See also:** CLOAD M, CALL,
  [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Saves the memory from start to end, both included, to tape.

```
CSAVE M "CODE";&3800,&39FF
```

- **Remarks:** Not in the manuals. Write the addresses as plain numbers: some calculations, for example `2^14`, destroy
  the name, and `CLOAD M` can't find the file ([ROM B384](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L12684)). An end below the start is ERROR 9. Nothing is saved while
  the program has a password.
- **On the PC-1402** use other addresses, see [Room for machine code](#room-for-machine-code).

#### CST
- **PC-1421 only.**
- **Format:** `CST` — **Abbr.** none (`CS.` is CSAVE) — **See also:** SEL, MAR / MU, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variable with the cost price.

#### CUR
- **Format:** `CUR <x>` — **Abbr.** `CU.` — **See also:** SQR, ROT
- **Purpose:** Cube root. `CUR 8` is 2, `CUR -8` is −2.
- **Remarks:** Round the result before you compare it or use it as an index, see
  [Operators and precedence](#operators-and-precedence).

---

### D

#### DATA
- **Format:** `DATA <value>[,<value>…]` — **Abbr.** `DA.` — **See also:** READ, RESTORE
- **Purpose:** Holds values for `READ`. When the program reaches a `DATA` line, it goes on behind it.

```
70 DATA 10,"ABC",2*3
```

- **Remarks:** Program only. Expressions are allowed, strings need quotes. `READ` finds only a `DATA` at the start of
  a line (a label may stand before it): with `20 A=1:DATA 5` the 5 is never read ([ROM D988](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L20841)).

#### DAYSI / DAYSII
- **PC-1421 only.**
- **Format:** `DAYSI(<date1>,<date2>)` · `DAYSII(<date1>,<date2>)` — **Abbr.** `DAY.` (DAYSI); DAYSII has none —
  **See also:** [Days between two dates](#days-between-two-dates)
- **Purpose:** Number of days from date1 to date2, negative if date2 is the earlier one. `DAYSI` counts a year of
  360 days with months of 30, as banks do; `DAYSII` uses the calendar. A date is written `MM.DDYYYY`: 1 February
  1980 is `2.011980`.

```
10 A=2.011980:B=2.011985
20 PRINT DAYSI(A,B)             ← 1800
30 PRINT DAYSII(A,B)            ← 1827
```

- **Remarks:** The display writes these words with the Roman numerals I and II at the end. Type them with their
  keys, **SHIFT** **0** and **SHIFT** **+/−**; the letters D A Y S I are not recognised. Something that isn't a
  date is ERROR 2, a string ERROR 9.

#### DECI
- **Format:** `DECI <hex digits>` · `DECI(<x>)` — **Abbr.** `DEC.` — **See also:** HEX
- **Purpose:** Turns a hexadecimal number into a decimal one. `DECI FF` is 255, like `&FF`.
- **Remarks:** In parentheses stands an expression whose decimal digits are read as hexadecimal ones: `DECI(100)` is
  256, but `DECI(FF)` is 0, because `FF` is a variable there. Numbers with ten digits and an `F` in front are
  negative: `DECI FFFFFFFFFF` is −1. The first PC-1401s call the function `DEC`.

#### DEG
- **Format:** `DEG <d.mmss>` — **Abbr.** none (`DE.` is DEGREE) — **See also:** DMS
- **Purpose:** Converts degrees, minutes and seconds to decimal degrees. 55° 10' 44.5" is written 55.10445:
  `DEG 55.10445` is 55.17902778. In the same way it converts hours and minutes: `DEG 1.30` is 1.5 hours.

#### DEGREE
- **Format:** `DEGREE` — **Abbr.** `DE.` — **See also:** RADIAN, GRAD
- **Purpose:** Sets the angle unit to degrees, for `SIN`, `COS`, `TAN`, `ASN`, `ACS`, `ATN`, `POL` and `REC`. The unit
  stays set until `RADIAN` or `GRAD`.
- **Remarks:** Switching the computer off sets the PC-1401/1402 back to degrees, while the PC-1421 keeps the unit. On
  the PC-1401/1402 **SHIFT** **DRG** changes the unit too. So a program that works with angles should set its unit
  itself.

#### DIM
- **Format:** `DIM <name>(<n>[,<m>])[*<len>][,…]` — **Abbr.** `D.` — **See also:** CLEAR, ERASE, [Variables](#variables)
- **Purpose:** Reserves an array with one or two dimensions. `DIM B(3)` has the four elements `B(0)` to `B(3)`. Numbers
  start as 0, strings as empty. `*len` is the length of each string, 1–80; without it the strings hold 16 characters.

```
10 DIM B(10),C$(4,4)*10
```

- **Remarks:** n and m are 0–255. An array can't be dimensioned twice (ERROR 3), which also happens when a program is
  started again with `GOTO` or **DEF**: begin it with `CLEAR`, or on the PC-1421 with `ERASE`. An array too large for
  the memory is ERROR 6.
- **DIM A and DIM A$** are ERROR 3 as soon as an element such as `A(1)` has been used without `DIM`, even if it was
  only read. `CLEAR` helps.

#### DMS
- **Format:** `DMS <degrees>` — **Abbr.** `DM.` — **See also:** DEG
- **Purpose:** Converts decimal degrees to degrees, minutes and seconds. `DMS 55.17902778` is 55.10445, that is
  55° 10' 44.5".

---

### E

#### EFF
- **PC-1421 only.**
- **Format:** `EFF(<n>,<apr>)` — **Abbr.** `EF.` — **See also:** APR, [Interest rates](#interest-rates-apr-and-eff)
- **Purpose:** Effective annual rate in percent of the nominal annual rate `apr`, with n compounding periods per
  year. `EFF(4,5.5)` is 5.614480916.
- **Remarks:** n = 0 is ERROR 2. A third argument or a string is ERROR 9.

#### END
- **Format:** `END` — **Abbr.** `E.` — **See also:** STOP
- **Purpose:** Ends the program. Needed where another program or a subroutine follows; at the last line it can be left
  out.

```
10 GOSUB 100
20 END
100 PRINT "HELLO"
110 RETURN
```

- **Remarks:** Program only. It must be the last statement of its line: `END:PRINT "B"` is ERROR 1.

#### ERASE
- **PC-1421 only.**
- **Format:** `ERASE <array>[,<array>…]` · `ERASE FIN` — **Abbr.** `ER.` — **See also:** FIN, CLEAR, DIM
- **Purpose:** Deletes arrays and gives their memory back. The array is named without parentheses: `ERASE B,C$`.
  `ERASE FIN` deletes the financial variables and the cash flows; all other variables keep their values. After
  `ERASE` an array can be dimensioned again; for `A()` and `A$()` see the remarks.

```
10 DIM B(5)
20 B(5)=4
30 ERASE B
40 DIM B(9)                     ← without line 30 this is ERROR 3
50 PRINT B(5)                   ← 0
```

- **Remarks:** An array that doesn't exist is no error. A single name such as `B` or `PV` is left alone: `ERASE PV`
  deletes nothing. `FIN` may stand in the list: `ERASE B,FIN`. Parentheses behind the name are ERROR 1, and so are
  `ERASE NI` and `ERASE CFI`. `ERASE` cannot delete a string array whose name has two letters: `ERASE AB$` deletes
  the simple variable `AB$` and the array `AB$()` stays ([ROM A3AB](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L8561)). `CLEAR` deletes it.
- **Reusing A():** after `ERASE A`, dimension `A()` again before any element of `A()` or `A$()` is used, even if it is
  only read. Otherwise `A(3)` is the fixed variable C, `DIM A(…)` is ERROR 3 until `CLEAR`, and the contents of an array
  `A$()` can no longer be reached ([ROM A391](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L8529)). After `ERASE A$` alone, simply dimension `A$()` again.

#### EXP
- **Format:** `EXP <x>` — **Abbr.** `EX.` — **See also:** LN, TEN
- **Purpose:** e to the power x. `EXP 1` is 2.718281828.

---

### F

#### FACT
- **Format:** `FACT <n>` — **Abbr.** `FA.`
- **Purpose:** Factorial. `FACT 5` is 120.
- **Remarks:** n is a whole number 0–69, else ERROR 2. The first PC-1401s call the function `FAC`.

#### FIN
- **PC-1421 only.**
- **Format:** `ERASE FIN` — **Abbr.** `FI.` — **See also:** ERASE
- **Purpose:** Stands for all financial variables and cash flows in `ERASE`. Elsewhere `FIN` is ERROR 1.

#### FOR … TO … STEP
- **Format:** `FOR <var>=<start> TO <limit> [STEP <step>]` — **Abbr.** `F.`, `STE.` — **See also:** NEXT
- **Purpose:** Repeats the statements up to `NEXT <var>`. `var` begins with `start` and grows by `step` (1 if left out)
  until it has passed `limit`. A negative step counts down.

```
10 FOR N=10 TO 4 STEP -3
20 PRINT N                      ← 10, 7, 4
30 NEXT N
40 PRINT N                      ← 1
```

- **Remarks:** Program only. `NEXT` makes the test, so the loop runs at least once, and afterwards the variable is past
  the limit. `limit` and `step` are read once, at the start. `STEP 0` with `start` not above `limit` never ends.
- **Nesting:** up to 5 loops, each with its own variable and the inner one closed first; a sixth is ERROR 5. A loop
  that is left with `GOTO` stays open and counts. To leave a loop early, set the variable to the limit and go to the
  `NEXT`: `IF I*I>10 LET X=I:I=9` in a loop `FOR I=1 TO 9`.
- **Names in front of TO:** `FOR I=S TO P` is stored as `FOR I=STOP` and is ERROR 1, because blanks don't separate
  words. Write `FOR I=(S) TO P`. On the PC-1421
  `TO C STEP` needs parentheses as well: `TO (C) STEP 2`.

#### FV
- **PC-1421 only.**
- **Format:** `FV` — **Abbr.** none (`F.` is FOR) — **See also:** COMP, PV, PMT, [Compound interest](#compound-interest)
- **Purpose:** The variable with the future value: what is paid or received at the end of the last period.

---

### G

#### GOSUB
- **Format:** `GOSUB <line> | "<label>"` — **Abbr.** `GOS.` — **See also:** RETURN, ON … GOSUB, GOTO
- **Purpose:** Calls the subroutine at a line. `RETURN` goes back to the statement after the `GOSUB`, also on the same
  line.

```
10 GOSUB 100:PRINT "BACK"
20 END
100 PRINT "SUB"
110 RETURN
```

- **Remarks:** Program only. Up to 10 subroutines can be open at once; one more is ERROR 5. A subroutine that is left
  with `GOTO` stays open and counts. The target follows the rules of [GOTO](#goto).

#### GOTO
- **Format:** `GOTO <line> | "<label>"` — **Abbr.** `G.` — **See also:** RUN, ON … GOTO, IF … THEN
- **Purpose:** In a program: jumps to a line. As a direct command in RUN mode: starts the program at that line. The line
  may be calculated (`GOTO A*15`). A label is a string at the beginning of a line: `GOTO "ABC"` jumps to the line
  `50 "ABC":PRINT "FOUND"`.

```
10 INPUT "NUMBER=";N
20 PRINT N*N
30 GOTO 10
```

- **Remarks:** A line that doesn't exist is ERROR 4. In a program `GOTO` must be the last statement of its line:
  `GOTO 30:PRINT "X"` is ERROR 1 ([ROM D752](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L20175)).
- **GOTO instead of RUN:** a program started with `GOTO` finds the variables and settings as they were left;
  `RUN` clears most of them first. The table under [RUN](#run) compares the two. In PRO mode the direct command is
  ERROR 9.

#### GRAD
- **Format:** `GRAD` — **Abbr.** `GR.` — **See also:** DEGREE, RADIAN
- **Purpose:** Sets the angle unit to grads; a right angle has 100.

---

### H

#### HCS / HSN / HTN
- **Format:** `HCS <x>` · `HSN <x>` · `HTN <x>` — **Abbr.** `HC.`, `HS.`, `HT.` — **See also:** AHC / AHS / AHT
- **Purpose:** Hyperbolic cosine, sine and tangent. `HCS 5` is 74.20994852, `HSN 4` is 27.2899172, `HTN 1` is
  0.761594156.

#### HEX
- **Format:** `HEX <digits>` · `HEX(<x>)` — **Abbr.** `H.` — **See also:** DECI
- **Purpose:** Shows a whole number in hexadecimal. `HEX 255` is shown as `FF.`, with the decimal point of a number.

```
10 A=200
20 PRINT HEX (A+55)             ← FF.
```

- **Remarks:** A variable, a negative number or an expression must stand in parentheses: `HEX A` is ERROR 1, and
  `HEX -1` shows just `-1.`. The result is still a number, and as soon as you calculate with it or store it, it is
  decimal again: `HEX 255+1` shows 256. There is no string of hexadecimal digits: `STR$ HEX 255` is `"255"`. A
  negative number is shown with ten digits: `HEX(-1)` is `FFFFFFFFFF.`. With a `USING` mask with `^` it is ERROR 7.

---

### I

#### i (interest rate)
- **PC-1421 only.**
- **Format:** `i` — **Abbr.** none — **See also:** n, COMP, NPV, [Compound interest](#compound-interest)
- **Purpose:** The variable with the interest rate in percent **per period**. For 6 % a year and monthly payments
  it is `i=6/12`.
- **Remarks:** A lower-case letter that only the **i** key types. `I` is an ordinary variable and not related to
  it. Any number can be stored, but `COMP n`, `PV`, `PMT`, `FV` and `NPV` with a rate of −100 or less are ERROR 2
  ([ROM 92ED](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L5096), [ROM 986A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L6061)).

#### IF … THEN
- **Format:** `IF <condition> THEN <statement> | <line> | "<label>"` · `IF <condition> <statement>` — **Abbr.** IF none,
  `T.` (THEN) — **See also:** GOTO
- **Purpose:** If the condition is true, the statement and the rest of the line are executed, or the program jumps to
  the line. If it is false, **the program goes on with the next line**. There is no ELSE.

```
10 INPUT "POINTS=";P
20 IF P<0 THEN 60
30 IF P>=50 LET R$="PASSED":GOTO 50
40 R$="FAILED"
50 PRINT R$:GOTO 10
60 END
```

- **Remarks:** Program only. The manuals are wrong about the rest of the line: they say that the statements after a `:` are
  executed whether the condition is true or not. The ROM skips them if it is false ([ROM DA66](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L21081)), so in line 30 the `GOTO`
  belongs to the condition.
- **Condition:** usually a comparison, also several with `AND` and `OR`. A number alone is true if it is above 0, so
  `IF NOT (…)` is never true, see [AND / OR / NOT](#and--or--not).
- **Assignments need LET:** `IF X=1 THEN B=5` takes `B=5` for a line to jump to and is ERROR 4. Write
  `IF X=1 LET B=5`. For the financial variables of the PC-1421 see [The financial variables](#the-financial-variables).
- **After a jump** nothing may follow: `IF X=1 THEN 50:PRINT "X"` is ERROR 1, but only once the condition is true.
- **A variable in front of a keyword:** blanks don't separate words, so `X=F OR …` becomes `FOR` and `X=T AND …` becomes
  `TAN`. On the PC-1421 `IF X=A PRINT "EQ"` is stored as `IF X=APR INT "EQ"` as well and is ERROR 9. Use `THEN` or
  parentheses: `IF X=A THEN PRINT "EQ"`, `IF (X=F) OR Y=1 THEN 50`.

#### INKEY$
- **Format:** `INKEY$` — **Abbr.** `INK.` — **See also:** INPUT
- **Purpose:** The key that is held down at this moment, as a string of one character. The program doesn't wait:
  without a key the string is empty. To wait for a key, ask in a loop:

```
10 PAUSE "PRESS A KEY"
20 A$=INKEY$
30 IF A$="" THEN 20
40 PRINT A$
```

- **Remarks:** **ENTER**, **C·CE**, **SHIFT**, **DEF** and the arrow keys give an empty string, too. A key that was
  pressed and released before `INKEY$` runs is lost. In a program started with **DEF**, the first `INKEY$` can return
  the key of the label, if it is still held down.
- **Blank display:** the display is blank while a program is running. A prompt for the loop must therefore be shown with
  `PAUSE` or `WAIT <n>:PRINT` first, and it is gone while the loop waits.
- The manuals say that `INKEY$` reads the display after `PRINT` or `PAUSE`. It doesn't; it reads the key there too.

#### INPUT
- **Format:** `INPUT ["<prompt>"{; | ,}]<variable>[,["<prompt>"{; | ,}]<variable>…]` — **Abbr.** `I.` — **See also:** AREAD,
  INKEY$
- **Purpose:** Asks for values. The program waits until the answer is finished with **ENTER**.

Without a prompt the display shows `?`, which says little about what is wanted. With a prompt, the character behind it
decides what happens to the prompt while the answer is typed:

| Statement | Display while `25` is typed |
|-----------|-----------------------------|
| `INPUT A` | `25`, the `?` disappears |
| `INPUT "A=";A` | `A=25`, the prompt stays |
| `INPUT "A=",A` | `25`, the prompt disappears and leaves all 16 columns for the answer |

```
10 INPUT "PRICE=";P,"QTY=";Q
20 PRINT P*Q
```

- **ENTER alone** keeps the old value of the variable, but also **skips the rest of the line** ([ROM C978](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L16986)). In the
  example, **ENTER** at `PRICE=` means that `QTY=` is never asked. Where an answer may be left out, give each `INPUT`
  a line of its own. The manuals don't mention this.
- **Numbers:** the answer may be an expression, such as `5+6` or `X+1`. For the same reason letters are no error:
  `ABC` is read as a variable and usually gives 0.
- **Strings** are typed without quotes. The answer ends at a quote, so `"HI"` gives an empty string. `A$`–`Z$` take 7
  characters, longer names 16; the rest is cut off. Type words letter by letter: a keyword key such as **SHIFT** **Z**
  is ERROR 1 in a string answer.
- **Errors:** an answer that can't be calculated shows an error, for example ERROR 9 for `"HI"` as a number. The
  question is still open: press **C·CE** and type the answer again.
- **Remarks:** Program only. The prompt must be text in quotes, not a string variable.

#### INPUT#
- **Format:** `INPUT# ["<name>";]<variable>[,<variable>…]` — **Abbr.** `I.#` — **See also:** PRINT#,
  [Cassette and printer](#cassette-and-printer-ce-126p)
- **Purpose:** Reads values from tape that were saved with `PRINT#`. The variables are written as described there.

```
10 DIM D(3)
20 AB=0
30 INPUT# "DATA1";A,AB,D(*)
```

- **Remarks:** Works also as a direct command. Arrays and variables with longer names must exist before (ERROR 3), hence
  lines 10 and 20. The same applies to the financial variables of the PC-1421: after `RUN` or `CLEAR`, write for example
  `PV=0,i=0` before `INPUT# PV,i`.
  An array must have the same size as the saved one, otherwise ERROR 8.
- **The kind must match:** a value saved from one of the variables `A`–`Z` can be read only into one of these, and a
  value saved from a variable with a longer name only into such a one. Otherwise ERROR 8, as with a faulty signal.
- **`D*` is one block:** what was saved with `D*` must be read with `D*` again, and what was saved with `D,E,F` with
  single names. Mixed up, `INPUT# D,E,F` is ERROR 1, and `INPUT# D*` reads only the first value, without an error.
- **Different number of values:** the rest on the tape is ignored; the next `INPUT#` can't go on there, it looks for a
  new file. So save the number of elements in a file of its own if the size of the array is to be read first. If the
  tape holds fewer values than variables are named, the computer waits for more; press **BRK**. If another recording
  follows, it is ERROR 8. The values read so far are kept.
- **Number or string?** For `A`–`Z` the computer doesn't check the type. If a saved `A` is read into `B$`, the error
  comes only when `B$` is used (ERROR 9).

#### INT
- **Format:** `INT <x>` — **Abbr.** none
- **Purpose:** The largest whole number that isn't above x. `INT PI` is 3, `INT -2.5` is −3.
- **Remarks:** `INT` takes only the next value: `INT 7/2` is 3.5, `INT (7/2)` is 3.
- **INT on the PC-1421:** put a value that begins with `E` or with a point in parentheses: `INT (E)`, `INT (EXP X)`,
  `INT (.7)`. Blanks don't separate words, so `INT E` is read as the variable [INTE](#inte) and gives a wrong number
  without an error.

#### INTE
- **PC-1421 only.**
- **Format:** `INTE` — **Abbr.** `INT.` — **See also:** AMRT, PRN, SPRN / SINTE
- **Purpose:** The variable with the interest part of the payment that `AMRT` or `ACC` calculated last.
- **Remarks:** `INT E` and `INT .7` are read as `INTE` too, see [INT](#int).

#### IRR
- **PC-1421 only.**
- **Format:** `IRR` · `COMP IRR(<start>)` — **Abbr.** `IR.` — **See also:** NPV, CFI, NI,
  [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** The variable with the internal rate of return in percent per period: the rate at which the cash flows
  have the net present value 0.

---

### L

#### LEFT$
- **Format:** `LEFT$(<string>,<n>)` — **Abbr.** `LEF.` — **See also:** MID$, RIGHT$
- **Purpose:** The first n characters. `LEFT$("ABCDEF",2)` is `"AB"`.
- **Remarks:** A shorter string is returned whole. n outside 0–80 is ERROR 3.

#### LEN
- **Format:** `LEN <string>` — **Abbr.** none (`LE.` is LET)
- **Purpose:** The number of characters. `LEN "ABCDEF"` is 6.
- **Wrong result:** in an expression that begins with another string, `LEN` can damage that string, and no error is
  shown ([ROM 87C4](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L2029)). It happens with `STR$` or `CHR$` in front of the `LEN`, and when further strings follow the `LEN`. With `A$="ABC"` and
  `B$="XY"`:

| Expression | Result | Correct |
|------------|--------|---------|
| `A$+STR$ LEN B$` | `2BCX` | `ABC2` |
| `"N="+STR$ LEN A$` | `3=A` | `N=3` |
| `LEFT$(A$,LEN A$-LEN B$)` | `X` | `A` |

  The safe way is to calculate the length first: `N=LEN A$-LEN B$`, then `LEFT$(A$,N)`. A single `LEN` as the number
  in `LEFT$`, `MID$` or `RIGHT$` is right, as in `LEFT$(A$,LEN A$-1)`.

#### LET
- **Format:** `[LET] <variable>=<expression>[,<variable>=<expression>…]` — **Abbr.** `LE.` — **See also:** IF … THEN
- **Purpose:** Assigns values. The word can be left out, except in an `IF`.

```
10 LET A=10
20 B=5*A,C$="TOTAL"
```

- **Remarks:** With the word `LET`: program only; `A=5` can be typed directly. Numbers and strings don't mix: `A$=5` is
  ERROR 9. Use `STR$` and `VAL` to convert.

#### LIST
- **Format:** `LIST [<line> | "<label>"]` — **Abbr.** `L.` — **See also:** LLIST
- **Purpose:** Shows the program in PRO mode, from the first line, the line given or the line with the label. If the
  number doesn't exist, the next line is shown; behind the last line it is ERROR 4. **↓** and **↑** go on to the other
  lines.
- **Remarks:** Direct command only; in RUN mode ERROR 9. With a password nothing is shown.

#### LLIST
- **Format:** `LLIST` · `LLIST <line>` · `LLIST <from>,<to>` · `LLIST <from>,` · `LLIST ,<to>` — **Abbr.** `LL.` —
  **See also:** LIST, LPRINT
- **Purpose:** Prints the program, one line or a range of lines. Works in RUN and PRO mode. A label can stand for a
  line: `LLIST "B",`.
- **Remarks:** Direct command only. For a number that doesn't exist the next line is taken, also as the last line of
  the range; a number behind the last line of the program is ERROR 4. To print to the end, write `LLIST 30,`. from and to must lead to different lines,
  else ERROR 1 ([ROM DDE9](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L22060)). Without a printer or with a password nothing happens.

#### LN
- **Format:** `LN <x>` — **Abbr.** none — **See also:** LOG, EXP
- **Purpose:** Natural logarithm. `LN 100` is 4.605170186. x must be above 0, else ERROR 2.

#### LOG
- **Format:** `LOG <x>` — **Abbr.** `LO.` — **See also:** LN, TEN
- **Purpose:** Logarithm to base 10. `LOG 100` is 2. x must be above 0, else ERROR 2.

#### LPRINT
- **Format:** as [PRINT](#print), without `PRINT=` — **Abbr.** `LP.` — **See also:** LLIST,
  [Cassette and printer](#cassette-and-printer-ce-126p)
- **Purpose:** Prints values on the CE-126P. The items are arranged as on the display, but on 24 columns: a single
  number stands on the right, a single string on the left, two items with `,` have a half of 12 columns each, and
  items with `;` follow one another. Longer text continues on the next line. The program doesn't wait.

```
10 LPRINT "TOTAL",P*Q
20 LPRINT USING "####.##";A;B
```

- **Remarks:** Program only. `LPRINT` without an item is ERROR 1; `LPRINT " "` prints an empty line. Without a printer
  the statement is skipped.

---

### M

#### MAR / MU
- **PC-1421 only.**
- **Format:** `MAR` · `MU` — **Abbr.** `MA.` (MAR); MU has none (`M.` is MEM) — **See also:** CST, SEL, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variables with the profit in percent: `MAR`, the margin, of the selling price; `MU`, the
  mark-up, of the cost price.
- **Remarks:** `COMP CST` and `COMP SEL` use whichever of the two was named last, even if it was only read (ROM
  1A99).

#### MDF
- **PC-1421 only.**
- **Format:** `MDF <x>` — **Abbr.** `MD.` — **See also:** USING, [Formatting output](#formatting-output)
- **Purpose:** Rounds x to the number of decimals of the `USING` format in force. `USING` alone only cuts off what
  doesn't fit on the display, and the number keeps all its digits.

```
10 USING "####.##"
20 A=2.345
30 PRINT A                      ← 2.34
40 PRINT MDF A                  ← 2.35
```

- **Remarks:** `MDF` binds to the next value only; put an expression in parentheses: `MDF (A*B)`. Without a format, or
  with one without a point such as `"####"`, it doesn't round. To round to whole numbers, write the point: `"####."`.
  A result that doesn't fit the format is ERROR 2.

#### MEM
- **Format:** `MEM` — **Abbr.** `M.` — **See also:** CLEAR
- **Purpose:** The number of free bytes for the program and the variables. After `NEW` it is 3534 on the PC-1401,
  9678 on the PC-1402 and 3454 on the PC-1421. After `CLEAR`, this number minus `MEM` is the length of the program.

#### MID$
- **Format:** `MID$(<string>,<start>,<n>)` — **Abbr.** `MI.` — **See also:** LEFT$, RIGHT$
- **Purpose:** n characters from position start; the first one is 1. `MID$("ABCDEF",2,3)` is `"BCD"`.
- **Remarks:** Behind the end of the string there is nothing more to return: `MID$("ABCDEF",5,9)` is `"EF"`. A start
  outside 1–80 or n outside 0–80 is ERROR 3.

---

### N

#### n (number of periods)
- **PC-1421 only.**
- **Format:** `n` — **Abbr.** none — **See also:** i, COMP, [Compound interest](#compound-interest)
- **Purpose:** The variable with the number of periods, which is also the number of payments.
- **Remarks:** A lower-case letter that only the **n** key types. `N` is an ordinary variable and not related to it.
  `COMP n` doesn't round: with `PV=1000`, `i=2` and `PMT=-300` the result is 3.484026157.

#### NEW
- **Format:** `NEW` — **Abbr.** none — **See also:** CLEAR, PASS
- **Purpose:** Deletes the program and all variables.
- **Remarks:** Only in PRO mode; in RUN mode and in a program it is ERROR 9. The manuals say that `NEW` also deletes a
  program with a password. It doesn't, and shows no error ([ROM D458](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L19501)); see [PASS](#pass).

#### NEXT
- **Format:** `NEXT <var>` — **Abbr.** `N.` — **See also:** FOR … TO … STEP
- **Purpose:** Ends a `FOR` loop: changes the variable by the step and repeats the loop until the limit is passed.
- **Remarks:** Program only. The variable must be named; `NEXT` alone is ERROR 1. Without an open loop of that variable
  it is ERROR 5.

#### NI
- **PC-1421 only.**
- **Format:** `NI(<j>)` — **Abbr.** none (`N.` is NEXT) — **See also:** CFI, NPV, IRR,
  [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** Array of the counts for the cash flows: `CFI(j)` happens `NI(j)` times in a row, in periods that
  follow each other. Up to the highest index in use, a count that was not set is 1. Behind it
  `NI` reads 0, so a program can find the last entry: it is the one before the first `NI(j)` that is 0.
- **Remarks:** **SHIFT** **CFi** types the name. The value must be a whole number from 1 to 99, else ERROR 3. The
  index follows the rules of `CFI`. A count stays until it is set again or deleted with `ERASE FIN` or `CLEAR`, even
  where `NI` reads 0 (see [Cash flows](#cash-flows-npv-and-irr)).

#### NPV
- **PC-1421 only.**
- **Format:** `NPV` — **Abbr.** `NP.` — **See also:** IRR, CFI, NI, i, [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** The variable with the net present value of the cash flows at the rate `i`.

---

### O

#### ON … GOSUB
- **Format:** `ON <k> GOSUB <target>[,<target>…]` — **Abbr.** `O.`, `GOS.` — **See also:** GOSUB, ON … GOTO
- **Purpose:** Calls the k-th subroutine of the list. Decimals of k are cut off. After its `RETURN` the program goes on
  with the statement after the list.

```
10 INPUT K
20 ON K GOSUB 100,200:PRINT "BACK"
30 GOTO 10
100 PRINT "FIRST":RETURN
200 PRINT "SECOND":RETURN
```

- **Remarks:** Program only. If k is below 1 or larger than the list, nothing is called and the statement after the list
  follows; in the example only `BACK` appears. The manuals say the next line follows. The targets are lines or labels as
  in [GOTO](#goto), but `ON` counts every comma, so an array element like `B(1,2)` can't be used there.

#### ON … GOTO
- **Format:** `ON <k> GOTO <target>[,<target>…]` — **Abbr.** `O.`, `G.` — **See also:** GOTO, ON … GOSUB
- **Purpose:** Jumps to the k-th target of the list.

```
20 ON K GOTO 100,200,300
30 PRINT "NOT 1, 2 OR 3"
```

- **Remarks:** Program only. The rules for k and the targets are those of `ON … GOSUB`. Put nothing behind the list:
  when `ON` jumps, a further statement on the line is ERROR 1.

---

### P

#### PASS
- **Format:** `PASS "<password>"` — **Abbr.** `PA.` — **See also:** CSAVE, NEW
- **Purpose:** Protects the program. It can still be run, but not listed, changed, saved or deleted with `NEW`. The same
  command with the same password removes the protection.

```
PASS "SECRET"
```

- **Remarks:** Direct command only. The first 7 characters count. A wrong password is ERROR 9; without a program
  `PASS` is ERROR 1. While the protection is on, the forbidden commands do nothing and show no error. If the password
  is lost, the program can only be replaced: with `CLOAD`, or with **ALL RESET**, which clears the whole memory.

#### PAUSE
- **Format:** as [PRINT](#print), without `PRINT=` — **Abbr.** `PAU.` — **See also:** PRINT, WAIT
- **Purpose:** Like `PRINT`, but the program goes on by itself after about 0.9 seconds, whatever `WAIT` says.
- **Remarks:** Program only. `PAUSE` always shows on the display, also after `PRINT=LPRINT`.

#### PEEK
- **Format:** `PEEK <address>` — **Abbr.** `PE.` — **See also:** POKE, [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** The byte at the address, 0–255.
- **Remarks:** Not in the manuals. An address outside 0–65535 is ERROR 3. The CPU ROM at 0–8191 can't be read; `PEEK`
  returns INT(address/256) there.

#### PI
- **Format:** `PI` — **Abbr.** none
- **Purpose:** The number π, 3.141592654.

#### PMT
- **PC-1421 only.**
- **Format:** `PMT` — **Abbr.** `PM.` — **See also:** COMP, AMRT, [Compound interest](#compound-interest)
- **Purpose:** The variable with the payment in each period.

#### POKE
- **Format:** `POKE <address>,<byte>[,<byte>…]` — **Abbr.** `POK.` — **See also:** PEEK, CALL,
  [Machine code from BASIC](#machine-code-from-basic)
- **Purpose:** Writes the bytes to the address and the ones after it.

```
POKE &3900,&37
```

- **Remarks:** Not in the manuals. Addresses are 0–65535, bytes 0–255, else ERROR 3. The address isn't checked: a wrong
  one can destroy the program or hang the computer.
- **On the PC-1402** use other addresses, see [Room for machine code](#room-for-machine-code).

#### POL
- **Format:** `POL(<x>,<y>)` — **Abbr.** `PO.` — **See also:** REC, DEGREE
- **Purpose:** Converts rectangular to polar coordinates. The distance is the result and is stored in `Y`; the angle,
  in the current unit, is stored in `Z`. After `POL(3,4)`, `Y` is 5 and `Z` is 53.13010235 in degrees.
- **Remarks:** The old values of `Y` and `Z` are lost.

#### PRINT
- **Format:** `PRINT <item>` · `PRINT <item>,<item>` · `PRINT <item>;<item>[;<item>…]` · `PRINT=LPRINT` · `PRINT=PRINT`;
  an item is `[USING <mask>;]<value>` — **Abbr.** `P.` — **See also:** PAUSE, WAIT, USING
- **Purpose:** Shows values on the display and waits for **ENTER**. With `WAIT <n>` it waits for a fixed time instead.

The display has one line of 16 columns, and each `PRINT` starts it anew. The character between the items decides how
they share these columns:

| Between the items | Arrangement | With `A=123`, `B=456`, `X$="ABCDEF"` |
|-------------------|-------------|--------------------------------------|
| one item only | numbers on the right, strings on the left | `PRINT A` → `[            123.]` |
| `,` (two items) | each item has a half of 8 columns and is placed there in the same way | `PRINT X$,B` → `[ABCDEF      456.]` |
| `;` (two or more) | one behind the other from the left, without a space | `PRINT A;B;X$` → `[123.456.ABCDEF]` |

- **Too long:** what goes beyond the 16 columns isn't shown. With `,` a string should have at most 8 characters; what
  stands behind the eighth can be overwritten or cut off. A number that is too long for
  its half is shortened: `PRINT 1/3,2/3` shows `3.3E-01 6.6E-01`.
- **A space between numbers** must be printed: `PRINT A;" ";B`.
- **Printer:** `PRINT=LPRINT` sends the output of all following `PRINT` statements to the printer, `PRINT=PRINT` or
  `RUN` back to the display. Without a connected printer `PRINT=LPRINT` has no effect.
- **Remarks:** Program only, except `PRINT=LPRINT` and `PRINT=PRINT`. To see a value by hand, just type its name.
  `PRINT` without an item, a `;` at the end and a third item after a `,` are ERROR 1.

#### PRINT#
- **Format:** `PRINT# ["<name>";]<variable>[,<variable>…]` — **Abbr.** `P.#` — **See also:** INPUT#,
  [Cassette and printer](#cassette-and-printer-ce-126p)
- **Purpose:** Saves the values of variables to tape, in a file with a name of up to 7 characters.

Only variables can be saved, not expressions. How a variable is written decides how much is saved:

| Written as | Saves |
|------------|-------|
| `A`, `X$`, `A(5)` | one of the variables `A`–`Z`; `A(5)` is `E` |
| `D*`, `A(10)*` | `D` or `A(10)` and all the following ones up to `Z`, and `A(27)`, `A(28)` … if they exist |
| `AB`, `XY$` | one variable with a longer name; on the PC-1421 also a financial one, such as `PV` |
| `B(*)`, `N$(*)` | all elements of an array |

```
10 DIM D(3)
20 A=5,AB=1.5,D(3)=13
30 PRINT# "DATA1";A,AB,D(*)
```

- **Remarks:** Works also as a direct command. A single element of an array from `DIM` can't be saved, and the variables
  must exist (ERROR 3). `PRINT#` without a variable is ERROR 1.

#### PRN
- **PC-1421 only.**
- **Format:** `PRN` — **Abbr.** none (`PR.` is PRINT) — **See also:** AMRT, INTE, SPRN / SINTE
- **Purpose:** The variable with the principal part of the payment that `AMRT` or `ACC` calculated last.

#### PV
- **PC-1421 only.**
- **Format:** `PV` — **Abbr.** none (`P.` is PRINT) — **See also:** COMP, FV, PMT,
  [Compound interest](#compound-interest)
- **Purpose:** The variable with the present value: the amount at the beginning, such as a loan.

---

### R

#### RADIAN
- **Format:** `RADIAN` — **Abbr.** `RAD.` — **See also:** DEGREE, GRAD
- **Purpose:** Sets the angle unit to radians. `ASN 1` is then 1.570796327.

#### RANDOM
- **Format:** `RANDOM` — **Abbr.** `RA.` — **See also:** RND
- **Purpose:** Starts a new sequence of random numbers. Without it, `RND` gives the same numbers each time the
  computer has been switched on. That is useful while a program is tested; in a finished game, put `RANDOM` at the
  start.

#### RCP
- **Format:** `RCP <x>` — **Abbr.** `RC.`
- **Purpose:** The reciprocal 1/x. `RCP 5` is 0.2.

#### READ
- **Format:** `READ <variable>[,<variable>…]` — **Abbr.** `REA.` — **See also:** DATA, RESTORE
- **Purpose:** Assigns the next values of the `DATA` lines to the variables. The first `READ` after `RUN` begins with
  the first `DATA` line of the program.

```
10 DIM B(3)
20 FOR K=0 TO 3
30 READ B(K)
40 NEXT K
50 DATA 10,20,30,40
```

- **Remarks:** Program only. When there are no more values, `READ` is ERROR 5. A string for a number variable, or the
  other way round, is ERROR 9.
- **Labels on a line of their own:** a `DATA` line directly behind a line that holds only a label, such as `20 "X"`, is
  skipped ([ROM D988](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L20841)). Put another statement behind the label: `20 "X":REM`.

#### REC
- **Format:** `REC(<r>,<angle>)` — **Abbr.** none (`RE.` is RETURN) — **See also:** POL, DEGREE
- **Purpose:** Converts polar to rectangular coordinates. x is the result and is stored in `Y`, y is stored in `Z`.
  After `REC(7,50)` in degrees, `Y` is 4.499513268 and `Z` is 5.362311102.
- **Remarks:** The old values of `Y` and `Z` are lost.

#### REM
- **Format:** `REM <text>` — **Abbr.** none
- **Purpose:** A comment. Everything up to the end of the line is ignored, also a `:`.
- **Remarks:** Program only. Behind another statement it needs a `:` in front: `20 A=1:REM START`.

#### RESTORE
- **Format:** `RESTORE [<line> | "<label>"]` — **Abbr.** `RES.` — **See also:** READ, DATA
- **Purpose:** Lets the next `READ` begin again with the first `DATA` line, or with the first one from the given line
  on.
- **Remarks:** Program only. The line must exist, else ERROR 4, and a `DATA` in this line itself is read ([ROM DA04](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L20958)). The
  manuals say that reading begins with a line of a higher number.

#### RETURN
- **Format:** `RETURN` — **Abbr.** `RE.` — **See also:** GOSUB, ON … GOSUB
- **Purpose:** Ends a subroutine and goes on with the statement after the `GOSUB`.
- **Remarks:** Program only. Without a `GOSUB` it is ERROR 5. It must be the last statement of its line, else ERROR 1.

#### RIGHT$
- **Format:** `RIGHT$(<string>,<n>)` — **Abbr.** `RI.` — **See also:** LEFT$, MID$
- **Purpose:** The last n characters. `RIGHT$("ABCDEF",3)` is `"DEF"`.
- **Remarks:** A shorter string is returned whole. n outside 0–80 is ERROR 3.

#### RND
- **Format:** `RND <x>` — **Abbr.** `RN.` — **See also:** RANDOM
- **Purpose:** A random number. `RND 6` is a whole number from 1 to 6, like a die. With x from 0 to below 1 the result
  lies between 0 and 1.
- **Remarks:** An x with decimals is rounded up: `RND 2.5` gives 1, 2 or 3.

#### ROT
- **Format:** `<x> ROT <n>` — **Abbr.** `RO.` — **See also:** CUR, SQR
- **Purpose:** The n-th root of x. `125 ROT 3` is 5.
- **Remarks:** Round the result before you compare it or use it as an index, see
  [Operators and precedence](#operators-and-precedence).

#### RUN
- **Format:** `RUN [<line> | "<label>"]` — **Abbr.** `R.` — **See also:** GOTO, CONT
- **Purpose:** Starts the program at its first line or at the given one, after clearing away most of what
  earlier programs and direct commands left behind. The variables `A`–`Z` and `A$`–`Z$` keep their values, because they
  have a fixed place outside the program memory.

```
RUN                             ← from the first line
RUN 100                         ← from line 100
RUN "B"                         ← from the line with the label "B"
```

- **RUN or GOTO:** a program can also be started with `GOTO 100` or with the **DEF** key and a label. These don't
  clean up first, so the program can go on working with values typed in by hand or left by its last run. The table
  shows what a program finds when it starts:

| | Started with `RUN` | Started with `GOTO` or **DEF** |
|---|-------|------|
| `A`–`Z`, `A$`–`Z$` | old values | old values |
| Variables with longer names, such as `AB` | deleted: 0 or empty | old values |
| Arrays | deleted: `DIM` needed again | still there, with their values; a second `DIM` is ERROR 3 |
| Financial variables and cash flows (PC-1421) | deleted: 0 | old values |
| `WAIT` | `PRINT` waits for **ENTER** again | time set last |
| `USING` | no format | format set last |
| `PRINT=LPRINT` | off: `PRINT` goes to the display | as set last |
| `READ` | begins with the first `DATA` | goes on behind the value read last |
| Angle unit, trace mode | as set last | as set last |
| BGN (PC-1421) | as set last | as set last; **DEF** switches it off |

Loops and subroutines left open by the last run are closed in both cases. Entering or changing a program line also
resets `USING`, `WAIT`, `PRINT=LPRINT` and the place for `READ`.

- **Remarks:** Direct command only, in RUN mode; in PRO mode it is ERROR 9. A line that doesn't exist is ERROR 4.

---

### S

#### SEL
- **PC-1421 only.**
- **Format:** `SEL` — **Abbr.** `SE.` — **See also:** CST, MAR / MU, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variable with the selling price.

#### SGN
- **Format:** `SGN <x>` — **Abbr.** `SG.` — **See also:** ABS
- **Purpose:** The sign: 1 for a positive x, 0 for 0, −1 for a negative x.

#### SIN
- **Format:** `SIN <angle>` — **Abbr.** none on the PC-1421, `SI.` on the PC-1401/1402 — **See also:** COS, TAN, DEGREE
- **Purpose:** Sine, in the current angle unit. `SIN 30` is 0.5 in degrees.
- **Remarks:** On the PC-1421 `SI.` and `SIN.` are abbreviations of `SINTE`. So write a zero before the point there:
  `SIN 0.5`.

#### SINTE / SPRN
- **PC-1421 only.**
- **Format:** `SINTE` · `SPRN` — **Abbr.** `SI.` (SINTE), `SP.` (SPRN) — **See also:** ACC, PRN, INTE
- **Purpose:** The variables with the sums of the interest parts (`SINTE`) and of the principal parts (`SPRN`) that
  `ACC` calculated.
- **Remarks:** `SIN.` means `SINTE` too. So `SIN .5` becomes `SINTE 5` and is ERROR 1; type `SIN 0.5`.

#### SQR
- **Format:** `SQR <x>` — **Abbr.** `SQ.` — **See also:** SQU, CUR, ROT
- **Purpose:** Square root, also entered with the **√** key. `SQR 4` is 2. A negative x is ERROR 2.

#### SQU
- **Format:** `SQU <x>` — **Abbr.** none (`SQ.` is SQR) — **See also:** SQR
- **Purpose:** Square. `SQU 3` is 9.

#### STOP
- **Format:** `STOP` — **Abbr.** `S.` — **See also:** CONT, END
- **Purpose:** Halts the program, for testing. The display shows `BREAK IN 20` with the line number. Look at the
  variables by typing their names, then continue with `CONT`, or line by line with **↓**. If such a line asks with
  `INPUT`, finish the answer with **↓** too; after **ENTER** the program runs on.
- **Remarks:** Program only.

#### STR$
- **Format:** `STR$ <x>` — **Abbr.** `STR.` — **See also:** VAL
- **Purpose:** The number as a string. `STR$ 1.59` is `"1.59"`. There is no space in front of positive numbers and no
  point behind whole ones, so `STR$` also helps to print a number without its point: `PRINT STR$ A;" PIECES"`.
- **Remarks:** A `USING` mask has no effect on it. For `STR$ LEN` see the warning at [LEN](#len). The display rounds
  the tenth digit of a calculation, `STR$` cuts it: `STR$ PI` ends in 3, `PI` in 4. With a variable both are the same.

---

### T

#### TAN
- **Format:** `TAN <angle>` — **Abbr.** `TA.` — **See also:** SIN, COS, DEGREE
- **Purpose:** Tangent, in the current angle unit. `TAN 45` is 1 in degrees; `TAN 90` is ERROR 2.

#### TEN
- **Format:** `TEN <x>` — **Abbr.** `TE.` — **See also:** LOG, EXP
- **Purpose:** 10 to the power x. `TEN 3` is 1000.

#### TROFF
- **Format:** `TROFF` — **Abbr.** `TROF.` — **See also:** TRON
- **Purpose:** Switches the trace mode off.

#### TRON
- **Format:** `TRON` — **Abbr.** `TR.` — **See also:** TROFF, STOP
- **Purpose:** Switches the trace mode on, for testing. The program halts after each line and shows its number, as in
  `20:`. **↓** executes the next line, **↑** shows the line just executed. Variables can be looked at as after `STOP`.

```
10 TRON
20 FOR I=1 TO 3
30 NEXT I
40 TROFF
```

With **↓** pressed each time, this shows `10:`, `20:`, three times `30:`, and `40:`.

- **Remarks:** Several statements on one line are executed together; the manuals say that the program halts after each
  statement. It also halts after a jump within a line, such as a `GOSUB` followed by `:` ([ROM CDD4](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L18041)). The trace mode
  stays on after the program ends and for the next `RUN`, until `TROFF`, **SHIFT** **C·CE** (CA), CAL mode or
  switching off.

---

### U

#### USING
- **Format:** `USING <mask>` · `USING` · `PRINT USING <mask>;<item>…` — **Abbr.** `U.` — **See also:** MDF, PRINT,
  [Formatting output](#formatting-output)
- **Purpose:** Sets how numbers and strings are shown: how many digits and decimals, how many characters. The mask is
  a string or a string variable; `A$`–`Z$` hold only 7 characters of it, so use a longer name such as `XY$`. It stays
  in force until it is replaced, also when it stands inside a `PRINT`. `USING` alone and `RUN` remove it. The formats
  for numbers and for strings are replaced separately, see [Formatting output](#formatting-output).

```
10 USING "####.##"
20 PRINT 25                     ← 25.00
30 PRINT USING "##.#";PI        ← 3.1
40 PRINT 2.547                  ← 2.5, the new mask is still in force
```

- **Remarks:** A character that isn't allowed in a mask is ERROR 1; on the PC-1401/1402 this includes the `,`.
- **Direct calculations:** on the PC-1421 the results of direct calculations in RUN mode follow the mask too. If they
  suddenly look wrong or give ERROR 7, type `USING`. The PC-1401/1402 show such results without the mask.

---

### V

#### VAL
- **Format:** `VAL <string>` — **Abbr.** `V.` — **See also:** STR$
- **Purpose:** The number at the start of the string. `VAL "1.59"` is 1.59.
- **Remarks:** Reading ends at the first character that doesn't belong to a number: `VAL "12AB"` is 12, `VAL "ABC"` is
  0. Spaces are ignored: `VAL "1 2"` is 12. Expressions aren't calculated: `VAL "2+3"` is 2.

---

### W

#### WAIT
- **Format:** `WAIT <n>` · `WAIT` — **Abbr.** `W.` — **See also:** PRINT, PAUSE
- **Purpose:** Decides how a `PRINT` ends. After `WAIT <n>` the program goes on by itself after n/59 seconds; `WAIT`
  alone makes it wait for **ENTER** again.

```
10 WAIT 59
20 PRINT "ONE SECOND"
30 WAIT
40 PRINT "UNTIL ENTER"
```

- **Remarks:** n is 0–65535 (about 19 minutes); other values are ERROR 3. With `WAIT 0` nothing can be read, because the
  display is blank while a program is running. `RUN` sets `WAIT` back.

---

## Formatting output

Without a format, a number is shown with all its digits, up to 10. For columns of amounts this is hard to read.
[USING](#using) sets a mask, in which each character stands for one column:

| Character | Meaning |
|-----------|---------|
| `#` | One digit. The first `#` is for the sign, also in front of positive numbers, so `"####"` shows −999 to 999. At most 11 count in front of the point. |
| `.` | The decimal point. Missing decimals are shown as 0, further ones are cut off. |
| `,` | **PC-1421 only;** ERROR 1 on the PC-1401/1402. Separators between groups of three digits. One `,` anywhere in the mask is enough. The separators take columns of their own. |
| `^` | The number is shown with an exponent. Two `#` belong in front of the point (sign and one digit), up to 9 behind it. |
| `&` | One character of a string. Shorter strings are filled with spaces, longer ones cut. |

The brackets in these examples mark the columns the mask takes:

| Mask | Value | Shown |
|------|-------|-------|
| `"####"` | 25 | `[  25]` |
| `"####"` | 1000 | ERROR 7, no column left for the sign |
| `"####.##"` | 2.547 | `[   2.54]` |
| `",#####.##"` (PC-1421 only) | 2400 | `[ 2,400.00]` |
| `"##.##^"` | 125 | `[ 1.25E 02]` |
| `"##.##^"` | −365.278 | `[-3.65E 02]` |
| `"&&&&&&"` | `"ABCDEFGHI"` | `[ABCDEF]` |

**Rounding.** The mask cuts: 2.547 becomes 2.54. On the PC-1421 use [MDF](#mdf) for amounts: `PRINT MDF A`. On the
PC-1401 and PC-1402 calculate it, for two decimals and positive amounts with `PRINT INT (A*100+.5)/100`.

**Several items.** The mask applies to every number and every string of the `PRINT`. A mask can hold one part for
numbers and one for strings, as in `PRINT USING "###.##&&";25;"CR"`, which shows ` 25.00CR`. A string ignores a mask
for numbers, and the other way round.

**Number and string masks are kept separately.** `USING "&&&"` sets the format for strings only; the last mask for
numbers stays in force, and the other way round. In this program the 100 doesn't fit, although line 20 seems to have
set a new format:

```
10 USING "##.##"
20 PRINT USING "&&&";"ABCDE"    ← ABC
30 PRINT 100                    ← ERROR 7
```

`USING` alone removes both; put it in front of line 30.

**Masks that are too wide.** For a single number the mask can have up to 16 columns; more is ERROR 7. With `PRINT A,B`
each number has only 8 columns. The sign, the digits and the point must fit, else ERROR 7, but decimals that don't fit
into the 8 columns disappear **without an error**: after `USING "#####.###"`, `PRINT 12,1.2345` shows `1.23` on the
right instead of `1.234`. Count the point and the decimals as well: `"####.###"` fits.

---

## Financial functions

**PC-1421 only.**

The financial calculator of the PC-1421 and its BASIC use the same variables: a value stored in FIN mode can be
used in a program, and the other way round. A calculation has three steps: store the known values, let `COMP`,
`AMRT` or `ACC` calculate, read the result.

```
10 CLEAR :BGNOFF
20 INPUT "LOAN=";PV,"RATE=";R,"MONTHS=";n
30 i=R/12
40 USING "######.##"
50 PRINT "PAY";MDF COMP PMT
60 END
```

With 1000, 6 and 4 this program shows `PAY  -253.13`. `MDF` rounds to the two decimals of the `USING` format; `PMT`
itself keeps all ten digits. `USING` alone doesn't round but cuts off: 253.1399 is shown as `253.13`, with `MDF` as
`253.14`. So print amounts with `MDF`.

### The financial variables

| Name | Meaning | Key in RUN and PRO mode |
|------|---------|-------------------------|
| `n` | Number of periods | **n** |
| `i` | Interest rate, percent per period | **i** |
| `PV`, `PMT`, `FV` | Present value, payment, future value | **PV**, **PMT**, **FV** |
| `PRN`, `INTE`, `BAL` | Principal part, interest part and balance after a payment | – |
| `SPRN`, `SINTE` | Sums of principal and interest over several payments | – |
| `CFI(0)`–`CFI(19)` | Cash flows | **CFi** |
| `NI(0)`–`NI(19)` | How often each cash flow happens | **SHIFT** **CFi** |
| `NPV`, `IRR` | Net present value, internal rate of return | **SHIFT** **P1/P2**, **SHIFT** **ACC** |
| `CST`, `SEL` | Cost price, selling price | **CST**, **SEL** |
| `MAR`, `MU` | Margin, mark-up, in percent | **MAR**, **SHIFT** **MAR** |

`COMP`, `AMRT` and `ACC` have keys of their own; `APR` is **SHIFT** **PV**, `EFF` **SHIFT** **FV**. The names can
also be typed with the letter keys, except `n` and `i`, which exist only on their keys.

**Use.** The names work like those of numeric variables: in expressions, and in `LET`, `INPUT`, `READ`, `AREAD` and
`FOR`–`NEXT`. Assigning a string is ERROR 9. `PV(1)`, `PV$` and an array with such a name (`DIM PV(3)`) are ERROR
1. A name inside a longer one is recognised too: `APV` is read as `A` followed by `PV`.

**After IF**, an assignment to a financial variable needs a word in between, because `IF X=1 PV=0` is ERROR 1:

| Statement | `IF … PV=0` | `IF … THEN PV=0` | `IF … LET PV=0` |
|-----------|-------------|------------------|-----------------|
| with `PV`, `FV`, `CST` … | ERROR 1 | works | works |
| with `n` or `i` | ERROR 1 | ERROR 4 | works |

**Deleting.** `CLEAR`, `RUN` and `ERASE FIN` delete all financial variables and cash flows; they then read 0.
`GOTO` and a program start with a DEF key keep them. To work with values that were typed in before, start the
program with `GOTO` or DEF, not with `RUN`.

**Memory.** The variables and cash flows take memory from the program area. If it is full, an assignment, `COMP` or
`AMRT` can end with ERROR 6.

### What COMP calculates

| Statement | Uses |
|-----------|------|
| `COMP n`, `COMP i`, `COMP PV`, `COMP PMT`, `COMP FV` | the other four of `n`, `i`, `PV`, `PMT`, `FV`, and BGN |
| `COMP NPV` | `i`, `CFI`, `NI` |
| `COMP IRR` | `CFI`, `NI` |
| `COMP CST` | `SEL` and the one of `MAR`, `MU` named last |
| `COMP SEL` | `CST` and the one of `MAR`, `MU` named last |
| `COMP MAR`, `COMP MU` | `CST`, `SEL` |

A variable without a value counts as 0. That is often what you want: a loan that is paid off completely has `FV` =
0. But an `FV` left over from an earlier calculation counts as well, so begin a new one with `ERASE FIN` or
`CLEAR`.

### Compound interest

`n`, `i`, `PV`, `PMT` and `FV` belong to one equation ([ROM 92ED](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L5096)). With the rate r = `i`/100 and v = (1 + r)^−n it is

```
PV + PMT*(1-v)/r + FV*v = 0            payments at the end of each period (BGNOFF)
PV + PMT*(1+r)*(1-v)/r + FV*v = 0      payments at the beginning (BGNON)
```

and for a rate of 0 simply `PV` + `n`·`PMT` + `FV` = 0. `COMP` solves it for any one of the five.

**The sign gives the direction of the money:** what you receive is positive, what you pay is negative. A loan of
1000 that you receive is `PV=1000`, and the payment comes out negative. The lender enters `PV=-1000` and gets a
positive payment.

The figure shows this loan with four payments at 2 % per period. With `BGNON` each payment is made one period
earlier and is therefore smaller.

![Two time lines for n=4, i=2, PV=1000 and FV=0. Both start with +1000 received at time 0. With BGNOFF four payments of -262.62 follow at the times 1, 2, 3 and 4, the end of each period. With BGNON four payments of -257.47 are made at the times 0, 1, 2 and 3, the beginning of each period.](images/pc1421-loan-payments.svg)

Savings work the same way. 200 paid in at the start and 50 every month for three years at 5.25 % a year, all of it
money you pay:

```
PV=-200,PMT=-50,i=5.25/12,n=36
COMP FV                         ← 2178.935143
```

**i is the rate per period.** The equation knows only periods. With monthly payments, `n` counts months and `i` is
the annual rate divided by 12. The keys **SHIFT** **n** and **SHIFT** **i** type `*12` and `/12` for this.

**COMP n** ends with ERROR 2 if no number of periods fits: with `PV=1000` and `i=1` the interest of the first period
is 10, so with `BGNOFF` a payment of −10 or −5 never pays off the loan. A wrong sign is not always an error: with
`PV=1000`, `i=2` and the payment entered as `PMT=100` instead of `-100`, `COMP n` gives −9.20693775. A negative `n`
usually means that a sign is wrong.

**Check the result of COMP i.** With payments, the rate is found by trial ([ROM 9498](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L5364)), and the search can fail. In the
tests this happened when the true rate was negative, and with savings at low rates over more than about 15 years;
loans with `FV=0` and a positive rate came out right. `COMP i` then ends with ERROR 2, or it stores a meaningless rate
without any error: 100 a month for 20 years at 0.2 % (`n=240,PV=0,PMT=-100,FV=30764.99524`) gives 1.831601607E10. The
old value of `i` is then lost.

So a program should test whether the rate is plausible before it goes on with it.

### Loan repayment: AMRT and ACC

Each payment of a loan first covers the interest of the period; the rest reduces the debt. `AMRT p` runs through
the payments from 1 to p and stores the two parts of payment p and the balance after it. `ACC p1,p2` does the same
and adds up the parts from p1 to p2. Both need `PV`, `i` and `PMT`, so calculate the payment first:

```
10 CLEAR :BGNOFF
20 n=4:i=2:PV=1000
30 COMP PMT
40 USING "######.##"
50 FOR K=1 TO n
60 AMRT K
70 PRINT "INTE";MDF INTE
80 PRINT "PRN";MDF PRN
90 PRINT "BAL";MDF BAL
100 NEXT K
110 ACC 1,n
120 PRINT "SUM";MDF SINTE
```

| Payment | `INTE` | `PRN` | `BAL` |
|---------|--------|-------|-------|
| 1 | −20.00 | −242.62 | 757.38 |
| 2 | −15.15 | −247.48 | 509.90 |
| 3 | −10.20 | −252.43 | 257.47 |
| 4 | −5.15 | −257.47 | 0.00 |
| Sum (`ACC 1,4`) | −50.50 | −1000.00 | |

- **Signs:** normally `INTE` and `PRN` have the sign of the payment and `BAL` that of `PV`. `INTE` + `PRN` is `PMT`
  as long as the balance has the opposite sign of `PMT`. If the payment is smaller than the interest, `PRN` gets
  the other sign and the balance grows: with `PV=1000`, `i=1` and `PMT=-5`, `AMRT 1` gives `INTE` −10, `PRN` 5 and
  `BAL` 1005. If payments go on after the loan is paid off, `BAL` gets the other sign.
- **The end of the loan** is not known to `AMRT`: it ignores `n` and `FV`. With `FV=-200` in the example, `BAL` after
  payment 4 is the remaining 200 (with `MDF`). But `AMRT 5` would simply go on. With `BGNON` the same loan ends at
  196.08, because the 200 are due one period after the last payment.
- **Rest of rounding:** the last balance is rarely exactly 0. Format it: `USING "######.##"` alone can show `-0.00`,
  `MDF BAL` shows `0.00`.
- **BGNON:** the first payment is made at once and carries no interest; its `INTE` is 0.
- **A negative rate** is used without its sign ([ROM 9EA2](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L7188)): `i=-1` gives the same parts as `i=1`. `AMRT` and `ACC`
  are of no use there.
- **Time:** every call starts at payment 1, so high payment numbers take long. For the sum of many payments use one
  `ACC`, not a loop of `AMRT`.

### Cash flows: NPV and IRR

For amounts that differ from period to period there are the arrays `CFI` and `NI`. `CFI(0)` is the amount at the
beginning, usually the investment and negative. The others follow, one period apart. An amount that repeats is
stored once, with its count in `NI`:

```
10 CLEAR
20 CFI(0)=-1000
30 CFI(1)=300:NI(1)=3
40 CFI(3)=400
50 i=5
60 PRINT COMP NPV               ← 130.3848754
70 PRINT COMP IRR               ← 9.772772723
```

![Time line of the example with the periods 0 to 5. At time 0 stands CFI(0) = -1000. At the times 1, 2 and 3 stands CFI(1) = 300, because NI(1) is 3. At time 4 stands CFI(2) = 0, which was never set but still takes one period. At time 5 stands CFI(3) = 400.](images/pc1421-cash-flows.svg)

**The index is not the time.** A flow comes after all repetitions of the flows before it. `CFI(2)` was skipped in
the example, but it still takes a period, with the amount 0.

**`COMP NPV`** discounts every amount to time 0 with the rate `i` per period and adds them up; with `i=0` it is the
plain sum. A positive value means that the investment earns more than `i`.

**`COMP IRR`** finds the rate at which the net present value is 0, and doesn't need `i`. There must be at least one
positive and one negative amount, else ERROR 2. If the signs change more
than once, there can be several solutions. Then give a start value near the one you look for:

```
10 CLEAR
20 FOR K=0 TO 5:READ CFI(K):NEXT K
30 DATA -8700,10600,-900,74100,-154400,79700
40 PRINT COMP IRR               ← 5.258643291
50 PRINT COMP IRR(23)           ← 23.38248467
60 PRINT COMP IRR(44)           ← 44.54887247
```

The start value may be an expression. The solution found need not be the nearest one: `COMP IRR(-50)` gives
5.258643291 here.

A start value also helps where `COMP IRR` ends with ERROR 2 although there is a solution. In the tests this
happened with negative rates. With `CFI(0)=-100`, `CFI(1)=.16667` and `NI(1)=60`, `COMP IRR` is ERROR 2 and
`COMP IRR(-5)` gives −5.784924145.

- The array exists from the first assignment to a `CFI` or `NI` element on. Before that, `COMP NPV` and `COMP IRR`
  are ERROR 3 ([ROM A458](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L8741)).
- `NI(0)=2` is allowed: then `CFI(0)` happens at time 0 and time 1, and everything else happens one period later.
- **Old counts come back.** `COMP NPV` and `COMP IRR` drop amounts of 0 at the end, and `NI` then reads 0 there. But the
  count is still stored ([ROM 983B](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L6011)), and a new amount at that index uses it: after `CFI(1)=0`, `NI(1)=5` and `COMP NPV`,
  `CFI(1)=120` counts five times. The result is wrong without any error. Start a new calculation with `ERASE FIN`.
- On tape, `PRINT #"F";CFI(*)` saves the cash flows with their counts and `INPUT #"F";CFI(*)` reads them back. The
  array must exist first (`CFI(0)=0`), else ERROR 3.

### Cost, price and margin

| Value | Formula |
|-------|---------|
| `MAR`, the margin | 100·(`SEL` − `CST`)/`SEL` |
| `MU`, the mark-up | 100·(`SEL` − `CST`)/`CST` |

```
10 CLEAR
20 CST=150:SEL=600
30 PRINT COMP MAR               ← 75
40 PRINT COMP MU                ← 300
50 CST=80:MU=25
60 PRINT COMP SEL               ← 100
70 CST=80:MAR=20
80 PRINT COMP SEL               ← 100
```

`COMP CST` and `COMP SEL` use either the margin or the mark-up: the one whose name the machine met last. Reading
counts as well as assigning ([ROM 1A99](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-CPU.asm#L8969)). This is a trap:

```
10 MAR=50:MU=25:CST=80
20 PRINT COMP SEL               ← 100, with MU
30 PRINT MAR                    ← 50
40 PRINT COMP SEL               ← 160, now with MAR
```

So assign the rate you mean directly before `COMP`. After `ERASE FIN` it is `MAR`.

ERROR 2 ends the cases without a result: `COMP SEL` with a margin of 100, `COMP CST` with a mark-up of −100,
`COMP MAR` with `SEL` = 0, `COMP MU` with `CST` = 0.

### Interest rates: APR and EFF

A nominal rate of 5.5 % a year, compounded every quarter, is 5.5/4 % per quarter and grows to 5.61 % in a year.
`EFF` and `APR` convert between the two; n is the number of compounding periods in a year.

| Function | Formula | Example |
|----------|---------|---------|
| `EFF(n,apr)` | 100·((1 + apr/(100n))^n − 1) | `EFF(4,5.5)` is 5.614480916 |
| `APR(n,eff)` | 100n·((1 + eff/100)^(1/n) − 1) | `APR(4,5.35)` is 5.245896884 |

The parentheses are needed, and n comes first. These functions store nothing and don't touch the variables `n` and
`i`.

### Days between two dates

A date is a number `MM.DDYYYY`: month, point, two digits for the day, four for the year. 5 March 1985 is `3.051985`.

`DAYSII` gives the calendar days, leap years included. (The manual says it reckons with 365 days a year; its own
example, 1827 days from 1 February 1980 to 1 February 1985, includes the two leap days.) Use it for dates from 1 March
1900 to 28 February 2100 only: it treats every fourth year as a leap year, also 1900 and 2100 ([ROM 9F53](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L7327)).

`DAYSI` gives 360·years + 30·months + days from the differences of the dates. A first date on the 31st counts as
the 30th, and a second date on the 31st counts as the 30th if the first is on the 30th or 31st. February gets no
correction.

| From – to | `DAYSI` | `DAYSII` |
|-----------|---------|----------|
| 1 Feb 1980 – 1 Feb 1985 | 1800 | 1827 |
| 31 Jan 1985 – 31 Mar 1985 | 60 | 59 |
| 28 Feb 1985 – 1 Mar 1985 | 3 | 1 |
| 28 Feb 1984 – 1 Mar 1984 | 3 | 2 |
| 1 Mar 1985 – 28 Feb 1985 | −3 | −1 |

A month outside 1–12, a day outside 1–31, a seventh decimal and a negative number are ERROR 2 ([ROM A08D](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L7532)). Whether
the month has that day is not checked: 30 February (`2.301985`) is accepted.

### Errors of the financial functions

| Error | Cause |
|-------|-------|
| ERROR 1 | A name that `COMP` cannot calculate (`COMP BAL`, `COMP A`) · `IF` directly before a financial assignment or `COMP` · `CFI` or `NI` without an index · `FIN` outside `ERASE` · `ACC` with one number, `EFF`, `APR`, `DAYSI` or `DAYSII` with one argument |
| ERROR 2 | No solution · division by 0 · `i` of −100 or less in `COMP n`, `PV`, `PMT`, `FV` and `NPV` · cash flows of one sign in `COMP IRR` · `ACC` with p1 not below p2 · not a date |
| ERROR 3 | `CFI` or `NI` index outside 0–19 · `NI` value not a whole number from 1 to 99 · `COMP NPV` or `COMP IRR` without cash flows · payment number in `AMRT` or `ACC` not a whole number from 1 up |
| ERROR 4 | `IF … THEN n=…` or `IF … THEN i=…` |
| ERROR 6 | No room for a financial variable or for the cash flows |
| ERROR 9 | A string where a number is needed (as a start value in `COMP IRR` it is ERROR 2) · `EFF`, `APR`, `DAYSI` or `DAYSII` with three arguments · a calculation other than `COMP` as a statement in a program, such as a line with only `PV` or `EFF(4,5)` |

After an ERROR 2 in `COMP` the old value stays in the variable, except that a failed `COMP IRR(5)` leaves 5 in `IRR`.
When **BRK** stops a calculation, its variables hold no valid result.

After editing or loading a program, type `CLEAR` or start with `RUN` before using `CFI`. If a new line or the loaded
program needed the memory of the variables, the machine deletes them but still believes that the cash flows exist, and `CFI(1)=77` can overwrite the
variable `Z` ([ROM D277](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1421/PC1421-BAS.asm#L18987)).

---

## Cassette and printer (CE-126P)

The CE-126P is a printer with 24 columns and an interface for a cassette recorder in one case. All commands of this
chapter need it.

| Task | Command |
|------|---------|
| Save, check and load a program | [CSAVE](#csave) · [CLOAD?](#cload-1) · [CLOAD](#cload) |
| Save and load variables | [PRINT#](#print-1) · [INPUT#](#input-1) |
| Save and load machine code | [CSAVE M](#csave-m) · [CLOAD M](#cload-m) |
| Print values | [LPRINT](#lprint) · `PRINT=LPRINT` (see [PRINT](#print)) |
| Print the program | [LLIST](#llist) |

### Saving a program

1. Connect the recorder: red plug to MIC, grey plug to EAR, black plug to REM.
2. Wind the tape past the leader with the REMOTE switch off. Then switch REMOTE on and start recording.
3. Type `CSAVE "NAME"`. The recorder starts and stops by itself.
4. Switch REMOTE off and wind back. Switch it on again, set the volume between middle and maximum and the treble to
   maximum, start playback and type `CLOAD? "NAME"`. If `>` comes back without an error, the recording is good.

Loading works like step 4, with `CLOAD "NAME"`.

**If checking fails again and again** although the recorder is in order, the length of the program can be the reason.
The ROM can't read back certain programs whose length is a multiple of 120 bytes, and then neither another volume nor
another tape helps. Type `CLEAR`, then `(3534-MEM)/120`, on the PC-1402 with 9678 and on the PC-1421
with 3454 instead of 3534. (After making [room for machine code](#room-for-machine-code), take the `MEM` value given
there.) If the result is a whole number,
make the program a little longer or shorter, for example with a `REM`, and save it again.

* ERROR 8 means that the signal couldn't be read. Change the volume a little, and use the recorder the tape was made
  with.
* A command without a name takes the next file. With a name, other files are skipped. If the display stays empty, the
  file hasn't been found; stop with **BRK**.

### Printing calculations

With **SHIFT** **P↔NP** in RUN mode, a dash above PRINT appears in the display, and each direct calculation that is
finished with **ENTER** is printed together with its result. The same keys switch it off. It has no effect on `PRINT`
in a program; use `PRINT=LPRINT` there.

---

## Machine code from BASIC

The manuals don't mention it, but the computers have all the commands for machine code: [PEEK](#peek) and [POKE](#poke) read and write single
bytes, [CALL](#call) starts a routine, [CSAVE M](#csave-m) and [CLOAD M](#cload-m) save and load it. The CPU is the SC61860. Its
instructions and the ROM routines are described in [PC-1403-Ref](https://github.com/tinue/PC-1403-Ref). The ROM
routines stand at other addresses in the PC-1421 than in the PC-1401/1402.

### Memory map

| Content | PC-1401 | PC-1402 | PC-1421 |
|---------|---------|---------|---------|
| CPU ROM, not readable with `PEEK` | 0000–1FFF | 0000–1FFF | 0000–1FFF |
| Program and variables; the program grows upwards, the variables downwards | 3800–45CF | 2000–45CF | 3800–457F |
| Variables A–Z, with `Z` at the bottom | 45D0–469F | 45D0–469F | 4580–464F |
| System memory | 46A0–47FF | 46A0–47FF | 4650–47FF |
| Display memory and work memory of the ROM | 6000–60FF | 6000–60FF | 6000–60FF |
| BASIC ROM | 8000–FFFF | 8000–FFFF | 8000–FFFF |

These system addresses are the same on all three:

| Address | Content |
|---------|---------|
| 46E1–46E2 | start of the program (low byte first) |
| 46E3–46E4 | end of the program |
| 46FC–46FD | lower end of the variables |

### Room for machine code

Code needs a place that BASIC doesn't overwrite. Move the start of the program up and put the code below it. This
frees 512 bytes:

1. In RUN mode, type the `POKE` for your computer from the table.
2. Change to PRO mode and type `NEW`.

| | PC-1401 | PC-1402 | PC-1421 |
|---|---------|---------|---------|
| Type | `POKE &46E1,0,&3A` | `POKE &46E1,0,&22` | `POKE &46E1,0,&3A` |
| Free for code | 3800–39FF | 2000–21FF | 3800–39FF |
| `MEM` afterwards | 3022 | 9166 | 2942 |
| To give the room back | `POKE &46E1,0,&38` | `POKE &46E1,0,&20` | `POKE &46E1,0,&38` |

The two steps can't be joined with `:`. They **delete the program in memory**, so do this before loading or typing one.

The addresses in the examples of this reference are those of the PC-1401 and PC-1421. On the PC-1402, use &2000–&21FF
instead, for example &2100 for &3900.

```
POKE &3900,&37                  ← RTN, the shortest routine
CALL &3900
CSAVE M "CODE";&3800,&39FF      ← save the whole area
```

---

## Character codes

The computers have no small letters. `CHR$` accepts these codes; all others are ERROR 9.

| Code | Characters |
|------|------------|
| 0 | none: `CHR$ 0` is an empty string |
| 32–47 | space `!` `"` `#` `$` `%` `&` `'` `(` `)` `*` `+` `,` `-` `.` `/` |
| 48–57 | `0`–`9` |
| 58–64 | `:` `;` `<` `=` `>` `?` `@` |
| 65–90 | `A`–`Z` |
| 91–95 | `[` `¥` `]` `^` `_` |
| 251, 252 | `π`, `√` |

Codes are useful where a character can't be typed, above all the quote: `PRINT CHR$ 34;"OK";CHR$ 34` shows `"OK"`.

---

## See also

- [Command Index](PC-1401-Command-Index.md) · [Error Code Reference](PC-1401-Error-Codes.md)
- Keyword Tokens, tables [`Pc1401`](Keyword-Tokens.md#table-pc1401-pc-1401-and-pc-1402-basic) and
  [`Pc1421`](Keyword-Tokens.md#table-pc1421-pc-1421-basic)
- [PC-1403 BASIC Reference](PC-1403-BASIC-Reference.md): the sister machine, with a wider display, more memory, a second
  keyword table and a disk drive, but without the financial functions.
- [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM): the ROM dumps of the family.
- [PC-1403-Ref](https://github.com/tinue/PC-1403-Ref): hardware and firmware reference for the SC61860 pocket
  computers.
