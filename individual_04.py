import math
import sys

if __name__ == "__main__":
    x = float(input("Введите x (от -1 до 1): "))
    n = int(input("Введите целый порядок n (от 0 до 5): "))

    if not (-1.0 <= x <= 1.0 and 0 <= n <= 5):
        print("Ошибка: требуется -1 <= x <= 1 и целое 0 <= n <= 5",
              file=sys.stderr)
        sys.exit(1)

    eps = 1e-10
    max_terms = 1000
    k = 0
    half_x = x / 2.0
    term = (half_x ** n) / math.factorial(n)
    total = term
    terms_count = 1

    while abs(term) > eps:
        if terms_count >= max_terms:
            print("Превышен предел числа членов ряда",
                  file=sys.stderr)
            sys.exit(1)

        term *= (half_x ** 2) / ((k + 1) * (k + n + 1))
        k += 1
        total += term
        terms_count += 1

    remainder_bound = abs(term)

    # Независимый проверочный расчёт первых 50 членов по исходной формуле
    direct_terms = []
    for j in range(50):
        val = (half_x ** (2 * j + n)) / (
            math.factorial(j) * math.factorial(j + n)
        )
        direct_terms.append(val)
    reference = math.fsum(direct_terms)
    diff = abs(total - reference)

    print(f"I_{n}({x}) = {total:.10f}")
    print(f"Включено членов: {terms_count}")
    print(f"Оценка остатка: {remainder_bound:.3e}")
    print(f"Проверочный расчёт (50 членов): {reference:.10f}")
    print(f"Расхождение: {diff:.3e}")
