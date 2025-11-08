import logging
from datetime import date
import boto3
from botocore import ClientError


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

def move_to_failed_bucket(bucket_name: str, file_name: str) -> str:
    """A function to move csv file to a bucket

    Args:
        bucket_name (str): The s3 bucket name
        file_name (str): The name of the file

    Returns:
        str: _description_
    """
    # Get the current date
    today = date.today()

    # Extract year, month, and day
    year = today.year
    month = today.month
    
    file_key = f"failed/{year}/{month}/{file_name}"
    
    logger.info(f"Moving object:{file_key} to failed bucket: {bucket_name}")
    
    s3 = boto3.client('s3')
    
    with open(file_key, "rb") as f:
        try:
            _response = s3.put_object(
                Body=f,
                Bucket=bucket_name,
                Key=file_key
            )
            logger.info(f"{file_key} moved sucessfuly!")
        except ClientError as e:
            logger.error(e)
    
    