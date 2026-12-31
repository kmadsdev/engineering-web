// The 48 bytes of a pthread_cond_t on a Mac, before, while and after threads wait.
#include <pthread.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>
static pthread_mutex_t m = PTHREAD_MUTEX_INITIALIZER;
static pthread_cond_t c = PTHREAD_COND_INITIALIZER;
static int go, inside;
static void show(const char *when) {
    unsigned char b[sizeof c];
    memcpy(b, &c, sizeof c);
    printf("%s\n   ", when);
    for (size_t i = 0; i < sizeof c; i++) {
        void *p;
        memcpy(&p, b + (i & ~7ul), 8);
        if (p == (void *)&m) printf(i % 8 ? "" : "  <address of the mutex>");
        else printf(i % 8 ? " %02x" : "  %02x", b[i]);
        if (i == 23) printf("\n   ");
    }
    puts("");
}
static void *sleeper(void *arg) {
    pthread_mutex_lock(&m);
    inside++;
    while (!go) pthread_cond_wait(&c, &m);
    go--;
    pthread_mutex_unlock(&m);
    return arg;
}
static void wait_until_inside(int n) {                           // whoever has the lock after them knows that they sleep
    for (int seen = 0; seen < n; usleep(1000)) { pthread_mutex_lock(&m); seen = inside; pthread_mutex_unlock(&m); }
}
int main(void) {
    pthread_t t[2];
    printf("sizeof(pthread_cond_t) = %zu\n", sizeof c);
    show("fresh from PTHREAD_COND_INITIALIZER");
    pthread_create(&t[0], NULL, sleeper, NULL); wait_until_inside(1); show("one thread waits");
    pthread_create(&t[1], NULL, sleeper, NULL); wait_until_inside(2); show("two threads wait");
    pthread_mutex_lock(&m); go++; pthread_cond_signal(&c); show("just after a signal, the lock still held");
    pthread_mutex_unlock(&m);
    pthread_mutex_lock(&m); go++; pthread_cond_signal(&c); pthread_mutex_unlock(&m);
    pthread_join(t[0], NULL); pthread_join(t[1], NULL); show("both have gone on");
    pthread_cond_signal(&c); show("after a signal that nobody waits for");
}
