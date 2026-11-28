# Case Study 03 (Q13): ATM Transaction Sequence Simulation

[← Back to Repository Index](../README.md)

---

## 1. Problem Statement
Simulate an ATM banking session that processes a sequence of deposits and withdrawals, maintains an accurate running balance, enforces per-transaction and daily withdrawal limits along with a minimum balance requirement, rejects invalid transactions with descriptive remarks, and produces a complete transaction summary.

---

## 2. Objectives
- Process sequential transaction tuples containing ID, type, and amount.
- Enforce banking constraints: positive amount validation, supported transaction types, single withdrawal cap, daily withdrawal cap, and minimum balance maintenance.
- Maintain running totals of successful deposits, withdrawals, rejected transactions, and remaining daily withdrawal allowance.
- Print a formatted ledger and closing summary report.

---

## 3. Assumptions
- Opening account balance is **Rs. 15,000.00**.
- Minimum required account balance is **Rs. 1,000.00**.
- Maximum single withdrawal is **Rs. 10,000.00**.
- Maximum cumulative daily withdrawal is **Rs. 20,000.00**.
- Only `DEPOSIT` and `WITHDRAW` operations (case-insensitive) are supported by this ATM simulation.

---

## 4. Algorithm
1. **Start** and initialize account parameters (`balance`, `MIN_BALANCE`, `MAX_SINGLE_WITHDRAWAL`, `MAX_DAILY_WITHDRAWAL`, `daily_withdrawn = 0.0`) and `transactions` list.
2. Initialize counters (`accepted_count`, `rejected_count`, `total_deposited`, `total_withdrawn`) and `audit_log`.
3. For each transaction tuple `(txn_id, raw_type, amount)`:
   - Normalize `txn_type = raw_type.strip().upper()`.
   - If `amount <= 0`, reject with `"Amount must be positive"`.
   - Else if `txn_type == "DEPOSIT"`, credit `balance`, update `total_deposited`, mark `SUCCESS`.
   - Else if `txn_type == "WITHDRAW"`, check `amount > MAX_SINGLE_WITHDRAWAL`, `daily_withdrawn + amount > MAX_DAILY_WITHDRAWAL`, and `balance - amount < MIN_BALANCE` in order; if all pass, debit `balance` and update `daily_withdrawn` and `total_withdrawn`.
   - Else reject as `"Unsupported transaction type"`.
   - Print the ledger row and update `accepted_count` or `rejected_count`.
4. Display the closing transaction summary.
5. **Stop**.

---

## 5. Flowchart

```mermaid
flowchart TD
    A["Start"] --> B["Initialize balance, limits, counters & transactions"]
    B --> C{"More transactions?"}
    C -- Yes --> D["Unpack txn_id, raw_type, amount & normalize type"]
    D --> E{"amount <= 0?"}
    E -- Yes --> R1["Reject: non-positive amount"] --> L
    E -- No --> F{"txn_type == DEPOSIT?"}
    F -- Yes --> G["Credit balance & total_deposited"] --> L
    F -- No --> H{"txn_type == WITHDRAW?"}
    H -- No --> R2["Reject: unsupported type"] --> L
    H -- Yes --> I{"Single, Daily & Min Balance limits OK?"}
    I -- No --> R3["Reject with limit/balance reason"] --> L
    I -- Yes --> J["Debit balance & update daily_withdrawn"] --> L
    L["Log status & print row"] --> C
    C -- No --> M["Print closing transaction summary"]
    M --> N["Stop"]
```

---

## 6. Pseudocode

```text
BEGIN
    SET balance = 15000.0, MIN_BALANCE = 1000.0
    SET MAX_SINGLE_WITHDRAWAL = 10000.0, MAX_DAILY_WITHDRAWAL = 20000.0
    SET daily_withdrawn = 0.0, accepted_count = 0, rejected_count = 0

    FOR EACH (txn_id, raw_type, amount) IN transactions DO
        txn_type = UPPER(STRIP(raw_type))
        status = "REJECTED"

        IF amount <= 0 THEN
            remark = "Amount must be positive"
        ELSE IF txn_type == "DEPOSIT" THEN
            balance = balance + amount
            total_deposited = total_deposited + amount
            status = "SUCCESS"
        ELSE IF txn_type == "WITHDRAW" THEN
            IF amount > MAX_SINGLE_WITHDRAWAL THEN
                remark = "Exceeds single withdrawal limit"
            ELSE IF daily_withdrawn + amount > MAX_DAILY_WITHDRAWAL THEN
                remark = "Exceeds daily withdrawal limit"
            ELSE IF balance - amount < MIN_BALANCE THEN
                remark = "Insufficient funds (Min balance rule)"
            ELSE
                balance = balance - amount
                daily_withdrawn = daily_withdrawn + amount
                total_withdrawn = total_withdrawn + amount
                status = "SUCCESS"
            ENDIF
        ELSE
            remark = "Unsupported transaction type"
        ENDIF

        UPDATE counters AND PRINT row
    ENDFOR
    PRINT transaction summary
END
```

---

## 7. Python Source Code

Source file: [`solution.py`](./solution.py)

```python
# Case Study 03 (Q13): ATM Transaction Sequence Simulation
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("ATM TRANSACTION SEQUENCE SIMULATION")
print("=" * 74)

account_holder = "Rohan Kulkarni"
account_number = "ACC-904512"
balance = 15000.0
MIN_BALANCE = 1000.0
MAX_SINGLE_WITHDRAWAL = 10000.0
MAX_DAILY_WITHDRAWAL = 20000.0
daily_withdrawn = 0.0

transactions = [
    ("TXN001", "DEPOSIT", 5000.0),
    ("TXN002", "WITHDRAW", 4000.0),
    ("TXN003", "WITHDRAW", 12000.0),
    ("TXN004", "WITHDRAW", 9000.0),
    ("TXN005", "DEPOSIT", -500.0),
    ("TXN006", "WITHDRAW", 8000.0),
    ("TXN007", "WITHDRAW", 6500.0),
    ("TXN008", "TRANSFER", 1000.0),
    ("TXN009", "DEPOSIT", 2500.0),
    ("TXN010", "WITHDRAW", 900.0),
]

accepted_count = 0
rejected_count = 0
total_deposited = 0.0
total_withdrawn = 0.0
audit_log = []

print(f"Account Holder : {account_holder} ({account_number})")
print(f"Opening Balance: Rs. {balance:.2f}")
print(f"Rules          : Min Bal Rs.{MIN_BALANCE:.0f} | Single Limit Rs.{MAX_SINGLE_WITHDRAWAL:.0f} | Daily Limit Rs.{MAX_DAILY_WITHDRAWAL:.0f}")
print("\n" + f"{'Txn ID':<9}{'Type':<11}{'Amount':<11}{'Status':<11}{'Balance':<12}{'Remarks'}")
print("-" * 74)

for txn in transactions:
    txn_id, raw_type, amount = txn
    txn_type = raw_type.strip().upper()
    status = "REJECTED"
    remark = ""

    if amount <= 0:
        remark = "Amount must be positive"
    elif txn_type == "DEPOSIT":
        balance = balance + amount
        total_deposited = total_deposited + amount
        status = "SUCCESS"
        remark = "Amount credited"
    elif txn_type == "WITHDRAW":
        if amount > MAX_SINGLE_WITHDRAWAL:
            remark = "Exceeds single withdrawal limit"
        elif daily_withdrawn + amount > MAX_DAILY_WITHDRAWAL:
            remark = "Exceeds daily withdrawal limit"
        elif balance - amount < MIN_BALANCE:
            remark = "Insufficient funds (Min balance rule)"
        else:
            balance = balance - amount
            daily_withdrawn = daily_withdrawn + amount
            total_withdrawn = total_withdrawn + amount
            status = "SUCCESS"
            remark = "Cash dispensed"
    else:
        remark = "Unsupported transaction type"

    if status == "SUCCESS":
        accepted_count = accepted_count + 1
    else:
        rejected_count = rejected_count + 1

    audit_log.append((txn_id, txn_type, amount, status, balance, remark))
    print(f"{txn_id:<9}{txn_type:<11}{amount:<11.2f}{status:<11}{balance:<12.2f}{remark}")

print("\n[TRANSACTION SUMMARY]")
print("-" * 74)
print(f"Total Processed       : {len(transactions)}")
print(f"Successful            : {accepted_count}")
print(f"Rejected              : {rejected_count}")
print(f"Total Deposited       : Rs. {total_deposited:.2f}")
print(f"Total Withdrawn       : Rs. {total_withdrawn:.2f}")
print(f"Daily Limit Remaining : Rs. {MAX_DAILY_WITHDRAWAL - daily_withdrawn:.2f}")
print(f"Closing Balance       : Rs. {balance:.2f}")
print("=" * 74)
```

---

## 8. Test Cases

| TC ID | Transaction | Input | Expected Result | Actual Result | Status |
| :-: | :--- | :--- | :--- | :--- | :---: |
| TC01 | Valid deposit | `TXN001`, DEPOSIT 5000 | SUCCESS, Balance 20000.00 | Balance 20000.00 | Pass |
| TC02 | Valid withdrawal | `TXN002`, WITHDRAW 4000 | SUCCESS, Balance 16000.00 | Balance 16000.00 | Pass |
| TC03 | Single limit breach | `TXN003`, WITHDRAW 12000 | REJECTED (Exceeds single limit) | REJECTED | Pass |
| TC04 | Negative amount | `TXN005`, DEPOSIT -500 | REJECTED (Amount must be positive) | REJECTED | Pass |
| TC05 | Daily limit breach | `TXN006`, WITHDRAW 8000 | REJECTED (13000 + 8000 > 20000) | REJECTED | Pass |
| TC06 | Min balance breach | `TXN007`, WITHDRAW 6500 | REJECTED (7000 - 6500 < 1000) | REJECTED | Pass |
| TC07 | Unsupported type | `TXN008`, TRANSFER 1000 | REJECTED (Unsupported type) | REJECTED | Pass |
| TC08 | Closing reconciliation | All 10 txns processed | 5 Success, 5 Rejected, Closing 8600.00 | 5 Success, 5 Rejected, Rs. 8600.00 | Pass |

---

## 9. Output Screenshots

![ATM Transaction Simulation Output](./output.png)

---

## 10. Conclusion
The ATM simulation accurately validates every deposit and withdrawal against multi-layered banking rules, preserves account state integrity across rejected operations, and outputs a complete financial audit summary.
