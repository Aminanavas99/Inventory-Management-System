
import mysql.connector
from inventory import Mall_list

from dotenv import load_dotenv
import os

load_dotenv()


def connect_db():

    conn = mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

    return conn


# Test connection
try:
    conn = connect_db()

    if conn.is_connected():
        print("MySQL Database Connected Successfully!")

    conn.close()

except mysql.connector.Error as e:
    print("Database Connection Error:", e)


def insert_product(product_id, name, quantity, price):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        INSERT INTO products (id, name, quantity, price)
        VALUES (%s, %s, %s, %s)
    """

    values = (product_id, name, quantity, price)

    try:
        cursor.execute(query, values)
        conn.commit()
        print(f"{name} inserted successfully!")
        return  True

    except mysql.connector.Error as e:
        print("Insert Error:", e)
        return False

    finally:
        cursor.close()
        conn.close()

def get_all_products():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    query = "SELECT * FROM products"

    try:
        cursor.execute(query)
        products = cursor.fetchall()
        return products

    except mysql.connector.Error as e:
        print("Fetch Error:", e)
        return []

    finally:
        cursor.close()
        conn.close()


def update_product(product_id, new_name, new_quantity, new_price):

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        UPDATE products
        SET name = %s, quantity = %s, price = %s
        WHERE id = %s
    """

    values = (new_name, new_quantity, new_price, product_id)

    try:
        cursor.execute(query, values)
        conn.commit()

        return cursor.rowcount > 0

    except mysql.connector.Error as e:
        print("Update Error:", e)
        return False

    finally:
        cursor.close()
        conn.close()


def delete_product(product_id):
    conn = connect_db()
    cursor = conn.cursor()

    query = "DELETE FROM products WHERE id = %s"

    try:
        cursor.execute(query, (product_id,))
        conn.commit()

        return cursor.rowcount > 0

    except mysql.connector.Error as e:
        print("Delete Error:", e)
        return False

    finally:
        cursor.close()
        conn.close()





# if __name__ == "__main__":
#     insert_product(product_id, name, quantity, price)

