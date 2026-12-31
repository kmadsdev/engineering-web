// GAMES TODAY: one number, counted up in different ways by several threads. Run: speed ways | between | pause
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <unistd.h>

#define LINE __attribute__((aligned(128)))
enum { LOOP, ADD, MUTEX, PADS, LOOK, FAIL, PAUSE, WAYS };
enum { MOST = 10, RUNS = 11, ROWS = 6 };
static const char *name[WAYS] = {"loop", "fetch_add", "mutex", "pads", "only look", "only failed tries", "loop with a pause"};

static LINE atomic_long board;
static LINE pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
static LINE long guarded;
static LINE atomic_int go;                                     // 0 wait, 1 run, 2 stop
static LINE int way; static long outside, longest_pause;       // in steps of one cycle, set between two runs
static struct { LINE atomic_long games; } pad[MOST];
static struct { LINE long done, tries, changes; } result[MOST];

static double now_ns(void) { struct timespec t; clock_gettime(CLOCK_UPTIME_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static inline void work(long steps) { for (; steps > 0; steps--) __asm__ volatile("" : "+r"(steps)); }

static void *player(void *number) {
    long id = (long)number, done = 0, tries = 0, changes = 0, last = -1;     // last: the number that this thread wrote
    unsigned dice = 2463534242u + (unsigned)id * 7919;
    int how = way; long rest = outside, most = longest_pause;
    while (!atomic_load(&go)) { }
    while (atomic_load_explicit(&go, memory_order_relaxed) == 1) {
        long seen;
        if (how == LOOP) {
            seen = atomic_load_explicit(&board, memory_order_relaxed);
            while (tries++, !atomic_compare_exchange_weak(&board, &seen, seen + 1)) { }
        } else if (how == PAUSE) {
            long limit = 32;
            seen = atomic_load_explicit(&board, memory_order_relaxed);
            while (tries++, !atomic_compare_exchange_weak(&board, &seen, seen + 1)) {
                dice ^= dice << 13; dice ^= dice >> 17; dice ^= dice << 5;
                work(dice % limit);
                if (limit * 2 <= most) limit *= 2;
                seen = atomic_load_explicit(&board, memory_order_relaxed);
            }
        } else if (how == ADD) { tries++; seen = atomic_fetch_add(&board, 1);
        } else if (how == MUTEX) { tries++; pthread_mutex_lock(&lock); seen = guarded; guarded = seen + 1; pthread_mutex_unlock(&lock);
        } else if (how == PADS) { tries++; seen = atomic_fetch_add(&pad[id].games, 1);
        } else if (how == FAIL) { tries++; seen = -1; if (atomic_compare_exchange_strong(&board, &seen, done)) atomic_store(&board, -5);   // there's never a -1
        } else { tries++; seen = atomic_load_explicit(&board, memory_order_relaxed); if (seen < 0) atomic_store(&board, done); }
        changes += seen != last; last = seen + 1; done++;
        if (rest) { dice ^= dice << 13; dice ^= dice >> 17; dice ^= dice << 5; work(rest / 2 + dice % rest); }   // equal rests would bring all back at once
    }
    result[id].done = done; result[id].tries = tries; result[id].changes = changes;
    return NULL;
}
struct row { double rate[RUNS], tries[RUNS], turns[RUNS]; };              // one value a run, the middle one is printed
static void run(struct row *r, int k, int how, int threads, double ms) {
    pthread_t t[MOST];
    way = how; atomic_store(&go, 0); atomic_store(&board, 0); guarded = 0;
    for (long i = 0; i < threads; i++) pthread_create(&t[i], NULL, player, (void *)i);
    usleep(300);
    double start = now_ns(); atomic_store(&go, 1);
    usleep((useconds_t)(ms * 1000));
    atomic_store(&go, 2); double end = now_ns();
    long done = 0, tries = 0, changes = 0;
    for (int i = 0; i < threads; i++) {
        pthread_join(t[i], NULL);
        done += result[i].done; tries += result[i].tries; changes += result[i].changes;
    }
    if ((how <= ADD || how == PAUSE) && atomic_load(&board) != done) { puts("LOST AN UPDATE"); exit(1); }
    if (how == MUTEX && guarded != done) { puts("LOST AN UPDATE"); exit(1); }
    r->tries[k] = (double)tries / done; r->turns[k] = (double)done / (changes ? changes : 1);
    r->rate[k] = done / (end - start) * 1000;                // million a second
}
static int smaller(const void *a, const void *b) { double x = *(double *)a, y = *(double *)b; return (x > y) - (x < y); }
static double middle(double *v) { qsort(v, RUNS, sizeof(double), smaller); return v[RUNS / 2]; }
static double median(struct row *r) { return middle(r->rate); }
static void cell(struct row *r) {
    double m = median(r); int d = m < 10 ? 2 : m < 100 ? 1 : 0; char range[40];
    snprintf(range, sizeof range, "(%.*f-%.*f)", d, r->rate[0], d, r->rate[RUNS - 1]);
    printf(" %5.*f %-13s", d, m, range);
}
static double tries(struct row *r) { return middle(r->tries); }
static double turns(struct row *r) { return middle(r->turns); }

static struct row r[ROWS][WAYS];
int main(int argc, char **argv) {
    const char *mode = argc > 1 ? argv[1] : "";
    int threads[ROWS] = {1, 2, 4, 6, 8, 10};
    for (double t = now_ns(); now_ns() - t < 2e8; ) work(1000);               // warm up
    if (!strcmp(mode, "ways")) {
        for (int k = 0; k < RUNS; k++) for (int i = 0; i < ROWS; i++) for (int w = 0; w < PAUSE; w++) {
            run(&r[i][w], k, w, threads[i], 12);
        }
        printf("million updates a second, all threads together: median of %d runs (smallest-largest)\nthreads", RUNS);
        for (int w = 0; w < PAUSE; w++) printf(" %-19s", name[w]);
        for (int i = 0; i < ROWS; i++) { printf("\n%7d", threads[i]); for (int w = 0; w < PAUSE; w++) cell(&r[i][w]); }
        printf("\n\n         ------------- loop -------------   turns in a row of one thread\n"
               "threads  ns/update  tries/update   ns/try    loop  fetch_add  mutex\n");
        for (int i = 0; i < ROWS; i++) {
            double ns = 1000 / median(&r[i][LOOP]);
            printf("%7d %10.1f %13.2f %8.1f", threads[i], ns, tries(&r[i][LOOP]), ns / tries(&r[i][LOOP]));
            for (int w = LOOP; w <= MUTEX; w++) { double t = turns(&r[i][w]); printf(w == ADD ? " %10.1f" : w == LOOP ? " %7.1f" : " %6.0f", t > 999 ? 999 : t); }
            puts("");
        }
        double crowd = 1000 / median(&r[4][MUTEX]), alone = 1000 / median(&r[0][MUTEX]), row = turns(&r[4][MUTEX]);
        printf("mutex, 8 threads: %.1f times the loop. %.1f ns an update, %.1f alone, so one change of the owner costs (%.1f - %.1f) x %.0f = %.0f ns\n",
               median(&r[4][MUTEX]) / median(&r[4][LOOP]), crowd, alone, crowd, alone, row, (crowd - alone) * row);
    } else if (!strcmp(mode, "between")) {
        long ns[ROWS] = {0, 100, 300, 1000, 3000, 10000}; int ways[] = {LOOP, ADD, MUTEX};
        for (int k = 0; k < RUNS; k++) for (int i = 0; i < ROWS; i++) for (int w = 0; w < 3; w++) {
            outside = ns[i] * 244 / 100; run(&r[i][ways[w]], k, ways[w], 8, 12);     // 244 cycles are 100 ns at 2.44 GHz
        }
        printf("8 threads, a random rest between two updates. million updates a second: median (smallest-largest)\n mean rest, ns   limit loop                fetch_add           mutex               tries in the loop");
        for (int i = 0; i < ROWS; i++) {
            if (ns[i]) printf("\n%14ld %7.2f", ns[i], 8000.0 / ns[i]); else printf("\n%14ld    none", ns[i]);
            for (int w = 0; w < 3; w++) cell(&r[i][ways[w]]);
            printf(" %6.2f", tries(&r[i][LOOP]));
        }
        puts("");
    } else if (!strcmp(mode, "pause")) {
        long most[ROWS] = {0, 128, 512, 2048, 8192, 32768}; int crowd[] = {2, 4, 8};
        for (int k = 0; k < RUNS; k++) for (int i = 0; i < ROWS; i++) for (int c = 0; c < 3; c++) {
            longest_pause = most[i]; run(&r[i][c], k, i ? PAUSE : LOOP, crowd[c], 12);
        }
        printf("million updates a second: median (smallest-largest), and how many in a row come from one thread\nlongest pause 2 threads      in a row        4 threads      in a row        8 threads      in a row");
        for (int i = 0; i < ROWS; i++) {
            if (i) printf("\n%10.0f ns", most[i] * 0.41); else printf("\n%13s", "none");
            for (int c = 0; c < 3; c++) { cell(&r[i][c]); printf(" %8.1f", turns(&r[i][c])); }
        }
        puts("");
    } else { puts("Choose one: ways, between or pause"); return 1; }
}
