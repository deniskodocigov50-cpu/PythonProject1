import re
text = 'Пользователь написал: "Привет" и ушёл. А потом добавил: "Пока!"'
patern = r'"(.*?)"'
matches = re.findall(patern, text)
for match in matches:
    print(match)
