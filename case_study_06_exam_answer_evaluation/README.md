# Case Study 06 (Q31): String-Based Examination Answer Evaluation

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Build a Python evaluation engine that compares student MCQ answer strings against a master answer key, counts correct, incorrect, and unanswered (`-`) responses, applies negative marking, validates string length and allowed option characters, and outputs student-wise results along with class performance statistics.

---

## 2. Objectives
- Compare student response strings character-by-character against the master `ANSWER_KEY`.
- Normalize input whitespace and letter case before scoring.
- Enforce negative marking (`+4` for correct, `-1` for wrong, `0` for blank) and determine Pass/Fail status.
- Reject malformed response lengths or invalid option letters and identify the class top scorer.

---

## 3. Assumptions
- Master key is 10 questions long (`"ABCDABCDAB"`), with valid option letters `A`, `B`, `C`, `D`, and `'-'` representing unanswered.
- Scoring scheme: **+4.0** per correct answer, **-1.0** per incorrect answer, **0.0** for unanswered.
- Maximum score is **40.0**; passing threshold is **40.0%**.
- Student responses are stored as `(roll_no, name, answer_string)` tuples.

---

## 4. Algorithm
1. **Start** and define `ANSWER_KEY`, `MARKS_CORRECT = 4.0`, `NEGATIVE_PENALTY = 1.0`, `PASS_PERCENTAGE = 40.0`, and `student_responses`.
2. Initialize `evaluated_results = []`.
3. For each `(roll_no, name, raw_answers)` in `student_responses`:
   - Normalize `answers = raw_answers.strip().upper()`.
   - If `len(answers) != len(ANSWER_KEY)`, print an invalid length message and continue.
   - Initialize `correct = 0`, `incorrect = 0`, `unanswered = 0`, `invalid_chars = False`.
   - Loop `i` from `0` to `len(ANSWER_KEY) - 1`:
     - If `answers[i] == '-'`, increment `unanswered`.
     - Else if `answers[i] not in "ABCD"`, set `invalid_chars = True`.
     - Else if `answers[i] == ANSWER_KEY[i]`, increment `correct`.
     - Else increment `incorrect`.
   - If `invalid_chars`, report invalid character error and continue.
   - Compute `score`, `pct`, and `status` (`"PASS"` if `pct >= 40.0` else `"FAIL"`), print row, and append result tuple to `evaluated_results`.
4. Loop over `evaluated_results` to find pass count, class average, and top scorer, then print summary.
5. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load ANSWER_KEY & student_responses"]
    B --> C{"More students?"}
    C -- Yes --> D["Unpack tuple & normalize answer string"]
    D --> E{"Length matches key?"}
    E -- No --> F["Report invalid length"] --> C
    E -- Yes --> G["Scan each character against key"]
    G --> H{"All chars valid A-D or -?"}
    H -- No --> I["Report invalid character"] --> C
    H -- Yes --> J["Compute score with negative marking & Pass/Fail"]
    J --> K["Print row & store in evaluated_results"] --> C
    C -- No --> L["Compute class average, pass count & top scorer"]
    L --> M["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET ANSWER_KEY = "ABCDABCDAB", MARKS_CORRECT = 4.0, NEGATIVE_PENALTY = 1.0
    INITIALIZE evaluated_results = []

    FOR EACH (roll_no, name, raw_answers) IN student_responses DO
        answers = UPPER(STRIP(raw_answers))
        IF LENGTH(answers) != LENGTH(ANSWER_KEY) THEN
            PRINT roll_no, "INVALID RESPONSE LENGTH"
            CONTINUE
        ENDIF

        SET correct = 0, incorrect = 0, unanswered = 0, invalid_chars = FALSE
        FOR i = 0 TO LENGTH(ANSWER_KEY) - 1 DO
            IF answers[i] == '-' THEN unanswered = unanswered + 1
            ELSE IF answers[i] NOT IN "ABCD" THEN invalid_chars = TRUE
            ELSE IF answers[i] == ANSWER_KEY[i] THEN correct = correct + 1
            ELSE incorrect = incorrect + 1
            ENDIF
        ENDFOR

        IF invalid_chars THEN CONTINUE ENDIF
        score = (correct * 4.0) - (incorrect * 1.0)
        pct = (score / (LENGTH(ANSWER_KEY) * 4.0)) * 100.0
        status = "PASS" IF pct >= 40.0 ELSE "FAIL"
        APPEND (score, roll_no, name, pct, status) TO evaluated_results
    ENDFOR
    COMPUTE class average, pass count, top scorer AND PRINT summary
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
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

student_responses = [
    ("26CS01", "Ananya Rao",   "ABCDABCDAB"),
    ("26CS02", "Bikram Das",   "ABCDAB--AB"),
    ("26CS03", "Chetan Roy",   "ABDDABCCBB"),
    ("26CS04", "Deepa Iyer",   "BBBBBBBBBB"),
    ("26CS05", "Farhan Ali",   "abcdab-dab"),
    ("26CS06", "Geeta Nair",   "ABCDABCD"),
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
```

---

## 8. Test Cases

| TC ID | Roll No | Answer String | Expected Outcome | Actual Outcome | Status |
| :-: | :-: | :--- | :--- | :--- | :---: |
| TC01 | `26CS01` | `ABCDABCDAB` | 10C / 0W / 0B -> 40.0 (100.00%, PASS) | 40.0, PASS (Top Scorer) | Pass |
| TC02 | `26CS02` | `ABCDAB--AB` | 8C / 0W / 2B -> 32.0 (80.00%, PASS) | 32.0, PASS | Pass |
| TC03 | `26CS03` | `ABDDABCCBB` | 7C / 3W / 0B -> 25.0 (62.50%, PASS) | 25.0, PASS | Pass |
| TC04 | `26CS04` | `BBBBBBBBBB` | 3C / 7W / 0B -> 5.0 (12.50%, FAIL) | 5.0, FAIL | Pass |
| TC05 | `26CS05` | `abcdab-dab` | Lowercase normalized -> 9C / 0W / 1B -> 36.0 (PASS) | 36.0, PASS | Pass |
| TC06 | `26CS06` | `ABCDABCD` | Invalid length (8 vs 10) | `INVALID RESPONSE LENGTH` | Pass |
| TC07 | `26CS07` | `----------` | 0C / 0W / 10B -> 0.0 (0.00%, FAIL) | 0.0, FAIL | Pass |

---

## 9. Output Screenshots

![String-Based Examination Answer Evaluation Output](./output.png)

---

## 10. Conclusion
The string-based answer evaluator reliably compares responses, handles case normalization and blank entries, enforces negative marking, and catches malformed response sheets accurately.
