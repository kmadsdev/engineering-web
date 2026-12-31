// The 55 pairs of rules.py against Java's lists, walked with "for (var call : list)". Started by libs.py.
import java.util.*;
import java.util.concurrent.CopyOnWriteArrayList;

public class Libs {
    public static void main(String[] args) {
        for (String name : List.of("ArrayList", "CopyOnWriteArrayList"))
            for (int n = 1; n <= 5; n++) for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) {
                List<Runnable> list = name.equals("ArrayList") ? new ArrayList<>() : new CopyOnWriteArrayList<>();
                List<String> called = new ArrayList<>();
                Runnable[] calls = new Runnable[n];
                for (int k = 0; k < n; k++) {
                    int me = k, out = j; boolean acts = k == i;
                    calls[k] = () -> { called.add("" + me); if (acts) list.remove(calls[out]); };
                    list.add(calls[k]);
                }
                String end = "returns";
                try { for (Runnable call : list) call.run(); }
                catch (ConcurrentModificationException e) { end = "throws"; }
                System.out.println(name + " " + n + " " + i + " " + j + " " + String.join(",", called) + " " + end);
            }
    }
}
