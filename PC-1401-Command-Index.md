# Sharp PC-1401/1402/1421 Command Index

→ [README](README.md) · [BASIC Reference](PC-1401-BASIC-Reference.md) · [Error Code Reference](PC-1401-Error-Codes.md) · Keyword Tokens: [PC-1401/1402](Keyword-Tokens.md#table-pc1401-pc-1401-and-pc-1402-basic), [PC-1421](Keyword-Tokens.md#table-pc1421-pc-1421-basic)

Every BASIC keyword of the PC-1401, PC-1402 and PC-1421 (EL-5510), grouped by topic, including the cassette and printer
commands of the **CE-126P**. Commands and topics marked *PC-1421 only* don't exist on the PC-1401 and PC-1402. Each
command links to its entry in the [BASIC Reference](PC-1401-BASIC-Reference.md).

### Program control
| Command | Purpose |
|---------|---------|
| [CONT](PC-1401-BASIC-Reference.md#cont) | Continue after STOP, BREAK or a PRINT wait |
| [END](PC-1401-BASIC-Reference.md#end) | End the program |
| [FOR … TO … STEP](PC-1401-BASIC-Reference.md#for--to--step) | Counted loop |
| [GOSUB](PC-1401-BASIC-Reference.md#gosub) | Call a subroutine |
| [GOTO](PC-1401-BASIC-Reference.md#goto) | Jump to a line or label; as a command, start keeping the variables |
| [IF … THEN](PC-1401-BASIC-Reference.md#if--then) | Conditional execution |
| [NEXT](PC-1401-BASIC-Reference.md#next) | End of a FOR loop |
| [ON … GOSUB](PC-1401-BASIC-Reference.md#on--gosub) | Call one of several subroutines |
| [ON … GOTO](PC-1401-BASIC-Reference.md#on--goto) | Jump to one of several lines |
| [REM](PC-1401-BASIC-Reference.md#rem) | Comment |
| [RETURN](PC-1401-BASIC-Reference.md#return) | Return from a subroutine |
| [RUN](PC-1401-BASIC-Reference.md#run) | Run the program from the start, a line or a label |
| [STOP](PC-1401-BASIC-Reference.md#stop) | Halt the program (resume with CONT) |

### Program editing and memory
| Command | Purpose |
|---------|---------|
| [CLEAR](PC-1401-BASIC-Reference.md#clear) | Delete all variables |
| [ERASE](PC-1401-BASIC-Reference.md#erase) | Delete arrays, or the financial variables (*PC-1421 only*) |
| [LIST](PC-1401-BASIC-Reference.md#list) | Show the program |
| [MEM](PC-1401-BASIC-Reference.md#mem) | Free bytes for the program and variables |
| [NEW](PC-1401-BASIC-Reference.md#new) | Delete the program and all variables |
| [PASS](PC-1401-BASIC-Reference.md#pass) | Set or remove a password |

### Debugging
| Command | Purpose |
|---------|---------|
| [TROFF](PC-1401-BASIC-Reference.md#troff) | End trace mode |
| [TRON](PC-1401-BASIC-Reference.md#tron) | Trace mode: stop after each line |

### Input / output (display and keyboard)
| Command | Purpose |
|---------|---------|
| [AREAD](PC-1401-BASIC-Reference.md#aread) | Read the value typed before DEF + label key |
| [INKEY$](PC-1401-BASIC-Reference.md#inkey) | The key held down now (no wait) |
| [INPUT](PC-1401-BASIC-Reference.md#input) | Read values from the keyboard |
| [PAUSE](PC-1401-BASIC-Reference.md#pause) | Show values for a moment |
| [PRINT](PC-1401-BASIC-Reference.md#print) | Show values and wait; PRINT=LPRINT redirects to the printer |
| [USING](PC-1401-BASIC-Reference.md#using) | Set the output format |
| [WAIT](PC-1401-BASIC-Reference.md#wait) | Set how long PRINT shows its output |

### Data and variables
| Command | Purpose |
|---------|---------|
| [DATA](PC-1401-BASIC-Reference.md#data) | Constants for READ |
| [DIM](PC-1401-BASIC-Reference.md#dim) | Reserve an array |
| [LET](PC-1401-BASIC-Reference.md#let) | Assign a value |
| [READ](PC-1401-BASIC-Reference.md#read) | Read DATA values into variables |
| [RESTORE](PC-1401-BASIC-Reference.md#restore) | Choose where READ goes on |

### Loans and savings
*PC-1421 only.*

| Command | Purpose |
|---------|---------|
| [COMP](PC-1401-BASIC-Reference.md#comp) | Calculate a financial variable from the others |
| [n (number of periods)](PC-1401-BASIC-Reference.md#n-number-of-periods) | Number of payments |
| [i (interest rate)](PC-1401-BASIC-Reference.md#i-interest-rate) | Interest per period in percent |
| [PV](PC-1401-BASIC-Reference.md#pv) | Present value |
| [PMT](PC-1401-BASIC-Reference.md#pmt) | Payment per period |
| [FV](PC-1401-BASIC-Reference.md#fv) | Future value |
| [BGNOFF / BGNON](PC-1401-BASIC-Reference.md#bgnoff--bgnon) | Payments at the end or at the beginning of a period |
| [AMRT](PC-1401-BASIC-Reference.md#amrt) | Principal, interest and balance of one payment |
| [ACC](PC-1401-BASIC-Reference.md#acc) | Principal and interest of several payments together |
| [PRN](PC-1401-BASIC-Reference.md#prn) | Principal part, from AMRT or ACC |
| [INTE](PC-1401-BASIC-Reference.md#inte) | Interest part, from AMRT or ACC |
| [BAL](PC-1401-BASIC-Reference.md#bal) | Balance of the loan |
| [SINTE / SPRN](PC-1401-BASIC-Reference.md#sinte--sprn) | Sums of interest and principal, from ACC |

### Cash flows
*PC-1421 only.*

| Command | Purpose |
|---------|---------|
| [CFI](PC-1401-BASIC-Reference.md#cfi) | Amounts of the cash flows |
| [NI](PC-1401-BASIC-Reference.md#ni) | How often each amount occurs |
| [NPV](PC-1401-BASIC-Reference.md#npv) | Net present value |
| [IRR](PC-1401-BASIC-Reference.md#irr) | Internal rate of return |

### Interest rates, dates and prices
*PC-1421 only.*

| Command | Purpose |
|---------|---------|
| [APR](PC-1401-BASIC-Reference.md#apr) | Effective to nominal yearly rate |
| [EFF](PC-1401-BASIC-Reference.md#eff) | Nominal to effective yearly rate |
| [DAYSI / DAYSII](PC-1401-BASIC-Reference.md#daysi--daysii) | Days between two dates |
| [CST](PC-1401-BASIC-Reference.md#cst) | Cost price |
| [SEL](PC-1401-BASIC-Reference.md#sel) | Selling price |
| [MAR / MU](PC-1401-BASIC-Reference.md#mar--mu) | Margin and mark-up |
| [FIN](PC-1401-BASIC-Reference.md#fin) | The financial variables, in ERASE FIN |

### Numeric functions
| Command | Purpose |
|---------|---------|
| [ABS](PC-1401-BASIC-Reference.md#abs) | Absolute value |
| [CUR](PC-1401-BASIC-Reference.md#cur) | Cube root |
| [EXP](PC-1401-BASIC-Reference.md#exp) | e to the power x |
| [FACT](PC-1401-BASIC-Reference.md#fact) | Factorial |
| [INT](PC-1401-BASIC-Reference.md#int) | Largest whole number not above x |
| [LN](PC-1401-BASIC-Reference.md#ln) | Natural logarithm |
| [LOG](PC-1401-BASIC-Reference.md#log) | Logarithm to base 10 |
| [MDF](PC-1401-BASIC-Reference.md#mdf) | Round to the USING decimals (*PC-1421 only*) |
| [PI](PC-1401-BASIC-Reference.md#pi) | π |
| [RANDOM](PC-1401-BASIC-Reference.md#random) | New sequence for RND |
| [RCP](PC-1401-BASIC-Reference.md#rcp) | Reciprocal |
| [RND](PC-1401-BASIC-Reference.md#rnd) | Random number |
| [ROT](PC-1401-BASIC-Reference.md#rot) | n-th root |
| [SGN](PC-1401-BASIC-Reference.md#sgn) | Sign |
| [SQR](PC-1401-BASIC-Reference.md#sqr) | Square root |
| [SQU](PC-1401-BASIC-Reference.md#squ) | Square |
| [TEN](PC-1401-BASIC-Reference.md#ten) | 10 to the power x |

### Trigonometric and hyperbolic functions
| Command | Purpose |
|---------|---------|
| [ACS](PC-1401-BASIC-Reference.md#acs) | Arc cosine |
| [AHC / AHS / AHT](PC-1401-BASIC-Reference.md#ahc--ahs--aht) | Inverse hyperbolic functions |
| [ASN](PC-1401-BASIC-Reference.md#asn) | Arc sine |
| [ATN](PC-1401-BASIC-Reference.md#atn) | Arc tangent |
| [COS](PC-1401-BASIC-Reference.md#cos) | Cosine |
| [DEG](PC-1401-BASIC-Reference.md#deg) | Degrees, minutes, seconds to decimal degrees |
| [DEGREE](PC-1401-BASIC-Reference.md#degree) | Angle unit: degrees |
| [DMS](PC-1401-BASIC-Reference.md#dms) | Decimal degrees to degrees, minutes, seconds |
| [GRAD](PC-1401-BASIC-Reference.md#grad) | Angle unit: grads |
| [HCS / HSN / HTN](PC-1401-BASIC-Reference.md#hcs--hsn--htn) | Hyperbolic functions |
| [POL](PC-1401-BASIC-Reference.md#pol) | Rectangular to polar coordinates (into Y, Z) |
| [RADIAN](PC-1401-BASIC-Reference.md#radian) | Angle unit: radians |
| [REC](PC-1401-BASIC-Reference.md#rec) | Polar to rectangular coordinates (into Y, Z) |
| [SIN](PC-1401-BASIC-Reference.md#sin) | Sine |
| [TAN](PC-1401-BASIC-Reference.md#tan) | Tangent |

### Logic and number bases
| Command | Purpose |
|---------|---------|
| [AND / OR / NOT](PC-1401-BASIC-Reference.md#and--or--not) | Combine conditions; bitwise logic on 16-bit integers |
| [DECI](PC-1401-BASIC-Reference.md#deci) | Hexadecimal digits to a number |
| [HEX](PC-1401-BASIC-Reference.md#hex) | Show a number in hexadecimal |

### String functions
| Command | Purpose |
|---------|---------|
| [ASC](PC-1401-BASIC-Reference.md#asc) | Code of the first character |
| [CHR$](PC-1401-BASIC-Reference.md#chr) | Character of a code |
| [LEFT$](PC-1401-BASIC-Reference.md#left) | Leftmost characters |
| [LEN](PC-1401-BASIC-Reference.md#len) | Length |
| [MID$](PC-1401-BASIC-Reference.md#mid) | Characters from the middle |
| [RIGHT$](PC-1401-BASIC-Reference.md#right) | Rightmost characters |
| [STR$](PC-1401-BASIC-Reference.md#str) | Number to string |
| [VAL](PC-1401-BASIC-Reference.md#val) | String to number |

### Sound
| Command | Purpose |
|---------|---------|
| [BEEP](PC-1401-BASIC-Reference.md#beep) | Beep n times |

### Printer (CE-126P)
| Command | Purpose |
|---------|---------|
| [LLIST](PC-1401-BASIC-Reference.md#llist) | Print the program |
| [LPRINT](PC-1401-BASIC-Reference.md#lprint) | Print values |

### Cassette (CE-126P)
| Command | Purpose |
|---------|---------|
| [CLOAD](PC-1401-BASIC-Reference.md#cload) | Load a program |
| [CLOAD?](PC-1401-BASIC-Reference.md#cload-1) | Check a recording against memory |
| [CLOAD M](PC-1401-BASIC-Reference.md#cload-m) | Load machine code |
| [CSAVE](PC-1401-BASIC-Reference.md#csave) | Save the program |
| [CSAVE M](PC-1401-BASIC-Reference.md#csave-m) | Save machine code |
| [INPUT#](PC-1401-BASIC-Reference.md#input-1) | Read variables from tape |
| [PRINT#](PC-1401-BASIC-Reference.md#print-1) | Write variables to tape |

### Machine code
| Command | Purpose |
|---------|---------|
| [CALL](PC-1401-BASIC-Reference.md#call) | Run machine code |
| [CLOAD M](PC-1401-BASIC-Reference.md#cload-m) | Load machine code from tape |
| [CSAVE M](PC-1401-BASIC-Reference.md#csave-m) | Save machine code to tape |
| [PEEK](PC-1401-BASIC-Reference.md#peek) | Read a byte from memory |
| [POKE](PC-1401-BASIC-Reference.md#poke) | Write bytes to memory |
