# %%
#WELCOME TO NUMPY NINJAS SUPERMARKET!!!!

#This program is a POS System for a supermarket called Best Buy Retail Store.
#It allows the user to view products, their prices and how much in stock.
#It allows the user to add, remove and view items in their cart.
#It also gives the customer the ability to checkout with a receipt.


#We used a dictionary to store products, their prices and the stock amount.
products = {
    "Bread": {"price": 950, "stock": 12},
    "Lasco": {"price": 720, "stock": 20},
    "Flour 2LB": {"price": 270, "stock": 25},
    "Flour 5LB": {"price": 490, "stock": 10},
    "Water 1.5L": {"price": 150, "stock": 15},
    "Butter": {"price": 275, "stock": 8},
    "Soda": {"price": 250, "stock": 24},
    "Bleach": {"price": 180, "stock": 15},
    "Sugar 2LB": {"price": 250, "stock": 3},
    "Salt": {"price": 75, "stock": 30},
}
#We also created a dictionary to store the user's selected items.
cart = {}


#CREATING A DISPLAY MENU OF THE ITEMS ALONG WITH PRICE AND THE AMOUNT STOCK
#This function displays all the available products with their price and stock.
#We used numbers so the user can easily select which product they wanted.
#It displays the 10 items we sell from 1-10 with the related item.
def show_products():
    print("\nAVAILABLE PRODUCTS:")
    number = 1
    for item in products:
        print(number, "-", item, "| Price:", products[item]["price"], "| Stock:", products[item]["stock"])
        number = number + 1


#CREATING A CHOICE FOR THE CUSTOMER TO ADD ITEMS TO THEIR CART
#This function allows the user to add multiple items to their cart in one go.
#We used a loop so the user can keep adding items and their quantity until they enter 'x'.
#It also checks for invalid input and ensures the stock is available before adding the items to the cart.

def add_item():
    while True:
        show_products()

        choice = input("Enter item number (or x to stop): ")

        if choice == "x":
            return

        try:
            choice = int(choice)
        except:
            print("Invalid input")
            continue

        # MAKING SURE THE ITEM EXISTS
        number = 1
        selected_item = ""

        for item in products:
            if number == choice:
                selected_item = item
            number = number + 1

        if selected_item == "":
            print("Invalid choice")
            continue

        quantity = input("Enter quantity (or x to stop): ")

        if quantity == "x":
            continue

        try:
            quantity = int(quantity)
        except:
            print("Invalid quantity")
            continue

        if quantity > products[selected_item]["stock"]:
            print("Not enough stock")
            continue

        if selected_item in cart:
            cart[selected_item] = cart[selected_item] + quantity
        else:
            cart[selected_item] = quantity

        products[selected_item]["stock"] = products[selected_item]["stock"] - quantity

        print(selected_item, "added to cart!!")


#GIVES THE CUSTOMER THE CHOICE TO VIEW THEIR CART
#This function displays all the items that are in the cart.
#It displays the item price, the quantity selected and the subtotal for each item.
def show_cart():
    print("\nWHATS IN YOUR CART:)!!!")

    if cart == {}:
        print("Your Cart is empty:(")
        return

    for item in cart:
        price = products[item]["price"]
        quantity = cart[item]
        total = price * quantity
        print(item, "x", quantity, "=", total)


#CREATING A CHOICE FOR CUSTOMER TO REMOVE ITEMS FROM CART
#This function shows what items the user has in their cart.
#It allows the user to remove what they need to remove by selecting the item number given.
#It removes the entire item no matter the quantity.
def remove_item():
    if cart == {}:
        print("Cart is empty")
        return

    print("\nItems in cart:")

    number = 1
    item_list = []

    for item in cart:
        print(number, "-", item)
        item_list.append(item)
        number = number + 1

    choice = input("Enter item number to remove: ")

    try:
        choice = int(choice)
    except:
        print("Invalid input")
        return

    if choice < 1 or choice > len(item_list):
        print("Item not found")
        return

    selected_item = item_list[choice - 1]

    del cart[selected_item]

    print("Item removed!!")

#CREATING A CHECKOUT OPTION FOR CUSTOMER
#This function allows the customer to checkout. It generates a receipt.
#The receipt shows the subtotal, applies a 5% discount if the total is over $5000 and then adds 10% tax.
#It is also where the user is prompted to enter a payment.
#It calculates change and displays a thank you message and receipt head.
def checkout():
    if cart == {}:
        print("Cart is empty")
        return

    print("+++++====BEST BUY RETAIL STORE====+++++")
    print("============1234 Hope Road=============")
    print("===========Kingston 10=================")
    print("=======Tel: +1-(876)-(903)-(6000)======")
    print("====Opening Hours: 8:00am - 10:00pm====")
    print("+++++======CUSTOMER RECEIPT=======+++++")

    subtotal = 0

    for item in cart:
        price = products[item]["price"]
        quantity = cart[item]
        total = price * quantity
        subtotal = subtotal + total

        print(item, "||Quantity:", quantity, "||Price:", price, "||Total:", total)

    print("+++++==============================+++++")

    discount = 0
    if subtotal > 5000:
        discount = subtotal * 0.05
        print("Discount (5%): $", discount)

    subtotal = subtotal - discount

    tax = subtotal * 0.10
    total = subtotal + tax


    print("Subtotal: $", subtotal)
    print("Tax (10%): $", tax)
    print("Total Due: $", total)

    print("+++++=============================+++++")

    payment = input("Enter payment: ")

    try:
        payment = float(payment)
    except:
        print("Invalid payment")
        return

    if payment < total:
        print("Not enough money")
        return

    change = payment - total
    print("Change: $", change)
    print("+++++=====Thank you for shopping!====+++++")


#DISPLAYING THE MENU OPTION FOR THE POS SYSTEM
#The program runs in a loop so the user can make multiple transactions at once until they choose to exit.
#Each option calls a different function based on what the user selects.
while True:
    print("\n---========== Best Buy Retail Store ========== ---")
    print("Choose one of the following options:")
    print("1. Show Products")
    print("2. Add Item")
    print("3. Remove Item")
    print("4. Show Cart")
    print("5. Checkout")
    print("6. Exit")

    choice = input("Enter your  Best Buy Retail Store MENU choice: ")

    if choice == "1":
        show_products()

    elif choice == "2":
        add_item()

    elif choice == "3":
        remove_item()

    elif choice == "4":
        show_cart()

    elif choice == "5":
        checkout()

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")
