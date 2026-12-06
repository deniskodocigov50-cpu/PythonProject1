import re
text = "Это текст в котором есть повторяющиеся слова слова"
patern = r"\b(\w+)\s+\1\b"
duplicates = re.findall(patern, text)
print("Найденные повторяющиеся слова:",duplicates)