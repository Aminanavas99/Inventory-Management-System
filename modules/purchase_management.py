
from database import connect_db
from inventory import Mall_list, save_data


def create_purchases_table():

    conn = connect_db()
    cursor = conn.cursor()

    try:
        query = """
            CREATE TABLE IF NOT EXISTS purchases (
                purchase_id INT AUTO_INCREMENT PRIMARY KEY,
                supplier_id INT NOT NULL,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                unit_price DECIMAL(10,2) NOT NULL,
                total_amount DECIMAL(10,2) NOT NULL,
                purchase_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

                FOREIGN KEY (supplier_id)
                REFERENCES suppliers(supplier_id),

                FOREIGN KEY (product_id)
                REFERENCES products(id)
            )
        """

        cursor.execute(query)
        conn.commit()

        print("Purchases table created successfully!")

    except Exception as e:
        conn.rollback()
        print("Error:", e)

    finally:
        cursor.close()
        conn.close()


# if __name__ == "__main__":
#     create_purchases_table()


# def add_purchase(supplier_id, product_id, quantity, unit_price):
#
#     conn = connect_db()
#     cursor = conn.cursor()
#
#     try:
#         total_amount = quantity * unit_price
#
#         query = """
#             INSERT INTO purchases
#             (supplier_id, product_id, quantity, unit_price, total_amount)
#             VALUES (%s, %s, %s, %s, %s)
#         """
#
#         values = (
#             supplier_id,
#             product_id,
#             quantity,
#             unit_price,
#             total_amount
#         )
#
#         cursor.execute(query, values)
#         conn.commit()
#
#         return True, "Purchase added successfully!"
#
#     except Exception as e:
#         conn.rollback()
#         return False, str(e)
#
#     finally:
#         cursor.close()
#         conn.close()


def add_purchase(supplier_id, product_id, quantity, unit_price):

    if quantity <= 0:
        return False, "Quantity must be greater than zero!"

    if unit_price <= 0:
        return False, "Unit price must be greater than zero!"

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    try:
        # Get current product details
        cursor.execute(
            "SELECT name, quantity FROM products WHERE id = %s FOR UPDATE",
            (product_id,)
        )

        product = cursor.fetchone()

        if not product:
            return False, "Product not found!"

        # Calculate new stock and purchase amount
        new_quantity = product['quantity'] + quantity
        total_amount = quantity * unit_price

        # Update product stock
        cursor.execute(
            "UPDATE products SET quantity = %s WHERE id = %s",
            (new_quantity, product_id)
        )

        # Save purchase details
        cursor.execute(
            """
            INSERT INTO purchases
            (supplier_id, product_id, quantity, unit_price, total_amount)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (supplier_id, product_id, quantity, unit_price, total_amount)
        )

        # Add Stock In transaction history
        cursor.execute(
            """
            INSERT INTO stock_transactions
            (product_id, transaction_type, quantity, reason)
            VALUES (%s, %s, %s, %s)
            """,
            (product_id, "IN", quantity, "New Purchase")
        )

        # Commit all MySQL changes together
        conn.commit()

        # Sync inventory.pkl
        # for item in Mall_list:
        #     if item['id'] == product_id:
        #         item['quantity'] = new_quantity
        #         break
        #
        # save_data()

        # Sync inventory.pkl
        product_name = product['name']

        if product_name in Mall_list:

            Mall_list[product_name]['quantity'] = new_quantity

        else:

            Mall_list[product_name] = {
                'id': product_id,
                'name': product_name,
                'quantity': new_quantity,
                'price': 0.0
            }

        save_data()

        return True, "Purchase added and stock updated successfully!"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()




def get_all_purchases():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    try:
        query = """
            SELECT
                p.purchase_id,
                p.supplier_id,
                s.supplier_name,
                p.product_id,
                pr.name AS product_name,
                p.quantity,
                p.unit_price,
                p.total_amount,
                p.purchase_date
            FROM purchases p

            JOIN suppliers s
            ON p.supplier_id = s.supplier_id

            JOIN products pr
            ON p.product_id = pr.id

            ORDER BY p.purchase_id DESC
        """

        cursor.execute(query)

        return cursor.fetchall()

    except Exception as e:
        print("Get Purchases Error:", e)
        return []

    finally:
        cursor.close()
        conn.close()

