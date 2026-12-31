// Six in the evening: 2 tasks run, 3 wait, 1 comes too late. Run: python3 jrun.py End.java
import java.util.*;
import java.util.concurrent.*;

public class End {
    static void evening(String how, boolean hears) throws Exception {
        var gate = new CountDownLatch(1);
        var begun = new CountDownLatch(2);
        var log = Collections.synchronizedSet(new TreeSet<String>());
        var pool = Executors.newFixedThreadPool(2);
        var tickets = new ArrayList<Future<?>>();
        for (int i = 1; i <= 5; i++) {
            int n = i;
            tickets.add(pool.submit(() -> {
                begun.countDown();
                while (true) {
                    try { gate.await(); log.add(n + " finished"); return; }
                    catch (InterruptedException e) { if (hears) { log.add(n + " broken off"); return; } }  // a deaf task goes on
                }
            }));
        }
        begun.await();
        int handedBack = 0;
        if (how.equals("shutdown")) pool.shutdown(); else handedBack = pool.shutdownNow().size();
        String late;
        try { pool.submit(() -> log.add("6 finished")); late = "accepted"; } catch (RejectedExecutionException e) { late = "refused"; }
        boolean endedAlone = pool.awaitTermination(200, TimeUnit.MILLISECONDS);
        gate.countDown();
        pool.awaitTermination(5, TimeUnit.SECONDS);
        System.out.printf("%-12s tasks %s: %s%n   handed back %d, task 6 %s, over before the work was done: %s, ticket 3 in the end: %s%n",
                how + "()", hears ? "that listen" : "that are deaf", String.join(", ", log), handedBack, late, endedAlone ? "yes" : "no", tickets.get(2).state());
    }

    public static void main(String[] a) throws Exception {
        evening("shutdown", true);
        evening("shutdownNow", true);
        evening("shutdownNow", false);
    }
}
