// One reader, two desks: Adaeze starts at one, waits, and goes on at the other. Then a look into her box.
// Started by wait.py, which opens two locked parts of Java for it.
import java.lang.reflect.Field;
import java.util.*;
import java.util.concurrent.*;
import java.util.concurrent.locks.LockSupport;

public class Wait {
    static final int ROUNDS = 20;                       // only the last one is printed
    static long t0;
    static final Queue<String> events = new ConcurrentLinkedQueue<>();
    static final Map<String, String> desks = new ConcurrentHashMap<>();
    static volatile boolean book, first, second;          // the book is here, somebody sits at the first and second desk

    static void note(String who, String what) {
        String s = Thread.currentThread().toString();
        String desk = desks.computeIfAbsent(s.substring(s.indexOf('@') + 1), k -> "carrier " + (desks.size() + 1));
        events.add(String.format("%5.1f ms  %-9s  %-7s  %s", (System.nanoTime() - t0) / 1e6, desk, who, what));
    }
    static void read(int until) {                       // computes until this moment of the clock
        while (System.nanoTime() - t0 < until * 1_000_000L) Thread.onSpinWait();
    }

    static long handler(long page) {                    // Adaeze's request
        note("Adaeze", "starts, page " + page);
        read(5);
        note("Adaeze", "asks the cellar and waits");
        while (!book) LockSupport.park();
        note("Adaeze", "goes on, page " + page);
        read(30);
        note("Adaeze", "is done");
        return page;
    }

    static long object(Object o, String name) throws Exception {
        Field f = o.getClass().getDeclaredField(name);
        f.setAccessible(true);
        return ((Number) f.get(o)).longValue();
    }
    static Object field(Class<?> c, Object o, String name) throws Exception {
        Field f = c.getDeclaredField(name);
        f.setAccessible(true);
        return f.get(o);
    }

    public static void main(String[] args) throws Exception {
        t0 = System.nanoTime();                         // a first round, so that everything is loaded
        Thread.ofVirtual().start(() -> { note("warm", "up"); LockSupport.parkNanos(1000); }).join();
        for (int warm = 0; warm < ROUNDS; warm++) {
            events.clear(); desks.clear(); book = first = second = false;
            t0 = System.nanoTime() + 3_000_000;
            Thread chiara = Thread.ofVirtual().name("Chiara").start(() -> { first = true; read(1); note("Chiara", "is reading"); read(22); note("Chiara", "is done"); });
            while (!first) Thread.onSpinWait();
            Thread adaeze = Thread.ofVirtual().name("Adaeze").start(() -> { second = true; read(0); handler(118); });
            while (!second) Thread.onSpinWait();
            Thread bruno = Thread.ofVirtual().name("Bruno").start(() -> { note("Bruno", "sits down at the free desk"); read(35); });
            while (adaeze.getState() != Thread.State.WAITING) Thread.onSpinWait();
            if (warm == ROUNDS - 1) look(adaeze);
            read(25);
            events.add(String.format("%5.1f ms  %-9s  %-7s  %s", (System.nanoTime() - t0) / 1e6, "", "", "the book is here"));
            book = true;
            LockSupport.unpark(adaeze);
            adaeze.join(); bruno.join(); chiara.join();
        }
        if (args[0].equals("box")) box.forEach(System.out::println); else events.forEach(System.out::println);
    }

    static final List<String> box = new ArrayList<>();
    static void look(Thread thread) throws Exception {  // reads the saved stack as plain numbers
        Object cont = field(Class.forName("java.lang.VirtualThread"), thread, "cont");
        Object chunk = field(Class.forName("jdk.internal.vm.Continuation"), cont, "tail");
        long size = object(chunk, "size"), sp = object(chunk, "sp");
        box.add(chunk.getClass().getName() + ": room for " + size + " words, used from word " + sp + ", that's " + (size - sp) + " words = " + (size - sp) * 8 + " bytes");
        var unsafe = jdk.internal.misc.Unsafe.getUnsafe();
        long[] words = new long[(int) size];
        for (int w = 0; w < size; w++) words[w] = unsafe.getLong(chunk, 32 + 8L * w);
        int page = 0;
        while (words[page] != 118) page++;              // her page number, somewhere in the box
        String[] names = {"the desk begins here", "where in the code: bytecode pointer", "", "constants of the class",
                "the class", "", "", "the function: handler", "", "", "the caller's frame", "return address", "page"};
        for (int i = 0; i < names.length; i++) {        // the frame of handler ends with her page
            int w = page - names.length + 1 + i;
            box.add(String.format("%4d  %016x  %s", w, words[w], names[i]));
        }
        int frames = 0;
        for (var line : thread.getStackTrace()) if (!line.getClassName().startsWith("jdk.internal.vm")) frames++;
        box.add("functions in the box: " + frames + " and Java's own few below them");
    }
}
