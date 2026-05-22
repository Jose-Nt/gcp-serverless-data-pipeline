from pipelines.bronze_pipeline import bronze_pipeline
from pipelines.silver_pipeline import silver_pipeline
from pipelines.gold_pipeline import gold_pipeline
from utils.setup_enviroment import setup_enviroment
from api.auth import require_token
from flask import Flask, jsonify
import traceback
import logging

app = Flask(__name__)

setup_enviroment()

@app.route("/run_etl", methods=["GET", "POST"])
@require_token
def run_etl():
    try:
        bronze_data = bronze_pipeline()
    except Exception as e:
        logging.error("Error during execution of bronze layer of ETL data pipeline")
        logging.error(traceback.format_exc())
        return jsonify({
            "status": "error",
            "message": f"Error during execution of bronze layer of ETL data pipeline: {str(e)}"
        }), 500
    
    try:
        silver_data = silver_pipeline(bronze_data)
    except Exception as e:
        logging.error("Error during execution of silver layer of ETL data pipeline")
        logging.error(traceback.format_exc())
        return jsonify({
            "status": "error",
            "message": f"Error during execution of silver layer of ETL data pipeline: {str(e)}"
        }), 500
    
    try:
        gold_pipeline(silver_data)
    except Exception as e:
        logging.error("Error during execution of gold layer of ETL data pipeline")
        logging.error(traceback.format_exc())
        return jsonify({
            "status": "error",
            "message": f"Error during execution of gold layer of ETL data pipeline: {str(e)}"
        }), 500
    
    return jsonify({
        "status": "success",
        "message": "Data pipeline run successfully!"
    }), 200

app.run(host="0.0.0.0", port=5000)