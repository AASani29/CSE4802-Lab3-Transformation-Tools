from loguru import logger

# Using @logger.catch to replace try/except
@logger.catch(level='CRITICAL', message="Not Good")
def func1(num1: int, num2: int):
    return num1 / num2

func1(2, 0)
