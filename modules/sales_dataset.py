

import pandas as pd
from database import connect_db


def get_sales_dataset():

    conn = connect_db()

    query = """
        SELECT
            product_id,
            DATE(transaction_date) AS sale_date,
            SUM(quantity) AS total_sales,
            data_source
        FROM stock_transactions
        WHERE transaction_type = 'OUT'
        AND reason = 'Customer Sale'
        GROUP BY
            product_id,
            DATE(transaction_date),
            data_source
        ORDER BY
            sale_date,
            product_id
    """

    df = pd.read_sql(query, conn)

    conn.close()

    # Convert sale_date into datetime format
    df["sale_date"] = pd.to_datetime(df["sale_date"])

    # Store each product's daily sales separately
    all_products = []

    # Create common date range
    all_dates = pd.date_range(
        start=df["sale_date"].min(),
        end=df["sale_date"].max(),
        freq="D"
    )

    # Process each product
    for product_id, product_data in df.groupby("product_id"):

        # Set sale_date as index
        product_data = product_data.set_index("sale_date")

        # Keep only total_sales column
        product_data = product_data[["total_sales"]]

        # Create continuous daily dates
        product_data = product_data.resample("D").sum()

        # Add common date range
        product_data = product_data.reindex(
            all_dates,
            fill_value=0
        )

        # Add product ID
        product_data["product_id"] = product_id

        # Add data source
        product_data["data_source"] = "COMBINED"

        # Add product data to list
        all_products.append(product_data)

    # Combine all products
    df = pd.concat(all_products)

    # Reset index
    df = df.reset_index()

    # Rename index column
    df = df.rename(columns={"index": "sale_date"})

    # Replace missing sales with zero
    # df["total_sales"] = df["total_sales"].fillna(0)
    # Create experimental dataset
    df_experiment = df.copy()

    # Calculate mean of non-zero sales
    mean_sales = df_experiment.loc[
        df_experiment["total_sales"] > 0,
        "total_sales"
    ].mean()

    # Replace zero sales with mean
    df_experiment["total_sales"] = (
        df_experiment["total_sales"].replace(0, mean_sales)
    )

    # Use experimental dataset for further processing
    df = df_experiment

    # Create date features
    df["day"] = df["sale_date"].dt.day
    df["month"] = df["sale_date"].dt.month
    df["year"] = df["sale_date"].dt.year
    df["day_of_week"] = df["sale_date"].dt.day_of_week

    # Sort data
    df = df.sort_values(
        by=["product_id", "sale_date"]
    )

    # Create lag features
    df["lag_1"] = df.groupby("product_id")["total_sales"].shift(1)
    df["lag_7"] = df.groupby("product_id")["total_sales"].shift(7)
    df["lag_14"] = df.groupby("product_id")["total_sales"].shift(14)

    # Calculate previous 7 days average sales
    df["rolling_mean_7"] = (
        df.groupby("product_id")["total_sales"]
        .transform(
            lambda x: x.shift(1).rolling(window=7).mean()
        )
    )

    # Remove rows with missing lag values
    df = df.dropna(
        subset=["lag_1", "lag_7", "lag_14", "rolling_mean_7"]
    )

    # Create X and y
    X = df.drop(
        columns=["total_sales", "sale_date", "data_source"]
    )

    y = df["total_sales"]

    return X, y, df["sale_date"], df


