// The bytes of a Java string: the object, and the array behind it.
// Run: java --sun-misc-unsafe-memory-access=allow Bytes.java
import java.lang.reflect.Field;
import java.text.Normalizer;
import sun.misc.Unsafe;

@SuppressWarnings("removal")
public class Bytes {
    static final Unsafe U = unsafe();
    static Unsafe unsafe() {
        try { Field f = Unsafe.class.getDeclaredField("theUnsafe"); f.setAccessible(true); return (Unsafe) f.get(null); }
        catch (ReflectiveOperationException e) { throw new RuntimeException(e); }
    }
    static long place(String field) {
        try { return U.objectFieldOffset(String.class.getDeclaredField(field)); }
        catch (ReflectiveOperationException e) { throw new RuntimeException(e); }
    }
    static String row(Object o, long from, long to) {
        StringBuilder b = new StringBuilder();
        for (long i = from; i < to; i++) b.append(String.format(" %02x", U.getByte(o, i)));
        return b.toString();
    }
    static void dump(String name, String s) {
        int coder = U.getByte(s, place("coder")), bytes = s.length() << coder;
        Object array = U.getObject(s, place("value"));
        int data = Unsafe.ARRAY_BYTE_BASE_OFFSET;
        if (U.getInt(array, data - 4L) != bytes) throw new AssertionError("another layout");
        System.out.printf("%s: length() %d%n", name, s.length());
        System.out.printf("  byte[] %d bytes: %d header, then%s, rounded up to %d%n", data + bytes, data, row(array, data, data + bytes), (data + bytes + 7) / 8 * 8);
        System.out.printf("  String: coder %d%n", coder);
    }
    public static void main(String[] a) {
        String one = "Zo\u00eb";
        for (String f : new String[] {"hash", "coder", "hashIsZero", "value"}) System.out.println("String." + f + " at byte " + place(f));
        dump("Zoe with one piece", one);
        dump("Zoe with two pieces", Normalizer.normalize(one, Normalizer.Form.NFD));
        dump("the family", "\uD83D\uDC68\u200D\uD83D\uDC69\u200D\uD83D\uDC67\u200D\uD83D\uDC66");
        System.out.println("hash before " + row(one, place("hash"), place("hash") + 4) + ", after hashCode() = "
            + Integer.toHexString(one.hashCode()) + ":" + row(one, place("hash"), place("hash") + 4));
    }
}
