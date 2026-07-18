import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

def plot_eda():
    df = pd.read_csv('store_sales_data.csv')
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    sns.scatterplot(data=df, x='UnitPrice', y='SalesVolume', hue='Discount', palette='viridis', ax=axes[0])
    axes[0].set_title('Sales Volume vs Unit Price')
    axes[0].set_xlabel('Unit Price ($)')
    axes[0].set_ylabel('Units Sold')
    
    sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt=".2f", ax=axes[1])
    axes[1].set_title('Feature Correlation Heatmap')
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_eda()