
import streamlit as st
from narwhals import Decimal

from inventory import Mall_list, save_data
from database import insert_product,get_all_products,update_product,delete_product
import matplotlib.pyplot as plt
import pandas as pd
from modules.stock_management import update_stock
from modules.stock_ui import stock_management_page,stock_transaction_history_page

from modules.supplier_ui import (
    add_supplier_page,
    view_suppliers_page,
    update_supplier_page,
    delete_supplier_page
)

from modules.purchase_ui import (
    add_purchase_page,
    view_purchases_page,
    purchase_history_page
)

from modules.auth_ui import login_page,register_staff_page


st.set_page_config(
    page_title="Inventory Manager",
    page_icon="📦",
    layout="wide"
)

def go_to_view_products():
    st.session_state.menu = "View Products"

def main():


    # LOGIN PROTECTION

    if not st.session_state.get("logged_in", False):
        login_page()
        return

    # WELCOME MESSAGE

    user = st.session_state["user"]
    #
    # if user["role"] == "ADMIN":
    #     st.markdown("## Welcome Admin")
    # else:
    #     st.markdown(f"## Welcome {user['username']}")

    st.write('')
    st.write('')

    col1, col2, col3 = st.columns([7, 1.5, 1])

    with col1:
        if user["role"] == "ADMIN":
            st.markdown("## Welcome Admin")
        else:
            st.markdown(f"## Welcome {user['username']}")

    with col2:
        if st.button("Sales Prediction", key="sales_prediction_btn"):
            st.session_state["menu"] = "Sales Prediction"
            st.rerun()

    with col3:
        if st.button("Logout", key="header_logout"):
            st.session_state["logged_in"] = False
            st.session_state.pop("user", None)
            st.rerun()


    # HEADER LOGOUT
    # HEADER LOGOUT

    st.markdown("""
        <style>
        .header-logout {
            position: fixed;
            top: 8px;
            right: 75px;
            z-index: 999999;
        }
        </style>
    """, unsafe_allow_html=True)

    # logout_placeholder = st.empty()
    # logout_col1, logout_col2 = st.columns([10,1])
    #
    # with logout_col2:
    #     st.markdown('<div class="header-logout">', unsafe_allow_html=True)
    #
    #     if st.button("Logout", key="header_logout"):
    #         st.session_state["logged_in"] = False
    #         st.session_state.pop("user", None)
    #         st.rerun()

    # HEADER BUTTONS
    # st.write("")  # Add vertical spacing
    # st.write("")

    # logout_col1, logout_col2, logout_col3 = st.columns([8, 1.5, 1])
    #
    # with logout_col2:
    #     if st.button("Sales Prediction", key="sales_prediction_btn"):
    #         st.session_state["menu"] = "Sales Prediction"
    #         st.rerun()
    #
    # with logout_col3:
    #     if st.button("Logout", key="header_logout"):
    #         st.session_state["logged_in"] = False
    #         st.session_state.pop("user", None)
    #         st.rerun()


    # CUSTOM CSS

    st.markdown("""
    <style>

    /* =================================
       MAIN APPLICATION BACKGROUND
    ================================= */

    .stApp {
        background-color: #F4F7FC;
    }

    /* Main content spacing */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }


    /* =================================
       SIDEBAR DESIGN
    ================================= */

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #111827 0%,
            #1E1B4B 55%,
            #312E81 100%
        );
        border-right: 1px solid #3730A3;
    }

    /* Sidebar padding */
    [data-testid="stSidebar"] > div:first-child {
        padding: 25px 18px;
    }

    /* Sidebar title */
    [data-testid="stSidebar"] h1 {
        color: #FFFFFF;
        font-size: 28px;
        font-weight: 800;
        letter-spacing: 0.5px;
    }

    /* Sidebar headings */
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #FFFFFF;
        font-weight: 650;
    }

    /* Sidebar caption */
    [data-testid="stSidebar"] .stCaption {
        color: #A5B4FC;
        letter-spacing: 2px;
        font-size: 10px;
    }

    /* Sidebar text */
    [data-testid="stSidebar"] p {
        color: #CBD5E1;
    }

    /* Sidebar divider */
    [data-testid="stSidebar"] hr {
        border-color: rgba(255,255,255,0.15);
        margin-top: 20px;
        margin-bottom: 20px;
    }


    /* =================================
       SIDEBAR NAVIGATION
    ================================= */

    /* Navigation group */
    [data-testid="stSidebar"] div[role="radiogroup"] {
        gap: 9px;
    }

    /* Navigation labels */
    [data-testid="stSidebar"] div[role="radiogroup"] label {
        background-color: rgba(255,255,255,0.05);
        padding: 12px 14px;
        border-radius: 10px;
        border: 1px solid transparent;
        transition: all 0.25s ease;
    }

    /* Navigation text */
    [data-testid="stSidebar"] div[role="radiogroup"] label p {
        color: #E0E7FF !important;
        font-size: 14px;
        font-weight: 550;
    }

    /* Hover effect */
    [data-testid="stSidebar"] div[role="radiogroup"] label:hover {
        background-color: rgba(129,140,248,0.20);
        border-color: #6366F1;
        transform: translateX(3px);
    }

    /* Selected menu */
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) {
        background: linear-gradient(
            90deg,
            #6366F1,
            #8B5CF6
        );
        border: 1px solid #A5B4FC;
        box-shadow: 0 4px 14px rgba(99,102,241,0.30);
    }

    /* Selected menu text */
    [data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p {
        color: #FFFFFF !important;
        font-weight: 700;
    }


    /* =================================
       MAIN PAGE TITLE
    ================================= */

    .main-title {
        font-size: 32px;
        font-weight: 800;
        color: #172554;
        margin-bottom: 5px;
    }

    .sub-title {
        color: #64748B;
        font-size: 15px;
        margin-bottom: 25px;
    }


    /* =================================
       DASHBOARD METRIC CARDS
    ================================= */

    .metric-card {
        background-color: #FFFFFF;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        box-shadow: 0px 3px 12px rgba(0,0,0,0.04);
        transition: all 0.25s ease;
    }

    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0px 7px 18px rgba(0,0,0,0.08);
    }

    .metric-label {
        color: #64748B;
        font-size: 14px;
        font-weight: 500;
    }
    h3,h1,h2{
    color: #000000 !important;
     }

    .metric-value {
        color: #172554;
        font-size: 28px;
        font-weight: 800;
        margin-top: 8px;
    }


    /* =================================
       BUTTON DESIGN
    ================================= */

    div.stButton > button {
        background: linear-gradient(
            90deg,
            #4F46E5,
            #7C3AED
        );
        color: white;
        border: none;
        border-radius: 9px;
        padding: 10px 18px;
        font-weight: 600;
        transition: all 0.25s ease;
    }

    div.stButton > button:hover {
        background: linear-gradient(
            90deg,
            #4338CA,
            #6D28D9
        );
        color: white;
        transform: translateY(-2px);
        box-shadow: 0 5px 12px rgba(79,70,229,0.25);
    }


    /* =================================
       INPUT FIELDS
    ================================= */

    .stTextInput input,
    .stNumberInput input {
        background-color: #FFFFFF;
        border-radius: 8px;
        border: 1px solid #CBD5E1;
        color: #000000 !important;
    }
    
    /* Placeholder color */
    .stTextInput input::placeholder,
    .stNumberInput input::placeholder {
        color: #000000 !important;
        opacity: 1 !important;
    }
    
    /* Focus effect */
    .stTextInput input:focus,
    .stNumberInput input:focus {
        border-color: #6366F1;
        box-shadow: 0 0 0 2px rgba(99,102,241,0.15);
    }
    
    /* INPUT FIELD LABELS */
    .stTextInput label,
    .stNumberInput label,
    .stTextInput label p,
    .stNumberInput label p,
    [data-testid="stWidgetLabel"] p {
        color: #000000 !important;
        font-weight: 600 !important;
    }
    
    /* INPUT BOX TEXT */
    .stTextInput input,
    .stNumberInput input {
        color: #000000 !important;
}


    /* =================================
       FORMS
    ================================= */

    [data-testid="stForm"] {
        background-color: #FFFFFF;
        padding: 22px;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        box-shadow: 0 3px 12px rgba(0,0,0,0.04);
    }


    /* =================================
       SUBHEADINGS
    ================================= */

    # h1, h2, h3 {
    #     color: #172554;
    #     font-weight: 700;
    # }


    /* =================================
       DATAFRAME
    ================================= */

    [data-testid="stDataFrame"] {
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        overflow: hidden;
    }


    /* =================================
       SUCCESS / ERROR MESSAGES
    ================================= */

    [data-testid="stAlert"] {
        border-radius: 10px;
    }


    /* =================================
       FOOTER / GENERAL
    ================================= */

    footer {
        visibility: hidden;
    }

    #MainMenu {
        visibility: hidden;
    }
    
    /* TOP HEADER DESIGN */

    [data-testid="stHeader"] {
        background: linear-gradient(
            180deg,
            #111827 0%,
            #1E1B4B 55%,
            #312E81 100%
        );
    }
    
    /* HEADER TOOLBAR */
    
    [data-testid="stToolbar"] {
        background: transparent;
    }
    
    /* DEPLOY BUTTON */
    
    [data-testid="stDeployButton"] {
        color: #FFFFFF;
    }
    
    [data-testid="stDeployButton"] button {
        color: #FFFFFF !important;
        border: 1px solid #6366F1;
        background: rgba(255,255,255,0.08);
        border-radius: 8px;
    }
    
    [data-testid="stDeployButton"] button:hover {
        background: rgba(129,140,248,0.25);
        border-color: #A5B4FC;
    }
    
    

    </style>
    """, unsafe_allow_html=True)

    # SIDEBAR
    st.sidebar.markdown("# 📦 Inventory")
    st.sidebar.caption("MANAGEMENT SYSTEM")
    st.sidebar.divider()


    role = st.session_state["user"]["role"]

    if role == "ADMIN":

        menu_options = [
            "Dashboard",
            "Add Product",
            "View Products",
            "Search Product",
            "Update Product",
            "Delete Product",
            "Reports",
            "Stock Management",
            "Supplier",
            "Purchase",
            "Register Staff",
            "Sales Prediction"
        ]

    else:

        menu_options = [
            "Dashboard",
            "View Products",
            "Search Product",
            "Stock Management",
            "Supplier",
            "Purchase",
            "Sales Prediction"
        ]

    # Reset unauthorized previous menu selection
    if st.session_state.get("menu") not in menu_options:
        st.session_state["menu"] = "Dashboard"

    menu = st.sidebar.radio(
        "Navigation",
        menu_options,
        key="menu"
    )

    # menu = st.sidebar.radio(
    #     "MAIN MENU",
    #     [
    #         "Dashboard",
    #         "Add Product",
    #         "View Products",
    #         "Search Product",
    #         "Update Product",
    #         "Delete Product"
    #     ]
    #
    # )

    st.sidebar.divider()
    st.sidebar.caption("Inventory Management v1.0")

    # HEADER
    st.markdown(
        '<div class="main-title">Inventory Dashboard</div>',
        unsafe_allow_html=True
    )
    st.markdown(
        '<div class="sub-title">Manage your products and monitor stock efficiently.</div>',
        unsafe_allow_html=True
    )

    # DASHBOARD
    products = get_all_products()
    if menu == "Dashboard":

        total_products = len(products)

        total_quantity = sum(
            product['quantity'] for product in products
        )

        stock_value = sum(
            product['quantity'] * float(product['price'])
            for product in products
        )

        low_stock = sum(
            1 for product in products
            if product['quantity'] <= 5
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">📦 Total Products</div>
                <div class="metric-value">{total_products}</div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">🛒 Total Quantity</div>
                <div class="metric-value">{total_quantity}</div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">💰 Stock Value</div>
                <div class="metric-value">₹{stock_value:,.0f}</div>
            </div>
            """, unsafe_allow_html=True)

        with col4:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-label">⚠️ Low Stock Items</div>
                <div class="metric-value">{low_stock}</div>
            </div>
            """, unsafe_allow_html=True)

        st.write("")
        st.subheader("Welcome to Inventory Manager 👋")
        st.info("Use the sidebar to add, view, search, update or delete products.")
        st.subheader("📊 Product Quantity Overview")

        if products:

            product_names = [
                product['name'] for product in products
            ]

            quantities = [
                product['quantity'] for product in products
            ]

            chart_data = {
                "Product": product_names,
                "Quantity": quantities
            }

            st.bar_chart(
                chart_data,
                x="Product",
                y="Quantity"
            )

        else:
            st.info("No products available to display.")

        st.subheader("🥧 Stock Distribution")

        if products:
            product_names = [
                product['name'] for product in products
            ]

            quantities = [
                product['quantity'] for product in products
            ]

            pie_data = {
                "Product": product_names,
                "Quantity": quantities
            }

            st.write("Product-wise stock distribution")

            st.vega_lite_chart(
                pie_data,
                {
                    "mark": {"type": "arc", "innerRadius": 0},
                    "encoding": {
                        "theta": {
                            "field": "Quantity",
                            "type": "quantitative"
                        },
                        "color": {
                            "field": "Product",
                            "type": "nominal"
                        },
                        "tooltip": [
                            {"field": "Product", "type": "nominal"},
                            {"field": "Quantity", "type": "quantitative"}
                        ]
                    }
                }
            )
        # Get low stock products
        low_stock_products = [
            product for product in products
            if product['quantity'] <= 5
        ]

        st.write("")

        st.subheader("⚠️ Low Stock Products")

        if low_stock_products:

            low_stock_data = []

            for product in low_stock_products:
                low_stock_data.append({
                    "Product ID": product['id'],
                    "Product Name": product['name'],
                    "Available Quantity": product['quantity'],
                    "Price": float(product['price']),
                    "Stock Status": "Low Stock"
                })

            st.dataframe(
                low_stock_data,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.success("All products have sufficient stock! 🎉")

    elif menu == "Add Product":

        st.subheader("📦 Manage Products")
        st.write("Add a new item to your inventory.")

        if "show_add_form" not in st.session_state:
            st.session_state.show_add_form = False

        if st.button("➕ Add Product"):
            st.session_state.show_add_form = not st.session_state.show_add_form

        if st.session_state.show_add_form:

            st.subheader("Add New Product")

            with st.form("add_product_form"):

                name = st.text_input("Product Name")

                product_id = st.number_input(
                    "Product ID",
                    min_value=1,
                    step=1
                )

                quantity = st.number_input(
                    "Quantity",
                    min_value=0,
                    step=1
                )

                price = st.number_input(
                    "Price per item (₹)",
                    min_value=0.01,
                    step=0.01,
                    format="%.2f"
                )

                submit = st.form_submit_button("Save Product")

                if submit:

                    name = name.strip().lower()

                    if name == "":
                        st.error("Please enter product name!")

                    elif quantity < 0:
                        st.error("Quantity cannot be negative!")

                    elif price <= 0:
                        st.error("Price must be greater than zero!")

                    else:
                        products = get_all_products()

                        if any(name == p['name'].strip().lower() for p in products):
                            st.error("Product name already exists!")

                        elif any(int(product_id) == p['id'] for p in products):
                            st.error("Product ID already exists!")

                        else:

                            success = insert_product(
                                int(product_id),
                                name,
                                int(quantity),
                                float(price)
                            )

                            if success:

                                Mall_list[name] = {
                                    'id': int(product_id),
                                    'name': name,
                                    'quantity': int(quantity),
                                    'price': float(price)
                                }

                                save_data()

                                st.success("Product added successfully!")

                            else:
                                st.error("Failed to add product. Please try again!")



    elif menu == "View Products":
        st.subheader("📋 Available Products")
        if "show_products" not in st.session_state:
            st.session_state.show_products = False
        if st.button("Available Products"):
            st.session_state.show_products = not st.session_state.show_products
        if st.session_state.show_products:
            st.subheader("Available Products")
            products = get_all_products()
            if products:
                product_data = []

                for product in products:
                    product_data.append({
                        "Product ID": product['id'],
                        "Product Name": product['name'],
                        "Quantity": product['quantity'],
                        "Price (₹)": product['price'],
                        "Total Value (₹)": product['quantity'] * product['price']
                    })
                items_per_page = 10

                total_products = len(product_data)

                total_pages = (total_products + items_per_page - 1) // items_per_page

                if "current_page" not in st.session_state:
                    st.session_state.current_page = 1

                # Current page data
                start = (st.session_state.current_page - 1) * items_per_page

                end = start + items_per_page

                page_data = product_data[start:end]

                st.dataframe(
                    page_data,
                    use_container_width=True,
                    hide_index=True
                )

                # Pagination buttons
                col1, col2, col3 = st.columns([1, 2, 1])

                with col1:

                    if st.button("⬅ Previous", disabled=st.session_state.current_page == 1):
                        st.session_state.current_page -= 1

                        st.rerun()

                with col2:

                    st.write(
                        f"Page {st.session_state.current_page} of {total_pages}"
                    )

                with col3:

                    if st.button("Next ➡", disabled=st.session_state.current_page == total_pages):
                        st.session_state.current_page += 1

                        st.rerun()


            else:
                st.warning("No products available in inventory!")

    elif menu == "Search Product":
        st.subheader("🔍 Search Products")
        if "search_products" not in st.session_state:
            st.session_state.search_products = False

        if st.button("Search Products"):
            st.session_state.search_products = not st.session_state.search_products
        if st.session_state.search_products:
            st.subheader("Search Products")
            with st.form("search_product_form"):
                search_query = st.text_input(
                    "Enter Product Name or Product ID:"
                )

                submit = st.form_submit_button("🔍 Search Product")

                if submit:

                    search_query = search_query.strip()

                    if search_query == "":
                        st.warning("Please enter a product name or ID!")

                    else:

                        result = []
                        products = get_all_products()

                        for product in products:

                            if (search_query.lower() in product['name'].lower()
                                    or search_query == str(product['id'])):
                                result.append({
                                    "Product ID": product['id'],
                                    "Product Name": product['name'],
                                    "Quantity": product['quantity'],
                                    "Price (₹)": product['price']
                                })

                        if result:

                            st.success("Product found!")

                            st.dataframe(
                                result,
                                use_container_width=True,
                                hide_index=True
                            )

                        else:

                            st.error("Product not available!")



    elif menu == "Update Product":

        st.subheader("✏️ Update Product")

        if "update_products" not in st.session_state:
            st.session_state.update_products = False

        if "selected_product_id" not in st.session_state:
            st.session_state.selected_product_id = None

        # Toggle Update section

        if st.button("Update Products"):

            st.session_state.update_products = not st.session_state.update_products

            if not st.session_state.update_products:
                st.session_state.selected_product_id = None

        if st.session_state.update_products:
            # Fetch products from MySQL
            products = get_all_products()

            # Search Product

            with st.form("search_update_product_form"):

                search_query = st.text_input(

                    "Enter Product Name or Product ID:"

                )

                search_submit = st.form_submit_button("Find Product")

                if search_submit:

                    search_query = search_query.strip()

                    # Clear previous selection

                    st.session_state.selected_product_id = None

                    if search_query == "":

                        st.warning("Please enter a product name or ID!")


                    else:

                        # product_key = None
                        products = get_all_products()
                        # print(products)

                        for product in products:

                            if (

                                    search_query.lower() == product['name'].lower()

                                    or search_query == str(product['id'])

                            ):
                                # product_key = key
                                st.session_state.selected_product_id = product['id']

                                break

                        if st.session_state.selected_product_id is  None:

                            st.error("Product not available!")

                        # else:
                        #
                        #     st.error("Product not available!")

            # Display selected product

            if st.session_state.selected_product_id is not None:
                product=None

                # product_name = st.session_state.selected_product_key
                for item in products:
                    if item['id'] == st.session_state.selected_product_id:
                        product = item
                        break

                if product is not None:

                    # product = Mall_list[product_name]

                    st.write("### Existing Product Details")
                    st.markdown(f"""
                                            <div style="
                                                color: #000000;
                                                font-size: 16px;
                                                font-weight: 600;
                                                line-height: 2;
                                            ">
                                                Product: {product['name']}<br>
                                                Product ID: {product['id']}<br>
                                                Quantity: {product['quantity']}
                                                Price: ₹{product['price']}
                                            </div>
                                        """, unsafe_allow_html=True)



                    st.divider()
                    with st.form("edit_product_form"):

                        new_name = st.text_input(
                            "Enter New Name:",
                            value=product['name']
                        )

                        new_quantity = st.number_input(
                            "Enter New Quantity:",
                            min_value=1,
                            value=int(product['quantity']),
                            step=1
                        )

                        new_price = st.number_input(
                            "Enter New Price per Item:",
                            min_value=1.0,
                            value=float(product['price']),
                            step=1.0
                        )

                        update_submit = st.form_submit_button("Save Changes")

                        if update_submit:

                            new_name = new_name.strip().lower()

                            if new_name == "":
                                st.warning("Please enter a product name!")

                            elif any(
                                    p['name'].lower() == new_name
                                    and p['id'] != product['id']
                                    for p in products
                            ):
                                st.error("Product name already exists!")

                            else:

                                success = update_product(
                                    product['id'],
                                    new_name,
                                    int(new_quantity),
                                    new_price
                                )
                                if success:

                                    # Find and remove old product using Product ID
                                    for key, item in list(Mall_list.items()):
                                        if item['id'] == product['id']:
                                            del Mall_list[key]
                                            break

                                    # Add updated product to Mall_list
                                    Mall_list[new_name] = {
                                        'id': product['id'],
                                        'name': new_name,
                                        'quantity': int(new_quantity),
                                        'price': float(new_price)
                                    }

                                    # Save updated data into pickle file
                                    save_data()

                                    st.session_state.selected_product_id = None
                                    st.success("Product updated successfully in MySQL and Pickle!")

                                # if success:
                                #     st.session_state.selected_product_id = None
                                #     st.success(
                                #         f"✅ {new_name.title()} updated successfully!"
                                #     )

                                else:
                                    st.error("Unable to update product!")

    elif menu == "Delete Product":

        st.subheader("🗑️ Delete Product")

        if "delete_products" not in st.session_state:
            st.session_state.delete_products = False
        if "searched_product_id" not in st.session_state:
            st.session_state.searched_product_id = None

        if st.button("➖ Delete Product"):
            st.session_state.delete_products = not st.session_state.delete_products
            if not st.session_state.delete_products:
                st.session_state.searched_product_id = None

        if st.session_state.delete_products:

            with st.form("delete_product_form"):

                search_query = st.text_input(

                    "Enter Product Name or Product ID:"

                )

                submit = st.form_submit_button("Search Product")

                if submit:

                    search_query = search_query.strip()

                    if search_query == "":

                        st.warning("Please enter a product name or ID!")


                    else:

                        # product_key = None
                        products = get_all_products()


                        for product in products:

                            if (search_query.lower() == product['name'].lower()

                                    or search_query == str(product['id'])):
                                # product_key = key
                                st.session_state.searched_product_id = product['id']


                                break
                        if st.session_state.searched_product_id is None:
                            st.error("Product not available!")

                        # if product_key is not None:
                        #
                        #     st.session_state.delete_product_key = product_key
                        #
                        #
                        # else:
                        #
                        #     st.error("Product not available!")
                        # Display selected product
        if st.session_state.searched_product_id is not None:
            products = get_all_products()

            selected_product = None

            for product in products:
                if product['id'] == st.session_state.searched_product_id:
                    selected_product = product
                    break

            if selected_product is not None:

                st.markdown(f"""
                                <div style="
                                    color: #000000;
                                    font-size: 16px;
                                    font-weight: 600;
                                    line-height: 2;
                                ">
                                    Product: {selected_product['name']}<br>
                                    Product ID: {selected_product['id']}<br>
                                    Quantity: {selected_product['quantity']}
                                </div>
                            """, unsafe_allow_html=True)

                if st.button("Confirm Delete"):

                    product_id = selected_product['id']
                    deleted_name = selected_product['name']

                    # Delete from MySQL
                    success = delete_product(product_id)

                    if success:

                        # Delete from Mall_list using Product ID
                        for key, item in list(Mall_list.items()):

                            if item['id'] == product_id:
                                del Mall_list[key]
                                break

                        # Save updated data into pickle
                        save_data()

                        st.session_state.searched_product_id = None

                        st.success(
                            f"✅ {deleted_name.title()} deleted successfully!"
                        )

                    else:
                        st.error("Unable to delete product from database!")


    elif menu == "Reports":

        st.subheader("📊 Inventory Reports")

        products = get_all_products()

        if products:

            report_data = []

            for product in products:
                report_data.append({
                    "Product ID": product['id'],
                    "Product Name": product['name'],
                    "Quantity": product['quantity'],
                    "Price": float(product['price']),
                    "Total Value": product['quantity'] * float(product['price'])
                })

            df = pd.DataFrame(report_data)

            st.dataframe(df, use_container_width=True)

            csv = df.to_csv(index=False).encode('utf-8')
            col1, col2,col3,col4,col5 = st.columns(5)

            with col1:

                st.download_button(
                    label="📥 Download CSV Report",
                    data=csv,
                    file_name="inventory_report.csv",
                    mime="text/csv"
                )

            import io
            excel_buffer = io.BytesIO()

            with pd.ExcelWriter(excel_buffer, engine='openpyxl') as writer:
                df.to_excel(writer, index=False, sheet_name='Inventory')

            with col5:

                st.download_button(
                    label="📥 Download Excel Report",
                    data=excel_buffer.getvalue(),
                    file_name="inventory_report.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                )

        else:
            st.info("No products available to generate report.")
    # elif menu == "Stock Management":
    #
    #     stock_management_page()
    #
    # elif menu == "Stock Transaction History":
    #     stock_transaction_history_page()
    elif menu=='Stock Management':
        stock_menu=st.sidebar.radio(
            'Stock Options',
            [
                'Available Stocks',
                'Stock Transaction History'
            ]
        )
        if stock_menu=='Available Stocks':
            stock_management_page()
        elif stock_menu=='Stock Transaction History':
            stock_transaction_history_page()





    # elif menu == "Supplier":
    #
    #     supplier_menu = st.sidebar.radio(
    #         "Supplier Options",
    #         [
    #             "Add Supplier",
    #             "View Suppliers",
    #             "Update Supplier",
    #             "Delete Supplier"
    #         ]
    #     )
    #
    #     if supplier_menu == "Add Supplier":
    #         add_supplier_page()
    #
    #     elif supplier_menu == "View Suppliers":
    #         view_suppliers_page()
    #
    #     elif supplier_menu == "Update Supplier":
    #         update_supplier_page()
    #
    #     elif supplier_menu == "Delete Supplier":
    #         delete_supplier_page()


    elif menu == "Supplier":

        role = st.session_state["user"]["role"]

        if role == "ADMIN":
            supplier_options = [
                "Add Supplier",
                "View Suppliers",
                "Update Supplier",
                "Delete Supplier"
            ]
        else:
            supplier_options = [
                "Add Supplier",
                "View Suppliers",
                "Update Supplier"
            ]

        supplier_menu = st.sidebar.radio(
            "Supplier Options",
            supplier_options
        )

        if supplier_menu == "Add Supplier":
            add_supplier_page()

        elif supplier_menu == "View Suppliers":
            view_suppliers_page()

        elif supplier_menu == "Update Supplier":
            update_supplier_page()

        elif supplier_menu == "Delete Supplier":
            delete_supplier_page()



    elif menu == "Purchase":

        purchase_menu = st.sidebar.radio(
            "Purchase Options",
            [
                "Add Purchase",
                "View Purchases",
                "Purchase History"
            ]
        )

        if purchase_menu == "Add Purchase":
            add_purchase_page()

        elif purchase_menu == "View Purchases":
            view_purchases_page()

        elif purchase_menu == "Purchase History":
            purchase_history_page()

    elif menu == "Register Staff":

        if st.session_state["user"]["role"] == "ADMIN":
            register_staff_page()

        else:
            st.error("Access denied! Admin only.")

    elif menu == "Sales Prediction":
        from modules.sales_prediction_ui import sales_prediction_page
        sales_prediction_page()

# report_data=[{},{},{}]
#dateframe used to change in table format
if __name__ == "__main__":
    main()
