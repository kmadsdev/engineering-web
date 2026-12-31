// The card that hangs on a door, and the loop that walks past all doors. It never changes again.
#include <math.h>
#include <stdio.h>
typedef struct Pen Pen;
typedef struct { double (*area)(const Pen *), (*fence)(const Pen *); } Card;   // one word, one entry
struct Pen { const Card *card; double a, b; };                                  // the card first, then two sizes

static double total_area(const Pen *pens, int n) {
    double sum = 0;
    for (int i = 0; i < n; i++) sum += pens[i].card->area(&pens[i]);
    return sum;
}
