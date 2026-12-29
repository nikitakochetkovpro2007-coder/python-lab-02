if __name__ == "__main__":
    count = 0
    for number in range(10, 100):
        tens = number // 10
        units = number % 10
        digits_sum = tens + units

        if number % digits_sum == 0:
            print(f"Подходящее число: {number}")
            count += 1

    if count == 0:
        print("Нет подходящих значений")
    else:
        print(f"Всего найдено чисел: {count}")
