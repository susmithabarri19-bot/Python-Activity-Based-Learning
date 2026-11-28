# Case Study 05 (Q29): Password Policy Validation Engine

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Create a Python validation engine that evaluates sample password strings against security rules covering minimum length, required character categories (uppercase, lowercase, digit, special character), disallowing spaces, limiting consecutive repeated characters, and blocking prohibited substrings, while explaining every failed rule.

---

## 2. Objectives
- Inspect every character of a password string using loops and range/membership checks.
- Enforce multi-category complexity rules alongside repetition and banned-word policies.
- Accumulate and display all failed conditions per password rather than stopping at the first error.
- Produce a clear validation summary across all evaluated passwords.

---

## 3. Assumptions
- Minimum password length is **8 characters**.
- Whitespace (`' '`) is disallowed anywhere in the password.
- At least one uppercase (`A–Z`), one lowercase (`a–z`), one digit (`0–9`), and one special character (`!@#$%^&*()-_=+[]{};:,.<>?/`) must be present.
- **3 or more** consecutive identical characters (`run_len > 2`) are disallowed.
- Prohibited substrings (`"password"`, `"admin"`, `"1234"`, `"qwerty"`, `"welcome"`) are matched case-insensitively.

---

## 4. Algorithm
1. **Start** and define policy constants (`MIN_LENGTH`, `MAX_REPEATED_RUN`, `SPECIAL_CHARS`, `PROHIBITED_SUBSTRINGS`) and `sample_passwords`.
2. For each `(user_id, pwd)` in `sample_passwords`:
   - Initialize `failures = []` and boolean flags `has_upper`, `has_lower`, `has_digit`, `has_special`, `has_space` to `False`.
   - Check `len(pwd) < MIN_LENGTH`.
   - Loop over each character `ch` in `pwd` to update category and space flags.
   - Append descriptive error messages to `failures` for any missing category or present space.
   - Loop from index `1` to `len(pwd) - 1` counting consecutive identical characters; flag if `run_len > 2`.
   - Convert `pwd.lower()` and check each banned word in `PROHIBITED_SUBSTRINGS` using `in`; append matched substrings to `failures`.
   - Print `VALID (STRONG)` if `failures` is empty; else print every failure reason.
3. Display total tested, valid, and invalid counts.
4. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load policy rules & sample_passwords"]
    B --> C{"More passwords?"}
    C -- Yes --> D["Check minimum length >= 8"]
    D --> E["Scan characters for space, upper, lower, digit, special"]
    E --> F["Check consecutive identical run > 2"]
    F --> G["Check case-insensitive prohibited substrings"]
    G --> H{"Any failures recorded?"}
    H -- No --> I["Increment passed_count & print VALID"] --> C
    H -- Yes --> J["Increment failed_count & list all failed rules"] --> C
    C -- No --> K["Print overall validation summary"]
    K --> L["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET MIN_LENGTH = 8, MAX_REPEATED_RUN = 2
    SET PROHIBITED_SUBSTRINGS = ("password", "admin", "1234", "qwerty", "welcome")

    FOR EACH (user_id, pwd) IN sample_passwords DO
        failures = []
        IF LENGTH(pwd) < MIN_LENGTH THEN APPEND length error TO failures

        SCAN each character ch IN pwd to set has_space, has_upper, has_lower, has_digit, has_special
        APPEND error FOR each unmet category OR space

        CHECK consecutive runs of identical characters; IF run_len > 2 THEN APPEND repetition error
        CHECK pwd_lower FOR any word IN PROHIBITED_SUBSTRINGS; IF found THEN APPEND banned error

        IF LENGTH(failures) == 0 THEN
            PRINT user_id, "VALID (STRONG)"
        ELSE
            PRINT user_id, "INVALID" AND ALL items IN failures
        ENDIF
    ENDFOR
    PRINT summary counts
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 05 (Q29): Password Policy Validation Engine
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("PASSWORD POLICY VALIDATION ENGINE")
print("=" * 74)

MIN_LENGTH = 8
MAX_REPEATED_RUN = 2
SPECIAL_CHARS = "!@#$%^&*()-_=+[]{};:,.<>?/"
PROHIBITED_SUBSTRINGS = ("password", "admin", "1234", "qwerty", "welcome")

sample_passwords = [
    ("USR01", "Campus@2026"),
    ("USR02", "weak"),
    ("USR03", "alllowercase1!"),
    ("USR04", "NoSpecialChar9"),
    ("USR05", "Passss@99"),
    ("USR06", "MyAdmin#2026"),
    ("USR07", "NoDigits@Pass"),
    ("USR08", "Has Space@12"),
]

passed_count = 0
failed_count = 0

for record in sample_passwords:
    user_id, pwd = record
    failures = []

    if len(pwd) < MIN_LENGTH:
        failures.append("Length is " + str(len(pwd)) + " (minimum " + str(MIN_LENGTH) + " required)")

    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    has_space = False

    for ch in pwd:
        if ch == " ":
            has_space = True
        elif "A" <= ch <= "Z":
            has_upper = True
        elif "a" <= ch <= "z":
            has_lower = True
        elif "0" <= ch <= "9":
            has_digit = True
        elif ch in SPECIAL_CHARS:
            has_special = True

    if has_space:
        failures.append("Contains whitespace character(s)")
    if not has_upper:
        failures.append("Missing at least one uppercase letter (A-Z)")
    if not has_lower:
        failures.append("Missing at least one lowercase letter (a-z)")
    if not has_digit:
        failures.append("Missing at least one digit (0-9)")
    if not has_special:
        failures.append("Missing at least one special character")

    has_excess_repeat = False
    run_len = 1
    for i in range(1, len(pwd)):
        if pwd[i] == pwd[i - 1]:
            run_len = run_len + 1
            if run_len > MAX_REPEATED_RUN:
                has_excess_repeat = True
        else:
            run_len = 1

    if has_excess_repeat:
        failures.append("Contains 3 or more consecutive identical characters")

    pwd_lower = pwd.lower()
    matched_banned = []
    for word in PROHIBITED_SUBSTRINGS:
        if word in pwd_lower:
            matched_banned.append(word)

    if len(matched_banned) > 0:
        banned_str = ""
        for k in range(len(matched_banned)):
            if k > 0:
                banned_str = banned_str + ", "
            banned_str = banned_str + "'" + matched_banned[k] + "'"
        failures.append("Contains prohibited substring(s): " + banned_str)

    if len(failures) == 0:
        passed_count = passed_count + 1
        print(f"\n[{user_id}] Password: '{pwd}' -> VALID (STRONG)")
    else:
        failed_count = failed_count + 1
        print(f"\n[{user_id}] Password: '{pwd}' -> INVALID ({len(failures)} rule(s) failed)")
        for reason in failures:
            print(f"   - {reason}")

print("\n" + "=" * 74)
print(f"Validation Summary: {len(sample_passwords)} Tested | {passed_count} Valid | {failed_count} Invalid")
print("=" * 74)
```

---

## 8. Test Cases

| TC ID | User | Password Input | Expected Rules Failed | Actual Result | Status |
| :-: | :-: | :--- | :--- | :--- | :---: |
| TC01 | `USR01` | `Campus@2026` | 0 (Valid strong password) | `VALID (STRONG)` | Pass |
| TC02 | `USR02` | `weak` | 4 rules (length, upper, digit, special) | 4 failures listed | Pass |
| TC03 | `USR03` | `alllowercase1!` | 2 rules (missing upper, `lll` repeat) | 2 failures listed | Pass |
| TC04 | `USR04` | `NoSpecialChar9` | 1 rule (missing special char) | 1 failure listed | Pass |
| TC05 | `USR05` | `Passss@99` | 1 rule (consecutive repetition `ssss`) | 1 failure listed | Pass |
| TC06 | `USR06` | `MyAdmin#2026` | 1 rule (prohibited `'admin'`) | 1 failure listed | Pass |
| TC07 | `USR07` | `NoDigits@Pass` | 1 rule (missing digit) | 1 failure listed | Pass |
| TC08 | `USR08` | `Has Space@12` | 1 rule (contains whitespace) | 1 failure listed | Pass |

---

## 9. Output Screenshots

![Password Policy Validation Output](./output.png)

---

## 10. Conclusion
The Password Policy Validation Engine demonstrates comprehensive string traversal, character classification, run-length checking, and multi-rule diagnostic reporting without requiring regex or external libraries.
