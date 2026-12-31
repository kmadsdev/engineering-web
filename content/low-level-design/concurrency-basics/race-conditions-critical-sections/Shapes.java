// The four shapes of the gap, each broken and each as one step. Run: java Shapes.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Shapes {
    static final int N = 1_000_000;

    static void both(Runnable work) throws Exception {               // two threads do the same work at the same time
        var gate = new CyclicBarrier(2);
        Runnable one = () -> { try { gate.await(); } catch (Exception e) { throw new IllegalStateException(e); } work.run(); };
        Thread a = new Thread(one), b = new Thread(one);
        a.start(); b.start(); a.join(); b.join();
    }

    static class Count { volatile int broken; final AtomicInteger whole = new AtomicInteger(); }

    interface Withdraw { void from(ConcurrentHashMap<Integer, Integer> map); }

    static int lowest(Withdraw way) throws Exception {               // 80 from an account with 100, twice, in many rounds
        int low = 100;
        for (int round = 0; round < 20_000; round++) {
            var map = new ConcurrentHashMap<>(java.util.Map.of(7, 100));
            both(() -> way.from(map));
            low = Math.min(low, map.get(7));
        }
        return low;
    }

    public static void main(String[] args) throws Exception {
        var c = new Count();
        both(() -> { for (int i = 0; i < N; i++) { c.broken = c.broken + 1; c.whole.incrementAndGet(); } });
        System.out.println("count = count + 1    " + (c.broken < 2 * N ? "loses some" : "loses none"));
        System.out.println("incrementAndGet      " + (c.whole.get() < 2 * N ? "loses some" : "loses none"));

        var twice = new int[2];
        for (int round = 0; round < 20_000; round++) {
            var map = new ConcurrentHashMap<Integer, Object>();
            var puts = new AtomicInteger();
            both(() -> { if (!map.containsKey(7)) { map.put(7, new Object()); puts.incrementAndGet(); } });
            if (puts.get() == 2) twice[0]++;
            var map2 = new ConcurrentHashMap<Integer, Object>();
            var first = new AtomicInteger();
            both(() -> { if (map2.putIfAbsent(7, new Object()) == null) first.incrementAndGet(); });
            if (first.get() != 1) twice[1]++;
        }
        System.out.println("containsKey, put     " + (twice[0] > 0 ? "puts two objects" : "puts one"));
        System.out.println("putIfAbsent          " + (twice[1] > 0 ? "puts two objects" : "puts one"));

        int lost = 0;
        for (int round = 0; round < 20_000; round++) {
            var map = new ConcurrentHashMap<>(java.util.Map.of(7, 100));
            both(() -> map.put(7, map.get(7) - 80));
            if (map.get(7) == 20) lost++;                            // two withdrawals, and only one of them counts
        }
        System.out.println("get, put             " + (lost > 0 ? "loses some" : "loses none"));
        System.out.println("compute              lowest balance " + lowest(m -> m.compute(7, (id, b) -> b - 80)));
        System.out.println("compute with a check lowest balance " + lowest(m -> m.compute(7, (id, b) -> b >= 80 ? b - 80 : b)));
    }
}
