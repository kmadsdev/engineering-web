// Step 1: a map with one lock, or with several. Run it with: java StripedMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.function.*;

class StripedMap<K, V> {
    static class Node<K, V> {
        final int hash; final K key; V val; Node<K, V> next;
        Node(int hash, K key, V val, Node<K, V> next) {
            this.hash = hash; this.key = key; this.val = val; this.next = next;
        }
    }

    final Node<K, V>[] bins;          // the hooks
    final Object[] locks;             // one or more, each guards every bin that ends in its number

    @SuppressWarnings("unchecked")
    StripedMap(int size, int lockCount) {
        if (Integer.bitCount(size) != 1 || Integer.bitCount(lockCount) != 1 || lockCount > size || lockCount < 1)
            throw new IllegalArgumentException("size and locks are powers of two, and locks <= size");
        bins = (Node<K, V>[]) new Node[size];
        locks = new Object[lockCount];
        for (int i = 0; i < lockCount; i++) locks[i] = new Object();
    }

    static int spread(Object key) {
        int h = key.hashCode();
        return (h ^ (h >>> 16)) & 0x7fffffff;      // never negative
    }

    private Node<K, V> find(int h, K key) {        // the caller holds the lock
        Node<K, V> e = bins[h & (bins.length - 1)];
        while (e != null && !(e.hash == h && e.key.equals(key))) e = e.next;
        return e;
    }

    V get(K key) {
        int h = spread(key);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            return e == null ? null : e.val;
        }
    }

    V put(K key, V val) {
        int h = spread(key), i = h & (bins.length - 1);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            if (e == null) { bins[i] = new Node<>(h, key, val, bins[i]); return null; }
            V old = e.val; e.val = val; return old;
        }
    }

    V computeIfAbsent(K key, Function<K, V> make) {
        int h = spread(key), i = h & (bins.length - 1);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            if (e != null) return e.val;
            V val = make.apply(key);               // runs while the lock is held
            if (val != null) bins[i] = new Node<>(h, key, val, bins[i]);
            return val;
        }
    }

    public static void main(String[] args) throws Exception {
        for (int lockCount : new int[] {1, 2, 4, 8}) {
            var map = new StripedMap<Integer, String>(8, lockCount);
            var inside = new AtomicInteger(); var most = new AtomicInteger();
            var children = new Thread[16];
            for (int n = 0; n < 16; n++) {
                int number = n;
                children[n] = new Thread(() -> map.computeIfAbsent(number, k -> {
                    most.accumulateAndGet(inside.incrementAndGet(), Math::max);
                    try { Thread.sleep(50); } catch (InterruptedException e) { }
                    inside.decrementAndGet();
                    return "jacket " + k;
                }));
            }
            for (Thread t : children) t.start();
            for (Thread t : children) t.join();
            int hung = 0;
            for (int n = 0; n < 16; n++) if (("jacket " + n).equals(map.get(n))) hung++;
            System.out.printf("%d lock%s: %d jackets hang, at most %d children inside at the same time%n",
                    lockCount, lockCount == 1 ? " " : "s", hung, most.get());
        }
    }
}
