// Take Mia, Mona and Milo out of Java's collections while walking over them.
// Run: java Rules.java
import java.util.*;
import java.util.concurrent.*;

class Rules {
    static final List<String> NAMES = List.of("Ada", "Mia", "Mona", "Nuri", "Milo", "Olga");

    static void show(String what, Collection<String> names, Runnable work) {
        String end;
        try {
            work.run();
            end = "";
        } catch (RuntimeException e) {
            end = "  " + e.getClass().getSimpleName();
        }
        System.out.printf("%-38s %s%s%n", what, String.join(" ", new TreeSet<>(names)), end);
    }

    static void removeInLoop(String what, Collection<String> names) {
        show(what, names, () -> {
            for (String name : names) if (name.startsWith("M")) names.remove(name);
        });
    }

    public static void main(String[] args) {
        removeInLoop("ArrayList, for with remove", new ArrayList<>(NAMES));
        List<String> a = new ArrayList<>(NAMES);
        show("ArrayList, the iterator's own remove", a, () -> {
            for (Iterator<String> it = a.iterator(); it.hasNext(); ) if (it.next().startsWith("M")) it.remove();
        });
        List<String> b = new ArrayList<>(NAMES);
        show("ArrayList, removeIf", b, () -> b.removeIf(name -> name.startsWith("M")));
        removeInLoop("HashSet, for with remove", new HashSet<>(NAMES));
        Set<String> c = ConcurrentHashMap.newKeySet();
        c.addAll(NAMES);
        removeInLoop("ConcurrentHashMap, for with remove", c);
        removeInLoop("CopyOnWriteArrayList, for with remove", new CopyOnWriteArrayList<>(NAMES));
    }
}
