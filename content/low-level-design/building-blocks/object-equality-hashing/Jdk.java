// Surprises of Java's own classes. Run: python3 java.py jdk
import java.math.BigDecimal;
import java.net.URI;
import java.sql.Timestamp;
import java.util.ArrayList;
import java.util.Date;
import java.util.HashSet;
import java.util.List;
import java.util.TreeSet;

public class Jdk {
    record Endpoint(String host, int port) { }
    record Packet(byte[] bytes) { }
    static final class Loose {                     // equals with its own type: a second method, not a new one
        final int n;
        Loose(int n) { this.n = n; }
        public boolean equals(Loose other) { return other != null && n == other.n; }
        @Override public int hashCode() { return n; }
    }

    static void say(String what, Object value) { System.out.printf("%-58s%s%n", what, value); }

    public static void main(String[] args) throws Exception {
        Integer a = 127, b = 127, c = 1000, d = 1000;
        say("Integer 127 == 127, 1000 == 1000, 1000 equals 1000", (a == b) + ", " + (c == d) + ", " + c.equals(d));

        say("record Endpoint, two with the same fields: equals", new Endpoint("db1", 5432).equals(new Endpoint("db1", 5432)));
        say("  its hashCode", new Endpoint("db1", 5432).hashCode());
        say("record with a byte[], two with the same bytes: equals", new Packet(new byte[] {1}).equals(new Packet(new byte[] {1})));

        var one = new Loose(1);
        say("equals(Loose): called directly, asked by a list", one.equals(new Loose(1)) + ", " + List.of(new Loose(1)).contains(one));

        var date = new Date(1_000);
        var stamp = new Timestamp(1_000);
        say("Date equals Timestamp, Timestamp equals Date", date.equals(stamp) + ", " + stamp.equals(date));

        var name = URI.create("http://localhost/").toURL();
        var number = URI.create("http://127.0.0.1/").toURL();
        say("URL localhost equals URL 127.0.0.1, and in a set", name.equals(number) + ", " + new HashSet<>(List.of(name, number)).size());
        say("the same two as URI, and in a set", name.toURI().equals(number.toURI()) + ", " + new HashSet<>(List.of(name.toURI(), number.toURI())).size());

        var two = List.of(new BigDecimal("2.0"), new BigDecimal("2.00"));
        say("BigDecimal 2.0 and 2.00: in a HashSet, in a TreeSet", new HashSet<>(two).size() + ", " + new TreeSet<>(two).size());

        var list = new ArrayList<>(List.of(1));
        var set = new HashSet<>(List.of(list));
        list.add(2);
        say("a list that grew inside a set: set, new HashSet<>(set)", set.contains(list) + ", " + new HashSet<>(set).contains(list));
    }
}
