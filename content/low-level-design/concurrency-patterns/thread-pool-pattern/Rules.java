// Java's ThreadPoolExecutor in every small setting: what happens to each task, and who starts next.
// Run: python3 rules.py  (it starts this file and compares it with a plain model)
import java.util.*;
import java.util.concurrent.*;

public class Rules {
    static String trace(int core, int max, int limit, int tasks) throws Exception {
        BlockingQueue<Runnable> queue = limit == 0 ? new SynchronousQueue<>() : new ArrayBlockingQueue<>(limit);
        var pool = new ThreadPoolExecutor(core, max, 60, TimeUnit.SECONDS, queue);
        var begun = new LinkedBlockingQueue<Integer>();
        var gates = new ArrayList<CountDownLatch>();
        var said = new StringBuilder();
        var hand = new TreeSet<Integer>();
        for (int t = 1; t <= tasks; t++) {
            int n = t;
            var gate = new CountDownLatch(1);
            gates.add(gate);
            int threads = pool.getPoolSize();
            try {
                pool.execute(() -> {
                    begun.add(n);
                    try { gate.await(5, TimeUnit.SECONDS); } catch (InterruptedException e) { }
                });
                if (pool.getPoolSize() > threads) {
                    said.append("T");                               // a new thread, and it runs this task
                    Integer first = begun.poll(5, TimeUnit.SECONDS);
                    if (first == null || first != n) throw new IllegalStateException("new thread took " + first);
                    hand.add(n);
                } else said.append("q");                            // waits in the queue
            } catch (RejectedExecutionException e) { said.append("x"); }
        }
        said.append(" ");
        int waiting = queue.size();
        while (!hand.isEmpty()) {                                   // the lowest task ends first
            gates.get(hand.pollFirst() - 1).countDown();
            if (waiting-- > 0) {
                int next = begun.poll(5, TimeUnit.SECONDS);
                said.append(next);
                hand.add(next);
            }
        }
        pool.shutdown();
        if (!pool.awaitTermination(5, TimeUnit.SECONDS)) throw new IllegalStateException("didn't end");
        return said.toString().trim();
    }

    public static void main(String[] a) throws Exception {
        for (int core = 1; core <= 3; core++) for (int max = core; max <= 3; max++)
            for (int limit = 0; limit <= 3; limit++) for (int tasks = 1; tasks <= 6; tasks++)
                System.out.println(core + " " + max + " " + limit + " " + tasks + " " + trace(core, max, limit, tasks));
    }
}
