// Compiled against the old list of three flags. Started by oldclass.py.
public class Beach {
    static void sign(Flag flag) {                   // a switch without default that returns nothing
        String text = "(nothing is printed)";
        switch (flag) {
            case GREEN: case YELLOW: text = "swim"; break;
            case RED: text = "stay out"; break;
        }
        System.out.println("  switch statement:   " + text);
    }
    static String advice(Flag flag) {               // a switch that has to give a value: javac checks the list
        return switch (flag) {
            case GREEN, YELLOW -> "swim";
            case RED -> "stay out";
        };
    }
    public static void main(String[] args) {
        System.out.println("the 2 in last year's file: " + Flag.values()[2]);
        for (String name : new String[] {"RED", "PURPLE"}) {
            System.out.println(name);
            try {
                Flag flag = Flag.valueOf(name);
                System.out.println("  ordinal:            " + flag.ordinal());
                sign(flag);
                System.out.println("  switch expression:  " + advice(flag));
            } catch (RuntimeException | Error e) {
                System.out.println("  stops: " + e);
            }
        }
    }
}
