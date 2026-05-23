import pandas as pd

class SalesAnalyzer:

    def __init__(self, df):
        self.df = df

    # =========================
    # BASIC KPI
    # =========================

    def basic_statistics(self):

        stats = {
            "Total Sales": self.df['total_amount'].sum(),
            "Average Order Value": round(self.df['total_amount'].mean(), 2),
            "Total Orders": self.df['order_id'].count(),
            "Unique Customers": self.df['customer_id'].nunique(),
            "Unique Products": self.df['product_id'].nunique()
        }

        return stats

    # =========================
    # CATEGORY ANALYSIS
    # =========================

    def sales_by_category(self):

        return self.df.groupby('category')['total_amount'].sum().sort_values(ascending=False)

    # =========================
    # PRODUCT ANALYSIS
    # =========================

    def top_products(self):

        return self.df.groupby('product_name')['total_amount'].sum().sort_values(ascending=False).head(10)

    # =========================
    # MONTHLY TREND
    # =========================

    def monthly_sales_trend(self):

        monthly = self.df.groupby('month')['total_amount'].sum()

        return monthly

    # =========================
    # CITY SALES
    # =========================

    def city_sales(self):

        return self.df.groupby('city')['total_amount'].sum().sort_values(ascending=False)

    # =========================
    # CUSTOMER ANALYSIS
    # =========================

    def customer_analysis(self):

        customer_data = self.df.groupby('customer_id').agg({
            'total_amount': 'sum',
            'order_id': 'count'
        })

        customer_data.columns = ['TotalSpent', 'Orders']

        customer_data = customer_data.sort_values(by='TotalSpent', ascending=False)

        return customer_data

    # =========================
    # MONTHLY GROWTH
    # =========================

    def monthly_growth_rate(self):

        monthly = self.df.groupby('month')['total_amount'].sum()

        growth = monthly.pct_change() * 100

        return growth

    # =========================
    # FORECASTING
    # =========================

    def sales_forecast(self):

        monthly = self.df.groupby('month')['total_amount'].sum()

        forecast = monthly.rolling(window=3).mean()

        return forecast