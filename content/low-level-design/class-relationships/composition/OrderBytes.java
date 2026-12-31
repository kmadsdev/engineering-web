// What order 1007 weighs in Java: the bytes that this thread really took from the heap. java OrderBytes.java
import java.util.ArrayList;
public class OrderBytes {
    static class Customer { long id = 501; }
    static class Address { int berth = 4, postcode = 1019; }
    static class Line { Object product; long cents; int quantity; Line(Object p, long c, int q) { product = p; cents = c; quantity = q; } }
    static class Order { long id = 1007; Customer customer; Address address; ArrayList<Line> lines; }
    static final Object[] keep = new Object[20000];
    static long before() { return ((com.sun.management.ThreadMXBean) java.lang.management.ManagementFactory.getThreadMXBean()).getCurrentThreadAllocatedBytes(); }
    public static void main(String[] args) {
        Customer marit = new Customer(); Object kettle = "kettle"; int n = keep.length; long sum = 0;
        before(); long t = before(); long asking = before() - t;
        String[] names = {"Order", "Address", "ArrayList with 3 places filled", "3 lines", "all together"};
        for (int what = 0; what < 5; what++) {
            long start = before();
            for (int i = 0; i < n; i++) {
                Object o;
                if (what == 0) o = new Order();
                else if (what == 1) o = new Address();
                else if (what == 2) { ArrayList<Object> a = new ArrayList<>(); a.add(kettle); a.add(kettle); a.add(kettle); o = a; }
                else if (what == 3) { keep[(i + 1) % n] = new Line(kettle, 2500, 2); keep[(i + 2) % n] = new Line(kettle, 800, 3); o = new Line(kettle, 4200, 1); }
                else { Order order = new Order(); order.customer = marit; order.address = new Address(); order.lines = new ArrayList<>();
                       order.lines.add(new Line(kettle, 4200, 1)); order.lines.add(new Line(kettle, 2500, 2)); order.lines.add(new Line(kettle, 800, 3)); o = order; }
                keep[i] = o;
            }
            System.out.printf("%-32s %4d bytes%n", names[what], (before() - start - asking + n / 2) / n);
        }
    }
}
