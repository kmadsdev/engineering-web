// How many items go through per second? Started by speed.py.
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.concurrent.locks.*;

public class Speed {
    interface Q { void put(Integer x) throws InterruptedException; Integer take() throws InterruptedException; }

    /** The queue of this page: one lock, two conditions. */
    static final class Ring implements Q {
        final Object[] slots; int head, count; long sleeps, puts;
        final ReentrantLock lock = new ReentrantLock();
        final Condition place = lock.newCondition(), plate = lock.newCondition();
        Ring(int places) { slots = new Object[places]; }
        public void put(Integer x) throws InterruptedException {
            lock.lock();
            try {
                while (count == slots.length) { sleeps++; place.await(); }
                int tail = head + count; if (tail >= slots.length) tail -= slots.length;
                slots[tail] = x; count++; puts++; plate.signal();
            } finally { lock.unlock(); }
        }
        public Integer take() throws InterruptedException {
            lock.lock();
            try {
                while (count == 0) { sleeps++; plate.await(); }
                Integer x = (Integer) slots[head]; slots[head] = null;
                if (++head == slots.length) head = 0;
                count--; place.signal(); return x;
            } finally { lock.unlock(); }
        }
    }
    static Q library(BlockingQueue<Integer> q) {
        return new Q() { public void put(Integer x) throws InterruptedException { q.put(x); } public Integer take() throws InterruptedException { return q.take(); } };
    }
    /** Every guest empties up to 64 places for the price of one lock. */
    static Q batches(BlockingQueue<Integer> q) {
        return new Q() {
            final ThreadLocal<ArrayDeque<Integer>> tray = ThreadLocal.withInitial(ArrayDeque::new);
            public void put(Integer x) throws InterruptedException { q.put(x); }
            public Integer take() throws InterruptedException {
                var mine = tray.get();
                if (mine.isEmpty()) { mine.add(q.take()); q.drainTo(mine, 63); }
                Integer x = mine.poll();
                if (x == END) while (!mine.isEmpty()) q.put(mine.poll());   // the ends of the other guests: give them back
                return x;
            }
        };
    }
    static final Integer END = -1;

    static double round(Q q, int pairs, int millis) throws Exception {
        var stop = new AtomicBoolean(); var in = new LongAdder(); var out = new LongAdder();
        var cooks = new ArrayList<Thread>(); var guests = new ArrayList<Thread>();
        for (int i = 0; i < pairs; i++) {
            cooks.add(new Thread(() -> { long sum = 0; int n = 0; try { while (!stop.get()) { n = (n + 1) & 127; q.put(n); sum += n + 1000000L; } } catch (InterruptedException e) {} in.add(sum); }));
            guests.add(new Thread(() -> { long sum = 0; try { for (Integer x; (x = q.take()) != END;) sum += x + 1000000L; } catch (InterruptedException e) {} out.add(sum); }));
        }
        long begin = System.nanoTime();
        for (var t : guests) t.start(); for (var t : cooks) t.start();
        Thread.sleep(millis); stop.set(true);
        for (var t : cooks) t.join();
        double seconds = (System.nanoTime() - begin) / 1e9;
        for (var t : guests) q.put(END);
        for (var t : guests) t.join();
        if (in.sum() != out.sum()) throw new AssertionError("lost or doubled");
        return in.sum() / 1000000 / seconds / 1e6;
    }
    public static void main(String[] args) throws Exception {
        if (args.length > 0) { sleeps(); return; }
        int[] pairs = {1, 2, 4, 8};
        var designs = new LinkedHashMap<String, java.util.function.Supplier<Q>>();
        for (int places : new int[] {16, 1024}) {
            designs.put(String.format("%5d  one lock, ours", places), () -> new Ring(places));
            designs.put(String.format("%5d  one lock, ArrayBlockingQueue", places), () -> library(new ArrayBlockingQueue<>(places)));
            designs.put(String.format("%5d  two locks, LinkedBlockingQueue", places), () -> library(new LinkedBlockingQueue<>(places)));
        }
        designs.put(" 1024  one lock, guests take up to 64", () -> batches(new ArrayBlockingQueue<>(1024)));
        designs.put("    0  no places, SynchronousQueue", () -> library(new SynchronousQueue<>()));
        for (var d : designs.values()) round(d.get(), 2, 120);
        var all = new HashMap<String, List<List<Double>>>();
        for (var name : designs.keySet()) all.put(name, List.of(new ArrayList<>(), new ArrayList<>(), new ArrayList<>(), new ArrayList<>()));
        for (int r = 0; r < ROUNDS; r++) for (var d : designs.entrySet()) for (int i = 0; i < 4; i++)
            all.get(d.getKey()).get(i).add(round(d.getValue().get(), pairs[i], 28));
        System.out.println("million items per second, the best of " + ROUNDS + " short rounds (in brackets the middle one)");
        System.out.println("places                                       1 pair         2 pairs         4 pairs         8 pairs");
        for (var name : designs.keySet()) {
            var line = new StringBuilder(String.format("%-40s", name));
            for (var rounds : all.get(name)) { Collections.sort(rounds); line.append(String.format(Locale.ROOT, "  %5.2f (%5.2f)", rounds.get(ROUNDS - 1), rounds.get(ROUNDS / 2))); }
            System.out.println(line);
        }
    }
    /** The same queue with more and more places: how often does somebody fall asleep? */
    static void sleeps() throws Exception {
        int[] sizes = {1, 4, 16, 64, 256, 1024};
        var speed = new double[sizes.length][ROUNDS]; var slept = new double[sizes.length][ROUNDS];
        round(new Ring(64), 4, 300);
        for (int r = 0; r < ROUNDS; r++) for (int i = 0; i < sizes.length; i++) {
            var ring = new Ring(sizes[i]);
            speed[i][r] = round(ring, 4, 40);
            slept[i][r] = ring.sleeps * 1000.0 / ring.puts;
        }
        System.out.println("one lock, ours, 4 pairs, the middle one of " + ROUNDS + " rounds");
        System.out.println("places   million items per second   sleeps per 1,000 items");
        for (int i = 0; i < sizes.length; i++) {
            Arrays.sort(speed[i]); Arrays.sort(slept[i]);
            System.out.println(String.format(Locale.ROOT, "%6d   %24.2f   %22.1f", sizes[i], speed[i][ROUNDS / 2], slept[i][ROUNDS / 2]));
        }
    }
    static final int ROUNDS = 9;
}
