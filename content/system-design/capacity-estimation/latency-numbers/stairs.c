// Memory latency by size, misses side by side, and 20,000 loopback calls, on macOS.
// Build: cc -O2 stairs.c -o /tmp/stairs   Run: /tmp/stairs > stairs.txt   (about 15 s)
#include <arpa/inet.h>
#include <netinet/tcp.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
#define LINE 128                                       // bytes in a cache line of this machine
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static int cmp(const void *a, const void *b) { double d = *(double *)a - *(double *)b; return (d > 0) - (d < 0); }
static volatile size_t sink;

static size_t *ring(size_t bytes) {                    // one closed walk through all lines, in random order
    size_t n = bytes / LINE, w = LINE / sizeof(size_t), *a = aligned_alloc(16384, bytes), *o = malloc(n * sizeof *o);
    for (size_t i = 0; i < n; i++) o[i] = i;
    for (size_t i = n - 1; i; i--) { size_t j = arc4random_uniform(i + 1), x = o[i]; o[i] = o[j]; o[j] = x; }
    for (size_t i = 0; i < n; i++) a[o[i] * w] = o[(i + 1) % n] * w;
    free(o);
    return a;
}
static double walk(size_t *a, size_t lines, int side) { // ns per line, with 'side' walks at the same time, best of 5
    size_t p[16], w = LINE / sizeof(size_t), steps = 4000000 / side; double best = 1e18;
    for (int k = 0; k < side; k++) p[k] = lines / side * k * w;
    for (int r = 0; r < 6; r++) {                      // the first round only warms the caches
        double s = now();
        for (size_t i = 0; i < steps; i++) for (int k = 0; k < side; k++) p[k] = a[p[k]];
        double t = (now() - s) / (steps * side);
        if (r && t < best) best = t;
    }
    for (int k = 0; k < side; k++) sink += p[k];
    return best;
}
static void *echo(void *p) { int f = *(int *)p; char c; while (read(f, &c, 1) == 1) write(f, &c, 1); return 0; }

int main(void) {
    for (size_t kb = 16; kb <= 262144; kb *= 2) {
        size_t *a = ring(kb << 10);
        printf("size %zu KiB %.2f ns\n", kb, walk(a, (kb << 10) / LINE, 1));
        free(a);
    }
    size_t *a = ring(256u << 20);
    for (int side = 1; side <= 16; side *= 2) printf("side %d %.1f ns per line\n", side, walk(a, (256u << 20) / LINE, side));
    enum { N = 20000 };
    static double t[N]; double sum = 0; pthread_t th; int one = 1;
    struct sockaddr_in ad = {.sin_family = AF_INET, .sin_addr.s_addr = htonl(INADDR_LOOPBACK)}; socklen_t len = sizeof ad;
    int l = socket(AF_INET, SOCK_STREAM, 0), c = socket(AF_INET, SOCK_STREAM, 0);
    bind(l, (void *)&ad, len); listen(l, 1); getsockname(l, (void *)&ad, &len); connect(c, (void *)&ad, len);
    int v = accept(l, 0, 0);
    setsockopt(c, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one); setsockopt(v, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one);
    pthread_create(&th, 0, echo, &v);
    for (int i = 0; i < N; i++) { char b = 1; double s = now(); write(c, &b, 1); read(c, &b, 1); sum += t[i] = now() - s; }
    qsort(t, N, sizeof *t, cmp);
    printf("loop mean %.1f us\n", sum / N / 1000);
    double q[] = {0, 10, 25, 50, 75, 90, 95, 99, 99.5, 99.9, 99.99, 100};
    for (int i = 0; i < 12; i++) { int k = q[i] / 100 * N; printf("loop p%g %.1f us\n", q[i], t[k < N ? k : N - 1] / 1000); }
}
