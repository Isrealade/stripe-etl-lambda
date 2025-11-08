import logging
from pathlib import Path
import boto3
from botocore.exceptions import ClientError
from boto3.exceptions import S3UploadFailedError


logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

s3 = boto3.client('s3')

def load_to_warehouse(file: Path, bucket_name: str, key: str) -> dict:
    """A function to upload csv file to a s3 bucket

    Args:
        file (Path): The CSV file
        bucket_name (str): The s3 bucket name

    Returns:
        dict: JSOn response of the result
    """
    with open(file, "rb") as f:
        try:
            _response = s3.put_object(
                Body=f,
                Bucket=bucket_name,
                Key=key
            )
            logger.info(f"{file} moved to {bucket_name} sucessfully!")
        
        except (ClientError, S3UploadFailedError) as e:
            logger.error(e)
    
    logger.info(f"{file} loaded successfully to {bucket_name}!")