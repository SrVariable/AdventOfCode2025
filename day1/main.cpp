#include <iostream>
#include <fstream>
#include <cstdlib>

int mod(int n1, int n2) {
    return (n1 % n2 + n2) % n2;
}

void partOne(const std::string& filename) {
    std::ifstream file(filename);
    if (!file.is_open()) {
        return;
    }

    std::string line;
    int dial = 50;
    int count = 0;
    while (std::getline(file, line)) {
        const char direction = line[0];
        const std::string numStr = line.substr(1);
        const int num = std::atoi(numStr.c_str());

        if (direction == 'L') {
            dial = mod(dial - num, 100);
        } else if (direction == 'R') {
            dial = mod(dial + num, 100);
        }

        if (dial == 0) {
            count++;
        }
    }
    std::cout << "Result is: " << count << std::endl;
    file.close();
}

void partTwo(const std::string& filename) {
    std::ifstream file(filename);
    if (!file.is_open()) {
        return;
    }

    std::string line;
    int dial = 50;
    int count = 0;
    while (std::getline(file, line)) {
        const char direction = line[0];
        const std::string numStr = line.substr(1);
        int num = std::atoi(numStr.c_str());
        
        while (num > 100) {
            count++;
            num -= 100;
        }

        if (direction == 'L') {
            if (dial - num <= 0 && dial != 0) {
                count++;
            }
            dial = mod(dial - num, 100);
        } else if (direction == 'R') {
            if (dial + num >= 100 && dial != 0) {
                count++;
            }
            dial = mod(dial + num, 100);
        }
    }

    std::cout << "Result is: " << count << std::endl;
    file.close();
}

int main(int argc, char** argv) {
    std::string filename = "input.txt";
    if (argc > 1) {
        filename = argv[1];
    }

    partOne(filename);
    partTwo(filename);

    return 0;
}
