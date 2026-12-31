/* Garage.java: garage Central with 500 spots. One lock, money in whole cents, time as instants.
 * Run its tests:  java GarageTest.java        (Java 22 or newer compiles this file along) */
import java.time.*;
import java.util.*;

public final class Garage {
    enum Size { MOTORCYCLE, COMPACT, LARGE }
    record Vehicle(String plate, Size size, boolean permit) {}
    record Spot(String id, Size size, boolean accessible) {}
    record Payment(long ticket, int cents) {}
    record Ticket(long id, Vehicle vehicle, int spot, Instant entered, Tariff tariff, int paid) {}

    /** cents.get(h) is the price of h started hours. The last row is the maximum for 24 hours. */
    record Tariff(List<Integer> cents) {
        int fee(Instant from, Instant to) {
            long minutes = Math.max(0, Duration.between(from, to).toMinutes());    // seconds are dropped
            long days = minutes / 1440, hours = (minutes % 1440 + 59) / 60;        // a started hour counts
            int last = cents.size() - 1;
            return Math.toIntExact(days * cents.get(last) + cents.get((int) Math.min(hours, last)));
        }
    }

    static final Duration GRACE = Duration.ofMinutes(15);                          // time to reach the exit
    private final List<Spot> spots;                                                // nearest to the lift first
    private final BitSet[] free = new BitSet[2 * Size.values().length];            // one per size and accessibility
    private final Map<Long, Ticket> inside = new HashMap<>();
    private final Map<String, Payment> payments = new HashMap<>();   // by the terminal's own number
    private final Ticket[] atGate;                                                 // barrier open, car not through yet
    private Tariff tariff;
    private long lastId;

    Garage(List<Spot> spots, int gates, Tariff tariff) {
        this.spots = List.copyOf(spots);
        this.tariff = tariff;
        atGate = new Ticket[gates];
        Arrays.setAll(free, i -> new BitSet());
        for (int i = 0; i < spots.size(); i++) free[pool(spots.get(i).size(), spots.get(i).accessible())].set(i);
    }
    private static int pool(Size size, boolean accessible) { return 2 * size.ordinal() + (accessible ? 1 : 0); }

    /** Pools this vehicle may use, best first: accessible only with a permit, then its own size, then larger. */
    private static int[] poolsFor(Vehicle v) {
        var own = new ArrayList<Integer>();
        for (boolean accessible : v.permit() ? new boolean[] {true, false} : new boolean[] {false})
            for (Size s : Size.values()) if (s.compareTo(v.size()) >= 0) own.add(pool(s, accessible));
        return own.stream().mapToInt(Integer::intValue).toArray();
    }

    synchronized Optional<Ticket> park(int gate, Vehicle v, Instant now) {
        Ticket held = atGate[gate];
        if (held != null && held.vehicle().equals(v) && inside.containsKey(held.id()))
            return Optional.of(inside.get(held.id()));                             // button pressed twice: reprint
        for (int p : poolsFor(v)) {
            int spot = free[p].nextSetBit(0);                                      // find ...
            if (spot < 0) continue;
            free[p].clear(spot);                                                   // ... and take, under one lock
            Ticket t = new Ticket(++lastId, v, spot, now, tariff, 0);
            inside.put(t.id(), t);
            atGate[gate] = t;                                                      // an unclear older ticket stays inside
            return Optional.of(t);
        }
        return Optional.empty();
    }
    synchronized void passed(int gate) { atGate[gate] = null; }
    synchronized void backedOut(int gate) {
        if (atGate[gate] != null) release(atGate[gate].id());
        atGate[gate] = null;
    }
    synchronized int due(long id, Instant now) {
        Ticket t = inside.get(id);
        if (t == null) throw new NoSuchElementException("no car inside with ticket " + id);
        return Math.max(0, t.tariff().fee(t.entered(), now) - t.paid());
    }
    /** False means: this money belongs to nobody inside, give it back. */
    synchronized boolean pay(long id, String paymentId, int cents) {
        if (payments.containsKey(paymentId))                                       // the terminal repeats itself ...
            return payments.get(paymentId).equals(new Payment(id, cents));         // ... and has to say the same again
        Ticket t = inside.get(id);
        if (t == null || cents <= 0) return false;
        payments.put(paymentId, new Payment(id, cents));
        inside.put(id, new Ticket(id, t.vehicle(), t.spot(), t.entered(), t.tariff(), Math.addExact(t.paid(), cents)));
        return true;
    }
    synchronized boolean leave(int gate, long id, Instant now) {
        Ticket t = inside.get(id);
        if (t == null && atGate[gate] != null && atGate[gate].id() == id) return true;   // this gate asks again
        if (t == null || t.tariff().fee(t.entered(), now.minus(GRACE)) > t.paid()) return false;
        atGate[gate] = t;
        return release(id);
    }
    private boolean release(long id) {
        Ticket t = inside.remove(id);
        if (t != null) free[pool(spots.get(t.spot()).size(), spots.get(t.spot()).accessible())].set(t.spot());
        return t != null;
    }
    synchronized int available(Vehicle v) { return Arrays.stream(poolsFor(v)).map(p -> free[p].cardinality()).sum(); }
    synchronized int occupied() { return inside.size(); }
    synchronized List<Ticket> byPlate(String plate) { return inside.values().stream().filter(t -> t.vehicle().plate().equals(plate)).toList(); }
    synchronized void change(Tariff next) { tariff = next; }                       // cars inside keep their own
}
