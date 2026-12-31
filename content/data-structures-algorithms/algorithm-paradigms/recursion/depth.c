// The deepest chain that count() survives in a thread with the given stack. depth.py compiles and runs it.
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>
#include <sys/resource.h>
#include <sys/wait.h>
#include <unistd.h>
struct folder { const char *name; long photos; struct folder *child, *next; };
__attribute__((noinline)) long count(struct folder *f) {
    long total = f->photos;
    for (struct folder *c = f->child; c; c = c->next)
        total += count(c);
    return total;
}
enum { MOST = 600000 };
static struct folder *chain;
static void *in_thread(void *f) { return (void *)count(f); }
static int survives(int levels, size_t stack) {          // each try in a process of its own: a crash is only an answer
    pid_t p = fork();
    if (p == 0) {
        struct folder *top = chain + (MOST - levels);
        if (!stack) _exit(count(top) != 1);              // 0: the main thread
        pthread_attr_t a; pthread_attr_init(&a); pthread_attr_setstacksize(&a, stack);
        pthread_t t; void *r = 0;
        pthread_create(&t, &a, in_thread, top); pthread_join(t, &r);
        _exit((long)r != 1);
    }
    int s; waitpid(p, &s, 0);
    return WIFEXITED(s) && WEXITSTATUS(s) == 0;
}
int main(int n, char **arg) {
    chain = calloc(MOST, sizeof *chain);
    for (int i = 0; i < MOST - 1; i++) chain[i].child = &chain[i + 1];
    chain[MOST - 1].photos = 1;
    if (n > 1 && arg[1][0] == 'c') return count(chain) != 1;   // "crash": 600,000 levels, more than fit
    for (int i = 1; i < n; i++) {
        int low = 1, high = MOST;
        while (high - low > 1) { int m = (low + high) / 2; if (survives(m, atol(arg[i]) * 1024)) low = m; else high = m; }
        printf("%d\n", low);
    }
}
