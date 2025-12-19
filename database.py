from db_config import get_connection

def add_product(name, quantity, price):
    conn = get_connection()
    cursor = conn.cursor()
    query = "INSERT INTO products (name, quantity, price) VALUES (%s, %s, %s)"
    cursor.execute(query, (name, quantity, price))
    conn.commit()
    conn.close()

def update_product(product_id, quantity, price):
    conn = get_connection()
    cursor = conn.cursor()
    query = "UPDATE products SET quantity=%s, price=%s WHERE product_id=%s"
    cursor.execute(query, (quantity, price, product_id))
    conn.commit()
    conn.close()

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()
    query = "DELETE FROM products WHERE product_id=%s"
    cursor.execute(query, (product_id,))
    conn.commit()
    conn.close()

def fetch_all_products():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM products")
    data = cursor.fetchall()
    conn.close()
    return data
