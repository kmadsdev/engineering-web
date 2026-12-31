// The forgotten zero byte. Started by broken.py
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define LINE 11                                      // "Zoë & Finn" has 11 bytes. Nobody counted the zero byte
int main(int n, char **a) {
    (void)a;
    if (n == 1) {
        struct { char zoe[LINE], next[LINE]; } galley;
        strncpy(galley.next, "Mia & Tom", LINE);
        strncpy(galley.zoe, "Zo\u00eb & Finn", LINE);       // 11 bytes, no room for the zero byte, no error
        printf("%s\n", galley.zoe);
    } else {
        char *zoe = malloc(LINE);
        strncpy(zoe, "Zo\u00eb & Finn", LINE);
        printf("%s\n", zoe);
        free(zoe);
    }
    return 0;
}
