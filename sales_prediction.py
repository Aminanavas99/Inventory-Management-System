
import pandas as pd

from modules.sales_dataset import get_sales_dataset

from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import make_column_transformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_percentage_error
from sklearn.metrics import r2_score

from database import connect_db


# --------------------------------
# GET DATASET
# --------------------------------

X, y, dates, df = get_sales_dataset()


# --------------------------------
# TRAIN TEST SPLIT
# --------------------------------

# Get unique dates
unique_dates = dates.sort_values().unique()

# Find 80% of dates
split_index = int(len(unique_dates) * 0.80)

# Select training and testing dates
train_dates = unique_dates[:split_index]
test_dates = unique_dates[split_index:]

# Split data based on dates
train_data = dates.isin(train_dates)
test_data = dates.isin(test_dates)

# Training data
x_train = X.loc[train_data]
y_train = y.loc[train_data]

# Testing data
x_test = X.loc[test_data]
y_test = y.loc[test_data]


print("X Train:", x_train.shape)
print("X Test:", x_test.shape)

print("Training Date Range:")
print(train_dates.min(), "to", train_dates.max())

print("Testing Date Range:")
print(test_dates.min(), "to", test_dates.max())


# --------------------------------
# CREATE COLUMN TRANSFORMER
# --------------------------------

encode = make_column_transformer(
    (OneHotEncoder(handle_unknown="ignore"), ["product_id"]),
    remainder="passthrough"
)


# --------------------------------
# CREATE MACHINE LEARNING PIPELINE
# --------------------------------

# model = Pipeline(steps=[
#     ("preprocessor", encode),
#     ("regressor", RandomForestRegressor(
#         n_estimators=200,
#         random_state=42,
#         max_depth=10,
#         min_samples_split=10,
#         max_features="sqrt"
#     ))
# ])
#
#
# # --------------------------------
# # TRAIN MODEL
# # --------------------------------
#
# model.fit(x_train, y_train)
#
#
# # --------------------------------
# # TEST DATA PREDICTION
# # --------------------------------
#
# y_pred = model.predict(x_test)


# --------------------------------
# MODEL EVALUATION
# --------------------------------
#
# mae = mean_absolute_error(y_test, y_pred)
#
# mse = mean_squared_error(y_test, y_pred)
#
# rmse = mse ** 0.5
# mape = mean_absolute_percentage_error(y_test, y_pred) * 100
#
#
# print("---------------------------------")
# print("MODEL EVALUATION")
#
# print("MAE:", mae)
# print("MSE:", mse)
# print("RMSE:", rmse)
# print("MAPE:", mape, "%")
# # MAPE for non-zero actual sales
#
# non_zero = y_test > 0
#
# mape = mean_absolute_percentage_error(
#     y_test[non_zero],
#     y_pred[non_zero]
# ) * 100
#
# print("MAPE (Non-zero actual sales):", mape, "%")
# print('if mape is 0.10 ten the r2score is 90%')
#
# r2 = r2_score(y_test, y_pred)
#
# print("R2 Score:", r2)

# ----------------------models need to add here------------------


# print("---------------Gradient boosting------------------")
#
# from sklearn.ensemble import GradientBoostingRegressor
#
# # GRADIENT BOOSTING MODEL
#
# gb_model = Pipeline(steps=[
#     ("preprocessor", make_column_transformer(
#         (OneHotEncoder(handle_unknown="ignore"), ["product_id"]),
#         remainder="passthrough"
#     )),
#     ("regressor", GradientBoostingRegressor(
#         n_estimators=100,
#         learning_rate=0.05,
#         max_depth=3,
#         random_state=42
#     ))
# ])
#
# # TRAIN MODEL
# gb_model.fit(x_train, y_train)
#
# # PREDICTION
# gb_pred = gb_model.predict(x_test)
#
# # EVALUATION
# gb_mae = mean_absolute_error(y_test, gb_pred)
# gb_mse = mean_squared_error(y_test, gb_pred)
# gb_rmse = gb_mse ** 0.5
# gb_mape = mean_absolute_percentage_error(y_test, gb_pred) * 100
# gb_r2 = r2_score(y_test, gb_pred)

# print("\n---------------------------------")
# print("GRADIENT BOOSTING EVALUATION")
# print("MAE:", gb_mae)
# print("MSE:", gb_mse)
# print("RMSE:", gb_rmse)
# print("MAPE:", gb_mape, "%")
# print("R2 Score:", gb_r2)

print("------------DECISION TREE---------------------")

from sklearn.tree import DecisionTreeRegressor

# DECISION TREE MODEL

dt_model = Pipeline(steps=[
    ("preprocessor", make_column_transformer(
        (OneHotEncoder(handle_unknown="ignore"), ["product_id"]),
        remainder="passthrough"
    )),
    ("regressor", DecisionTreeRegressor(
        max_depth=5,
        min_samples_split=10,
        min_samples_leaf=2,
        random_state=42
    ))
])

# TRAIN MODEL
dt_model.fit(x_train, y_train)

# PREDICTION
dt_pred = dt_model.predict(x_test)

print("Unique Prediction Values:")
print(pd.Series(dt_pred).round(2).value_counts())

# EVALUATION
dt_mae = mean_absolute_error(y_test, dt_pred)
dt_mse = mean_squared_error(y_test, dt_pred)
dt_rmse = dt_mse ** 0.5
dt_mape = mean_absolute_percentage_error(y_test, dt_pred) * 100
dt_r2 = r2_score(y_test, dt_pred)

print("\n---------------------------------")
print("DECISION TREE EVALUATION")
print("MAE:", dt_mae)
print("MSE:", dt_mse)
print("RMSE:", dt_rmse)
print("MAPE:", dt_mape, "%")
print("R2 Score:", dt_r2)
print("---------------------------------")




# --------------------------------
# NEXT DAY SALES PREDICTION
# --------------------------------

# Get latest available date
latest_date = df["sale_date"].max()

# Get next date
next_date = latest_date + pd.Timedelta(days=1)

print("---------------------------------")
print("Latest Date:", latest_date)
print("Prediction Date:", next_date)


# Store prediction features
prediction_data = []

# Process each product
for product_id, product_data in df.groupby("product_id"):

    # Sort product data by date
    product_data = product_data.sort_values("sale_date")

    # Get sales history
    sales = product_data["total_sales"]

    # Create next-day features
    new_row = {
        "product_id": product_id,
        "day": next_date.day,
        "month": next_date.month,
        "year": next_date.year,
        "day_of_week": next_date.day_of_week,
        "lag_1": sales.iloc[-1],
        "lag_7": sales.iloc[-7],
        "lag_14": sales.iloc[-14],
        "rolling_mean_7": sales.tail(7).mean()
    }

    # Add product data
    prediction_data.append(new_row)


# Convert list into DataFrame
prediction_df = pd.DataFrame(prediction_data)


print("---------------------------------")
print("PREDICTION FEATURES")

print(prediction_df.head())


# --------------------------------
# PREDICT NEXT DAY SALES
# --------------------------------

# predicted_quantity = model.predict(prediction_df)
predicted_quantity = dt_model.predict(prediction_df)
print("Raw Decision Tree Predictions:")
print(predicted_quantity)

# Add predictions
prediction_df["predicted_quantity"] = predicted_quantity

# Avoid negative predictions and round values
prediction_df["predicted_quantity"] = (
    prediction_df["predicted_quantity"]
    .clip(lower=0)
    # .round(0)
    .astype(int)
)


print("---------------------------------")
print("NEXT DAY SALES PREDICTION")



# GET PRODUCT NAMES FROM DATABASE

conn = connect_db()

products_query = """
    SELECT
        id AS product_id,
        name AS product_name
    FROM products
"""

products_df = pd.read_sql(products_query, conn)

conn.close()

# COMBINE PRODUCT NAMES WITH PREDICTIONS

prediction_result = prediction_df.merge(
    products_df,
    on="product_id",
    how="left"
)

print("---------------------------------")
print("NEXT DAY SALES PREDICTION")
print(prediction_result[
    ["product_id", "product_name", "predicted_quantity"]
])







