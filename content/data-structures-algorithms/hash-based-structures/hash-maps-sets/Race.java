// Two threads put 100,000 different keys each into one HashMap. java Race.java
import java.util.*;
import java.util.concurrent.*;

class Race {
    static String run(Map<Integer, Integer> map) throws Exception {
        CyclicBarrier start = new CyclicBarrier(2);
        String[] failed = {"", ""};
        Thread[] threads = new Thread[2];
        for (int t = 0; t < 2; t++) {
            int me = t;
            threads[t] = new Thread(() -> {
                try { start.await(); for (int i = 0; i < 100_000; i++) map.put(2 * i + me, i); }
                catch (Exception e) { failed[me] = " " + e.getClass().getSimpleName(); }
            });
            threads[t].start();
        }
        for (Thread t : threads) t.join(5_000);
        int found = 0;
        for (int k = 0; k < 200_000; k++) if (map.get(k) != null) found++;
        return "size() " + map.size() + ", really there " + found + failed[0] + failed[1];
    }
    public static void main(String[] a) throws Exception {
        for (int i = 0; i < 3; i++) System.out.println("HashMap            " + run(new HashMap<>()));
        System.out.println("ConcurrentHashMap  " + run(new ConcurrentHashMap<>()));
        System.exit(0);
    }
}
