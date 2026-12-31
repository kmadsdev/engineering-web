// What Java does when the function of computeIfAbsent uses the same map. Run it with: java Recursive.java
import java.lang.management.*;
import java.util.concurrent.*;

class Recursive {
    static int fib(ConcurrentHashMap<Integer, Integer> cache, int n) {
        if (n < 2) return n;
        return cache.computeIfAbsent(n, k -> fib(cache, k - 2) + fib(cache, k - 1));
    }

    static void attempt(String what, Callable<Object> call) {
        String end;
        try { end = "answer " + call.call(); } catch (Throwable t) { end = t.toString(); }
        System.out.println(what + ": " + end);
    }

    public static void main(String[] args) throws Exception {
        System.out.println("Java " + Runtime.version().feature());
        attempt("3 needs 19, the same bin", () -> {
            var map = new ConcurrentHashMap<Integer, Integer>();      // 16 bins
            return map.computeIfAbsent(3, k -> map.computeIfAbsent(19, j -> 1) + 1);
        });
        attempt("3 needs 4, another bin", () -> {
            var map = new ConcurrentHashMap<Integer, Integer>();
            return map.computeIfAbsent(3, k -> map.computeIfAbsent(4, j -> 1) + 1);
        });
        attempt("fib(25), 16 bins at first", () -> fib(new ConcurrentHashMap<>(), 25));

        var map = new ConcurrentHashMap<Integer, Integer>();
        var both = new CountDownLatch(2);
        Thread[] two = new Thread[2];
        for (int t = 0; t < 2; t++) {
            int mine = 3 + t, other = 4 - t;                          // one needs 4 for 3, the other 3 for 4
            two[t] = new Thread(() -> map.computeIfAbsent(mine, k -> {
                both.countDown();
                try { both.await(); } catch (InterruptedException e) { }
                return map.computeIfAbsent(other, j -> 1) + 1;
            }));
            two[t].setDaemon(true);
            two[t].start();
        }
        long[] stuck = null;
        for (long end = System.nanoTime() + 10_000_000_000L; stuck == null && System.nanoTime() < end; Thread.sleep(10))
            stuck = ManagementFactory.getThreadMXBean().findDeadlockedThreads();
        System.out.println("two threads, 3 needs 4 and 4 needs 3: " + (stuck == null ? "no deadlock found" :
                stuck.length + " threads wait for each other forever, states " + two[0].getState() + " and " + two[1].getState()));
    }
}
