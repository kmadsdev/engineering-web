// A class that only hands calls on. What does the running machine make of it?
import java.util.*;

public class Forward {
    static final class Holder {
        private final ArrayList<String> list = new ArrayList<>();
        void put(String s) { list.add(s); }
        int size() { return list.size(); }
    }
    static int loop(Holder holder, int times) {
        int sum = 0;
        for (int i = 0; i < times; i++) sum += holder.size();
        return sum;
    }
    public static void main(String[] args) {
        Holder holder = new Holder();
        holder.put("head"); holder.put("body"); holder.put("legs");
        int sum = 0;
        for (int i = 0; i < 200; i++) sum += loop(holder, 10_000);
        System.out.println("sum " + sum);
    }
}
