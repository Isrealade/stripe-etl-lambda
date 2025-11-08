import logging
import os
from datetime import date
from pathlib import Path
import boto3
from validator import validate_file
from shared.utils import move_to_failed_bucket

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

s3 = boto3.client('s3')

def lambda_handler(event, context) -> dict:
    """Lambda function for file validator

    Args:
        event (_type_): _description_
        context (_type_): _description_

    Returns:
        dict: _description_
    """
    record = event['Records'][0]
    bucket_name = record['s3']['bucket']['name']
    file_key = record['s3']['object']['key']
    
    today = date.today()
    
    file_name = f"{today}-{os.path.basename(file_key)}"

    logger.info(f"New file uploaded: {file_key} in bucket {bucket_name}")

    download_path = f"/tmp/{Path(file_key).name}"
    
    s3.download_file(
        Bucket=bucket_name, 
        Key=file_key,
        Filename=download_path
        )

    if validate_file(download_path):
        logger.info(f"{file_key} is valid, sending to transformer...")
        return {
            "bucket": bucket_name, 
            "key": file_key, 
            "status": "valid"
        }
    else:
        logger.warning(f"{file_name} failed validation")
        move_to_failed_bucket(bucket_name=bucket_name, file_name=file_name)
        return {
            "bucket": bucket_name, 
            "key": file_key, 
            "status": "failed"
        }