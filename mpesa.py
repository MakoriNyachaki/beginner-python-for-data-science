MESSAGE = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."


def mpesa_transaction(message):
    """
    mpesa_transaction function returns a complete summary from an mpesa transaction
    message
    Args:
        message: message from which the summary will be extracted from
    Returns:
        return the summary template
    """
    txn_msg = message.split()  # Split message to extract invidual components
    code = txn_msg[0].upper()  # extract transaction code
    sent_amount = float(txn_msg[2].replace("Ksh", "").replace(",", ""))
    recipient_name = " ".join(txn_msg[5:7]).title()

    balance = txn_msg[txn_msg.index("balance") + 2]
    balance = balance.replace("Ksh", "").replace(",", "").replace(" ", "")
    new_balance = float(balance.strip("."))

    txn_cost = txn_msg[txn_msg.index("cost,") + 1]
    txn_cost = txn_cost.replace("Ksh", "").replace(",", "").replace(" ", "")
    cost = int(float(txn_cost.strip(".")))

    balance_before = sent_amount + new_balance + cost
    percentage_cost = (cost / sent_amount) * 100
    return (
        f"\nCode: {code}\nSent to: {recipient_name}\n"
        f"Amount: KES {sent_amount:,.2f}\nCost: KES {cost:,.2f}"
        f"({percentage_cost:.2f}%)\nBefore: KES {balance_before:,.2f}\n"
        f"After: KES {new_balance:,.2f}"
    )


msg = input("Enter Your M-Pesa Message")

if msg == "":
    msg = MESSAGE

print(mpesa_transaction(msg))
