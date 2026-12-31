// A list of cake tins, handed out in five ways. Who can still change what? Run: java Who.java
import java.util.*;

public class Who {
    record Cake(String name, List<String> tins) {}
    record SafeCake(String name, List<String> tins) { SafeCake { tins = List.copyOf(tins); } }

    static void row(String way, List<String> inner, List<String> given) {
        String holder;
        try { given.add("star"); holder = "can add"; }
        catch (UnsupportedOperationException e) { holder = "refused"; }
        int before = given.size();
        inner.add("heart");                                 // whoever made the list writes on it
        System.out.printf("%-38s %-10s %s%n", way, holder, given.size() == before ? "stays as it was" : "changes for everybody");
    }
    static List<String> tins() { return new ArrayList<>(List.of("round", "square")); }

    public static void main(String[] args) {
        System.out.printf("%-38s %-10s %s%n", "Java", "receiver", "after the maker writes on it");
        final List<String> a = tins();       row("final List<String> tins", a, a);
        List<String> b = tins();             row("Collections.unmodifiableList(tins)", b, Collections.unmodifiableList(b));
        List<String> c = tins();             row("List.copyOf(tins)", c, List.copyOf(c));
        List<String> d = tins();             row("record Cake(name, tins)", d, new Cake("birthday", d).tins());
        List<String> e = tins();             row("record with copyOf in its constructor", e, new SafeCake("birthday", e).tins());
    }
}
