// Step 3: the map grows while everybody works. Run it with: java SignMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class SignMap<K, V> {
    static final int MOVED = -1;                             // no real hash is negative

    static class Node<K, V> {
        final int hash; final K key;
        volatile V val; volatile Node<K, V> next;
        Node(int hash, K key, V val, Node<K, V> next) {
            this.hash = hash; this.key = key; this.val = val; this.next = next;
        }
    }

    static final class Sign<K, V> extends Node<K, V> {       // "moved", with an arrow to the new row
        final AtomicReferenceArray<Node<K, V>> to;
        Sign(AtomicReferenceArray<Node<K, V>> to) { super(MOVED, null, null, null); this.to = to; }
    }

    static final class Move<K, V> {                          // one move from a row to a row twice as long
        final AtomicReferenceArray<Node<K, V>> from, to;
        final Sign<K, V> sign;
        final AtomicInteger next, left;                      // bins nobody has taken yet, bins without a sign
        Move(AtomicReferenceArray<Node<K, V>> from) {
            this.from = from;
            to = new AtomicReferenceArray<>(from.length() * 2);
            sign = new Sign<>(to);
            next = new AtomicInteger(from.length());
            left = new AtomicInteger(from.length());
        }
    }

    volatile AtomicReferenceArray<Node<K, V>> bins;
    volatile Move<K, V> move;                                // null: nobody is moving
    final AtomicBoolean growing = new AtomicBoolean();
    final LongAdder count = new LongAdder();
    final int stride, most;                                  // bins per range, ranges that one call carries

    SignMap(int size, int stride, int most) {
        if (Integer.bitCount(size) != 1 || size < 1 || stride < 1 || most < 1)
            throw new IllegalArgumentException("size is a power of two, stride and most are at least 1");
        bins = new AtomicReferenceArray<>(size); this.stride = stride; this.most = most;
    }

    V get(K key) {
        int h = StripedMap.spread(key);
        var tab = bins;
        while (true) {
            var e = tab.get(h & (tab.length() - 1));
            if (e instanceof Sign<K, V> s) { tab = s.to; continue; }      // follow the arrow
            for (; e != null; e = e.next)
                if (e.hash == h && e.key.equals(key)) return e.val;
            return null;
        }
    }

    V put(K key, V val, boolean onlyIfAbsent) {
        if (val == null) throw new NullPointerException("null would look like 'not there'");
        int h = StripedMap.spread(key);
        var tab = bins;
        while (true) {
            int i = h & (tab.length() - 1);
            var first = tab.get(i);
            if (first == null) {
                if (tab.compareAndSet(i, null, new Node<>(h, key, val, null))) break;
                continue;
            }
            if (first instanceof Sign<K, V> s) {             // new: help first, then go to the new row
                var m = move;
                if (m != null) carry(m);
                tab = s.to;
                continue;
            }
            synchronized (first) {
                if (tab.get(i) != first) continue;           // now it can also be a sign
                Node<K, V> e = first;
                while (!(e.hash == h && e.key.equals(key)) && e.next != null) e = e.next;
                if (e.hash == h && e.key.equals(key)) {
                    V old = e.val;
                    if (!onlyIfAbsent) e.val = val;
                    return old;
                }
                e.next = new Node<>(h, key, val, null);
                break;
            }
        }
        count.increment();
        var m = move;
        if (m != null) carry(m); else grow(false);
        return null;
    }

    void grow(boolean always) {
        while (always || count.sum() >= bins.length() * 3L / 4) {         // 0.75 entries per bin
            if (!growing.compareAndSet(false, true)) return;              // one starts, the others help
            if (!always && count.sum() < bins.length() * 3L / 4) {        // look again: perhaps it's done
                growing.set(false);
                return;
            }
            var m = new Move<K, V>(bins);
            move = m;
            carry(m);
            if (always || most != Integer.MAX_VALUE) return;
        }
    }

    void carry(Move<K, V> m) {
        for (int r = 0; r < most && m.next.get() > 0; r++) {
            int end = m.next.getAndAdd(-stride);             // take a range, from the right
            if (end <= 0) return;                            // all are taken
            int start = Math.max(end - stride, 0);
            for (int i = end - 1; i >= start; i--) moveBin(m, i);
            if (m.left.addAndGet(start - end) == 0) {        // the last one switches the rows
                bins = m.to; move = null; growing.set(false);
            }
        }
    }

    void moveBin(Move<K, V> m, int i) {
        int n = m.from.length();
        while (true) {
            var first = m.from.get(i);
            if (first == null) {
                if (m.from.compareAndSet(i, null, m.sign)) return;        // an empty hook gets a sign too
                continue;
            }
            synchronized (first) {
                if (m.from.get(i) != first) continue;
                Node<K, V> low = null, high = null;
                for (var e = first; e != null; e = e.next)                // copies: readers keep the old list
                    if ((e.hash & n) == 0) low = new Node<>(e.hash, e.key, e.val, low);
                    else high = new Node<>(e.hash, e.key, e.val, high);
                m.to.set(i, low);
                m.to.set(i + n, high);
                m.from.set(i, m.sign);                       // the sign comes last
                return;
            }
        }
    }

    public static void main(String[] args) throws Exception {
        int writers = 4, each = 50_000;
        var map = new SignMap<Integer, Integer>(8, 16, Integer.MAX_VALUE);
        var done = new AtomicIntegerArray(writers);          // how many keys each writer has finished
        var missing = new AtomicInteger();
        var threads = new Thread[writers + 2];
        for (int w = 0; w < writers; w++) {
            int me = w;
            threads[w] = new Thread(() -> {
                for (int n = 0; n < each; n++) { map.put(n * writers + me, n, false); done.set(me, n + 1); }
            });
        }
        for (int r = 0; r < 2; r++) threads[writers + r] = new Thread(() -> {
            var dice = ThreadLocalRandom.current();
            while (true) {
                int w = dice.nextInt(writers), ready = done.get(w);
                if (ready == 0) continue;
                int n = dice.nextInt(ready);                 // this key has been there for a while
                if (!Integer.valueOf(n).equals(map.get(n * writers + w))) missing.incrementAndGet();
                if (ready == each) return;
            }
        });
        for (Thread t : threads) t.start();
        for (Thread t : threads) t.join();
        int found = 0;
        for (int k = 0; k < writers * each; k++) if (map.get(k) != null) found++;
        System.out.printf("%,d keys put in by %d threads, %,d found, size %,d%n", writers * each, writers, found, map.count.sum());
        System.out.printf("the row grew from 8 to %,d bins while two readers looked: %d misses%n", map.bins.length(), missing.get());
    }
}
