// Box.java: the same box in Java. Run: python3 step6.py
public class Box {
    static class Slip  { long day;          long p1, p2, p3, p4, p5, p6, p7, p8, p9, q1, q2, q3, q4, q5, q6, q7, q8, q9; }
    static class Plain { long day;          long p1, p2, p3, p4, p5, p6, p7, p8, p9, q1, q2, q3, q4, q5, q6, q7, q8, q9; }
    static class Vol   { volatile long day; long p1, p2, p3, p4, p5, p6, p7, p8, p9, q1, q2, q3, q4, q5, q6, q7, q8, q9; }
    static final Slip slip = new Slip(); static final Plain plain = new Plain(); static final Vol vol = new Vol();
    static volatile boolean closed;
    static final int LOOKS = 2_000_000;

    static void putPlain(long d) { slip.day = d; plain.day = d; }
    static void putVol(long d)   { slip.day = d; vol.day = d; }
    static boolean olderPlain()  { long d = plain.day; return slip.day < d; }
    static boolean olderVol()    { long d = vol.day;   return slip.day < d; }

    public static void main(String[] args) throws InterruptedException {
        boolean v = args[0].equals("volatile");
        Thread ginny = new Thread(() -> { for (long d = 1; !closed; d++) if (v) putVol(d); else putPlain(d); });
        ginny.start();
        long forbidden = 0;
        for (int i = 0; i < LOOKS; i++) {
            if (v ? olderVol() : olderPlain()) forbidden++;
            Thread.onSpinWait();
        }
        closed = true; ginny.join();
        System.out.println(forbidden);
    }
}
