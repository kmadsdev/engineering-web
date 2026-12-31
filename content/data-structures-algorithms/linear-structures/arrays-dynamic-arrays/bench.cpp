// Times behind the page. Started by bench.py, which compiles it. Rows take turns, the smallest of each counts.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <list>
#include <numeric>
#include <random>
#include <string>
#include <vector>
#include <sys/resource.h>
using namespace std;
using V = vector<int64_t>;
static volatile int64_t sink;
static double now() { return chrono::duration<double, nano>(chrono::steady_clock::now().time_since_epoch()).count(); }
static long faults() { rusage r; getrusage(RUSAGE_SELF, &r); return r.ru_minflt + r.ru_majflt; }
static V full(size_t n) { V v; v.reserve(n); for (size_t i = 0; i < n; i++) v.push_back(100 + i); return v; }

static void grow() {                                   // one append into a full block, and only its copy
    const int K = 20; double used[K], fresh[K], copy[K], fault[K] = {}; for (auto* p : {used, fresh, copy}) fill(p, p + K, 1e18);
    double again = 1e18, room = 1e18, get = 1e18, give = 1e18; static void* p[1000];
    for (int round = 0; round < 12; round++) for (int k = 0; k < K; k++) {
        size_t n = size_t(16) << k; int m = max<size_t>(1, min<size_t>(2000, 400000 / n));
        bool leak = round % 4 == 0 && n * 8 >= 1 << 20;                // never freed: the next round gets new memory
        auto& choirs = *new vector<V>; for (int i = 0; i < m; i++) choirs.push_back(full(n));
        long f = faults(); double t = now();
        for (auto& c : choirs) c.push_back(1);
        t = (now() - t) / m; f = faults() - f;
        if (leak && f * 16384.0 >= 0.9 * n * 8 * m) { if (t < fresh[k]) { fresh[k] = t; fault[k] = double(f) / m; } }
        else if (f == 0) used[k] = min(used[k], t);
        for (auto& c : choirs) sink = c[n / 2];
        V a = full(n), b(n); int r = max<size_t>(1, 400000 / n); t = now();
        for (int i = 0; i < r; i++) { memcpy(b.data(), a.data(), n * 8); asm volatile("" ::: "memory"); }
        copy[k] = min(copy[k], (now() - t) / r); sink = b[n / 2];
        if (leak) new V(std::move(b)); else delete &choirs;
    }
    const size_t big = size_t(1) << 26;                                // 64 MB, the last row, now with realloc
    for (int round = 0; round < 7; round++) {
        auto p = (int64_t*)malloc(big); for (size_t i = 0; i < big / 8; i++) p[i] = i;
        double t = now(); p = (int64_t*)realloc(p, 2 * big); p[big / 8] = 1;
        again = min(again, now() - t); if (p[big / 16] != int64_t(big / 16)) abort(); free(p);
    }
    for (int round = 0; round < 50; round++) {
        V v(100000); v.clear(); double t = now();
        for (int i = 0; i < 100000; i++) { v.push_back(i); asm volatile("" ::: "memory"); }
        room = min(room, (now() - t) / 1e5);
        t = now(); for (auto& q : p) q = malloc(256);
        get = min(get, (now() - t) / 1000); asm volatile("" ::: "memory");
        t = now(); for (auto q : p) free(q);
        give = min(give, (now() - t) / 1000);
    }
    auto show = [](double t) { if (t > 1e17) printf("%15s", "-"); else printf("%12.0f ns", t); };
    printf("append with room                 %8.2f ns\nmalloc(256)                      %8.2f ns\nfree                             %8.2f ns\n\n", room, get, give);
    puts("append number      copied  only the copy    used memory     new memory  page faults");
    for (int k = 0; k < K; k++) { size_t n = size_t(16) << k;
        printf("%13zu %9zu B", n + 1, n * 8); show(copy[k]); show(used[k]); show(fresh[k]); if (fault[k]) printf("%13.0f\n", fault[k]); else printf("%13s\n", "-"); }
    int z = K - 1; double each = (fresh[z] - used[z]) / fault[z], times = fresh[z] / room;
    printf("\nlast row: realloc instead %.2f ms, copy %.2f ms, new memory %.2f ms\n", again / 1e6, copy[z] / 1e6, fresh[z] / 1e6);
    printf("one page fault %.2f us, slowest append = %.0f million normal ones\n", each / 1e3, times / 1e6);
}

static void middle() {                                 // insert in the middle, then take the last one off
    const vector<size_t> S = {16, 64, 128, 256, 512, 1024, 4096, 16384, 65536};
    vector<array<double, 4>> best(S.size(), {1e18, 1e18, 1e18, 1e18}); mt19937 rng(7);
    for (int round = 0; round < 15; round++) for (size_t s = 0; s < S.size(); s++) {
        size_t n = S[s]; int k = max<int>(10, 20000 / n);
        V v(n), keys(n); iota(keys.begin(), keys.end(), 0); v = keys; v.reserve(n + 1);
        list<int64_t> l(keys.begin(), keys.end()), x; shuffle(keys.begin(), keys.end(), rng);
        x.assign(keys.begin(), keys.end()); x.sort();  // same order of values, nodes scattered in memory
        auto time = [&](int col, auto f) { double t = now(); for (int i = 0; i < k; i++) f(); best[s][col] = min(best[s][col], (now() - t) / k); };
        auto walk = [&](list<int64_t>& q) { auto it = q.begin(); for (size_t i = 0; i < n / 2; i++) ++it; q.insert(it, 1); q.pop_back(); };
        time(0, [&] { v.insert(v.begin() + n / 2, 1); v.pop_back(); asm volatile("" ::: "memory"); });
        time(1, [&] { walk(l); }); time(2, [&] { walk(x); });
        auto mid = next(l.begin(), n / 2);
        time(3, [&] { mid = l.insert(mid, 1); l.erase(next(mid)); });
        sink = v[n / 2] + *mid;
    }
    puts("elements   array  list, walk  list, scattered, walk  list, place known   (ns)");
    for (size_t s = 0; s < S.size(); s++) printf("%8zu %7.0f %11.0f %22.0f %18.0f\n", S[s], best[s][0], best[s][1], best[s][2], best[s][3]);
}

__attribute__((noinline)) int64_t sum_free(const int64_t* a, size_t n) { int64_t t = 0; for (size_t i = 0; i < n; i++) t += a[i]; return t; }
__attribute__((noinline)) int64_t sum_checked(const int64_t* a, size_t n, size_t len) { int64_t t = 0; for (size_t i = 0; i < n; i++) { if (i >= len) abort(); t += a[i]; asm volatile("" : "+r"(len)); } return t; }
__attribute__((noinline)) int64_t sum_scalar(const int64_t* a, size_t n) { int64_t t = 0; for (size_t i = 0; i < n; i++) { t += a[i]; asm volatile("" : "+r"(t)); } return t; }
static void sums() {                                   // values, pointers to values, and the price of a check
    const size_t N = 1000000, M = 1000; V a = full(N); vector<int64_t*> in(N), out;
    struct Box { int64_t head[2], value, pad; }; vector<Box> boxes(N);      // 32 bytes, like a large int in Python
    for (size_t i = 0; i < N; i++) { boxes[i].value = a[i]; in[i] = &boxes[i].value; }
    out = in; shuffle(out.begin(), out.end(), mt19937(7));
    double b[6]; fill(b, b + 6, 1e18);
    auto time = [&](int i, double per, auto f) { double t = now(); sink = f(); b[i] = min(b[i], (now() - t) / per); };
    auto boxed = [&](vector<int64_t*>& p) { int64_t t = 0; for (auto q : p) t += *q; return t; };
    for (int round = 0; round < 40; round++) {
        time(0, N, [&] { return sum_free(a.data(), N); }); time(1, N, [&] { return boxed(in); }); time(2, N, [&] { return boxed(out); });
        time(3, 1000 * M, [&] { int64_t t = 0; for (int r = 0; r < 1000; r++) { asm volatile("" ::: "memory"); t += sum_free(a.data(), M); } return t; });
        time(4, 1000 * M, [&] { int64_t t = 0; for (int r = 0; r < 1000; r++) { asm volatile("" ::: "memory"); t += sum_scalar(a.data(), M); } return t; });
        time(5, 1000 * M, [&] { int64_t t = 0; for (int r = 0; r < 1000; r++) { asm volatile("" ::: "memory"); t += sum_checked(a.data(), M, M); } return t; });
    }
    printf("sum of 1,000,000 values of 8 bytes, ns per value\n  values side by side              %6.2f\n  pointers, objects in order       %6.2f\n  pointers, objects scattered      %6.2f\n", b[0], b[1], b[2]);
    printf("sum of 1,000 values, ns per value\n  no check, two values at once     %6.2f\n  no check, one value at a time    %6.2f\n  a check before each value        %6.2f\n", b[3], b[4], b[5]);
}
int main(int argc, char** argv) { string w = argc > 1 ? argv[1] : ""; if (w == "grow") grow(); else if (w == "middle") middle(); else sums(); }
