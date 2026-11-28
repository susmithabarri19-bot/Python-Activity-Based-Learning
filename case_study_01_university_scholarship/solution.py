# Case Study 01 (Q1): University Scholarship Allocation
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, nested lists, tuples, and unpacking.

print("=" * 72)
print("UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM")
print("=" * 72)

# Policy Rules
MIN_SUBJECT_MARK = 50
MIN_AGGREGATE_PCT = 75.0
MIN_ATTENDANCE_PCT = 80.0
MAX_FAMILY_INCOME = 500000

# Applicant records as a list of tuples:
# (student_id, name, subject_marks_tuple, attendance_pct, family_income)
applicants = [
    ("STU101", "Aarav Sharma", (88, 92, 85, 90, 85), 92.0, 320000),
    ("STU102", "Bhavna Patel", (90, 88, 86, 88, 88), 95.0, 410000),
    ("STU103", "Chirag Verma", (95, 94, 42, 91, 90), 89.0, 250000),
    ("STU104", "Divya Nair", (88, 92, 85, 90, 85), 92.0, 280000),
    ("STU105", "Eshan Gupta", (80, 78, 82, 76, 79), 74.5, 300000),
    ("STU106", "Farah Khan", (84, 86, 80, 82, 88), 88.0, 620000),
    ("STU107", "Gaurav Joshi", (72, 74, 70, 75, 71), 85.0, 200000),
    ("STU108", "Hina Mehta", (91, 89, 93, 92, 90), 96.0, 450000),
]

eligible_list = []
rejected_list = []

# Step 1: Evaluate each applicant against all eligibility criteria
for applicant in applicants:
    stu_id, name, marks, attendance, income = applicant

    total_marks = 0
    subject_failed = False
    for m in marks:
        total_marks = total_marks + m
        if m < MIN_SUBJECT_MARK:
            subject_failed = True

    aggregate_pct = total_marks / len(marks)

    reasons = []
    if subject_failed:
        reasons.append("Subject mark below " + str(MIN_SUBJECT_MARK))
    if aggregate_pct < MIN_AGGREGATE_PCT:
        reasons.append("Aggregate below " + str(MIN_AGGREGATE_PCT) + "%")
    if attendance < MIN_ATTENDANCE_PCT:
        reasons.append("Attendance below " + str(MIN_ATTENDANCE_PCT) + "%")
    if income > MAX_FAMILY_INCOME:
        reasons.append("Income exceeds Rs." + str(MAX_FAMILY_INCOME))

    if len(reasons) == 0:
        # Store as tuple for ranking:
        # (aggregate_pct, attendance, income, stu_id, name, total_marks)
        eligible_list.append((aggregate_pct, attendance, income, stu_id, name, total_marks))
    else:
        rejected_list.append((stu_id, name, aggregate_pct, attendance, income, reasons))

# Step 2: Rank eligible applicants using Bubble Sort with tie-breaking rules:
# 1. Higher aggregate_pct
# 2. Higher attendance
# 3. Lower family income
# 4. Alphabetical student_id
n = len(eligible_list)
for i in range(n):
    for j in range(0, n - i - 1):
        agg1, att1, inc1, id1, name1, tot1 = eligible_list[j]
        agg2, att2, inc2, id2, name2, tot2 = eligible_list[j + 1]

        should_swap = False
        if agg1 < agg2:
            should_swap = True
        elif agg1 == agg2:
            if att1 < att2:
                should_swap = True
            elif att1 == att2:
                if inc1 > inc2:
                    should_swap = True
                elif inc1 == inc2 and id1 > id2:
                    should_swap = True

        if should_swap:
            temp = eligible_list[j]
            eligible_list[j] = eligible_list[j + 1]
            eligible_list[j + 1] = temp

# Step 3: Display Ranked Eligible Candidates
print("\n[ELIGIBLE & RANKED APPLICANTS]")
print(f"{'Rank':<6}{'ID':<9}{'Name':<16}{'Total':<8}{'Agg %':<9}{'Att %':<9}{'Income (Rs.)'}")
print("-" * 72)

rank = 1
for entry in eligible_list:
    agg, att, inc, stu_id, name, tot = entry
    print(f"{rank:<6}{stu_id:<9}{name:<16}{tot:<8}{agg:<9.2f}{att:<9.1f}{inc}")
    rank = rank + 1

# Step 4: Display Rejected Candidates with Reasons
print("\n[INELIGIBLE APPLICANTS]")
print("-" * 72)
for entry in rejected_list:
    stu_id, name, agg, att, inc, reasons = entry
    reason_text = ""
    for k in range(len(reasons)):
        if k > 0:
            reason_text = reason_text + "; "
        reason_text = reason_text + reasons[k]
    print(f"{stu_id} | {name:<14} | Agg: {agg:.2f}% | Att: {att:.1f}% | Inc: {inc}")
    print(f"   -> Reason(s): {reason_text}")

print("\n" + "=" * 72)
print(f"Summary: {len(applicants)} Total | {len(eligible_list)} Eligible | {len(rejected_list)} Ineligible")
print("=" * 72)
