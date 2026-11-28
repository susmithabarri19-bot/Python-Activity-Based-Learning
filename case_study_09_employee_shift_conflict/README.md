# Case Study 09 (Q48): Tuple-Based Employee Shift Conflict Detection

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Represent employee work shifts as tuples containing employee ID, employee name, day of the week, start hour, and end hour. Combine shift schedules using tuple operations, validate time intervals, compare shift intervals pairwise to detect overlapping assignments on the same day for the same employee, and list all employees with conflicting schedules.

---

## 2. Objectives
- Model immutable shift records using Python tuples and combine schedules using tuple concatenation (`+`).
- Extract fields cleanly using tuple slicing (`[:2]`, `[2:]`) and tuple unpacking.
- Validate shift boundaries (`0 <= start < end <= 24`).
- Accurately detect true overlapping intervals while allowing back-to-back shifts (e.g., `08:00-12:00` and `12:00-17:00`).

---

## 3. Assumptions
- Each shift tuple has the format `(emp_id, emp_name, day, start_hour, end_hour)` using 24-hour integer values (`0` to `24`).
- Shifts are treated as half-open intervals `[start, end)`, meaning two shifts ending and starting at the exact same hour do **not** conflict.
- Two valid shifts for the same `emp_id` and `day` overlap if and only if `s1 < e2 and s2 < e1`.

---

## 4. Algorithm
1. **Start** and define `morning_shifts` and `afternoon_shifts` tuples; concatenate them into `all_shifts = morning_shifts + afternoon_shifts`.
2. Partition `all_shifts` into `valid_shifts` and `invalid_shifts` by checking `start_hr < 0 or end_hr > 24 or start_hr >= end_hr`.
3. Display any invalid shift intervals.
4. Use nested loops (`i` from `0` to `len(valid_shifts) - 1`, `j` from `i + 1` to `len(valid_shifts) - 1`):
   - Unpack shift `i`, and slice/unpack shift `j`.
   - If `id1 == id2` and `day1 == day2` and `s1 < e2 and s2 < e1`:
     - Compute `overlap_start = max(s1, s2)` and `overlap_end = min(e1, e2)` via conditionals.
     - Append the conflict tuple to `conflicts` and add the employee to `conflicted_employees` (avoiding duplicates).
5. Display all detected conflicts with exact overlap windows and the list of conflicted employees.
6. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Concatenate morning_shifts + afternoon_shifts"]
    B --> C["Validate each shift interval (0 <= start < end <= 24)"]
    C --> D["Report invalid shifts"]
    D --> E["Pairwise nested loop (i, j) over valid_shifts"]
    E --> F{"Same emp_id & day AND s1 < e2 AND s2 < e1?"}
    F -- Yes --> G["Compute overlap window & record conflict + employee"]
    F -- No --> H["No conflict for pair"]
    G --> I{"More pairs?"}
    H --> I
    I -- Yes --> E
    I -- No --> J["Print conflicts & conflicted employees"]
    J --> K["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET all_shifts = morning_shifts + afternoon_shifts
    INITIALIZE valid_shifts = [], invalid_shifts = []

    FOR EACH shift IN all_shifts DO
        UNPACK emp_id, emp_name, day, start_hr, end_hr FROM shift
        IF start_hr < 0 OR end_hr > 24 OR start_hr >= end_hr THEN
            APPEND shift TO invalid_shifts
        ELSE
            APPEND shift TO valid_shifts
        ENDIF
    ENDFOR

    INITIALIZE conflicts = [], conflicted_employees = []
    FOR i = 0 TO LENGTH(valid_shifts) - 1 DO
        UNPACK id1, name1, day1, s1, e1 FROM valid_shifts[i]
        FOR j = i + 1 TO LENGTH(valid_shifts) - 1 DO
            UNPACK id2, name2 FROM valid_shifts[j][:2]
            UNPACK day2, s2, e2 FROM valid_shifts[j][2:]
            IF id1 == id2 AND day1 == day2 AND s1 < e2 AND s2 < e1 THEN
                COMPUTE overlap_start, overlap_end
                RECORD conflict AND employee
            ENDIF
        ENDFOR
    ENDFOR
    PRINT invalid_shifts, conflicts, AND conflicted_employees
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 09 (Q48): Tuple-Based Employee Shift Conflict Detection
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, tuple operations, and unpacking.

print("=" * 74)
print("TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 74)

morning_shifts = (
    ("EMP01", "Riya Sen",    "Monday",    9,  13),
    ("EMP02", "Vikram Rao",  "Monday",    8,  12),
    ("EMP01", "Riya Sen",    "Tuesday",   9,  13),
    ("EMP03", "Neha Kapoor", "Wednesday", 10, 14),
)

afternoon_shifts = (
    ("EMP01", "Riya Sen",    "Monday",    12, 16),
    ("EMP02", "Vikram Rao",  "Monday",    12, 17),
    ("EMP03", "Neha Kapoor", "Wednesday", 13, 18),
    ("EMP04", "Arjun Nair",  "Thursday",  15, 11),
)

all_shifts = morning_shifts + afternoon_shifts

valid_shifts = []
invalid_shifts = []

for shift in all_shifts:
    emp_id, emp_name, day, start_hr, end_hr = shift
    if start_hr < 0 or end_hr > 24 or start_hr >= end_hr:
        invalid_shifts.append(shift)
    else:
        valid_shifts.append(shift)

print(f"\nTotal Shift Records: {len(all_shifts)} | Valid: {len(valid_shifts)} | Invalid: {len(invalid_shifts)}")

if len(invalid_shifts) > 0:
    print("\n[INVALID SHIFT INTERVALS]")
    print("-" * 74)
    for inv in invalid_shifts:
        eid, ename, dy, s_hr, e_hr = inv
        print(f"INVALID: {eid} ({ename}) | {dy} {s_hr:02d}:00-{e_hr:02d}:00 (Start must be < End within 0..24)")

conflicts = []
conflicted_employees = []

for i in range(len(valid_shifts)):
    id1, name1, day1, s1, e1 = valid_shifts[i]
    for j in range(i + 1, len(valid_shifts)):
        id2, name2 = valid_shifts[j][:2]
        day2, s2, e2 = valid_shifts[j][2:]

        if id1 == id2 and day1 == day2:
            if s1 < e2 and s2 < e1:
                overlap_start = s1 if s1 > s2 else s2
                overlap_end = e1 if e1 < e2 else e2
                conflicts.append((id1, name1, day1, (s1, e1), (s2, e2), (overlap_start, overlap_end)))
                emp_label = id1 + " - " + name1
                if emp_label not in conflicted_employees:
                    conflicted_employees.append(emp_label)

print("\n[DETECTED SHIFT CONFLICTS]")
print("-" * 74)
if len(conflicts) == 0:
    print("No scheduling conflicts detected.")
else:
    for c in conflicts:
        eid, ename, dy, slot1, slot2, ov = c
        s1, e1 = slot1
        s2, e2 = slot2
        ov_s, ov_e = ov
        print(f"CONFLICT | {eid} ({ename}) on {dy}:")
        print(f"   Shift A: {s1:02d}:00-{e1:02d}:00  vs  Shift B: {s2:02d}:00-{e2:02d}:00")
        print(f"   Overlap: {ov_s:02d}:00-{ov_e:02d}:00 ({ov_e - ov_s} hour(s))")

print("\n[EMPLOYEES WITH CONFLICTING SCHEDULES]")
print("-" * 74)
for emp in conflicted_employees:
    print(f" - {emp}")
print("=" * 74)
```

---

## 8. Test Cases

| TC ID | Employee | Shift Pair / Record | Expected Result | Actual Result | Status |
| :-: | :-: | :--- | :--- | :--- | :---: |
| TC01 | `EMP01` | Monday `09-13` & `12-16` | Conflict detected (`12:00-13:00`, 1 hr) | Conflict detected (`12:00-13:00`) | Pass |
| TC02 | `EMP01` | Monday `09-13` vs Tuesday `09-13` | Different days -> No conflict | Not flagged | Pass |
| TC03 | `EMP02` | Monday `08-12` & `12-17` | Back-to-back boundary -> No conflict | Not flagged | Pass |
| TC04 | `EMP03` | Wednesday `10-14` & `13-18` | Conflict detected (`13:00-14:00`, 1 hr) | Conflict detected (`13:00-14:00`) | Pass |
| TC05 | `EMP04` | Thursday `15-11` | Invalid shift (`start >= end`) | Listed under Invalid Shifts | Pass |

---

## 9. Output Screenshots

![Tuple-Based Employee Shift Conflict Detection Output](./output.png)

---

## 10. Conclusion
The Employee Shift Conflict Detector effectively showcases tuple immutability, tuple concatenation, slicing, and unpacking combined with interval-overlap logic to catch scheduling errors before roster finalization.
