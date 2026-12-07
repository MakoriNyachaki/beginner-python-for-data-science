MESSAGE = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."

# Extract the transaction code.
transaction_message = MESSAGE.split()
print(transaction_message)
len(transaction_message)

transaction_code = transaction_message[0]

# Extract the amount sent and convert it to a number.
# You'll need to remove the comma.
amount_sent = float(transaction_message[2].replace("Ksh", "").replace(",", ""))

# Extract the recipient's name and print it in title case: John Kamau.
recipient_name = " ".join(transaction_message[5:7]).title()

# Extract the new balance and the transaction cost as numbers.
balance = transaction_message[transaction_message.index("balance") + 2]
balance = balance.replace("Ksh", "").replace(",", "").replace(" ", "")
new_balance = float(balance.strip("."))

transaction_cost = transaction_message[transaction_message.index("cost,") + 1]
transaction_cost = transaction_cost.replace("Ksh", "").replace(",", "").replace(" ", "")
transaction_cost = int(float(transaction_cost.strip(".")))

# Work out the balance before the transaction (new balance + amount + cost).
balance_before = amount_sent + new_balance + transaction_cost

# Work out the transaction cost as a percentage of the amount sent,
# rounded to 2 decimal places.
percentage_cost = (transaction_cost / amount_sent) * 100

"""
Print a clean summary using f-strings, for example:
    codeCopy code
        Code:      QK7H2X9
        Sent to:   John Kamau
        Amount:    KES 1,250.00
        Cost:      KES 13.00 (1.04%)
        Before:    KES 4,743.50
"""
print(
    f"\nCode: {transaction_code}\nSent to: {recipient_name}\n"
    f"Amount: KES {amount_sent:,.2f}\nCost: KES {transaction_cost:,.2f}"
    f"({percentage_cost:.2f}%)\nBefore: KES {balance_before:,.2f}\n"
    f"After: KES {new_balance:,.2f}"
)
