// Fernanda waits for a flag. Does she ever see it go up? Started by stop.py: java Stop.java plain | volatile | hint
public class Stop {
    static boolean plain;
    static volatile boolean raised;
    static int jars;

    public static void main(String[] args) throws InterruptedException {
        Thread fernanda = new Thread(switch (args[0]) {
            case "volatile" -> () -> { while (!raised) { } };
            case "hint"     -> () -> { while (!plain) Thread.onSpinWait(); };
            default         -> () -> { while (!plain) { } };
        });
        fernanda.setDaemon(true);                    // she doesn't keep the program alive
        fernanda.start();
        Thread.sleep(200);                           // time enough for Java's compiler to translate the loop
        jars = 42; plain = true; raised = true;
        fernanda.join(500);
        System.out.println(fernanda.isAlive() ? "waits" : "saw");
    }
}
