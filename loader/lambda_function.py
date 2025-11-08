import logging
import os
from datetime import date
from loader.loader import load_to_warehouse

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def lambda_handler(event, context) -> dict:
    """_summary_

    Args:
        event (_type_): _description_
        context (_type_): _description_

    Returns:
        dict: _description_
    """
    
    bucket = event["bucket"] 
    key = event["key"]
    
    today = date.today()
    year = today.year
    month = today.month
    
    file_name = f"{today}-{os.path.basename(key)}"
    
    new_key = f"processed/{year}/{month}/{file_name}"
    
    load_to_warehouse(file=key, bucket_name=bucket, key=new_key)
    
    
    return {
        "bucket": bucket,
        "key": new_key,
        "status": "sucess"
    }