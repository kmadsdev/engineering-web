// Reads the first 8 bytes of a Java object while it's free, locked and wanted by a second thread.
import java.lang.reflect.Field;
import sun.misc.Unsafe;

public class Mark {
    static void show(Unsafe u, Object night, String when) {
        long mark = u.getLong(night, 0L);
        String bits = Long.toBinaryString(4 | mark & 3).substring(1);
        System.out.printf("%-24s last two bits %s, the other 62: %s%n", when, bits, mark >>> 2 == 0 ? "0" : "an address");   // differs from run to run
    }
    public static void main(String[] a) throws Exception {
        Field f = Unsafe.class.getDeclaredField("theUnsafe"); f.setAccessible(true);
        Unsafe u = (Unsafe) f.get(null);
        Object night = new Object();
        show(u, night, "free");
        Thread timur = new Thread(() -> { synchronized (night) { } });
        synchronized (night) {
            show(u, night, "locked");
            timur.start();
            while (timur.getState() != Thread.State.BLOCKED) Thread.onSpinWait();
            show(u, night, "locked, somebody waits");
        }
        timur.join();
        show(u, night, "free again");
    }
}
