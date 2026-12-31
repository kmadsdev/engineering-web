// Bytes per entry of HashMap<Long,Long>, trees, and a mutable key. java Mem.java, again with -XX:+UseCompactObjectHeaders
import java.util.*;
public class Mem {
    static long used() {
        for (int i = 0; i < 4; i++) System.gc();
        Runtime r = Runtime.getRuntime();
        return r.totalMemory() - r.freeMemory();
    }
    record Same(int id) { public int hashCode() { return 7; } }                     // every key in one bucket
    record Sorted(int id) implements Comparable<Sorted> {
        public int hashCode() { return 7; }
        public int compareTo(Sorted o) { return Integer.compare(id, o.id); }
    }
    static <K> double lookups(List<K> keys) {
        var m = new HashMap<K, Integer>();
        for (K k : keys) m.put(k, 1);
        long best = Long.MAX_VALUE, sum = 0;
        for (int rep = 0; rep < 20; rep++) {
            long t = System.nanoTime();
            for (K k : keys) sum += m.get(k);
            best = Math.min(best, System.nanoTime() - t);
        }
        return sum == 0 ? 0 : (double) best / keys.size();
    }
    public static void main(String[] a) {
        int n = 1_000_000;
        long before = used();
        var map = new HashMap<Long, Long>();
        for (long i = 0; i < n; i++) map.put(i * 1_000_003, i + 1_000);
        System.out.printf("HashMap<Long,Long>: %.1f bytes per entry%n", (used() - before) / (double) map.size());
        var same = new ArrayList<Same>();
        var sorted = new ArrayList<Sorted>();
        for (int i = 0; i < 5000; i++) { same.add(new Same(i)); sorted.add(new Sorted(i)); }
        System.out.printf("5,000 keys with one hash: %.0f ns per get if comparable, %.0f ns if not%n",
                lookups(sorted), lookups(same));
        var set = new HashSet<List<Integer>>();
        var key = new ArrayList<>(List.of(1, 2));
        set.add(key);
        key.add(3);
        System.out.println("mutated key: contains=" + set.contains(key) + " size=" + set.size()
                + " remove=" + set.remove(key) + " first==key " + (set.iterator().next() == key));
    }
}
