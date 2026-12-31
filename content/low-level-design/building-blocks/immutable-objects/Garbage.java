// A new Money for each of 20 million rows: what does it cost, and who takes it away? Run: java Garbage.java
import java.lang.management.ManagementFactory;

public class Garbage {
    record Money(long cents, String currency) {
        Money plus(Money other) { return new Money(cents + other.cents, currency); }
    }
    static final int ROWS = 20_000_000;
    static final Money FREE = new Money(0, "EUR");

    static long inPlace(Money[] prices) {
        long cents = 0;
        for (int i = 0; i < ROWS; i++) cents += prices[i & 1023].cents;
        return cents;
    }
    static long total(Money[] prices) {             // the total is a Money, a new one for each row
        Money sum = new Money(0, "EUR");
        for (int i = 0; i < ROWS; i++) sum = sum.plus(prices[i & 1023]);
        return sum.cents;
    }
    static long inside(Money[] prices) {            // each new Money dies in the row that made it
        long cents = 0;
        for (int i = 0; i < ROWS; i++) cents += prices[i & 1023].plus(FREE).cents;
        return cents;
    }
    interface Way { long run(Money[] prices); }

    public static void main(String[] args) {
        var me = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        Money[] prices = new Money[1024];
        for (int i = 0; i < 1024; i++) prices[i] = new Money(1999 + i, "EUR");
        Way[] ways = {Garbage::inPlace, Garbage::inside, Garbage::total};
        String[] names = {"one number, written in place", "a new Money inside each row", "the total is a new Money"};
        double[] best = {1e9, 1e9, 1e9}; double[] bytes = new double[3];
        long right = inPlace(prices);
        for (int round = 0; round < 25; round++)
            for (int w = 0; w < 3; w++) {
                long b = me.getCurrentThreadAllocatedBytes(), t = System.nanoTime();
                if (ways[w].run(prices) != right) throw new IllegalStateException("wrong sum");
                best[w] = Math.min(best[w], (System.nanoTime() - t) / (double) ROWS);
                bytes[w] = (me.getCurrentThreadAllocatedBytes() - b) / (double) ROWS;
            }
        for (int w = 0; w < 3; w++) System.out.printf(java.util.Locale.ROOT, "  %-30s %5.2f ns a row %6.1f bytes a row%n", names[w], best[w], bytes[w]);
        long pauses = 0, ms = 0;
        for (var gc : ManagementFactory.getGarbageCollectorMXBeans()) { pauses += gc.getCollectionCount(); ms += gc.getCollectionTime(); }
        System.out.printf("  collections: %d, together %d ms%n", pauses, ms);
    }
}
