// The Java half of speed.py. Prints: kind, share of equal hashes, keys, best time in ms
import java.util.HashMap;

public class Speed {
    static class Plain {
        final int n, h;
        Plain(int n, int h) { this.n = n; this.h = h; }
        @Override public boolean equals(Object o) { return o instanceof Plain p && n == p.n; }
        @Override public int hashCode() { return h; }
    }
    static final class Ordered extends Plain implements Comparable<Ordered> {
        Ordered(int n, int h) { super(n, h); }
        @Override public int compareTo(Ordered o) { return Integer.compare(n, o.n); }
    }
    static volatile int sink;

    static double once(boolean ordered, int share, int count) {
        var keys = new Plain[count];
        for (int i = 0; i < count; i++) {
            int h = i % 100 < share ? 42 : (i + 1) * 0x9E3779B1;
            keys[i] = ordered ? new Ordered(i, h) : new Plain(i, h);
        }
        long start = System.nanoTime();
        var map = new HashMap<Plain, Integer>();
        for (var k : keys) map.put(k, k.n);
        long end = System.nanoTime();
        sink += map.size();
        return (end - start) / 1e6;
    }

    public static void main(String[] args) {
        int[] counts = {1000, 2000, 4000, 8000}, shares = {0, 50, 100};
        double[][][] best = new double[2][3][4];
        long stop = System.nanoTime() + 4_000_000_000L;
        for (int round = 0; round < 8 || System.nanoTime() < stop; round++)
            for (int k = 0; k < 2; k++) for (int s = 0; s < 3; s++) for (int c = 0; c < 4; c++) {
                double t = once(k == 1, shares[s], counts[c]);
                if (round == 0 || t < best[k][s][c]) best[k][s][c] = t;
            }
        for (int k = 0; k < 2; k++) for (int s = 0; s < 3; s++) for (int c = 0; c < 4; c++)
            System.out.printf("%s %d %d %.4f%n", k == 1 ? "ordered" : "plain", shares[s], counts[c], best[k][s][c]);
    }
}
