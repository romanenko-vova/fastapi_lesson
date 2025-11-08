import time
import asyncio
async def f1():
    print('f1 start')
    print('f1 middle')
    await asyncio.sleep(3)
    print('f1 end')

async def f2():
    print('f2 start')
    await asyncio.sleep(5)
    print('f2 end')
    
async def f3():
    print('f3 start')
    await asyncio.sleep(2)
    x = 0
    for i in range(200000000):
        x += i
    print(x)
    print('f3 end')

async def main():
    task1 = asyncio.create_task(f1())
    task2 = asyncio.create_task(f2())
    task3 = asyncio.create_task(f3())
    await asyncio.gather(task1, task2, task3)

time_start = time.time()
asyncio.run(main())
time_end = time.time()
print(f'Время: {time_end - time_start}')