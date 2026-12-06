import asyncio
import random

async def temp_sensor():
    """Симуляция работы датчиков темпиратуры"""
    for _ in range(5):
        await asyncio.sleep(random.uniform(1, 3))
        temp = random.uniform(-10, 35)
        print(f'[Темпиратура] Данные: {temp:.2f}')

async def humidity_sensor():
    """Симуляция работы датчиков влажности"""
    for _ in range(5):
        await asyncio.sleep(random.uniform(1, 3))
        humidity = random.uniform(30, 90)
        print(f'[Темпиратура] Данные: {humidity:.2f}')

async def main():
    print('Запуск системы мониторинга теплицы')

    temp_task = asyncio.create_task(temp_sensor())
    humidity_task = asyncio.create_task(humidity_sensor())

    await temp_task
    await humidity_task
    print('\nМониторинг завершен. Все данные собраны.')

asyncio.run(main())

