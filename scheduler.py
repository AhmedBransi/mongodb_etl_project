import time
import schedule

from config import PIPELINE_INTERVAL_MINUTES
from pipeline import run_pipeline

def safe_run() -> None:
    try:
        run_pipeline()
    except Exception:
        # The error is already recorded by pipeline.py.
        pass

if __name__ == "__main__":
    print(
        f"Scheduler started. Pipeline runs every "
        f"{PIPELINE_INTERVAL_MINUTES} minute(s)."
    )

    safe_run()

    schedule.every(PIPELINE_INTERVAL_MINUTES).minutes.do(safe_run)

    while True:
        schedule.run_pending()
        time.sleep(1)
