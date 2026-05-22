from processing.silver_processing import process_silver_data
import pandas as pd
import logging


def silver_pipeline(
        bronze_data : pd.DataFrame
    ) -> pd.DataFrame:
    """
    Execute the Silver layer pipeline.

    This function processes the Bronze layer data by applying
    cleansing, standardization, and transformation rules to
    generate Silver layer data.

    Args:
        bronze_data (pd.DataFrame):
            Raw data extracted from the Bronze layer.

    Returns:
        pd.DataFrame:
            A processed and standardized DataFrame
            representing the Silver layer data.
    """
    logging.info('Silver layer process initialized...')
    silver_data = process_silver_data(bronze_data)
    logging.info('Silver layer process completed!')

    return silver_data