#include <iostream>
#include <cmath>
#include <string>

using namespace std;

bool isPrime(long long x) {
    if (x < 2) return false;
    if (x == 2) return true;
    if (x % 2 == 0) return false;
    for (long long i = 3; i * i <= x; i += 2) {
        if (x % i == 0) return false;
    }
    return true;
}

long long countDivisors(long long x) {
    if (x <= 0) return 0;
    long long count = 0;
    for (long long i = 1; i * i <= x; ++i) {
        if (x % i == 0) {
            count += (i * i == x) ? 1 : 2;
        }
    }
    return count;
}

long long countPrimesUpTo(long long n) {
    long long total = 0;
    for (long long i = 2; i <= n; ++i) {
        if (isPrime(i)) total++;
    }
    return total;
}

int main(int argc, char* argv[]) {
    if (argc < 2) {
        cout << "{\"error\": \"Number argument missing\"}";
        return 1;
    }

    long long n = 0;
    try {
        n = stoll(argv[1]);
    } catch (...) {
        cout << "{\"error\": \"Invalid integer\"}";
        return 1;
    }

    if (n < 1 || n > 1000000000LL) {
        cout << "{\"error\": \"Enter a number between 1 and 1,000,000,000\"}";
        return 1;
    }

    bool prime = isPrime(n);
    long long divisors = countDivisors(n);
    long long primesCount = (n <= 5000000LL) ? countPrimesUpTo(n) : -1;

    cout << "{"
         << "\"n\": " << n << ", "
         << "\"is_prime\": " << (prime ? "true" : "false") << ", "
         << "\"divisor_count\": " << divisors << ", "
         << "\"primes_up_to_n\": " << primesCount
         << "}";

    return 0;
}