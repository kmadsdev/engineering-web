/* LockBench.java: claim + release on 500 spots, 450 of them taken.
 * Run:  java LockBench.java */
import java.util.*;
import java.util.concurrent.atomic.*;

public class LockBench {
    interface Spots { int claim(int home); void release(int spot); }

    static long[] words(int from, int to) {                      // every tenth spot is free (bit 1)
        long[] w = new long[8];
        for (int i = from; i < to; i++) if (i % 10 == 9) w[i / 64] |= 1L << i;
        return w;
    }
    static class OneLock implements Spots {
        final long[] w; OneLock(int from, int to) { w = words(from, to); }
        public synchronized int claim(int home) {
            for (int i = 0; i < 8; i++) if (w[i] != 0) { int b = Long.numberOfTrailingZeros(w[i]); w[i] &= w[i] - 1; return i * 64 + b; }
            return -1;
        }
        public synchronized void release(int s) { w[s / 64] |= 1L << s; }
    }
    static class PerLevel implements Spots {                     // spots 0-169, 170-339, 340-499
        final boolean spread; PerLevel(boolean spread) { this.spread = spread; }     // false: everybody begins on level 1
        final OneLock[] level = {new OneLock(0, 170), new OneLock(170, 340), new OneLock(340, 500)};
        public int claim(int home) {
            for (int i = 0; i < 3; i++) { int s = level[((spread ? home : 0) + i) % 3].claim(0); if (s >= 0) return s; }
            return -1;
        }
        public void release(int s) { level[s < 170 ? 0 : s < 340 ? 1 : 2].release(s); }
    }
    static class Bitmap implements Spots {                       // no lock: compare-and-set on one word
        final AtomicLongArray w; final boolean spread; final int step;   // step 16: every word on its own 128-byte line
        Bitmap(boolean spread, int step) {
            this.spread = spread; this.step = step; w = new AtomicLongArray(16 + 8 * step);
            long[] all = words(0, 500); for (int i = 0; i < 8; i++) w.set(16 + i * step, all[i]);
        }
        public int claim(int home) {
            for (int k = 0; k < 8; k++) {
                int i = spread ? (home + k) % 8 : k, at = 16 + i * step;
                for (long old = w.get(at); old != 0; old = w.get(at))
                    if (w.compareAndSet(at, old, old & (old - 1))) return i * 64 + Long.numberOfTrailingZeros(old);
            }
            return -1;
        }
        public void release(int s) { w.getAndUpdate(16 + s / 64 * step, x -> x | 1L << s); }
    }
    static double run(Spots g, int threads, long nanos) throws Exception {
        var stop = new AtomicBoolean(); var total = new LongAdder(); var ts = new ArrayList<Thread>();
        long t0 = System.nanoTime();
        for (int t = 0; t < threads; t++) { int home = t; ts.add(Thread.ofPlatform().start(() -> {
            long n = 0; while (!stop.get()) { int s = g.claim(home); if (s >= 0) { g.release(s); n++; } } total.add(n); })); }
        Thread.sleep(nanos / 1_000_000); stop.set(true); for (Thread t : ts) t.join();
        return total.sum() / ((System.nanoTime() - t0) / 1e3);   // million pairs per second
    }
    public static void main(String[] a) throws Exception {
        Map<String, java.util.function.Supplier<Spots>> all = new LinkedHashMap<>();
        all.put("one lock", () -> new OneLock(0, 500)); all.put("lock per level, nearest", () -> new PerLevel(false));
        all.put("lock per level, spread", () -> new PerLevel(true));
        all.put("bits, nearest spot", () -> new Bitmap(false, 1)); all.put("bits, spread", () -> new Bitmap(true, 16));
        int[] gates = {1, 2, 4, 8}; int rounds = 7; double[][][] r = new double[all.size()][4][rounds];
        for (var spots : all.values()) for (int n : gates) run(spots.get(), n, 60_000_000L);        // warm-up
        for (int k = 0; k < rounds; k++) for (int g = 0; g < 4; g++) { int row = 0;                 // the rows take turns
            for (var spots : all.values()) r[row++][g][k] = run(spots.get(), gates[g], 75_000_000L); }
        System.out.println("million claims with release per second, median of 7 rounds   (" + System.getProperty("os.arch") + ", Java " + Runtime.version().feature() + ")");
        System.out.printf("%-25s%9d%9d%9d%9d     8 gates, all rounds%n", "gates at once", 1, 2, 4, 8);
        int row = 0;
        for (String name : all.keySet()) {
            System.out.printf("%-25s", name);
            for (double[] cell : r[row]) { Arrays.sort(cell); System.out.printf("%9.1f", cell[rounds / 2]); }
            System.out.printf("     %.1f to %.1f%n", r[row][3][0], r[row++][3][rounds - 1]);
        }
    }
}
