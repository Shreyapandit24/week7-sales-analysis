import pandas as pd
import os

class DataLoader:
    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):
        """Load sales data from CSV file."""
        if not os.path.exists(self.file_path):
            raise FileNotFoundError(f"File {self.file_path} not found.")
        try:
            df = pd.read_csv(self.file_path)
            print(f"Data loaded successfully. Shape: {df.shape}")
            return df
        except Exception as e:
            raise ValueError(f"Error loading data: {e}")

    def get_basic_info(self, df):
        """Display basic information about the dataset."""
        print("Basic Information:")
        print(df.info())
        print("\nFirst 5 rows:")
        print(df.head())
        print("\nSummary statistics:")
        print(df.describe())
