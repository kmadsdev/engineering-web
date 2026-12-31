// Bytes per edge of three Java layouts. 100,000 vertices, 1,600,000 edges. Run: java -Xmx2g -XX:+UseSerialGC Mem.java
import java.util.*;
import java.util.function.Supplier;

public class Mem {
    static final int N = 100_000, M = 1_600_000;
    static int[] src = new int[M], dst = new int[M];

    static Object map() {
        Map<Integer, List<Integer>> g = new HashMap<>();
        for (int e = 0; e < M; e++) g.computeIfAbsent(src[e], u -> new ArrayList<>()).add(dst[e]);
        return g;
    }
    static Object rows() {
        int[] degree = new int[N];
        for (int u : src) degree[u]++;
        int[][] g = new int[N][];
        for (int u = 0; u < N; u++) g[u] = new int[degree[u]];
        for (int e = 0; e < M; e++) g[src[e]][--degree[src[e]]] = dst[e];
        return g;
    }
    static Object strip() {
        int[] offsets = new int[N + 1], targets = new int[M];
        for (int u : src) offsets[u + 1]++;
        for (int u = 0; u < N; u++) offsets[u + 1] += offsets[u];
        int[] free = offsets.clone();
        for (int e = 0; e < M; e++) targets[free[src[e]]++] = dst[e];
        return new int[][] {offsets, targets};
    }
    static long used() {
        for (int i = 0; i < 3; i++) System.gc();
        return Runtime.getRuntime().totalMemory() - Runtime.getRuntime().freeMemory();
    }
    static void measure(String name, Supplier<Object> make) {
        make.get();
        long before = used();
        Object graph = make.get();
        double bytes = (double) (used() - before) / M;
        System.out.printf(Locale.ROOT, bytes < 10 ? "%-32s%6.1f bytes per edge%n" : "%-32s%4.0f   bytes per edge%n", name, bytes);
        if (graph.hashCode() == 42) System.out.println();
    }
    public static void main(String[] args) {
        Random draw = new Random(1);
        for (int e = 0; e < M; e++) { src[e] = draw.nextInt(N); dst[e] = draw.nextInt(N); }
        measure("HashMap<Integer, List<Integer>>", Mem::map);
        measure("int[][]", Mem::rows);
        measure("two int[]", Mem::strip);
    }
}
