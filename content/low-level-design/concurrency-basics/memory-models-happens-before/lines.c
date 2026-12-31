// Small functions whose machine code asm.py shows. Nothing here is ever run
#include <stdatomic.h>
void first(void) {}                                                       // the disassembler gives the first one a wrong name
struct box { int jars; char far[252]; int flag; };                        // the flag lies 256 bytes behind the slip
struct abox { atomic_int jars; char far[252]; atomic_int flag; };
#define PUT(p, n, order) atomic_store_explicit(p, n, memory_order_##order)
#define LOOK(p, order)   atomic_load_explicit(p, memory_order_##order)

void corrected(struct box *b, int n)  { b->jars = n; b->flag = 1; b->jars = n + 1; }
int  wait_first(struct box *b)        { while (!b->flag) {} return b->jars; }
long wait_count(struct box *b)        { long n = 0; while (!b->flag) n++; return n; }
int  same_twice(struct box *b)        { int first = b->jars; int flag = b->flag; return first == b->jars && flag; }

int  wait_relaxed(struct abox *b)     { while (!LOOK(&b->flag, relaxed)) {} return LOOK(&b->jars, relaxed); }
int  wait_acquire(struct abox *b)     { while (!LOOK(&b->flag, acquire)) {} return LOOK(&b->jars, relaxed); }
void put_relaxed(struct abox *b, int n) { PUT(&b->jars, n, relaxed); PUT(&b->flag, 1, relaxed); }
void put_release(struct abox *b, int n) { PUT(&b->jars, n, relaxed); PUT(&b->flag, 1, release); }
