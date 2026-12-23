// One process of the shop: 1 ms of its own work, then the order in one transaction. Compiled and started by bench.py
#include <libpq-fe.h>
#include <stdio.h>
#include <stdlib.h>
#include <time.h>
#ifdef __APPLE__
#include <pthread/qos.h>
#endif
static double now(clockid_t c) { struct timespec t; clock_gettime(c, &t); return t.tv_sec * 1e3 + t.tv_nsec / 1e6; }
static double paused;                                         // how long the pauses really took
static void pause_ms(double ms) { struct timespec t = {0, (long)(ms * 1e6)}; double b = now(CLOCK_MONOTONIC); nanosleep(&t, 0); paused += now(CLOCK_MONOTONIC) - b; }
static void sql(PGconn *db, const char *q) {
    pause_ms(0.5);                                            // the way to a database in another building
    PGresult *r = PQexec(db, q);
    if (PQresultStatus(r) != PGRES_COMMAND_OK) { fprintf(stderr, "%s", PQerrorMessage(db)); exit(1); }
    PQclear(r);
}
int main(int n, char **arg) {                                 // address, seconds, seed, same product?, ms of the bank
    PGconn *db = PQconnectdb(arg[1]);
    double end = now(CLOCK_MONOTONIC) + atof(arg[2]) * 1e3, held = 0, idle = 0;
    int same = atoi(arg[4]), bank = atoi(arg[5]);
    long orders = 0;
    char q[200];
#ifdef __APPLE__
    pthread_set_qos_class_self_np(QOS_CLASS_USER_INTERACTIVE, 0);   // otherwise macOS rounds short pauses up
#endif
    srand(atoi(arg[3]) * 7919 + 1);
    while (now(CLOCK_MONOTONIC) < end) {
        double cpu = now(CLOCK_PROCESS_CPUTIME_ID);
        while (now(CLOCK_PROCESS_CPUTIME_ID) - cpu < 1) {}
        int product = same ? 77 : rand() % 10000 + 1;
        sql(db, "BEGIN");
        snprintf(q, sizeof q, "UPDATE stock SET pieces = pieces - 1 WHERE product = %d", product);
        sql(db, q);
        double locked = now(CLOCK_MONOTONIC);
        paused = 0;
        if (bank) pause_ms(bank);
        snprintf(q, sizeof q, "INSERT INTO orders (product) VALUES (%d)", product);
        sql(db, q);
        sql(db, "INSERT INTO payments VALUES (1, 4900)");
        sql(db, "COMMIT");
        double done = now(CLOCK_MONOTONIC);
        if (done < end) { held += done - locked; idle += paused; orders++; }
    }
    printf("%ld %f %f\n", orders, held, idle);
}
