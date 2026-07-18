import pandas as pd

def run_analysis():
    df = pd.read_csv('store_sales_data.csv')
    
    print("--- STATISTICAL SUMMARY ---")
    print(df.describe())
    print("\n--- CORRELATION MATRIX ---")
    print(df.corr())
    
    print("\n--- INFLUENCING FACTORS (Average Sales by Rating Category) ---")
    df['RatingGroup'] = pd.cut(df['CustomerRating'], bins=[0, 3, 4, 5], labels=['Low (<3)', 'Medium (3-4)', 'High (4-5)'])
    print(df.groupby('RatingGroup', observed=False)['SalesVolume'].mean())

if __name__ == "__main__":
    run_analysis()