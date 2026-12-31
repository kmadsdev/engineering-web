// A text constant lies in memory that the processor doesn't let anybody write to.
#include <signal.h>
#include <stdio.h>
#include <string.h>
#include <unistd.h>

static void stopped(int sig) {          // the system's answer to the forbidden write
    const char *text = sig == SIGBUS ? "write to \"EUR\": stopped by SIGBUS\n" : "write to \"EUR\": stopped by SIGSEGV\n";
    write(1, text, strlen(text));
    _exit(0);
}
int main(void) {
    int cents = 1999;
    const int *look = &cents;           // a promise not to write through this name
    cents = 1799;                       // the owner still may
    printf("const int *look: the value behind it is now %d\n", *look);
    fflush(stdout);
    signal(SIGBUS, stopped); signal(SIGSEGV, stopped);
    char *volatile label = "EUR";
    label[0] = 'X';
    puts("nothing stopped the write");
}
