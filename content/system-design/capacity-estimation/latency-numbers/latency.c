// Six rows of the latency table on macOS. Build: cc -O2 latency.c -o /tmp/latency   Run: /tmp/latency
#include <arpa/inet.h>
#include <fcntl.h>
#include <netinet/tcp.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#include <unistd.h>
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static int cmp(const void *a, const void *b) { double d = *(double *)a - *(double *)b; return (d > 0) - (d < 0); }
static void row(const char *name, double *t, int n, const char *want) {  // median and p99 of n timings, ns
    qsort(t, n, sizeof *t, cmp);
    printf("%-34s %12.0f %12.0f   %s\n", name, t[n / 2], t[n * 99 / 100], want);
}
static void *echo(void *p) { int *f = p; char c; while (read(f[0], &c, 1) == 1) write(f[1], &c, 1); return 0; }
static void trips(const char *name, int out, int in, const char *want) {
    static double t[20000]; char c = 0;
    for (int i = 0; i < 20000; i++) { double s = now(); write(out, &c, 1); read(in, &c, 1); t[i] = now() - s; }
    row(name, t, 20000, want);
}
int main(void) {
    static double t[2000]; double s; pthread_t th;
    printf("%-34s %12s %12s   %s\n", "operation", "median ns", "p99 ns", "expected");
    size_t n = 256u << 20 >> 7, *a = malloc(n * 128), *ord = malloc(n * sizeof *ord), p = 0;  // 128-byte lines
    for (size_t i = 0; i < n; i++) ord[i] = i;
    for (size_t i = n - 1; i; i--) { size_t j = arc4random_uniform(i + 1), x = ord[i]; ord[i] = ord[j]; ord[j] = x; }
    for (size_t i = 0; i < n; i++) a[ord[i] * 16] = ord[(i + 1) % n] * 16;
    for (int i = 0; i < 2000; i++) { s = now(); for (int k = 0; k < 1000; k++) p = a[p]; t[i] = (now() - s) / 1000; }
    row("DRAM, random line in 256 MiB", t, 2000, p == 1 ? "" : "131 (HP-01.16)");
    for (int i = 0; i < 2000; i++) { s = now(); for (int k = 0; k < 1000; k++) getppid(); t[i] = (now() - s) / 1000; }
    row("system call, getppid()", t, 2000, "about 100 to 200");
    int f[4]; pipe(f); pipe(f + 2); int e[2] = {f[0], f[3]};
    pthread_create(&th, 0, echo, e); trips("pipe round trip, 2 thread wakes", f[1], f[2], "2 x 5,000");
    struct sockaddr_in ad = {.sin_family = AF_INET, .sin_addr.s_addr = htonl(INADDR_LOOPBACK)}; socklen_t len = sizeof ad;
    int l = socket(AF_INET, SOCK_STREAM, 0), c = socket(AF_INET, SOCK_STREAM, 0), one = 1;
    bind(l, (void *)&ad, len); listen(l, 1); getsockname(l, (void *)&ad, &len); connect(c, (void *)&ad, len);
    int v = accept(l, 0, 0), e2[2] = {v, v};
    setsockopt(c, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one); setsockopt(v, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one);
    pthread_create(&th, 0, echo, e2); trips("TCP round trip on loopback", c, c, "20,000 to 50,000");
    char path[] = "/tmp/latencyXXXXXX", buf[4096] = {1}; int fd = mkstemp(path); unlink(path);
    for (int i = 0; i < 300; i++) { s = now(); write(fd, buf, 4096); fsync(fd); t[i] = now() - s; }
    row("write 4 KiB + fsync()", t, 300, "less than a flush");
    for (int i = 0; i < 300; i++) { s = now(); write(fd, buf, 4096); fcntl(fd, F_FULLFSYNC); t[i] = now() - s; }
    row("write 4 KiB + F_FULLFSYNC", t, 300, "1,000,000 to 5,000,000");
}
