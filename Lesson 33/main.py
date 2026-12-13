import threading

# Общая переменная, которую будем изменять
counter = 0

def increment():
    global counter
    for _ in range(100000):
        counter += 1

# Создаём 5 потоков, которые будут увеличивать counter
threads = [threading.Thread(target=increment) for _ in range(5)]

# Запускаем все потоки
for thread in threads:
    thread.start()

# Ждём, пока все потоки завершатся
for thread in threads:
    thread.join()

# Ожидаемое значение counter: 500000 (5 потоков * 100000 итераций)
print(f"Counter value: {counter}")