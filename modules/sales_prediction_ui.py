


import streamlit as st
import pandas as pd
from database import connect_db

# def sales_prediction_page():
#
#     st.title("Sales Demand Prediction")
#
#     st.caption(
#         "Predict the next day's product demand using the Decision Tree model."
#     )
#
#
#
#     # Import prediction results
#     import sales_prediction
#
#     prediction_result = sales_prediction.prediction_result
#     next_date = sales_prediction.next_date
#
#     st.divider()
#
#     st.subheader("Search Product")
#
#     product_options = prediction_result["product_name"].dropna().unique()
#
#     selected_product = st.selectbox(
#         "Select Product",
#         product_options
#     )
#
#     # GET SELECTED PRODUCT DETAILS
#
#     selected_data = prediction_result[
#         prediction_result["product_name"] == selected_product
#         ]
#
#     product_id = selected_data.iloc[0]["product_id"]
#
#     # TODAY'S SALES
#     today_sales = get_today_sales(product_id)
#
#     # NEXT DAY PREDICTION
#     predicted_quantity = selected_data.iloc[0]["predicted_quantity"]
#
#     # DISPLAY RESULTS
#
#     st.divider()
#
#     st.subheader(selected_product)
#
#     col1, col2 = st.columns(2)
#
#     with col1:
#         st.metric(
#             label="Today's Sales",
#             value=today_sales
#         )
#
#     with col2:
#         st.metric(
#             label="Next Day Prediction",
#             value=predicted_quantity
#         )
#
#     # Prediction date
#     st.subheader("Next Day Prediction")
#
#     # st.write("Prediction Date:", next_date.strftime("%d-%m-%Y"))
#     st.markdown(
#         f'<p style="color: black;">Prediction Date: {next_date.strftime("%d-%m-%Y")}</p>',
#         unsafe_allow_html=True
#     )
#
#     # Total products
#     total_products = len(prediction_result)
#
#     # st.metric(
#     #     label="Total Products Predicted",
#     #     value=total_products
#     # )
#     st.markdown(
#         f"""
#         <div style="color: black;">
#             <p>Total Products Predicted</p>
#             <h2 style="color: black;">{total_products}</h2>
#         </div>
#         """,
#         unsafe_allow_html=True
#     )
#
#     st.divider()
#
#     # Product-wise prediction
#     st.subheader("Product-wise Predicted Quantity")
#
#     display_df = prediction_result[
#         ["product_id", "product_name", "predicted_quantity"]
#     ]
#
#     st.dataframe(
#         display_df,
#         use_container_width=True,
#         hide_index=True
#     )
#
#     # CSV Download
#     csv = display_df.to_csv(index=False).encode("utf-8")
#
#     st.download_button(
#         label="Download Prediction Report",
#         data=csv,
#         file_name="sales_prediction_report.csv",
#         mime="text/csv"
#     )



import streamlit as st
import pandas as pd

from database import connect_db


# --------------------------------
# GET TODAY'S SALES
# --------------------------------

def get_today_sales(product_id):

    conn = connect_db()

    query = """
        SELECT COALESCE(SUM(quantity), 0) AS today_sales
        FROM stock_transactions
        WHERE product_id = %s
        AND transaction_type = 'OUT'
        AND reason = 'Customer Sale'
        AND DATE(transaction_date) = CURDATE()
    """

    result = pd.read_sql(query, conn, params=(product_id,))

    conn.close()

    return int(result.iloc[0]["today_sales"])


# --------------------------------
# SALES PREDICTION PAGE
# --------------------------------

def sales_prediction_page():

    st.title("Sales Demand Prediction")

    st.caption(
        "Predict the next day's product demand using the Decision Tree model."
    )

    # Import prediction results
    import sales_prediction

    prediction_result = sales_prediction.prediction_result
    next_date = sales_prediction.next_date

    st.divider()

    # PRODUCT SEARCH

    st.subheader("Search Product")

    product_options = prediction_result["product_name"].dropna().unique()

    selected_product = st.selectbox(
        "Select Product",
        product_options
    )

    # GET SELECTED PRODUCT DETAILS

    selected_data = prediction_result[
        prediction_result["product_name"] == selected_product
    ]

    product_id = int(selected_data.iloc[0]["product_id"])

    # TODAY'S SALES
    today_sales = get_today_sales(product_id)

    # NEXT DAY PREDICTION
    predicted_quantity = selected_data.iloc[0]["predicted_quantity"]

    # DISPLAY RESULTS

    st.divider()

    st.subheader(selected_product)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
                f"""
                <div style="color: black;">
                    <p>Today's Sales</p>
                    <h2 style="color: black;">{today_sales}</h2>
                </div>
                """,
                unsafe_allow_html=True
            )
    #     st.metric(
    #         label="Today's Sales",
    #         value=today_sales
    #     )

    with col2:
        st.markdown(
            f"""
                       <div style="color: black;">
                           <p>Next Day Prediction</p>
                           <h2 style="color: black;">{predicted_quantity}</h2>
                       </div>
                       """,
            unsafe_allow_html=True
        )
        # st.metric(
        #     label="Next Day Prediction",
        #     value=predicted_quantity
        # )

    # PREDICTION DATE

    st.markdown(
        f'<p style="color: black;">Prediction Date: {next_date.strftime("%d-%m-%Y")}</p>',
        unsafe_allow_html=True
    )





def get_today_sales(product_id):

    conn = connect_db()

    query = """
        SELECT COALESCE(SUM(quantity), 0) AS today_sales
        FROM stock_transactions
        WHERE product_id = %s
        AND transaction_type = 'OUT'
        AND reason = 'Customer Sale'
        AND DATE(transaction_date) = CURDATE()
    """

    result = pd.read_sql(query, conn, params=(product_id,))

    conn.close()

    return int(result.iloc[0]["today_sales"])
