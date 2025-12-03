import pandas as pd
def load_data(file_path: str):
# Load Data from the CSV File sales_data_raw.csv
    data = pd.read_csv(file_path)
    return data
def clean_column_names(sales_data):
# Clean column names by standardizing thme to lowercase and replacing spaces with underscores
    sales_data.columns = sales_data.columns.str.lower().str.replace(' ', '_')
    return sales_data
def handle_missing_values(sales_data):
    # Handle missing prices and quantities by dropping them from the dataset
    sales_data = sales_data.dropna(subset=['price', 'quantity'])
    return sales_data
def remove_invalid_rows(sales_data):
    # remove rows with negative prices or quantities 
    sales_data = sales_data[(sales_data['price'] >= 0) & (sales_data['quantity'] >= 0)]
    return sales_data

