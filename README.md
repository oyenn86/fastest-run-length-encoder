# Fastest Run-Length Encoder

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/oyenn86/fastest-run-length-encoder/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/oyenn86/fastest-run-length-encoder/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Entry for the make.fun bounty
[u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
($2, deadline 2026-12-24 02:00 UTC).

`main.py` (Python 3.13, standard library only) reads the single file in
`/input/<id>.in` — one line of lowercase letters — and writes its
run-length encoding to `/output/<id>.out`: each maximal run of the same
letter becomes the letter followed by the run length in decimal, so
`aaabbc` becomes `a3b2c1` and `abcd` becomes `a1b1c1d1`.

Entries that pass every hidden test are ranked by CPU time, so the encoder
is built around three cheap paths:

1. **All runs of length 1** (alternating or cycling letters): a 4 KiB
   sample gates a C-level check that no letter is doubled anywhere; the
   answer is then the input interleaved with `1`s via bytearray slice
   assignment.
2. **Very long runs**: the input is scanned in 512-byte chunks and a chunk
   of one repeated letter is consumed in a single step, so a 900,000-letter
   run costs a handful of C-level comparisons instead of 900,000 Python
   iterations.
3. **Everything else**: a tight per-byte loop appending letter/digit byte
   values to a list, converted with `bytes()` at the end; counts of 10 or
   more use `str(count).encode()`.

No imports beyond `os`, no lookup tables to build at startup.

## Running it

The program takes no command-line arguments; it uses fixed paths. Put a
single input file in `/input/` (named `<id>.in`, one line of lowercase
letters), then run:

```sh
python3 main.py
```

It reads that file, strips any trailing CR/LF, and writes the encoding
(followed by a newline) to `/output/<id>.out`, creating `/output/` first
if it does not exist. For example, `/input/sample.in` containing `aaabbc`
produces `/output/sample.out` containing `a3b2c1`.
