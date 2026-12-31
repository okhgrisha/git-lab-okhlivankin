a, b, c, d, e, f = map(int, input().split())


def solve(a, b, c, d, e, f):
    # Проверка, может ли слон сходить в (e, f)
    if abs(e - a) != abs(f - b):
        return False

    # Проверка, может ли ладья сходить в (e, f)
    if e == c or f == d:
        return False

    return True


print(solve(a, b, c, d, e, f))
