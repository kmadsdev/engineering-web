# The two-finger loop on the door's ten values, in C: python3 film.py
import os, subprocess, tempfile
C = r"""
#include <stdint.h>
#include <stdio.h>
#include <time.h>
#include <pthread.h>
static const int a[] = {2, 5, 8, 12, 16, 23, 38, 56, 72, 91};
static volatile int zero = 0, sink, n_ = 10, value;
static int first_yes(int lo, int hi, int x, int *looks) {
    while (hi - lo > 1) { int mid = (lo + hi) / 2; ++*looks; if (a[mid] >= x) { hi = mid; __asm__ volatile(""); } else lo = mid; }
    return hi;
}
int main(void) {
    pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);
    int n = n_, z = zero;
    for (int x = 23; x <= 24; x++) {
        value = x; double best = 1e9; int looks = 0, p = first_yes(-1, n, x, &looks), v = value;
        for (int r = 0; r < 50; r++) {
            int k = 0, y = 0; uint64_t t = clock_gettime_nsec_np(CLOCK_UPTIME_RAW);
            for (int i = 0; i < 1000000; i++) y = first_yes(-1, n, v + (y & z), &k);      // each search waits for the one before
            double ns = (clock_gettime_nsec_np(CLOCK_UPTIME_RAW) - t) / 1e6; sink = y + k; if (ns < best) best = ns;
        }
        printf("%d: %d looks, position %d, %.1f ns, %.1f ns per look\n", x, looks, p, best, best / looks);
    }
}"""
env = dict(os.environ, SDKROOT=subprocess.run(["xcrun", "--sdk", "macosx", "--show-sdk-path"], capture_output=True, text=True).stdout.strip())
with tempfile.TemporaryDirectory() as box:
    open(box + "/f.c", "w").write(C)
    subprocess.run(["cc", "-O2", "-o", box + "/f", box + "/f.c"], check=True, env=env)
    subprocess.run([box + "/f"], check=True, timeout=60)
