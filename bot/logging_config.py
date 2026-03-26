import logging
import os
from config.settings import LOG_DIR

def setup_logging():
    log_file = os.path.join(LOG_DIR, "bot.log")
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )