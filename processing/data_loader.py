from pathlib import Path
import pandas as pd
from utils.logger import get_logger

logger = get_logger(__name__)

EXPECTED = ["Date", "Product", "Category", "Quantity", "Unit Price", "Region", "Salesperson"]


def load_csv(filepath : str) -> pd.DataFrame:
    try:
        logger.info(f"Loading csv from {filepath}")
        df = pd.read_csv(filepath)

        missing = [col for col in EXPECTED if col not in df.columns.to_list()]

        if missing:
            raise ValueError(f"Missing required column: {missing}")
        
        logger.info(f"loaded {len(df)} rows succesfully")
        return df
    except ValueError as e:
        logger.error(f"Column validation failed: {e}")
        raise

    except FileNotFoundError:
        logger.error(f"File not found: {filepath}")
        raise