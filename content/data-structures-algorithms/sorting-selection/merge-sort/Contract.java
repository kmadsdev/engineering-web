// What Java's sort does when the values change while it sorts. Run: python3 native.py Contract.java
import java.util.*;

public class Contract {
    static final class Queue { final int name; int used; Queue(int name, int used) { this.name = name; this.used = used; } }

    static boolean inOrder(Queue[] queues, int[] used) {
        for (int k = 1; k < queues.length; k++) if (used[queues[k - 1].name] > used[queues[k].name]) return false;
        return true;
    }

    /** Sorts 1,000 lists. Every 10th comparison changes one queue, as another thread would. */
    static String play(int length, boolean byCopy) {
        int threw = 0, neither = 0;
        for (int seed = 0; seed < 1000; seed++) {
            Random dice = new Random(seed);
            Queue[] all = new Queue[length];
            int[] before = new int[length], after = new int[length], looks = {0};
            for (int k = 0; k < length; k++) all[k] = new Queue(k, before[k] = dice.nextInt(100));
            Comparator<Queue> byUse = (x, y) -> {
                if (++looks[0] % 10 == 0) all[dice.nextInt(length)].used = dice.nextInt(100);
                return byCopy ? Integer.compare(before[x.name], before[y.name]) : Integer.compare(x.used, y.used);
            };
            Queue[] work = all.clone();
            try {
                Arrays.sort(work, byUse);
                for (Queue q : all) after[q.name] = q.used;
                if (!inOrder(work, before) && !inOrder(work, after)) neither++;
            } catch (IllegalArgumentException e) {
                if (!e.getMessage().equals("Comparison method violates its general contract!")) throw e;
                threw++;
            }
        }
        return String.format("%6d queues %9d %15d", length, threw, neither);
    }

    public static void main(String[] a) {
        int[] lengths = {10, 31, 32, 100, 1000};
        System.out.println("Java " + Runtime.version().feature() + ", 1,000 lists per row");
        System.out.println("live values   exception   fits neither the old nor the new values");
        for (int n : lengths) System.out.println(play(n, false));
        System.out.println("sorted by a copy that was made before");
        for (int n : lengths) System.out.println(play(n, true));
    }
}
