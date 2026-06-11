import sys
from loguru import logger

# Add stderr handler with extra context format
logger.add(sys.stderr, format="{time:MMMM D, YYYY > HH:mm:ss} | {level} | {message} | {extra}")

@logger.contextualize(seller_id="001", product_id="123")
def log():
    logger.info("A user requested a service.")

log()
