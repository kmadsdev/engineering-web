// Threads against throughput. Run: python3 rate.py  (it starts this file and works out the table)
// words: "mixed" 5 ms of computing + 45 ms of waiting, "wait" only the waiting, "compute" only the computing
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Rate {
    static volatile long sink;
    static long rounds;

    static void compute(long n) {
        long x = 88172645463325252L;
        for (long i = 0; i < n; i++) { x ^= x << 13; x ^= x >>> 7; x ^= x << 17; }
        sink = x;
    }

    static void calibrate() {                                       // how many rounds are 5 ms on one fast core, alone
        compute(20_000_000);
        long best = Long.MAX_VALUE, n = 2_000_000;
        for (int i = 0; i < 25; i++) {
            long t = System.nanoTime();
            compute(n);
            best = Math.min(best, System.nanoTime() - t);
        }
        rounds = n * 5_000_000 / best;
    }

    static String measure(String kind, int threads, int millis) throws Exception {
        var pool = Executors.newFixedThreadPool(threads);
        var stop = new AtomicBoolean();
        var ready = new CountDownLatch(threads);
        var go = new CountDownLatch(1);
        var done = new LongAdder(); var inside = new LongAdder(); var slept = new LongAdder();
        long[] window = new long[2];
        for (int t = 0; t < threads; t++) pool.execute(() -> {
            ready.countDown();
            try {
                go.await();
                Thread.sleep(ThreadLocalRandom.current().nextInt(50));  // so that they don't all begin together
                while (!stop.get()) {
                    long a = System.nanoTime();
                    if (!kind.equals("wait")) compute(rounds);
                    long b = System.nanoTime();
                    if (!kind.equals("compute")) Thread.sleep(45);
                    long c = System.nanoTime();
                    if (c >= window[0] && c < window[1]) { done.increment(); inside.add(c - a); slept.add(c - b); }
                }
            } catch (InterruptedException e) { }
        });
        ready.await();
        int before = kind.equals("mixed") ? 100 + threads : 100;       // a crowd needs longer until it runs evenly
        window[0] = System.nanoTime() + before * 1_000_000L;
        window[1] = window[0] + millis * 1_000_000L;
        go.countDown();
        Thread.sleep(before + millis);
        stop.set(true);
        pool.shutdown();
        pool.awaitTermination(20, TimeUnit.SECONDS);
        double n = Math.max(1, done.sum());
        return "%s %d %.1f %.2f %.2f".formatted(kind, threads, n * 1000 / millis, inside.sum() / n / 1e6, slept.sum() / n / 1e6);
    }

    public static void main(String[] a) throws Exception {
        calibrate();
        System.out.println("machine " + Runtime.getRuntime().availableProcessors());
        for (int round = 0; round < 2; round++) {
            for (int n : new int[] {1, 8, 20, 40, 80, 100}) System.out.println(measure("mixed", n, 350));
            for (int n : new int[] {200, 400}) System.out.println(measure("mixed", n, 700));
            for (int n : new int[] {8, 400}) System.out.println(measure("wait", n, 250));
            for (int n : new int[] {1, 8, 20, 100}) System.out.println(measure("compute", n, 350));
        }
    }
}
