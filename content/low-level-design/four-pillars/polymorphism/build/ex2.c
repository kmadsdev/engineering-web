// Exercise 2: a new word, "posts": a post at least every 2 m. Old cards don't have it, and the loop has to live with that.
#include "pens.h"
#include "shapes.h"
typedef struct { Card old; double (*posts)(const Pen *); } Card2;                 // new entries only at the end
static double posts_usual(const Pen *p) { return ceil(p->card->fence(p) / 2); }  // the answer for all who have no better one
static double posts_rect(const Pen *p)  { return 2 * (ceil(p->a / 2) + ceil(p->b / 2)); }   // a corner needs a post
static const Card2 circle2 = { { circle_area, circle_fence }, NULL };            // forgotten, or not needed
static const Card2 rect2   = { { rect_area, rect_fence }, posts_rect };
static double posts(const Pen *p) {
    const Card2 *card = (const Card2 *)p->card;                                  // right only if every pen here has a Card2
    return card->posts ? card->posts(p) : posts_usual(p);
}
int main(void) {
    Pen pens[] = { { &circle2.old, 3, 0 }, { &rect2.old, 3, 4 } };
    printf("circle %.0f posts, rectangle %.0f posts, area as before %.2f m2\n", posts(&pens[0]), posts(&pens[1]), total_area(pens, 2));
}
