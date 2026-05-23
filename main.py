from sales_analyzer.data_loader import DataLoader
from sales_analyzer.data_cleaner import DataCleaner
from sales_analyzer.analyzer import SalesAnalyzer
from sales_analyzer.visualizer import Visualizer
from sales_analyzer.reporter import Reporter

def main():

    print("="*50)
    print("ADVANCED SALES DATA ANALYSIS DASHBOARD")
    print("="*50)

    # =========================
    # LOAD DATA
    # =========================

    loader = DataLoader("data/raw/sales_data.csv")

    df = loader.load_data()

    if df is None:
        return

    # =========================
    # CLEAN DATA
    # =========================

    cleaner = DataCleaner(df)

    clean_df = cleaner.clean_data()

    # =========================
    # ANALYSIS
    # =========================

    analyzer = SalesAnalyzer(clean_df)

    # =========================
    # REPORTING
    # =========================

    reporter = Reporter(analyzer)

    reporter.generate_console_report()

    reporter.export_excel_report()

    # =========================
    # VISUALIZATION
    # =========================

    visualizer = Visualizer(analyzer)

    visualizer.create_visualizations()

    print("\nProject Executed Successfully")

if __name__ == "__main__":
    main()