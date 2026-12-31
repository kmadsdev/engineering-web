// Java's answers. Started by zero.py. "==" compares the numbers, "equals" the objects around them
import java.math.BigDecimal;
import java.util.HashMap;

public class Zero {
    static void row(String name, String sign, Object a, Object b) {
        var map = new HashMap<Object, String>();
        map.put(a, "x");
        map.put(b, "y");
        System.out.println(name + "|" + sign + ", " + (a.equals(b) ? "yes" : "no") + ", " + map.size());
    }
    static String yes(boolean b) { return b ? "yes" : "no"; }

    public static void main(String[] args) {
        double nan = 0.0 / 0.0, other = Double.longBitsToDouble(0x7ff8000000000001L);
        row("0.0 and -0.0", yes(0.0 == -0.0), 0.0, -0.0);
        row("NaN and itself", yes(nan == nan), nan, nan);
        row("two NaN", yes(nan == other), nan, other);
        row("1 and 1.0", yes(1 == 1.0), 1, 1.0);
        row("1 and true", "-", 1, true);
        row("2.0 and 2.00", "-", new BigDecimal("2.0"), new BigDecimal("2.00"));
    }
}
