# Group: ЭФБО-XX-25
# Student: Фамилия Имя
# Контрольная работа №2, Задание 1, Вариант 10
#
# Условие: Электронный замок кодирует каждый символ 4 битами.
# Определите объём информации пароля длиной 10 символов.

import math

BITS_PER_SYMBOL = 4      # i — бит на один символ (дано)
PASSWORD_LENGTH = 10     # K — длина пароля


def main() -> None:
    # 1. Мощность алфавита: N = 2^i
    n = 2 ** BITS_PER_SYMBOL
    # 2. Количество информации одного символа: i = log2(N)
    i = math.log2(n)
    # 3. Объём пароля: I = K * i
    total_bits = PASSWORD_LENGTH * i
    total_bytes = total_bits / 8

    print("Задание 1, вариант 10")
    print(f"1. Мощность алфавита N = 2^i = 2^{BITS_PER_SYMBOL} = {n} символов")
    print(f"2. Количество информации одного символа i = log2({n}) = {i:g} бита")
    print(f"3. Объём пароля I = K * i = {PASSWORD_LENGTH} * {i:g} = {total_bits:g} бит")
    print(f"4. В байтах: {total_bits:g} / 8 = {total_bytes:g} байт")
    print(f"5. В других системах счисления: {int(total_bits)} бит = "
          f"{bin(int(total_bits))[2:]}(2) = {hex(int(total_bits))[2:].upper()}(16) бит")
    print("   Контрольные биты (чётность/троирование) в условии не указаны — объём не меняется.")
    print(f"Ответ: {total_bits:g} бит = {total_bytes:g} байт")


if __name__ == "__main__":
    main()
