import pandas as pd
import os

class Reporter:

    def __init__(self, analyzer):
        self.analyzer = analyzer

    def generate_console_report(self):

        print("\n" + "="*50)
        print("SALES ANALYSIS REPORT")
        print("="*50)

        stats = self.analyzer.basic_statistics()

        for key, value in stats.items():
            print(f"{key}: {value}")

        print("\nTOP PRODUCTS")
        print(self.analyzer.top_products())

        print("\nCATEGORY SALES")
        print(self.analyzer.sales_by_category())

        print("\nMONTHLY GROWTH RATE")
        print(self.analyzer.monthly_growth_rate())

    def export_excel_report(self):

        os.makedirs("output/reports", exist_ok=True)

        with pd.ExcelWriter("output/reports/sales_report.xlsx", engine="openpyxl") as writer:

            pd.DataFrame([self.analyzer.basic_statistics()]).to_excel(
                writer,
                sheet_name="Summary",
                index=False
            )

            self.analyzer.sales_by_category().to_excel(
                writer,
                sheet_name="Category Sales"
            )

            self.analyzer.top_products().to_excel(
                writer,
                sheet_name="Top Products"
            )

            self.analyzer.customer_analysis().to_excel(
                writer,
                sheet_name="Customer Analysis"
            )

        print("\nExcel Report Exported")