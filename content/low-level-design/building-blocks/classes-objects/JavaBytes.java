// The bytes of one Account on the Java heap. Run by layout.py, with both header formats.
import sun.misc.Unsafe;

public class JavaBytes {
    static class Account {
        long id = 1001, balance = 10_000;
        int currency = 978;
        byte status = 1;
        void withdraw(long cents) { if (cents <= balance) balance -= cents; }
    }
    static Unsafe unsafe;
    static void show(String when, Account a, int size) {
        System.out.printf("%-14s", when);
        for (int i = 0; i < size; i++) System.out.printf("%s%02x", i % 8 == 0 ? " " : "", unsafe.getByte(a, (long) i));
        System.out.println();
    }
    public static void main(String[] args) throws Exception {
        var f = Unsafe.class.getDeclaredField("theUnsafe");
        f.setAccessible(true);
        unsafe = (Unsafe) f.get(null);
        int size = Integer.parseInt(args[0]);
        var a = new Account();
        show("new", a, size);
        int hash = System.identityHashCode(a);
        show("hash asked", a, size);
        a.withdraw(3000);
        show("3000 withdrawn", a, size);
        System.out.printf("identity hash  %08x%n", hash);
    }
}
