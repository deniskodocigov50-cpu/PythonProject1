from datetime import datetime, timedelta
import logging
from time import sleep

logger = logging.getLogger('example_logger')
logger.setLevel(logging.DEBUG)
logger.addHandler(logging.FileHandler('app1.log'))

logger.debug('debug message')
today = datetime.today()
print(today.strftime("%H:%M:%S %d/%m/%Y"))

date1 = datetime(2026, 11, 20)
date2 = datetime(2026, 11, 28)
delta = date2 - date1
print(delta.days)
print(type(delta))

