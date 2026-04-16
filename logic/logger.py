import logging
import os
from datetime import datetime

def setup_logger():
    os.makedirs("logs", exist_ok=True)

    # prevent duplicate handlers
    if logging.getLogger().hasHandlers():
        logging.getLogger().handlers.clear()

    log_file = datetime.now().strftime("logs/run_%Y%m%d_%H%M%S.log")

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filename=log_file,
        filemode="w"
    )

    console = logging.StreamHandler()
    console.setLevel(logging.INFO)

    formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")
    console.setFormatter(formatter)

    logging.getLogger().addHandler(console)