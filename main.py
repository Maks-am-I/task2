def read_array(name):
    while True:
        words = input(f'Массив {name}: ').split()
        array = []
        try:
            for word in words:
                array.append(int(word))
            return array
        except ValueError:
            print('Ошибка: введите целые числа через пробел.')


def task_1(array_a, array_b):
    result = []
    for number in array_a:
        # В A число встречается один раз, в B — несколько раз.
        if array_a.count(number) == 1 and array_b.count(number) > 1:
            result.append(number)
    return result


def task_2(array_a, array_b):
    result = []
    for number in array_a:
        # Добавляем число, если его нет в B.
        if number not in array_b:
            result.append(number)
    return result


def task_3(array_a, array_b):
    result = []
    for number in array_a:
        # Число встречается ровно один раз в каждом массиве.
        if array_a.count(number) == 1 and array_b.count(number) == 1:
            result.append(number)
    return result


def main():
    while True:
        print('\n1. Задание 1.9')
        print('2. Задание 2.9')
        print('3. Задание 3.9')
        print('0. Выход')
        choice = input('Выберите пункт: ').strip()

        if choice == '0':
            break
        if choice not in ['1', '2', '3']:
            print('Ошибка: неизвестный пункт меню.')
            continue

        array_a = read_array('A')
        array_b = read_array('B')

        if choice == '1':
            result = task_1(array_a, array_b)
        elif choice == '2':
            result = task_2(array_a, array_b)
        else:
            result = task_3(array_a, array_b)
        print('Результат:', result)


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nПрограмма завершена.')
