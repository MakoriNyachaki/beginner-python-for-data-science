"""
Created on Sat Dec  5 21:07:01 2026

@author: Makori
"""

# Constant TRIP - the agreed cost per trip
TRIP = "KES 150"  # Cost of one trip in kenyan shillings
BILL = "KES 2,350"  # Bill to be shared
CHAPATIS = 47  # Chapatis to be packaged
PRINCIPAL = "KES 1,000"  # Savings principal
INTEREST_RATE = 10  # Interest rate on savings per annum
CLASS_DURATION = "135 mins"  # Duration set for the class
MESSAGE = "QK7H2X9 Confirmed. Ksh1,250.00 sent to JOHN KAMAU 0712345678 on 2/12/26 at 7:15 PM. New M-PESA balance is Ksh3,480.50. Transaction cost, Ksh13.00."

# Cost of 3 trips
"""
Clean the cost of each trip
    Steps:
        1. Replace the KES part with nothing
        2. Replace leading whitespace with nothing
        3. Convert the result into float and assign it into a variable called fare
        for calculations
"""
fare = float(TRIP.replace("KES", "").replace(" ", ""))
total_cost = fare * 3

print(f"Total Cost for 3 trips: KES {total_cost:,.2f}")

# Four friends share a KES 2,350 bill. Print each person's share using /,
# ...then //. Use % to find the shillings left over.


"""
Clean the BILL
    Steps:
        1. Replace the KES part with nothing
        2. Replace leading whitespace with nothing
        3. Replace , with nothing
        4. Convert the result into float and assign it into a variable called fare
        for calculations
"""

bill = float(BILL.replace("KES", "").replace(" ", "").replace(",", ""))

# Each person's share - division(/)
division_share = bill / 4
print(f"\nDivision Share: KES {division_share:,.2f}")

# Each person's share - floor division(//)
floor_share = bill // 4
print(f"Floor Share: KES {floor_share:,.0f}")

# Remainder after each person's share - modulus(%)
remaining_share = bill % 4
print(f"Remaining After Sharing: KES {remaining_share:.0f}")

# A hotel packs 47 chapatis in bags of 6.
# How many full bags are there, and how many chapatis are left over?

full_bags = CHAPATIS // 6  # Bags that are full when packaged with 6 chapatis each
left_over_chapatis = CHAPATIS % 6  # Remaining chapatis after packaging
print(f"\nFull Bags: {full_bags} \nLeft Overs: {left_over_chapatis}")

# You save KES 1,000 at 10% interest a year.
# Use ** to work out the amount after 3 years,
# then round it to 2 decimal places.


"""
Clean the savings PRINCIPAL
    Steps:
        1. Replace the KES part with nothing
        2. Replace leading whitespace with nothing
        3. Replace , with nothing
        4. Convert the result into float and assign it into a variable called fare
        for calculations
"""
principal = float(PRINCIPAL.replace("KES", "").replace(" ", "").replace(",", ""))

"""
Calculating the amount(compound interest):
    multiply the principal 
    by (1 + (r/100)) raised to the power of the duration
    
"""
amount = principal * (1 + (INTEREST_RATE / 100)) ** 3
print(f"\nAmount: KES {amount:,.2f}")

# A class lasts 135 minutes.
# Convert this to hours and minutes using // and %.

duration = int(CLASS_DURATION.replace("mins", "").replace(" ", ""))
hours = duration // 60
mins = duration % 60

print(f"\nThe class lasts for {hours} hrs {mins} mins")

# Predict the result first,
# then run it: 10 + 4 * 2 ** 2 and (10 + 4) * 2 ** 2.
# Explain the difference in a comment.


"""
Explanation:
    PEMDAS
        1. Parenthesis - start with whatever that is in brackets
        2. Exponents - solve the exponents then
        3. Multiplication/Division - solve for an product, division divide any value then. On the same level left to right
        4. Addition - add any addition operation then and finally
        5. Subtraction - subtract any value that need the subtraction operation
Python follows this sequence in the logical order in performing 
mathematical operations explaining the difference in the results obtained
from the calculations.
"""

print("\n", 10 + 4 * 2**2)  # Prediction: 26
print((10 + 4) * 2**2)  # Prediction: 56

# SECTION C
# name = " kAMAU wanjiru ". Clean it to Kamau Wanjiru
# using .strip() and .title(). Print its length before and after cleaning.

name = " kAMAU wanjiru "
len_before_cleaning = len(name)  # Length before cleaning
clean_name = name.strip().title()
len_after_cleaning = len(clean_name)

print(
    f"\nName: {clean_name}\nLength Before Cleaning: {len_before_cleaning}"
    f"\nLen After Cleaning: {len_after_cleaning}"
)

# email = "Amina.Otieno@LuxDevHQ.com"
# •	Convert it to lowercase.
# •	Check whether it ends with .com.
# •	Use .find("@") and slicing to print only the username.

email = "Amina.Otieno@LuxDevHQ.com"
email = email.lower()  # Convert to lower first and reassign to the email.

print(
    f"\nEmail: {email}"
    f"\nIf Ends With .com: {email.endswith('.com')}\n"
    f"Position of @: {email.find('@')}"
    f"\nUsername: {email[: email.find('@')]}"
)

# sentence = "python is fun and python is powerful"
# •	Count how many times python appears.
# •	Replace python with Python.
# •	Split the sentence into words and print how many words there are.

sentence = "python is fun and python is powerful"
print(
    f"\nCount Python Appearance: {sentence.count('python')}\n"
    f"New Sentence: {sentence.replace('python', 'Python')}\n"
    f"\n\nSplit Sentence\n{sentence.split()}"
    f"\nNumber of words: {len(sentence.split())}"
)

# Or you can use the following to count the number of words in the list
# split_sentence = sentence.split()

# count_word = 0
# for word in split_sentence:
#    count_word += 1

# print(count_word)

# phone = "0712 345 678".
# Remove the spaces, check that it is all digits with .isdigit(),
# then change it to the format +254712345678.

phone = "0712 345 678"
phone = phone.replace(" ", "")

print(
    f"\nPhone is Digits: {phone.isdigit()}"
    # strip the leading 0 and concat with the +254 extension
    f"\nChanged Format: {'+254' + phone.lstrip('0')}"
)

# Join ["data", "engineering", "cohort", "9"]
# into data-engineering-cohort-9.
course = ["data", "engineering", "cohort", "9"]
print(f"\n{'-'.join(course)}\n")


# SECTION D
def mpesa_transaction(message):
    """
    mpesa_transaction function returns a complete summary from an mpesa transaction
    message
    Args:
        message: message from which the summary will be extracted from
    Returns:
        return the summary template
    """
    txn_msg = message.split()  # Split message to extract individual components
    code = txn_msg[0].upper()  # extract transaction code
    sent_amount = float(txn_msg[2].replace("Ksh", "").replace(",", ""))
    recipient_name = " ".join(
        txn_msg[txn_msg.index("sent") + 2 : txn_msg.index("on") - 1]
    ).title()

    balance = txn_msg[txn_msg.index("balance") + 2]
    balance = balance.replace("Ksh", "").replace(",", "").replace(" ", "")
    new_balance = float(balance.strip("."))

    txn_cost = txn_msg[txn_msg.index("cost,") + 1]
    txn_cost = txn_cost.replace("Ksh", "").replace(",", "").replace(" ", "")
    cost = float(txn_cost.strip("."))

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
