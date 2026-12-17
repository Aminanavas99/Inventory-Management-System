
import streamlit as st

from modules.authentication import authenticate_user,create_user


def login_page():

    st.title("Inventory Management System")
    st.subheader("Login")

    with st.form("login_form"):

        username = st.text_input("Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        login_button = st.form_submit_button("Login")

        if login_button:

            if not username or not password:
                st.error("Please enter username and password.")

            else:
                success, result = authenticate_user(
                    username,
                    password
                )

                if success:
                    st.session_state["logged_in"] = True
                    st.session_state["user"] = result

                    st.success("Login successful!")

                    st.rerun()

                else:
                    st.error(result)




def register_staff_page():

    st.title("👤 Staff Registration")

    st.subheader("Create New Staff Account")

    with st.form("staff_registration_form"):

        username = st.text_input("Staff Username")

        password = st.text_input(
            "Password",
            type="password"
        )

        confirm_password = st.text_input(
            "Confirm Password",
            type="password"
        )

        submit = st.form_submit_button("Register Staff")

        if submit:

            if not username or not password or not confirm_password:
                st.error("Please fill all fields.")

            elif password != confirm_password:
                st.error("Passwords do not match!")

            else:

                success, message = create_user(
                    username.strip(),
                    password,
                    "STAFF"
                )

                if success:
                    st.success("Staff account created successfully!")

                else:
                    st.error(message)