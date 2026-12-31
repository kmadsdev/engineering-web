// One place in the text, pen.area() in total(), and the kinds of pens that have come by there.
class Pen { double area() { return 0; } }
class Circle extends Pen { double r = 3; double area() { return Math.PI * r * r; } }
class Rect extends Pen { double a = 3, b = 4; double area() { return a * b; } }
class Triangle extends Pen { double a = 30, b = 40; double area() { return a * b / 2; } }

class Sites {
    static final int N = 65536;
    static double total(Pen[] pens) {
        double sum = 0;
        for (Pen pen : pens) sum += pen.area();
        return sum;
    }
    static double other(Pen[] pens) {                      // the same text at another place
        double sum = 0;
        for (Pen pen : pens) sum += pen.area();
        return sum;
    }
    static Pen[] row(int kinds) {
        var dice = new java.util.Random(42);
        Pen[] pens = new Pen[N];
        for (int i = 0; i < N; i++) pens[i] = switch (dice.nextInt(kinds)) { case 0 -> new Circle(); case 1 -> new Rect(); default -> new Triangle(); };
        return pens;
    }
    static void phase(String name, Pen[] pens, boolean here) {
        double best = 1e9, sum = 0;
        for (int round = 0; round < 700; round++) {
            long start = System.nanoTime();
            sum = here ? total(pens) : other(pens);
            best = Math.min(best, (System.nanoTime() - start) / (double) N);
        }
        System.out.println(String.format("%-40s %5.2f ns", name, best));
        if (sum < 0) throw new AssertionError();
    }
    public static void main(String[] args) {
        Pen[] one = row(1), two = row(2), three = row(3);
        phase("phase 1: circles", one, true);
        phase("phase 2: circles and rectangles", two, true);
        phase("phase 3: triangles too", three, true);
        phase("phase 4: only circles again", one, true);
        phase("phase 5: only circles, at another place", one, false);
    }
}
