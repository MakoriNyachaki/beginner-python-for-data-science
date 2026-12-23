# Python Basics: Mama Mboga Shop and M-Pesa Message Parser

A beginner project from my Python for Data Analytics course at LuxDevHQ.

It turns the first lessons into working code. Each task comes from everyday Kenyan life: pricing vegetables, sharing a bill and reading an M-Pesa message. That makes the logic easy to follow and the results easy to check.

## What is inside

| File | Sections | What it does |
| --- | --- | --- |
| `shop.py` | A | A shop assistant for Mama Mboga. It shows prices, takes an order and prints the total. |
| `practice.py` | B, C, D | Arithmetic exercises, text cleaning and an M-Pesa message summary. |

## Skills practised

- Variables, constants and PEP 8 naming
- Type casting from text to `float` and `int`
- f-strings and number formatting, such as `:,.2f`
- Arithmetic operators: `/`, `//`, `%` and `**`
- Operator precedence
- String methods, slicing and `.join()`
- Functions with docstrings
- `if`, `elif` and `else`
- Reading user input with `input()`

## Getting started

You need Python 3.13 or later, but, Python 3.8 works fine. No extra libraries are required.

```bash
git clone https://github.com/MakoriNyachaki/beginner-python-for-data-science.git
cd beginner-python-for-data-science
python shop.py
python practice.py
```

## Section A: Mama Mboga shop assistant

The script prints a welcome banner and the price list. It then asks for the customer's name and greets them in title case.

The `revenue()` function does the main work. It takes an item name and a quantity, then returns the price multiplied by the quantity. The order summary shows the total with a thousands separator and two decimal places.

Valid items are `sukuma`, `spring_onions`, `red_onions`, `garlic` and `pepper`. Capital letters do not matter.


![Shop welcome screen](/images/welcome_banner.png)

_Section A: The welcome banner and price list._


![Shop order summary](/images/order.png)

_Section A:  A completed order, ending with the total amount._

## Section B: Arithmetic operators

Prices arrive as text, such as `"KES 150"`. I clean each one first, then convert it to a number. This mirrors real data work, where the numbers rarely arrive ready to use.

| Task | Result |
| --- | --- |
| Cost of 3 trips at KES 150 | KES 450.00 |
| KES 2,350 bill shared by four friends | KES 587.50 each, or KES 587 whole, with KES 2 left over |
| 47 chapatis packed in bags of 6 | 7 full bags, 5 left over |
| KES 1,000 at 10% for 3 years | KES 1,331.00 |
| A 135-minute class | 2 hrs 15 mins |
| `10 + 4 * 2 ** 2` and `(10 + 4) * 2 ** 2` | 26 and 56 |

The last pair shows why order of operations matters. Brackets come first, then powers, then multiplication, then addition; the PEMDAS logic.

![Arithmetic operators output](/images/section_b.png)

_Section B: Arithmetic Operators Output_

## Section C: Working with strings

Each task cleans or inspects a piece of text.

- **Name:** `" kAMAU wanjiru "` becomes `Kamau Wanjiru`. The length drops from 15 to 13.
- **Email:** converted to lowercase, checked for `.com`, then sliced to give the username `amina.otieno`.
- **Sentence:** `python` appears twice, and the sentence has seven words.
- **Phone number:** `0712 345 678` becomes `+254712345678`.
- **Join:** a list of words becomes `data-engineering-cohort-9`.

![String cleaning output](/images/section_c.png)

_Section C: String Methods Output_

## Section D: M-Pesa message parser

The `mpesa_transaction()` function reads a raw confirmation message. It pulls out the code, the amount sent, the recipient, the fee and the new balance. It then works out the balance before the transaction, and the fee as a percentage of the amount sent.

Press Enter at the prompt to use the built-in sample message. Or paste your own, in the same format.

![M-Pesa summary output](/images/bill.png)

_Section D: Mini Project - Mini M-pesa Message Reader Output_

## Known limitations and next steps

I would rather be honest about these than hide them.

- **M-Pesa layout:** the parser assumes the message always follows the sample layout.
- **Next:** allow several items in one order, and add input checks with conditionals.