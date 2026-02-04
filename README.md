# Sales Data Analysis Dashboard

A comprehensive sales data analysis system that loads sales data, performs various analyses, generates insights, and creates visual reports.

## Features

- **Data Loading**: Load sales data from CSV/Excel files
- **Data Cleaning**: Handle missing values, correct data types, remove duplicates
- **Exploratory Data Analysis**: Basic statistics and data exploration
- **Key Metrics Calculation**: Total sales, average sale, top products
- **Trend Analysis**: Monthly sales trends and growth rates
- **Customer Insights**: Purchase patterns and customer value analysis
- **Visualization**: Bar charts, line graphs, pie charts
- **Reporting**: Export analysis results to multiple formats
- **CLI Interface**: Command-line interface for different analyses

## Project Structure

```
week7-sales-analysis/
│── sales_analyzer/
│ ├── __init__.py
│ ├── data_loader.py
│ ├── data_cleaner.py
│ ├── analyzer.py
│ ├── visualizer.py
│ └── reporter.py
│── notebooks/
│ ├── exploration.ipynb
│ └── analysis.ipynb
│── data/
│ ├── raw/
│ │ └── sales_data.csv
│ ├── processed/
│ └── reports/
│── tests/
│── requirements.txt
│── README.md
│── .gitignore
└── main.py
```

## Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # On Windows
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Command Line Interface

Run the main script:
```bash
python main.py
```

Available commands:
- `load`: Load and display basic data information
- `clean`: Clean the data
- `analyze`: Perform comprehensive analysis
- `visualize`: Create visualizations
- `report`: Generate and export reports
- `all`: Run all steps

### Jupyter Notebooks

- `notebooks/exploration.ipynb`: Initial data exploration
- `notebooks/analysis.ipynb`: Comprehensive analysis

## Sample Output

```
📊 SALES DATA ANALYSIS REPORT
===============================

📅 Analysis Period: Jan 2024 - Dec 2024

📈 BASIC STATISTICS:
- Total Sales: $1,245,678.90
- Total Orders: 4,567
- Average Order Value: $272.84
- Unique Customers: 1,234
- Unique Products: 567

🏆 TOP PRODUCT CATEGORIES:
1. Electronics: $456,789 (36.7%)
2. Clothing: $234,567 (18.8%)
3. Home & Garden: $198,765 (16.0%)
4. Books: $123,456 (9.9%)
5. Sports: $98,765 (7.9%)

📅 MONTHLY TRENDS:
- Highest Sales Month: November ($145,678)
- Lowest Sales Month: February ($89,012)
- Average Monthly Sales: $103,806.58
- Best Growth Month: April (+15.3%)

👥 CUSTOMER INSIGHTS:
- Repeat Customers: 345 (27.9%)
- Average Customer Value: $1,009.47
- Top 10% Customers Generate: 45.6% of revenue

💰 RECOMMENDATIONS:
1. Focus marketing on Electronics category
2. Improve customer retention programs
3. Consider seasonal promotions in Q4
4. Expand product range in high-performing categories
```

## Dependencies

- pandas
- matplotlib
- numpy
- seaborn (optional, for enhanced visualizations)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.
