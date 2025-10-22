# ~ Logging and Observer Design Pattern ~

# Imports
import logging
import pandas as pd
from typing import List
from pathlib import Path

# Specify where the log file lives
LOG_FILE = Path("logs/calculator.log")

# Check that the log file exists
LOG_FILE.parent.mkdir(parents=True, exist_ok=True)

# Write logs to the log file
logging.basicConfig(
    filename = LOG_FILE,
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
)

# Create a named logger 
logger = logging.getLogger(__name__)