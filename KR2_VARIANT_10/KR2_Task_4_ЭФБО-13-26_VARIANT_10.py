# Group: ЭФБО-13-26
# Student: Фамилия Имя
# Контрольная работа №2, Задание 4, Вариант 10
#
# Ситуация: зарядка АКБ.
# Входы (в этом порядке):
#   BatteryLow — аккумулятор разряжен;
#   GridOK     — сеть есть;
#   OverTemp   — перегрев.
# Выход:
#   ChargeEnable — заряд разрешён.
#
# 1. Условие срабатывания: заряд разрешён, когда аккумулятор разряжен,
#    сеть есть и нет перегрева.
# 2. Таблица истинности печатается программой.
# 3. Логическое выражение (по единственной строке с выходом 1, 1 1 0 → 1):
#       ChargeEnable = BatteryLow ∧ GridOK ∧ ¬OverTemp
#    Это одна конъюнкция трёх переменных: она уже минимальна, упростить нельзя.
#    Через импликацию: ChargeEnable = ¬(BatteryLow ∧ GridOK → OverTemp).
# 4. Функция ниже принимает 0/1 и возвращает 0/1.
#
# Пример ввода:  1 1 0
# Пример вывода: 1

from itertools import product


def charge_enable(battery_low: int, grid_ok: int, over_temp: int) -> int:
    return int(bool(battery_low) and bool(grid_ok) and not over_temp)


def main() -> None:
    print("ChargeEnable = BatteryLow ∧ GridOK ∧ ¬OverTemp\n")
    print("BatteryLow GridOK OverTemp | ChargeEnable")
    print("---------------------------+-------------")
    for bl, g, ot in product((0, 1), repeat=3):
        print(f"    {bl}        {g}       {ot}     |      {charge_enable(bl, g, ot)}")

    print("\nПример ввода:  1 1 0")
    print("Пример вывода:", charge_enable(1, 1, 0))

    try:
        raw = input("\nВведите BatteryLow GridOK OverTemp через пробел (0/1): ")
    except EOFError:
        print()
        return
    vals = [int(x) for x in raw.split()]
    if len(vals) != 3 or any(v not in (0, 1) for v in vals):
        print("Нужно ввести три значения 0 или 1.")
        return
    print(charge_enable(*vals))


if __name__ == "__main__":
    main()
