# Inventory Program

item_names = []    # List 
item_prices = {}   # Dict

while True:
    print("\n===== INVENTORY MENU =====")
    print("[1] Add Item")
    print("[2] Update Price")
    print("[3] Exit")

    # Error-handling for invalid choices
    try:
        choice = int(input("Choice: "))
    except ValueError:
        print("Invalid input! Please enter a number (1-3).")
        continue

    # Add item (Option 1)
    if choice == 1:
        name = input("Enter item name: ")

        if name == "":
            print("Item name cannot be empty!")
            continue

        # Prevent duplicates
        if name in item_names:
            print("Item already exists!")
            continue

        # Error-handling for invalid price input
        try:
            price = float(input("Enter price: "))
        except ValueError:
            print("Invalid price! Please enter a valid number.")
            continue

        # Add to structures (list, dict)
        item_names.append(name)
        item_prices[name] = price

        print("Item added successfully!")

    # Update price (Option 2)
    elif choice == 2:
        name = input("Enter item name to update price: ")

        if name not in item_names:
            print("Item not found.")
            continue

        try:
            new_price = float(input("Enter new price: "))
        except ValueError:
            print("Invalid price! Please enter a valid number.")
            continue

        item_prices[name] = new_price
        print("Price updated successfully!")

    # Exit (Option 3)
    elif choice == 3:
        print("Exiting system...")
        break

    else:
        print("Invalid option! Please choose 1, 2, or 3.")
