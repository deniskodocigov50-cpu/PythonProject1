import asyncio

async def print_message(message: str):
    await asyncio.sleep(1)
    print(message)

async def print_message_in_parallel():
    await asyncio.gather(
        print_message("world"),
        print_message("hello")
    )
asyncio.run(print_message_in_parallel())