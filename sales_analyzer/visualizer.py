import matplotlib.pyplot as plt
import pandas as pd
import os

class Visualizer:
    def __init__(self, df, output_dir='data/reports/'):
        self.df = df.copy()
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def create_sales_trend_chart(self):
        """Create sales trend line chart."""
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['total_sales'] = self.df['quantity'] * self.df['price']
        daily_sales = self.df.groupby('date')['total_sales'].sum().reset_index()

        plt.figure(figsize=(12, 6))
        plt.plot(daily_sales['date'], daily_sales['total_sales'], marker='o')
        plt.title('Daily Sales Trend')
        plt.xlabel('Date')
        plt.ylabel('Total Sales ($)')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'sales_trend.png'), dpi=300, bbox_inches='tight')
        plt.close()

    def create_category_pie_chart(self):
        """Create product category pie chart."""
        self.df['total_sales'] = self.df['quantity'] * self.df['price']
        category_sales = self.df.groupby('category')['total_sales'].sum()

        plt.figure(figsize=(10, 8))
        plt.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
        plt.title('Sales by Product Category')
        plt.axis('equal')
        plt.savefig(os.path.join(self.output_dir, 'category_pie.png'), dpi=300, bbox_inches='tight')
        plt.close()

    def create_monthly_bar_chart(self):
        """Create monthly sales bar chart."""
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['month'] = self.df['date'].dt.to_period('M')
        self.df['total_sales'] = self.df['quantity'] * self.df['price']
        monthly_sales = self.df.groupby('month')['total_sales'].sum()

        plt.figure(figsize=(12, 6))
        monthly_sales.plot(kind='bar')
        plt.title('Monthly Sales')
        plt.xlabel('Month')
        plt.ylabel('Total Sales ($)')
        plt.xticks(rotation=45)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'monthly_sales.png'), dpi=300, bbox_inches='tight')
        plt.close()

    def create_geographical_chart(self):
        """Create geographical sales distribution."""
        self.df['total_sales'] = self.df['quantity'] * self.df['price']
        region_sales = self.df.groupby('region')['total_sales'].sum()

        plt.figure(figsize=(10, 6))
        region_sales.plot(kind='bar', color='skyblue')
        plt.title('Sales by Region')
        plt.xlabel('Region')
        plt.ylabel('Total Sales ($)')
        plt.xticks(rotation=0)
        plt.grid(True, alpha=0.3)
        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'regional_sales.png'), dpi=300, bbox_inches='tight')
        plt.close()

    def create_dashboard(self):
        """Create a dashboard with multiple charts."""
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))

        # Sales trend
        self.df['date'] = pd.to_datetime(self.df['date'])
        self.df['total_sales'] = self.df['quantity'] * self.df['price']
        daily_sales = self.df.groupby('date')['total_sales'].sum().reset_index()
        ax1.plot(daily_sales['date'], daily_sales['total_sales'], marker='o')
        ax1.set_title('Daily Sales Trend')
        ax1.tick_params(axis='x', rotation=45)

        # Category pie
        category_sales = self.df.groupby('category')['total_sales'].sum()
        ax2.pie(category_sales.values, labels=category_sales.index, autopct='%1.1f%%', startangle=90)
        ax2.set_title('Sales by Category')

        # Monthly bar
        self.df['month'] = self.df['date'].dt.to_period('M')
        monthly_sales = self.df.groupby('month')['total_sales'].sum()
        monthly_sales.plot(kind='bar', ax=ax3)
        ax3.set_title('Monthly Sales')
        ax3.tick_params(axis='x', rotation=45)

        # Regional bar
        region_sales = self.df.groupby('region')['total_sales'].sum()
        region_sales.plot(kind='bar', ax=ax4, color='green')
        ax4.set_title('Sales by Region')

        plt.tight_layout()
        plt.savefig(os.path.join(self.output_dir, 'sales_dashboard.png'), dpi=300, bbox_inches='tight')
        plt.close()

    def create_all_charts(self):
        """Create all visualizations."""
        try:
            self.create_sales_trend_chart()
            self.create_category_pie_chart()
            self.create_monthly_bar_chart()
            self.create_geographical_chart()
            self.create_dashboard()
            print("All visualizations created successfully!")
        except Exception as e:
            print(f"Error creating visualizations: {e}")
