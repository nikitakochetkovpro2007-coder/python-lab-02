import math
import sys

if __name__ == "__main__":
    a = float(input("Введите коэффициент a (a != 0): "))
    b = float(input("Введите коэффициент b: "))
    c = float(input("Введите коэффициент c: "))

    if math.isclose(a, 0.0, abs_tol=1e-12):
        print("Ошибка: коэффициент a не должен быть равен 0",
              file=sys.stderr)
        sys.exit(1)

    discriminant = b ** 2 - 4 * a * c

    if discriminant < 0:
        print("Действительных корней нет")
    else:
        sqrt_d = math.sqrt(discriminant)
        t1 = (-b - sqrt_d) / (2 * a)
        t2 = (-b + sqrt_d) / (2 * a)
        if t1 > t2:
            t1, t2 = t2, t1

        roots = []
        if t1 > 0 and not math.isclose(t1, 0.0, abs_tol=1e-12):
            roots.append(-math.sqrt(t1))
        if t2 > 0 and not math.isclose(t2, 0.0, abs_tol=1e-12):
            roots.append(-math.sqrt(t2))
        if (math.isclose(t1, 0.0, abs_tol=1e-12)
                or math.isclose(t2, 0.0, abs_tol=1e-12)):
            roots.append(0.0)
        if (t2 > 0 and not math.isclose(t2, 0.0, abs_tol=1e-12)
                and not math.isclose(t1, t2, abs_tol=1e-12)):
            roots.append(math.sqrt(t2))
        if t1 > 0 and not math.isclose(t1, 0.0, abs_tol=1e-12):
            roots.append(math.sqrt(t1))

        if not roots:
            print("Действительных корней нет")
        else:
            formatted = ", ".join(f"{r:.6f}" for r in roots)
            print(f"Действительные корни: {formatted}")
