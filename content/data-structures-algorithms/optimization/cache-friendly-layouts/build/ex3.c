/* Exercise 3: 1 pass over all birthdays against L letters. From how many letters on are folders better? Counted in lines */
#include <stdio.h>
int main(void) {
    long n = 10000, pass_folders = n, pass_sheets = n * 4 / 64;
    long letters = (pass_folders - pass_sheets) / (16 - 1);
    printf("the pass costs %ld lines with folders, %ld with sheets\n", pass_folders, pass_sheets);
    printf("a letter costs 1 line with folders, 16 with sheets\nequal at %ld letters per pass\n", letters);
    if (pass_folders + letters * 1 != pass_sheets + letters * 16) puts("(no whole number)");
}
