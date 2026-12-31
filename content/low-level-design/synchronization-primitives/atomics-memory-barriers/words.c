/* one function per word, for asm.py */
long load_relaxed(long *p)  { return __atomic_load_n(p, __ATOMIC_RELAXED); }
long load_acquire(long *p)  { return __atomic_load_n(p, __ATOMIC_ACQUIRE); }
long load_seq_cst(long *p)  { return __atomic_load_n(p, __ATOMIC_SEQ_CST); }
void store_relaxed(long *p, long n) { __atomic_store_n(p, n, __ATOMIC_RELAXED); }
void store_release(long *p, long n) { __atomic_store_n(p, n, __ATOMIC_RELEASE); }
void store_seq_cst(long *p, long n) { __atomic_store_n(p, n, __ATOMIC_SEQ_CST); }
long add_relaxed(long *p)   { return __atomic_fetch_add(p, 1, __ATOMIC_RELAXED); }
long add_seq_cst(long *p)   { return __atomic_fetch_add(p, 1, __ATOMIC_SEQ_CST); }
void fence_compiler(void)   { __asm__ volatile("" : : : "memory"); }
void fence_acquire(void)    { __atomic_thread_fence(__ATOMIC_ACQUIRE); }
void fence_release(void)    { __atomic_thread_fence(__ATOMIC_RELEASE); }
void fence_seq_cst(void)    { __atomic_thread_fence(__ATOMIC_SEQ_CST); }
