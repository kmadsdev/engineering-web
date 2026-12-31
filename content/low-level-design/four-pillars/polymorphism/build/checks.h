// Two checks. Neither knows which mistake it is looking for.
static double by_switch(int kind, double a, double b) {                          // the same three rules, written a second time
    switch (kind) {
        case 0: return PI * a * a;
        case 1: return a * b;
        case 2: return a * b / 2;
    }
    return NAN;
}
static int same_as_switch(const Card *const cards[3], const double sizes[3][2]) {   // all rows of 0 to 6 pens
    int rows = 0, wrong = 0;
    for (int n = 0, count = 1; n <= 6; n++, count *= 3)
        for (int code = 0; code < count; code++, rows++) {
            Pen row[6]; double want = 0;
            for (int i = 0, c = code; i < n; i++, c /= 3) {
                row[i] = (Pen){ cards[c % 3], sizes[c % 3][0], sizes[c % 3][1] };
                want += by_switch(c % 3, sizes[c % 3][0], sizes[c % 3][1]);
            }
            wrong += !(fabs(total_area(row, n) - want) <= 1e-9 * (1 + want));
        }
    printf("  %d rows against the switch: %d wrong\n", rows, wrong);
    return wrong;
}
static int twice_as_large(const Card *const cards[3], const double sizes[3][2]) {   // all sides doubled: floor x 4, fence x 2
    int wrong = 0;
    for (int k = 0; k < 3; k++) {
        Pen p = { cards[k], sizes[k][0], sizes[k][1] }, q = { cards[k], 2 * p.a, 2 * p.b };
        double area = p.card->area(&q) / p.card->area(&p), fence = p.card->fence(&q) / p.card->fence(&p);
        wrong += !(fabs(area - 4) <= 1e-9 && fabs(fence - 2) <= 1e-9);         // 0 / 0 counts as wrong too
    }
    printf("  every side doubled, 3 kinds: %d wrong\n", wrong);
    return wrong;
}
