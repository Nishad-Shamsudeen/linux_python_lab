import logging

# Configure Logging
logging.basicConfig(
    level=logging.DEBUG,
    filename="app.log",
    format="%(asctime)s %(levelname)s %(message)s"
)

# create a named logger

logger = logging.getLogger(__name__)

logger.debug("Checking the variable values")
logger.info("Application started")
logger.warning("Low Disk space")
logger.error("DB Connection Failed")
logger.critical("Application Cannot Continue")
print("log file created")
