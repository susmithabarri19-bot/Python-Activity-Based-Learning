# Case Study 09 (Q48): Tuple-Based Employee Shift Conflict Detection
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, tuple operations, and unpacking.

print("=" * 74)
print("TUPLE-BASED EMPLOYEE SHIFT CONFLICT DETECTION")
print("=" * 74)

# Shift tuples: (emp_id, emp_name, day, start_hour_24, end_hour_24)
# Note: Hours are in 24-hour format (0 to 24), e.g., 9 to 13 means 09:00-13:00
morning_shifts = (
    ("EMP01", "Riya Sen",    "Monday",    9,  13),
    ("EMP02", "Vikram Rao",  "Monday",    8,  12),
    ("EMP01", "Riya Sen",    "Tuesday",   9,  13),
    ("EMP03", "Neha Kapoor", "Wednesday", 10, 14),
)

afternoon_shifts = (
    ("EMP01", "Riya Sen",    "Monday",    12, 16),  # Overlaps with 09-13 on Monday
    ("EMP02", "Vikram Rao",  "Monday",    12, 17),  # Back-to-back (12 == 12), no conflict
    ("EMP03", "Neha Kapoor", "Wednesday", 13, 18),  # Overlaps with 10-14 on Wednesday
    ("EMP04", "Arjun Nair",  "Thursday",  15, 11),  # Invalid shift: end <= start
)

# Tuple operation: concatenation (+) to combine shift schedules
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

# Pairwise overlap detection using nested loops and tuple slicing/unpacking
conflicts = []
conflicted_employees = []

for i in range(len(valid_shifts)):
    id1, name1, day1, s1, e1 = valid_shifts[i]
    for j in range(i + 1, len(valid_shifts)):
        # Demonstrate tuple slicing + unpacking on remaining fields
        id2, name2 = valid_shifts[j][:2]
        day2, s2, e2 = valid_shifts[j][2:]

        if id1 == id2 and day1 == day2:
            # Two intervals [s1, e1) and [s2, e2) overlap iff s1 < e2 and s2 < e1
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
