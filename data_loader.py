import pandas as pd

class DataLoader:

    def __init__(self, file_path):
        self.file_path = file_path

    def load_data(self):

        try:
            if self.file_path.endswith(".csv"):
                df = pd.read_csv(self.file_path)

            elif self.file_path.endswith(".xlsx"):
                df = pd.read_excel(self.file_path)

            else:
                raise ValueError("Unsupported File Format")

            print(f"Dataset Loaded Successfully")
            print(f"Shape: {df.shape}")

            return df

        except Exception as e:
            print("Error Loading File:", e)
            return None