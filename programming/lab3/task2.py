a, b, c, d, e, f = map(
    int,
    input("Введите координаты a b c d e f через пробел: ").split(),
)


def solve(a, b, c, d, e, f):
    # Ход на ту же клетку не считается ходом
    if e == a and f == b:
        return False

    # Проверка, может ли слон сходить в (e, f)
    if abs(e - a) != abs(f - b):
        return False

    # Проверка, попадает ли поле (e, f) под удар ладьи
    if e == c or f == d:
        return False

    return True


print(f"Безопасный ход слона возможен: {solve(a, b, c, d, e, f)}")
