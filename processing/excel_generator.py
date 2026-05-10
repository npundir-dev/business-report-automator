import pandas as pd
from utils.logger import get_logger
from openpyxl.chart import BarChart, PieChart, Reference

logger = get_logger(__name__)

def generate_report(results: dict, output_path: str) -> None:
    logger.info(f"Generating Excel report: {output_path}")
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        results["data"].to_excel(writer, sheet_name="Summary", index=False)
        logger.info("Data sheet written")

        workbook = writer.book
        summary_ws = workbook.create_sheet("Summary")

        total_revenue = results["data"]["Revenue"].sum()
        best_category = results["by_category"].loc[results["by_category"]["Revenue"].idxmax(), "Category"]
        best_region = results["by_region"].loc[results["by_region"]["Revenue"].idxmax(), "Region"]
        best_product = results["top_product"].loc[results["top_product"]["Revenue"].idxmax(), "Product"]
        best_salesman = results["top_salespeople"].loc[results["top_salespeople"]["Revenue"].idxmax(), "Salesperson"]

        summary_data = [("Total Revenue", total_revenue), 
                        ("best_category", best_category), 
                        ("best_region", best_region), 
                        ("best_product", best_product), 
                        ("top_salesman", best_salesman)]
        
        for row_index,(label,value) in enumerate(summary_data, start=1):
            summary_ws[f"A{row_index}"] = label
            summary_ws[f"B{row_index}"] = value

        logger.info("Summary sheet written")

        charts_ws = workbook.create_sheet("Charts")
        results["by_category"].to_excel(writer, sheet_name = "Charts", startrow=0, startcol=0, index=False)

        category_rows = len(results["by_category"]) + 2
        results["by_region"].to_excel(writer, sheet_name = "Charts", startrow=category_rows, startcol=0, index=False)

        region_rows = category_rows + len(results["by_region"]) + 2
        results["top_product"].to_excel(writer, sheet_name = "Charts", startrow=region_rows, startcol=0, index=False)

        charts_ws = writer.sheets["Charts"]

        bar_chart_1 = BarChart()
        bar_chart_1.title = "Revenue by Category"
        bar_chart_1.y_axis.title = "Revenue"
        bar_chart_1.x_axis.title = "Category"

        cat_data = Reference(
            charts_ws,
            min_col=2, max_col=2,
            min_row=1, max_row=len(results["by_category"]) + 1
        )
        # Categories are the labels on the X axis — the Category names in column A.
        cat_labels = Reference(
            charts_ws,
            min_col=1,
            min_row=2, max_row=len(results["by_category"]) + 1
        )
        bar_chart_1.add_data(cat_data, titles_from_data=True)
        bar_chart_1.set_categories(cat_labels)

        # add_chart() places the chart at a cell position on the sheet.
        charts_ws.add_chart(bar_chart_1, "D1")

        # ── Pie Chart: Revenue by Region ─────────────────────────────
        pie_chart = PieChart()
        pie_chart.title = "Revenue by Region"

        reg_start = category_rows + 1
        reg_data = Reference(
            charts_ws,
            min_col=2, max_col=2,
            min_row=reg_start, max_row=reg_start + len(results["by_region"])
        )
        reg_labels = Reference(
            charts_ws,
            min_col=1,
            min_row=reg_start + 1, max_row=reg_start + len(results["by_region"])
        )
        pie_chart.add_data(reg_data, titles_from_data=True)
        pie_chart.set_categories(reg_labels)
        charts_ws.add_chart(pie_chart, "D18")

        # ── Bar Chart: Top 5 Products ─────────────────────────────────
        bar_chart_2 = BarChart()
        bar_chart_2.title = "Top 5 Products by Revenue"
        bar_chart_2.y_axis.title = "Revenue"
        bar_chart_2.x_axis.title = "Product"

        prod_start = region_rows + 1
        prod_data = Reference(
            charts_ws,
            min_col=2, max_col=2,
            min_row=prod_start, max_row=prod_start + len(results["top_product"])
        )
        prod_labels = Reference(
            charts_ws,
            min_col=1,
            min_row=prod_start + 1, max_row=prod_start + len(results["top_product"])
        )
        bar_chart_2.add_data(prod_data, titles_from_data=True)
        bar_chart_2.set_categories(prod_labels)
        charts_ws.add_chart(bar_chart_2, "D35")

        logger.info("Charts sheet written")

    logger.info(f"Report saved: {output_path}")