import java.util.*;

public class Libraries {
    record Job(int rank, String name) {}

    public static void main(String[] args) {
        var heap = new PriorityQueue<Integer>(List.of(30, 10, 40, 20));
        System.out.println("printed whole: " + heap);
        System.out.println("comes first: " + heap.poll());
        System.out.println("largest first: " + new PriorityQueue<Integer>(Comparator.reverseOrder()) {{ addAll(List.of(30, 10, 40, 20)); }}.poll());
        System.out.println("poll when empty: " + new PriorityQueue<Integer>().poll());
        try {
            new PriorityQueue<Job>().add(new Job(5, "mail"));
        } catch (ClassCastException e) {
            System.out.println("no order: ClassCastException, at the first one already");
        }
        var minus = new PriorityQueue<Integer>((a, b) -> a - b);
        minus.addAll(List.of(2_000_000_000, -2_000_000_000));
        System.out.println("with a - b as comparison: " + minus.poll());
        var same = new PriorityQueue<Job>(Comparator.comparingInt(Job::rank));
        for (String name : List.of("A", "B", "C")) same.add(new Job(5, name));
        System.out.println("same rank: " + same.poll().name() + " " + same.poll().name() + " " + same.poll().name());
    }
}
