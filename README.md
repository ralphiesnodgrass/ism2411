Retail Sales Analysis (ISM2411 Capstone)
This project cleans a year of retail sales data (2025) and answers business
questions about products, time trends, regions, and customers using Python and
pandas.

video

https://youtu.be/WnVcNTY7Jdk


Folder layout
capstone_project/
├── data/
│   ├── raw_sales.csv      original data, never changed
│   └── clean_sales.csv    created by analysis.py
├── charts/                saved chart images
├── analysis.py            main script
├── report.txt             written findings
└── README.md
How to run
1. Install the libraries if needed: pip install pandas matplotlib
2. Open a terminal in the capstone_project folder.
3. Run python analysis.py
The script runs top to bottom. It cleans the data, prints the answers to each
business question, and saves five charts to the charts folder.

What the script does
1. Load and inspect the raw data
2. Document the problems found (nulls, text dates, bulk orders)
3. Clean the data and save data/clean_sales.csv
4. Answer the business questions with groupby
5. Save the charts
6. Findings are written up in report.txt

Business questions
1. What are the products that are the biggest earners?
2. How does revenue vary during the year?
3. Which regions perform best?
4. Who are our best customers?
5. What does a 'typical' XA order look like?