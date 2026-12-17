


from database import connect_db
import hashlib
import secrets
import hmac


def create_users_table():

    conn = connect_db()
    cursor = conn.cursor()

    try:

        query = """
            CREATE TABLE IF NOT EXISTS users (

                user_id INT AUTO_INCREMENT PRIMARY KEY,

                username VARCHAR(100) NOT NULL UNIQUE,

                password_hash VARCHAR(255) NOT NULL,

                salt VARCHAR(255) NOT NULL,

                role VARCHAR(20) NOT NULL DEFAULT 'STAFF',

                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

            )
        """

        cursor.execute(query)
        conn.commit()

        print("Users table created successfully!")

    except Exception as e:

        conn.rollback()
        print("Error:", e)

    finally:

        cursor.close()
        conn.close()


def hash_password(password):

        salt = secrets.token_hex(16)

        password_hash = hashlib.pbkdf2_hmac(
            'sha256',
            password.encode('utf-8'),
            salt.encode('utf-8'),
            600000
        ).hex()

        return password_hash, salt


# if __name__ == "__main__":
#     create_users_table()


def verify_password(password,stored_hash, salt):
    password_hash = hashlib.pbkdf2_hmac(
        'sha256',
        password.encode('utf-8'),
        salt.encode('utf-8'),
        600000
    ).hex()

    return hmac.compare_digest(password_hash, stored_hash)




def create_user(username, password, role="STAFF"):

    if not username or not password:
        return False, "Username and password are required."

    if role not in ["ADMIN", "STAFF"]:
        return False, "Invalid user role."

    
    password_hash, salt = hash_password(password)
    #
    conn = connect_db()
    cursor = conn.cursor()

    try:
        query = """
            INSERT INTO users (username, password_hash, salt, role)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(query, (username, password_hash, salt, role))
        conn.commit()

        return True, "User created successfully!"

    except Exception as e:
        conn.rollback()
        return False, str(e)

    finally:
        cursor.close()
        conn.close()


def create_initial_admin():

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "SELECT COUNT(*) FROM users WHERE role = 'ADMIN'"
        )

        admin_count = cursor.fetchone()[0]

        if admin_count > 0:
            print("Admin account already exists!")
            return

    finally:
        cursor.close()
        conn.close()

    import getpass

    username = input("Enter Admin Username: ").strip()
    password = getpass.getpass("Enter Admin Password: ")
    confirm_password = getpass.getpass("Confirm Admin Password: ")

    if password != confirm_password:
        print("Passwords do not match!")
        return

    if not username or not password:
        print("Username and password cannot be empty!")
        return

    success, message = create_user(username, password, "ADMIN")

    print(message)


def authenticate_user(username, password):

    conn = connect_db()
    cursor = conn.cursor(dictionary=True)

    try:
        query = """
            SELECT user_id, username, password_hash, salt, role
            FROM users
            WHERE username = %s
        """

        cursor.execute(query, (username,))
        user = cursor.fetchone()

        if user is None:
            return False, "Invalid username or password."

        is_valid = verify_password(
            password,
            user['password_hash'],
            user['salt']
        )

        if not is_valid:
            return False, "Invalid username or password."

        user_data = {
            "user_id": user['user_id'],
            "username": user['username'],
            "role": user['role']
        }

        return True, user_data

    except Exception as e:
        return False, str(e)

    finally:
        cursor.close()
        conn.close()



if __name__ == "__main__":
    create_users_table()
    create_initial_admin()
    username = input("Enter Username to Login: ")

    import getpass

    password = getpass.getpass("Enter Password: ")

    success, result = authenticate_user(username, password)

    if success:
        print("Login Successful!")
        print("Username:", result["username"])
        print("Role:", result["role"])
    else:
        print(result)