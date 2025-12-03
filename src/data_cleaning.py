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
if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)
    df_clean.to_csv(cleaned_path, index=False)
    print("Cleaning complete. First few rows:")
    print(df_clean.head())

