# Case Study 02 (Q2): Progressive Electricity Billing
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("PROGRESSIVE ELECTRICITY BILLING & MONTHLY ANOMALY ANALYSIS")
print("=" * 74)

# Billing tariff parameters
FIXED_CHARGE = 120.0
SURCHARGE_THRESHOLD_UNITS = 400
SURCHARGE_RATE = 0.15       # 15% surcharge above 400 units
REBATE_THRESHOLD_UNITS = 100
REBATE_AMOUNT = 50.0        # Rs. 50 rebate for <= 100 units
SPIKE_PERCENT_LIMIT = 30.0  # Unusual increase threshold (> 30% MoM)

# Monthly consumption records as list of tuples: (month_name, units_consumed)
monthly_readings = [
    ("January", 95),
    ("February", 180),
    ("March", 240),
    ("April", 420),
    ("May", 460),
    ("June", 290),
    ("July", 510),
    ("August", -25),   # Invalid reading test case
]

valid_bills = []

print(f"\n{'Month':<12}{'Units':<8}{'Energy(Rs)':<13}{'Fixed':<9}{'Surchg':<10}{'Rebate':<9}{'Net Bill'}")
print("-" * 74)

for record in monthly_readings:
    month, units = record

    if units < 0:
        print(f"{month:<12}{units:<8}INVALID READING (Negative consumption ignored)")
        continue

    # Progressive slab calculation:
    # 0 - 100 units   : Rs. 3.00 / unit
    # 101 - 250 units : Rs. 5.00 / unit
    # 251 - 400 units : Rs. 7.00 / unit
    # Above 400 units : Rs. 9.00 / unit
    energy_charge = 0.0
    if units <= 100:
        energy_charge = units * 3.0
    elif units <= 250:
        energy_charge = (100 * 3.0) + ((units - 100) * 5.0)
    elif units <= 400:
        energy_charge = (100 * 3.0) + (150 * 5.0) + ((units - 250) * 7.0)
    else:
        energy_charge = (100 * 3.0) + (150 * 5.0) + (150 * 7.0) + ((units - 400) * 9.0)

    surcharge = 0.0
    if units > SURCHARGE_THRESHOLD_UNITS:
        surcharge = energy_charge * SURCHARGE_RATE

    rebate = 0.0
    if units <= REBATE_THRESHOLD_UNITS:
        rebate = REBATE_AMOUNT

    net_bill = energy_charge + FIXED_CHARGE + surcharge - rebate
    if net_bill < 0:
        net_bill = 0.0

    valid_bills.append((month, units, net_bill))
    print(f"{month:<12}{units:<8}{energy_charge:<13.2f}{FIXED_CHARGE:<9.2f}{surcharge:<10.2f}{rebate:<9.2f}{net_bill:.2f}")

# Compare bills across months and detect unusual increases
print("\n[MONTH-OVER-MONTH COMPARISON & SPIKE ALERTS]")
print("-" * 74)

total_bill = 0.0
highest_bill = -1.0
highest_month = ""
spike_count = 0

for i in range(len(valid_bills)):
    m_curr, u_curr, b_curr = valid_bills[i]
    total_bill = total_bill + b_curr

    if b_curr > highest_bill:
        highest_bill = b_curr
        highest_month = m_curr

    if i > 0:
        m_prev, u_prev, b_prev = valid_bills[i - 1]
        diff = b_curr - b_prev
        pct_change = (diff / b_prev) * 100.0
        status = "Normal"
        if pct_change > SPIKE_PERCENT_LIMIT:
            status = "UNUSUAL INCREASE ALERT!"
            spike_count = spike_count + 1
        print(f"{m_prev} -> {m_curr:<10}: Change = {diff:+8.2f} ({pct_change:+6.2f}%) | {status}")

avg_bill = total_bill / len(valid_bills)
print("\n" + "=" * 74)
print(f"Valid Months: {len(valid_bills)} | Average Bill: Rs. {avg_bill:.2f} | Peak: {highest_month} (Rs. {highest_bill:.2f}) | Alerts: {spike_count}")
print("=" * 74)
