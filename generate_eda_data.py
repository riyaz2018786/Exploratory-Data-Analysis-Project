import pandas as pd
import numpy as np

def make_data():
    np.random.seed(101)
    n = 300
    
    price = np.random.uniform(15, 150, size=n)
    discount = np.random.choice([0.0, 0.1, 0.2, 0.3, 0.5], size=n, p=[0.3, 0.3, 0.2, 0.1, 0.1])
    rating = np.random.uniform(1.0, 5.0, size=n)
    
    base_sales = 500 - (price * 2) + (discount * 400) + (rating * 50)
    noise = np.random.normal(0, 40, size=n)
    sales = np.clip(base_sales + noise, 10, None).astype(int)
    
    data = {
        'UnitPrice': np.round(price, 2),
        'Discount': discount,
        'CustomerRating': np.round(rating, 1),
        'SalesVolume': sales
    }
    
    df = pd.DataFrame(data)
    df.to_csv('store_sales_data.csv', index=False)
    print("EDA dataset created.")

if __name__ == "__main__":
    make_data()