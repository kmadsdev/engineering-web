// Step 2: the first node of a bin is its lock, and nobody locks to read. Run it with: java HookMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class HookMap<K, V> {
    static class Node<K, V> {
        final int hash; final K key;
        volatile V val; volatile Node<K, V> next;          // new: a reader sees each write at once
        Node(int hash, K key, V val, Node<K, V> next) {
            this.hash = hash; this.key = key; this.val = val; this.next = next;
        }
    }

    final AtomicReferenceArray<Node<K, V>> bins;

    HookMap(int size) {
        if (Integer.bitCount(size) != 1 || size < 1) throw new IllegalArgumentException("size is a power of two");
        bins = new AtomicReferenceArray<>(size);
    }

    V get(K key) {                                          // no lock at all
        int h = StripedMap.spread(key);
        for (var e = bins.get(h & (bins.length() - 1)); e != null; e = e.next)
            if (e.hash == h && e.key.equals(key)) return e.val;
        return null;
    }

    V put(K key, V val, boolean onlyIfAbsent) {
        if (val == null) throw new NullPointerException("null would look like 'not there'");
        int h = StripedMap.spread(key), i = h & (bins.length() - 1);
        while (true) {
            var first = bins.get(i);
            if (first == null) {                            // empty hook: one compare-and-swap, no lock
                if (bins.compareAndSet(i, null, new Node<>(h, key, val, null))) return null;
                continue;                                   // somebody was faster: look again
            }
            synchronized (first) {                          // the first node is the lock
                if (bins.get(i) != first) continue;         // still the first? otherwise it's the wrong lock
                for (var e = first; ; e = e.next) {
                    if (e.hash == h && e.key.equals(key)) {
                        V old = e.val;
                        if (!onlyIfAbsent) e.val = val;
                        return old;
                    }
                    if (e.next == null) { e.next = new Node<>(h, key, val, null); return null; }
                }
            }
        }
    }

    public static void main(String[] args) throws Exception {
        var map = new HookMap<Integer, String>(8);
        for (int n = 0; n < 16; n++) map.put(n, "jacket " + n, false);
        var nilo = new Thread(() -> map.put(19, "jacket 19", false));
        synchronized (map.bins.get(3)) {                    // somebody works at hook 3 and doesn't let go
            System.out.println("hook 3 is locked, looking for 11: " + map.get(11));
            System.out.println("hook 3 is locked, hanging 20 on hook 4: " + map.put(20, "jacket 20", false));
            nilo.start();
            while (nilo.getState() != Thread.State.BLOCKED) Thread.onSpinWait();
            System.out.println("hook 3 is locked, hanging 19 on hook 3: " + nilo.getState());
        }
        nilo.join();
        System.out.println("hook 3 is free again, looking for 19: " + map.get(19));
    }
}
