import asyncio
from datetime import datetime
import logging
import os
import re

# Настройка логирования
logging.basicConfig(
    filename="app_log.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8",
)

def load_tasks(filename="tasks.txt"):
    """Читает задачи из файла и находит время."""
    if not os.path.exists(filename):
        print(f"Ошибка: Файл {filename} не существует.")
        logging.error(f"Файл {filename} не существует.")
        return None

    try:
        with open(filename, "r", encoding="utf-8") as file:
            lines = [line.strip() for line in file if line.strip()]
    except Exception as e:
        print(f"Ошибка чтения файла: {e}")
        logging.error(f"Ошибка чтения файла: {e}")
        return None

    if not lines:
        print(f"Предупреждение: Файл {filename} пуст.")
        logging.warning(f"Файл {filename} пуст.")
        return None

    tasks = {}
    # Ищем время
    pattern = re.compile(r"\b([01]?\d|2[0-3]):([0-5]\d)\b")

    for line in lines:
        match = pattern.search(line)
        if match:
            task_time = f"{int(match.group(1)):02d}:{match.group(2)}"
            # Убираем лишнее
            description = line.replace(match.group(0), "").strip(" -")
            tasks[(task_time, description)] = task_time

    return tasks

async def check_notifications(active_tasks, done_tasks):
    """Проверяет текущее время и отправляет уведомления."""
    while True:
        now = datetime.now().strftime("%H:%M")

        for task in list(active_tasks.keys()):
            task_time, description = task
            if now == task_time and task not in done_tasks:
                print("\a")  # Звуковой сигнал
                msg = f"Напоминание: {task_time} - {description}"
                print(msg)
                logging.info(msg)

                # Удаляем задачу
                del active_tasks[task]
                done_tasks.add(task)

        await asyncio.sleep(1)

async def watch_file(filename, active_tasks, done_tasks):
    """Следит за изменениями"""
    last_tasks = set(active_tasks.keys())

    while True:
        await asyncio.sleep(3)
        current_data = load_tasks(filename)

        if current_data is None:
            break

        current_tasks = set(current_data.keys())

        if current_tasks != last_tasks:
            print("Задачи обновлены.")
            logging.info("Файл изменён, задачи обновлены.")

            # Добавляем новые задачи
            for task in current_tasks - last_tasks:
                done_tasks.discard(task)
                active_tasks[task] = current_data[task]
                print(f"Добавлена новая задача: {task[0]} - {task[1]}")
                logging.info(f"Добавлена новая задача: {task[0]} - {task[1]}")

            # Удаляем убранные
            for task in last_tasks - current_tasks:
                active_tasks.pop(task, None)
                done_tasks.discard(task)

            last_tasks = current_tasks

async def main():
    logging.info("Запуск программы.")
    filename = "tasks.txt"

    active_tasks = load_tasks(filename)

    if not active_tasks:
        print("Нет задач для обработки. Программа завершает работу.")
        logging.info("Нет задач для обработки. Программа завершает работу.")
        return

    print("Задачи загружены:")
    for task_time, description in active_tasks:
        print(f"{task_time} - {description}")
    print("\nПроверка задач запущена.\n")

    done_tasks = set()

    # Запускаем две задачи параллельно
    await asyncio.gather(
        check_notifications(active_tasks, done_tasks),
        watch_file(filename, active_tasks, done_tasks),
    )

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logging.info("Программа остановлена.")