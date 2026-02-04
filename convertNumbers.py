# pylint: disable=invalid-name
"""
convertNumbers.py

Reads a file containing items (presumably integers) and converts each one to
binary and hexadecimal using basic algorithms (no bin/hex built-ins).
"""

import sys
import time


RESULTS_FILE = "ConvertionResults.txt"
HEX_DIGITS = "0123456789ABCDEF"


def read_integers(file_path):
    """Validate y convert the values to integer"""
    numbers = []
    line_number = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line_number += 1
                value = line.strip()

                if value == "":
                    print(f"[ERROR] Line {line_number}: Empty value ignored.")
                    continue

                try:
                    num = int(value)
                    numbers.append(num)
                except ValueError:
                    print(f"[ERROR] Line {line_number}: '{value}' is not an integer.")
    except FileNotFoundError:
        print(f"[FATAL] File not found: {file_path}")
        sys.exit(1)

    return numbers


def to_binary(n):
    """Cast to bynary"""
    if n == 0:
        return "0"

    sign = ""
    if n < 0:
        sign = "-"
        n = -n

    digits = []
    while n > 0:
        remainder = n % 2
        digits.append(str(remainder))
        n //= 2

    digits.reverse()
    return sign + "".join(digits)


def to_hexadecimal(n):
    """Cast to hexadecimal"""
    if n == 0:
        return "0"

    sign = ""
    if n < 0:
        sign = "-"
        n = -n

    digits = []
    while n > 0:
        remainder = n % 16
        digits.append(HEX_DIGITS[remainder])
        n //= 16

    digits.reverse()
    return sign + "".join(digits)


def write_results(content):
    """Write results"""
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        file.write(content)


def main():
    """Program entry point: reads file, computes statistics, outputs results."""
    if len(sys.argv) < 2:
        print("Usage: python convertNumbers.py fileWithData.txt")
        sys.exit(1)

    file_path = sys.argv[1]
    start_time = time.time()

    numbers = read_integers(file_path)

    lines = [
        "=== Conversion Results (Binary & Hex) ===",
        f"Input file: {file_path}",
        f"Valid items: {len(numbers)}",
        "",
        "Number\tBinary\tHexadecimal",
        "----------------------------------------",
    ]

    for n in numbers:
        b = to_binary(n)
        h = to_hexadecimal(n)
        lines.append(f"{n}\t{b}\t{h}")

    elapsed = time.time() - start_time
    lines.append("")
    lines.append(f"Elapsed time (seconds): {elapsed}")
    lines.append("========================================")

    output = "\n".join(lines)
    print(output)
    write_results(output)


if __name__ == "__main__":
    main()
