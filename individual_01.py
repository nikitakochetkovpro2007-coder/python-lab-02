import sys

if __name__ == "__main__":
    month = int(input("Введите номер месяца (1-12): "))

    match month:
        case 1:
            print("Январь")
        case 2:
            print("Февраль")
        case 3:
            print("Март")
        case 4:
            print("Апрель")
        case 5:
            print("Май")
        case 6:
            print("Июнь")
        case 7:
            print("Июль")
        case 8:
            print("Август")
        case 9:
            print("Сентябрь")
        case 10:
            print("Октябрь")
        case 11:
            print("Ноябрь")
        case 12:
            print("Декабрь")
        case _:
            print("Ошибка: номер месяца должен быть от 1 до 12",
                  file=sys.stderr)
            sys.exit(1)
