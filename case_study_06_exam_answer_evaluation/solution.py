# Case Study 06 (Q31): String-Based Examination Answer Evaluation
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("STRING-BASED EXAMINATION ANSWER EVALUATION")
print("=" * 74)

ANSWER_KEY = "ABCDABCDAB"
MARKS_CORRECT = 4.0
NEGATIVE_PENALTY = 1.0
UNANSWERED_CHAR = "-"
PASS_PERCENTAGE = 40.0
MAX_SCORE = len(ANSWER_KEY) * MARKS_CORRECT

# Student responses as list of tuples: (roll_no, name, answer_string)
student_responses = [
    ("26CS01", "Ananya Rao",   "ABCDABCDAB"),
    ("26CS02", "Bikram Das",   "ABCDAB--AB"),
    ("26CS03", "Chetan Roy",   "ABDDABCCBB"),
    ("26CS04", "Deepa Iyer",   "BBBBBBBBBB"),
    ("26CS05", "Farhan Ali",   "abcdab-dab"),
    ("26CS06", "Geeta Nair",   "ABCDABCD"),     # Invalid length test case
    ("26CS07", "Harsh Jain",   "----------"),
]

evaluated_results = []

print(f"Answer Key : {ANSWER_KEY} ({len(ANSWER_KEY)} Questions)")
print(f"Marking    : +{MARKS_CORRECT:.1f} Correct | -{NEGATIVE_PENALTY:.1f} Incorrect | 0.0 Unanswered ('{UNANSWERED_CHAR}')")
print("\n" + f"{'Roll':<9}{'Name':<14}{'Corr':<6}{'Wrong':<7}{'Blank':<7}{'Score':<9}{'Pct %':<8}{'Status'}")
print("-" * 74)

for record in student_responses:
    roll_no, name, raw_answers = record
    answers = raw_answers.strip().upper()

    if len(answers) != len(ANSWER_KEY):
        print(f"{roll_no:<9}{name:<14}INVALID RESPONSE LENGTH ({len(answers)} vs {len(ANSWER_KEY)})")
        continue

    correct = 0
    incorrect = 0
    unanswered = 0
    invalid_chars = False

    for i in range(len(ANSWER_KEY)):
        ans_ch = answers[i]
        key_ch = ANSWER_KEY[i]

        if ans_ch == UNANSWERED_CHAR:
            unanswered = unanswered + 1
        elif ans_ch not in "ABCD":
            invalid_chars = True
        elif ans_ch == key_ch:
            correct = correct + 1
        else:
            incorrect = incorrect + 1

    if invalid_chars:
        print(f"{roll_no:<9}{name:<14}INVALID CHARACTER IN RESPONSE ('{answers}')")
        continue

    score = (correct * MARKS_CORRECT) - (incorrect * NEGATIVE_PENALTY)
    pct = (score / MAX_SCORE) * 100.0
    status = "PASS" if pct >= PASS_PERCENTAGE else "FAIL"

    evaluated_results.append((score, roll_no, name, pct, status))
    print(f"{roll_no:<9}{name:<14}{correct:<6}{incorrect:<7}{unanswered:<7}{score:<9.1f}{pct:<8.2f}{status}")

# Identify highest and lowest valid scores
if len(evaluated_results) > 0:
    top_score, top_roll, top_name, top_pct, top_st = evaluated_results[0]
    pass_count = 0
    total_score = 0.0

    for res in evaluated_results:
        sc, rl, nm, pc, st = res
        total_score = total_score + sc
        if st == "PASS":
            pass_count = pass_count + 1
        if sc > top_score:
            top_score, top_roll, top_name, top_pct, top_st = res

    avg_score = total_score / len(evaluated_results)
    print("\n" + "=" * 74)
    print(f"Valid Evaluated: {len(evaluated_results)} | Passed: {pass_count} | Class Avg: {avg_score:.2f}/{MAX_SCORE:.1f}")
    print(f"Top Scorer     : {top_name} ({top_roll}) with {top_score:.1f} marks ({top_pct:.2f}%)")
    print("=" * 74)
