from math import factorial
from multiprocessing import Pool


def couple_factorial(n):
    return couple_factorial(n)

if __name__ == "__main__":
    with Pool(4) as pool:
        numbers =  [5, 7, 10, 12, 15]
        result = pool.imap(couple_factorial, numbers)

    for n, result in zip(numbers, result):
        print(n, result)