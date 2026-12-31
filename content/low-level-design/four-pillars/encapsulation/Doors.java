// What reflection may do in Java 26, one door per call. Start it with doors.py.
import java.lang.reflect.Field;

public class Doors {
    static class Visit { private int end = 14; private final int booked = 14; static final int LIMIT = 14; }
    record Fixed(int start, int end) { }

    static void write(Object target, Class<?> c, String name) throws Exception {
        Field f = c.getDeclaredField(name);
        f.setAccessible(true);
        System.out.println("setAccessible: allowed");
        f.setInt(target, 8);
        System.out.println("written, now " + f.getInt(target));
    }
    @SuppressWarnings({"removal", "deprecation"})
    static void unsafe(boolean ask) throws Exception {
        Field f = sun.misc.Unsafe.class.getDeclaredField("theUnsafe");
        f.setAccessible(true);
        var unsafe = (sun.misc.Unsafe) f.get(null);
        Fixed fixed = new Fixed(10, 14);
        long offset = 16;                               // header 12 bytes, start at 12, end at 16
        if (ask) offset = unsafe.objectFieldOffset(Fixed.class.getDeclaredField("end"));
        if (unsafe.getInt(fixed, offset) != 14) throw new IllegalStateException("another layout, nothing written");
        unsafe.putInt(fixed, offset, 8);
        System.out.println("written, now " + fixed);
    }
    public static void main(String[] args) throws Exception {
        try {
            switch (args[0]) {
                case "private" -> write(new Visit(), Visit.class, "end");
                case "final" -> write(new Visit(), Visit.class, "booked");
                case "static" -> write(null, Visit.class, "LIMIT");
                case "record" -> write(new Fixed(10, 14), Fixed.class, "end");
                case "jdk" -> write(new String("eggs"), String.class, "hash");
                case "unsafe" -> unsafe(false);
                case "offset" -> unsafe(true);
                default -> System.out.println("private, final, static, record, jdk, unsafe or offset");
            }
        } catch (Exception e) {
            System.out.println(e.getClass().getSimpleName() + ": " + e.getMessage());
        }
    }
}
