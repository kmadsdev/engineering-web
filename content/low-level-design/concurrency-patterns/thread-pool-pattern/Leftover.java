// What the last task leaves in the thread for the next one. Run: python3 jrun.py Leftover.java
import java.util.concurrent.*;

public class Leftover {
    static final ThreadLocal<String> CUSTOMER = new ThreadLocal<>();

    static void look(String who) {
        System.out.printf("  %-12s finds: customer %s, thread name %s, interrupt flag %s%n",
                who, CUSTOMER.get(), Thread.currentThread().getName(), Thread.currentThread().isInterrupted());
    }

    public static void main(String[] a) throws Exception {
        for (boolean tidy : new boolean[] {false, true}) {
            System.out.println(tidy ? "with remove() in a finally" : "nobody tidies up");
            var pool = Executors.newFixedThreadPool(1);
            pool.submit(() -> {
                look("file 109");
                String name = Thread.currentThread().getName();
                try {
                    CUSTOMER.set("Zdenka");
                    Thread.currentThread().setName("clerk for Zdenka");
                    Thread.currentThread().interrupt();
                } finally {
                    if (tidy) { CUSTOMER.remove(); Thread.currentThread().setName(name); }
                }
            }).get();
            pool.submit(() -> look("file 110")).get();
            pool.shutdown();
        }
    }
}
