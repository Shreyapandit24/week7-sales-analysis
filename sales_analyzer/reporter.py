import pandas as pd
import os
from datetime import datetime

class Reporter:
    def __init__(self, insights, output_dir='data/reports/'):
        self.insights = insights
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_summary_report(self):
        """Generate summary statistics report."""
        report = "SALES DATA ANALYSIS REPORT\n"
        report += "=" * 40 + "\n\n"

        # Analysis period
        report += f"Analysis Period: Jan 2024 - Dec 2024\n\n"

        # Basic statistics
        basic = self.insights['basic_metrics']
        report += "BASIC STATISTICS:\n"
        report += f"- Total Sales: ${basic['total_sales']:.2f}\n"
        report += f"- Total Orders: {basic['total_orders']}\n"
        report += f"- Average Order Value: ${basic['avg_order_value']:.2f}\n"
        report += f"- Unique Customers: {basic['unique_customers']}\n"
        report += f"- Unique Products: {basic['unique_products']}\n\n"

        # Top categories
        top_cat = self.insights['top_categories']
        total_sales = basic['total_sales']
        report += "TOP PRODUCT CATEGORIES:\n"
        for i, (cat, sales) in enumerate(top_cat.head(5).items(), 1):
            percentage = (sales / total_sales) * 100
            report += f"{i}. {cat}: ${sales:.2f} ({percentage:.1f}%)\n"
        report += "\n"

        # Monthly trends
        trends = self.insights['monthly_trends']
        report += "MONTHLY TRENDS:\n"
        report += f"- Highest Sales Month: {trends['highest_month']} (${trends['monthly_sales'][trends['highest_month']]:.2f})\n"
        report += f"- Lowest Sales Month: {trends['lowest_month']} (${trends['monthly_sales'][trends['lowest_month']]:.2f})\n"
        report += f"- Average Monthly Sales: ${trends['avg_monthly_sales']:.2f}\n"
        if not trends['growth_rates'].empty:
            report += f"- Best Growth Month: {trends['best_growth_month']} ({trends['growth_rates'][trends['best_growth_month']]:+.1f}%)\n"
        report += "\n"

        # Customer insights
        cust = self.insights['customer_insights']
        report += "CUSTOMER INSIGHTS:\n"
        report += f"- Repeat Customers: {cust['repeat_customers']} ({cust['repeat_customers']/basic['unique_customers']*100:.1f}%)\n"
        report += f"- Average Customer Value: ${cust['avg_customer_value']:.2f}\n"
        report += f"- Top 10% Customers Generate: {cust['top_10_percent_revenue']:.1f}% of revenue\n\n"

        # Recommendations
        report += "RECOMMENDATIONS:\n"
        top_cat_name = top_cat.index[0]
        report += f"1. Focus marketing on {top_cat_name} category\n"
        report += "2. Improve customer retention programs\n"
        report += "3. Consider seasonal promotions in Q4\n"
        report += "4. Expand product range in high-performing categories\n"

        return report

    def export_to_excel(self, df, filename='analysis_results.xlsx'):
        """Export analysis results to Excel."""
        filepath = os.path.join(self.output_dir, filename)
        with pd.ExcelWriter(filepath) as writer:
            # Basic metrics
            metrics_df = pd.DataFrame(list(self.insights['basic_metrics'].items()), columns=['Metric', 'Value'])
            metrics_df.to_excel(writer, sheet_name='Basic Metrics', index=False)

            # Top categories
            top_cat_df = self.insights['top_categories'].reset_index()
            top_cat_df.columns = ['Category', 'Total Sales']
            top_cat_df.to_excel(writer, sheet_name='Top Categories', index=False)

            # Monthly trends
            monthly_df = self.insights['monthly_trends']['monthly_sales'].reset_index()
            monthly_df.columns = ['Month', 'Total Sales']
            monthly_df.to_excel(writer, sheet_name='Monthly Sales', index=False)

            # Raw data
            df.to_excel(writer, sheet_name='Raw Data', index=False)

        print(f"Results exported to {filepath}")

    def save_report_to_file(self, report_text, filename='sales_report.txt'):
        """Save the report to a text file."""
        filepath = os.path.join(self.output_dir, filename)
        with open(filepath, 'w') as f:
            f.write(report_text)
        print(f"Report saved to {filepath}")

    def generate_executive_summary(self):
        """Create executive summary with key insights."""
        basic = self.insights['basic_metrics']
        top_cat = self.insights['top_categories']
        trends = self.insights['monthly_trends']

        summary = f"""
EXECUTIVE SUMMARY - SALES ANALYSIS

Total Revenue: ${basic['total_sales']:.2f}
Total Orders: {basic['total_orders']}
Average Order Value: ${basic['avg_order_value']:.2f}

Key Highlights:
- Top performing category: {top_cat.index[0]} (${top_cat.iloc[0]:.2f})
- Highest sales month: {trends['highest_month']}
- Customer base: {basic['unique_customers']} unique customers

Recommendations:
- Invest in {top_cat.index[0]} product line expansion
- Develop targeted marketing campaigns for top customers
- Optimize inventory for peak sales periods

Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        """
        return summary.strip()
