def load_data(file_path: str):
    ...
# Load Data from the CSV File sales_data_raw.csv
    import pandas as pd
    data = pd.read_csv(file_path)
    return data
