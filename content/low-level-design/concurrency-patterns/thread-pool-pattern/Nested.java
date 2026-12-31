// Tasks that wait for their own pool. Run: python3 jrun.py Nested.java     or, for one pool that stays stuck: python3 dump.py
import java.util.concurrent.*;

public class Nested {
    static String morning(int core, int max, int files, int later) throws Exception {
        var office = new ThreadPoolExecutor(core, max, 60, TimeUnit.SECONDS, new ArrayBlockingQueue<>(100), r -> {
            var t = new Thread(r, "clerk");
            t.setDaemon(true);
            return t;
        });
        var gate = new CyclicBarrier(files);
        var done = new CountDownLatch(files);
        for (int i = 0; i < files; i++) office.submit(() -> {
            gate.await();                                           // the bad moment: all have begun
            var answer = office.submit(() -> "stamp").get();        // the call to the own office
            done.countDown();
            return answer;
        });
        String seen = "";
        for (int same = 0; same < 10; ) {                           // stuck: all threads busy, all calls in the queue, for 0.1 s
            if (done.await(10, TimeUnit.MILLISECONDS)) { office.shutdown(); return "done"; }
            int threads = office.getPoolSize(), busy = office.getActiveCount(), waiting = office.getQueue().size();
            same = busy == threads && waiting == files ? same + 1 : 0;
            seen = threads + " threads, " + busy + " busy, " + waiting + " waiting";
        }
        if (later > 0) {                                            // more customers come, each with the same question
            for (int i = 0; i < later; i++) office.submit(() -> office.submit(() -> "stamp").get());
            seen = "8 threads, " + office.getQueue().size() + " waiting";
            if (office.getPoolSize() > 8 && done.await(10, TimeUnit.SECONDS)) { office.shutdown(); return "all eight done"; }
        }
        office.shutdownNow();
        return "stuck: " + seen;
    }

    public static void main(String[] a) throws Exception {
        if (a.length == 1 && a[0].equals("stay")) {
            var pool = Executors.newFixedThreadPool(8);
            var gate = new CyclicBarrier(8);
            for (int i = 0; i < 8; i++) pool.submit(() -> { gate.await(); return pool.submit(() -> "stamp").get(); });
            while (((ThreadPoolExecutor) pool).getQueue().size() < 8) Thread.sleep(5);
            System.out.println("stuck");
            Thread.sleep(10_000);                                   // ends by itself, whatever happens
            System.exit(0);
        }
        int stuck = 0, done = 0;
        for (int n = 1; n <= 8; n++) {
            if (morning(n, n, n, 0).equals("stuck: %d threads, %d busy, %d waiting".formatted(n, n, n))) stuck++;
            if (morning(n + 1, n + 1, n, 0).equals("done")) done++;
        }
        System.out.println("n tasks that wait, on n threads,     n = 1 to 8:  " + stuck + " of 8 stuck");
        System.out.println("n tasks that wait, on n + 1 threads, n = 1 to 8:  " + done + " of 8 done");
        System.out.println("8 tasks, core 8, queue 100, maximum 80:           " + morning(8, 80, 8, 0));
        for (int later : new int[] {92, 93})
            System.out.println("the same, and then " + later + " more customers:             " + morning(8, 80, 8, later));
    }
}
