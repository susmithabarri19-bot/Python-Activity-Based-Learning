# Case Study 03 (Q13): ATM Transaction Sequence Simulation
# Strictly uses assigned syllabus: variables, data types, operators,
# conditionals, loops, strings, lists, tuples, and unpacking.

print("=" * 74)
print("ATM TRANSACTION SEQUENCE SIMULATION")
print("=" * 74)

# Account configuration & constraints
account_holder = "Rohan Kulkarni"
account_number = "ACC-904512"
balance = 15000.0
MIN_BALANCE = 1000.0
MAX_SINGLE_WITHDRAWAL = 10000.0
MAX_DAILY_WITHDRAWAL = 20000.0
daily_withdrawn = 0.0

# Sequence of transactions as list of tuples: (txn_id, txn_type, amount)
transactions = [
    ("TXN001", "DEPOSIT", 5000.0),
    ("TXN002", "WITHDRAW", 4000.0),
    ("TXN003", "WITHDRAW", 12000.0),  # Exceeds single withdrawal limit
    ("TXN004", "WITHDRAW", 9000.0),
    ("TXN005", "DEPOSIT", -500.0),    # Invalid negative amount
    ("TXN006", "WITHDRAW", 8000.0),   # Exceeds daily withdrawal limit
    ("TXN007", "WITHDRAW", 6500.0),
    ("TXN008", "TRANSFER", 1000.0),   # Unsupported transaction type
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
