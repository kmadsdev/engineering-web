// The bytes of a payment and of its status on the Java heap. Started by bytes.py.
import sun.misc.Unsafe;

public class Bytes {
    enum Status { UNSPECIFIED, CREATED, PAID, FAILED, REFUNDED, EXPIRED, CHARGED_BACK }
    static class Payment { long id = 7001; int cents = 9000; Status status = Status.CHARGED_BACK; }
    public static void main(String[] args) throws Exception {
        var f = Unsafe.class.getDeclaredField("theUnsafe");
        f.setAccessible(true);
        var unsafe = (Unsafe) f.get(null);
        var a = new Payment();
        var b = new Payment();
        long at = unsafe.objectFieldOffset(Payment.class.getDeclaredField("status"));
        System.out.println("the field status in Java     " + Unsafe.ARRAY_OBJECT_INDEX_SCALE + " bytes: " + (unsafe.getInt(a, at) == unsafe.getInt(b, at) ? "two payments point to the same object" : "two objects"));
        System.out.print("the object CHARGED_BACK      ");
        for (String name : new String[] {"ordinal", "hash", "name"})
            System.out.print(name + " at byte " + unsafe.objectFieldOffset(Enum.class.getDeclaredField(name)) + ", ");
        long ordinal = unsafe.objectFieldOffset(Enum.class.getDeclaredField("ordinal"));
        System.out.println("ordinal is " + unsafe.getInt(Status.CHARGED_BACK, ordinal));
    }
}
