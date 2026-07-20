import logging
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict

from config import LOG_FILE_PATH
from extract import extract_all
from transform import transform_all
from load import load_data, write_pipeline_log
from setup_database import create_database

Path(LOG_FILE_PATH).parent.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler(LOG_FILE_PATH, encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)

def run_pipeline() -> Dict:
    started_at = datetime.now(timezone.utc)
    start_time = time.perf_counter()

    log_document = {
        "run_started_at": started_at,
        "status": "running",
        "records_processed": 0,
        "source_counts": {},
        "error_message": None,
    }

    try:
        logger.info("Pipeline started")

        create_database()

        raw_data = extract_all()
        logger.info(
            "Extraction completed: sales=%s, customers=%s, weather=%s",
            len(raw_data["sales"]),
            len(raw_data["customers"]),
            len(raw_data["weather"]),
        )

        clean_data = transform_all(raw_data)
        logger.info(
            "Transformation completed: sales=%s, customers=%s, weather=%s",
            len(clean_data["sales"]),
            len(clean_data["customers"]),
            len(clean_data["weather"]),
        )

        loaded_counts = load_data(clean_data)
        total_records = sum(loaded_counts.values())

        log_document.update(
            {
                "status": "success",
                "records_processed": total_records,
                "source_counts": loaded_counts,
            }
        )
        logger.info("Load completed: %s records processed", total_records)

    except Exception as exc:
        log_document.update(
            {
                "status": "failure",
                "error_message": str(exc),
            }
        )
        logger.exception("Pipeline failed")
        raise

    finally:
        finished_at = datetime.now(timezone.utc)
        duration_seconds = round(time.perf_counter() - start_time, 3)
        log_document.update(
            {
                "run_finished_at": finished_at,
                "duration_seconds": duration_seconds,
            }
        )

        try:
            write_pipeline_log(log_document)
        except Exception:
            logger.exception("Unable to write the pipeline log to MongoDB")

    logger.info("Pipeline finished successfully")
    return log_document

if __name__ == "__main__":
    result = run_pipeline()
    print(result)
