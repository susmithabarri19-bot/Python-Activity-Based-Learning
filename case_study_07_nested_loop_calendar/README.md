# Case Study 07 (Q37): Nested Loop Calendar Generator

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Develop a Python calendar generator using nested loops that takes a month title, a starting weekday index (`0` for Sunday through `6` for Saturday), and the number of days in the month, validates both inputs, and prints a neatly aligned 7-column monthly calendar grid.

---

## 2. Objectives
- Validate starting weekday indices (`0..6`) and valid month lengths (`28, 29, 30, 31`).
- Use nested `while` and `for` loops to render leading blanks before day `1` and wrap weeks every 7 columns.
- Right-align day numbers cleanly beneath weekday headers (`Sun` to `Sat`).
- Test regular, leap-year February, and invalid input cases.

---

## 3. Assumptions
- Weekday indices are `0 = Sun, 1 = Mon, 2 = Tue, 3 = Wed, 4 = Thu, 5 = Fri, 6 = Sat`.
- Valid month lengths are strictly `(28, 29, 30, 31)`.
- Each column has a fixed width of **4 characters** (`>4`).

---

## 4. Algorithm
1. **Start** and initialize `WEEKDAYS`, `VALID_MONTH_LENGTHS`, and `calendar_requests`.
2. For each `(title, start_day, num_days)` in `calendar_requests`:
   - Validate `0 <= start_day <= 6`; if invalid, print error and continue.
   - Validate `num_days in VALID_MONTH_LENGTHS`; if invalid, print error and continue.
   - Print the `WEEKDAYS` header row and divider line.
   - Set `day_counter = 1` and `current_col = 0`.
   - Outer `while day_counter <= num_days`:
     - Initialize `row_line = ""`.
     - Inner `for col in range(7)`:
       - If `current_col < start_day`, append 4 spaces and increment `current_col`.
       - Else if `day_counter <= num_days`, append right-aligned `day_counter`, increment `day_counter` and `current_col`.
       - Else append 4 spaces.
     - Print `row_line`.
3. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Fetch next (title, start_day, num_days)"]
    B --> C{"0 <= start_day <= 6 AND num_days in (28,29,30,31)?"}
    C -- No --> D["Print validation error"] --> I
    C -- Yes --> E["Print weekday header & set day_counter = 1, current_col = 0"]
    E --> F{"day_counter <= num_days?"}
    F -- Yes --> G["Loop 7 columns: pad blanks or format day_counter"]
    G --> H["Print weekly row"] --> F
    F -- No --> I{"More calendar requests?"}
    I -- Yes --> B
    I -- No --> J["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET WEEKDAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
    SET VALID_MONTH_LENGTHS = (28, 29, 30, 31)

    FOR EACH (title, start_day, num_days) IN calendar_requests DO
        IF start_day < 0 OR start_day > 6 THEN
            PRINT "ERROR: Invalid weekday index"
            CONTINUE
        ENDIF
        IF num_days NOT IN VALID_MONTH_LENGTHS THEN
            PRINT "ERROR: Invalid month length"
            CONTINUE
        ENDIF

        PRINT formatted WEEKDAYS header
        SET day_counter = 1, current_col = 0
        WHILE day_counter <= num_days DO
            SET row_line = ""
            FOR col = 0 TO 6 DO
                IF current_col < start_day THEN
                    row_line = row_line + "    "
                    current_col = current_col + 1
                ELSE IF day_counter <= num_days THEN
                    row_line = row_line + FORMAT(day_counter, width=4)
                    day_counter = day_counter + 1
                    current_col = current_col + 1
                ELSE
                    row_line = row_line + "    "
                ENDIF
            ENDFOR
            PRINT row_line
        ENDWHILE
    ENDFOR
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 07 (Q37): Nested Loop Calendar Generator
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, pattern generation, lists, and tuples.

print("=" * 68)
print("NESTED LOOP MONTHLY CALENDAR GENERATOR")
print("=" * 68)

WEEKDAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
VALID_MONTH_LENGTHS = (28, 29, 30, 31)

calendar_requests = [
    ("October 2026", 4, 31),
    ("February 2026", 0, 28),
    ("February 2024 (Leap)", 4, 29),
    ("Invalid Days Test", 2, 32),
    ("Invalid Weekday Test", 7, 30),
]

for req in calendar_requests:
    title, start_day, num_days = req
    print(f"\n--- {title} ---")

    if start_day < 0 or start_day > 6:
        print(f"ERROR: Starting weekday index '{start_day}' is invalid (must be 0 to 6).")
        continue

    if num_days not in VALID_MONTH_LENGTHS:
        print(f"ERROR: Month length '{num_days}' is invalid (allowed: 28, 29, 30, 31).")
        continue

    header = ""
    for d in WEEKDAYS:
        header = header + f"{d:>4}"
    print(header)
    print("-" * 28)

    day_counter = 1
    current_col = 0

    while day_counter <= num_days:
        row_line = ""
        for col in range(7):
            if current_col < start_day:
                row_line = row_line + "    "
                current_col = current_col + 1
            elif day_counter <= num_days:
                row_line = row_line + f"{day_counter:>4}"
                day_counter = day_counter + 1
                current_col = current_col + 1
            else:
                row_line = row_line + "    "
        print(row_line)

print("\n" + "=" * 68)
print("Calendar generation complete.")
print("=" * 68)
```

---

## 8. Test Cases

| TC ID | Request | Input `(start_day, num_days)` | Expected Outcome | Actual Outcome | Status |
| :-: | :--- | :---: | :--- | :--- | :---: |
| TC01 | October 2026 | `(4, 31)` | Starts on Thu (`1..3` row 1), ends Sat `31` | Aligned 5-week grid (`1..31`) | Pass |
| TC02 | February 2026 | `(0, 28)` | Exact 4-week Sun–Sat block (`1..28`) | Exact 4-row grid | Pass |
| TC03 | February 2024 (Leap) | `(4, 29)` | Starts on Thu, includes day `29` | Aligned 5-row grid (`1..29`) | Pass |
| TC04 | Invalid month length | `(2, 32)` | Error message rejecting `32` days | `ERROR: Month length '32' is invalid...` | Pass |
| TC05 | Invalid weekday index | `(7, 30)` | Error message rejecting index `7` | `ERROR: Starting weekday index '7' is invalid...` | Pass |

---

## 9. Output Screenshots

![Nested Loop Calendar Generator Output](./output.png)

---

## 10. Conclusion
The Nested Loop Calendar Generator cleanly aligns variable-length months and starting weekdays into formatted 7-column grids while enforcing strict validation on weekday indices and month lengths.
