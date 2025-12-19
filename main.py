from inventory import *
from reports import *

while True:
    print("\n--- Inventory Management System ---")
    print("1. Add Product")
    print("2. Update Product")
    print("3. Delete Product")
    print("4. View Inventory")
    print("5. Low Stock Report")
    print("6. Product Count")
    print("7. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_new_product()
    elif choice == "2":
        update_existing_product()
    elif choice == "3":
        delete_existing_product()
    elif choice == "4":
        view_inventory()
    elif choice == "5":
        low_stock_report()
    elif choice == "6":
        product_count()
    elif choice == "7":
        print("Exiting...")
        break
    else:
        print("Invalid choice!")
