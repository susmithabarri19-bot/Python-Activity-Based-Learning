# Case Study 08 (Q42): Student Marks Matrix Analysis
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, nested lists, tuples, and unpacking.

print("=" * 74)
print("STUDENT MARKS MATRIX ANALYSIS")
print("=" * 74)

students = ["Aarav", "Diya", "Kabir", "Meera", "Nikhil", "Priya"]
subjects = ("Math", "Physics", "Python", "Chemistry", "English")
LOW_AVG_THRESHOLD = 65.0

# Nested list: rows = students, columns = subjects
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

# Step 1: Row-wise statistics (per student)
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

# Step 2: Column-wise statistics (per subject)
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
