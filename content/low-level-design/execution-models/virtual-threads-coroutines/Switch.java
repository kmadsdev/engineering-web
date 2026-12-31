// Two threads hand a turn to each other with park and unpark. Started by switch.py
import java.util.concurrent.locks.LockSupport;

public class Switch {
    static volatile int turn;
    static final Thread[] both = new Thread[2];

    static double round(boolean virtual, int turns) throws Exception {
        turn = 0;
        for (int i = 0; i < 2; i++) {
            int me = i;
            Runnable play = () -> {
                for (int k = 0; k < turns; k++) {
                    while (turn != me) LockSupport.park();
                    turn = 1 - me;
                    LockSupport.unpark(both[1 - me]);
                }
            };
            both[i] = virtual ? Thread.ofVirtual().unstarted(play) : Thread.ofPlatform().unstarted(play);
        }
        long t0 = System.nanoTime();
        for (var t : both) t.start();
        for (var t : both) t.join();
        return (System.nanoTime() - t0) / (2.0 * turns);
    }
    public static void main(String[] args) throws Exception {
        double v = 1e9, p = 1e9;
        for (int i = 0; i < 12; i++) {
            v = Math.min(v, round(true, 100_000));
            p = Math.min(p, round(false, 10_000));
        }
        System.out.printf("two virtual threads, 1 carrier|%.1f%ntwo platform threads in Java|%.1f%n", v, p);
    }
}
