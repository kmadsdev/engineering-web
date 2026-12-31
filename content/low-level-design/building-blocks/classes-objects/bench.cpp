// Time to add up balances in four layouts, and time of one withdraw. Run by bench.py.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <memory>
#include <numeric>
#include <random>
#include <vector>
using Clock = std::chrono::steady_clock;

struct Account {
    int64_t id, balance;
    int32_t currency;
    uint8_t status;
    __attribute__((noinline)) bool withdraw(int64_t cents) {
        if (cents <= 0 || cents > balance) return false;
        balance -= cents;
        return true;
    }
};
template <class F> double ns(size_t n, F work) {            // median of 7 rounds, ns per account
    size_t repeat = std::max<size_t>(1, 20'000'000 / n);
    std::vector<double> t;
    for (int r = 0; r < 7; r++) {
        auto start = Clock::now();
        for (size_t i = 0; i < repeat; i++) work();
        t.push_back(std::chrono::duration<double, std::nano>(Clock::now() - start).count() / n / repeat);
    }
    std::sort(t.begin(), t.end());
    return t[3];
}
int main() {
    std::mt19937_64 rng(1);
    volatile int64_t sink;
    puts("accounts   balances only   objects in a row   pointers, in order   pointers, shuffled");
    for (size_t n : {1'000, 10'000, 100'000, 1'000'000, 10'000'000}) {
        std::vector<Account> row(n);
        std::vector<int64_t> column(n);
        std::vector<std::unique_ptr<Account>> p(n);
        for (size_t i = 0; i < n; i++) {
            row[i] = {int64_t(i), int64_t(i % 1000), 978, 1};
            column[i] = i % 1000;
            p[i] = std::make_unique<Account>(row[i]);
        }
        auto sum = [&](auto& v, auto get) { return ns(n, [&] { int64_t s = 0; for (auto& x : v) s += get(x); sink = s; }); };
        double a = sum(column, [](int64_t x) { return x; });
        double b = sum(row, [](Account& x) { return x.balance; });
        double c = sum(p, [](auto& x) { return x->balance; });
        std::shuffle(p.begin(), p.end(), rng);
        double d = sum(p, [](auto& x) { return x->balance; });
        printf("%8zu %10.2f ns %15.2f ns %17.2f ns %17.2f ns\n", n, a, b, c, d);
    }
    double cycle = ns(100'000'000, [] {                      // a chain of additions, one per cycle
        int64_t x = 0;
        for (int i = 0; i < 1'000'000; i++) asm volatile(".rept 100\nadd %0, %0, #1\n.endr" : "+r"(x));
    });
    printf("one cycle %.2f ns\n", cycle);
    puts("one withdraw, each waits for the one before");
    for (size_t n : {size_t(1'000), size_t(10'000'000)}) {
        std::vector<Account> row(n, Account{1, int64_t(1) << 60, 978, 1});
        std::vector<uint32_t> order(n);
        std::iota(order.begin(), order.end(), 0);
        std::shuffle(order.begin(), order.end(), rng);
        double t = ns(n, [&] {
            size_t zero = 0;                                // the balance stays below 2^61, so this stays 0
            for (size_t i = 0; i < n; i++) {
                Account& a = row[order[i] + zero];
                a.withdraw(1);
                zero = size_t(a.balance >> 61);             // the next address needs this balance
            }
            sink = int64_t(zero);
        });
        printf("%8zu accounts %7.1f ns\n", n, t);
    }
}
