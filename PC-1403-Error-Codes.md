# Sharp PC-1403 Error Code Reference

→ [README](README.md) · [Command Index](PC-1403-Command-Index.md) · [BASIC Reference](PC-1403-BASIC-Reference.md)

When an error occurs, a program stops and shows `ERROR n IN linenum`. A direct command shows `ERROR n`.
Press **C·CE** to clear the message. In PRO mode, **↑** or **↓** then shows the faulty line with the cursor
at the error. The PC-1403 has no `ON ERROR` and no `ERN`/`ERL`: a program cannot catch an error.

The PC-1403 and PC-1403H have only nine error codes. Each code covers a wide group of causes, so the tables
below list the typical causes for each one: what the operation manual says (Appendix A) and what the ROM checks.

Codes shown as links have a note in [Notes on individual codes](#notes-on-individual-codes).

---

## Error codes

| Code | Name | Causes |
|------|------|--------|
| **1** | Syntax error | The computer cannot understand the statement. Examples: a misspelled word, `;` at the end of a `PRINT`, `3*/2`, a missing operand, a missing `,` or `"`, or text after a complete statement. A keyword used where it is not allowed also gives ERROR 1: a direct-only command in a program, a program-only statement typed directly, or `TO`/`THEN`/`STEP` at the start of a statement. Other causes: a bad `USING` mask, `INPUT#` or `PRINT#` without a variable, a command blocked by the [machine lock](PC-1403-BASIC-Reference.md#pass), and a disk-drive status FF |
| **2** | Calculation error | A result greater than 9.999999999E99, division by zero, an illegal argument (`LN -30`, `ASN 1.5`), `MDF` with a value that does not fit the `USING` format, or an `EOF`/`LOC`/`LOF` file number that is not 2–7 |
| **3** | DIM / argument error | Array already dimensioned, or used without `DIM`. Subscript beyond the `DIM` size, `DIM B(256)`, `WAIT 66000`, `POKE` address or value out of range, `CALL` address out of range, or an array named in `PRINT#`/`INPUT#` that does not exist. RENUM: a new number above 65279 or a line longer than 79 bytes |
| **4** | Line number error | `GOTO`, `GOSUB`, `RUN`, `LIST`, `THEN`, `RESTORE`, `DELETE` or `RENUM` names a line that does not exist; line number 0 or above 65279 |
| **5** | Nesting error | More than 10 `GOSUB` levels or 5 `FOR` levels; `RETURN` without `GOSUB`; `NEXT` without `FOR`; `READ` with no more `DATA`; a buffer overflow while evaluating an expression |
| **6** | Memory overflow | `DIM` too large, program too large, no room for a new variable, `INPUT#` past the end of memory; RENUM has no room for its work table |
| [**7**](#error-7) | PRINT USING error | The value does not fit the `USING` mask (too many integer digits, or more than 24 columns) |
| [**8**](#error-8) | I/O device error | A problem with the CE-126P printer, the cassette or the CE-140F disk drive; a tape checksum error; a disk command with no drive connected |
| **9** | Other errors | Type mismatch: a variable read in a different type than it was stored (`A=123` then `PRINT A$`); a string where a number is needed (`BEEP B$`). Also: `NEW` in RUN mode, `CHR$` of an illegal code, a numeric expression as a statement (`10 A`), a wrong password for `PASS`, `RENUM` or `DELETE` outside PRO mode, `CSAVE M`/`SAVE M` with the end address below the start, `LOAD M` of a file that is not machine code |

---

## Errors of RENUM

`RENUM` checks the whole program before it changes anything. When it fails, the line number in the message is
the line where the problem was found.

| Code | Cause |
|------|-------|
| **1** | Syntax error in the RENUM command. A `GOTO`, `GOSUB` or `THEN` without a target line (`ERROR 1 IN n`) |
| **3** | Step 0 or above 65279. A new line number would exceed 65279. A renumbered line would be longer than 79 bytes (the new number has more digits) |
| **4** | The old line number does not exist, or a typed number is 0 or above 65279. A jump target does not exist (`ERROR 4 IN n`) |
| **6** | Not enough memory for the work table (4 bytes per line) or for the longer program. `CLEAR` first may help |
| **9** | Not in PRO mode. The new number is not above the line before the old one, so the order would change. A computed jump target such as `GOTO A` or `GOTO 10+A` (`ERROR 9 IN n`). A statement after `THEN` that RENUM cannot handle (a disk statement, or an assignment without `LET`) |

---

## Errors of the CE-140F disk drive

All disk commands report errors with the same nine codes. The drive itself answers every command with a status
byte; the computer turns a bad status into ERROR 8, and status FF into ERROR 1.

| Code | Disk causes |
|------|-------------|
| **1** | Bad syntax. No drive letter where one is required (`OPEN`, `KILL`, `SET`, `INIT`). A wild card where none is allowed (`OPEN`, `KILL`, `NAME`, `LOAD`, `SAVE`). Different drive letters in `NAME`. `#1` or a file number outside 2–7 in `CLOSE`. Text after the last argument. The drive rejected the command (status FF): file not found, file already open, file protected with `SET … "P"`, disk full, and the like |
| **2** | `EOF`, `LOC` or `LOF` with a number that is not an integer 2–7; `DSKF` with a value other than 1 or 2 |
| **3** | `LOAD M` or `SAVE M` address out of range; `INPUT#` into an array element beyond its size; `LFILES` to a serial printer narrower than 24 columns |
| **4** | `LOAD` of an ASCII file with a line that has no line number |
| **5** | A file name string that runs past the end of the string area |
| **6** | Not enough memory for the loaded program, or a data item longer than 255 characters |
| **8** | No drive connected or switched off, a handshake time-out, a checksum error, or a drive status 01–0F |
| **9** | `LOAD` of a file that is not a BASIC program; `LOAD M` of a file that is not a `SAVE M` file; a number where a file name string is needed |

---

## Notes on individual codes

<a id="error-7"></a>
### Error 7

The manual also gives ERROR 7 for "an illegal format specifier in a USING statement". The ROM checks the mask
when the `USING` statement runs and reports a bad mask as **ERROR 1**: a character other than `#`, `&`, `^`
and `.`, or the characters in an order that does not form a field [ROM 09:52C4](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK09.asm#L3746)
[ROM 09:515A](https://github.com/tinue/PC-1403-ROM/blob/main/disasm/pc1403h/PC1403-BANK09.asm#L3451)<sup>[v11](PC-1403-BASIC-Reference.md#v11)</sup>. ERROR 7 is left for a value that does not fit a valid mask:

```
10 USING "####"
20 PRINT 1000        ← ERROR 7 IN 20: 4 digits + sign need 5 columns
```

<a id="error-8"></a>
### Error 8

ERROR 8 has three groups of causes on the PC-1403:

* **Cassette (CE-126P):** a checksum error while loading (`CLOAD`, `CLOAD M`, `MERGE`, `CHAIN`, `INPUT#`), or
  a data label that does not match the variable in `INPUT#`. `CLOAD?` gives ERROR 8 when the tape and memory
  differ.
* **Printer (CE-126P):** the printer does not answer.
* **Disk (CE-140F):** a disk command that needs the drive when none is connected (`LOAD "A"` without a drive
  gives ERROR 8), a time-out or checksum error on the 11-pin link, or a drive status 01–0F. `CLOSE` alone,
  `SAVE`, `RUN` and `END` end quietly when no drive is connected.
</content>
</invoke>
