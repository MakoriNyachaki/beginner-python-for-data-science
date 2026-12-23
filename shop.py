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
customer_name = input("What is your name? ")
print(f"Welcome {customer_name.title()}!")

item_list = {"sukuma", "spring_onions", "red_onions", "garlic", "pepper"}


# revenue function
def revenue(product_name, qty):
    """
    revenure function calculates and returns the total amount used for purchase
    Args:
        product_name: Name of the product being purchased
        qty: quantity of the product purchased
    Returns:
        Total cost
    """
    if " " in product_name:
        product_name = product_name.replace(" ", "_").lower()  # replace spaces with _

    if product_name in item_list:
        if product_name.lower() == "sukuma":
            total_cost = sukuma * qty
        elif product_name.lower() == "spring_onions":
            total_cost = spring_onions * qty
        elif product_name.lower() == "red_onions":
            total_cost = red_onions * qty
        elif product_name.lower() == "garlic":
            total_cost = garlic * qty
        elif product_name.lower() == "pepper":
            total_cost = pepper * qty
    else:
        return f"{product_name} not found!"
    return total_cost


# Take order input
item_name = input("Item Name: ").strip().lower().replace(" ", "_")
quantity = int(input("Enter Quantity: "))

# Order summary
if item_name in item_list:
    print(
        f"\n{'=' * 32}\n\tYour Order \n{'=' * 32} \nItem: {item_name.title().replace('_', ' ')} \nQuantity: "
        f"{quantity} \n\n{'-' * 30}\nTotal Amount: KES {revenue(item_name, quantity):,.2f}"
    )
else:
    print(f"{item_name} not found!")
