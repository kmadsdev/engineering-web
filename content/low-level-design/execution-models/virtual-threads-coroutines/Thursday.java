// Four readers are chained to the four desks and want the key. Emeka has it, and needs a desk.
// Started by thursday.py
import com.sun.management.HotSpotDiagnosticMXBean;
import java.lang.foreign.*;
import java.lang.invoke.*;
import java.lang.management.ManagementFactory;
import java.nio.file.*;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;
import java.util.concurrent.locks.*;

public class Thursday {
    static final int DESKS = 4;
    static final ReentrantLock key = new ReentrantLock();
    static final CountDownLatch bookIsHere = new CountDownLatch(1);

    static int wantTheKey(MemorySegment a, MemorySegment b) {       // called by C, so its thread is chained
        key.lock();
        try { return 0; } finally { key.unlock(); }
    }

    public static void main(String[] args) throws Throwable {
        boolean chained = !args[0].equals("free");
        Linker c = Linker.nativeLinker();
        MethodHandle qsort = c.downcallHandle(c.defaultLookup().find("qsort").get(),
                FunctionDescriptor.ofVoid(ValueLayout.ADDRESS, ValueLayout.JAVA_LONG, ValueLayout.JAVA_LONG, ValueLayout.ADDRESS));
        MemorySegment compare = c.upcallStub(MethodHandles.lookup().findStatic(Thursday.class, "wantTheKey",
                MethodType.methodType(int.class, MemorySegment.class, MemorySegment.class)),
                FunctionDescriptor.of(ValueLayout.JAVA_INT, ValueLayout.ADDRESS, ValueLayout.ADDRESS), Arena.global());

        Thread emeka = Thread.ofVirtual().name("Emeka").start(() -> {
            key.lock();
            try {
                bookIsHere.await();                                 // his box is on the shelf, the key in his pocket
            } catch (InterruptedException e) {
                throw new RuntimeException(e);
            } finally {
                key.unlock();                                       // for this line he needs a desk
            }
        });
        while (emeka.getState() != Thread.State.WAITING) Thread.onSpinWait();

        Thread[] readers = new Thread[DESKS];
        for (int i = 0; i < DESKS; i++) {
            readers[i] = Thread.ofVirtual().name("reader " + (i + 1)).start(() -> {
                if (!chained) { wantTheKey(null, null); return; }
                try (var arena = Arena.ofConfined()) {
                    qsort.invoke(arena.allocate(8, 4), 2L, 4L, compare);
                } catch (Throwable t) { throw new RuntimeException(t); }
            });
        }
        while (key.getQueueLength() < DESKS) Thread.onSpinWait();   // all four stand in line for the key
        System.out.println(DESKS + " desks, " + DESKS + " readers wait for the key, " + (chained ? "chained to their desks" : "without a chain"));
        bookIsHere.countDown();
        System.out.println("Emeka's book is here, he may go on");
        boolean done = emeka.join(java.time.Duration.ofSeconds(2));
        System.out.println(done ? "Emeka gave the key back" : "2 seconds later: Emeka still has no desk, and nobody can move");
        for (Thread r : readers) if (done) r.join();
        if (done) System.out.println("all readers are through");
        Thread guest = Thread.ofVirtual().name("a new guest").unstarted(() -> System.out.println("a new guest came, sat down and left"));
        guest.start();
        if (!guest.join(java.time.Duration.ofMillis(500))) System.out.println("a new guest came and never sat down");
        if (args.length > 1) {
            var bean = ManagementFactory.getPlatformMXBean(HotSpotDiagnosticMXBean.class);
            bean.dumpThreads(args[1], HotSpotDiagnosticMXBean.ThreadDumpFormat.JSON);
        }
        Runtime.getRuntime().halt(0);                               // nobody else could end this
    }
}
