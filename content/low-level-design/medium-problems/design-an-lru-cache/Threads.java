// Hits per second with 1 to 10 threads: one lock, 16 parts, and hits that are written down first. Each design is asked twice:
// with about 1 microsecond of other work between two hits, as in a real program, and with nothing but hits.
// Run: python3 start.py Threads.java   (Java 21 or later)
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;

public class Threads {
    static final int ENTRIES = 1000, ROUNDS = 7;
    static final long ROUND_NS = 30_000_000L;
    static final Long[] KEYS = new Long[ENTRIES];
    static final Long[][] BY_PART = new Long[16][];
    static final class Node { Long key; byte[] value; Node prev, next; }

    static final class Line {
        final Node head = new Node(), tail = new Node();
        Line() { head.next = tail; tail.prev = head; }
        void toFront(Node node) {
            node.prev.next = node.next; node.next.prev = node.prev;
            add(node);
        }
        void add(Node node) { node.prev = head; node.next = head.next; head.next.prev = node; head.next = node; }
        int length() { int n = 0; for (Node x = head.next; x != tail; x = x.next) { if (x.next.prev != x) throw new AssertionError("torn"); n++; } return n; }
    }

    interface Cache { byte[] get(Long key, int thread); void add(Long key); int length(); }

    static final class OneLock implements Cache {
        final Map<Long, Node> board = new HashMap<>();
        final Line line = new Line();
        final ReentrantLock lock = new ReentrantLock();
        public byte[] get(Long key, int thread) {
            lock.lock();
            try {
                Node node = board.get(key);
                if (node == null) return null;
                line.toFront(node);
                return node.value;
            } finally { lock.unlock(); }
        }
        public void add(Long key) { Node n = new Node(); n.key = key; n.value = new byte[8]; board.put(key, n); line.add(n); }
        public int length() { return line.length(); }
    }

    static final class Parts implements Cache {
        final OneLock[] parts = new OneLock[16];
        Parts() { for (int i = 0; i < 16; i++) parts[i] = new OneLock(); }
        OneLock part(Long key) { return parts[(int) (key * 0x9E3779B97F4A7C15L >>> 60)]; }
        public byte[] get(Long key, int thread) { return part(key).get(key, thread); }
        public void add(Long key) { part(key).add(key); }
        public int length() { int n = 0; for (OneLock p : parts) n += p.length(); return n; }
    }

    /** A hit is only noted in a buffer of its thread. When 16 notes are full, whoever gets the lock moves the entries. */
    static final class WrittenDown implements Cache {
        final Map<Long, Node> board = new ConcurrentHashMap<>();
        final Line line = new Line();
        final ReentrantLock lock = new ReentrantLock();
        final Node[][] notes = new Node[10][16 + 32];           // 32 unused places keep the threads' notes apart
        final long[][] counts = new long[10][32];               // [0] notes in the buffer, [1] moved, [2] thrown away
        public byte[] get(Long key, int thread) {
            Node node = board.get(key);
            if (node == null) return null;
            Node[] mine = notes[thread];
            long[] count = counts[thread];
            mine[(int) count[0]++] = node;
            if (count[0] == 16) {
                if (lock.tryLock()) {
                    try { for (int i = 0; i < 16; i++) line.toFront(mine[i]); count[1] += 16; } finally { lock.unlock(); }
                } else count[2] += 16;
                count[0] = 0;
            }
            return node.value;
        }
        public void add(Long key) { Node n = new Node(); n.key = key; n.value = new byte[8]; board.put(key, n); line.add(n); }
        public int length() { return line.length(); }
        double thrownAway() { long m = 0, t = 0; for (long[] c : counts) { m += c[1]; t += c[2]; } return 100.0 * t / Math.max(1, m + t); }
        void reset() { for (long[] c : counts) { c[1] = c[2] = 0; } }
    }

    /** Other work: 400 rounds of a random number generator, about a microsecond. */
    static long work(long x) { for (int i = 0; i < 400; i++) { x ^= x << 13; x ^= x >>> 7; x ^= x << 17; } return x; }

    /** cache null: only the work. ownPart: thread t asks only for keys of part t. */
    static double millionsPerSecond(Cache cache, int threads, boolean working, boolean ownPart) throws Exception {
        CyclicBarrier start = new CyclicBarrier(threads);
        LongAdder hits = new LongAdder(), time = new LongAdder();
        Thread[] all = new Thread[threads];
        for (int t = 0; t < threads; t++) {
            int me = t;
            Long[] keys = ownPart ? BY_PART[t] : KEYS;
            all[t] = new Thread(() -> {
                try {
                    start.await();
                    long x = 88172645463325252L + me * 7919L, begin = System.nanoTime(), now = begin, n = 0, sum = 0;
                    while (now - begin < ROUND_NS) {
                        for (int i = 0; i < 100; i++) {
                            x ^= x << 13; x ^= x >>> 7; x ^= x << 17;
                            if (working) sum += work(x) == 0 ? 1 : 0;
                            sum += cache == null ? 8 : cache.get(keys[(int) ((x >>> 1) % keys.length)], me).length;
                        }
                        n += 100;
                        now = System.nanoTime();
                    }
                    if (sum < n * 8) throw new AssertionError("a miss");
                    hits.add(n); time.add(now - begin);
                } catch (Exception e) { throw new RuntimeException(e); }
            });
            all[t].start();
        }
        for (Thread t : all) t.join();
        return hits.sum() * 1000.0 / (time.sum() / (double) threads);
    }

    static double median(double[] rounds) { double[] s = rounds.clone(); Arrays.sort(s); return s[s.length / 2]; }

    public static void main(String[] args) throws Exception {
        for (int i = 0; i < ENTRIES; i++) KEYS[i] = 1_000_000L + i;
        OneLock one = new OneLock(); Parts parts = new Parts(); WrittenDown notes = new WrittenDown();
        for (int p = 0; p < 16; p++) { int part = p; BY_PART[p] = Arrays.stream(KEYS).filter(k -> parts.part(k) == parts.parts[part]).toArray(Long[]::new); }
        for (Cache c : List.of(one, parts, notes)) for (Long key : KEYS) c.add(key);
        Cache[] rows = {null, one, parts, notes, one, parts, parts, notes};
        int[] threads = {1, 2, 4, 8, 10};
        double[][][] all = new double[rows.length][threads.length][ROUNDS];
        double[][][] thrown = new double[rows.length][threads.length][ROUNDS];
        for (int round = -2; round < ROUNDS; round++)
            for (int t = 0; t < threads.length; t++)
                for (int row = 0; row < rows.length; row++) {
                    if (rows[row] == notes) notes.reset();
                    double speed = millionsPerSecond(rows[row], threads[t], row < 4, row == 6);
                    if (round < 0) continue;
                    all[row][t][round] = speed;
                    if (rows[row] == notes) thrown[row][t][round] = notes.thrownAway();
                }
        for (Cache c : List.of(one, parts, notes)) if (c.length() != ENTRIES) throw new AssertionError("entries lost");
        System.out.println("Java " + Runtime.version().feature() + ", 1,000 entries, every read is a hit, millions of hits a second, median of 7 rounds");
        System.out.println("          about 1 us of other work between two hits          nothing but hits");
        System.out.println("threads   no cache  one lock  16 parts  written down (lost)  one lock  16 parts  own part each  written down (lost)");
        for (int t = 0; t < threads.length; t++)
            System.out.printf(Locale.ROOT, "%7d   %8.2f  %8.2f  %8.2f  %12.2f (%2.0f %%)  %8.1f  %8.1f  %13.1f  %12.1f (%2.0f %%)%n", threads[t],
                    median(all[0][t]), median(all[1][t]), median(all[2][t]), median(all[3][t]), median(thrown[3][t]), median(all[4][t]), median(all[5][t]), median(all[6][t]), median(all[7][t]), median(thrown[7][t]));
    }
}
