from database import add_product, update_product, delete_product, fetch_all_products

def add_new_product():
    name = input("Product Name: ")
    quantity = int(input("Quantity: "))
    price = float(input("Price: "))

    if quantity < 0 or price <= 0:
        print("Invalid quantity or price!")
        return

    add_product(name, quantity, price)
    print("Product added successfully")

def update_existing_product():
    pid = int(input("Product ID: "))
    quantity = int(input("New Quantity: "))
    price = float(input("New Price: "))

    update_product(pid, quantity, price)
    print("Product updated")

def delete_existing_product():
    pid = int(input("Product ID: "))
    delete_product(pid)
    print("Product deleted")

def view_inventory():
    products = fetch_all_products()
    print("\nID | Name | Quantity | Price")
    print("-" * 40)
    for p in products:
        print(p)
