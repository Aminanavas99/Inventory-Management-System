import streamlit as st

import pickle
from  PIL import  Image

from inventory import Mall_list,save_data

def main():

    st.title(':rainbow[INVENTORY MANAGEMENT SYSTEM]')

    img = Image.open('inventory.jpg')
    st.image(img, width=800)

    # col1, col2,col3 = st.columns(3)
    left, center, right = st.columns(3)
    # Available Products button
    with left:

        if "show_products" not in st.session_state:
            st.session_state.show_products = False

        if st.button("Available Products"):
            st.session_state.show_products = not st.session_state.show_products

        if st.session_state.show_products:

            st.subheader("Available Products")

            for product in Mall_list:
                st.write("Product:", Mall_list[product]['name'])
                st.write("ID:", Mall_list[product]['id'])
                st.write("Quantity:", Mall_list[product]['quantity'])

                st.write("Price:", Mall_list[product]['price'])

                st.divider()

    # Add Products button
    with center:

        if "add_products" not in st.session_state:
            st.session_state.add_products = False

        if st.button("Add Products"):
            st.session_state.add_products = not st.session_state.add_products

        if st.session_state.add_products:

            st.subheader("Add Products")

            with st.form("add_product_form"):

                name = st.text_input("Enter the product:")

                id = st.number_input("Enter a new ID:", min_value=1, step=1)

                quantity = st.number_input(
                    "Enter quantity:", min_value=1, step=1
                )

                price_rate = st.number_input(
                    "Enter the price:", min_value=1, step=1
                )

                submit = st.form_submit_button("Save Product")

                if submit:

                    if name == "":
                        st.error("Please enter a product name!")

                    elif name in Mall_list:
                        st.error("Product already exists!")

                    elif any(id == Mall_list[p]['id'] for p in Mall_list):
                        st.error("Same ID already exists!")

                    else:
                        price = quantity * price_rate

                        Mall_list[name] = {
                            'id': id,
                            'name': name,
                            'quantity': quantity,
                            'price': price
                        }
                        save_data()


                        st.success("Product added successfully!")
    with right:
        if "delete_products" not in st.session_state:
            st.session_state.delete_products = False

        if st.button("Delete Products"):
            st.session_state.delete_products = not st.session_state.delete_products

        if st.session_state.delete_products:

            st.subheader("Delete Products")
            with st.form("delete_product_form"):
                name = st.text_input("Enter the product to be delete:")
                submit = st.form_submit_button("delete Product")
                if name == "":
                    st.error("Please enter a product name!")

                elif name in Mall_list:
                    Mall_list.pop(name)
                    save_data()
                    st.success("Item deleted successfully!")
                else:
                    st.error('sorry!the item not available in your menu!!!')

    # Second row - Center button
    left, center, right = st.columns([1, 1, 1])
    with left:
        if "search_products" not in st.session_state:
            st.session_state.search_products = False

        if st.button("Search Products"):
            st.session_state.search_products = not st.session_state.search_products
        if st.session_state.search_products:
            st.subheader("Search Products")
            with st.form("search_product_form"):
                name = st.text_input("Enter the product to be search:")
                submit = st.form_submit_button("Save Product")
                if name == "":
                    st.error("Please enter a product name!")

                elif name in Mall_list:
                    # Mall_list.pop(name)
                    st.success("Item is available!")
                else:
                    st.error('sorry!the item not available in your menu!!!')

        # st.button("Search Products")

    with center:

        if "update_products" not in st.session_state:
            st.session_state.update_products = False

        if "selected_product" not in st.session_state:
            st.session_state.selected_product = None

        if st.button("Update Products"):
            st.session_state.update_products = not st.session_state.update_products
            st.session_state.selected_product = None

        if st.session_state.update_products:

            st.subheader("Update Products")

            search_name = st.text_input("Enter product name:")
            search_name = search_name.strip().lower()

            if st.button("Update Product"):

                if search_name == "":
                    st.error("Please enter product name!")

                elif search_name not in Mall_list:
                    st.error("Product not available!")

                else:
                    st.session_state.selected_product = search_name

            # Display existing product details
            if st.session_state.selected_product:

                product_name = st.session_state.selected_product
                product = Mall_list[product_name]

                st.write("### Existing Product Details")

                st.write("Product Name:", product['name'])
                st.write("Product ID:", product['id'])
                st.write("Quantity:", product['quantity'])
                st.write("Price:", product['price'])

                st.divider()

                with st.form("update_product_form"):
                    new_name=st.text_input('enter new name:',value=product['name'])

                    new_quantity = st.number_input(
                        "Enter new quantity:",
                        min_value=1,
                        value=int(product['quantity']),
                        step=1
                    )

                    new_price_rate = st.number_input(
                        "Enter new price per item:",
                        min_value=1,
                        value=1,
                        step=1
                    )

                    submit = st.form_submit_button("Update Product")

                    if submit:
                        new_price = new_quantity * new_price_rate

                        Mall_list[product_name]['quantity'] = new_quantity
                        Mall_list[product_name]['price'] = new_price
                        Mall_list[product_name]['name'] = new_name


                        save_data()

                        st.success("Product updated successfully!")
                        if st.button("📋 View Products"):
                            st.session_state.menu = "View Products"
                            st.rerun()


main()