
# Product dropdown
# Current stock display
# Stock In / Stock Out selection
# Quantity input
# Reason selection
# Submit button
# Success / error messages

import streamlit as st
from database import get_all_products
from modules.stock_management import update_stock, get_stock_transactions
import pandas as pd
from io import BytesIO


def stock_management_page():

    st.subheader("📦 Stock Management")
    st.write("Manage stock inflow and outflow.")

    products = get_all_products()

    if not products:
        st.info("No products available.")
        return

    product_names = [product['name'] for product in products]

    selected_product = st.selectbox(
        "Select Product",
        product_names
    )

    product = next(
        p for p in products
        if p['name'] == selected_product
    )

    # st.metric(
    #     "Current Available Stock",
    #     product['quantity']
    # )
    st.markdown(
        f"""
        <div style="
            background-color: #E8F3FF;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 15px;
        ">
            <p style="color: #245A8D; font-size: 16px; margin: 0;">
                Current Available Stock
            </p>
            <h2 style="color: #123B5D; margin: 5px 0 0 0;">
                {product['quantity']}
            </h2>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.form("stock_management_form"):

        reason = st.selectbox(
            "Reason",
            [
                "New Purchase",
                "Customer Sale",
                "Damaged",
                "Returned",
                "Other"
            ]
        )


        if reason in ["New Purchase", "Returned"]:
            transaction_type = "IN"
            st.info("📥 Stock In")

        elif reason in ["Customer Sale", "Damaged"]:
            transaction_type = "OUT"
            st.warning("📤 Stock Out")

        else:
            transaction_type = st.radio(
                "Select Transaction Type",
                ["IN", "OUT"],
                index=None,
                horizontal=True,
                format_func=lambda x: "Stock In" if x == "IN" else "Stock Out"
            )

        quantity = st.number_input(
            "Quantity",
            min_value=1,
            step=1
        )

        submit = st.form_submit_button("Submit Transaction")

        if submit:
            success, message = update_stock(
                product['id'],
                transaction_type,
                int(quantity),
                reason
            )

            if success:
                st.success(message)
                st.rerun()
            else:
                st.error(message)




# def stock_transaction_history_page():
#
#     st.subheader("📜 Stock Transaction History")
#     st.write("View all stock movements.")
#
#     transactions = get_stock_transactions()
#
#     if transactions:
#
#         # Product filter
#         product_options = {}
#
#         for transaction in transactions:
#             product_id = transaction['product_id']
#             product_name = transaction['product_name']
#
#             product_options[f"{product_name} (ID: {product_id})"] = product_id
#
#         filter_options = ["All Products"] + list(product_options.keys())
#
#         selected_product = st.selectbox(
#             "Filter by Product",
#             filter_options
#         )
#
#         # Date filter
#         transaction_dates = [
#             transaction['transaction_date'].date()
#             for transaction in transactions
#         ]
#
#         min_date = min(transaction_dates)
#         max_date = max(transaction_dates)
#
#         col1, col2 = st.columns(2)
#
#         with col1:
#             from_date = st.date_input(
#                 "From Date",
#                 value=min_date,
#                 min_value=min_date,
#                 max_value=max_date
#             )
#
#         with col2:
#             to_date = st.date_input(
#                 "To Date",
#                 value=max_date,
#                 min_value=min_date,
#                 max_value=max_date
#             )
#
#         # Apply filters
#         if from_date > to_date:
#             st.error("From Date cannot be later than To Date!")
#             return
#
#         filtered_transactions = []
#
#         for transaction in transactions:
#
#             transaction_date = transaction['transaction_date'].date()
#
#             # Product condition
#             product_match = (
#                 selected_product == "All Products"
#                 or transaction['product_id'] == product_options[selected_product]
#             )
#
#             # Date condition
#             date_match = from_date <= transaction_date <= to_date
#
#             if product_match and date_match:
#                 filtered_transactions.append(transaction)
#
#         # Transaction type display
#         for transaction in filtered_transactions:
#             if transaction['transaction_type'] == "IN":
#                 transaction['transaction_type'] = "🟢 Stock In"
#             else:
#                 transaction['transaction_type'] = "🔴 Stock Out"
#
#         if filtered_transactions:
#             st.dataframe(
#                 filtered_transactions,
#                 use_container_width=True,
#                 hide_index=True
#             )
#         else:
#             st.info("No transactions found for the selected filters.")
#
#     else:
#         st.info("No stock transactions found.")



def stock_transaction_history_page():

    st.subheader("📜 Stock Transaction History")
    st.write("View all stock movements.")

    transactions = get_stock_transactions()

    if transactions:

        # Product filter
        product_options = {}

        for transaction in transactions:
            product_id = transaction['product_id']
            product_name = transaction['product_name']

            product_options[f"{product_name} (ID: {product_id})"] = product_id

        filter_options = ["All Products"] + list(product_options.keys())

        selected_product = st.selectbox(
            "Filter by Product",
            filter_options
        )

        # Search
        search_text = st.text_input(
            "🔍 Search by Product Name or Product ID",
            placeholder="Enter product name or ID..."
        )

        # Date filter
        transaction_dates = [
            transaction['transaction_date'].date()
            for transaction in transactions
        ]

        min_date = min(transaction_dates)
        max_date = max(transaction_dates)

        col1, col2 = st.columns(2)

        with col1:
            from_date = st.date_input(
                "From Date",
                value=min_date,
                min_value=min_date,
                max_value=max_date
            )

        with col2:
            to_date = st.date_input(
                "To Date",
                value=max_date,
                min_value=min_date,
                max_value=max_date
            )

        # Validate dates
        if from_date > to_date:
            st.error("From Date cannot be later than To Date!")
            return

        # Apply all filters
        filtered_transactions = []

        for transaction in transactions:

            transaction_date = transaction['transaction_date'].date()

            # Product filter condition
            product_match = (
                selected_product == "All Products"
                or transaction['product_id'] == product_options[selected_product]
            )

            # Date filter condition
            date_match = from_date <= transaction_date <= to_date

            # Search condition
            search_match = (
                search_text.strip() == ""
                or search_text.lower() in transaction['product_name'].lower()
                or search_text in str(transaction['product_id'])
            )

            if product_match and date_match and search_match:
                filtered_transactions.append(transaction)

        # Display transaction type
        for transaction in filtered_transactions:
            if transaction['transaction_type'] == "IN":
                transaction['transaction_type'] = "🟢 Stock In"
            else:
                transaction['transaction_type'] = "🔴 Stock Out"

        if filtered_transactions:

            # Display transaction history
            st.dataframe(
                filtered_transactions,
                use_container_width=True,
                hide_index=True
            )

            # Convert transactions into DataFrame
            df = pd.DataFrame(filtered_transactions)

            # Convert to CSV
            csv_data = df.to_csv(index=False).encode("utf-8-sig")

            # Convert to Excel
            excel_buffer = BytesIO()

            with pd.ExcelWriter(excel_buffer, engine="openpyxl") as writer:
                df.to_excel(writer, index=False, sheet_name="Stock History")

            # Export buttons
            col1, col2 = st.columns(2)

            with col1:
                st.download_button(
                    label="📥 Download CSV",
                    data=csv_data,
                    file_name="stock_transaction_history.csv",
                    mime="text/csv",
                    use_container_width=True
                )

            with col2:
                st.download_button(
                    label="📊 Download Excel",
                    data=excel_buffer.getvalue(),
                    file_name="stock_transaction_history.xlsx",
                    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )

            # st.dataframe(
            #     filtered_transactions,
            #     use_container_width=True,
            #     hide_index=True
            # )
        else:
            st.info("No transactions found for the selected filters.")

    else:
        st.info("No stock transactions found.")




