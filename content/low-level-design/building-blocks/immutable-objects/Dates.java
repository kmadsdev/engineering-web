// One formatter for all threads: how many dates come back wrong? 20 runs for each number of threads.
import java.text.SimpleDateFormat;
import java.time.LocalDate;
import java.time.format.DateTimeFormatter;
import java.util.*;
import java.util.concurrent.atomic.LongAdder;

public class Dates {
    static final int PER_RUN = 32_000, RUNS = 20;
    interface Way { String copy(String day) throws Exception; }     // reads a date and writes it again

    static double[] run(Way way, int threads) throws Exception {
        LongAdder wrong = new LongAdder(), thrown = new LongAdder();
        var all = new ArrayList<Thread>();
        var ready = new java.util.concurrent.CyclicBarrier(threads);
        for (int t = 0; t < threads; t++) {
            int mine = t;
            var thread = new Thread(() -> {
                String day = String.format("20%02d-%02d-%02d", 10 + mine, 1 + mine % 12, 1 + mine);   // each thread has its own
                try { ready.await(); } catch (Exception e) { throw new IllegalStateException(e); }
                for (int k = 0; k < PER_RUN / threads; k++) {
                    try { if (!way.copy(day).equals(day)) wrong.increment(); }
                    catch (Exception e) { thrown.increment(); }
                }
            });
            all.add(thread); thread.start();
        }
        for (var thread : all) thread.join();
        return new double[] {100.0 * wrong.sum() / PER_RUN, 100.0 * thrown.sum() / PER_RUN};
    }

    public static void main(String[] args) throws Exception {
        var old = new SimpleDateFormat("yyyy-MM-dd");
        var now = DateTimeFormatter.ofPattern("uuuu-MM-dd");
        Map<String, Way> ways = new LinkedHashMap<>();
        ways.put("SimpleDateFormat", day -> old.format(old.parse(day)));
        ways.put("DateTimeFormatter", day -> now.format(LocalDate.parse(day, now)));
        System.out.println("shared object      threads   wrong date (%)          exception (%)");
        System.out.println("                             least  middle  most     least  middle  most");
        for (var way : ways.entrySet())
            for (int threads : new int[] {1, 2, 4, 8, 16}) {
                double[] wrong = new double[RUNS], thrown = new double[RUNS];
                for (int r = 0; r < RUNS; r++) {
                    double[] one = run(way.getValue(), threads);
                    wrong[r] = one[0]; thrown[r] = one[1];
                }
                Arrays.sort(wrong); Arrays.sort(thrown);
                System.out.printf(Locale.ROOT, "%-18s %5d %11.1f %7.1f %6.1f %8.1f %7.1f %6.1f%n", way.getKey(), threads,
                    wrong[0], (wrong[9] + wrong[10]) / 2, wrong[19], thrown[0], (thrown[9] + thrown[10]) / 2, thrown[19]);
            }
    }
}
