
import streamlit as st

from modules.purchase_management import (
    add_purchase,
    get_all_purchases
)

from database import get_all_products
from modules.supplier_management import get_all_suppliers



# def add_purchase_page():
#
#     st.subheader("Add New Purchase")
#
#     suppliers = get_all_suppliers()
#     products = get_all_products()
#
#     if not suppliers:
#         st.warning("No suppliers available. Please add a supplier first.")
#         return
#
#     if not products:
#         st.warning("No products available. Please add a product first.")
#         return
#     st.write("Suppliers:", suppliers)
#     st.write("Products:", products)
#
#     with st.form("add_purchase_form"):
#
#         supplier = st.selectbox(
#             "Select Supplier",
#             suppliers,
#             format_func=lambda x: x['supplier_name']
#         )
#
#         product = st.selectbox(
#             "Select Product",
#             products,
#             format_func=lambda x: x['name']
#         )
#
#         quantity = st.number_input(
#             "Purchase Quantity",
#             min_value=1,
#             step=1
#         )
#
#         unit_price = st.number_input(
#             "Purchase Unit Price",
#             min_value=0.01,
#             step=1.0,
#             format="%.2f"
#         )
#
#         total_amount = quantity * unit_price
#
#         st.write(f"**Total Amount: ₹{total_amount:.2f}**")
#
#         submit = st.form_submit_button("Save Purchase")
#
#         if submit:
#
#             success, message = add_purchase(
#                 supplier['supplier_id'],
#                 product['id'],
#                 quantity,
#                 unit_price
#             )
#
#             if success:
#                 st.success(message)
#                 st.rerun()
#
#             else:
#                 st.error(message)


def add_purchase_page():

    st.subheader("Add New Purchase")
    if "purchase_success" in st.session_state:
        st.success(st.session_state["purchase_success"])
        del st.session_state["purchase_success"]

    suppliers = get_all_suppliers()
    products = get_all_products()

    if not suppliers:
        st.warning("Please add a supplier first.")
        return

    if not products:
        st.warning("Please add a product first.")
        return

    # Supplier dropdown
    supplier_options = []

    for supplier in suppliers:
        supplier_options.append(
            f"{supplier['supplier_name']} (ID: {supplier['supplier_id']})"
        )

    # Product dropdown
    product_options = []

    for product in products:
        product_options.append(
            f"{product['name']} (ID: {product['id']})"
        )

    with st.form("add_purchase_form"):

        selected_supplier = st.selectbox(
            "Select Supplier",
            supplier_options
        )

        selected_product = st.selectbox(
            "Select Product",
            product_options
        )

        quantity = st.number_input(
            "Purchase Quantity",
            min_value=1,
            step=1
        )

        unit_price = st.number_input(
            "Purchase Unit Price",
            min_value=0.01,
            step=1.0,
            format="%.2f"
        )

        total_amount = quantity * unit_price

        st.write(f"**Total Amount: ₹{total_amount:.2f}**")

        submit = st.form_submit_button("Save Purchase")

        if submit:

            # Find selected supplier ID
            supplier_id = None

            for supplier in suppliers:
                if selected_supplier == f"{supplier['supplier_name']} (ID: {supplier['supplier_id']})":
                    supplier_id = supplier['supplier_id']
                    break

            # Find selected product ID
            product_id = None

            for product in products:
                if selected_product == f"{product['name']} (ID: {product['id']})":
                    product_id = product['id']
                    break

            success, message = add_purchase(
                supplier_id,
                product_id,
                quantity,
                unit_price
            )

            if success:
                st.session_state["purchase_success"] = message
                st.rerun()

            else:
                st.error(message)

            # if success:
            #     st.success(message)
            #     st.rerun()
            #
            # else:
            #     st.error(message)




def view_purchases_page():

    st.subheader("Purchase Records")

    purchases = get_all_purchases()

    if purchases:

        import pandas as pd

        df = pd.DataFrame(purchases)

        df = df.rename(columns={
            "purchase_id": "Purchase ID",
            "supplier_id": "Supplier ID",
            "supplier_name": "Supplier Name",
            "product_id": "Product ID",
            "product_name": "Product Name",
            "quantity": "Quantity",
            "unit_price": "Unit Price",
            "total_amount": "Total Amount",
            "purchase_date": "Purchase Date"
        })

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No purchase records found.")




def purchase_history_page():

    import pandas as pd

    st.subheader("Purchase History")

    purchases = get_all_purchases()

    if not purchases:
        st.info("No purchase records found.")
        return

    df = pd.DataFrame(purchases)

    # Supplier Filter
    supplier_names = ["All Suppliers"] + list(
        df["supplier_name"].unique()
    )

    selected_supplier = st.selectbox(
        "Select Supplier",
        supplier_names
    )

    # Date Filter
    # df["purchase_date"] = pd.to_datetime(df["purchase_date"])
    #
    # from_date, to_date = st.date_input(
    #     "Select Purchase Date Range",
    #     value=(
    #         df["purchase_date"].min().date(),
    #         df["purchase_date"].max().date()
    #     )
    # )

    # Date Filter

    min_date = df["purchase_date"].min().date()
    max_date = df["purchase_date"].max().date()

    col1, col2 = st.columns(2)

    with col1:
        from_date = st.date_input(
            "From Date",
            value=min_date
        )

    with col2:
        to_date = st.date_input(
            "To Date",
            value=max_date
        )

    # Validate Date Range

    if from_date > to_date:
        st.warning("From Date cannot be greater than To Date!")
        return

    # Apply Filters
    filtered_df = df.copy()

    if selected_supplier != "All Suppliers":
        filtered_df = filtered_df[
            filtered_df["supplier_name"] == selected_supplier
        ]

    filtered_df = filtered_df[
        (filtered_df["purchase_date"].dt.date >= from_date) &
        (filtered_df["purchase_date"].dt.date <= to_date)
    ]

    if not filtered_df.empty:

        st.dataframe(
            filtered_df,
            use_container_width=True,
            hide_index=True
        )

        st.write(
            f"**Total Purchase Amount: ₹{filtered_df['total_amount'].sum():,.2f}**"
        )

    else:
        st.info("No purchases found for the selected filters.")


