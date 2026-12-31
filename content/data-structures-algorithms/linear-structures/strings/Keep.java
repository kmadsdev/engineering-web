// Keeps the first 20 letters of 200 long texts. What stays in memory? Run: java Keep.java
import java.util.ArrayList;

public class Keep {
    // a text as Java kept it until 7u5: a piece shares the letters of the whole
    record Shared(byte[] value, int offset, int count) {
        Shared piece(int from, int to) { return new Shared(value, offset + from, to - from); }
    }
    static long used() {
        for (int i = 0; i < 3; i++) System.gc();
        return Runtime.getRuntime().totalMemory() - Runtime.getRuntime().freeMemory();
    }
    static final int LONG = 1_000_000, TEXTS = 200;
    public static void main(String[] a) {
        long start = used();
        ArrayList<Object> kept = new ArrayList<>();
        for (int i = 0; i < TEXTS; i++) kept.add("x".repeat(LONG).substring(0, 20));
        System.out.printf("Java %s, substring copies:     %4d MB for %d letters%n", System.getProperty("java.specification.version"), (used() - start + 500_000) / 1_000_000, TEXTS * 20);
        kept.clear();
        start = used();
        for (int i = 0; i < TEXTS; i++) kept.add(new Shared(new byte[LONG], 0, LONG).piece(0, 20));
        System.out.printf("a class that shares like 7u5:    %4d MB for %d letters%n", (used() - start + 500_000) / 1_000_000, TEXTS * 20);
        if (kept.size() != TEXTS) throw new AssertionError();
    }
}
