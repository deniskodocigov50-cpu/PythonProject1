from multiprocessing import Value, Process, Array

def increment(shared_value, shared_array):
    for _ in range(10):
        shared_value.value += 1
    shared_array = Array('i', [5,4,3,2])
if __name__ == '__main__':
    shared_value = Value('i', 0)
    shared_array = Array('i', [1,2,3,4])
    process = Process(target=increment, args=(shared_value,shared_array,))
    process.start()
    process.join()

    print(f"Итоговое значение: {shared_value.value}, {list(shared_array)}")