// Records what three threads ask and hear while a fourth moves the table. Each line is one run. Needs RemoveMap.java.
// Run it through: python3 history.py good | blind | gap
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class History {
    // Planted mistake 1: this reader takes a sign for an empty hook.
    static class BlindMap extends RemoveMap<Integer, Integer> {
        BlindMap(int size, int stride, int most) { super(size, stride, most); }
        @Override Integer get(Integer key) {
            int h = StripedMap.spread(key);
            var tab = bins;
            for (var e = tab.get(h & (tab.length() - 1)); e != null; e = e.next)
                if (e.hash == h && e.key.equals(key)) return e.val;
            return null;
        }
    }

    // Planted mistake 2: asking and hanging up are two calls.
    static class GapMap extends RemoveMap<Integer, Integer> {
        GapMap(int size, int stride, int most) { super(size, stride, most); }
        @Override Integer put(Integer key, Integer val, boolean onlyIfAbsent) {
            if (!onlyIfAbsent) return super.put(key, val, false);
            Integer old = get(key);
            if (old != null) return old;
            super.put(key, val, false);
            return null;
        }
    }

    static RemoveMap<Integer, Integer> make(String kind) {
        return switch (kind) {
            case "good" -> new RemoveMap<>(2, 1, Integer.MAX_VALUE);
            case "blind" -> new BlindMap(2, 1, Integer.MAX_VALUE);
            case "gap" -> new GapMap(2, 1, Integer.MAX_VALUE);
            default -> throw new IllegalArgumentException("good, blind or gap");
        };
    }

    public static void main(String[] args) throws Exception {
        int runs = 1000, workers = 3;
        for (int run = 0; run < runs; run++) {
            var map = make(args[0]);
            var clock = new AtomicInteger();                 // a counter instead of a clock: no two equal times
            var ready = new CountDownLatch(workers + 1);
            var log = new ConcurrentLinkedQueue<String>();
            var threads = new Thread[workers + 1];
            for (int w = 0; w < workers; w++) {
                int me = w;
                var dice = new Random(run * 31L + w);
                threads[w] = new Thread(() -> {
                    ready.countDown();
                    while (ready.getCount() > 0) Thread.onSpinWait();
                    int calls = 1 + dice.nextInt(4);
                    for (int c = 0; c < calls; c++) {
                        int key = dice.nextBoolean() ? 1 : 3, val = me * 10 + c + 1, kind = dice.nextInt(4);
                        int from = clock.incrementAndGet();
                        Integer heard = switch (kind) {
                            case 0 -> map.get(key);
                            case 1 -> map.put(key, val, false);
                            case 2 -> map.put(key, val, true);
                            default -> map.remove(key);
                        };
                        int to = clock.incrementAndGet();
                        log.add(new String[] {"get", "put", "absent", "remove"}[kind] + " " + key + " " + val + " " + heard + " " + from + " " + to);
                    }
                });
            }
            threads[workers] = new Thread(() -> {
                ready.countDown();
                while (ready.getCount() > 0) Thread.onSpinWait();
                for (int g = 0; g < 6; g++) map.grow(true);
            });
            for (Thread t : threads) t.start();
            for (Thread t : threads) t.join();
            System.out.println(String.join(";", log));
        }
    }
}
