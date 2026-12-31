// What one operation costs, for each word. Started by cost.py.   cost alone | crowd | sign
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <string.h>
#include <time.h>
#define RX memory_order_relaxed
#define SC memory_order_seq_cst
struct line { _Alignas(256) atomic_long v; };
static struct line a, b;                        /* two numbers, far enough apart to share nothing */
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }

#if defined(__aarch64__)
#define X8(code) code code code code code code code code
#define ROW(name, code) { name, ({ double t = now(); long w = 1, r = 0, *p = (long *)&a.v, *q = (long *)&b.v; \
        for (int i = 0; i < 25000; i++) __asm__ volatile(X8(code "\n") : "+r"(r), "+r"(w) : "r"(p), "r"(q) : "x9", "memory", "cc"); \
        (now() - t) / 200000; }) }
struct row { const char *name; double ns; };
static void alone(void) {
    enum { ROWS = 17 }; struct row best[ROWS];
    for (int round = 0; round < 1500; round++) {
        struct row r[ROWS] = {
            ROW("add x9, x9, #1        (the clock)", "add x9, x9, #1"),
            ROW("ldr                   load relaxed", "ldr %0, [%2]"),
            ROW("ldapr                 load acquire", ".arch_extension rcpc\nldapr %0, [%2]"),
            ROW("ldar                  load seq_cst", "ldar %0, [%2]"),
            ROW("str                   store relaxed", "str %1, [%2]"),
            ROW("stlr                  store release, seq_cst", "stlr %1, [%2]"),
            ROW("dmb ishld             fence acquire", "dmb ishld"),
            ROW("dmb ish               fence release, seq_cst", "dmb ish"),
            ROW("ldadd                 add relaxed", "ldadd %1, %0, [%2]"),
            ROW("ldaddl                add release", "ldaddl %1, %0, [%2]"),
            ROW("ldaddal               add seq_cst", "ldaddal %1, %0, [%2]"),
            ROW("swpal                 swap seq_cst", "swpal %1, %0, [%2]"),
            ROW("str a, ldr b          nothing asked", "str %1, [%2]\nldr %0, [%3]"),
            ROW("stlr a, ldapr b       release, acquire", ".arch_extension rcpc\nstlr %1, [%2]\nldapr %0, [%3]"),
            ROW("stlr a, ldar b        seq_cst, seq_cst", "stlr %1, [%2]\nldar %0, [%3]"),
            ROW("str a, dmb ishst      fence between two stores", "str %1, [%2]\ndmb ishst"),
            ROW("str a, dmb ish, ldr b full fence", "str %1, [%2]\ndmb ish\nldr %0, [%3]"),
        };
        for (int i = 0; i < ROWS; i++) if (!round || r[i].ns < best[i].ns) best[i] = r[i];
    }
    for (int i = 0; i < ROWS; i++) printf("%-50s%7.2f\n", best[i].name, best[i].ns);
}
#else
static void alone(void) { puts("this table needs an ARM processor"); }
#endif

static struct line go, stop; static int kind; static struct { _Alignas(256) long n; } count[8];
#define LOOP(op) while (!atomic_load_explicit(&stop.v, RX)) { for (int i = 0; i < 64; i++) { op; } n += 64; }
static void *member(void *arg) {
    long me = (long)arg, n = 0; while (!atomic_load(&go.v)) ;
    if (kind == 0) LOOP(atomic_store_explicit(&a.v, i, RX))
    if (kind == 1) LOOP(atomic_store_explicit(&a.v, i, SC))
    if (kind == 2) LOOP(atomic_fetch_add_explicit(&a.v, 1, RX))
    if (kind == 3) LOOP(atomic_fetch_add_explicit(&a.v, 1, SC))
    if (kind == 4) LOOP(if (me) (void)atomic_load_explicit(&a.v, RX); else atomic_store_explicit(&a.v, i, RX))
    if (kind == 5) LOOP(if (me) (void)atomic_load_explicit(&a.v, SC); else atomic_store_explicit(&a.v, i, RX))
    count[me].n = n; return 0;
}
static double crowd(int threads, int which) {   /* ns between two finished operations of one thread */
    pthread_t t[8]; kind = which; atomic_store(&go.v, 0); atomic_store(&stop.v, 0);
    for (long i = 0; i < threads; i++) pthread_create(&t[i], 0, member, (void *)i);
    double start = now(); atomic_store(&go.v, 1);
    struct timespec nap = { 0, 20000000 }; nanosleep(&nap, 0);
    atomic_store(&stop.v, 1); double took = now() - start; long sum = 0; int from = which > 3 && threads > 1;
    for (int i = 0; i < threads; i++) { pthread_join(t[i], 0); if (i >= from) sum += count[i].n; }
    return took * (threads - from) / sum;
}
enum { WAYS = 100000 };
#define CALL(n, W) { while (atomic_load_explicit(&a.v, RX) != (n)) ; atomic_store_explicit(&a.v, (n) + 1, W); }
static void *partner(void *word) {              /* sees an odd number, answers with the next even one */
    for (long n = 1; n < 2 * WAYS; n += 2) if (word) CALL(n, SC) else CALL(n, RX)
    return 0;
}
static double hang(int word) {                  /* ns from one core's store until the other core has seen it */
    pthread_t t; atomic_store(&a.v, 0); pthread_create(&t, 0, partner, word ? &b : 0); CALL(0, SC)
    while (atomic_load_explicit(&a.v, RX) != 2) ;
    double start = now();
    for (long n = 2; n < 2 * WAYS; n += 2) if (word) CALL(n, SC) else CALL(n, RX)
    pthread_join(t, 0); return (now() - start) / (2 * WAYS - 2);
}
int main(int argc, char **argv) {
    if (argc == 2 && !strcmp(argv[1], "alone")) { alone(); return 0; }
    if (argc == 2 && !strcmp(argv[1], "sign")) {
        double best[2] = { 1e9, 1e9 };
        for (int i = 0; i < 40; i++) { double ns = hang(i % 2); if (ns < best[i % 2]) best[i % 2] = ns; }
        printf("a sign hung up on one core, seen on another: relaxed %.0f ns, seq_cst %.0f ns\n", best[0], best[1]); return 0; }
    if (argc != 2 || strcmp(argv[1], "crowd")) return 2;
    int sizes[] = { 1, 2, 4, 8 }; double best[6][4];
    for (int round = 0; round < 15; round++) for (int s = 0; s < 4; s++) for (int k = 0; k < 6; k++) {
        double ns = crowd(sizes[s], k); if (!round || ns < best[k][s]) best[k][s] = ns; }
    const char *name[] = { "store relaxed", "store seq_cst", "add relaxed", "add seq_cst", "load relaxed, one writes", "load seq_cst, one writes" };
    printf("%-26s%9s%9s%9s%9s\n", "threads", "1", "2", "4", "8");
    for (int k = 0; k < 6; k++) { printf("%-26s", name[k]); for (int s = 0; s < 4; s++) if (k > 3 && !s) printf("%9s", "-"); else printf("%9.1f", best[k][s]); puts(""); }
}
