from datetime import datetime  # Used to get the current date and time

# ===== Function to display the menu =====
def show_menu(coffee_names, coffee_prices, pastry_names, pastry_prices):
    print("")
    print("====== WELCOME TO SHUJIN'S COFFEE & PASTRY SHOP ======")
    print("\n--- Coffee Menu ---")
    for i in range(len(coffee_names)):
        print(str(i + 1) + ". " + coffee_names[i] + " - ₱" + str(format(coffee_prices[i], ".2f")))

    print("\n--- Pastry Menu ---")
    for i in range(len(pastry_names)):
        print(str(i + 6) + ". " + pastry_names[i] + " - ₱" + str(format(pastry_prices[i], ".2f")))

    print("======================================================")

# ===== Function to get the price =====
def get_price(choice, coffee_prices, pastry_prices):
    if 1 <= choice <= 5:
        return coffee_prices[choice - 1] 
    elif 6 <= choice <= 10:
        return pastry_prices[choice - 6]
    else:
        return 0.00

# ===== Function to print the receipt =====
def save_receipt(orders, total, cash, change, cname):
    now = datetime.now()
    date_string = (
        str(now.year) + "-" + str(now.month) + "-" + str(now.day)
        + " " + str(now.hour) + ":" + str(now.minute) + ":" + str(now.second)
    )

    print("\n\n")
    print("========== SHUJIN'S COFFEE & PASTRY SHOP ==========")
    print("===================== RECEIPT =====================\n")
    print("Date:", date_string)
    print("Customer Name:", cname)
    print("")
    print("Quantity    Item                Price")
    print("-----------------------------------------------------")

    for item in orders:
        print(item)

    print("-----------------------------------------------------")
    print("Total: ₱" + str(format(total, ".2f")))
    print("Cash: ₱" + str(format(cash, ".2f")))
    print("Change: ₱" + str(format(change, ".2f")))
    print("=====================================================")
    print("Thank you for visiting Shujin's Coffee & Pastry Shop! ")

# ===== Main Program =====
def main():
    # Coffee list and prices
    coffee_names = [
        "Espresso     ",
        "Cappuccino   ",
        "Latte        ",
        "Americano    ",
        "Mocha        "
    ]
    coffee_prices = [
        130.00,
        200.00,
        120.00,
        140.00,
        125.00
    ]

    # Pastry list and prices
    pastry_names = [
        "Chocolate Cake    ",
        "Ube Cake          ",
        "Cheese Cake       ",
        "Pandesal Bread    ",
        "Cupcake          "
        
    ]
    pastry_prices = [
        150.00,
        160.00,
        170.00,
        10.00,
        15.00
    ]

    total = 0
    orders = []

    while True:
        show_menu(coffee_names, coffee_prices, pastry_names, pastry_prices)

        try:
            choice = int(input("\nEnter your choice (1-10): "))

            if choice < 1 or choice > 10:
                print("Invalid choice. Please try again.")
                continue

            qty = int(input("Enter quantity: "))
            if qty <= 0:
                print("Invalid quantity. Try again.")
                continue

            # Get item name
            if 1 <= choice <= 5:
                name = coffee_names[choice - 1]
            else:
                name = pastry_names[choice - 6]

            price = get_price(choice, coffee_prices, pastry_prices) * qty
            total = total + price

            order_line = str(qty) + " x         " + name.ljust(18) + "  ₱" + str(format(price, ".2f"))
            orders.append(order_line)
            print("\n======================================")
            print("Added to order:")
            print("Quantity    Item                Price")
            print(order_line)
            print("=========================================\n")

            another = input("Add another order? (yes/no): ")

            if another.lower() == "yes":
                continue
            elif another.lower() == "no":
                break
            else:
                print("\n⚠ Invalid input detected! Orders cleared. Please start again. ⚠")
                orders = []
                total = 0
                break

        except ValueError:
            print("Please enter a valid number.\n")

    if len(orders) == 0:
        print("\nRestarting your order...\n")
        main()
        return

    # ===== Customer Name Validation =====
    while True:
        cname = input("Enter Customer Name: ")

        if cname.strip() == "":
            print("Name cannot be empty. Try again.")
        elif cname.replace(" ", "").isalpha():
            cname = cname.title()  # Capitalize first letter of each word
            break
        else:
            print("Invalid name! Numbers or symbols are not allowed. Try again.")

    print("\n")
    print("=========== ORDER SUMMARY ===========")
    print("Quantity    Item                Price")
    print("--------------------------------------")
    for item in orders:
        print(item)
    print("--------------------------------------")
    print("Total: ₱" + str(format(total, ".2f")))
    print("======================================")

    # ===== Payment =====
    while True:
        try:
            cash = float(input("\nEnter payment amount: ₱"))
            if cash < total:
                print("Insufficient payment. Please try again.")
                continue

            change = cash - total
            save_receipt(orders, total, cash, change, cname)
            print("=====================================================")
            print("Transaction complete. Have a sweet day, " + cname + "! ")
            print("=====================================================")
            another = input("\n\nWould you like to make another transaction?? (yes/no): ")

            if another.lower() == "yes":
                return main()
            elif another.lower() == "no":
                break
            break
        except ValueError:
            print("\nPlease enter numbers only for payment.\n")

# Run the program
if __name__ == "__main__":
    main()
