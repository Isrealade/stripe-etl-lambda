import logging
from transformer.transformer import data_transformer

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
         
    logger.info(f"Processing file {key} from bucket {bucket}")
    transformed_file = data_transformer(file=key)
    logger.info("Sending transformed file to loader....")
    
    
    return {
        "bucket": bucket,
        "key": transformed_file,
        "status": "transformed"
    }