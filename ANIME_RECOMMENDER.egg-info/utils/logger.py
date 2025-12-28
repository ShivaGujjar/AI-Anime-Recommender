"""
Logging utility module for the ANIME-RECOMMENDER project.
This module configures and provides logging functionality with daily log files.
"""

import logging
import os
from datetime import datetime

# Define the directory where log files will be stored
LOGS_DIR = "logs"

# Create the logs directory if it doesn't exist
# exist_ok=True prevents errors if the directory already exists
os.makedirs(LOGS_DIR, exist_ok=True)

# Create a log file name with current date in format: log_YYYY-MM-DD.log
# This ensures each day has its own log file for easier tracking and debugging
LOG_FILE = os.path.join(LOGS_DIR, f"log_{datetime.now().strftime('%Y-%m-%d')}.log")

# Configure the basic logging settings for the application
logging.basicConfig(
    filename=LOG_FILE,  # File where log messages will be written
    format='%(asctime)s - %(levelname)s - %(message)s',  # Log format: timestamp - level - message
    level=logging.INFO  # Set minimum log level to INFO (INFO, WARNING, ERROR, CRITICAL will be logged)
)


def get_logger(name):
    """
    Get a logger instance with the specified name.
    
    This function creates and returns a logger instance that can be used
    throughout the application for logging messages. The logger is configured
    to write to the daily log file.
    
    Args:
        name (str): Name of the logger, typically the module name (e.g., __name__)
        
    Returns:
        logging.Logger: Configured logger instance that can be used for logging
        
    Example:
        logger = get_logger(__name__)
        logger.info("Application started")
        logger.error("An error occurred")
    """
    # Get or create a logger with the specified name
    logger = logging.getLogger(name)
    
    # Set the logging level to INFO for this logger
    # This ensures INFO, WARNING, ERROR, and CRITICAL messages are logged
    logger.setLevel(logging.INFO)
    
    # Return the configured logger instance
    return logger