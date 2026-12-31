// Counts what's handed to a set. Three designs, every sequence of up to four calls, against a plain count.
import java.util.*;

public class Counting {
    interface Counter { boolean add(String e); boolean addAll(Collection<? extends String> c); boolean remove(Object o); int count(); }

    static class CountsBoth extends HashSet<String> implements Counter {
        private int count;
        @Override public boolean add(String e) { count++; return super.add(e); }
        @Override public boolean addAll(Collection<? extends String> c) { count += c.size(); return super.addAll(c); }
        public int count() { return count; }
    }
    static class CountsAdd extends HashSet<String> implements Counter {
        private int count;
        @Override public boolean add(String e) { count++; return super.add(e); }
        public int count() { return count; }
    }
    static class Holder implements Counter {
        private final Set<String> set = new HashSet<>();
        private int count;
        public boolean add(String e) { count++; return set.add(e); }
        public boolean addAll(Collection<? extends String> c) { count += c.size(); return set.addAll(c); }
        public boolean remove(Object o) { return set.remove(o); }
        public int count() { return count; }
    }

    // Eight calls: what is handed in, and how many that are.
    static final int[] HANDED = {1, 1, 0, 1, 1, 2, 0, 0};
    static void call(Counter c, int which) {
        switch (which) {
            case 0 -> c.add("a");
            case 1 -> c.add("b");
            case 2 -> c.addAll(List.of());
            case 3 -> c.addAll(List.of("a"));
            case 4 -> c.addAll(List.of("b"));
            case 5 -> c.addAll(List.of("a", "b"));
            case 6 -> c.remove("a");
            default -> c.remove("b");
        }
    }

    public static void main(String[] args) {
        var three = new CountsBoth();
        three.addAll(List.of("head", "body", "legs"));
        System.out.println("three strips in one addAll: size " + three.size() + ", counted " + three.count());

        int sequences = 0;
        int[] wrong = new int[3];
        int[] byError = new int[9];
        for (int length = 1; length <= 4; length++)
            for (int code = 0; code < 1 << (3 * length); code++) {
                Counter[] all = {new CountsBoth(), new CountsAdd(), new Holder()};
                int handed = 0, inBulk = 0;
                for (int i = 0, c = code; i < length; i++, c >>= 3) {
                    int which = c & 7;
                    handed += HANDED[which];
                    if (which >= 3 && which <= 5) inBulk += HANDED[which];
                    for (Counter counter : all) call(counter, which);
                }
                sequences++;
                for (int d = 0; d < 3; d++) if (all[d].count() != handed) wrong[d]++;
                int error = all[0].count() - handed;
                if (error != inBulk) throw new AssertionError("the error isn't what came through addAll");
                byError[error]++;
            }
        System.out.println("sequences of 1 to 4 calls: " + sequences);
        System.out.println("wrong: child, counts in both " + wrong[0] + " | child, counts in add " + wrong[1] + " | set inside " + wrong[2]);
        for (int e = 0; e < 9; e++) System.out.println("too many by " + e + ": " + byError[e]);
    }
}
