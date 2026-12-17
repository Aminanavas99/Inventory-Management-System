# Inventory Management System with Sales Demand Prediction

A Python-based Inventory Management System developed using **Streamlit and MySQL**, with an integrated Machine Learning module for sales demand prediction.

## Project Overview

This application helps manage inventory operations, including products, stock transactions, suppliers, and purchases. It also includes a Machine Learning module to predict the next day's sales quantity for selected products.

## Features

- **Dashboard:** Overview of products, stock quantity, stock value, and low-stock items.
- **Product Management:** Add, view, search, update, and delete products.
- **Stock Management:** Track stock IN and OUT transactions with reasons.
- **Supplier Management:** Add, view, update, and delete supplier details.
- **Purchase Management:** Manage purchase records and view purchase history.
- **Reports:** Generate and export inventory reports.
- **Authentication:** Login and user role management.
- **Sales Demand Prediction:** Predict the next day's sales quantity using a Machine Learning model.

## Machine Learning

A Decision Tree Regression model is used to predict the next day's sales quantity based on historical sales data.

**Workflow:**
1. Retrieve sales data from the MySQL database.
2. Prepare and preprocess the dataset.
3. Split the data into training and testing sets based on time.
4. Train the Decision Tree Regression model.
5. Generate next-day sales predictions for products.

The prediction module is an experimental project feature and has not been validated for production use.

## Technologies Used

- Python
- Streamlit
- MySQL
- Pandas
- NumPy
- Scikit-learn
- Matplotlib / Plotly (where used)
- Python-dotenv
- Git and GitHub

## Project Structure

```text
InventoryManagementSystem/
│
├── app.py
├── database.py
├── inventory.py
├── sales_prediction.py
├── demo.py
├── requirements.txt
│
├── modules/
│   ├── auth_ui.py
│   ├── authentication.py
│   ├── generate_sample_data.py
│   ├── purchase_management.py
│   ├── purchase_ui.py
│   ├── sales_dataset.py
│   ├── sales_prediction_ui.py
│   ├── stock_management.py
│   ├── stock_ui.py
│   ├── supplier_management.py
│   └── supplier_ui.py
│
└── .gitignore
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Aminanavas99/Inventory-Management-System.git
```

### 2. Navigate to the Project Folder

```bash
cd Inventory-Management-System
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure MySQL Database

Create the required MySQL database and tables.

Create a `.env` file in the project root directory and configure your database credentials:

```env
DB_HOST=localhost
DB_USER=your_username
DB_PASSWORD=your_password
DB_NAME=inventory
```

Replace the example values with your own MySQL configuration.

### 6. Run the Application

```bash
streamlit run app.py
```

## Future Improvements

- Improve sales prediction accuracy using additional historical data.
- Explore other regression algorithms.
- Enhance reporting and analytics features.
- Deploy the application online.

## Author

**Amina Navas**

GitHub: https://github.com/Aminanavas99