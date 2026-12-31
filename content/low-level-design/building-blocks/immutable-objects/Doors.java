// Writing on ink with a master key: reflection on a final field. Run: java Doors.java
import java.lang.reflect.Field;

public class Doors {
    static class Price { final int cents; Price(int cents) { this.cents = cents; } }
    record Pan(int cents) {}

    static void force(Object it, String kind) throws Exception {
        Field f = it.getClass().getDeclaredField("cents");
        f.setAccessible(true);
        try { f.setInt(it, 1799); System.out.println(kind + ": now " + f.getInt(it)); }
        catch (IllegalAccessException e) { System.out.println(kind + ": refused"); }
    }
    public static void main(String[] args) throws Exception {
        force(new Price(1999), "class with a final field");
        force(new Pan(1999), "record");
    }
}
