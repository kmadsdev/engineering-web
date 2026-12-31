// Two questions, two moments: which pen.area(), and which label(pen)?
class Pen { double area() { return 0; } }
class Circle extends Pen { @Override double area() { return Math.PI * 9; } }

class Choose {
    static String label(Pen p) { return "some pen"; }
    static String label(Circle c) { return "a round pen"; }

    public static void main(String[] args) {
        Circle round = new Circle();
        Pen pen = round;                                   // the same object, under a wider name
        System.out.printf("round: %s, %.1f m2%n", label(round), round.area());
        System.out.printf("pen:   %s, %.1f m2%n", label(pen), pen.area());
    }
}
