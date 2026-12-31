/* GarageTest.java: tests of Garage.java, no library needed.   Run:  java GarageTest.java */
import java.time.*;
import java.util.*;
import java.util.concurrent.atomic.*;

public class GarageTest {
    static final Garage.Tariff DAY = new Garage.Tariff(List.of(0, 500, 800, 1100, 1400, 1700, 2000, 2300, 2400));
    static final Instant T0 = Instant.parse("2026-06-01T12:00:00Z");

    static List<Garage.Spot> central() {                       // 60 motorcycle, 340 compact, 100 large
        int[][] levels = {{20, 110, 40}, {20, 120, 30}, {20, 110, 30}};
        var spots = new ArrayList<Garage.Spot>();
        for (int l = 0; l < 3; l++)
            for (int s = 0, n = 0; s < 3; s++)
                for (int k = 0; k < levels[l][s]; k++)         // 9 accessible on level 1: 7 for cars, 2 for vans
                    spots.add(new Garage.Spot("L" + (l + 1) + "-" + ++n, Garage.Size.values()[s], l == 0 && k < new int[] {0, 7, 2}[s]));
        return spots;
    }
    static Garage.Vehicle car(String plate) { return new Garage.Vehicle(plate, Garage.Size.COMPACT, false); }
    static Instant after(long h, long m, long s) { return T0.plusSeconds(h * 3600 + m * 60 + s); }
    static void check(boolean ok, String what) {
        if (!ok) throw new AssertionError(what);
        System.out.println("ok   " + what);
    }
    static void fee(long h, long m, long s, int cents) {
        int got = DAY.fee(T0, after(h, m, s));
        check(got == cents, String.format("fee %3d h %02d min %02d s = %5d cents", h, m, s, got));
    }

    public static void main(String[] a) throws Exception {
        fee(0, 0, 59, 0); fee(0, 1, 0, 500); fee(1, 0, 0, 500); fee(2, 0, 0, 800); fee(2, 0, 59, 800); fee(2, 1, 0, 1100);
        fee(7, 0, 0, 2300); fee(7, 1, 0, 2400); fee(24, 0, 0, 2400); fee(24, 1, 0, 2900); fee(72, 0, 0, 7200);
        ZoneId ny = ZoneId.of("America/New_York");
        var in = ZonedDateTime.of(2026, 11, 1, 1, 50, 0, 0, ny);                         // 01:50, summer time
        var out = ZonedDateTime.of(2026, 11, 1, 1, 20, 0, 0, ny).withLaterOffsetAtOverlap();     // 01:20, winter time
        check(DAY.fee(in.toInstant(), out.toInstant()) == 500, "clock back: in 01:50, out 01:20, 30 min, 500 cents");

        Garage g = new Garage(central(), 7, DAY);
        var spots = central();
        check(g.available(car("A")) == 431 && g.available(new Garage.Vehicle("P", Garage.Size.COMPACT, true)) == 440, "sign: 431 for a car, 440 with a permit");
        while (true) {                                          // take every compact spot, L3-130 is the last
            var t = g.park(0, car("x" + g.occupied()), T0).orElseThrow();
            g.passed(0);
            if (spots.get(t.spot()).id().equals("L3-130")) break;
        }
        long l2117 = g.byPlate("x" + (103 + 96)).getFirst().id();                        // 103 on level 1, then L2-21 to L2-117
        check(g.pay(l2117, "p0", 500) && g.leave(4, l2117, after(1, 0, 0)), "L2-117 is free again, all other compact spots are taken");
        var one = g.park(0, car("ONE"), T0).orElseThrow(); var two = g.park(1, car("TWO"), T0).orElseThrow();
        check(spots.get(one.spot()).id().equals("L2-117") && spots.get(two.spot()).id().equals("L1-133"), "two cars: one gets L2-117, the other the large spot L1-133");
        check(g.park(0, car("ONE"), T0).orElseThrow().id() == one.id(), "button pressed twice: same ticket");
        g.backedOut(1); g.passed(0);
        check(!g.leave(4, two.id(), T0) && g.available(car("A")) == 98, "car TWO backed out: ticket void, spot free");
        check(!g.leave(4, one.id(), after(2, 0, 0)) && g.due(one.id(), after(2, 0, 0)) == 800, "unpaid at 2 h: barrier stays down, 800 due");
        check(g.pay(one.id(), "p1", 800) && g.pay(one.id(), "p1", 800) && g.due(one.id(), after(2, 0, 0)) == 0, "payment sent twice counts once");
        check(!g.leave(4, one.id(), after(2, 16, 0)) && g.due(one.id(), after(2, 16, 0)) == 300, "paid at 2 h, exit at 2 h 16 min: 300 more");
        check(g.leave(4, one.id(), after(2, 15, 0)) && g.leave(4, one.id(), after(2, 15, 0)), "exit at 2 h 15 min opens, and opens again when gate 4 repeats the call");
        g.passed(4);
        check(!g.leave(4, one.id(), after(2, 15, 0)) && !g.leave(5, one.id(), after(2, 15, 0)), "a second car with the same ticket stays inside");
        check(!g.pay(one.id(), "p1", 900) && !g.pay(two.id(), "p1", 800), "p1 with another amount or another ticket is refused");
        check(g.pay(one.id(), "p1", 800), "payment p1 repeated after the exit: still accepted, still counted once");
        check(!g.pay(one.id(), "p2", 300), "money after the exit is refused");
        int more = 0; while (g.park(2, car("y" + more), T0).isPresent()) { g.passed(2); more++; }
        check(more == 99 && g.available(car("A")) == 0 && g.available(new Garage.Vehicle("P", Garage.Size.COMPACT, true)) == 9, "full for cars after 99 more, 9 accessible spots still kept");
        load();
    }

    static void load() throws Exception {                       // 1,000 cars on 8 threads, 1,000 times
        AtomicLong twice = new AtomicLong(), full = new AtomicLong(), parked = new AtomicLong();
        for (int round = 0; round < 1000; round++) {
            Garage g = new Garage(central(), 8, DAY);
            var owner = new AtomicIntegerArray(500);
            var threads = new ArrayList<Thread>();
            for (int n = 0; n < 8; n++) { int gate = n; threads.add(Thread.ofPlatform().start(() -> {
                var mine = new ArrayDeque<Garage.Ticket>(); var rnd = new Random(gate);
                for (int c = 0; c < 125; c++) {
                    var t = g.park(gate, new Garage.Vehicle(gate + "-" + c, Garage.Size.values()[rnd.nextInt(3)], rnd.nextInt(20) == 0), T0);
                    if (t.isEmpty()) full.incrementAndGet();
                    else { g.passed(gate); mine.add(t.get()); parked.incrementAndGet(); if (!owner.compareAndSet(t.get().spot(), 0, 1)) twice.incrementAndGet(); }
                    if (mine.size() > 70) { var old = mine.remove(); owner.set(old.spot(), 0); g.leave(gate, old.id(), T0); g.passed(gate); }
                }
            })); }
            for (Thread t : threads) t.join();
            int taken = 0; for (int i = 0; i < 500; i++) taken += owner.get(i);
            if (taken != g.occupied() || g.available(new Garage.Vehicle("P", Garage.Size.MOTORCYCLE, true)) + taken != 500) throw new AssertionError("spots lost");
        }
        check(twice.get() == 0 && full.get() > 0 && parked.get() + full.get() == 1_000_000, String.format("1,000 cars on 8 threads, 1,000 times: %d spots given twice, free + taken = 500", twice.get()));
    }
}
