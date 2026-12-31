// Gideon's cake inside SimpleDateFormat: two threads, one formatter, and a stop between year and month.
import java.text.SimpleDateFormat;
import java.util.*;
import java.util.concurrent.*;

class SlowCalendar extends GregorianCalendar {      // a calendar that waits after it was asked for the year
    static final CyclicBarrier yearRead = new CyclicBarrier(2), otherDone = new CyclicBarrier(2);
    static volatile Thread gideon;
    @Override public int get(int field) {
        try {
            if (Thread.currentThread() == gideon && field == Calendar.MONTH) {
                gideon = null;                      // only once
                yearRead.await(10, TimeUnit.SECONDS);
                otherDone.await(10, TimeUnit.SECONDS);
            }
        } catch (Exception e) { throw new IllegalStateException(e); }
        return super.get(field);
    }
}

public class TornDate {
    public static void main(String[] args) throws Exception {
        var shared = new SimpleDateFormat("yyyy-MM-dd");
        shared.setCalendar(new SlowCalendar());
        Date his = new GregorianCalendar(2026, Calendar.DECEMBER, 31).getTime();
        Date hers = new GregorianCalendar(2027, Calendar.JUNE, 15).getTime();
        var answer = new CompletableFuture<String>();
        var gideon = new Thread(() -> answer.complete(shared.format(his)));
        SlowCalendar.gideon = gideon;
        gideon.start();
        SlowCalendar.yearRead.await(10, TimeUnit.SECONDS);      // he has the year
        String freya = shared.format(hers);                     // she formats her date in between
        SlowCalendar.otherDone.await(10, TimeUnit.SECONDS);
        System.out.println("he asked for 2026-12-31 and got " + answer.get(10, TimeUnit.SECONDS));
        System.out.println("she asked for 2027-06-15 and got " + freya);
    }
}
