// Майстришин С. ЭФБО-13-26
// Контрольная работа №3. Задание №1, вопрос 10
// Реализуйте рекурсивный алгоритм для нахождения наибольшего общего
// делителя (НОД) двух чисел.

#include <iostream>
#ifdef _WIN32
#include <windows.h>
#endif

using namespace std;

// Алгоритм Евклида: НОД(a, b) = НОД(b, a % b), а НОД(a, 0) = |a|
long long gcdRecursive(long long a, long long b) {
    if (b == 0) {
        return a < 0 ? -a : a;
    }
    return gcdRecursive(b, a % b);
}

int main() {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8); // чтобы русский текст выводился правильно
#endif

    int a, b;
    cout << "Введите два целых числа: ";
    if (!(cin >> a >> b)) {
        cout << "Ошибка: нужно ввести два целых числа." << endl;
        return 1;
    }

    if (a == 0 && b == 0) {
        cout << "НОД(0, 0) не определён." << endl;
        return 1;
    }

    cout << "НОД(" << a << ", " << b << ") = " << gcdRecursive(a, b) << endl;
    return 0;
}
