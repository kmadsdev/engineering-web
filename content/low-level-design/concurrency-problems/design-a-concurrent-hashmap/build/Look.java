// Stops Java's own map in the middle of a move and prints what lies in its memory.
// Run it with: python3 java.py Look
import java.lang.reflect.*;
import java.util.*;
import java.util.concurrent.*;

class Look {
    static final Class<?> MAP = ConcurrentHashMap.class;

    static Object field(Object of, String name) throws Exception {
        for (Class<?> c = of.getClass(); c != null; c = c.getSuperclass())
            for (Field f : c.getDeclaredFields())
                if (f.getName().equals(name)) { f.setAccessible(true); return f.get(of); }
        throw new NoSuchFieldException(name);
    }

    static String bin(Object[] tab, int i, Map<Object, Integer> known) throws Exception {
        var words = new ArrayList<String>();
        for (Object e = tab[i]; e != null; e = field(e, "next")) {
            int hash = (int) field(e, "hash");
            if (hash < 0) { words.add(String.format("%s, hash %08x = %d", e.getClass().getSimpleName(), hash, hash)); break; }
            Integer old = known.get(e);
            words.add(String.format("%d (hash %08x, %s)", (Integer) field(e, "key"), hash, old == null ? "new node" : "node " + old));
            known.putIfAbsent(e, (Integer) field(e, "key"));
        }
        return words.isEmpty() ? "null" : String.join(" -> ", words);
    }

    static void print(String title, Object map, Map<Object, Integer> known) throws Exception {
        System.out.println(title);
        System.out.printf("  sizeCtl %08x = %d, transferIndex %d%n", (int) field(map, "sizeCtl"), (int) field(map, "sizeCtl"),
                (int) field(map, "transferIndex"));
        for (String name : new String[] {"table", "nextTable"}) {
            Object[] tab = (Object[]) field(map, name);
            if (tab == null) { System.out.println("  " + name + ": null"); continue; }
            for (int i = 0; i < tab.length; i++)
                if (tab[i] != null) System.out.printf("  %s[%d]: %s%n", name, i, bin(tab, i, known));
        }
    }

    public static void main(String[] args) throws Exception {
        var map = new ConcurrentHashMap<Integer, String>(4);
        for (int n : new int[] {3, 11, 19, 4, 5}) map.put(n, "jacket " + n);
        Object[] tab = (Object[]) field(map, "table");
        var known = new IdentityHashMap<Object, Integer>();
        for (Object first : tab)
            for (Object e = first; e != null; e = field(e, "next")) known.put(e, (Integer) field(e, "key"));
        print("Before, " + tab.length + " bins:", map, known);

        var mover = new Thread(() -> map.put(6, "jacket 6"));     // the sixth entry starts the move
        synchronized (tab[3]) {                                    // but hook 3 is in our hands
            mover.start();
            while (mover.getState() != Thread.State.BLOCKED) Thread.onSpinWait();
            print("The move waits for bin 3:", map, known);
            System.out.println("  get(11) meanwhile: " + map.get(11) + ", get(4): " + map.get(4));
        }
        mover.join();
        print("After:", map, known);
    }
}
