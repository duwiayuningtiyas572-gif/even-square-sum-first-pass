"""Sum the squares of the even integers on one line.

Reads the single .in file in MAKEFUN_INPUT_DIR (fallback /input) and
writes the exact sum plus a newline to the matching .out file in
MAKEFUN_OUTPUT_DIR (fallback /output).

Parity comes from the last digit byte ('0' is 48, even, so the byte's
low bit is the digit's parity), so odd integers -- including ones with
1,000 digits -- are never converted. Even values are converted with
Python's exact integers and cached by their raw token, which makes
heavily repeated inputs nearly free.
"""

import os


def solve(data):
    total = 0
    cache = {}
    cache_get = cache.get
    for token in data.split():
        if token[-1] & 1 == 0:  # last digit even -> integer even
            square = cache_get(token)
            if square is None:
                value = int(token)
                square = value * value
                cache[token] = square
            total += square
    return total


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in sorted(os.listdir(input_dir)):
        if not name.endswith(".in"):
            continue
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        answer = str(solve(data)).encode() + b"\n"
        out_name = name[:-3] + ".out"
        with open(os.path.join(output_dir, out_name), "wb") as handle:
            handle.write(answer)


if __name__ == "__main__":
    main()
