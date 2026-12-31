// What does a weak reference to a lambda hold after five collections? Started by libs.py.
import java.lang.ref.WeakReference;
import java.util.function.Consumer;

public class Weak {
    static WeakReference<Consumer<String>> usesNothing() {
        return new WeakReference<>(news -> System.out.println(news));
    }
    static WeakReference<Consumer<String>> usesWindow(StringBuilder window) {
        return new WeakReference<>(news -> window.append(news));
    }
    public static void main(String[] args) throws Exception {
        var nothing = usesNothing();
        var window = usesWindow(new StringBuilder());
        for (int k = 0; k < 5; k++) { System.gc(); Thread.sleep(20); }
        System.out.println("a lambda that uses nothing from outside: " + (nothing.get() == null ? "gone" : "still there"));
        System.out.println("a lambda that uses its window:           " + (window.get() == null ? "gone" : "still there"));
    }
}
