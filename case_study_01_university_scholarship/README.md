# Case Study 01 (Q1): University Scholarship Allocation

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Design a Python system that evaluates university scholarship applicants using aggregate marks, subject-wise minimum scores, attendance percentage, and annual family income criteria. The program must separate eligible and ineligible candidates, report exact disqualification reasons, rank eligible students, and resolve ties using predefined deterministic rules.

---

## 2. Objectives
- Validate each applicant's subject-wise marks, aggregate percentage, attendance, and family income against institutional scholarship policies.
- Record clear, human-readable rejection reasons when an applicant fails one or more conditions.
- Rank all eligible applicants in descending order of merit using nested loops (Bubble Sort) and multi-level tie-breaking rules.
- Present a clean summary separating ranked eligible scholars from ineligible applicants.

---

## 3. Assumptions
- Minimum required mark per subject is **50** out of 100.
- Minimum required aggregate percentage is **75.0%**.
- Minimum required attendance is **80.0%**.
- Maximum allowed annual family income is **Rs. 500,000**.
- Tie-breaking order for equal merit:
  1. Higher aggregate percentage
  2. Higher attendance percentage
  3. Lower family income
  4. Alphabetically smaller Student ID
- Input records are stored as tuples `(student_id, name, marks_tuple, attendance_pct, family_income)`.

---

## 4. Algorithm
1. **Start** and initialize policy threshold constants and the `applicants` list of tuples.
2. Initialize empty lists `eligible_list` and `rejected_list`.
3. For each `applicant` in `applicants`:
   - Unpack `stu_id, name, marks, attendance, income`.
   - Loop through `marks` to compute `total_marks` and check if any mark `< 50`.
   - Compute `aggregate_pct = total_marks / len(marks)`.
   - Initialize an empty `reasons` list and append a message for every violated threshold.
   - If `reasons` is empty, append `(aggregate_pct, attendance, income, stu_id, name, total_marks)` to `eligible_list`; otherwise append the rejection details to `rejected_list`.
4. Sort `eligible_list` using nested loops (Bubble Sort) comparing `aggregate_pct` (desc), `attendance` (desc), `income` (asc), and `stu_id` (asc).
5. Display the ranked `eligible_list` table, the `rejected_list` with reasons, and total summary counts.
6. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Initialize thresholds & applicants list"]
    B --> C{"More applicants?"}
    C -- Yes --> D["Unpack tuple & compute total, aggregate, subject check"]
    D --> E{"All policy rules satisfied?"}
    E -- Yes --> F["Append to eligible_list"]
    E -- No --> G["Collect failure reasons & append to rejected_list"]
    F --> C
    G --> C
    C -- No --> H["Sort eligible_list with tie-breaking rules"]
    H --> I["Print ranked eligible table & rejected report"]
    I --> J["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET MIN_SUBJECT_MARK = 50
    SET MIN_AGGREGATE_PCT = 75.0
    SET MIN_ATTENDANCE_PCT = 80.0
    SET MAX_FAMILY_INCOME = 500000

    INITIALIZE applicants AS list of applicant tuples
    INITIALIZE eligible_list = []
    INITIALIZE rejected_list = []

    FOR EACH applicant IN applicants DO
        UNPACK stu_id, name, marks, attendance, income FROM applicant
        SET total_marks = 0, subject_failed = FALSE
        FOR EACH m IN marks DO
            total_marks = total_marks + m
            IF m < MIN_SUBJECT_MARK THEN
                subject_failed = TRUE
            ENDIF
        ENDFOR
        aggregate_pct = total_marks / LENGTH(marks)

        SET reasons = []
        IF subject_failed THEN APPEND "Subject mark below 50" TO reasons
        IF aggregate_pct < MIN_AGGREGATE_PCT THEN APPEND "Aggregate below 75.0%" TO reasons
        IF attendance < MIN_ATTENDANCE_PCT THEN APPEND "Attendance below 80.0%" TO reasons
        IF income > MAX_FAMILY_INCOME THEN APPEND "Income exceeds Rs.500000" TO reasons

        IF LENGTH(reasons) == 0 THEN
            APPEND (aggregate_pct, attendance, income, stu_id, name, total_marks) TO eligible_list
        ELSE
            APPEND (stu_id, name, aggregate_pct, attendance, income, reasons) TO rejected_list
        ENDIF
    ENDFOR

    SORT eligible_list BY aggregate_pct DESC, attendance DESC, income ASC, stu_id ASC
    DISPLAY ranked eligible_list, rejected_list, AND summary counts
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 01 (Q1): University Scholarship Allocation
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, nested lists, tuples, and unpacking.

print("=" * 72)
print("UNIVERSITY SCHOLARSHIP ALLOCATION SYSTEM")
print("=" * 72)

MIN_SUBJECT_MARK = 50
MIN_AGGREGATE_PCT = 75.0
MIN_ATTENDANCE_PCT = 80.0
MAX_FAMILY_INCOME = 500000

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
        eligible_list.append((aggregate_pct, attendance, income, stu_id, name, total_marks))
    else:
        rejected_list.append((stu_id, name, aggregate_pct, attendance, income, reasons))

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

print("\n[ELIGIBLE & RANKED APPLICANTS]")
print(f"{'Rank':<6}{'ID':<9}{'Name':<16}{'Total':<8}{'Agg %':<9}{'Att %':<9}{'Income (Rs.)'}")
print("-" * 72)

rank = 1
for entry in eligible_list:
    agg, att, inc, stu_id, name, tot = entry
    print(f"{rank:<6}{stu_id:<9}{name:<16}{tot:<8}{agg:<9.2f}{att:<9.1f}{inc}")
    rank = rank + 1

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
```

---

## 8. Test Cases

| TC ID | Applicant / Scenario | Input Summary | Expected Outcome | Actual Outcome | Status |
| :-: | :--- | :--- | :--- | :--- | :---: |
| TC01 | Clear top merit (`STU108`) | Agg 91.0%, Att 96.0%, Inc 450000 | Eligible, Rank 1 | Eligible, Rank 1 | Pass |
| TC02 | Tie-break by attendance (`STU102` vs `STU101`/`STU104`) | Same Agg 88.0%, Att 95.0% vs 92.0% | `STU102` ranked ahead (Rank 2) | `STU102` Rank 2 | Pass |
| TC03 | Tie-break by lower income (`STU104` vs `STU101`) | Same Agg 88.0% & Att 92.0%, Inc 280000 vs 320000 | `STU104` Rank 3, `STU101` Rank 4 | `STU104` Rank 3, `STU101` Rank 4 | Pass |
| TC04 | Subject minimum failure (`STU103`) | One mark = 42 (< 50), Agg 82.4% | Ineligible: Subject mark below 50 | Ineligible with exact reason | Pass |
| TC05 | Attendance failure (`STU105`) | Att = 74.5% (< 80.0%) | Ineligible: Attendance below 80.0% | Ineligible with exact reason | Pass |
| TC06 | Income ceiling failure (`STU106`) | Income = 620000 (> 500000) | Ineligible: Income exceeds Rs.500000 | Ineligible with exact reason | Pass |
| TC07 | Aggregate below threshold (`STU107`) | Agg = 72.4% (< 75.0%) | Ineligible: Aggregate below 75.0% | Ineligible with exact reason | Pass |

---

## 9. Output Screenshots

![University Scholarship Allocation Output](./output.png)

---

## 10. Conclusion
The University Scholarship Allocation system successfully filters applicants against multi-parameter academic and financial rules, explains every unmet criterion transparently, and produces deterministic merit rankings with multi-level tie-breaking using only syllabus-compliant Python constructs.
