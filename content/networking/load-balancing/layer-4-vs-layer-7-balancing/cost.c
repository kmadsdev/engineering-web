/* What a balancer does per packet and per request, one core, without a network card.
 * Built and started by cost.py: cc -O2 cost.c -o cost */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
#define ROWS (1u << 21)                                        /* 2 million rows for 1 million connections */
struct entry { uint64_t key; uint32_t proxy; char rest[308]; }; /* 320 bytes, like an entry of Linux */
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint64_t mix(uint64_t x) {
    x += 0x9E3779B97F4A7C15u; x = (x ^ x >> 30) * 0xBF58476D1CE4E5B9u; x = (x ^ x >> 27) * 0x94D049BB133111EBu; return x ^ x >> 31;
}
static double relay(int in[2], int out[2], size_t size, int rounds) {   /* take size bytes from one socket, give them to another */
    static char a[65536], b[65536]; double spent = 0;
    for (int i = 0; i < rounds; i++) {
        size_t got = 0; if (write(in[0], a, size) != (ssize_t)size) exit(1);
        double t = now();
        while (got < size) { ssize_t n = read(in[1], b, size - got); if (n <= 0 || write(out[0], b, n) != n) exit(1); got += n; }
        spent += now() - t;
        for (got = 0; got < size;) { ssize_t n = read(out[1], a, sizeof a); if (n <= 0) exit(1); got += n; }
    }
    return spent / rounds;
}
int main(void) {
    static uint8_t table[65537]; struct entry *conn = calloc(ROWS, sizeof *conn); uint64_t sum = 0; enum { N = 5000000 };
    if (!conn) return 1;
    for (int i = 0; i < 65537; i++) table[i] = mix(i) % 12;
    for (uint64_t i = 0; i < 1000000; i++) { uint64_t k = mix(i), r = k % ROWS; while (conn[r].key) r = (r + 1) % ROWS; conn[r].key = k; conn[r].proxy = table[k % 65537]; }
    double best_rule = 1e9, best_table = 1e9;
    for (int round = 0; round < 5; round++) {
        double t = now(); uint64_t last = 0;
        for (int i = 0; i < N; i++) { last = table[mix(i ^ last) % 65537]; sum += last; }   /* each needs the one before it */
        double d = (now() - t) / N; if (d < best_rule) best_rule = d;
        t = now(); last = 0;
        for (int i = 0; i < N; i++) { uint64_t k = mix(mix(i ^ last) % 1000000), r = k % ROWS; while (conn[r].key != k) r = (r + 1) % ROWS; last = conn[r].proxy; sum += last; }
        d = (now() - t) / N; if (d < best_table) best_table = d;
    }
    int in[2], out[2], big = 1 << 20;
    if (socketpair(AF_UNIX, SOCK_STREAM, 0, in) || socketpair(AF_UNIX, SOCK_STREAM, 0, out)) return 1;
    for (int i = 0; i < 2; i++) { setsockopt(in[i], SOL_SOCKET, SO_SNDBUF, &big, 4); setsockopt(in[i], SOL_SOCKET, SO_RCVBUF, &big, 4);
                                  setsockopt(out[i], SOL_SOCKET, SO_SNDBUF, &big, 4); setsockopt(out[i], SOL_SOCKET, SO_RCVBUF, &big, 4); }
    printf("%.1f %.1f %.0f %.0f %llu\n", best_rule, best_table, relay(in, out, 1000, 20000), relay(in, out, 29250, 20000), (unsigned long long)(sum & 1));
    return 0;
}
