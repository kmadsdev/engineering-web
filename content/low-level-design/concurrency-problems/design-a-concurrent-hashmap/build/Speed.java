// How many calls per second do five maps answer? Start it with: python3 ../speed.py
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class Speed {
    interface Table { Long get(Long k); void put(Long k, Long v); }
    static final int N = 1_000_000, BINS = 1 << 21, WINDOW = 20, ROUNDS = 11;
    static volatile boolean stop;
    static volatile long sink;

    static Table stripes(int locks) {
        var m = new StripedMap<Long, Long>(BINS, locks);
        return new Table() { public Long get(Long k) { return m.get(k); } public void put(Long k, Long v) { m.put(k, v); } };
    }

    static double run(int threads, Table map, Long[] keys, int hot, int writes) throws Exception {
        var total = new LongAdder();
        var ready = new CountDownLatch(threads);
        var go = new CountDownLatch(1);
        var all = new Thread[threads];
        stop = false;
        for (int t = 0; t < threads; t++) {
            int me = t;
            all[t] = new Thread(() -> {
                long x = 88172645463325252L * (me + 1) | 1, n = 0, sum = 0;
                ready.countDown();
                try { go.await(); } catch (InterruptedException e) { }
                while (!stop) {
                    for (int c = 0; c < 32; c++, n++) {
                        x ^= x << 13; x ^= x >>> 7; x ^= x << 17;
                        Long key = keys[(int) ((x >>> 20) % hot)];
                        if ((x >>> 50) % 10 < writes) map.put(key, key);     // so many calls in ten write
                        else sum += map.get(key);
                    }
                }
                total.add(n); sink = sum;
            });
            all[t].start();
        }
        ready.await();
        long from = System.nanoTime();
        go.countDown();
        Thread.sleep(WINDOW);
        stop = true;
        for (Thread t : all) t.join();
        return total.sum() * 1e3 / (System.nanoTime() - from);                 // million calls per second
    }

    static String best(double[] v) {                                          // other programs only slow it down
        Arrays.sort(v);
        return String.format(Locale.US, "%.1f (%.1f)", v[v.length - 1], v[0]);
    }

    static String median(double[] v) {
        Arrays.sort(v);
        return String.format(Locale.US, "%.1f (%.1f to %.1f)", v[v.length / 2], v[0], v[v.length - 1]);
    }

    public static void main(String[] args) throws Exception {
        var keys = new Long[N];
        for (int i = 0; i < N; i++) keys[i] = (long) i;
        var mine = new SignMap<Long, Long>(BINS, 16, Integer.MAX_VALUE);
        var java = new ConcurrentHashMap<Long, Long>(N);
        var maps = new LinkedHashMap<String, Table>();
        maps.put("one lock", stripes(1));
        maps.put("16 locks", stripes(16));
        maps.put("1,024 locks", stripes(1024));
        maps.put("our SignMap", new Table() {
            public Long get(Long k) { return mine.get(k); } public void put(Long k, Long v) { mine.put(k, v, false); } });
        maps.put("ConcurrentHashMap", new Table() {
            public Long get(Long k) { return java.get(k); } public void put(Long k, Long v) { java.put(k, v); } });
        for (Table m : maps.values()) for (Long k : keys) m.put(k, k);
        int[] threads = {1, 2, 4, 8, 10};
        var got = new TreeMap<String, double[]>();
        for (int r = -3; r < ROUNDS; r++)                                      // three rounds to warm up
            for (int t : threads)
                for (var m : maps.entrySet()) {
                    double v = run(t, m.getValue(), keys, N, 1);
                    if (r >= 0) got.computeIfAbsent(m.getKey() + t, k -> new double[ROUNDS])[r] = v;
                }
        System.out.printf("Java %d, 1,000,000 keys, 90 %% reads, million calls per second, best of %d rounds (slowest)%n", Runtime.version().feature(), ROUNDS);
        System.out.printf("%-18s%14s%14s%14s%14s%14s%n", "threads", "1", "2", "4", "8", "10");
        for (String m : maps.keySet()) {
            System.out.printf("%-18s", m);
            for (int t : threads) System.out.printf("%14s", best(got.get(m + t)));
            System.out.println();
        }
        System.out.printf("%-38s%26s%28s%n", "ConcurrentHashMap, 10 threads, median", "all keys", "one key");
        for (int writes : new int[] {0, 1, 10}) {
            double[] spread = new double[ROUNDS], one = new double[ROUNDS];
            for (int r = 0; r < ROUNDS; r++) {
                spread[r] = run(10, maps.get("ConcurrentHashMap"), keys, N, writes);
                one[r] = run(10, maps.get("ConcurrentHashMap"), keys, 1, writes);
            }
            System.out.printf("%-38s%26s%28s%n", writes * 10 + " % writes", median(spread), median(one));
        }
    }
}
