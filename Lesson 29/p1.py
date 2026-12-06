import re

text = "Мой номер телефона: +7 (123) 456-78-90, так же можно связаться со мной по номеру:+7 (987) 654-32-10."
patern = r'\+\d{1,3}\s?\(\d{3}\)\s?\d{3}-\d{2}-\d{2}'
phone_numbers = re.findall(patern, text)
print('Найденные телефонные номера:', phone_numbers)
