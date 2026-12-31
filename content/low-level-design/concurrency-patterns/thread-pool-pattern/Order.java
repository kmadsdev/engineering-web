// 181 files at once for ThreadPoolExecutor in four settings. Run: python3 jrun.py Order.java
import java.util.*;
import java.util.concurrent.*;

public class Order {
    static void wednesday(int core, int max, String name, BlockingQueue<Runnable> queue) throws Exception {
        var booths = new Semaphore(8, true);                        // eight quiet booths
        var order = Collections.synchronizedList(new ArrayList<Integer>());
        var gate = new CountDownLatch(1);                           // nobody finishes before all 181 are at the door
        var pool = new ThreadPoolExecutor(core, max, 60, TimeUnit.SECONDS, queue);
        var refused = new ArrayList<Integer>();
        int threadsAt108 = 0, queueAt108 = 0;
        for (int i = 1; i <= 181; i++) {
            int file = i;
            try {
                pool.execute(() -> {
                    order.add(file);
                    try { gate.await(); booths.acquire(); Thread.sleep(5); booths.release(); Thread.sleep(45); }
                    catch (InterruptedException e) { }
                });
            } catch (RejectedExecutionException e) { refused.add(file); }
            if (i == 108) { threadsAt108 = pool.getPoolSize(); queueAt108 = pool.getQueue().size(); }
        }
        String after181 = pool.getPoolSize() + " + " + queue.size();
        gate.countDown();
        pool.shutdown();
        pool.awaitTermination(10, TimeUnit.SECONDS);
        System.out.printf("%4d %7d   %-14s %-14s %-14s %-12s %s%n", core, max, name, threadsAt108 + " + " + queueAt108, after181,
                refused.isEmpty() ? "nobody" : refused.size() == 1 ? "" + refused.get(0) : refused.get(0) + " to " + refused.getLast(),
                !order.contains(109) ? "109 refused" : order.indexOf(109) < order.indexOf(9) ? "yes" : "no");
    }

    public static void main(String[] a) throws Exception {
        System.out.println("                             threads + tasks in the queue");
        System.out.println("core maximum   queue          after 108      after 181      refused      109 before 9?");
        wednesday(8, 80, "100 places", new ArrayBlockingQueue<>(100));
        wednesday(80, 80, "100 places", new ArrayBlockingQueue<>(100));
        wednesday(8, 80, "no limit", new LinkedBlockingQueue<>());
        wednesday(8, 80, "no places", new SynchronousQueue<>());
    }
}
