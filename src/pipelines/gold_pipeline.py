from processing.gold_processing import process_gold_data
import pandas as pd
import logging


def gold_pipeline(
        silver_data : pd.DataFrame 
    ) -> None:
    """
    Execute the Gold layer pipeline.

    This function processes the Silver layer data to generate
    business-ready Gold layer datasets optimized for data consumption.

    Args:
        silver_data (pd.DataFrame):
            Curated and standardized data from the Silver layer.

    Returns:
        None
    """
    logging.info('Gold layer process initialized...')
    gold_data = process_gold_data(silver_data)
    logging.info('Gold layer process completed!')