// The same boat in Java. Started by ends.py.
public class Ends {
    static class Part implements AutoCloseable {
        final String name;
        Part(String name, boolean broken) {
            this.name = name;
            if (broken) { System.out.println("  " + name + ": failed"); throw new IllegalStateException(name); }
            System.out.println("  + " + name);
        }
        @Override public void close() { System.out.println("  - " + name); }
    }
    public static void main(String[] args) {
        boolean broken = args.length > 0 && args[0].equals("half");
        try (Part hull = new Part("hull", false); Part stove = new Part("stove", false);
             Part gas = new Part("gas bottle", broken); Part cable = new Part("cable", false)) {
            System.out.println("  boat ready");
        } catch (IllegalStateException e) { System.out.println("  caught: no " + e.getMessage()); }
    }
}
