import asyncio
import random

ports = [22, 80, 443, 8080, 3306]

async def check_port(port):
    """Симуляция проверки порта"""
    delay = random.uniform(1, 3)
    print(f'Проверка порта: {port} начата. Займет {delay:.2f} сек.')
    await asyncio.sleep(delay)
    is_open = random.choice([True, False])
    if is_open:
        print(f'Порт {port} открыт.')
    else:
        print(f'Порт {port} закрыт')

async def main():
    print('Начинаем сканирование портов...\n')
    tasks = [check_port(port) for port in ports]
    await asyncio.gather(*tasks)
    print('Сканирование завершено.')

asyncio.run(main())