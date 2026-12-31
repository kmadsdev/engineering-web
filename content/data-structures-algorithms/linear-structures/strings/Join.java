// Joins n parts of 10 letters in two ways, the smallest of 5 runs in ms. Started by joining.py
public class Join {
    static int sink;
    static double plus(int n) {
        long t = System.nanoTime();
        String s = "";
        for (int i = 0; i < n; i++) s += "Zoe & Finn";
        sink += s.length();
        return (System.nanoTime() - t) / 1e6;
    }
    static double builder(int n) {
        long t = System.nanoTime();
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < n; i++) b.append("Zoe & Finn");
        sink += b.toString().length();
        return (System.nanoTime() - t) / 1e6;
    }
    public static void main(String[] a) {
        for (int i = 0; i < 300; i++) { plus(300); builder(10_000); }            // let the compiler do its work first
        for (int w = 0; w < 2; w++) {
            StringBuilder line = new StringBuilder(w == 0 ? "Java s += part," : "Java StringBuilder,");
            for (String x : a) {
                double best = 1e9;
                for (int r = 0; r < 5; r++) best = Math.min(best, w == 0 ? plus(Integer.parseInt(x)) : builder(Integer.parseInt(x)));
                line.append(String.format(java.util.Locale.ROOT, "%.3f,", best));
            }
            System.out.println(line);
        }
    }
}
