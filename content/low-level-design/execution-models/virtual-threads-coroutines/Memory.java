// n tasks wait for one signal. Started by memory.py, which reads the memory of this process from outside.
import java.util.concurrent.CountDownLatch;

public class Memory {
    static final CountDownLatch signal = new CountDownLatch(1);
    static volatile long sink;

    static long handler(int depth, long page) {         // depth: how many functions deep it waits
        if (depth > 1) return handler(depth - 1, page + 1) + page;
        try { signal.await(); } catch (InterruptedException e) { throw new RuntimeException(e); }
        return page;
    }
    static void start(boolean virtual, int depth, int count) throws Exception {
        for (int i = 0; i < count; i++) {
            long page = i;
            Runnable work = () -> sink = handler(depth, page);
            Thread t = virtual ? Thread.ofVirtual().unstarted(work) : Thread.ofPlatform().daemon().unstarted(work);
            t.start();
        }
    }
    static void report() throws Exception {
        for (int i = 0; i < 3; i++) { System.gc(); Thread.sleep(30); }
        long live = Runtime.getRuntime().totalMemory() - Runtime.getRuntime().freeMemory();
        System.out.println("ready " + live);
        System.in.read();
    }
    public static void main(String[] args) throws Exception {
        boolean virtual = args[0].equals("virtual");
        int n = Integer.parseInt(args[1]), depth = Integer.parseInt(args[2]);
        start(virtual, depth, 500);                     // the first ones load classes and carriers
        while (signal.getCount() == 1 && waiting() < 500) Thread.sleep(5);
        report();
        start(virtual, depth, n);
        while (waiting() < 500 + n) Thread.sleep(5);
        report();
        Runtime.getRuntime().halt(0);
    }
    static final java.lang.reflect.Method LENGTH;
    static final Object SYNC;
    static {
        try {
            var f = CountDownLatch.class.getDeclaredField("sync");
            f.setAccessible(true);
            SYNC = f.get(signal);
            LENGTH = java.util.concurrent.locks.AbstractQueuedSynchronizer.class.getMethod("getQueueLength");
        } catch (Exception e) { throw new RuntimeException(e); }
    }
    static int waiting() throws Exception { return (Integer) LENGTH.invoke(SYNC); }
}
