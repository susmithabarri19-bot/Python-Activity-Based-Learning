# Case Study 04 (Q27): Advanced Numeric Pattern Generator
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, pattern generation, lists, and tuples.

print("=" * 70)
print("ADVANCED NUMERIC PATTERN GENERATOR (HOLLOW DIAMOND)")
print("=" * 70)

# Test dimensions: (test_label, rows_n)
# Valid dimension rule: n must be an odd integer >= 3 and <= 15
test_dimensions = [
    ("Valid Odd Dimension (n = 5)", 5),
    ("Valid Odd Dimension (n = 7)", 7),
    ("Invalid Even Dimension (n = 4)", 4),
    ("Invalid Too Small (n = 1)", 1),
    ("Invalid Negative (n = -3)", -3),
]

for label, n in test_dimensions:
    print(f"\n--- {label} ---")

    if n < 3 or n > 15:
        print(f"ERROR: Dimension {n} is invalid. Allowed range is 3 to 15.")
        continue
    if n % 2 == 0:
        print(f"ERROR: Dimension {n} is even. An odd integer is required for symmetry.")
        continue

    half = n // 2

    # Upper half including middle row (0 to half)
    for i in range(half + 1):
        row_str = ""
        # Leading spaces for alignment (2 chars per column)
        for s in range(half - i):
            row_str = row_str + "  "

        num = i + 1
        if i == 0:
            row_str = row_str + str(num)
        else:
            row_str = row_str + str(num)
            # Inner hollow spaces
            inner_spaces = (2 * i) - 1
            for sp in range(inner_spaces):
                row_str = row_str + "  "
            row_str = row_str + " " + str(num)

        print(row_str)

    # Lower half (half - 1 down to 0)
    for i in range(half - 1, -1, -1):
        row_str = ""
        for s in range(half - i):
            row_str = row_str + "  "

        num = i + 1
        if i == 0:
            row_str = row_str + str(num)
        else:
            row_str = row_str + str(num)
            inner_spaces = (2 * i) - 1
            for sp in range(inner_spaces):
                row_str = row_str + "  "
            row_str = row_str + " " + str(num)

        print(row_str)

print("\n" + "=" * 70)
print("Pattern generation test suite completed.")
print("=" * 70)
