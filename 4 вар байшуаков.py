def find_saddle_points(matrix):
    # Возвращает список седловых точек: (значение, строка, столбец).
    # Индексы считаются с нуля.
    n = len(matrix)
    result = []

    # Максимум каждого столбца считаем один раз заранее.
    col_max = [max(matrix[i][j] for i in range(n)) for j in range(n)]

    for i in range(n):
        row_min = min(matrix[i])  # минимум текущей строки
        for j in range(n):
            # Минимум в своей строке и максимум в своём столбце
            if matrix[i][j] == row_min and matrix[i][j] == col_max[j]:
                result.append((matrix[i][j], i, j))

    return result


def read_matrix():
    # Читает матрицу с клавиатуры. Пустой ввод: берём пример из задания.
    raw = input("Введите размер матрицы N (или нажмите Enter для примера): ").strip()

    if raw == "":
        return [
            [1, 2, 3],
            [4, 5, 6],
            [7, 8, 9],
        ]

    n = int(raw)
    if n <= 0:
        raise ValueError("N должно быть положительным числом")

    print(f"Введите матрицу построчно (N = {n}): целые числа через пробел.")
    matrix = []
    for _ in range(n):
        row = list(map(int, input().split()))
        if len(row) != n:
            raise ValueError(f"в каждой строке должно быть столько чисел, сколько N (N = {n})")
        matrix.append(row)

    return matrix


def main():
    try:
        matrix = read_matrix()
    except ValueError as error:
        print(f"Ошибка ввода: {error}")
        return

    print("\nМатрица:")
    for row in matrix:
        print(" ".join(f"{x:4}" for x in row))

    points = find_saddle_points(matrix)

    print()
    if not points:
        print("Седловых точек нет.")
    else:
        print("Седловые точки (индексы с нуля):")
        for value, i, j in points:
            print(f"  значение {value}, строка {i}, столбец {j}")


main()