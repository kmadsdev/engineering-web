// The same sort twice. bytes.py counts the calls through a register that are left in the machine code.
#include <algorithm>
#ifdef POINTER
void sort_it(int *a, int *b, bool (*less)(int, int)) { std::sort(a, b, less); }
#else
void sort_it(int *a, int *b) { std::sort(a, b, [](int x, int y) { return x < y; }); }
#endif
