import numpy as np
import pandas as pd

class DataCleaner:

    def __init__(self, df):
        self.df = df

    def clean_data(self):

        print("\nCleaning Dataset...")

        # Remove duplicates
        before = len(self.df)

        self.df.drop_duplicates(inplace=True)

        after = len(self.df)

        print(f"Removed {before-after} duplicate rows")

        # Missing values
        numeric_cols = self.df.select_dtypes(include=np.number).columns

        for col in numeric_cols:
            self.df[col].fillna(self.df[col].median(), inplace=True)

        categorical_cols = self.df.select_dtypes(include='object').columns

        for col in categorical_cols:
            self.df[col].fillna(self.df[col].mode()[0], inplace=True)

        # Date conversion
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])

        # Create additional columns
        self.df['month'] = self.df['order_date'].dt.month_name()
        self.df['year'] = self.df['order_date'].dt.year

        print("Data Cleaning Completed")

        return self.df