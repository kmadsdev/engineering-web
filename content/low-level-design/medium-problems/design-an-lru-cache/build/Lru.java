// The same cache in Java, by hand and with LinkedHashMap. Run: java Lru.java   (Java 17 or later)
import java.util.*;

public class Lru<K, V> {
    static final class Node<K, V> { K key; V value; Node<K, V> prev, next; }

    private final int places;
    private final Map<K, Node<K, V>> board = new HashMap<>();
    private final Node<K, V> head = new Node<>(), tail = new Node<>();

    Lru(int places) {
        if (places < 0) throw new IllegalArgumentException("a cache can't have fewer than 0 places");
        this.places = places;
        head.next = tail;
        tail.prev = head;
    }

    V get(K key) {                                  // null means a miss, so put refuses null as a value
        Node<K, V> node = board.get(key);
        if (node == null) return null;
        takeOut(node);
        putInFront(node);
        return node.value;
    }

    void put(K key, V value) {
        Objects.requireNonNull(value);
        Node<K, V> node = board.get(key);
        if (node != null) {
            takeOut(node);
        } else {
            node = new Node<>();
            node.key = key;
            board.put(key, node);
        }
        node.value = value;
        putInFront(node);
        if (board.size() > places) {
            Node<K, V> last = tail.prev;
            takeOut(last);
            board.remove(last.key);
        }
    }

    private void takeOut(Node<K, V> node) { node.prev.next = node.next; node.next.prev = node.prev; }

    private void putInFront(Node<K, V> node) {
        node.prev = head; node.next = head.next; head.next.prev = node; head.next = node;
    }

    List<K> keys() {
        List<K> keys = new ArrayList<>();
        for (Node<K, V> node = head.next; node != tail; node = node.next) keys.add(node.key);
        return keys;
    }

    static <K, V> Map<K, V> readyMade(int places) {
        return new LinkedHashMap<>(16, 0.75f, true) {           // true: ordered by the last access
            @Override protected boolean removeEldestEntry(Map.Entry<K, V> eldest) { return size() > places; }
        };
    }

    public static void main(String[] args) {
        Lru<Integer, String> mine = new Lru<>(4);
        Map<Integer, String> ready = readyMade(4);
        String[] tricks = {"cartwheel", "whistles", "handstand", "juggles"};
        int[] numbers = {1, 3, 7, 5};
        for (int i = 0; i < 4; i++) { mine.put(numbers[i], tricks[i]); ready.put(numbers[i], tricks[i]); }
        System.out.println("mine, front first          " + mine.keys() + "   LinkedHashMap, oldest first " + ready.keySet());
        System.out.println("call 3: " + mine.get(3) + "           " + mine.keys() + "                                " + withRead(ready));
        mine.put(8, "yodels"); ready.put(8, "yodels");
        System.out.println("8 joins                    " + mine.keys() + "                                " + ready.keySet());

        Random dice = new Random(118);
        Lru<Integer, Integer> a = new Lru<>(50);
        Map<Integer, Integer> b = readyMade(50);
        for (int call = 0; call < 100_000; call++) {
            int key = dice.nextInt(80);
            if (dice.nextBoolean()) { a.put(key, call); b.put(key, call); }
            else if (!Objects.equals(a.get(key), b.get(key))) throw new AssertionError("call " + call);
            List<Integer> order = new ArrayList<>(b.keySet());
            Collections.reverse(order);
            if (!order.equals(a.keys())) throw new AssertionError("order after call " + call);
        }
        System.out.println("100,000 random calls: the same answers and the same order after each one");
        try {
            for (Integer key : ready.keySet()) ready.get(key);      // each get moves an entry, under the feet of the loop
            throw new AssertionError("no error?");
        } catch (ConcurrentModificationException error) {
            System.out.println("a loop over the keys of LinkedHashMap that calls get: ConcurrentModificationException");
        }
    }

    private static Set<Integer> withRead(Map<Integer, String> ready) { ready.get(3); return ready.keySet(); }
}
