// Sixty-four tasks wait 100 ms each, on eight carriers. Who gives the carrier back?
// Started by pinned.py
import java.lang.foreign.*;
import java.lang.invoke.*;
import java.nio.file.*;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import jdk.jfr.consumer.RecordingStream;

public class Pinned {
    static final int TASKS = 64, MS = 100;
    static final Linker C = Linker.nativeLinker();
    static final MethodHandle USLEEP = C.downcallHandle(C.defaultLookup().find("usleep").get(),
            FunctionDescriptor.of(ValueLayout.JAVA_INT, ValueLayout.JAVA_INT));
    static final MethodHandle QSORT = C.downcallHandle(C.defaultLookup().find("qsort").get(),
            FunctionDescriptor.ofVoid(ValueLayout.ADDRESS, ValueLayout.JAVA_LONG, ValueLayout.JAVA_LONG, ValueLayout.ADDRESS));
    static MemorySegment sleepy;                        // a Java function that C can call
    static byte[] slowClass;

    static class Slow { static { nap(); } }             // sleeps while the class is being prepared

    static void nap() {
        try { Thread.sleep(MS); } catch (InterruptedException e) { throw new RuntimeException(e); }
    }
    static int compare(MemorySegment a, MemorySegment b) { nap(); return 0; }

    interface Job { void run(int i) throws Throwable; }

    static void plain(int i) { nap(); }
    static void monitor(int i) { synchronized (new Object()) { nap(); } }
    static void callback(int i) throws Throwable {      // Java calls C, C calls Java, and that waits
        try (var arena = Arena.ofConfined()) { QSORT.invoke(arena.allocate(8, 4), 2L, 4L, sleepy); }
    }
    static void inC(int i) throws Throwable { int r = (int) USLEEP.invoke(MS * 1000); }
    static void initializer(int i) throws Throwable {
        MethodHandles.lookup().defineHiddenClass(slowClass, true);
    }
    static void compute(int i) {                        // doesn't wait at all, it works
        long end = System.nanoTime() + MS * 1_000_000L;
        while (System.nanoTime() < end) Thread.onSpinWait();
    }
    static String carrier() {
        String s = Thread.currentThread().toString();
        return s.substring(s.indexOf('@') + 1);
    }

    public static void main(String[] args) throws Throwable {
        sleepy = C.upcallStub(MethodHandles.lookup().findStatic(Pinned.class, "compare",
                MethodType.methodType(int.class, MemorySegment.class, MemorySegment.class)),
                FunctionDescriptor.of(ValueLayout.JAVA_INT, ValueLayout.ADDRESS, ValueLayout.ADDRESS), Arena.global());
        slowClass = Files.readAllBytes(Path.of(System.getProperty("classes"), "Pinned$Slow.class"));
        Map<String, Job> jobs = new LinkedHashMap<>();
        jobs.put("sleep", Pinned::plain);
        jobs.put("sleep in synchronized", Pinned::monitor);
        jobs.put("sleep in a callback from C", Pinned::callback);
        jobs.put("sleep in a class initializer", Pinned::initializer);
        jobs.put("sleep inside C", Pinned::inC);
        jobs.put("compute", Pinned::compute);
        if (args[0].equals("events")) { events(jobs); System.exit(0); }
        System.out.println("Java " + Runtime.version().feature() + ", 8 carriers, " + TASKS + " tasks of " + MS + " ms, fastest of 3 rounds");
        System.out.printf("%-30s %7s %15s%n", "what each task does", "all in", "threads used");
        for (var job : jobs.entrySet()) {
            long best = Long.MAX_VALUE;
            var used = ConcurrentHashMap.<String>newKeySet();
            for (int round = 0; round < 3; round++) {
                long t0 = System.nanoTime();
                runAll(job.getValue(), TASKS, used);
                best = Math.min(best, System.nanoTime() - t0);
            }
            System.out.printf("%-30s %4d ms %15d%n", job.getKey(), best / 1_000_000, used.size());
        }
        System.exit(0);
    }

    static void runAll(Job job, int tasks, Set<String> used) throws Throwable {
        try (var pool = Executors.newVirtualThreadPerTaskExecutor()) {
            var all = new ArrayList<Future<?>>();
            for (int i = 0; i < tasks; i++) {
                int n = i;
                all.add(pool.submit(() -> {
                    used.add(carrier());
                    try { job.run(n); } catch (Throwable t) { throw new Exception(t); }
                    return 0;
                }));
            }
            for (var f : all) f.get();
        }
    }

    static void events(Map<String, Job> jobs) throws Throwable {        // what does Java's own recorder report?
        var where = new AtomicReference<String>();
        var seen = new ConcurrentLinkedQueue<String>();
        try (var jfr = new RecordingStream()) {
            jfr.setReuse(false);
            jfr.enable("jdk.VirtualThreadPinned").withoutThreshold();
            jfr.onEvent("jdk.VirtualThreadPinned", e -> {
                if (e.getDuration().toMillis() >= MS / 2) seen.add(e.getString("pinnedReason").replaceAll("Pinned\\S+<clinit>", "<clinit>")); });
            jfr.startAsync();
            System.out.printf("%-30s %s%n", "8 tasks each", "events of the kind jdk.VirtualThreadPinned");
            for (var job : jobs.entrySet()) {
                seen.clear();
                runAll(job.getValue(), 8, ConcurrentHashMap.newKeySet());
                long until = System.nanoTime() + 1_500_000_000L;        // the recorder reports once a second
                while (seen.size() < 8 && System.nanoTime() < until) Thread.sleep(10);
                System.out.printf("%-30s %d %s%n", job.getKey(), seen.size(), new TreeSet<>(seen));
            }
        }
    }
}
