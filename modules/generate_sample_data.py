


import random
from datetime import datetime
from database import connect_db


def generate_sample_data():

    random.seed(42)

    conn = connect_db()
    cursor = conn.cursor()

    try:

        # Check whether sample data already exists
        cursor.execute("""
            SELECT COUNT(*)
            FROM stock_transactions
            WHERE data_source = 'SYNTHETIC'
        """)

        existing_data = cursor.fetchone()[0]

        if existing_data > 0:
            print("Synthetic data already exists!")
            print("No new records inserted.")
            return

        # Get existing products
        cursor.execute("""
            SELECT id, name, price
            FROM products
            ORDER BY id
        """)

        products = cursor.fetchall()

        # Get existing suppliers
        cursor.execute("""
            SELECT supplier_id
            FROM suppliers
        """)

        suppliers = cursor.fetchall()

        if not products or not suppliers:
            print("Products or suppliers not available!")
            return

        # Six months: June to November 2026
        months = [6, 7, 8, 9, 10, 11]

        # 17 products x 6 months = 102 groups
        buckets = []

        for product_index, product in enumerate(products):

            for month in months:

                buckets.append((product_index, month))

        # Exactly 1000 sales transactions
        transaction_counts = [9] * len(buckets)

        remaining = 1000 - sum(transaction_counts)

        for i in range(remaining):
            transaction_counts[i] += 1

        purchase_records = []
        stock_records = []

        sale_number = 0

        # Generate purchase and sales data
        for bucket_index, bucket in enumerate(buckets):

            product_index, month = bucket

            product = products[product_index]

            product_id = product[0]
            product_price = float(product[2])

            total_monthly_sales = 0

            count = transaction_counts[bucket_index]

            # Monthly purchase date
            purchase_date = datetime(
                2026, month, 1, 8, 0, 0
            )

            for i in range(count):

                # Generate random sales date
                import calendar

                last_day = calendar.monthrange(
                    2026, month
                )[1]

                day = random.randint(1, last_day)

                sale_date = datetime(
                    2026,
                    month,
                    day,
                    random.randint(10, 20),
                    random.randint(0, 59)
                )

                # Different demand levels for products
                base_quantity = 2 + (product_index % 5)

                monthly_factor = {
                    6: 1.00,
                    7: 1.05,
                    8: 0.95,
                    9: 1.10,
                    10: 1.15,
                    11: 1.25
                }

                quantity = max(
                    1,
                    round(
                        random.uniform(
                            base_quantity * 0.5,
                            base_quantity * 1.5
                        ) * monthly_factor[month]
                    )
                )

                total_monthly_sales += quantity

                sale_number += 1

                stock_records.append((
                    product_id,
                    "OUT",
                    quantity,
                    "Customer Sale",
                    sale_date,
                    "SYNTHETIC"
                ))

            # Purchase quantity equals that month's sales
            supplier_id = random.choice(suppliers)[0]

            unit_price = round(product_price * 0.70, 2)

            total_amount = round(
                total_monthly_sales * unit_price,
                2
            )

            purchase_records.append((
                supplier_id,
                product_id,
                total_monthly_sales,
                unit_price,
                total_amount,
                purchase_date,
                "SYNTHETIC"
            ))

            # Matching stock IN transaction
            stock_records.append((
                product_id,
                "IN",
                total_monthly_sales,
                "New Purchase",
                purchase_date,
                "SYNTHETIC"
            ))

        # Insert purchase records
        purchase_query = """
            INSERT INTO purchases
            (
                supplier_id,
                product_id,
                quantity,
                unit_price,
                total_amount,
                purchase_date,
                data_source
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        cursor.executemany(
            purchase_query,
            purchase_records
        )

        # Insert stock transactions
        transaction_query = """
            INSERT INTO stock_transactions
            (
                product_id,
                transaction_type,
                quantity,
                reason,
                transaction_date,
                data_source
            )
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        cursor.executemany(
            transaction_query,
            stock_records
        )

        conn.commit()

        print("Sample data inserted successfully!")
        print("Sales transactions:", sale_number)
        print("Purchase records:", len(purchase_records))
        print("Stock transactions:", len(stock_records))

    except Exception as e:

        conn.rollback()

        print("Error:", e)

    finally:

        cursor.close()
        conn.close()


if __name__ == "__main__":

    generate_sample_data()
