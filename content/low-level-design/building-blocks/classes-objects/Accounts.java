// Ten million accounts on the Java heap: offsets, bytes per object, total.
// javac -d /tmp/acc Accounts.java
// java -XX:+UseSerialGC -Xms2g -Xmx2g --sun-misc-unsafe-memory-access=allow -cp /tmp/acc Accounts
// then again with -XX:+UseCompactObjectHeaders
import sun.misc.Unsafe;

public class Accounts {
    static class Account {
        long id, balance;       // cents
        int currency;
        byte status;
        Account(long id) { this.id = id; balance = 10_000; currency = 978; status = 1; }
    }
    static long used() {
        System.gc();
        Runtime r = Runtime.getRuntime();
        return r.totalMemory() - r.freeMemory();
    }
    public static void main(String[] args) throws Exception {
        var f = Unsafe.class.getDeclaredField("theUnsafe");
        f.setAccessible(true);
        var unsafe = (Unsafe) f.get(null);
        for (var field : Account.class.getDeclaredFields())
            System.out.print(field.getName() + " " + unsafe.objectFieldOffset(field) + "  ");
        int n = 10_000_000;
        used();                     // the first collection also removes what the start left behind
        long start = used();
        var all = new Account[n];
        long array = used();
        for (int i = 0; i < n; i++) all[i] = new Account(i);
        long end = used();
        System.out.printf("%narray %,d B, objects %,d B = %.2f B each, total %.1f MB%n",
            array - start, end - array, (end - array) / (double) n, (end - start) / 1e6);
        if (all[n - 1].id != n - 1) throw new AssertionError();
    }
}
