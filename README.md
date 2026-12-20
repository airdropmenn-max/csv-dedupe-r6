# csv-dedupe-r6

![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)
![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/airdropmenn-max/csv-dedupe-r6/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/airdropmenn-max/csv-dedupe-r6/reward.svg)

Entry for the make.fun bounty [Fastest CSV Dedupe Sprint in Node](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes `entry.txt`: a 374-character Node program (`main.mjs`) that
reads `/input/<id>.in` (discovered by extension, any id) and writes the
deduplicated CSV to `/output/<id>.out`.

Design, correctness first:

- Header printed once, unchanged, and kept **outside** the Set — a data row
  equal to the header survives (seeding the Set with the header would drop it).
- Exact duplicate data rows removed keeping first occurrence and original
  order: one read, one `split`, one `new Set(rows)` pass, one `join`.
- Rows compared as whole lines; quoted commas need no parsing.
- `pop()` drops exactly one trailing empty line; any other blank data rows
  are kept once (double trailing newline = one blank data row).
- Every output line ends with a newline, including header-only and
  no-trailing-newline inputs.

Verified locally: 11/11 edge cases pass (basic dupes, header-equal row,
header-only ± newline, no trailing newline, double/triple trailing newline,
mid-file blank dupes, first-occurrence order, near-dupe whole lines, quoted
commas). Benchmark, 200k rows / 100k unique, median of 9 runs including Node
startup: chosen Set-spread 341.6 ms vs filter-loop runner-up 368.8 ms.

Variants considered: Set seeded with header (rejected: drops header-equal
data row), filter loop with `seen.has/add` (runner-up, longer and slower),
streaming readline (more code, per-line overhead), hardcoded input filename
(rejected: `<id>` is not fixed).
