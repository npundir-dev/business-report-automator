from utils.logger import get_logger
import pandas as pd

logger = get_logger(__name__)

def analyze(df: pd.DataFrame) -> dict:
    try:
        logger.info("Calculating revenue column")
        df['Revenue']= df['Quantity'] * df["Unit Price"]

        logger.info("Building aggregations")
        return {
            "data": df,
            "by_category": df.groupby("Category")["Revenue"].sum().reset_index(),
            "by_region": df.groupby("Region")["Revenue"].sum().reset_index(),
            "top_product": df.groupby("Product")["Revenue"].sum().nlargest(5).reset_index(),        
            "top_salespeople": df.groupby("Salesperson")["Revenue"].sum().nlargest(3).reset_index() 
            }
    except Exception as e:
        logger.error(f"Analysis failed: {e}")
        raise