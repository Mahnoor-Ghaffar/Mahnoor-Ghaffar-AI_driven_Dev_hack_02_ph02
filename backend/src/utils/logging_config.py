import logging
import sys
from datetime import datetime
from typing import Dict, Any

# Create custom logger
logger = logging.getLogger("todo_app")
logger.setLevel(logging.DEBUG)

# Create handlers
console_handler = logging.StreamHandler(sys.stdout)
console_handler.setLevel(logging.INFO)

# Create formatters and add it to handlers
console_format = logging.Formatter(
    '%(asctime)s - %(name)s - %(levelname)s - %(funcName)s:%(lineno)d - %(message)s'
)
console_handler.setFormatter(console_format)

# Add handlers to the logger
logger.addHandler(console_handler)

# Configure root logger
logging.basicConfig(level=logging.INFO)

def log_request(user_id: str, endpoint: str, method: str, ip_address: str = None) -> None:
    """Log API request information."""
    logger.info(f"REQUEST - User: {user_id}, Endpoint: {method} {endpoint}, IP: {ip_address}")

def log_error(error: Exception, context: str = "") -> None:
    """Log error with context."""
    logger.error(f"ERROR - Context: {context}, Message: {str(error)}", exc_info=True)

def log_info(message: str) -> None:
    """Log info message."""
    logger.info(message)