import time
def f1():
    print('f1 start')
    time.sleep(3)
    print('f1 end')

def f2():
    print('f2 start')
    time.sleep(5)
    print('f2 end')
    
def f3():
    print('f3 start')
    time.sleep(2)
    print('f3 end')

time_start = time.time()
f1()
f2()
f3()
time_end = time.time()
print(f'Время: {time_end - time_start}')