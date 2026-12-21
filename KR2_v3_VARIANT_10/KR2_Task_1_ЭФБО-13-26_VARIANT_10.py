# Group: ЭФБО-13-26
# Student: Фамилия Имя
from math import *

k = 64
l = ceil(log2(k))
d = l * 60

print("N =", k)
print("Одно измерение: I = log2(64) =", l, "бит =", l / 8, "байт")
print("60 измерений:", l, "* 60 =", d, "бит =", d / 8, "байт")
print("Ответ:", d, "бит =", int(d / 8), "байт")
