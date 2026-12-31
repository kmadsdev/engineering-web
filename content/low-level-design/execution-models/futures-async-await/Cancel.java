// The rows for Java in cancel.py.
import java.util.concurrent.*;

class Cancel {
    static int work(CountDownLatch called, CountDownLatch goOn) {
        int steps = 0;
        try {
            while (steps < 10) {
                Thread.sleep(5);
                steps++;
                if (steps == 3) { called.countDown(); goOn.await(); }   // the call comes exactly here
            }
        } catch (InterruptedException stop) { }
        return steps;
    }

    public static void main(String[] args) throws Exception {
        for (boolean completable : new boolean[] {false, true}) {
            var called = new CountDownLatch(1);
            var goOn = new CountDownLatch(1);
            var finished = new CompletableFuture<Integer>();
            Runnable job = () -> finished.complete(work(called, goOn));
            try (var pool = Executors.newSingleThreadExecutor()) {
                Future<?> ticket = completable ? CompletableFuture.runAsync(job, pool) : pool.submit(job);
                called.await();
                ticket.cancel(true);
                goOn.countDown();
                System.out.println((completable ? "CompletableFuture.cancel(true)" : "ExecutorService, Future.cancel(true)") + "|" + finished.get());
            }
        }
    }
}
