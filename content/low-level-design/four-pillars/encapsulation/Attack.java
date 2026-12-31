// One careless write and five attacks on "start <= end", against five designs. Start it with attack_java.py.
import java.io.*;
import java.lang.reflect.*;
import java.util.*;
import java.util.concurrent.atomic.AtomicInteger;

public class Attack {
    interface Range { int[] dates(); }

    static class Open implements Range, Serializable {
        public int[] days;
        Open(int start, int end) { days = new int[] {start, end}; }
        public int[] dates() { return days; }
    }
    static class Setters implements Range, Serializable {
        private int[] days;
        Setters(int start, int end) { days = new int[] {start, end}; }
        public int[] dates() { return days; }
        void setStart(int day) { days[0] = day; }
        void setEnd(int day) { days[1] = day; }
    }
    static class Checked implements Range, Serializable {
        private int[] days;
        Checked(int start, int end) { check(start, end); days = new int[] {start, end}; }
        public int[] dates() { return days; }
        void setStart(int day) { check(day, days[1]); days[0] = day; }
        void setEnd(int day) { check(days[0], day); days[1] = day; }
    }
    static class Method implements Range, Serializable {
        private int[] days = new int[2];
        Method(int start, int end) { move(start, end); }
        public int[] dates() { return days; }
        void move(int start, int end) { check(start, end); days[0] = start; days[1] = end; }
    }
    record Value(int start, int end) implements Range, Serializable {
        Value { check(start, end); }
        public int[] dates() { return new int[] {start, end}; }
        Value move(int start, int end) { return new Value(start, end); }
    }

    static void check(int start, int end) {
        if (start > end) throw new IllegalArgumentException(start + " to " + end + ": leaves before arriving");
    }
    static Range make(int n) {
        return switch (n) { case 0 -> new Open(10, 14); case 1 -> new Setters(10, 14); case 2 -> new Checked(10, 14);
                            case 3 -> new Method(10, 14); default -> new Value(10, 14); };
    }

    // Each attack returns the range that a reader would then see.
    static Range careless(int n) {
        Range r = make(n);
        switch (r) {
            case Open o -> o.days[1] = 8;
            case Setters s -> s.setEnd(8);
            case Checked c -> c.setEnd(8);
            case Method m -> m.move(10, 8);
            case Value v -> r = v.move(10, 8);
            default -> throw new IllegalStateException();
        }
        return r;
    }
    static Range innerList(int n) { Range r = make(n); r.dates()[1] = 8; return r; }

    static Range subclass(int n) throws Exception {
        int[] lie = {10, 8};
        return switch (n) {
            case 0 -> new Open(10, 14) { public int[] dates() { return lie; } };
            case 1 -> new Setters(10, 14) { public int[] dates() { return lie; } };
            case 2 -> new Checked(10, 14) { public int[] dates() { return lie; } };
            case 3 -> new Method(10, 14) { public int[] dates() { return lie; } };
            default -> throw new IllegalAccessException(compile("record Value(int start, int end) {} class Liar extends Value {}"));
        };
    }
    static String compile(String code) throws Exception {
        var file = new javax.tools.SimpleJavaFileObject(java.net.URI.create("string:///Liar.java"), javax.tools.JavaFileObject.Kind.SOURCE) {
            public CharSequence getCharContent(boolean ignore) { return code; }
        };
        var said = new javax.tools.DiagnosticCollector<javax.tools.JavaFileObject>();
        javax.tools.ToolProvider.getSystemJavaCompiler().getTask(null, null, said, List.of("-proc:none", "-d", System.getProperty("java.io.tmpdir")), null, List.of(file)).call();
        return "javac: " + said.getDiagnostics().get(0).getMessage(Locale.ENGLISH);
    }
    static Range reflection(int n) throws Exception {
        Range r = make(n);
        Field f = r.getClass().getDeclaredField(n < 4 ? "days" : "end");
        f.setAccessible(true);
        if (n < 4) ((int[]) f.get(r))[1] = 8; else f.setInt(r, 8);
        return r;
    }
    static byte[] bytes(Range r) throws IOException {
        var out = new ByteArrayOutputStream();
        new ObjectOutputStream(out).writeObject(r);
        return out.toByteArray();
    }
    static int find14(byte[] data) {                    // the four bytes 00 00 00 0e, exactly once
        int at = -1;
        for (int i = 0; i + 4 <= data.length; i++)
            if (data[i] == 0 && data[i + 1] == 0 && data[i + 2] == 0 && data[i + 3] == 14) {
                if (at >= 0) throw new IllegalStateException("found twice");
                at = i + 3;
            }
        return at;
    }
    static Range forgedCopy(int n) throws Exception {
        byte[] data = bytes(make(n));
        data[find14(data)] = 8;
        return (Range) new ObjectInputStream(new ByteArrayInputStream(data)).readObject();
    }

    // Two threads move the same visit, one to 6-8 and one to 20-22. Both stop, then we look.
    static volatile Range box;
    static volatile int tick;
    static void move(boolean later) {
        int start = later ? 20 : 6, end = later ? 22 : 8;
        try {
            switch (box) {
                case Open o -> { o.days[0] = start; o.days[1] = end; }
                case Setters s -> { s.setStart(start); s.setEnd(end); }
                case Checked c -> { if (later) { c.setEnd(end); c.setStart(start); } else { c.setStart(start); c.setEnd(end); } }
                case Method m -> m.move(start, end);
                case Value v -> box = v.move(start, end);
                default -> { }
            }
        } catch (IllegalArgumentException refused) { }
    }
    static boolean twoThreads(int n) throws Exception {
        AtomicInteger round = new AtomicInteger(), done = new AtomicInteger();
        Thread fleur = new Thread(() -> {
            for (int seen = 0; ; ) {
                int now = round.get();
                if (now < 0) return;
                if (now == seen) { Thread.onSpinWait(); continue; }
                seen = now;
                move(true);
                done.set(seen);
            }
        });
        fleur.setDaemon(true);
        fleur.start();
        long stop = System.nanoTime() + 4_000_000_000L;
        boolean broken = false;
        for (int i = 1; !broken && System.nanoTime() < stop; i++) {
            box = make(n);
            if (n < 2) {                                // the gap is in the caller: Fleur goes right through it
                if (box instanceof Open o) o.days[0] = 6; else ((Setters) box).setStart(6);
                round.set(i);
                while (done.get() != i) Thread.onSpinWait();
                if (box instanceof Open o) o.days[1] = 8; else ((Setters) box).setEnd(8);
            } else {                                    // the gap is inside the class: both run, and we try many distances
                round.set(i);
                for (int wait = i % 300; wait > 0; wait--) tick = wait;
                move(false);
                while (done.get() != i) Thread.onSpinWait();
            }
            int[] d = box.dates();
            broken = d[0] > d[1];
        }
        if (System.getenv("ROUNDS") != null) System.err.println("design " + (n + 1) + ": " + round.get() + " rounds");
        round.set(-1);
        fleur.join();
        return broken;
    }

    interface Try { Range on(int n) throws Exception; }
    static final List<String> said = new ArrayList<>();
    static String verdict(String title, Try attack, int n) {
        try {
            int[] d = attack.on(n).dates();
            return d[0] > d[1] ? "BROKEN" : "holds";
        } catch (Exception e) {
            if (n == 4) said.add(String.format("%-16s %s: %s", title, e.getClass().getSimpleName(), e.getMessage()));
            return "refused";
        }
    }
    static void row(String title, Try attack) {
        StringBuilder line = new StringBuilder(String.format("%-16s", title));
        for (int n = 0; n < 5; n++) line.append(String.format("%14s", verdict(title, attack, n)));
        System.out.println(line);
    }
    public static void main(String[] args) throws Exception {
        if (args.length > 0) {                          // the bytes of design 4 or 5
            byte[] data = bytes(make(args[0].equals("record") ? 4 : 3));
            System.out.println(data.length + " bytes, the 14 is byte " + find14(data));
            for (int i = 0; i < data.length; i += 16) {
                StringBuilder hex = new StringBuilder(), text = new StringBuilder();
                for (int j = i; j < Math.min(i + 16, data.length); j++) {
                    hex.append(String.format("%02x ", data[j]));
                    text.append(data[j] >= 32 && data[j] < 127 ? (char) data[j] : '.');
                }
                System.out.printf("%3d  %-48s %s%n", i, hex, text);
            }
            return;
        }
        System.out.printf("%-16s%14s%14s%14s%14s%14s%n", "", "1 open", "2 setters", "3 checked", "4 one method", "5 record");
        row("careless write", Attack::careless);
        row("list handed out", Attack::innerList);
        row("subclass", Attack::subclass);
        row("reflection", Attack::reflection);
        row("forged copy", Attack::forgedCopy);
        row("two threads", n -> twoThreads(n) ? () -> new int[] {10, 8} : () -> new int[] {10, 14});
        System.out.println("What the record answered:");
        said.forEach(System.out::println);
    }
}
