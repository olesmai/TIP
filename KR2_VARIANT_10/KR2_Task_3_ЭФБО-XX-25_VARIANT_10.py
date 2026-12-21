# Group: ЭФБО-XX-25
# Student: Фамилия Имя
# Контрольная работа №2, Задание 3, Вариант 10
#
# Упростить: F = (A ∧ B) ∨ (A ∧ ¬B ∧ C)
#
# Пошаговые преобразования:
#   F = (A ∧ B) ∨ (A ∧ ¬B ∧ C)
#     = A ∧ (B ∨ (¬B ∧ C))              [дистрибутивность: вынос A за скобки]
#     = A ∧ ((B ∨ ¬B) ∧ (B ∨ C))        [дистрибутивность ∨ относительно ∧]
#     = A ∧ (1 ∧ (B ∨ C))               [закон исключённого третьего: B ∨ ¬B = 1]
#     = A ∧ (B ∨ C)                     [1 ∧ X = X]
# Итог: F = A ∧ (B ∨ C)   (= (A ∧ B) ∨ (A ∧ C))

from itertools import product


def f_original(a: bool, b: bool, c: bool) -> bool:
    return (a and b) or (a and (not b) and c)


def f(a: bool, b: bool, c: bool) -> bool:
    """Минимизированная форма: F = A ∧ (B ∨ C)."""
    return a and (b or c)


def main() -> None:
    steps = [
        "F = (A ∧ B) ∨ (A ∧ ¬B ∧ C)",
        "  = A ∧ (B ∨ (¬B ∧ C))           [дистрибутивность]",
        "  = A ∧ ((B ∨ ¬B) ∧ (B ∨ C))     [дистрибутивность ∨ над ∧]",
        "  = A ∧ (1 ∧ (B ∨ C))            [B ∨ ¬B = 1]",
        "  = A ∧ (B ∨ C)                  [1 ∧ X = X]",
    ]
    print("\n".join(steps))
    print("Итог: F = A ∧ (B ∨ C)\n")

    print("Проверка (исходная = упрощённая):")
    print("A B C | исх. | упр.")
    for a, b, c in product((False, True), repeat=3):
        o, s = f_original(a, b, c), f(a, b, c)
        assert o == s
        print(f"{int(a)} {int(b)} {int(c)} |  {int(o)}   |  {int(s)}")
    print("Формулы эквивалентны на всех 8 наборах.")


if __name__ == "__main__":
    main()
