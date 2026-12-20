"""Fastest run-length encoder.

Reads the single input file in /input (<id>.in): one line of lowercase
letters. Writes its run-length encoding to /output/<id>.out, e.g.
aaabbc -> a3b2c1.

Speed notes (the score is CPU time):
- If no letter is ever doubled, every run has length 1 and the answer is
  just the input interleaved with "1"s, built with bytearray slice
  assignment. A short sample gates the full doubled-letter check so
  ordinary inputs pay almost nothing for this fast path.
- Otherwise a tight per-byte loop runs over 512-byte chunks. A chunk made
  of one repeated letter is consumed in one step (the uniformity check is
  a C-level bytes comparison), so very long runs are not iterated byte by
  byte in Python.
- Output is accumulated as a list of byte values (letter, digit) and
  converted with bytes() once at the end; counts of 10 or more fall back
  to str(count).encode().
"""

import os

DOUBLES = tuple(bytes((c, c)) for c in range(97, 123))


def encode(data):
    n = len(data)
    if n > 4096:
        sample = data[:4096]
        if not any(d in sample for d in DOUBLES) and not any(
            d in data for d in DOUBLES
        ):
            out = bytearray(2 * n + 1)
            out[0 : 2 * n : 2] = data
            out[1 : 2 * n : 2] = b"1" * n
            out[2 * n] = 10
            return bytes(out)

    out = []
    append = out.append
    extend = out.extend
    prev = 0
    cnt = 0
    for off in range(0, n, 512):
        block = data[off : off + 512]
        if block == block[:1] * len(block):
            c = block[0]
            if c == prev:
                cnt += len(block)
                continue
            if cnt:
                append(prev)
                if cnt < 10:
                    append(48 + cnt)
                else:
                    extend(str(cnt).encode())
            prev = c
            cnt = len(block)
            continue
        for c in block:
            if c == prev:
                cnt += 1
            else:
                if cnt:
                    append(prev)
                    if cnt < 10:
                        append(48 + cnt)
                    else:
                        extend(str(cnt).encode())
                prev = c
                cnt = 1
    if cnt:
        append(prev)
        if cnt < 10:
            append(48 + cnt)
        else:
            extend(str(cnt).encode())
    append(10)
    return bytes(out)


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read().rstrip(b"\r\n")
    result = encode(data)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    try:
        out_file = open("/output/" + out_name, "wb")
    except FileNotFoundError:
        os.makedirs("/output", exist_ok=True)
        out_file = open("/output/" + out_name, "wb")
    with out_file:
        out_file.write(result)


if __name__ == "__main__":
    main()
