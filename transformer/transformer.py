import logging
from pathlib import Path
from datetime import date
import pandas as pd
from shared.config import column_map


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def data_transformer(file: Path) -> str:
    """A function to transform a csv file

    Args:
        file (Path): Path to the file 

    Returns:
        str: Status of the transformation 
    """
    today = date.today() 
    
    logger.info("Transforming Stripe data into a DataFrame...")
    
    df = pd.read_csv(file)
    
    logger.info("Dataframe transformation completed")

    logger.debug(f"Columns available: {df.columns.tolist()}")
    
    logger.info("Renaming Columns...")
    df = df[list(column_map.keys())].rename(columns=column_map)

    df["Amount ($)"] = df["Amount ($)"] / 100
    df["Date"] = pd.to_datetime(df["Date"], unit="s")

    filename = f"{today}-stripe.csv"
    df.to_csv(filename, index=False)
    
    logger.info(f"Processed CSV file saved as {filename}")
    
    return "completed"
    