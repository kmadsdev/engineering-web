import java.util.concurrent.atomic.AtomicInteger;
import java.util.concurrent.atomic.AtomicReference;
import java.util.function.Consumer;

public class Stuck {
    static void wrong(AtomicReference<Integer> games) {
        int old;                                                  // a bare number
        do { old = games.get(); } while (!games.compareAndSet(old, old + 1));
    }
    static void right(AtomicReference<Integer> games) {
        Integer old;                                              // the object that was read
        do { old = games.get(); } while (!games.compareAndSet(old, old + 1));
    }
    static void play(String name, Consumer<AtomicReference<Integer>> addOne) throws InterruptedException {
        var games = new AtomicReference<Integer>(0);
        Thread t = new Thread(() -> { for (int i = 0; i < 1000; i++) addOne.accept(games); });
        t.setDaemon(true);                                        // so the program can end while it spins
        t.start();
        t.join(2000);
        System.out.println(name + ": " + games.get() + (t.isAlive() ? ", and still trying after 2 seconds" : ", done"));
    }
    public static void main(String[] args) throws InterruptedException {
        play("int old    ", Stuck::wrong);
        play("Integer old", Stuck::right);
        AtomicInteger number = new AtomicInteger();               // no objects, no question
        for (int i = 0; i < 1000; i++) number.incrementAndGet();
        System.out.println("AtomicInteger: " + number.get() + ", done");
        Integer a = 127, b = 127, c = 128, d = 128;
        System.out.println("127 == 127: " + (a == b) + ", 128 == 128: " + (c == d) + ", 128.equals(128): " + c.equals(d));
    }
}
