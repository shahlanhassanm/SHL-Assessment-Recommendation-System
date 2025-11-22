import pandas as pd
import os

def inspect_data():
    print("--- Product Catalog ---")
    if os.path.exists('data/product_catalog.csv'):
        df = pd.read_csv('data/product_catalog.csv')
        print(df.info())
        print(df.head())
    else:
        print("data/product_catalog.csv not found.")

    print("\n--- Gen_AI-Dataset.xlsx ---")
    if os.path.exists('data/Gen_AI-Dataset.xlsx'):
        try:
            # Read all sheets
            xls = pd.ExcelFile('data/Gen_AI-Dataset.xlsx')
            print(f"Sheets: {xls.sheet_names}")
            for sheet in xls.sheet_names:
                print(f"\nSheet: {sheet}")
                df = pd.read_excel(xls, sheet_name=sheet)
                print(df.info())
                print(df.head())
        except Exception as e:
            print(f"Error reading Excel file: {e}")
    else:
        print("data/Gen_AI-Dataset.xlsx not found.")

if __name__ == "__main__":
    inspect_data()
