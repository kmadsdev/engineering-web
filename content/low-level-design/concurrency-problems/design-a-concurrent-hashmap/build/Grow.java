// The longest single call while a map grows from 1 to 4 million entries. Start it with: python3 ../grow.py
import java.lang.management.*;
import java.util.*;
import java.util.concurrent.*;

class Grow {
    interface Table { Integer get(Integer k); void put(Integer k, Integer v); }
    static final int FROM = 1_000_000, TO = 4_000_000, WRITERS = 4, ROUNDS = 7;
    static Integer[] keys = new Integer[TO];
    static volatile boolean stop;
    static ConcurrentHashMap<Integer, Integer> java;

    static Table make(int kind) {
        if (kind == 0) {
            var m = new HashMap<Integer, Integer>();
            return new Table() {
                public synchronized Integer get(Integer k) { return m.get(k); }
                public synchronized void put(Integer k, Integer v) { m.put(k, v); } };
        }
        if (kind == 1) {
            var m = new ConcurrentHashMap<Integer, Integer>();
            java = m;
            return new Table() {
                public Integer get(Integer k) { return m.get(k); } public void put(Integer k, Integer v) { m.put(k, v); } };
        }
        var m = new SignMap<Integer, Integer>(16, 16, 1);                      // one range of 16 bins per call
        return new Table() {
            public Integer get(Integer k) { return m.get(k); } public void put(Integer k, Integer v) { m.put(k, v, false); } };
    }

    static int bins() throws Exception {                                        // needs --add-opens
        var f = ConcurrentHashMap.class.getDeclaredField("table");
        f.setAccessible(true);
        return ((Object[]) f.get(java)).length;
    }

    /** Longest put and longest get in milliseconds, and the whole time. */
    static double[] round(int kind) throws Exception {
        Table map = make(kind);
        for (int i = 0; i < FROM; i++) map.put(keys[i], keys[i]);
        var longest = new double[WRITERS + 1];
        var all = new Thread[WRITERS + 1];
        stop = false;
        for (int w = 0; w < WRITERS; w++) {
            int me = w;
            all[w] = new Thread(() -> {
                long max = 0;
                for (int i = FROM + me; i < TO; i += WRITERS) {
                    long t = System.nanoTime();
                    map.put(keys[i], keys[i]);
                    max = Math.max(max, System.nanoTime() - t);
                }
                longest[me] = max / 1e6;
            });
        }
        all[WRITERS] = new Thread(() -> {
            long max = 0;
            for (int i = 0; !stop; i = (i + 7919) % FROM) {
                long t = System.nanoTime();
                if (map.get(keys[i]) == null) throw new IllegalStateException("a key is missing");
                max = Math.max(max, System.nanoTime() - t);
            }
            longest[WRITERS] = max / 1e6;
        });
        long t = System.nanoTime();
        for (Thread x : all) x.start();
        for (int w = 0; w < WRITERS; w++) all[w].join();
        double whole = (System.nanoTime() - t) / 1e6;
        stop = true;
        all[WRITERS].join();
        double put = 0;
        for (int w = 0; w < WRITERS; w++) put = Math.max(put, longest[w]);
        return new double[] {put, longest[WRITERS], whole};
    }

    static int mix(int x) {                                                     // different keys, scattered like dice
        x ^= x >>> 16; x *= 0x85ebca6b; x ^= x >>> 13; x *= 0xc2b2ae35; return x ^ x >>> 16;
    }

    static long collections() {
        long n = 0;
        for (var g : ManagementFactory.getGarbageCollectorMXBeans()) n += g.getCollectionCount();
        return n;
    }

    public static void main(String[] args) throws Exception {
        for (int i = 0; i < TO; i++) keys[i] = i;
        var tidy = keys.clone();
        for (int i = 0; i < TO; i++) keys[i] = mix(i);
        String[] names = {"HashMap, one lock", "ConcurrentHashMap", "SignMap, one range"};
        var got = new double[3][3][ROUNDS];
        long disturbed = 0;
        for (int r = -1; r < ROUNDS; r++)
            for (int kind = 0; kind < 3; kind++) {
                System.gc();
                long before = collections();
                double[] v = round(kind);
                disturbed += collections() - before;
                for (int c = 0; c < 3 && r >= 0; c++) got[kind][c][r] = v[c];
            }
        System.out.printf("Java %d, %d writers and 1 reader, 1 to 4 million entries, ms, calmest of %d rounds (median, largest)%n",
                Runtime.version().feature(), WRITERS, ROUNDS);
        System.out.printf("%-20s%26s%26s%12s%n", "", "longest put", "longest get", "all puts");
        for (int kind = 0; kind < 3; kind++) {
            for (double[] v : got[kind]) Arrays.sort(v);
            System.out.printf(Locale.US, "%-20s%8.2f (%6.2f, %7.2f)%8.2f (%6.2f, %7.2f)%12.0f%n", names[kind],
                    got[kind][0][0], got[kind][0][ROUNDS / 2], got[kind][0][ROUNDS - 1],
                    got[kind][1][0], got[kind][1][ROUNDS / 2], got[kind][1][ROUNDS - 1], got[kind][2][0]);
        }
        System.out.printf("ConcurrentHashMap has %,d bins at the end", bins());
        keys = tidy;
        round(1);
        System.out.printf(", and %,d when the keys come as 0, 1, 2, 3 ...%n", bins());
        System.out.println("garbage collections during the rounds: " + disturbed);
    }
}
