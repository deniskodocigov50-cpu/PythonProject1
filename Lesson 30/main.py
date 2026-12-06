from abc import ABC, abstractmethod

class DataManager(ABC):
    @abstractmethod
    def save(self, data):
        pass
    @abstractmethod
    def load(self):
        pass

class DatabaseDataManager(DataManager):
    def __init__(self):
        self.data = None
    def save(self, data):
        pass
    def load(self):
        return self.data

class FileDataManager(DataManager):
    def save(self, data):
        with open('data.txt', 'w', encoding='utf-8') as file:
            file.write(data)

    def load(self):
        with open('data.txt', 'r', encoding='utf-8') as file:
            return file.read()

adm = FileDataManager()
adm.save('Какой нибудь текств бд')
print(adm.load())

fdm = FileDataManager()
fdm.save('Какой нибудь текст в файле')
print(adm.load())