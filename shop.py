# Section A: Mama Mboga Shop Assistant
print("=" * 50, "\n")
print("\tWelcome to Mama Mboga Shop\n")
print("=" * 50, "\n")
print("Price List\n")

# Stock items
sukuma = 50
spring_onions = 100
red_onions = 80
garlic = 200
pepper = 120

# Price List
print(
    f"Sukuma: KES {sukuma}\n"
    f"Spring Onions: KES {spring_onions}\n"
    f"Red Onions: KES {red_onions}\n"
    f"Garlic: KES {garlic}\n"
    f"Pepper: KES {pepper}\n\n"
)

# Taking Input from the customer
customer_name = input("What is name? ")
print(f"Welcome {customer_name.title()}!")


# revenue function
def revenue(product_name, qty):
    """
    revenure function calculates and returns the total amount used for purchase
    Args:
        product_name: Name of the product being purchased
        qty: quantity of the product purchased
    Returns:
        Total revenue
    """
    if " " in product_name:
        product_name = product_name.replace(" ", "_").lower()  # replace spaces with _

    if product_name.lower() == "sukuma":
        revenue = sukuma * qty
    elif product_name.lower() == "spring_onions":
        revenue = spring_onions * qty
    elif product_name.lower() == "red_onions":
        revenue = red_onions * qty
    elif product_name.lower() == "garlic":
        revenue = garlic * qty
    elif product_name.lower() == "pepper":
        revenue = pepper * qty
    return revenue


# Take order input
item_name = input("Item Name: ")
quantity = int(input("Enter Quantity: "))

# Order summary
print(
    f"\n{'=' * 32}\n\tYour Order \n{'=' * 32} \nItem: {item_name.title()} \nQuantity: "
    f"{quantity} \n\n{'-' * 30}\nTotal Amount: KES {revenue(item_name, quantity):,.2f}"
)
