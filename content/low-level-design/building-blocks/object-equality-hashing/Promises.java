// The checker of step 4 in Java, with Java's five classic mistakes. Run: python3 java.py promises
import java.util.Date;
import java.util.LinkedHashMap;
import java.util.List;

public class Promises {
    static void check(String name, List<?> values, Runnable... changes) {
        var broken = new LinkedHashMap<String, String>();
        for (var a : values) {
            if (!a.equals(a)) broken.putIfAbsent("equal to itself", "" + a);
            if (a.equals(null)) broken.putIfAbsent("nothing equals null", "" + a);
            var takes = java.util.Arrays.stream(a.getClass().getDeclaredMethods())
                .filter(m -> m.getName().equals("equals") && m.getParameterCount() == 1).map(m -> m.getParameterTypes()[0]).toList();
            if (!takes.isEmpty() && !takes.contains(Object.class))
                broken.putIfAbsent("equals takes an Object", takes.get(0).getSimpleName() + " instead");
            for (var b : values) {
                if (a.equals(b) != b.equals(a)) broken.putIfAbsent("equal both ways", a + " , " + b);
                if (a.equals(b) && a.hashCode() != b.hashCode()) broken.putIfAbsent("equal things, equal hashes", a + " , " + b);
                for (var c : values)
                    if (a.equals(b) && b.equals(c) && !a.equals(c)) broken.putIfAbsent("equal over a third", a + " , " + b + " , " + c);
            }
        }
        for (var change : changes) {
            var before = values.stream().map(Object::hashCode).toList();
            change.run();
            if (!before.equals(values.stream().map(Object::hashCode).toList())) broken.putIfAbsent("the hash stays", "after a change");
        }
        System.out.println(name + ": " + (broken.isEmpty() ? "every promise kept" : ""));
        broken.forEach((promise, example) -> System.out.printf("  BROKEN  %-28s%s%n", promise, example));
    }

    static class Server {
        final String host; int port;
        Server(String host, int port) { this.host = host; this.port = port; }
        @Override public boolean equals(Object o) { return o instanceof Server s && host.equals(s.host) && port == s.port; }
        @Override public int hashCode() { return 31 * host.hashCode() + port; }
        @Override public String toString() { return host + "/" + port; }
    }
    static class Encrypted extends Server {
        final String code;
        Encrypted(String host, int port, String code) { super(host, port); this.code = code; }
        @Override public boolean equals(Object o) { return o instanceof Encrypted e && super.equals(e) && code.equals(e.code); }
        @Override public String toString() { return super.toString() + "/" + code; }
    }
    record Price(double euros) {
        @Override public boolean equals(Object o) { return o instanceof Price p && Math.abs(euros - p.euros) < 0.01; }
        @Override public int hashCode() { return 1; }
    }
    record Host(String name) {
        @Override public boolean equals(Object o) { return o instanceof Host h && name.equalsIgnoreCase(h.name); }
        @Override public int hashCode() { return name.hashCode(); }
    }
    static class Loose {
        final int n;
        Loose(int n) { this.n = n; }
        public boolean equals(Loose other) { return n == other.n; }
        @Override public int hashCode() { return n; }
        @Override public String toString() { return "Loose " + n; }
    }

    public static void main(String[] args) {
        check("1 one more field", List.of(new Server("db1", 5432), new Encrypted("db1", 5432, "k7")));
        check("2 closer than 0.01", List.of(new Price(1.000), new Price(1.006), new Price(1.012)));
        check("3 hash sees more", List.of(new Host("db1"), new Host("DB1")));
        var open = new Server("db1", 5432);
        check("4 a field changes", List.of(open), () -> open.port = 5433);
        check("5 wrong parameter", List.of(new Loose(1), new Loose(1)));
        check("Java's own Date and Timestamp", List.of(new Date(1_000), new java.sql.Timestamp(1_000)));
    }
}
