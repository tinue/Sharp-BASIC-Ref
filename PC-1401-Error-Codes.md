# Sharp PC-1401/1402/1421 Error Code Reference

→ [README](README.md) · [Command Index](PC-1401-Command-Index.md) · [BASIC Reference](PC-1401-BASIC-Reference.md)

When an error occurs, a program stops and shows `ERROR n IN linenum`. A direct command shows `ERROR n`. Press **C·CE**
to clear the message. Before that, **↑** held down shows the faulty line with the cursor at the error. In PRO mode,
**↑** brings the line up for correction; after a direct command, **◀** or **▶** brings back what was typed. A program
cannot catch an error.

The PC-1401, PC-1402 and PC-1421 (EL-5510) have the same nine error codes. Each covers a wide group of causes. The
table lists the typical ones.

---

## Error codes

| Code | Name | Causes |
|------|------|--------|
| **1** | Syntax error | The computer cannot understand the statement: a misspelled word, `3*/2`, a missing operand or bracket, `;` at the end of a `PRINT`, `LPRINT` without an item, a faulty `USING` mask (on the PC-1401/1402 also one with a `,`), `INPUT#` or `PRINT#` without a variable, `INPUT# D,E,F` for values saved with `D*`. Also a keyword in the wrong place: a direct command in a program, a [program-only statement](PC-1401-BASIC-Reference.md#direct-commands) typed directly, two direct commands joined with `:`; and a program line typed in RUN mode |
| **2** | Calculation error | A result above 9.999999999E99, division by zero, an argument the function doesn't accept (`LN -30`, `ASN 1.5`, `SQR -4`, `FACT 70`), on the PC-1421 also a financial calculation without a solution |
| **3** | Argument error | A number outside the permitted range: an array index, `POKE 70000,1`, `LEFT$(A$,90)`, `AND` with a number above 32767. An array dimensioned twice, or one used without `DIM`. `PRINT#` or `INPUT#` with a variable that doesn't exist |
| **4** | Line number error | The line or label doesn't exist (`GOTO`, `GOSUB`, `RUN`, `RESTORE`, **DEF**), the line for `LIST` or `LLIST` is behind the end of the program, or a line number is not 1–65279. Also `IF … THEN` before an assignment without [LET](PC-1401-BASIC-Reference.md#if--then) |
| **5** | Nesting error | More than 10 `GOSUB` or 5 `FOR` inside one another, `RETURN` without `GOSUB`, `NEXT` without `FOR`, too many brackets, `READ` without a `DATA` value left, a string result of more than 80 characters |
| **6** | Memory full | No room for the program, an array or a variable |
| [**7**](#error-7) | `USING` error | The value doesn't fit the mask |
| [**8**](#error-8) | Input/output error | A fault of the tape signal or the CE-126P, or `CLOAD?` has found a difference |
| **9** | Other errors | A string where a number is needed or the other way round, also `A` read after `A$` was set; a code `CHR$` doesn't know; `LIST` or `NEW` in RUN mode; `RUN`, `GOTO` or `CONT` in PRO mode; `CONT` without a halted program; a wrong password; `CSAVE M` with the end below the start; a value as a statement of its own (`10 A`) |

The errors of `COMP` and the other financial keywords of the PC-1421 are listed in
[Errors of the financial functions](PC-1401-BASIC-Reference.md#errors-of-the-financial-functions).

---

## Notes on individual codes

<a id="error-7"></a>
### Error 7

The manuals also name a faulty mask as a cause. That is ERROR 1; ERROR 7 means that a correct mask
doesn't suit the output: the value is too large for it, the mask is too wide for the display, or it has a `^` and the
value is shown with `HEX`. Example:

```
10 USING "####"
20 PRINT 1000        ← ERROR 7 IN 20: 4 digits and the sign need 5 columns
```

<a id="error-8"></a>
### Error 8

* While loading: the signal is faulty. See [Saving a program](PC-1401-BASIC-Reference.md#saving-a-program) for what to
  try, also if the error comes with every recording of the same program.
* With `CLOAD?`: the program on tape differs from the one in memory, or the signal is faulty. Save again if in doubt.
* With `INPUT#`: the array in memory has another size than the one saved, or the variable is of another kind, for
  example `AB` instead of `A`. See [INPUT#](PC-1401-BASIC-Reference.md#input-1).
* A missing CE-126P is **not** reported: `CSAVE`, `PRINT#`, `LPRINT` and `LLIST` then end without an error.
