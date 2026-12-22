// Майстришин С. ЭФБО-13-26
// Контрольная работа №3. Задание №2, вопрос 10
// Создайте программу, которая считывает список имен из файла и генерирует
// случайные пароли для каждого имени, записывая их в новый файл.
//
// Входной файл:  names.txt (одно имя в строке)
// Выходной файл: passwords.txt (строки вида "имя: пароль")

#include <fstream>
#include <iostream>
#include <random>
#include <string>
#ifdef _WIN32
#include <windows.h>
#endif

using namespace std;

const int PASSWORD_LENGTH = 10;

// Составляет пароль заданной длины из случайных символов
string generatePassword(int length, mt19937& generator) {
    const string symbols =
        "abcdefghijklmnopqrstuvwxyz"
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        "0123456789"
        "!@#$%&*";
    uniform_int_distribution<int> randomIndex(0, (int)symbols.size() - 1);

    string password;
    for (int i = 0; i < length; i++) {
        password += symbols[randomIndex(generator)];
    }
    return password;
}

int main() {
#ifdef _WIN32
    SetConsoleOutputCP(CP_UTF8); // чтобы русский текст выводился правильно
#endif

    ifstream input("names.txt");
    if (!input) {
        cout << "Ошибка: не удалось открыть файл names.txt." << endl;
        return 1;
    }

    ofstream output("passwords.txt");
    if (!output) {
        cout << "Ошибка: не удалось создать файл passwords.txt." << endl;
        return 1;
    }

    random_device seed;
    mt19937 generator(seed());

    string name;
    int count = 0;
    while (getline(input, name)) {
        // Убираем символ '\r', если файл был создан в Windows
        if (!name.empty() && name.back() == '\r') {
            name.pop_back();
        }
        // Пустые строки пропускаем
        if (name.empty()) {
            continue;
        }
        output << name << ": " << generatePassword(PASSWORD_LENGTH, generator) << endl;
        count++;
    }

    cout << "Создано паролей: " << count << ". Результат записан в passwords.txt." << endl;
    return 0;
}
