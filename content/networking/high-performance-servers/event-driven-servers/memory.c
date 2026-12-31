// A thread for each connection against one loop: memory of the process, and the time of one echo.
// Build: cc -O2 -o memory memory.c   Run: ./memory threads 2000, or ./memory loop 2000
#include <libproc.h>
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/event.h>
#include <sys/resource.h>
#include <sys/socket.h>
#include <time.h>
#include <unistd.h>
struct room { int fd, used; char note[240]; };       // what the loop remembers: 248 bytes
static int out[4000], kq;
static void die(const char *s) { perror(s); exit(1); }
static double now(void) { return clock_gettime_nsec_np(CLOCK_UPTIME_RAW); }
static unsigned long bytes(void) {
    struct rusage_info_v4 u; proc_pid_rusage(getpid(), RUSAGE_INFO_V4, (rusage_info_t *)&u); return u.ri_phys_footprint;
}
static void *nurse(void *arg) {                      // one thread, one connection
    int fd = (int)(long)arg; char note[240]; ssize_t n;
    while ((n = read(fd, note, sizeof note)) > 0) if (write(fd, note, n) != n) die("write");
    return 0;
}
static void *loop(void *arg) {                       // one thread, all connections
    (void)arg; struct kevent ev[256];
    for (;;) {
        int n = kevent(kq, 0, 0, ev, 256, 0);
        for (int i = 0; i < n; i++) {
            struct room *r = ev[i].udata; r->used = read(r->fd, r->note, sizeof r->note);
            if (r->used > 0 && write(r->fd, r->note, r->used) != r->used) die("write");
        }
    }
}
static int cmp(const void *a, const void *b) { double x = *(double *)a - *(double *)b; return (x > 0) - (x < 0); }
int main(int argc, char **argv) {
    int n = argc > 2 ? atoi(argv[2]) : 0, threads = argc > 1 && !strcmp(argv[1], "threads");
    if (n < 1 || n > 4000 || (!threads && strcmp(argv[1], "loop"))) { fprintf(stderr, "say threads or loop, and 1 to 4000\n"); return 2; }
    struct rlimit r; getrlimit(RLIMIT_NOFILE, &r); r.rlim_cur = 10240; setrlimit(RLIMIT_NOFILE, &r);
    static int in[4000]; pthread_t t; char c;
    for (int i = 0; i < n; i++) { int p[2]; if (socketpair(AF_UNIX, SOCK_STREAM, 0, p)) die("socketpair"); in[i] = p[0]; out[i] = p[1]; }
    unsigned long before = bytes();
    if (threads) { for (int i = 0; i < n; i++) if (pthread_create(&t, 0, nurse, (void *)(long)in[i])) die("thread"); }
    else {
        struct room *rooms = calloc(n, sizeof *rooms); kq = kqueue();
        for (int i = 0; i < n; i++) {
            struct kevent e; rooms[i].fd = in[i];
            EV_SET(&e, in[i], EVFILT_READ, EV_ADD, 0, 0, &rooms[i]); kevent(kq, &e, 1, 0, 0, 0);
        }
        pthread_create(&t, 0, loop, 0);
    }
    for (int i = 0; i < n; i++) if (write(out[i], "x", 1) != 1 || read(out[i], &c, 1) != 1) die("echo");   // everybody has worked once
    unsigned long used = bytes() - before;
    static double took[4000]; srand(1);
    for (int k = 0; k < 4000; k++) {
        int i = rand() % n; double a = now();
        if (write(out[i], "x", 1) != 1 || read(out[i], &c, 1) != 1) die("echo");
        took[k] = now() - a;
    }
    qsort(took, 4000, sizeof(double), cmp);
    printf("%-8s %5d connections: %8.0f KiB, %6.0f bytes each, echo %5.1f us (middle)\n",
           argv[1], n, used / 1024.0, (double)used / n, took[2000] / 1000);
}
