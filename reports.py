from database import fetch_all_products

def low_stock_report(threshold=10):
    products = fetch_all_products()
    print("\nLow Stock Products:")
    for p in products:
        if p[2] < threshold:
            print(f"{p[1]} - Qty: {p[2]}")

def product_count():
    products = fetch_all_products()
    print(f"\nTotal Products: {len(products)}")
