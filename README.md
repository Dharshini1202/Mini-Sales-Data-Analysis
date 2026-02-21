# Mini Sales Data Analysis Report

## Project Overview

This project analyzes sales data using Python and generates a structured visual report.

It performs:
- Data loading and preprocessing
- Sales calculations
- Insight generation
- Professional visualization dashboard

The final output is a single structured report window containing key metrics and charts.


## Technologies Used

- Python 3.x
- Pandas
- Matplotlib
- Seaborn style (via Matplotlib)


## Project Structure

Mini_Sales_Data_Analysis/
│
├── data/
│   └── sales_data.csv
│
├── analysis.py
├── README.md
└── requirements.txt


## Features Implemented

### 1. Data Processing
- Created Sales_Amount column
- Organized monthly data in correct calendar order

### 2. Key Metrics
- Total Sales
- Best Selling Product (by quantity)
- Top Revenue Product
- Highest Sales Month
- Lowest Sales Month

### 3. Visualizations
- Monthly Sales Trend (Line Chart)
- Product-wise Sales (Bar Chart)
- Category-wise Sales Distribution (Pie Chart with legend)

All outputs are displayed in a single structured report layout.


## How to Run

Install required libraries:
pip install pandas matplotlib

Run the script:
python analysis.py

The report window will open automatically.


## Sample Insights (Based on Dataset)

- Electronics dominate revenue (~91%)
- Rice Pack has highest quantity sold
- Laptop generates highest revenue
- May is the highest sales month
- February is the lowest sales month


## Learning Outcomes

- Data aggregation using Pandas
- GroupBy operations
- Data visualization with Matplotlib
- Report-style layout using GridSpec
- Formatting and professional presentation

