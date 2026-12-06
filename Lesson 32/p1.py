import asyncio
import random

async def temp_sensor():
    """Симуляция работы датчиков темпиратуры"""
    print('Считывание данных с датчика температуры')
    await asyncio.sleep(random.uniform(1, 3))
    temp = random.uniform(-10, 35)
    print(f'[Темпиратура] Данные: {temp:.2f}')
    return temp

async def humidity_sensor():
    """Симуляция работы датчиков влажности"""
    print('Считывание данных с датчика влажности')
    await asyncio.sleep(random.uniform(1, 3))
    humidity = random.uniform(30, 90)
    print(f'[Влажность] Данные: {humidity:.2f}')
    return humidity

async def main():
    print('Запуск системы мониторинга теплицы...')

    results = await asyncio.gather(temp_sensor(), humidity_sensor())

    temp, humidity = results
    print(f'Средняя температура: {temp:.2f}C')
    print(f'Средняя влажность: {humidity:.2f}%')

    print('\nМониторинг завершен. Все данные собраны.')

asyncio.run(main())

