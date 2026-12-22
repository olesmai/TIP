// Майстришин С. ЭФБО-13-26
// Контрольная работа №3. Задание №3, вопрос 10
// Напишите программу, которая считывает целое число и выводит его
// квадрат и куб.

#include <iostream>
#ifdef _WIN32
#include <windows.h>
#endif

using namespace std;

// Куб большего по модулю числа не помещается в тип long long
const long long MAX_NUMBER = 2097151;

int main() {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8); // чтобы русский текст выводился правильно
#endif

    long long n;
    cout << "Введите целое число: ";
    if (!(cin >> n)) {
        cout << "Ошибка: нужно ввести целое число." << endl;
        return 1;
    }

    if (n > MAX_NUMBER || n < -MAX_NUMBER) {
        cout << "Ошибка: число должно быть от " << -MAX_NUMBER
             << " до " << MAX_NUMBER << "." << endl;
        return 1;
    }

    cout << "Квадрат: " << n * n << endl;
    cout << "Куб: " << n * n * n << endl;
    return 0;
}
