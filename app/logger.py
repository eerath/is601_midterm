import logging
import os

LOG_FILE = os.getenv("CALCULATOR_LOG_FILE", "logs/calculator.log")

# Create the logs directory if it doesn't exist
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# Configure logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# Optional: create a named logger for your app
logger = logging.getLogger("calculator")

logger.info("Logger initialized successfully.")