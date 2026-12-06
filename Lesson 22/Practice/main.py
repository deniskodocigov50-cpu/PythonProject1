def count_unique(int_list: list[int]) -> dict[int,int]:
    """
    Возвращает словарь, где ключём является некоторое число, а значением количество счетчик дублирующих в списке.
    :param int_list: список чисел
    :return: словарь, где ключём является число, а значением количество счетчик дублирующих в списке
    """
    result = dict()
    for item in int_list:
        if item not in result:
            result[int] = 0
        result[item] += 1
    return result


