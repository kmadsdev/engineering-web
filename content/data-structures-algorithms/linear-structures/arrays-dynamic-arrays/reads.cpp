// The same array read in order and in random order. Started by reads.py. Every read says where the next one goes.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <numeric>
#include <random>
#include <vector>
using namespace std;
static volatile int64_t sink;
static double now() { return chrono::duration<double, nano>(chrono::steady_clock::now().time_since_epoch()).count(); }

static vector<int64_t> ring(size_t n, bool shuffled) {              // a[i] is the index that comes after i, once around
    vector<int64_t> order(n), a(n); iota(order.begin(), order.end(), 0);
    if (shuffled) shuffle(order.begin(), order.end(), mt19937(7));
    for (size_t i = 0; i < n; i++) a[order[i]] = order[(i + 1) % n];
    return a;
}
int main() {
    const size_t N[] = {1000, 100000, 1000000, 30000000};
    printf("%12s %10s %12s %12s   (ns per read)\n", "elements", "size", "in order", "random");
    for (size_t n : N) {
        double best[2] = {1e18, 1e18}; vector<int64_t> a[2] = {ring(n, false), ring(n, true)};
        for (int round = 0; round < 7; round++) for (int k = 0; k < 2; k++) {
            int64_t i = 0; const size_t steps = 2000000; double t = now();
            for (size_t s = 0; s < steps; s++) i = a[k][i];
            best[k] = min(best[k], (now() - t) / steps); sink = i;
        }
        printf("%12zu %7.3g MB %12.1f %12.1f\n", n, n * 8 / 1e6, best[0], best[1]);
    }
    const size_t R = 4096; vector<int64_t> m(R * R, 1); double best[2] = {1e18, 1e18};       // a matrix, row after row
    for (int round = 0; round < 7; round++) for (int k = 0; k < 2; k++) {
        int64_t sum = 0; double t = now();
        if (k == 0) for (size_t r = 0; r < R; r++) for (size_t c = 0; c < R; c++) sum += m[R * r + c];
        else for (size_t c = 0; c < R; c++) for (size_t r = 0; r < R; r++) { sum += m[R * r + c]; asm volatile("" : "+r"(sum)); }
        best[k] = min(best[k], (now() - t) / (R * R)); sink = sum;
    }
    printf("matrix of 4,096 x 4,096: by rows, by columns %6.2f %12.2f   (ns per number)\n", best[0], best[1]);
}
