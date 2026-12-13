# Sharp PC-1403 Command Index

→ [README](README.md) · [BASIC Reference](PC-1403-BASIC-Reference.md) · [Error Code Reference](PC-1403-Error-Codes.md) · [Keyword Tokens](Keyword-Tokens.md#table-pc1403-pc-1403-and-pc-1403h-basic)

Every BASIC keyword of the PC-1403 and PC-1403H, grouped by topic, including the cassette and printer commands of
the **CE-126P** and the disk commands of the **CE-140F**. Each command links to its entry in the
[PC-1403 BASIC Reference](PC-1403-BASIC-Reference.md).

### Program control
| Command | Purpose |
|---------|---------|
| [CONT](PC-1403-BASIC-Reference.md#cont) | Continue after STOP, BREAK or a PRINT wait |
| [END](PC-1403-BASIC-Reference.md#end) | End the program |
| [FOR … TO … STEP](PC-1403-BASIC-Reference.md#for--to--step) | Counted loop |
| [GOSUB](PC-1403-BASIC-Reference.md#gosub) | Call a subroutine |
| [GOTO](PC-1403-BASIC-Reference.md#goto) | Jump to a line or label; as a command, start keeping the variables |
| [IF … THEN](PC-1403-BASIC-Reference.md#if--then) | Conditional execution |
| [NEXT](PC-1403-BASIC-Reference.md#next) | End of a FOR loop |
| [ON … GOSUB](PC-1403-BASIC-Reference.md#on--gosub) | Call one of several subroutines |
| [ON … GOTO](PC-1403-BASIC-Reference.md#on--goto) | Jump to one of several lines |
| [REM](PC-1403-BASIC-Reference.md#rem) | Comment |
| [RETURN](PC-1403-BASIC-Reference.md#return) | Return from a subroutine |
| [RUN](PC-1403-BASIC-Reference.md#run) | Run the program from the start, a line or a label |
| [STOP](PC-1403-BASIC-Reference.md#stop) | Halt the program (resume with CONT) |

### Program editing and memory
| Command | Purpose |
|---------|---------|
| [CLEAR](PC-1403-BASIC-Reference.md#clear) | Erase all variables |
| [DELETE](PC-1403-BASIC-Reference.md#delete) | Delete program lines |
| [LIST](PC-1403-BASIC-Reference.md#list) | Show the program |
| [MEM](PC-1403-BASIC-Reference.md#mem) | Free bytes in the program/data area |
| [NEW](PC-1403-BASIC-Reference.md#new) | Erase programs and variables |
| [PASS](PC-1403-BASIC-Reference.md#pass) | Set or remove a password |
| [RENUM](PC-1403-BASIC-Reference.md#renum) | Renumber program lines |

### Debugging
| Command | Purpose |
|---------|---------|
| [TROFF](PC-1403-BASIC-Reference.md#troff) | End trace mode |
| [TRON](PC-1403-BASIC-Reference.md#tron) | Trace mode: stop after each line |

### Input / output (display and keyboard)
| Command | Purpose |
|---------|---------|
| [AREAD](PC-1403-BASIC-Reference.md#aread) | Read the value typed before DEF + label key |
| [INKEY$](PC-1403-BASIC-Reference.md#inkey) | The key held down now (no wait) |
| [INPUT](PC-1403-BASIC-Reference.md#input) | Read values from the keyboard |
| [PAUSE](PC-1403-BASIC-Reference.md#pause) | Show values for about 0.85 s |
| [PRINT](PC-1403-BASIC-Reference.md#print) | Show values and wait; PRINT=LPRINT redirects to the printer |
| [USING](PC-1403-BASIC-Reference.md#using) | Set the output format |
| [WAIT](PC-1403-BASIC-Reference.md#wait) | Set how long PRINT shows its output |

### Data and variables
| Command | Purpose |
|---------|---------|
| [DATA](PC-1403-BASIC-Reference.md#data) | Constants for READ |
| [DIM](PC-1403-BASIC-Reference.md#dim) | Reserve an array |
| [LET](PC-1403-BASIC-Reference.md#let) | Assign a value |
| [READ](PC-1403-BASIC-Reference.md#read) | Read DATA values into variables |
| [RESTORE](PC-1403-BASIC-Reference.md#restore) | Reset the DATA pointer |

### Numeric functions
| Command | Purpose |
|---------|---------|
| [ABS](PC-1403-BASIC-Reference.md#abs) | Absolute value |
| [CUR](PC-1403-BASIC-Reference.md#cur) | Cube root |
| [EXP](PC-1403-BASIC-Reference.md#exp) | e to the power x |
| [FACT](PC-1403-BASIC-Reference.md#fact) | Factorial |
| [INT](PC-1403-BASIC-Reference.md#int) | Largest integer not above x |
| [LN](PC-1403-BASIC-Reference.md#ln) | Natural logarithm |
| [LOG](PC-1403-BASIC-Reference.md#log) | Logarithm to base 10 |
| [MDF](PC-1403-BASIC-Reference.md#mdf) | Round to the USING decimals |
| [PI](PC-1403-BASIC-Reference.md#pi) | π |
| [RANDOM](PC-1403-BASIC-Reference.md#random) | New seed for RND |
| [RCP](PC-1403-BASIC-Reference.md#rcp) | Reciprocal |
| [RND](PC-1403-BASIC-Reference.md#rnd) | Random number |
| [ROT](PC-1403-BASIC-Reference.md#rot) | n-th root |
| [SGN](PC-1403-BASIC-Reference.md#sgn) | Sign |
| [SQR](PC-1403-BASIC-Reference.md#sqr) | Square root |
| [SQU](PC-1403-BASIC-Reference.md#squ) | Square |
| [TEN](PC-1403-BASIC-Reference.md#ten) | 10 to the power x |

### Trigonometric and hyperbolic functions
| Command | Purpose |
|---------|---------|
| [ACS](PC-1403-BASIC-Reference.md#acs) | Arc cosine |
| [AHC / AHS / AHT](PC-1403-BASIC-Reference.md#ahc--ahs--aht) | Inverse hyperbolic functions |
| [ASN](PC-1403-BASIC-Reference.md#asn) | Arc sine |
| [ATN](PC-1403-BASIC-Reference.md#atn) | Arc tangent |
| [COS](PC-1403-BASIC-Reference.md#cos) | Cosine |
| [DEG](PC-1403-BASIC-Reference.md#deg) | Degrees-minutes-seconds to decimal degrees |
| [DEGREE](PC-1403-BASIC-Reference.md#degree) | Angle unit: degrees |
| [DMS](PC-1403-BASIC-Reference.md#dms) | Decimal degrees to degrees-minutes-seconds |
| [GRAD](PC-1403-BASIC-Reference.md#grad) | Angle unit: grads |
| [HCS / HSN / HTN](PC-1403-BASIC-Reference.md#hcs--hsn--htn) | Hyperbolic functions |
| [POL](PC-1403-BASIC-Reference.md#pol) | Rectangular to polar coordinates (into Y, Z) |
| [RADIAN](PC-1403-BASIC-Reference.md#radian) | Angle unit: radians |
| [REC](PC-1403-BASIC-Reference.md#rec) | Polar to rectangular coordinates (into Y, Z) |
| [SIN](PC-1403-BASIC-Reference.md#sin) | Sine |
| [TAN](PC-1403-BASIC-Reference.md#tan) | Tangent |

### Logic and number bases
| Command | Purpose |
|---------|---------|
| [AND / OR / NOT / XOR](PC-1403-BASIC-Reference.md#and--or--not--xor) | Bitwise logic on 16-bit integers |
| [DECI](PC-1403-BASIC-Reference.md#deci) | Hexadecimal digits to a number |
| [HEX](PC-1403-BASIC-Reference.md#hex) | Show a number in hexadecimal |

### String functions
| Command | Purpose |
|---------|---------|
| [ASC](PC-1403-BASIC-Reference.md#asc) | Code of the first character |
| [CHR$](PC-1403-BASIC-Reference.md#chr) | Character of a code |
| [LEFT$](PC-1403-BASIC-Reference.md#left) | Leftmost characters |
| [LEN](PC-1403-BASIC-Reference.md#len) | Length |
| [MID$](PC-1403-BASIC-Reference.md#mid) | Characters from the middle |
| [RIGHT$](PC-1403-BASIC-Reference.md#right) | Rightmost characters |
| [STR$](PC-1403-BASIC-Reference.md#str) | Number to string |
| [VAL](PC-1403-BASIC-Reference.md#val) | String to number |

### Sound
| Command | Purpose |
|---------|---------|
| [BEEP](PC-1403-BASIC-Reference.md#beep) | Beep n times |

### Printer (CE-126P)
| Command | Purpose |
|---------|---------|
| [LLIST](PC-1403-BASIC-Reference.md#llist) | Print the program |
| [LPRINT](PC-1403-BASIC-Reference.md#lprint) | Print values |

### Cassette (CE-126P)
| Command | Purpose |
|---------|---------|
| [CHAIN](PC-1403-BASIC-Reference.md#chain) | Load the next program and run it |
| [CLOAD](PC-1403-BASIC-Reference.md#cload) | Load a program |
| [CLOAD?](PC-1403-BASIC-Reference.md#cload-1) | Verify a recording against memory |
| [CLOAD M](PC-1403-BASIC-Reference.md#cload-m) | Load machine code |
| [CSAVE](PC-1403-BASIC-Reference.md#csave) | Save the programs |
| [CSAVE M](PC-1403-BASIC-Reference.md#csave-m) | Save machine code |
| [INPUT#](PC-1403-BASIC-Reference.md#input-1) | Read variables from tape |
| [MERGE](PC-1403-BASIC-Reference.md#merge) | Add a program to the one in memory |
| [PRINT#](PC-1403-BASIC-Reference.md#print-1) | Write variables to tape |

### Disk drive (CE-140F)
| Command | Purpose |
|---------|---------|
| [CHAIN](PC-1403-BASIC-Reference.md#chain) | Load a program from disk and run it |
| [CLOSE](PC-1403-BASIC-Reference.md#close) | Close data files |
| [COPY](PC-1403-BASIC-Reference.md#copy) | Copy files |
| [DSKF](PC-1403-BASIC-Reference.md#dskf) | Free bytes on the disk |
| [EOF](PC-1403-BASIC-Reference.md#eof) | End of a data file reached? |
| [FILES](PC-1403-BASIC-Reference.md#files) | Show the directory |
| [INIT](PC-1403-BASIC-Reference.md#init) | Format a disk |
| [INPUT#](PC-1403-BASIC-Reference.md#input-1) | Read from a data file |
| [KILL](PC-1403-BASIC-Reference.md#kill) | Delete a file |
| [LFILES](PC-1403-BASIC-Reference.md#lfiles) | Print the directory |
| [LOAD](PC-1403-BASIC-Reference.md#load) | Load a program |
| [LOAD M](PC-1403-BASIC-Reference.md#load-m) | Load (and start) machine code |
| [LOC](PC-1403-BASIC-Reference.md#loc) | Records read or written |
| [LOF](PC-1403-BASIC-Reference.md#lof) | File size |
| [MERGE](PC-1403-BASIC-Reference.md#merge) | Add a program from disk |
| [NAME](PC-1403-BASIC-Reference.md#name) | Rename a file |
| [OPEN](PC-1403-BASIC-Reference.md#open) | Open a data file |
| [PRINT#](PC-1403-BASIC-Reference.md#print-1) | Write to a data file |
| [SAVE](PC-1403-BASIC-Reference.md#save) | Save the program (binary or ASCII) |
| [SAVE M](PC-1403-BASIC-Reference.md#save-m) | Save machine code |
| [SET](PC-1403-BASIC-Reference.md#set) | Protect or unprotect a file |

### Machine code
| Command | Purpose |
|---------|---------|
| [CALL](PC-1403-BASIC-Reference.md#call) | Run machine code |
| [CLOAD M](PC-1403-BASIC-Reference.md#cload-m) | Load machine code from tape |
| [CSAVE M](PC-1403-BASIC-Reference.md#csave-m) | Save machine code to tape |
| [LOAD M](PC-1403-BASIC-Reference.md#load-m) | Load machine code from disk |
| [PEEK](PC-1403-BASIC-Reference.md#peek) | Read a byte from memory |
| [POKE](PC-1403-BASIC-Reference.md#poke) | Write bytes to memory |
| [SAVE M](PC-1403-BASIC-Reference.md#save-m) | Save machine code to disk |
