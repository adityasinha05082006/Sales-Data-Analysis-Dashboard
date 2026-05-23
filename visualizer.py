import matplotlib.pyplot as plt
import os

class Visualizer:

    def __init__(self, analyzer):
        self.analyzer = analyzer

    def create_visualizations(self):

        os.makedirs("output/charts", exist_ok=True)

        # =========================
        # CATEGORY SALES BAR CHART
        # =========================

        category_sales = self.analyzer.sales_by_category()

        plt.figure(figsize=(10,5))
        category_sales.plot(kind='bar')

        plt.title("Sales by Category")
        plt.xlabel("Category")
        plt.ylabel("Sales")

        plt.tight_layout()

        plt.savefig("output/charts/category_sales.png")

        plt.close()

        # =========================
        # MONTHLY TREND
        # =========================

        monthly_sales = self.analyzer.monthly_sales_trend()

        plt.figure(figsize=(10,5))

        monthly_sales.plot(kind='line', marker='o')

        plt.title("Monthly Sales Trend")
        plt.xlabel("Month")
        plt.ylabel("Sales")

        plt.grid(True)

        plt.tight_layout()

        plt.savefig("output/charts/monthly_sales.png")

        plt.close()

        # =========================
        # CATEGORY PIE CHART
        # =========================

        plt.figure(figsize=(8,8))

        category_sales.plot(kind='pie', autopct='%1.1f%%')

        plt.ylabel("")

        plt.title("Sales Distribution")

        plt.tight_layout()

        plt.savefig("output/charts/category_pie.png")

        plt.close()

        # =========================
        # CITY SALES
        # =========================

        city_sales = self.analyzer.city_sales()

        plt.figure(figsize=(10,5))

        city_sales.plot(kind='bar')

        plt.title("City Wise Sales")

        plt.tight_layout()

        plt.savefig("output/charts/city_sales.png")

        plt.close()

        print("\nCharts Saved Successfully")