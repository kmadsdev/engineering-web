// Two parents, one grandparent: how many stomachs does the child have?
#include <cstdio>
struct Animal { int stomach = 0; };
struct Crocodile : Animal { void eat_fish() { stomach += 1; } };
struct Bird : Animal { void eat_seeds() { stomach += 1; } };
struct Winged : Crocodile, Bird {};

struct Crocodile2 : virtual Animal { void eat_fish() { stomach += 1; } };
struct Bird2 : virtual Animal { void eat_seeds() { stomach += 1; } };
struct Winged2 : Crocodile2, Bird2 {};

int main() {
    Winged w; w.eat_fish(); w.eat_seeds();
    printf("plain:   %zu bytes, stomachs %d and %d\n", sizeof w, w.Crocodile::stomach, w.Bird::stomach);
    Winged2 v; v.eat_fish(); v.eat_seeds();
    printf("virtual: %zu bytes, one stomach %d\n", sizeof v, v.stomach);
#ifdef ASK
    return w.stomach;
#endif
}
