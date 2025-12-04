# This script cleans the sales data by performing various data cleaning operations such as loading data, cleaning column names, text fields, converting data types, handling missing values, and removing invalid rows.
import pandas as pd
def load_data(file_path: str):
# Load Data from the CSV File sales_data_raw.csv
    data = pd.read_csv(file_path)
    return data
def clean_column_names(sales_data):
# Clean column names by standardizing them to lowercase and replacing spaces with underscores
    sales_data.columns = (sales_data.columns.str.strip().str.lower().str.replace(' ', '_'))
    return sales_data
def clean_text_fields(sales_data):
# Clean text fields by removing quotes, trimming whitespace, converting to lowercase, and replacing spaces with underscores
    for column in [ 'prodname', 'category']:
        sales_data[column] = sales_data[column].astype(str).str.replace('"', '', regex=False).str.strip().str.lower().str.replace(r'\s+', ' ', regex=True).str.replace(' ', '_')
        sales_data['date_sold'] = sales_data['date_sold'].astype(str).str.strip()
    return sales_data
def convert_data_types(sales_data):
# Convert data types for price and qty columns to numeric
    sales_data['price'] = pd.to_numeric(sales_data['price'], errors='coerce')
    sales_data['qty'] = pd.to_numeric(sales_data['qty'], errors='coerce')
    return sales_data
def handle_missing_values(sales_data):
# Handle missing prices, quantities, and date sold by dropping them from the dataset
    sales_data = sales_data.dropna(subset=['price', 'qty', 'date_sold'])
    return sales_data
def remove_invalid_rows(sales_data):
# remove rows with negative prices, quantities, or empty date_sold fields, and remove duplicates
    sales_data = sales_data[(sales_data['price'] >= 0) & (sales_data['qty'] > 0) & (sales_data['date_sold'] != '')]
    sales_data = sales_data.drop_duplicates()
    return sales_data
# Calls the functions in sequence to clean the sales data
if __name__ == "__main__":
    raw_sales_data = "data/raw/sales_data_raw.csv"
    cleaned_sales_data = "data/processed/sales_data_clean.csv"

    sd_raw = load_data(raw_sales_data)
    sd_clean = clean_column_names(sd_raw)
    sd_clean = clean_text_fields(sd_clean)
    sd_clean = convert_data_types(sd_clean)
    sd_clean = handle_missing_values(sd_clean)
    sd_clean = remove_invalid_rows(sd_clean)
    sd_clean.to_csv(cleaned_sales_data, index=False)
    print("Cleaning complete. First few rows:")
    print(sd_clean.head())
