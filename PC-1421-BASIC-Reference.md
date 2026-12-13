# Sharp PC-1421 BASIC Reference

→ [README](README.md) · [Keyword Tokens](Keyword-Tokens.md#table-pc1421-pc-1421-basic)

> **Unfinished.** So far this reference holds the chapter on the financial functions and the dictionary entries of the
> 27 keywords the PC-1403 doesn't have, plus the variables `n` and `i`. The rest of the PC-1421's BASIC is still to
> come.
>
> **Sources:** the PC-1421/EL-5510 Instruction Manual (chapter 6 and the BASIC command chapter) and the PC-1421's ROM.
> Where the ROM and the manual disagree, this reference follows the ROM. An address such as (ROM A391) is an address in
> that ROM: 0000–1FFF the CPU ROM, 8000–FFFF the BASIC ROM; the dumps are in
> [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM/tree/main/dumps/pc1421). The examples and the results shown were run
> on that ROM in the Calc-U-1403 emulator.
> The financial keys of CAL mode are not covered.

---

## Command Dictionary

The keywords the PC-1403 doesn't have, alphabetically. **Format** shows the syntax: `< >` is a value, `[ ]` optional,
`…` repetition. **Abbr.** is the shortest abbreviation. All of them work as direct commands and in a program; in a
program, a function or variable needs a statement around it, such as `PRINT`. Typed directly, several assignments are
separated with commas, not colons: `PV=1000,i=2`. How they work together is the subject of the chapter [Financial
functions](#financial-functions).

### A

#### ACC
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

- **Remarks:** p1 must be smaller than p2; equal numbers are ERROR 2 too (ROM 99D5), so use `AMRT` for a single
  payment. Payment numbers that are not whole or below 1 are ERROR 3, a string is ERROR 9.

#### AMRT
- **Format:** `AMRT <p>` — **Abbr.** `AM.` — **See also:** ACC, PRN, INTE, BAL,
  [Loan repayment](#loan-repayment-amrt-and-acc)
- **Purpose:** Splits payment number p of a loan into principal and interest. Uses `PV`, `i` and `PMT`, and stores
  the principal part in `PRN`, the interest part in `INTE` and the balance after the payment in `BAL`.
- **Remarks:** Nothing is shown; read the variables afterwards. `n` is not used: a payment behind the last one is
  calculated as if the loan went on (ROM 9E64). p = 0, a negative p or one with decimals is ERROR 3, a string ERROR
  9.

#### APR
- **Format:** `APR(<n>,<eff>)` — **Abbr.** `AP.` — **See also:** EFF, [Interest rates](#interest-rates-apr-and-eff)
- **Purpose:** Nominal annual rate in percent of the effective annual rate `eff`, with n compounding periods per
  year. `APR(4,5.35)` is 5.245896884.
- **Remarks:** n = 0 is ERROR 2. A third argument or a string is ERROR 9.

---

### B

#### BAL
- **Format:** `BAL` — **Abbr.** `BA.` — **See also:** AMRT, ACC, [The financial variables](#the-financial-variables)
- **Purpose:** The variable with the balance of the loan after the payment that `AMRT` or `ACC` calculated last.

#### BGNOFF / BGNON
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
  symbol together with the SHIFT symbol (ROM EDA2). So a program should set the mode itself, with `BGNON` or `BGNOFF`
  in one of its first lines.

---

### C

#### CFI
- **Format:** `CFI(<j>)` — **Abbr.** `CF.` — **See also:** NI, NPV, IRR, [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** Array of the cash flows for `COMP NPV` and `COMP IRR`, j = 0–19. `CFI(0)` is the flow at the
  beginning.

```
10 CFI(0)=-1000:CFI(1)=600:CFI(2)=600
20 PRINT COMP IRR               ← 13.06623863
```

- **Remarks:** The **CFi** key types the name. The array exists without `DIM`; `DIM CFI(5)` and an index outside
  0–19 are ERROR 3. An index with decimals is cut to the whole number. A flow that was never set reads 0. Without
  an index the name is ERROR 1; `CFI(*)` stands for the whole array in `PRINT #` and `INPUT #` (see [Cash
  flows](#cash-flows-npv-and-irr)).

#### COMP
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
  price. As a function it still stores its result. The result of `COMP i` should be checked, see [Compound
  interest](#compound-interest). If there is no solution, the error is ERROR 2 and the variable keeps its old value
  (see [Errors](#errors-of-the-financial-functions) for the exception, `COMP IRR` with a start value). After `IF`
  the statement needs `THEN`: `IF X=1 THEN COMP SEL`.

#### CST
- **Format:** `CST` — **Abbr.** none (`CS.` is CSAVE) — **See also:** SEL, MAR / MU, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variable with the cost price.

---

### D

#### DAYSI / DAYSII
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

---

### E

#### EFF
- **Format:** `EFF(<n>,<apr>)` — **Abbr.** `EF.` — **See also:** APR, [Interest rates](#interest-rates-apr-and-eff)
- **Purpose:** Effective annual rate in percent of the nominal annual rate `apr`, with n compounding periods per
  year. `EFF(4,5.5)` is 5.614480916.
- **Remarks:** n = 0 is ERROR 2. A third argument or a string is ERROR 9.

#### ERASE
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
  the simple variable `AB$` and the array `AB$()` stays (ROM A3AB). `CLEAR` deletes it.
- **Reusing A():** after `ERASE A`, dimension `A()` again before any element of `A()` or `A$()` is used, even if it is
  only read. Otherwise `A(3)` is the fixed variable C, `DIM A(…)` is ERROR 3 until `CLEAR`, and the contents of an array
  `A$()` can no longer be reached (ROM A391). After `ERASE A$` alone, simply dimension `A$()` again.

---

### F

#### FIN
- **Format:** `ERASE FIN` — **Abbr.** `FI.` — **See also:** ERASE
- **Purpose:** Stands for all financial variables and cash flows in `ERASE`. Elsewhere `FIN` is ERROR 1.

#### FV
- **Format:** `FV` — **Abbr.** none (`F.` is FOR) — **See also:** COMP, PV, PMT, [Compound
  interest](#compound-interest)
- **Purpose:** The variable with the future value: what is paid or received at the end of the last period.

---

### I

#### i (interest rate)
- **Format:** `i` — **Abbr.** none — **See also:** n, COMP, NPV, [Compound interest](#compound-interest)
- **Purpose:** The variable with the interest rate in percent **per period**. For 6 % a year and monthly payments
  it is `i=6/12`.
- **Remarks:** A lower-case letter that only the **i** key types. `I` is an ordinary variable and not related to
  it. Any number can be stored, but `COMP n`, `PV`, `PMT`, `FV` and `NPV` with a rate of −100 or less are ERROR 2
  (ROM 92ED, 986A).

#### INTE
- **Format:** `INTE` — **Abbr.** `INT.` — **See also:** AMRT, PRN, SPRN / SINTE
- **Purpose:** The variable with the interest part of the payment that `AMRT` or `ACC` calculated last.
- **Remarks:** Because `INT.` means `INTE`, the function INT cannot be followed by a number that begins with the
  point: `INT .7` becomes `INTE 7` and is ERROR 1. Type `INT 0.7`.

#### IRR
- **Format:** `IRR` · `COMP IRR(<start>)` — **Abbr.** `IR.` — **See also:** NPV, CFI, NI,
  [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** The variable with the internal rate of return in percent per period: the rate at which the cash flows
  have the net present value 0.

---

### M

#### MAR / MU
- **Format:** `MAR` · `MU` — **Abbr.** `MA.` (MAR); MU has none (`M.` is MEM) — **See also:** CST, SEL, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variables with the profit in percent: `MAR`, the margin, of the selling price; `MU`, the
  mark-up, of the cost price.
- **Remarks:** `COMP CST` and `COMP SEL` use whichever of the two was named last, even if it was only read (ROM
  1A99).

---

### N

#### n (number of periods)
- **Format:** `n` — **Abbr.** none — **See also:** i, COMP, [Compound interest](#compound-interest)
- **Purpose:** The variable with the number of periods, which is also the number of payments.
- **Remarks:** A lower-case letter that only the **n** key types. `N` is an ordinary variable and not related to it.
  `COMP n` doesn't round: with `PV=1000`, `i=2` and `PMT=-300` the result is 3.484026157.

#### NI
- **Format:** `NI(<j>)` — **Abbr.** none (`N.` is NEXT) — **See also:** CFI, NPV, IRR,
  [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** Array of the counts for the cash flows: `CFI(j)` happens `NI(j)` times in a row, in periods that
  follow each other. Up to the highest index in use, a count that was not set is 1. Behind it
  `NI` reads 0, so a program can find the last entry: it is the one before the first `NI(j)` that is 0.
- **Remarks:** **SHIFT** **CFi** types the name. The value must be a whole number from 1 to 99, else ERROR 3. The
  index follows the rules of `CFI`. A count stays until it is set again or deleted with `ERASE FIN` or `CLEAR`, even
  where `NI` reads 0 (see [Cash flows](#cash-flows-npv-and-irr)).

#### NPV
- **Format:** `NPV` — **Abbr.** `NP.` — **See also:** IRR, CFI, NI, i, [Cash flows](#cash-flows-npv-and-irr)
- **Purpose:** The variable with the net present value of the cash flows at the rate `i`.

---

### P

#### PMT
- **Format:** `PMT` — **Abbr.** `PM.` — **See also:** COMP, AMRT, [Compound interest](#compound-interest)
- **Purpose:** The variable with the payment in each period.

#### PRN
- **Format:** `PRN` — **Abbr.** none (`PR.` is PRINT) — **See also:** AMRT, INTE, SPRN / SINTE
- **Purpose:** The variable with the principal part of the payment that `AMRT` or `ACC` calculated last.

#### PV
- **Format:** `PV` — **Abbr.** none (`P.` is PRINT) — **See also:** COMP, FV, PMT,
  [Compound interest](#compound-interest)
- **Purpose:** The variable with the present value: the amount at the beginning, such as a loan.

---

### S

#### SEL
- **Format:** `SEL` — **Abbr.** `SE.` — **See also:** CST, MAR / MU, COMP,
  [Cost, price and margin](#cost-price-and-margin)
- **Purpose:** The variable with the selling price.

#### SINTE / SPRN
- **Format:** `SINTE` · `SPRN` — **Abbr.** `SI.` (SINTE), `SP.` (SPRN) — **See also:** ACC, PRN, INTE
- **Purpose:** The variables with the sums of the interest parts (`SINTE`) and of the principal parts (`SPRN`) that
  `ACC` calculated.
- **Remarks:** `SIN.` means `SINTE` too. So `SIN .5` becomes `SINTE 5` and is ERROR 1; type `SIN 0.5`.

---

## Financial functions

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

`n`, `i`, `PV`, `PMT` and `FV` belong to one equation (ROM 92ED). With the rate r = `i`/100 and v = (1 + r)^−n it is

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

**Check the result of COMP i.** With payments, the rate is found by trial (ROM 9498), and the search can fail. In the
tests this happened when the true rate was negative, and with savings over 20 years and more; loans with `FV=0` and a
positive rate came out right. `COMP i` then ends with ERROR 2, or it stores a meaningless rate without any error: 100 a
month for 20 years at 0.2 % (`n=240,PV=0,PMT=-100,FV=30764.99524`) gives 1.831601607E10. The old value of `i` is then
lost.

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
- **A negative rate** is used without its sign (ROM 9EA2): `i=-1` gives the same parts as `i=1`. `AMRT` and `ACC`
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
happened with negative rates and, over many periods, with small positive ones. With `CFI(0)=-100`, `CFI(1)=.16667`
and `NI(1)=60`, `COMP IRR` is ERROR 2 and `COMP IRR(-5)` gives −5.784924145.

- The array exists from the first assignment to a `CFI` or `NI` element on. Before that, `COMP NPV` and `COMP IRR`
  are ERROR 3 (ROM A458).
- `NI(0)=2` is allowed: then `CFI(0)` happens at time 0 and time 1, and everything else moves back by one period.
- **Old counts come back.** `COMP NPV` and `COMP IRR` drop amounts of 0 at the end, and `NI` then reads 0 there. But the
  count is still stored (ROM 983B), and a new amount at that index uses it: after `CFI(1)=0`, `NI(1)=5` and `COMP NPV`,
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
counts as well as assigning (ROM 1A99). This is a trap:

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
1900 to 28 February 2100 only: it treats every fourth year as a leap year, also 1900 and 2100 (ROM 9F53).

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

A month outside 1–12, a day outside 1–31, a seventh decimal and a negative number are ERROR 2 (ROM A08D). Whether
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

After editing a program, type `CLEAR` or start with `RUN` before using `CFI`. If a new line needed the memory of the
variables, the machine deletes them but still believes that the cash flows exist, and `CFI(1)=77` can overwrite the
variable `Z` (ROM D277).

---

## See also

- [Keyword Tokens, table `Pc1421`](Keyword-Tokens.md#table-pc1421-pc-1421-basic)
- [PC-1403 BASIC Reference](PC-1403-BASIC-Reference.md): the sister machine, whose BASIC the PC-1421 shares in large
  parts. Its entries have not been checked against the PC-1421.
- [PC-1403-ROM](https://github.com/tinue/PC-1403-ROM): the ROM dumps of the family.
- [PC-1403-Ref](https://github.com/tinue/PC-1403-Ref): hardware and firmware reference for the SC61860 pocket
  computers.
