// box.c: Ginny's core writes the slip and raises the flag, over and over. Fernanda's core looks at the flag, then into the box.
#include <pthread.h>
#include <stdatomic.h>
#include <stdio.h>
#ifdef WORDS                       /* the two words of this page, or none */
#define RAISE memory_order_release
#define LOOK  memory_order_acquire
#else
#define RAISE memory_order_relaxed
#define LOOK  memory_order_relaxed
#endif
_Alignas(256) atomic_long jars;    /* 256 bytes apart, so that they don't travel together */
_Alignas(256) atomic_long flag;
_Alignas(256) atomic_int closed;
enum { LOOKS = 2000000 };

void put(long day) {
    atomic_store_explicit(&jars, day, memory_order_relaxed);
    atomic_store_explicit(&flag, day, RAISE);
}
int older(void) {                  /* 1 if the flag says "day n" and the slip is from before */
    long day = atomic_load_explicit(&flag, LOOK);
    return atomic_load_explicit(&jars, memory_order_relaxed) < day;
}
void *ginny(void *_) { for (long day = 1; !closed; day++) put(day); return 0; }

int main(void) {
    pthread_t core; long forbidden = 0;
    pthread_create(&core, 0, ginny, 0);
    while (!flag) ;                /* she has begun */
    for (int i = 0; i < LOOKS; i++) forbidden += older();
    closed = 1; pthread_join(core, 0);
    printf("%ld\n", forbidden);
}
