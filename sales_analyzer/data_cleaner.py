import pandas as pd
from typing import Optional

class DataCleaner:
    def __init__(self, data: pd.DataFrame):
        self.data = data.copy()

    def clean_data(self) -> pd.DataFrame:
        """
        Clean the sales data by handling missing values, duplicates, and type conversions.
        """
        # Handle missing values
        self.data = self._handle_missing_values()

        # Remove duplicates
        self.data = self._remove_duplicates()

        # Convert data types
        self.data = self._convert_data_types()

        return self.data

    def _handle_missing_values(self) -> pd.DataFrame:
        """
        Handle missing values in the dataset.
        """
        # Fill missing numeric values with 0
        numeric_columns = self.data.select_dtypes(include=['number']).columns
        self.data[numeric_columns] = self.data[numeric_columns].fillna(0)

        # Fill missing string values with 'Unknown'
        string_columns = self.data.select_dtypes(include=['object']).columns
        self.data[string_columns] = self.data[string_columns].fillna('Unknown')

        return self.data

    def _remove_duplicates(self) -> pd.DataFrame:
        """
        Remove duplicate records from the dataset.
        """
        self.data = self.data.drop_duplicates()
        return self.data

    def _convert_data_types(self) -> pd.DataFrame:
        """
        Convert data types as necessary.
        """
        # Convert date column to datetime
        if 'date' in self.data.columns:
            self.data['date'] = pd.to_datetime(self.data['date'], errors='coerce')

        # Convert numeric columns
        numeric_cols = ['quantity', 'price']
        for col in numeric_cols:
            if col in self.data.columns:
                self.data[col] = pd.to_numeric(self.data[col], errors='coerce')

        return self.data

    def get_cleaned_data(self) -> pd.DataFrame:
        """
        Return the cleaned data.
        """
        return self.data
