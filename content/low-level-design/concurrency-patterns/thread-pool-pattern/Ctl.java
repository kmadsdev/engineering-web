// The one number in which ThreadPoolExecutor keeps its state. Run: python3 jrun.py Ctl.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Ctl {
    static ThreadPoolExecutor pool;

    static void look(String when) throws Exception {
        var field = ThreadPoolExecutor.class.getDeclaredField("ctl");       // private: jrun.py opens the door with --add-opens
        field.setAccessible(true);
        int ctl = ((AtomicInteger) field.get(pool)).get();
        String[] names = {"SHUTDOWN", "STOP", "TIDYING", "TERMINATED", "", "", "", "RUNNING"};
        System.out.printf("%-26s %08X   %-10s %2d threads%n", when, ctl, names[ctl >>> 29], ctl & 0x1FFFFFFF);
    }

    static String plain(Object o) { return o.toString().replaceAll("@[0-9a-f]+|/0x[0-9a-f]+", ""); }

    public static void main(String[] a) throws Exception {
        var gate = new CountDownLatch(1);
        Callable<String> file = () -> { gate.await(); return "a date"; };
        pool = new ThreadPoolExecutor(8, 80, 60, TimeUnit.SECONDS, new ArrayBlockingQueue<>(100));
        look("new");
        for (int i = 1; i <= 180; i++) {
            pool.submit(file);
            if (i == 8 || i == 108 || i == 109 || i == 180) look("after task " + i);
        }
        System.out.println("\nthe pool says about itself:\n  " + plain(pool));
        System.out.println("the oldest entry in the queue, task 9:\n  " + plain(pool.getQueue().peek()) + "\n");
        pool.shutdown();
        look("shutdown()");
        gate.countDown();
        pool.awaitTermination(5, TimeUnit.SECONDS);
        look("all tasks done");
    }
}
