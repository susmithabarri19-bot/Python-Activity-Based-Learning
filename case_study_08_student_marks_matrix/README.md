# Case Study 08 (Q42): Student Marks Matrix Analysis

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Analyze a two-dimensional matrix (nested list) of student marks across multiple subjects. Compute row-wise statistics (total marks, average percentage, and grade per student), column-wise statistics (total, average, highest, and lowest score per subject), identify top-performing students, and flag subjects with low average performance.

---

## 2. Objectives
- Store and traverse multi-student, multi-subject scores using nested lists.
- Compute row-wise aggregations and assign letter grades via conditional thresholds.
- Compute column-wise aggregations (sum, average, maximum, minimum) across students.
- Detect top-performing student(s) (supporting ties) and flag subjects falling below the `65.0%` benchmark.

---

## 3. Assumptions
- `marks_matrix` has `6` rows (students) and `5` columns (subjects), with marks out of `100`.
- Grade scale: `A+` (>= 90), `A` (>= 80), `B` (>= 70), `C` (>= 60), `D` (< 60).
- Low subject average threshold is **< 65.0%**.

---

## 4. Algorithm
1. **Start** and initialize `students`, `subjects`, `LOW_AVG_THRESHOLD = 65.0`, and `marks_matrix`.
2. **Row-wise pass**:
   - Initialize `top_student_avg = -1.0` and `top_students = []`.
   - For each student row `r`:
     - Sum marks across all columns `c` to get `row_total` and `row_avg`.
     - Determine letter `grade` using `if-elif-else`.
     - Update `top_students` if `row_avg >= top_student_avg`.
3. **Column-wise pass**:
   - Initialize `low_avg_subjects = []`.
   - For each subject column `c`:
     - Initialize `col_total = 0`, `col_high = marks_matrix[0][c]`, `col_low = marks_matrix[0][c]`.
     - Loop over all rows `r` updating `col_total`, `col_high`, and `col_low`.
     - Compute `col_avg = col_total / num_students`; if `col_avg < LOW_AVG_THRESHOLD`, mark as low average and record in `low_avg_subjects`.
4. Print highlights for top performer(s) and low-average subjects.
5. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Initialize students, subjects & marks_matrix"]
    B --> C["Row-wise nested loop: compute student total, avg & grade"]
    C --> D["Track top_student_avg & top_students list"]
    D --> E["Column-wise nested loop: compute subject total, avg, high, low"]
    E --> F{"col_avg < 65.0?"}
    F -- Yes --> G["Flag LOW AVERAGE & append to low_avg_subjects"]
    F -- No --> H["Mark Satisfactory"]
    G --> I["Print highlights (Top Performers & Low Avg Subjects)"]
    H --> I
    I --> J["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    INITIALIZE students, subjects, marks_matrix, LOW_AVG_THRESHOLD = 65.0
    SET top_student_avg = -1.0, top_students = []

    FOR r = 0 TO num_students - 1 DO
        row_total = 0
        FOR c = 0 TO num_subjects - 1 DO
            row_total = row_total + marks_matrix[r][c]
        ENDFOR
        row_avg = row_total / num_subjects
        ASSIGN grade FROM row_avg
        UPDATE top_students IF row_avg >= top_student_avg
        PRINT student row statistics
    ENDFOR

    INITIALIZE low_avg_subjects = []
    FOR c = 0 TO num_subjects - 1 DO
        SET col_total = 0, col_high = marks_matrix[0][c], col_low = marks_matrix[0][c]
        FOR r = 0 TO num_students - 1 DO
            val = marks_matrix[r][c]
            col_total = col_total + val
            IF val > col_high THEN col_high = val
            IF val < col_low THEN col_low = val
        ENDFOR
        col_avg = col_total / num_students
        IF col_avg < LOW_AVG_THRESHOLD THEN APPEND (subjects[c], col_avg) TO low_avg_subjects
        PRINT subject column statistics
    ENDFOR
    PRINT highlights
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 08 (Q42): Student Marks Matrix Analysis
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, nested lists, tuples, and unpacking.

print("=" * 74)
print("STUDENT MARKS MATRIX ANALYSIS")
print("=" * 74)

students = ["Aarav", "Diya", "Kabir", "Meera", "Nikhil", "Priya"]
subjects = ("Math", "Physics", "Python", "Chemistry", "English")
LOW_AVG_THRESHOLD = 65.0

marks_matrix = [
    [92, 85, 95, 78, 88],
    [76, 58, 82, 54, 79],
    [88, 62, 91, 60, 84],
    [95, 74, 96, 68, 90],
    [64, 52, 70, 49, 72],
    [85, 61, 89, 58, 86],
]

num_students = len(marks_matrix)
num_subjects = len(subjects)

print("\n[ROW-WISE STUDENT PERFORMANCE]")
header = f"{'Student':<10}"
for sub in subjects:
    header = header + f"{sub:<10}"
header = header + f"{'Total':<8}{'Avg %':<8}{'Grade'}"
print(header)
print("-" * 74)

top_student_avg = -1.0
top_students = []

for r in range(num_students):
    row = marks_matrix[r]
    row_total = 0
    line = f"{students[r]:<10}"

    for c in range(num_subjects):
        mark = row[c]
        row_total = row_total + mark
        line = line + f"{mark:<10}"

    row_avg = row_total / num_subjects
    if row_avg >= 90:
        grade = "A+"
    elif row_avg >= 80:
        grade = "A"
    elif row_avg >= 70:
        grade = "B"
    elif row_avg >= 60:
        grade = "C"
    else:
        grade = "D"

    line = line + f"{row_total:<8}{row_avg:<8.2f}{grade}"
    print(line)

    if row_avg > top_student_avg:
        top_student_avg = row_avg
        top_students = [(students[r], row_total, row_avg)]
    elif row_avg == top_student_avg:
        top_students.append((students[r], row_total, row_avg))

print("\n[COLUMN-WISE SUBJECT ANALYSIS]")
print(f"{'Subject':<12}{'Total':<9}{'Average':<10}{'Highest':<10}{'Lowest':<9}{'Performance'}")
print("-" * 74)

low_avg_subjects = []

for c in range(num_subjects):
    col_total = 0
    col_high = marks_matrix[0][c]
    col_low = marks_matrix[0][c]

    for r in range(num_students):
        val = marks_matrix[r][c]
        col_total = col_total + val
        if val > col_high:
            col_high = val
        if val < col_low:
            col_low = val

    col_avg = col_total / num_students
    perf_note = "Satisfactory"
    if col_avg < LOW_AVG_THRESHOLD:
        perf_note = "LOW AVERAGE (Needs Review)"
        low_avg_subjects.append((subjects[c], col_avg))

    print(f"{subjects[c]:<12}{col_total:<9}{col_avg:<10.2f}{col_high:<10}{col_low:<9}{perf_note}")

print("\n[HIGHLIGHTS]")
print("-" * 74)
for st_name, st_tot, st_avg in top_students:
    print(f"Top Performer         : {st_name} (Total: {st_tot}, Average: {st_avg:.2f}%)")

if len(low_avg_subjects) > 0:
    print("Low Average Subjects  :")
    for sub_name, sub_avg in low_avg_subjects:
        print(f"   - {sub_name}: {sub_avg:.2f}% (below {LOW_AVG_THRESHOLD:.1f}%)")
else:
    print("Low Average Subjects  : None")
print("=" * 74)
```

---

## 8. Test Cases

| TC ID | Dimension Tested | Target | Expected Outcome | Actual Outcome | Status |
| :-: | :--- | :--- | :--- | :--- | :---: |
| TC01 | Row aggregation (Top) | `Aarav` `[92,85,95,78,88]` | Total 438, Avg 87.60%, Grade A | 438, 87.60%, Grade A | Pass |
| TC02 | Row aggregation (Low) | `Nikhil` `[64,52,70,49,72]` | Total 307, Avg 61.40%, Grade C | 307, 61.40%, Grade C | Pass |
| TC03 | Column stats (Strong) | `Python` column | Total 523, Avg 87.17, High 96, Low 70 | Satisfactory (87.17%) | Pass |
| TC04 | Column stats (Borderline) | `Physics` column | Avg 65.33 (>= 65.0) -> Satisfactory | Satisfactory (65.33%) | Pass |
| TC05 | Low-average detection | `Chemistry` column | Avg 61.17 (< 65.0) -> Flagged | `LOW AVERAGE (Needs Review)` | Pass |
| TC06 | Top performer highlight | Entire cohort | `Aarav` (438, 87.60%) | `Aarav` selected | Pass |

---

## 9. Output Screenshots

![Student Marks Matrix Analysis Output](./output.png)

---

## 10. Conclusion
Using nested lists and nested loops, the Student Marks Matrix Analyzer computes comprehensive row-wise and column-wise academic metrics and clearly highlights both top achievers and subjects requiring academic attention.
