/** A small job behind 0 to 5 layers. speed.py compiles and starts it: java Speed alone|mixed LAYERS */
public class Speed {
    interface Call { long get(long x); }

    static final class Page implements Call {
        private long state = 1;
        public long get(long x) { state = state * 31 + x; return state; }   // each call needs the result of the last one
    }
    record A(Call inner) implements Call { public long get(long x) { return inner.get(x); } }
    record B(Call inner) implements Call { public long get(long x) { return inner.get(x); } }
    record C(Call inner) implements Call { public long get(long x) { return inner.get(x); } }
    record D(Call inner) implements Call { public long get(long x) { return inner.get(x); } }
    record E(Call inner) implements Call { public long get(long x) { return inner.get(x); } }

    static Call wrap(char name, Call inner) {
        return switch (name) {
            case 'A' -> new A(inner);
            case 'B' -> new B(inner);
            case 'C' -> new C(inner);
            case 'D' -> new D(inner);
            default -> new E(inner);
        };
    }

    static Call stack(String order) {
        Call call = new Page();
        for (int i = order.length() - 1; i >= 0; i--) call = wrap(order.charAt(i), call);
        return call;
    }

    static volatile long sink;

    static double round(Call call) {
        int times = 2_000_000;
        long sum = 0, start = System.nanoTime();
        for (int i = 0; i < times; i++) sum += call.get(i);
        long took = System.nanoTime() - start;
        sink = sum;
        return (double) took / times;
    }

    public static void main(String[] args) {
        String[] orders = args[0].equals("mixed") ? new String[] {"ABCDE", "BDACE", "CEBAD", "DAECB"}
                                                  : new String[] {"ABCDE".substring(0, Integer.parseInt(args[1]))};
        Call[] calls = new Call[orders.length];
        for (int i = 0; i < calls.length; i++) calls[i] = stack(orders[i]);
        double best = 1e9;
        for (int turn = 0; turn < 24; turn++) best = Math.min(best, round(calls[turn % calls.length]));
        System.out.println(best);
    }
}
