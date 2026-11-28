# Case Study 04 (Q27): Advanced Numeric Pattern Generator

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Develop a Python program that generates a symmetric hollow numeric diamond pattern based on a given odd dimension `n`. The program must validate dimensions (rejecting even numbers, values `< 3`, or values `> 15`) and produce cleanly aligned numeric output using nested loops.

---

## 2. Objectives
- Validate input dimensions before attempting pattern generation.
- Use nested `for` loops to construct upper and lower halves of a symmetric hollow numeric diamond.
- Maintain exact horizontal and vertical alignment across rows using computed leading and inner spacing.
- Demonstrate both valid patterns and clear error diagnostics on invalid inputs.

---

## 3. Assumptions
- Allowed dimension `n` must be an **odd integer** in the inclusive range **3 to 15**.
- Each row index `i` (from `0` to `n // 2` and back down) prints the numeric value `i + 1`.
- Leading spaces and inner hollow spaces use 2-character spacing units so single-digit columns remain symmetric.

---

## 4. Algorithm
1. **Start** and initialize `test_dimensions` list of `(label, n)` tuples.
2. For each `(label, n)`:
   - Validate `3 <= n <= 15` and `n % 2 != 0`; if invalid, print an explicit error message and continue.
   - Compute `half = n // 2`.
   - **Upper half** (`i` from `0` to `half`):
     - Append `(half - i)` double-spaces for leading padding.
     - Append `i + 1`. If `i > 0`, append `(2 * i - 1)` double-spaces, a single space, and `i + 1`.
     - Print the row string.
   - **Lower half** (`i` from `half - 1` down to `0`):
     - Repeat the symmetric spacing and number construction and print each row.
3. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Fetch next test dimension n"]
    B --> C{"3 <= n <= 15?"}
    C -- No --> E1["Print out-of-range error"] --> H
    C -- Yes --> D{"n % 2 != 0?"}
    D -- No --> E2["Print even-dimension error"] --> H
    D -- Yes --> F["Build & print upper half rows (0 to n//2)"]
    F --> G["Build & print lower half rows (n//2 - 1 down to 0)"]
    G --> H{"More test cases?"}
    H -- Yes --> B
    H -- No --> I["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    FOR EACH (label, n) IN test_dimensions DO
        IF n < 3 OR n > 15 THEN
            PRINT "ERROR: Invalid range"
            CONTINUE
        ENDIF
        IF n MOD 2 == 0 THEN
            PRINT "ERROR: Even integer not allowed"
            CONTINUE
        ENDIF

        half = n // 2
        FOR i = 0 TO half DO
            BUILD row_str WITH (half - i) leading double-spaces AND (i + 1)
            IF i > 0 THEN
                APPEND (2 * i - 1) inner double-spaces, space, AND (i + 1)
            ENDIF
            PRINT row_str
        ENDFOR

        FOR i = half - 1 DOWNTO 0 DO
            BUILD symmetric row_str AND PRINT
        ENDFOR
    ENDFOR
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 04 (Q27): Advanced Numeric Pattern Generator
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, pattern generation, lists, and tuples.

print("=" * 70)
print("ADVANCED NUMERIC PATTERN GENERATOR (HOLLOW DIAMOND)")
print("=" * 70)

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

    for i in range(half + 1):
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
```

---

## 8. Test Cases

| TC ID | Scenario | Input (`n`) | Expected Output | Actual Output | Status |
| :-: | :--- | :-: | :--- | :--- | :---: |
| TC01 | Minimum-mid odd diamond | `5` | 5-row symmetric hollow diamond (`1..3..1`) | Symmetric 5-row hollow diamond | Pass |
| TC02 | Larger odd diamond | `7` | 7-row symmetric hollow diamond (`1..4..1`) | Symmetric 7-row hollow diamond | Pass |
| TC03 | Even dimension rejection | `4` | Error rejecting even input | `ERROR: Dimension 4 is even...` | Pass |
| TC04 | Below minimum bound | `1` | Error stating allowed range 3 to 15 | `ERROR: Dimension 1 is invalid...` | Pass |
| TC05 | Negative dimension | `-3` | Error stating allowed range 3 to 15 | `ERROR: Dimension -3 is invalid...` | Pass |

---

## 9. Output Screenshots

![Advanced Numeric Pattern Generator Output](./output.png)

---

## 10. Conclusion
The pattern generator demonstrates nested loop control, boundary validation, and precise spacing calculations to produce symmetric hollow numeric diamonds while safely rejecting malformed dimensions.
