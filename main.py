#!/usr/bin/env python3
"""
Sales Data Analysis CLI
"""

import argparse
import sys
import os
sys.path.append('sales_analyzer')

from sales_analyzer.data_loader import DataLoader
from sales_analyzer.data_cleaner import DataCleaner
from sales_analyzer.analyzer import Analyzer
from sales_analyzer.visualizer import Visualizer
from sales_analyzer.reporter import Reporter

def main():
    parser = argparse.ArgumentParser(description='Sales Data Analysis System')
    parser.add_argument('command', choices=['load', 'clean', 'analyze', 'visualize', 'report', 'all'],
                       help='Command to execute')
    parser.add_argument('--file', default='data/raw/sales_data.csv',
                       help='Path to sales data file')

    args = parser.parse_args()

    try:
        if args.command in ['load', 'all']:
            print("Loading data...")
            loader = DataLoader(args.file)
            df = loader.load_data()
            loader.get_basic_info(df)

        if args.command in ['clean', 'all']:
            print("\nCleaning data...")
            loader = DataLoader(args.file)
            df = loader.load_data()
            cleaner = DataCleaner(df)
            df_cleaned = cleaner.clean_data()
            print(f"Data cleaned. Shape: {df_cleaned.shape}")

        if args.command in ['analyze', 'all']:
            print("\nAnalyzing data...")
            loader = DataLoader(args.file)
            df = loader.load_data()
            cleaner = DataCleaner(df)
            df_cleaned = cleaner.clean_data()
            analyzer = Analyzer(df_cleaned)
            insights = analyzer.generate_insights()

            print("Basic Metrics:")
            for key, value in insights['basic_metrics'].items():
                print(f"  {key}: {value}")

            print("\nTop Categories:")
            for cat, sales in insights['top_categories'].head().items():
                print(f"  {cat}: ${sales:.2f}")

        if args.command in ['visualize', 'all']:
            print("\nCreating visualizations...")
            loader = DataLoader(args.file)
            df = loader.load_data()
            cleaner = DataCleaner(df)
            df_cleaned = cleaner.clean_data()
            visualizer = Visualizer(df_cleaned)
            visualizer.create_all_charts()

        if args.command in ['report', 'all']:
            print("\nGenerating reports...")
            loader = DataLoader(args.file)
            df = loader.load_data()
            cleaner = DataCleaner(df)
            df_cleaned = cleaner.clean_data()
            analyzer = Analyzer(df_cleaned)
            insights = analyzer.generate_insights()
            reporter = Reporter(insights)
            report = reporter.generate_summary_report()
            print(report)
            reporter.save_report_to_file(report)
            reporter.export_to_excel(df_cleaned)

        print("\nAnalysis complete!")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
