// Exercise 4: the function runs once per key, and no lock of the map is held meanwhile. Run it with: java Once.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.function.*;

class Once<K, V> {
    final ConcurrentHashMap<K, FutureTask<V>> map = new ConcurrentHashMap<>();

    V get(K key, Function<K, V> make) throws Exception {
        var mine = new FutureTask<V>(() -> make.apply(key));
        var there = map.putIfAbsent(key, mine);          // the ticket goes in, not the value
        if (there == null) { there = mine; mine.run(); }  // only the owner of the ticket works
        try { return there.get(); }
        catch (ExecutionException e) { map.remove(key, there); throw e; }   // a failure isn't kept
    }

    public static void main(String[] args) throws Exception {
        var once = new Once<Integer, String>();
        var runs = new AtomicInteger();
        var inside = new CountDownLatch(1); var leave = new CountDownLatch(1);
        var threads = new Thread[8];
        for (int t = 0; t < 8; t++) {
            threads[t] = new Thread(() -> {
                try {
                    once.get(3, k -> {
                        runs.incrementAndGet(); inside.countDown();
                        try { leave.await(); } catch (InterruptedException e) { }
                        return "jacket 3";
                    });
                } catch (Exception e) { throw new RuntimeException(e); }
            });
            threads[t].start();
        }
        inside.await();
        System.out.println("while 3 is being made, 19 of the same bin: " + once.get(19, k -> "jacket 19"));
        leave.countDown();
        for (Thread t : threads) t.join();
        System.out.println("8 threads asked for 3, the function ran " + runs + " time");
        try { once.get(5, k -> { throw new IllegalStateException("no thread left"); }); }
        catch (ExecutionException e) { System.out.println("5 fails: " + e.getCause().getMessage()); }
        System.out.println("5 again: " + once.get(5, k -> "jacket 5"));
    }
}
