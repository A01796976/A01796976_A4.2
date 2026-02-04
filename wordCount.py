# pylint: disable=invalid-name
"""
wordCount.py

Reads a file and counts distinct words and their frequencies using basic
algorithms (no Counter).
"""

import sys
import time


RESULTS_FILE = "WordCountResults.txt"


def normalize_word(word):
    """
    Basic normalization:
    - Lowercase
    - Remove surrounding punctuation
    """
    w = word.strip().lower()

    # Remove punctuation from both ends (basic approach)
    while len(w) > 0 and not w[0].isalnum():
        w = w[1:]

    while len(w) > 0 and not w[-1].isalnum():
        w = w[:-1]

    return w


def count_words(file_path):
    """word count"""
    freq = {}
    line_number = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                line_number += 1
                text = line.strip()

                if text == "":
                    continue

                parts = text.split(" ")
                for raw in parts:
                    if raw == "":
                        continue

                    word = normalize_word(raw)
                    if word == "":
                        continue

                    if word in freq:
                        freq[word] += 1
                    else:
                        freq[word] = 1

    except FileNotFoundError:
        print(f"[FATAL] File not found: {file_path}")
        sys.exit(1)

    return freq


def write_results(content):
    """Write results"""
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        file.write(content)


def main():
    """Program entry point: reads file, computes statistics, outputs results."""
    if len(sys.argv) < 2:
        print("Usage: python wordCount.py fileWithData.txt")
        sys.exit(1)

    file_path = sys.argv[1]
    start_time = time.time()

    freq = count_words(file_path)

    words = list(freq.keys())
    words.sort()

    lines = [
        "=== Word Count Results ===",
        f"Input file: {file_path}",
        f"Distinct words: {len(words)}",
        "",
        "Word\tFrequency",
        "----------------",
    ]

    for w in words:
        lines.append(f"{w}\t{freq[w]}")

    elapsed = time.time() - start_time
    lines.append("")
    lines.append(f"Elapsed time (seconds): {elapsed}")
    lines.append("========================")

    output = "\n".join(lines)
    print(output)
    write_results(output)


if __name__ == "__main__":
    main()
