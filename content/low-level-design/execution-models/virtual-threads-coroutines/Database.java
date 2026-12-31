// 4,000 tasks wake up at once and want one of ten connections, 5 ms each. They do nothing else. Started by database.py
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Database {
    static final int TASKS = 4000, CONNECTIONS = 10;

    static void run(String name, Semaphore door, long doorPatienceMs) throws Exception {
        var pool = new Semaphore(CONNECTIONS, true);            // a connection pool that gives up after a second
        var served = new AtomicInteger();
        var refused = new AtomicInteger();
        var timedOut = new AtomicInteger();
        var atOnce = new AtomicInteger();
        var most = new AtomicInteger();
        long t0 = System.nanoTime();
        try (var tasks = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < TASKS; i++) tasks.submit(() -> {
                if (door != null && !door.tryAcquire(doorPatienceMs, TimeUnit.MILLISECONDS)) return refused.incrementAndGet();
                try {
                    if (!pool.tryAcquire(1, TimeUnit.SECONDS)) return timedOut.incrementAndGet();
                    try {
                        most.accumulateAndGet(atOnce.incrementAndGet(), Math::max);
                        Thread.sleep(5);                        // the query
                        atOnce.decrementAndGet();
                        return served.incrementAndGet();
                    } finally { pool.release(); }
                } finally { if (door != null) door.release(); }
            });
        }
        if (most.get() != CONNECTIONS || served.get() + refused.get() + timedOut.get() != TASKS) throw new AssertionError();
        System.out.printf("%-36s %4d served, %4d errors after 1 s, %4d turned away at once, done after %.1f s%n", name,
                served.get(), timedOut.get(), refused.get(), (System.nanoTime() - t0) / 1e9);
    }
    public static void main(String[] args) throws Exception {
        run("all run to the pool", null, 0);
        run("a door for 10, waits without limit", new Semaphore(CONNECTIONS, true), Long.MAX_VALUE);
        run("a door for 100, no waiting outside", new Semaphore(100, true), 0);
    }
}
