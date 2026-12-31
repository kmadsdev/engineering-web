// Where does an error go? Run: python3 jrun.py Vanish.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Vanish {
    public static void main(String[] a) throws Exception {
        var printed = new CountDownLatch(1);
        Thread.setDefaultUncaughtExceptionHandler((t, e) -> {
            System.out.println("   printed by " + t.getName() + ": " + e.getMessage());
            printed.countDown();
        });
        Runnable bad = () -> { throw new IllegalStateException("form 12 is missing"); };

        System.out.println("execute(bad), then a good one");
        var one = Executors.newFixedThreadPool(1);
        one.execute(bad);
        printed.await(5, TimeUnit.SECONDS);
        one.submit(() -> System.out.println("   the next task runs on " + Thread.currentThread().getName())).get();
        one.shutdown();

        System.out.println("submit(bad), and nobody asks");
        var two = Executors.newFixedThreadPool(1);
        Future<?> ticket = two.submit(bad);
        two.shutdown();
        two.awaitTermination(5, TimeUnit.SECONDS);
        System.out.println("   ticket: " + ticket.state() + ", printed: nothing");
        try { ticket.get(); } catch (ExecutionException e) { System.out.println("   get(): " + e.getCause().getMessage()); }

        System.out.println("scheduleAtFixedRate, every 10 ms, the third run fails");
        var clock = Executors.newScheduledThreadPool(1);
        var runs = new AtomicInteger();
        var nightly = clock.scheduleAtFixedRate(() -> { if (runs.incrementAndGet() == 3) bad.run(); }, 0, 10, TimeUnit.MILLISECONDS);
        while (!nightly.isDone()) Thread.sleep(1);
        Thread.sleep(200);                                          // time for twenty more runs
        System.out.println("   runs: " + runs + ", ticket: " + nightly.state() + ", printed: nothing");
        clock.shutdown();

        System.out.println("submit() on a full pool that throws old or new tasks away in silence");
        for (var silent : new RejectedExecutionHandler[] {new ThreadPoolExecutor.DiscardPolicy(), new ThreadPoolExecutor.DiscardOldestPolicy()}) {
            var gate = new CountDownLatch(1);
            var full = new ThreadPoolExecutor(1, 1, 0, TimeUnit.SECONDS, new ArrayBlockingQueue<>(1), silent);
            full.submit(() -> { gate.await(); return 1; });
            var second = full.submit(() -> 2);
            var third = full.submit(() -> 3);
            gate.countDown();
            full.shutdown();
            full.awaitTermination(5, TimeUnit.SECONDS);
            System.out.printf("   %-20s pool ended, ticket 2: %s, ticket 3: %s%n", silent.getClass().getSimpleName(), second.state(), third.state());
        }
    }
}
