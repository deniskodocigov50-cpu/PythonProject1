import asyncio
import random

#Список url-адресов
urls = [
    "http://example.com/page1",
    "http://example.com/page2",
    "http://example.com/page3",
]

async def download(url):
    """Симулирует загрузку страницы."""
    print(f"Начинаю загрузку: {url}")
    await asyncio.sleep(random.uniform(1,5))
    print(f"Загркузка завершена: {url}")

async def main():
    tasks = []
    for url in urls:
        task = asyncio.create_task(download(url))
        tasks.append(task)

    for task in tasks:
        await task

asyncio.run(main())