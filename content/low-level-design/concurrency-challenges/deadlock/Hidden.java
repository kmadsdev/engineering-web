// Deadlocks in which nobody sees two locks. Started by hidden.py with one word: classes | upgrade | pool | virtual | crossed
import java.lang.management.ManagementFactory;
import java.util.concurrent.*;
import java.util.concurrent.locks.*;

class Hidden {
    static final CountDownLatch both = new CountDownLatch(2);
    static void meet() {
        both.countDown();
        try { both.await(); } catch (InterruptedException e) { throw new IllegalStateException(e); }
    }

    static class Euro   { static { meet(); } static final Object rate = Dollar.half(); static Object half() { return "euro"; } }
    static class Dollar { static { meet(); } static final Object rate = Euro.half();   static Object half() { return "dollar"; } }

    static void classes() { go(() -> Euro.half(), () -> Dollar.half()); }

    static final ReentrantReadWriteLock prices = new ReentrantReadWriteLock();
    static void upgrade() {
        Runnable reader = () -> {
            prices.readLock().lock();
            meet();
            prices.writeLock().lock();         // waits until no reader is left, and is one
        };
        go(reader, reader);
    }

    static void pool() {
        ExecutorService two = Executors.newFixedThreadPool(2, job -> { Thread t = new Thread(job); t.setDaemon(true); crew.add(t); return t; });
        Callable<String> transfer = () -> { meet(); return two.submit(() -> "limit is fine").get(); };
        two.submit(transfer);
        two.submit(transfer);
    }

    static final Object a17 = new Object(), a42 = new Object();
    static void take(Object first, Object second) { synchronized (first) { meet(); synchronized (second) { } } }
    static void crossed() { go(() -> take(a17, a42), () -> take(a42, a17)); }
    static void virtual() { for (var pair : new Object[][]{{a17, a42}, {a42, a17}}) crew.add(Thread.ofVirtual().start(() -> take(pair[0], pair[1]))); }

    static final java.util.List<Thread> crew = new CopyOnWriteArrayList<>();
    static void go(Runnable... jobs) { for (Runnable job : jobs) { Thread t = new Thread(job); t.setDaemon(true); crew.add(t); t.start(); } }

    public static void main(String[] args) throws Exception {
        switch (args[0]) { case "classes" -> classes(); case "upgrade" -> upgrade(); case "pool" -> pool(); case "virtual" -> virtual(); case "crossed" -> crossed(); default -> System.exit(2); }
        long end = System.nanoTime() + 2_000_000_000L;
        for (int i = 0; i < 2; i++) { while (crew.size() < 2) Thread.sleep(1); crew.get(i).join(Math.max(1, (end - System.nanoTime()) / 1_000_000)); }
        long alive = crew.stream().filter(Thread::isAlive).count();
        long[] found = ManagementFactory.getThreadMXBean().findDeadlockedThreads();
        System.out.println(alive + " " + (found == null ? 0 : found.length) + " " + crew.get(0).getState());
        System.exit(0);
    }
}
