"""Practical work 4. Working with a two-dimensional array (variant 18).
(Практическая работа 4. Работа с двумерным массивом, вариант 18.)
"""

import random

data = {"rows": 0, "cols": 0, "array": None}
TASKS = {}


def read_int(prompt, min_value=None, max_value=None):
    """Ask for an integer. (Запросите целое число.)
    Raise ValueError if the input is invalid.
    (Вызывает ValueError, если ввод неверен.)
    """
    try:
        value = int(input(prompt))
    except ValueError as exc:
        raise ValueError(
            "Enter an integer. (Введите целое число.)"
        ) from exc
    if min_value is not None and value < min_value:
        raise ValueError(
            f"The number must be at least {min_value}. "
            f"(Число должно быть не меньше {min_value}.)"
        )
    if max_value is not None and value > max_value:
        raise ValueError(
            f"The number must be at most {max_value}. "
            f"(Число должно быть не больше {max_value}.)"
        )
    return value


def set_size():
    """Item 1: enter the array size (width and height).
    (Пункт 1: введите размер массива (ширина и высота).)
    """
    cols = read_int(
        "Width (number of columns): (Ширина — количество столбцов) ", 1
    )
    rows = read_int(
        "Height (number of rows): (Высота — количество строк) ", 1
    )
    data["rows"], data["cols"] = rows, cols
    data["array"] = None
    print(
        f"Size set: {rows} rows x {cols} columns. "
        f"(Размер установлен: {rows} строк x {cols} столбцов.)"
    )


def require_size():
    """Check that the array size has already been entered.
    (Проверяет, что размер массива уже введён.)
    """
    if data["rows"] == 0:
        raise ValueError(
            "Enter the array size first (item 1). "
            "(Сначала введите размер массива — пункт 1.)"
        )


def create_manual():
    """Manual input: show the index of each element being entered.
    (Ручной ввод: показывает индекс каждого вводимого элемента.)
    """
    array = []
    for i in range(data["rows"]):
        row = []
        for j in range(data["cols"]):
            row.append(
                read_int(f"Element [{i}][{j}]: (Элемент [{i}][{j}]) ")
            )
        array.append(row)
    data["array"] = array
    print("Array created. (Массив создан.)")


def create_auto():
    """Fill the array with random integers from 0 to 100 inclusive.
    (Заполняет массив случайными целыми числами
    от 0 до 100 включительно.)
    """
    data["array"] = [
        [random.randint(0, 100) for _ in range(data["cols"])]
        for _ in range(data["rows"])
    ]
    print("Array created. (Массив создан.)")


def create_array():
    """Item 2: create the array (manually, automatically, back).
    (Пункт 2: создать массив (вручную, автоматически, назад).)
    """
    require_size()
    print("1. Manually (Вручную)")
    print("2. Automatically (Автоматически)")
    print("3. Back (Назад)")
    choice = input("Choose: (Выберите:) ").strip()
    if choice == "1":
        create_manual()
    elif choice == "2":
        create_auto()
    elif choice != "3":
        raise ValueError(
            "Choose 1, 2 or 3. (Выберите 1, 2 или 3.)"
        )


def require_array():
    """Check that the array has already been created.
    (Проверяет, что массив уже создан.)
    """
    if data["array"] is None:
        raise ValueError(
            "Create the array first (item 2). "
            "(Сначала создайте массив — пункт 2.)"
        )


def print_array(array):
    """Print the two-dimensional array row by row.
    (Выводит двумерный массив построчно.)
    """
    for row in array:
        print(" ".join(f"{x:5}" for x in row))


def show_array():
    """Item 3: show the created array.
    (Пункт 3: показать созданный массив.)
    """
    require_array()
    print_array(data["array"])


def task_a(array):
    """Sum of the elements whose row and column indices are both odd.
    (Сумма элементов, у которых и индекс строки,
    и индекс столбца нечётные.)
    """
    total = 0
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if i % 2 == 1 and j % 2 == 1:
                total += value
    print(
        "Sum of elements with both odd indices: "
        "(Сумма элементов с нечётными индексами:) ",
        total,
    )


TASKS["a"] = (
    "Sum of elements with both odd indices "
    "(Сумма элементов с нечётными индексами)",
    task_a,
)


def task_b(array):
    """Sum of the anti-diagonal and product of the main diagonal.
    (Сумма побочной диагонали и произведение главной диагонали.)
    """
    size = len(array)
    if any(len(row) != size for row in array):
        raise ValueError(
            "The array must be square to use diagonals. "
            "(Массив должен быть квадратным для работы "
            "с диагоналями.)"
        )
    anti_sum = sum(array[i][size - 1 - i] for i in range(size))
    main_product = 1
    for i in range(size):
        main_product *= array[i][i]
    print(
        "Sum of the anti-diagonal: "
        "(Сумма побочной диагонали:) ",
        anti_sum,
    )
    print(
        "Product of the main diagonal: "
        "(Произведение главной диагонали:) ",
        main_product,
    )


TASKS["b"] = (
    "Sum of the anti-diagonal and product of the main diagonal "
    "(Сумма побочной диагонали и произведение главной диагонали)",
    task_b,
)


def task_c(array):
    """Count of positive elements above the main diagonal.
    (Количество положительных элементов выше главной диагонали.)
    """
    count = 0
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if j > i and value > 0:
                count += 1
    print(
        "Positive elements above the main diagonal: "
        "(Положительных элементов выше главной диагонали:) ",
        count,
    )


TASKS["c"] = (
    "Count of positive elements above the main diagonal "
    "(Количество положительных элементов выше главной диагонали)",
    task_c,
)


def task_d(array):
    """Row with the largest sum of elements.
    (Строка с наибольшей суммой элементов.)
    """
    sums = [sum(row) for row in array]
    index = sums.index(max(sums))
    print(
        f"Row with the largest sum: index {index}, sum {sums[index]} "
        f"(Строка с наибольшей суммой: индекс {index}, "
        f"сумма {sums[index]})"
    )
    print("Row: (Строка:) ", array[index])


TASKS["d"] = (
    "Row with the largest sum of elements "
    "(Строка с наибольшей суммой элементов)",
    task_d,
)


def task_e(array):
    """Replace elements less than the sum of the first row with that sum.
    (Заменяет элементы, меньшие суммы первой строки, на эту сумму.)
    """
    limit = sum(array[0])
    for i, row in enumerate(array):
        for j, value in enumerate(row):
            if value < limit:
                array[i][j] = limit
    print("Sum of the first row: (Сумма первой строки:) ", limit)
    print_array(array)


TASKS["e"] = (
    "Replace elements less than the sum of the first row with that sum "
    "(Заменяет элементы, меньшие суммы первой строки, на эту сумму)",
    task_e,
)


def functions_menu():
    """Item 4: functions submenu (a-e) with a Back item.
    (Пункт 4: подменю функций (a–e) с пунктом «Назад».)
    """
    require_array()
    while True:
        print("\n--- Functions (Функции) ---")
        for letter, (description, _) in TASKS.items():
            print(f"{letter}) {description}")
        print("0) Back (Назад)")
        choice = input(
            "Choose a function: (Выберите функцию:) "
        ).strip().lower()
        if choice == "0":
            return
        if choice not in TASKS:
            print("Invalid item. (Неверный пункт.)")
            continue
        try:
            TASKS[choice][1](data["array"])
        except ValueError as error:
            print("Error: (Ошибка:) ", error)


def print_menu():
    """Print the main menu. (Выводит главное меню.)"""
    print("\n===== Menu (Меню) =====")
    print("1. Enter array size (Ввести размер массива)")
    print("2. Create array (Создать массив)")
    print("3. Show array (Показать массив)")
    print("4. Run functions (Выполнить функции)")
    print("5. Exit (Выход)")


def main():
    """Main loop of the program: show the menu and run the chosen item.
    (Главный цикл программы: показывает меню
    и выполняет выбранный пункт.)
    """
    while True:
        print_menu()
        choice = input("Choose an item: (Выберите пункт:) ").strip()
        try:
            if choice == "1":
                set_size()
            elif choice == "2":
                create_array()
            elif choice == "3":
                show_array()
            elif choice == "4":
                functions_menu()
            elif choice == "5":
                print("Program finished. (Программа завершена.)")
                break
            else:
                print(
                    "Invalid item. Choose from 1 to 5. "
                    "(Неверный пункт. Выберите от 1 до 5.)"
                )
        except ValueError as error:
            print("Input error: (Ошибка ввода:) ", error)


if __name__ == "__main__":
    main()