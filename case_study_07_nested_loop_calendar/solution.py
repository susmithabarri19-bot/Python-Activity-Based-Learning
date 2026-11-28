# Case Study 07 (Q37): Nested Loop Calendar Generator
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, pattern generation, lists, and tuples.

print("=" * 68)
print("NESTED LOOP MONTHLY CALENDAR GENERATOR")
print("=" * 68)

WEEKDAYS = ("Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat")
VALID_MONTH_LENGTHS = (28, 29, 30, 31)

# Test inputs: (month_title, start_weekday_index_0_to_6, num_days)
# 0 = Sun, 1 = Mon, 2 = Tue, 3 = Wed, 4 = Thu, 5 = Fri, 6 = Sat
calendar_requests = [
    ("October 2026", 4, 31),       # Starts Thursday, 31 days
    ("February 2026", 0, 28),      # Starts Sunday, 28 days
    ("February 2024 (Leap)", 4, 29),
    ("Invalid Days Test", 2, 32),  # Invalid month length
    ("Invalid Weekday Test", 7, 30),
]

for req in calendar_requests:
    title, start_day, num_days = req
    print(f"\n--- {title} ---")

    if start_day < 0 or start_day > 6:
        print(f"ERROR: Starting weekday index '{start_day}' is invalid (must be 0 to 6).")
        continue

    if num_days not in VALID_MONTH_LENGTHS:
        print(f"ERROR: Month length '{num_days}' is invalid (allowed: 28, 29, 30, 31).")
        continue

    # Print weekday header
    header = ""
    for d in WEEKDAYS:
        header = header + f"{d:>4}"
    print(header)
    print("-" * 28)

    # Nested-loop week alignment and day printing
    day_counter = 1
    current_col = 0

    while day_counter <= num_days:
        row_line = ""
        for col in range(7):
            if current_col < start_day:
                row_line = row_line + "    "
                current_col = current_col + 1
            elif day_counter <= num_days:
                row_line = row_line + f"{day_counter:>4}"
                day_counter = day_counter + 1
                current_col = current_col + 1
            else:
                row_line = row_line + "    "
        print(row_line)

print("\n" + "=" * 68)
print("Calendar generation complete.")
print("=" * 68)
