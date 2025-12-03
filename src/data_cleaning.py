import pandas as pd
def load_data(file_path: str):
# Load Data from the CSV File sales_data_raw.csv
    data = pd.read_csv(file_path)
    return data
def clean_column_names(df):
# Clean column names by standardizing thme to lowercase and replacing spaces with underscores
    df.columns = df.columns.str.lower().str.replace(' ', '_')
    return df
def handle_missing_values(df):
    # Handle missing prices and quantities by dropping them from the dataset
    df = df.dropna(subset=['price', 'quantity'])
    return df

