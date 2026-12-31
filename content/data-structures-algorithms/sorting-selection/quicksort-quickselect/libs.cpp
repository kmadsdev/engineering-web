// The opponent against the sorts that are installed here. Built and started by libs.py.
#include <algorithm>
#include <cstdio>
#include <cstdlib>
#include <numeric>
#include <vector>
static std::vector<int> value;
static int fixed_, suspect;
static long questions;
static const int OPEN = 1 << 30;
static bool less_(int x, int y) {
    questions++;
    if (value[x] == OPEN && value[y] == OPEN) value[x == suspect ? x : y] = fixed_++;
    if (value[x] == OPEN) { suspect = x; return false; }
    if (value[y] == OPEN) { suspect = y; return true; }
    return value[x] < value[y];
}
static int three(const void *x, const void *y) {
    int a = *(const int *)x, b = *(const int *)y;
    if (a == b) return 0;
    if (less_(a, b)) return -1;
    return value[a] == value[b] ? 0 : 1;
}
int main() {
    printf("compiler: clang %d, libc++ %d\nquestions for n values   n = 4,096   n = 8,192   factor\n", __clang_major__, _LIBCPP_VERSION);
    const char *names[] = {"qsort (macOS)", "std::sort", "std::nth_element, middle", "std::partial_sort, all", "std::stable_sort"};
    for (int k = 0; k < 5; k++) {
        long got[2];
        for (int r = 0; r < 2; r++) {
            int n = 4096 << r;
            value.assign(n, OPEN);
            fixed_ = suspect = questions = 0;
            std::vector<int> a(n);
            std::iota(a.begin(), a.end(), 0);
            if (k == 0) qsort(a.data(), n, sizeof(int), three);
            if (k == 1) std::sort(a.begin(), a.end(), less_);
            if (k == 2) std::nth_element(a.begin(), a.begin() + n / 2, a.end(), less_);
            if (k == 3) std::partial_sort(a.begin(), a.end(), a.end(), less_);
            if (k == 4) std::stable_sort(a.begin(), a.end(), less_);
            got[r] = questions;
        }
        printf("%-25s %8ld %11ld %8.1f\n", names[k], got[0], got[1], (double)got[1] / got[0]);
    }
}
