from collections import Counter


def show_menu():
    print('\n1. Задание 1.9')
    print('2. Задание 2.9')
    print('3. Задание 3.9')
    print('0. Выход')


def read_array(name):
    while True:
        try:
            return list(map(int, input(f'Массив {name}: ').split()))
        except ValueError:
            print('Ошибка: введите целые числа через пробел.')


def task_1(array_a, array_b):
    count_a = Counter(array_a)
    count_b = Counter(array_b)
    return [x for x in count_a if count_a[x] == 1 and count_b[x] > 1]


def task_2(array_a, array_b):
    values_b = set(array_b)
    return [x for x in array_a if x not in values_b]


def task_3(array_a, array_b):
    count_a = Counter(array_a)
    count_b = Counter(array_b)
    return [x for x in count_a if count_a[x] == count_b[x] == 1]
