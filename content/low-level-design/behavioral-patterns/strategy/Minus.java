// return a - b in Java, where the overflow is defined: the number wraps around. Started by minus.py.
import java.util.Arrays;
import java.util.Comparator;

class Minus {
    static final Integer[] V = {-2000000000, 14, 22, 2000000000};

    static void test(String name, Comparator<Integer> rule) {
        int wrong = 0, orders = 0;
        for (int a = 0; a < 4; a++) for (int b = 0; b < 4; b++) for (int c = 0; c < 4; c++) {
            if (a == b || a == c || b == c) continue;
            Integer[] row = {V[a], V[b], V[c], V[6 - a - b - c]};
            Arrays.sort(row, rule);
            if (!Arrays.equals(row, V)) wrong++;
            orders++;
        }
        System.out.println(name + wrong + " of " + orders);
    }

    public static void main(String[] args) {
        test("Java, a - b:           ", (a, b) -> a - b);
        test("Java, Integer.compare: ", Integer::compare);
    }
}
