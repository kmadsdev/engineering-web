// 10,000 tasks that each wait 100 ms, with 200 platform threads and with a virtual thread for each. Started by many.py
import java.util.concurrent.*;

public class Many {
    static final int TASKS = 10_000;

    static long run(ExecutorService threads) {
        long t0 = System.nanoTime();
        try (threads) {
            for (int i = 0; i < TASKS; i++) threads.submit(() -> { Thread.sleep(100); return 0; });
        }                                               // close() waits until all are done
        return (System.nanoTime() - t0) / 1_000_000;
    }
    public static void main(String[] args) {
        run(Executors.newVirtualThreadPerTaskExecutor());       // a first round to warm up
        System.out.println("200 platform threads:       " + run(Executors.newFixedThreadPool(200)) + " ms");
        System.out.println("a virtual thread per task:  " + run(Executors.newVirtualThreadPerTaskExecutor()) + " ms");
    }
}
