// What one entry takes in Java: bytes that the thread allocated for 1,000 objects of each kind. Run: python3 start.py Bytes.java
import java.lang.management.ManagementFactory;
import java.util.*;
import java.util.function.IntFunction;

public class Bytes {
    static final class Node { Long key; byte[] value; Node prev, next; }
    static Object[] keep = new Object[1000];

    static long each(IntFunction<Object> make) {
        var bean = (com.sun.management.ThreadMXBean) ManagementFactory.getThreadMXBean();
        long smallest = Long.MAX_VALUE;
        for (int round = 0; round < 5; round++) {
            long before = bean.getCurrentThreadAllocatedBytes();
            for (int i = 0; i < 1000; i++) keep[i] = make.apply(i);
            smallest = Math.min(smallest, bean.getCurrentThreadAllocatedBytes() - before);
        }
        return smallest / 1000;
    }

    public static void main(String[] args) {
        long key = each(i -> Long.valueOf(1_000_000L + i)), value = each(i -> new byte[1024]), node = each(i -> new Node());
        Object one = new Object();
        long pair = each(i -> new AbstractMap.SimpleEntry<>(one, one)), table = each(i -> new Object[2048]);
        System.out.printf("Java %d%nkey (Long) %d, value (byte[1024]) %,d, node with prev and next %d, table of 2,048 references %,d%n",
                Runtime.version().feature(), key, value, node, table);
        long filled = each(i -> { Map<Integer, Integer> m = new HashMap<>(); m.put(1, 1); return m; });
        long empty = each(i -> { Map<Integer, Integer> m = new HashMap<>(); return m; });
        long linked = each(i -> { Map<Integer, Integer> m = new LinkedHashMap<>(); m.put(1, 1); return m; })
                - each(i -> { Map<Integer, Integer> m = new LinkedHashMap<>(); return m; }) - (16 + 16 * 4);
        long entry = filled - empty - (16 + 16 * 4);            // the first put also makes a table of 16 references
        System.out.printf("entry of a HashMap %d, entry of a LinkedHashMap %d%n", entry, linked);
        System.out.printf("per entry by hand: %d + %,d + %d + %d + %,d / 1,000 = %,.1f bytes%n", key, value, node, entry, table,
                key + value + node + entry + table / 1000.0);
        System.out.printf("per entry with LinkedHashMap: %d + %,d + %d + %,d / 1,000 = %,.1f bytes%n", key, value, linked, table,
                key + value + linked + table / 1000.0);
    }
}
