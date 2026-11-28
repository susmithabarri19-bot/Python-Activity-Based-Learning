# Case Study 05 (Q29): Password Policy Validation Engine
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("PASSWORD POLICY VALIDATION ENGINE")
print("=" * 74)

MIN_LENGTH = 8
MAX_REPEATED_RUN = 2  # 3 or more consecutive identical chars is disallowed
SPECIAL_CHARS = "!@#$%^&*()-_=+[]{};:,.<>?/"
PROHIBITED_SUBSTRINGS = ("password", "admin", "1234", "qwerty", "welcome")

# Sample passwords to evaluate: (user_id, password_string)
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

    # 1. Minimum length check
    if len(pwd) < MIN_LENGTH:
        failures.append("Length is " + str(len(pwd)) + " (minimum " + str(MIN_LENGTH) + " required)")

    # 2. Character category & whitespace checks via loop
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

    # 3. Consecutive repetition check (3+ identical characters in a row)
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

    # 4. Prohibited substring check (case-insensitive)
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

    # Report evaluation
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
