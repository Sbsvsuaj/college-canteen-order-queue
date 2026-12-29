def show_menu():
    print("\n--- College Canteen Order Queue ---")
    print("1. Add Menu Item")
    print("2. Place Order")
    print("3. Process Next Order")
    print("4. Show Pending Queue")
    print("5. View Menu Items")
    print("0. Exit")

def main():
    menu_items = []
    while True:
        show_menu()
        choice = input("Enter choice: ")

        if choice == "1":
            item_id = input("Enter item_id (ex: I101): ")
            name = input("Enter name (ex: Tea): ")
            price = input("Enter price (ex: 20): ")
            if item_id == "" or name == "" or price == "":
                print("Error: item_id, name, price are required")
            elif not price.isdigit() or int(price) <= 0:
                print("Error: price must be a positive number")
            else:
                menu_items.append((item_id,name,price ))
                print(f"Added: {item_id} {name} at {price}")
        elif choice == "2":
            print("Place Order - coming in Day 8")
        elif choice == "3":
            print("Process Next Order - coming in Day 8")
        elif choice == "4":
            print("Pending Queue is empty")
        elif choice == "5":
            print(menu_items)
        elif choice == "0":
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice, try again")

if __name__ == "__main__":
    main()