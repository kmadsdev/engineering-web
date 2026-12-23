"""How much of a GET is work? Parse, find and copy in C, next to a real round trip over the loopback network.
Run: python3 path.py (needs cc, 1.3 GB of memory). 6,666,667 keys as on one node, values of 3,000 bytes."""
import os, subprocess, sys, tempfile

C = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
#include <pthread.h>
#include <unistd.h>
#include <sys/socket.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
enum { KEYS = 6666667, VALUES = 300000, V = 3072, M = 1 << 23, Q = 200000 };
typedef struct entry { struct entry *next; char *value; char key[24]; } entry;     /* 40 bytes, like a small key in Redis */
static entry *slab, **table; static char *values, (*q)[40]; static int qlen[Q];
static double now(void) { struct timespec t; clock_gettime(CLOCK_MONOTONIC_RAW, &t); return t.tv_sec * 1e9 + t.tv_nsec; }
static uint64_t hash(const char *s, int n) { uint64_t h = 1469598103934665603ULL; while (n--) h = (h ^ (unsigned char)*s++) * 1099511628211ULL; return h ^ h >> 29; }
static int number(const char **p) { int n = 0; while (**p != '\r') n = n * 10 + *(*p)++ - '0'; *p += 2; return n; }
static int parse(const char *b, const char **key) {            /* any number of words, the last one is the key */
    const char *p = b + 1; int n = -1, words = number(&p); while (words--) { p++; n = number(&p); *key = p; p += n + 2; } return n; }
static entry *find(const char *key, int n) {
    entry *e = table[hash(key, n) & (M - 1)]; while (e && (memcmp(e->key, key, n) || e->key[n])) e = e->next; return e; }
static int reply(char *out, entry *e) { memcpy(out, "$3000\r\n", 7); memcpy(out + 7, e->value, 3000); memcpy(out + 3007, "\r\n", 2); return 3009; }
static void *serve(void *arg) { int fd = *(int *)arg; char in[256], out[4096]; const char *key;
    while (read(fd, in, sizeof in) > 0) { int n = parse(in, &key); write(fd, out, reply(out, find(key, n))); } return 0; }
static int cmp(const void *a, const void *b) { double x = *(double *)a, y = *(double *)b; return (x > y) - (x < y); }
int main(void) {
    slab = malloc(sizeof(entry) * (size_t)KEYS); table = calloc(M, sizeof *table); values = malloc((size_t)VALUES * V); q = malloc(sizeof *q * Q);
    memset(values, 'x', (size_t)VALUES * V);
    for (int i = 0; i < KEYS; i++) { entry *e = slab + i; int n = sprintf(e->key, "sku:%d", i); e->value = values + (size_t)(i * 7919LL % VALUES) * V;
        entry **b = table + (hash(e->key, n) & (M - 1)); e->next = *b; *b = e; }
    srandom(88121); static char out[4096]; const char *key; static entry *hit[Q]; long sum = 0;
    for (int i = 0; i < Q; i++) { char k[24]; int n = sprintf(k, "sku:%ld", random() % KEYS); qlen[i] = sprintf(q[i], "*2\r\n$3\r\nGET\r\n$%d\r\n%s\r\n", n, k); }
    double t0 = now(); for (int i = 0; i < Q; i++) sum += parse(q[i], &key) + *key;
    double t1 = now(); for (int i = 0; i < Q; i++) { int n = parse(q[i], &key); hit[i] = find(key, n); sum += hit[i]->key[4]; }
    double t2 = now(); for (int i = 0; i < Q; i++) { sum += reply(out, hit[i]); sum += out[i % 3000]; }
    double t3 = now(); double p = (t1 - t0) / Q, f = (t2 - t1) / Q - p, c = (t3 - t2) / Q;
    int door = socket(AF_INET, SOCK_STREAM, 0), one = 1; struct sockaddr_in a = { .sin_family = AF_INET, .sin_addr.s_addr = htonl(INADDR_LOOPBACK) }; socklen_t len = sizeof a;
    bind(door, (void *)&a, sizeof a); listen(door, 1); getsockname(door, (void *)&a, &len);
    int me = socket(AF_INET, SOCK_STREAM, 0); connect(me, (void *)&a, sizeof a); int you = accept(door, 0, 0);
    setsockopt(me, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one); setsockopt(you, IPPROTO_TCP, TCP_NODELAY, &one, sizeof one);
    pthread_t t; pthread_create(&t, 0, serve, &you); enum { R = 50000 }; static double rt[R];
    for (int i = 0; i < R; i++) { double s = now(); write(me, q[i], qlen[i]); for (int got = 0; got < 3009;) got += read(me, out, sizeof out); rt[i] = now() - s; }
    qsort(rt, R, sizeof *rt, cmp);
    printf("parse the bytes       %6.0f ns\nfind the key          %6.0f ns\nbuild the answer      %6.0f ns\ntogether              %6.0f ns\n", p, f, c, p + f + c);
    printf("round trip, loopback  %6.0f ns in the middle, %.0f at p99\nshare of the work     %6.1f %%\n", rt[R / 2], rt[R * 99 / 100], (p + f + c) / rt[R / 2] * 100);
    return sum == 42;
}
"""
with tempfile.TemporaryDirectory() as d:
    src = os.path.join(d, "path.c")
    open(src, "w").write(C)
    cc = ["xcrun", "--sdk", "macosx", "clang"] if sys.platform == "darwin" else ["cc", "-pthread"]
    subprocess.run([*cc, "-O2", "-Wno-unused-result", "-o", src[:-2], src], check=True)
    print(subprocess.run([src[:-2]], capture_output=True, text=True, check=True).stdout, end="")
