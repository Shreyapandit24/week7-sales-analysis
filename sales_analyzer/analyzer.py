import pandas as pd
import numpy as np

class Analyzer:
    def __init__(self, df):
        self.df = df.copy()

    def calculate_basic_metrics(self):
        """Calculate basic sales metrics."""
        total_sales = (self.df['quantity'] * self.df['price']).sum()
        total_orders = len(self.df)
        avg_order_value = total_sales / total_orders if total_orders > 0 else 0
        unique_customers = self.df['customer_id'].nunique()
        unique_products = self.df['product_id'].nunique()

        metrics = {
            'total_sales': total_sales,
            'total_orders': total_orders,
            'avg_order_value': avg_order_value,
            'unique_customers': unique_customers,
            'unique_products': unique_products
        }
        return metrics

    def top_products_categories(self):
        """Find top selling products and categories."""
        self.df['total_sales'] = self.df['quantity'] * self.df['price']

        # Top categories
        top_categories = self.df.groupby('category')['total_sales'].sum().sort_values(ascending=False)

        # Top products
        top_products = self.df.groupby('product_name')['total_sales'].sum().sort_values(ascending=False)

        return top_categories, top_products

    def monthly_trends(self):
        """Analyze monthly sales trends."""
        self.df['month'] = self.df['date'].dt.to_period('M')
        monthly_sales = self.df.groupby('month')['total_sales'].sum()

        highest_month = monthly_sales.idxmax()
        lowest_month = monthly_sales.idxmin()
        avg_monthly_sales = monthly_sales.mean()

        # Calculate growth rates
        growth_rates = monthly_sales.pct_change() * 100
        best_growth_month = growth_rates.idxmax()

        trends = {
            'monthly_sales': monthly_sales,
            'highest_month': highest_month,
            'lowest_month': lowest_month,
            'avg_monthly_sales': avg_monthly_sales,
            'best_growth_month': best_growth_month,
            'growth_rates': growth_rates
        }
        return trends

    def customer_insights(self):
        """Analyze customer purchase patterns."""
        customer_sales = self.df.groupby('customer_id')['total_sales'].sum()
        repeat_customers = (self.df.groupby('customer_id')['order_id'].count() > 1).sum()
        avg_customer_value = customer_sales.mean()
        top_10_percent = customer_sales.quantile(0.9)
        top_10_revenue = customer_sales[customer_sales >= top_10_percent].sum() / customer_sales.sum() * 100

        insights = {
            'repeat_customers': repeat_customers,
            'avg_customer_value': avg_customer_value,
            'top_10_percent_revenue': top_10_revenue
        }
        return insights

    def generate_insights(self):
        """Generate all insights."""
        basic_metrics = self.calculate_basic_metrics()
        top_categories, top_products = self.top_products_categories()
        monthly_trends = self.monthly_trends()
        customer_insights = self.customer_insights()

        return {
            'basic_metrics': basic_metrics,
            'top_categories': top_categories,
            'top_products': top_products,
            'monthly_trends': monthly_trends,
            'customer_insights': customer_insights
        }
