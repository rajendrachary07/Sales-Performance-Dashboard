# Task 4 – Sales Performance Dashboard

## Objective
Create an interactive business dashboard showing sales, profit, order volume, profit margin, category/region performance and monthly trends.

## Tools
- Power BI Desktop (free) – build the final PBIX dashboard
- HTML + Chart.js – interactive browser preview
- Python + pandas – dataset validation and preparation
- PowerPoint – stakeholder summary

## Dataset note (please read)
`data/sales_demo_dataset.csv` is a generated demonstration dataset created for this project preview. It is **not** the Kaggle dataset. The internship task asks for a Sales/Financial dataset from Kaggle. For strict compliance, download the Kaggle Sample Superstore dataset from:
https://www.kaggle.com/datasets/vivek468/superstore-dataset-final
Then replace the demo CSV with the downloaded dataset and adapt field names in Power Query if needed. Do not describe the generated preview data as Kaggle data.

## Included files
- `data/sales_demo_dataset.csv` – generated demo input data
- `data/sales_dashboard_data.csv` – prepared data for the demo dashboard
- `dashboard/index.html` – interactive dashboard preview; open in Chrome/Edge
- `powerbi/DAX_Measures.txt` – Power BI measures
- `powerbi/POWER_BI_BUILD_GUIDE.md` – step-by-step PBIX build guide
- `presentation/Task4_Sales_Dashboard_Summary.pptx` – stakeholder presentation
- `screenshots/` – chart images used in the presentation
- `scripts.py` – data validation and preparation script

## KPIs
- Total Sales = sum of Sales
- Total Profit = sum of Profit
- Total Orders = distinct count of Order ID
- Profit Margin = Total Profit / Total Sales
- Sales YoY Growth = (Current Year Sales - Previous Year Sales) / Previous Year Sales

## Dashboard interactivity
Use Year, Region, Category and Segment slicers. The HTML preview filters all KPIs and charts. The Power BI build guide explains how to add matching slicers and visuals.

## Run the validation script
```bash
pip install pandas
python scripts.py
```

## Run the interactive preview
Open `dashboard/index.html` in a modern web browser. Internet is required for the Chart.js CDN script.

## Power BI finalization
Follow `powerbi/POWER_BI_BUILD_GUIDE.md`, then save the finished report as `powerbi/Task4_Sales_Performance_Dashboard.pbix`.

## Important
The provided pack is a reproducible project starter and interactive preview. A `.pbix` file cannot be authored by this pack; create it in Power BI Desktop if required by your evaluator.
