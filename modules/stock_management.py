



from database import connect_db
from inventory import Mall_list, save_data




# Create stock transaction table
def create_stock_transactions_table():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        CREATE TABLE IF NOT EXISTS stock_transactions (
            transaction_id INT AUTO_INCREMENT PRIMARY KEY,
            product_id INT NOT NULL,
            transaction_type VARCHAR(10) NOT NULL,
            quantity INT NOT NULL,
            reason VARCHAR(100),
            transaction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """

    try:
        cursor.execute(query)
        conn.commit()
        print("Stock transactions table ready!")

    except Exception as e:
        conn.rollback()
        print("Table Creation Error:", e)

    finally:
        cursor.close()
        conn.close()


#

def update_stock(product_id, transaction_type, quantity, reason):

    conn = connect_db()
    cursor = conn.cursor()

    try:

        if quantity <= 0:
            return False, "Quantity must be greater than zero!"

        if transaction_type not in ["IN", "OUT"]:
            return False, "Invalid transaction type!"

        # Get current product details
        cursor.execute(
            "SELECT name, quantity FROM products WHERE id = %s FOR UPDATE",
            (product_id,)
        )

        result = cursor.fetchone()

        if result is None:
            conn.rollback()
            return False, "Product not found!"

        product_name = result[0]
        current_quantity = result[1]

        # Calculate new stock
        if transaction_type == "IN":
            new_quantity = current_quantity + quantity

        else:
            if quantity > current_quantity:
                conn.rollback()
                return False, "Insufficient stock available!"

            new_quantity = current_quantity - quantity

        # Update MySQL products table
        cursor.execute(
            "UPDATE products SET quantity = %s WHERE id = %s",
            (new_quantity, product_id)
        )

        # Save transaction history
        cursor.execute(
            """
            INSERT INTO stock_transactions
            (product_id, transaction_type, quantity, reason)
            VALUES (%s, %s, %s, %s)
            """,
            (product_id, transaction_type, quantity, reason)
        )

        conn.commit()

        # Synchronize inventory.pkl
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

        return True, f"Stock updated successfully! New quantity: {new_quantity}"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()

# if __name__ == "__main__":
#     success, message = update_stock(
#         product_id=5,
#         transaction_type="IN",
#         quantity=10,
#         reason="New stock purchase"
#     )


def get_stock_transactions():
    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    try:
        query = """
            SELECT
                st.transaction_id,
                st.product_id,
                p.name AS product_name,
                st.transaction_type,
                st.quantity,
                st.reason,
                st.transaction_date
            FROM stock_transactions st
            LEFT JOIN products p
            ON st.product_id = p.id
            ORDER BY st.transaction_date DESC,
                     st.transaction_id DESC
        """

        cursor.execute(query)
        transactions = cursor.fetchall()

        return transactions

    except Exception as e:
        print("Transaction History Error:", e)
        return []

    finally:
        cursor.close()
        conn.close()

if __name__ == "__main__":
    transactions = get_stock_transactions()

    for transaction in transactions:
        print(transaction)


