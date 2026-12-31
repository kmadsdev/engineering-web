// Exercise 2: taking a jacket away. Run it with: java RemoveMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class RemoveMap<K, V> extends SignMap<K, V> {
    RemoveMap(int size, int stride, int most) { super(size, stride, most); }

    V remove(K key) {
        int h = StripedMap.spread(key);
        var tab = bins;
        while (true) {
            int i = h & (tab.length() - 1);
            var first = tab.get(i);
            if (first == null) return null;
            if (first instanceof Sign<K, V> s) {
                var m = move;
                if (m != null) carry(m);
                tab = s.to;
                continue;
            }
            synchronized (first) {
                if (tab.get(i) != first) continue;
                Node<K, V> before = null, e = first;
                while (e != null && !(e.hash == h && e.key.equals(key))) { before = e; e = e.next; }
                if (e == null) return null;
                if (before == null) tab.set(i, e.next); else before.next = e.next;
                count.decrement();                          // e keeps its next: a reader standing on it can go on
                return e.val;
            }
        }
    }

    static class Slow {                                         // stops a reader who stands on this entry
        final CountDownLatch here = new CountDownLatch(1), goOn = new CountDownLatch(1);
        volatile boolean stops;
        public int hashCode() { return 3; }
        public boolean equals(Object other) {
            if (other == this || !stops) return other == this;
            here.countDown();
            try { goOn.await(2, TimeUnit.SECONDS); } catch (InterruptedException e) { }
            return false;
        }
    }

    static String standing() throws Exception {
        var map = new RemoveMap<Object, String>(8, 1, 1);
        var first = new Slow();
        map.put(first, "jacket 3", false); map.put(3, "the next jacket", false);      // the same hash, one behind the other
        first.stops = true;
        var heard = new FutureTask<String>(() -> map.get(3));
        new Thread(heard).start();
        first.here.await();                                     // the reader stands on the first entry now
        map.remove(first);
        first.goOn.countDown();
        return heard.get();
    }

    public static void main(String[] args) throws Exception {
        var map = new RemoveMap<Integer, Integer>(2, 1, Integer.MAX_VALUE);
        var in = new LongAdder(); var out = new LongAdder();
        var threads = new Thread[4];
        for (int t = 0; t < threads.length; t++) {
            threads[t] = new Thread(() -> {
                var dice = ThreadLocalRandom.current();
                for (int n = 0; n < 200_000; n++) {
                    int key = dice.nextInt(500);
                    if (dice.nextBoolean()) { if (map.put(key, n, true) == null) in.increment(); }
                    else if (map.remove(key) != null) out.increment();
                }
            });
            threads[t].start();
        }
        for (Thread t : threads) t.join();
        int there = 0;
        for (int k = 0; k < 500; k++) if (map.get(k) != null) there++;
        System.out.println("hung up - taken away = jackets there: " + (in.sum() - out.sum() == there));
        System.out.println("size() says the same: " + (map.count.sum() == there));
        System.out.println("a reader stands on an entry that's taken away, and goes on to: " + standing());
    }
}
