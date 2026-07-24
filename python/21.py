# Super Market Billing System

# 1. Add Item
# 2. Remove Item
# 3. Show Cart
# 4. Generate Bill
# 5. Exit

smarket = []

def additems():
    mid = int(input("Enter Market ID: "))
    name = input("Enter Item Name: ")
    price = int(input("Enter Item Price: "))
    quantity = int(input("Enter Item Quantity: "))

    items = {
        "ID": mid,
        "Name": name,
        "Price": price,
        "Quantity": quantity
    }

    smarket.append(items)
    print("Item added successfully")


def showitems():
    if len(smarket) == 0:
        print("No items found")
        return

    print("\nCurrent Items")

    for items in smarket:
        print("ID:", items["ID"],
              "| Name:", items["Name"],
              "| Price:", items["Price"],
              "| Quantity:", items["Quantity"])


def removeitems():
    removeid = int(input("Enter Item ID to delete: "))

    for items in smarket:
        if items["ID"] == removeid:
            smarket.remove(items)
            print("Item deleted successfully")
            return

    print("Market ID not found")


def billitems():
    if len(smarket) == 0:
        print("Cart is empty")
        return

    print("\n========== BILL ==========")

    grandtotal = 0

    for items in smarket:
        total = items["Price"] * items["Quantity"]
        grandtotal += total

        print("Name:", items["Name"],
              "| Price:", items["Price"],
              "| Quantity:", items["Quantity"],
              "| Total:", total)

    print("--------------------------")
    print("Grand Total =", grandtotal)
    print("Thank You! Visit Again")


while True:
    print("\n===== Super Market Billing System =====")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Show Cart")
    print("4. Generate Bill")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        additems()

    elif choice == 2:
        removeitems()

    elif choice == 3:
        showitems()

    elif choice == 4:
        billitems()

    elif choice == 5:
        print("Thank you for using our application")
        break

    else:
        print("Invalid Choice")