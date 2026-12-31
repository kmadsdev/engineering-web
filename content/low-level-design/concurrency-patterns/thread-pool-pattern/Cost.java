// What does a thread cost? Run: python3 cost.py  (it starts this file)
import java.util.*;
import java.util.concurrent.*;

public class Cost {
    static long rss() throws Exception {                            // memory that's really in use, in KB
        var p = new ProcessBuilder("ps", "-o", "rss=", "-p", "" + ProcessHandle.current().pid()).start();
        return Long.parseLong(new String(p.getInputStream().readAllBytes()).trim());
    }

    static long median(long[] t) { Arrays.sort(t); return t[t.length / 2]; }

    public static void main(String[] a) throws Exception {
        int n = 3000;
        long[] fresh = new long[n], kept = new long[n];
        var pool = Executors.newFixedThreadPool(1);
        Runnable nothing = () -> { };
        for (int round = 0; round < 3; round++)
            for (int i = 0; i < n; i++) {                           // the two take turns
                long t0 = System.nanoTime();
                var thread = new Thread(nothing);
                thread.start();
                thread.join();
                long t1 = System.nanoTime();
                pool.submit(nothing).get();
                long t2 = System.nanoTime();
                fresh[i] = t1 - t0;
                kept[i] = t2 - t1;
            }
        pool.shutdown();
        System.out.println("fresh " + median(fresh));
        System.out.println("kept " + median(kept));
        var gate = new CountDownLatch(1);
        var ready = new Semaphore(0);
        long before = rss();
        for (int i = 0; i < 2000; i++) {
            new Thread(() -> { ready.release(); try { gate.await(); } catch (InterruptedException e) { } }).start();
        }
        ready.acquire(2000);
        System.out.println("memory " + (rss() - before) / 2000.0);
        gate.countDown();
    }
}
