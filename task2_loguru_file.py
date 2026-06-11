from loguru import logger

# Log to file with custom format
logger.add("app.log", format="{time:MMMM D, YYYY > HH:mm:ss!UTC} | {level} | {message}")

logger.info("Logging to file started.")
logger.warning("This is a warning saved to file.")
logger.error("This is an error saved to file.")

# Serialized logging
logger.add("app_serialized.log", format="{time:MMMM D, YYYY > HH:mm:ss!UTC} | {level} | {message}", serialize=True)
logger.info("This log entry is serialized as JSON.")

print("Check app.log and app_serialized.log files!")
