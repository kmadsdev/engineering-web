// Two locks, and wait() gives back only one. Who holds what, and does Java call it a deadlock?
import java.lang.management.*;
import java.util.*;

public class Lockout {
    static final Object service = new Object(), nest = new Object();
    static final Deque<String> eggs = new ArrayDeque<>();

    static void minh() {
        synchronized (service) {                      // the yard gate
            synchronized (nest) {                     // the door of the hen house
                while (eggs.isEmpty())
                    try { nest.wait(); } catch (InterruptedException e) { return; }
                eggs.pop();
            }
        }
    }
    static void grandpa() {
        synchronized (service) {
            synchronized (nest) { eggs.push("egg"); nest.notify(); }
        }
    }
    static Thread start(String name, Runnable work, Thread.State until) throws Exception {
        Thread t = new Thread(work, name);
        t.setDaemon(true);
        t.start();
        while (t.getState() != until) Thread.sleep(1);
        return t;
    }
    public static void main(String[] args) throws Exception {
        Thread minh = start("Minh", Lockout::minh, Thread.State.WAITING);
        Thread grandpa = start("Grandpa", Lockout::grandpa, Thread.State.BLOCKED);
        Thread.sleep(1000);
        ThreadMXBean threads = ManagementFactory.getThreadMXBean();
        for (Thread t : List.of(minh, grandpa)) {
            ThreadInfo info = threads.getThreadInfo(new long[] {t.threadId()}, true, false)[0];
            System.out.print(t.getName() + ": " + t.getState());
            System.out.print(info.getLockInfo().getIdentityHashCode() == System.identityHashCode(nest) ? ", waits for a call at the nest" : ", wants the gate");
            for (MonitorInfo held : info.getLockedMonitors())
                System.out.print(held.getIdentityHashCode() == System.identityHashCode(service) ? ", holds the gate" : ", holds the nest");
            System.out.println();
        }
        long[] circle = threads.findDeadlockedThreads();
        System.out.println("deadlocks that Java finds: " + (circle == null ? "none" : circle.length));
    }
}
