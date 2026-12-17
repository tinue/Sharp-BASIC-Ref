#!/usr/bin/env python3
"""Checks Keyword-Tokens.md for what sde's build does not check.

1. Order rule: in a tagged table (the PC-1403 family), each machine's rows are in its
   ROM's order, and the ROM's tokenizer takes the first row that starts with the letters
   typed before a dot. So each row's Abbrev must be the shortest prefix whose first row,
   among that machine's rows, is the row itself.
2. Lineage: for related tables (a later machine and the one it derives from), every
   keyword in both must agree on the compared fields, or the later row's Notes must say
   why. Keywords the later table leaves out are listed for information.

Usage: tools/check-token-lineage.py [Keyword-Tokens.md]    exit 1 on any error
"""
import re
import sys
from pathlib import Path

# (base, derived, fields that must match). A table is `Id` or `Id/tag`. Codes are
# compared only where the derived machine reuses the base's codes.
RELATIONS = [
    # The PC-1360 has its own FE-prefixed codes.
    ("Pc140x/1403", "Pc1360", ("abbrev", "kind")),
    # The PC-1600 table lists no abbreviations: no manual documents them.
    ("Pc1500", "Pc1600", ("kind",)),
]


def parse(path):
    """{table id: [row]}, each row a dict with keyword, abbrev, code, kind, machines, notes, line."""
    tables, cur = {}, None
    for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        m = re.match(r"## Table `(\w+)`", line)
        if m:
            cur = m.group(1)
            tables[cur] = []
            continue
        if line.startswith("## "):
            cur = None
        if not (cur and line.startswith("| `")):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]
        if len(cells) == 6:
            kw, ab, code, kind, machines, notes = cells
            machines = machines.split()
        else:
            kw, ab, code, kind, notes = cells
            machines = None
        tables[cur].append(dict(keyword=kw.strip("`"), abbrev=ab.strip("`"), code=code,
                                kind=kind, machines=machines, notes=notes, line=n))
    return tables


def select(tables, ref):
    tid, _, tag = ref.partition("/")
    rows = tables[tid]
    return [r for r in rows if not tag or tag in (r["machines"] or [])]


def check_order(tables):
    errors = 0
    for tid, rows in tables.items():
        before = errors
        tags = sorted({t for r in rows for t in (r["machines"] or [])})
        for tag in tags:
            mine = [r for r in rows if tag in r["machines"]]
            names = [r["keyword"] for r in mine]
            for r in mine:
                n = r["keyword"]
                want = next((n[:k] for k in range(1, len(n))
                             if next(x for x in names if x.startswith(n[:k])) == n), "")
                if r["abbrev"] != want:
                    print(f"  ERROR line {r['line']}: {tid}/{tag} {n}: abbrev `{r['abbrev']}`, "
                          f"the row order gives `{want}`")
                    errors += 1
        if tags:
            print(f"{tid}: abbreviations follow the row order for {', '.join(tags)}"
                  if errors == before else f"{tid}: order rule broken")
    return errors


def check_lineage(tables):
    errors = 0
    for base, derived, fields in RELATIONS:
        b = {r["keyword"]: r for r in select(tables, base)}
        d = {r["keyword"]: r for r in select(tables, derived)}
        print(f"{base} -> {derived} ({', '.join(fields)})")
        quiet = True
        for kw, row in d.items():
            if kw not in b:
                continue
            diffs = [f for f in fields if row[f] != b[kw][f]]
            if not diffs:
                continue
            quiet = False
            detail = ", ".join(f"{f} {b[kw][f] or '-'} -> {row[f] or '-'}" for f in diffs)
            if row["notes"]:
                print(f"  ok    line {row['line']}: {kw}: {detail} (noted)")
            else:
                print(f"  ERROR line {row['line']}: {kw}: {detail}, no note")
                errors += 1
        dropped = [k for k in b if k not in d]
        if dropped:
            print(f"  info  not in {derived}: {' '.join(sorted(dropped))}")
        elif quiet:
            print("  identical on shared keywords")
    return errors


def main():
    path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent.parent / "Keyword-Tokens.md")
    tables = parse(path)
    errors = check_order(tables) + check_lineage(tables)
    print(f"\n{errors} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
