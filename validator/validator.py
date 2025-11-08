import logging
import os
from pathlib import Path
import pandas as pd 

logger = logging.getLogger(__name__)

def validate_file(filepath: Path) -> bool:
    """A function that validates if the file is valid

    Args:
        filepath (Path): The file to validate

    Returns:
        bool: Result of the function
    """
    maximum_size = 500
    file_size_mb = os.path.getsize(filepath) / (1024 * 1024)
    
    ## Validate file size 
    if file_size_mb > maximum_size:
        logger.error(f"File size is more then the maximum size: {maximum_size}")
        return False
    
    ## Validate file extension
    if not filepath.lower().endswith('.csv'):
        logger.error("Invalid file extension")
        return False
    
    ## Validate csv format
    if not pd.read_csv(filepath, nrows=5):
        return False