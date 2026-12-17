
from database import connect_db

def create_suppliers_table():

    conn = connect_db()
    cursor = conn.cursor()

    query = """
        CREATE TABLE IF NOT EXISTS suppliers (
            supplier_id INT AUTO_INCREMENT PRIMARY KEY,
            supplier_name VARCHAR(150) NOT NULL,
            contact_person VARCHAR(100),
            phone VARCHAR(20),
            email VARCHAR(100),
            address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """

    try:
        cursor.execute(query)
        conn.commit()
        print("Suppliers table created successfully!")

    except Exception as e:
        conn.rollback()
        print("Supplier Table Creation Error:", e)

    finally:
        cursor.close()
        conn.close()



def add_supplier(supplier_name, contact_person, phone, email, address):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO suppliers
            (supplier_name, contact_person, phone, email, address)
            VALUES (%s, %s, %s, %s, %s)
        """

        cursor.execute(query, (
            supplier_name,
            contact_person,
            phone,
            email,
            address
        ))

        conn.commit()
        return True, "Supplier added successfully!"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()

def get_all_suppliers():

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute(
            "SELECT * FROM suppliers ORDER BY supplier_id DESC"
        )

        return cursor.fetchall()

    except Exception as e:
        print("Supplier Fetch Error:", e)
        return []

    finally:
        cursor.close()
        conn.close()



def delete_supplier(supplier_id):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "DELETE FROM suppliers WHERE supplier_id = %s",
            (supplier_id,)
        )

        conn.commit()

        if cursor.rowcount > 0:
            return True, "Supplier deleted successfully!"

        return False, "Supplier not found!"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()



def update_supplier(supplier_id, supplier_name, contact_person, phone, email, address):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        query = """
            UPDATE suppliers
            SET supplier_name = %s,
                contact_person = %s,
                phone = %s,
                email = %s,
                address = %s
            WHERE supplier_id = %s
        """

        cursor.execute(query, (
            supplier_name,
            contact_person,
            phone,
            email,
            address,
            supplier_id
        ))

        conn.commit()

        if cursor.rowcount > 0:
            return True, "Supplier updated successfully!"

        return False, "No changes made or supplier not found!"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()



# if __name__ == "__main__":
#     create_suppliers_table()