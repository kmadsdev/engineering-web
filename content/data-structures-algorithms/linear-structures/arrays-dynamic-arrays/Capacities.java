// Capacity of an ArrayList after each growth, for a million elements.
// java --add-opens java.base/java.util=ALL-UNNAMED Capacities.java
import java.util.ArrayList;
public class Capacities {
    public static void main(String[] a) throws Exception {
        var field = ArrayList.class.getDeclaredField("elementData");
        field.setAccessible(true);
        var list = new ArrayList<Integer>();
        int last = 0;
        for (int i = 0; i < 1_000_000; i++) {
            list.add(i);
            int now = ((Object[]) field.get(list)).length;
            if (now != last) System.out.print(now + " ");
            last = now;
        }
        System.out.println();
    }
}
