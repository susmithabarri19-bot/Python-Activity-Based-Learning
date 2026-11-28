# Case Study 02 (Q2): Progressive Electricity Billing

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Build a Python program to calculate monthly household electricity bills using progressive unit consumption slabs, fixed charges, surcharges for high consumption, and rebates for low consumption. Additionally, compare valid monthly bills across consecutive months to detect unusual billing increases.

---

## 2. Objectives
- Implement progressive tariff slab calculations accurately using conditional branching.
- Apply fixed meter charges, high-usage surcharges, and low-usage rebates.
- Validate monthly unit readings to reject invalid negative entries.
- Perform month-over-month comparisons to flag unusual consumption spikes (> 30% increase) and compute summary statistics.

---

## 3. Assumptions
- Tariff slabs:
  - `0 – 100` units: **Rs. 3.00 / unit**
  - `101 – 250` units: **Rs. 5.00 / unit**
  - `251 – 400` units: **Rs. 7.00 / unit**
  - `Above 400` units: **Rs. 9.00 / unit**
- Fixed charge per month: **Rs. 120.00**.
- Surcharge: **15%** of energy charge if consumption exceeds **400 units**.
- Rebate: **Rs. 50.00** flat rebate if consumption is **<= 100 units** (net bill clamped at minimum Rs. 0.00).
- Unusual increase threshold: **> 30.0%** month-over-month rise in net bill.

---

## 4. Algorithm
1. **Start** and define tariff constants and `monthly_readings` list of `(month, units)` tuples.
2. Initialize an empty list `valid_bills`.
3. For each `(month, units)` in `monthly_readings`:
   - If `units < 0`, print an invalid reading notice and continue to the next record.
   - Calculate `energy_charge` progressively across the four slabs using `if-elif-else`.
   - Apply 15% `surcharge` if `units > 400`; apply Rs. 50 `rebate` if `units <= 100`.
   - Compute `net_bill = energy_charge + FIXED_CHARGE + surcharge - rebate` and store `(month, units, net_bill)` in `valid_bills`.
4. Loop through `valid_bills` from index `1` onward, calculate difference and percentage change relative to the previous valid month, and flag spikes exceeding `30.0%`.
5. Compute average bill, peak month, total alerts, and print the final summary.
6. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Load tariff constants & monthly_readings"]
    B --> C{"More monthly records?"}
    C -- Yes --> D["Unpack month & units"]
    D --> E{"units < 0?"}
    E -- Yes --> F["Report invalid reading & skip"] --> C
    E -- No --> G["Compute progressive slab energy_charge"]
    G --> H["Apply surcharge (>400) or rebate (<=100)"]
    H --> I["Compute net_bill & append to valid_bills"] --> C
    C -- No --> J["Compare consecutive months in valid_bills"]
    J --> K{"MoM increase > 30%?"}
    K -- Yes --> L["Flag UNUSUAL INCREASE ALERT"]
    K -- No --> M["Mark Normal"]
    L --> N["Print summary (Average, Peak, Alerts)"]
    M --> N
    N --> O["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET FIXED_CHARGE = 120.0, SURCHARGE_RATE = 0.15, REBATE_AMOUNT = 50.0
    INITIALIZE monthly_readings AS list of (month, units)
    INITIALIZE valid_bills = []

    FOR EACH (month, units) IN monthly_readings DO
        IF units < 0 THEN
            PRINT month, "INVALID READING"
            CONTINUE
        ENDIF

        IF units <= 100 THEN
            energy_charge = units * 3.0
        ELSE IF units <= 250 THEN
            energy_charge = (100 * 3.0) + (units - 100) * 5.0
        ELSE IF units <= 400 THEN
            energy_charge = (100 * 3.0) + (150 * 5.0) + (units - 250) * 7.0
        ELSE
            energy_charge = (100 * 3.0) + (150 * 5.0) + (150 * 7.0) + (units - 400) * 9.0
        ENDIF

        surcharge = energy_charge * 0.15 IF units > 400 ELSE 0.0
        rebate = 50.0 IF units <= 100 ELSE 0.0
        net_bill = energy_charge + FIXED_CHARGE + surcharge - rebate
        APPEND (month, units, net_bill) TO valid_bills
    ENDFOR

    FOR i = 1 TO LENGTH(valid_bills) - 1 DO
        COMPUTE pct_change = ((curr_bill - prev_bill) / prev_bill) * 100
        IF pct_change > 30.0 THEN FLAG alert ELSE MARK Normal
    ENDFOR
    PRINT average bill, peak month, total alerts
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 02 (Q2): Progressive Electricity Billing
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("PROGRESSIVE ELECTRICITY BILLING & MONTHLY ANOMALY ANALYSIS")
print("=" * 74)

FIXED_CHARGE = 120.0
SURCHARGE_THRESHOLD_UNITS = 400
SURCHARGE_RATE = 0.15
REBATE_THRESHOLD_UNITS = 100
REBATE_AMOUNT = 50.0
SPIKE_PERCENT_LIMIT = 30.0

monthly_readings = [
    ("January", 95),
    ("February", 180),
    ("March", 240),
    ("April", 420),
    ("May", 460),
    ("June", 290),
    ("July", 510),
    ("August", -25),
]

valid_bills = []

print(f"\n{'Month':<12}{'Units':<8}{'Energy(Rs)':<13}{'Fixed':<9}{'Surchg':<10}{'Rebate':<9}{'Net Bill'}")
print("-" * 74)

for record in monthly_readings:
    month, units = record

    if units < 0:
        print(f"{month:<12}{units:<8}INVALID READING (Negative consumption ignored)")
        continue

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
```

---

## 8. Test Cases

| TC ID | Scenario | Input | Expected Outcome | Actual Outcome | Status |
| :-: | :--- | :--- | :--- | :--- | :---: |
| TC01 | Slab 1 with rebate | January, `95` units | Energy 285.00, Rebate 50.00, Net 355.00 | Net Rs. 355.00 | Pass |
| TC02 | Slab 2 billing | February, `180` units | Energy 700.00, Net 820.00, +130.99% spike alert | Net Rs. 820.00, Alert raised | Pass |
| TC03 | Slab 4 with 15% surcharge | April, `420` units | Energy 2280.00, Surcharge 342.00, Net 2742.00 | Net Rs. 2742.00 | Pass |
| TC04 | Normal moderate rise | May, `460` units | +15.10% change -> `Normal` | `Normal` | Pass |
| TC05 | Consumption drop | June, `290` units | -54.06% change -> `Normal` | `Normal` | Pass |
| TC06 | Peak month spike | July, `510` units | Net 3673.50, +153.34% spike alert | Peak July, Alert raised | Pass |
| TC07 | Invalid negative reading | August, `-25` units | Ignored with invalid message | `INVALID READING` reported | Pass |

---

## 9. Output Screenshots

![Progressive Electricity Billing Output](./output.png)

---

## 10. Conclusion
The progressive billing system accurately models tiered electricity tariffs, surcharges, rebates, and input validation, while effectively detecting abnormal month-over-month spikes across multi-month records.
