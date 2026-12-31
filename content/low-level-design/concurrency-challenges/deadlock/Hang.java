// Eight threads move money between random accounts until all stand still. Started by hang.py: java Hang.java RUNS THREADS ACCOUNTS...
import java.lang.management.ManagementFactory;
import java.util.*;
import java.util.concurrent.atomic.AtomicLongArray;

class Hang {
    static final class Account { long balance = 100; }

    static void move(Account source, Account target, AtomicLongArray where, int slot) {
        synchronized (source) {
            where.lazySet(slot, 1);                                     // "I hold one and reach for the other"
            synchronized (target) { where.lazySet(slot, 0); source.balance--; target.balance++; }
        }
    }

    // returns {seconds until nothing moves, transfers done, threads in the circle, threads that stand still, share of time with one lock}
    static double[] once(int threads, int accounts, long seed) throws Exception {
        Account[] bank = new Account[accounts];
        for (int i = 0; i < accounts; i++) bank[i] = new Account();
        AtomicLongArray done = new AtomicLongArray(threads * 32);        // one counter per thread, 256 bytes apart
        Thread[] crew = new Thread[threads];
        for (int t = 0; t < threads; t++) {
            int me = t;
            crew[t] = new Thread(() -> {
                long x = seed * 1_000_003 + me * 7_919 + 1;
                for (long n = 1; ; n++) {
                    x ^= x << 13; x ^= x >>> 7; x ^= x << 17;
                    int a = (int) ((x >>> 33) % accounts), b = (int) ((x & 0x7fffffff) % (accounts - 1));
                    if (b >= a) b++;                                    // never from an account to itself
                    move(bank[a], bank[b], done, me * 32 + 1);
                    done.lazySet(me * 32, n);
                }
            });
            crew[t].setDaemon(true);
        }
        long start = System.nanoTime(), last = start, seen = -1, looks = 0, one = 0;
        for (Thread t : crew) t.start();
        while (true) {
            Thread.sleep(0, 200_000);
            long sum = 0, now = System.nanoTime();
            for (int t = 0; t < threads; t++) sum += done.get(t * 32);
            if (sum != seen) {
                seen = sum; last = now; looks += threads;
                for (int t = 0; t < threads; t++) one += done.get(t * 32 + 1);
                continue;
            }
            if (now - last < 5_000_000) continue;
            int still = 0, round = 0;
            for (Thread t : crew) if (t.getState() == Thread.State.BLOCKED) still++;
            if (still < threads) continue;
            long at = crew[0].threadId();                               // walk from thread to thread, then once around
            for (int i = 0; i < threads && at > 0; i++) at = holder(at);
            long from = at;
            while (at > 0) { at = holder(at); round++; if (at == from) break; }
            if (at < 1) continue;                                       // somebody moved after all
            return new double[]{(last - start) / 1e9, seen, round, still, (double) one / Math.max(1, looks)};
        }
    }

    static long holder(long thread) { return ManagementFactory.getThreadMXBean().getThreadInfo(thread).getLockOwnerId(); }

    public static void main(String[] args) throws Exception {
        int runs = Integer.parseInt(args[0]), threads = Integer.parseInt(args[1]);
        for (int i = 0; i < 5; i++) once(threads, 500, 77 + i);          // warm-up, not counted
        for (int k = 2; k < args.length; k++) {
            int accounts = Integer.parseInt(args[k]);
            for (int r = 0; r < runs; r++) {
                double[] v = once(threads, accounts, r + 1 + 100L * k);
                System.out.printf(Locale.ROOT, "%d %.6f %.0f %.0f %.0f %.4f%n", accounts, v[0], v[1], v[2], v[3], v[4]);
            }
        }
    }
}
