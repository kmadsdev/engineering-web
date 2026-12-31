// What one call costs by the number of silent connections. One thread, socket pairs, no port used.
// Prints the fastest of 5 short rounds for select, poll and kqueue. measure.py starts it again and again, all rows in turn.
// Build: cc -O2 -o idle idle.c   Run: ./idle 4000 1 (open connections, ready ones)
#define _DARWIN_UNLIMITED_SELECT
#include <poll.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/event.h>
#include <sys/resource.h>
#include <sys/select.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
#define MOST 4000
#define ROUNDS 5
#define CALLS 5
static int in[MOST], out[MOST], top, kq;
static struct pollfd pf[MOST];
static char want[2048], have[2048];                  // bitmaps for 16,384 descriptors
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static void die(const char *s) { perror(s); exit(1); }
static int by_select(int n) {
    int found = 0; memcpy(have, want, top / 8 + 1);
    if (select(top + 1, (fd_set *)have, 0, 0, 0) < 0) die("select");
    for (int i = 0; i < n; i++) if (have[in[i] / 8] >> (in[i] % 8) & 1) found++;
    return found;
}
static int by_poll(int n) {
    int found = 0;
    if (poll(pf, n, -1) < 0) die("poll");
    for (int i = 0; i < n; i++) if (pf[i].revents & POLLIN) found++;
    return found;
}
static int by_kqueue(int n) {
    static struct kevent ev[MOST]; (void)n;
    return kevent(kq, 0, 0, ev, MOST, 0);
}
int main(int argc, char **argv) {
    struct rlimit r; getrlimit(RLIMIT_NOFILE, &r); r.rlim_cur = 10240; setrlimit(RLIMIT_NOFILE, &r);
    int n = argc == 3 ? atoi(argv[1]) : 0, ready = argc == 3 ? atoi(argv[2]) : 0;
    if (n < 1 || n > MOST || ready < 1 || ready > n) { fprintf(stderr, "say: idle OPEN READY, up to %d\n", MOST); return 1; }
    int (*ways[])(int) = {by_select, by_poll, by_kqueue}; double best[3] = {1e9, 1e9, 1e9};
    if ((kq = kqueue()) < 0) die("kqueue");
    for (int i = 0; i < n; i++) {
        int p[2]; struct kevent e;
        if (socketpair(AF_UNIX, SOCK_STREAM, 0, p)) die("socketpair");
        in[i] = p[0]; out[i] = p[1]; if (p[0] > top) top = p[0];
        want[p[0] / 8] |= 1 << (p[0] % 8); pf[i] = (struct pollfd){p[0], POLLIN, 0};
        EV_SET(&e, p[0], EVFILT_READ, EV_ADD, 0, 0, 0); if (kevent(kq, &e, 1, 0, 0, 0)) die("kevent");
    }
    for (int i = 0; i < ready; i++) if (write(out[i * (n / ready)], "x", 1) != 1) die("write");
    for (int k = 0; k < ROUNDS; k++) for (int w = 0; w < 3; w++) {
        ways[w](n);                                      // once unmeasured, to fill the caches
        double a = now();
        for (int j = 0; j < CALLS; j++) if (ways[w](n) != ready) die("wrong count");
        double t = (now() - a) / CALLS / 1000; if (t < best[w]) best[w] = t;
    }
    printf("%.2f %.2f %.2f\n", best[0], best[1], best[2]);
}
