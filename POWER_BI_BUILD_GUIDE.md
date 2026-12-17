# Power BI build guide

1. Install free Power BI Desktop from Microsoft's official website.
2. Open Power BI Desktop > Get Data > Text/CSV > select `data/sales_dashboard_data.csv`.
3. In Power Query, check `Order Date` is Date; Sales/Profit are Decimal Number; Quantity is Whole Number; Discount and Profit Margin are Decimal Number.
4. Select Close & Apply.
5. Create a Calendar table using Modeling > New table:
   Calendar = CALENDAR(MIN('sales_dashboard_data'[Order Date]), MAX('sales_dashboard_data'[Order Date]))
6. Add columns:
   Year = YEAR('Calendar'[Date])
   Month = FORMAT('Calendar'[Date], "MMM")
   Month Number = MONTH('Calendar'[Date])
   Year Month = FORMAT('Calendar'[Date], "YYYY-MM")
7. Sort Calendar[Month] by Calendar[Month Number]. Create relationship Calendar[Date] -> sales_dashboard_data[Order Date].
8. Create measures from `DAX_Measures.txt`. If Power BI locale uses semicolons, replace formula commas with semicolons.
9. Add four Card visuals: Total Sales, Total Profit, Total Orders, Profit Margin.
10. Add Line chart: Axis = Calendar[Year Month], Values = Total Sales.
11. Add Clustered column chart: Axis = Category, Values = Total Sales and Total Profit.
12. Add Bar chart: Axis = Region, Values = Total Profit.
13. Add Donut chart: Legend = Segment, Values = Total Sales.
14. Add slicers: Calendar[Year], Region, Category, Segment. Use Format > Edit interactions to check slicers filter every visual.
15. Apply a consistent navy/blue/teal theme, align visuals, add title and a Reset Filters button/bookmark if desired.
16. Save as `Task4_Sales_Performance_Dashboard.pbix` in the `powerbi` folder.

Important: this pack includes a working interactive HTML preview, not a .pbix file. You must build and save the PBIX in Power BI Desktop if the internship reviewer specifically requires a Power BI file.
