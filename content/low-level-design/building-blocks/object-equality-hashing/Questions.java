// The same card in Java's HashMap with 8 drawers. Started by questions.py
import java.util.HashMap;

public class Questions {
    static final class Endpoint {
        final String host;
        int port;                                  // not final: that's the mistake
        Endpoint(String host, int port) { this.host = host; this.port = port; }
        @Override public boolean equals(Object o) {
            return o instanceof Endpoint e && host.equals(e.host) && port == e.port;
        }
        @Override public int hashCode() { return 31 * host.hashCode() + port; }
    }

    static int bit(boolean b) { return b ? 1 : 0; }

    public static void main(String[] args) {
        for (int port = 5433; port <= 5440; port++) {
            var key = new Endpoint("db1", 5432);
            var pools = new HashMap<Endpoint, String>(8);
            pools.put(key, "pool");
            key.port = port;
            int h = key.hashCode();
            boolean walked = false;
            for (var entry : pools.entrySet()) walked |= entry.getKey().equals(key);
            System.out.println(((h ^ (h >>> 16)) & 7) + " " + bit(pools.containsKey(key)) + " "
                + bit(pools.containsKey(new Endpoint("db1", port))) + " "
                + bit(pools.containsKey(new Endpoint("db1", 5432))) + " " + bit(walked));
        }
    }
}
