// One account in C++: where its fields are, and which bytes a withdrawal changes.
// clang++ -std=c++20 -O2 account.cpp -o /tmp/account && /tmp/account
#include <cstddef>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <malloc/malloc.h>

struct Account {
    int64_t id, balance;        // cents
    int32_t currency;           // ISO 4217 number, 978 is EUR
    uint8_t status;             // 1 open, 2 closed
    bool withdraw(int64_t cents);
};
struct Shuffled { uint8_t status; int64_t id; int32_t currency; int64_t balance; };

bool Account::withdraw(int64_t cents) {
    if (cents <= 0 || cents > balance) return false;
    balance -= cents;
    return true;
}
static void dump(const char* when, const Account& a) {
    auto* b = reinterpret_cast<const unsigned char*>(&a);
    printf("%-6s", when);
    for (size_t i = 0; i < 21; i++) printf("%s%02x", i % 8 ? " " : "  ", b[i]);
    puts("");
}
int main() {
    printf("Account   id %zu, balance %zu, currency %zu, status %zu, size %zu\n", offsetof(Account, id),
           offsetof(Account, balance), offsetof(Account, currency), offsetof(Account, status), sizeof(Account));
    printf("Shuffled  status %zu, id %zu, currency %zu, balance %zu, size %zu\n", offsetof(Shuffled, status),
           offsetof(Shuffled, id), offsetof(Shuffled, currency), offsetof(Shuffled, balance), sizeof(Shuffled));
    printf("malloc(24) reserves %zu bytes\n", malloc_size(malloc(24)));
    Account a{1001, 10000, 978, 1};
    dump("before", a);
    a.withdraw(3000);
    dump("after", a);
}
