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
