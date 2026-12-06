import logging

order_logger = logging.getLogger('order_logger')

order_logger.setLevel(logging.ERROR)

file_handler = logging.FileHandler('order_errors.log', encoding='utf-8')
file_handler.setLevel(logging.ERROR)

formatter = logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)

order_logger.addHandler(file_handler)

try:
    raise ValueError('Некоректные данные')
except ValueError as e:
    order_logger.error(f"Ошибка обработки заказов: {e}")

