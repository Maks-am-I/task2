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


def main():
    tasks = {'1': task_1, '2': task_2, '3': task_3}
    while True:
        show_menu()
        choice = input('Выберите пункт: ').strip()
        if choice == '0':
            return
        if choice not in tasks:
            print('Ошибка: неизвестный пункт меню.')
            continue
        array_a = read_array('A')
        array_b = read_array('B')
        print('Результат:', tasks[choice](array_a, array_b))


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nПрограмма завершена.')
