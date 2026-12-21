# Group: ЭФБО-13-26
# Student: Фамилия Имя
# Задание 3, вариант 10: F = (A ∨ B) ∧ (B ∨ ¬C) ∧ (A ∨ C)
#
# F = (A ∨ B) ∧ (B ∨ ¬C) ∧ (A ∨ C)
#   = (B ∨ ¬C) ∧ (A ∨ C)                 [закон склеивания (консенсус):
#                                         (B ∨ ¬C)(A ∨ C) ≤ (A ∨ B), скобка (A ∨ B) лишняя]
#   = A∧B ∨ B∧C ∨ A∧¬C ∨ C∧¬C            [дистрибутивность, раскрываем скобки]
#   = A∧B ∨ B∧C ∨ A∧¬C                   [C ∧ ¬C = 0, X ∨ 0 = X]
#   = B∧C ∨ A∧¬C                         [консенсус: A∧B = A∧B∧(C ∨ ¬C) поглощается
#                                         слагаемыми B∧C и A∧¬C]
# Итог: F = (B ∧ C) ∨ (A ∧ ¬C)


def f(a: bool, b: bool, c: bool) -> bool:
    return (b and c) or (a and not c)


def f_orig(a, b, c):
    return (a or b) and (b or not c) and (a or c)


print("A B C | исходная | упрощённая")
for a in (0, 1):
    for b in (0, 1):
        for c in (0, 1):
            print(a, b, c, "|", int(bool(f_orig(a, b, c))), "       |", int(bool(f(a, b, c))))
