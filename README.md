#Sales Report Automator

An automated data processing tool that transforms raw CSV sales records into professional, multi-sheet Excel business reports featuring key metrics, automated visualizations, and email delivery.

#Features

-Automated Data Processing: Calculates total revenue and aggregates performance by category, region, product, and salesperson.
-Multi-Sheet Excel Generation: Creates a structured workbook with a high-level summary, raw processed data, and visual dashboards.
-Dynamic Charting: Automatically generates bar and pie charts for quick business insights.
-Smart Formatting: Applies currency formatting, bold headers, and borders for a professional finish.
-Automated Delivery: Includes a built-in mailer to send timestamped reports directly to stakeholders via email.

#Setup

1.Clone the repository
2.Create virtual environment: python -m venv venv
3.Activate: source venv/bin/activate (Mac/Linux) or venv\Scripts\activate (Windows)
4.Install dependencies: pip install -r requirements.txt
5.Create .env file in project root for email features:
    
EMAIL_SENDER=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
EMAIL_RECIPIENT=manager@example.com

#Usage

Place your raw sales data in the data/raw/ folder.
Run the main script:
Bash
python main.py

The tool will:
-Prompt to enter the filename.
-Validate the input CSV columns.
-Generate a timestamped file: Sales_Report_YYYYMMDD_HHMMSS.xlsx.
-Send the report as an email attachment (if configured).

#Output

The generated Excel workbook contains three specialized sheets:

-Summary: Top-level KPIs (Total Revenue, Best Region, etc.).
-Data: Full transactional list with calculated revenue columns.
-Charts: Visual breakdown of revenue by category, region, and top 5 products.

#Project Structure

sales_automator/
├── processing/  # Logic for revenue and ranking calculations/      # Excel formatting and chart creation logic
├── utils/
├── mailer/          # Email attachment and SMTP handling
├── config.py        # Environment variables and file paths
└── main.py          # Application entry point

#Requirements
Python 3.10+
pandas
openpyxl
