# pylint: disable=invalid-name
"""
computeStatistics.py

Reads a file containing items (presumably numbers) and computes descriptive
statistics using basic algorithms (no math/statistics libraries for the
calculations).

Outputs results to console and to StatisticsResults.txt.
"""

import sys
import time


RESULTS_FILE = "StatisticsResults.txt"


def read_numbers(file_path):
    """
    Reads a file line by line, extracting valid numbers.
    Invalid entries are reported but do not stop execution.

    Returns:
        list[float]: list of valid numbers
    """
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
                    num = float(value)
                    numbers.append(num)
                except ValueError:
                    print(f"[ERROR] Line {line_number}: '{value}' is not a number.")
    except FileNotFoundError:
        print(f"[FATAL] File not found: {file_path}")
        sys.exit(1)

    return numbers


def compute_mean(numbers):
    """Calculate mean value"""
    total = 0.0
    count = 0

    for n in numbers:
        total += n
        count += 1

    if count == 0:
        return None

    return total / count


def compute_sorted(numbers):
    """
    Returns a sorted copy of the numbers without using advanced libraries.
    Note: Using built-in sorted() is acceptable; it is not a statistics function.
    """
    return sorted(numbers)


def compute_median(numbers):
    """Calculate median value"""
    if len(numbers) == 0:
        return None

    sorted_nums = compute_sorted(numbers)
    n = len(sorted_nums)
    mid = n // 2

    if n % 2 == 1:
        return sorted_nums[mid]

    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0


def compute_mode(numbers):
    """
    Computes mode using a frequency dictionary.
    Returns None if there is no unique mode.
    """
    if len(numbers) == 0:
        return None

    freq = {}
    for n in numbers:
        if n in freq:
            freq[n] += 1
        else:
            freq[n] = 1

    max_count = 0
    for _, count in freq.items():
        max_count = max(max_count, count)

    if max_count <= 1:
        return None

    modes = []
    for key, count in freq.items():
        if count == max_count:
            modes.append(key)

    if len(modes) != 1:
        return None

    return modes[0]


def compute_variance(numbers, mean):
    """
    Population variance: average of squared deviations.
    """
    if len(numbers) == 0 or mean is None:
        return None

    total = 0.0
    count = 0

    for n in numbers:
        diff = n - mean
        total += diff * diff
        count += 1

    return total / count


def compute_std_dev(variance):
    """
    Standard deviation using Newton's method for square root.
    """
    if variance is None:
        return None

    if variance < 0:
        return None

    if variance == 0:
        return 0.0

    x = variance
    for _ in range(30):
        x = 0.5 * (x + variance / x)

    return x


def format_value(value):
    """
    When the value is None retur N/A
    """
    if value is None:
        return "N/A"
    return str(value)


def write_results(content):
    """
    Write the result in a file
    """
    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        file.write(content)


def main():
    """Program entry point: reads file, computes statistics, outputs results."""
    if len(sys.argv) < 2:
        print("Usage: python computeStatistics.py fileWithData.txt")
        sys.exit(1)

    file_path = sys.argv[1]
    start_time = time.time()

    numbers = read_numbers(file_path)

    mean = compute_mean(numbers)
    median = compute_median(numbers)
    mode = compute_mode(numbers)
    variance = compute_variance(numbers, mean)
    std_dev = compute_std_dev(variance)

    elapsed = time.time() - start_time

    output_lines = [
        "=== Descriptive Statistics Results ===",
        f"Input file: {file_path}",
        f"Valid items: {len(numbers)}",
        "",
        f"Mean: {format_value(mean)}",
        f"Median: {format_value(median)}",
        f"Mode: {format_value(mode)}",
        f"Variance: {format_value(variance)}",
        f"Standard Deviation: {format_value(std_dev)}",
        "",
        f"Elapsed time (seconds): {elapsed}",
        "=====================================",
    ]

    output_text = "\n".join(output_lines)

    print(output_text)
    write_results(output_text)


if __name__ == "__main__":
    main()
