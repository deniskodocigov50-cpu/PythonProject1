from multiprocessing import Queue, Process


def power_numbers(ln, exponent,result_queue):
    result = [num ** exponent for num in ln]
    result_queue.put(result)

if __name__ == '__main__':
    numbers = list(range(1,21))
    exponent = 2
    num_processes = 4
    result_queue = Queue()

    chunk_size = len(numbers) // num_processes
    processes = []

    for i in range(num_processes):
        start_idx = i * chunk_size
        end_idx = (i + 1) * chunk_size if i < num_processes - 1 else len(numbers)
        chunk = numbers[start_idx:end_idx]

        process = Process(target=power_numbers, args=(chunk, exponent, result_queue))
        processes.append(process)
        process.start()

    for process in processes:
        process.join()

    all_results = []
    while not result_queue.empty():
        all_results.append(result_queue.get())

    print("Результаты: ", all_results)



