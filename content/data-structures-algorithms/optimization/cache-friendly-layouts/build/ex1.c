/* Exercise 1: which share of the bytes is useful, for a job that needs f of 16 fields */
#include <stdio.h>
int main(void) {
    printf("%8s %10s %10s\n", "fields", "folders", "sheets");
    for (int f = 1; f <= 16; f *= 2) printf("%8d %8.1f %% %8.1f %%\n", f, 100.0 * f * 4 / 64, 100.0);
}
