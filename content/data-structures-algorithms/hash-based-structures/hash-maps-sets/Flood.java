// Names with one hash, as in the attack of 2011, put into both kinds of map. java Flood.java
import java.util.*;

class Flood {
    static String name(int i) {                          // 16 pairs, each "Aa" or "BB": the same hash for every i
        StringBuilder s = new StringBuilder();
        for (int bit = 15; bit >= 0; bit--) s.append((i >> bit & 1) == 0 ? "Aa" : "BB");
        return s.toString();
    }
    static double run(Map<String, String> map, int n) {
        String[] names = new String[n];
        for (int i = 0; i < n; i++) names[i] = name(i);
        long t0 = System.nanoTime();
        for (String s : names) map.put(s, "");
        return (System.nanoTime() - t0) / 1e9;
    }
    public static void main(String[] a) {
        run(new Hashtable<>(), 5_000); run(new HashMap<>(), 5_000);          // warm up
        for (int n : new int[] { 14_706, 29_412, 58_823 }) {
            double chain = run(new Hashtable<>(), n), tree = run(new HashMap<>(), n);
            System.out.printf(Locale.ROOT, "%,7d names   Hashtable %6.2f s, %4.1f ns per comparison   HashMap %5.3f s%n",
                              n, chain, chain * 1e9 / (n * (n - 1.0) / 2), tree);
        }
    }
}
