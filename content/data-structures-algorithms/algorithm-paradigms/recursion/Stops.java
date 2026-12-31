// The deepest plain recursion of a first run, and 10,000,000 tail calls. java Stops.java
class Stops {
    static int level;
    static int down() { level++; return 1 + down(); }
    static long walk(long n, long sum) { return n == 0 ? sum : walk(n - 1, sum * 31 + n); }
    public static void main(String[] a) {
        try { down(); } catch (StackOverflowError e) { System.out.println(level + "|" + e); }
        try { System.out.println("finished " + walk(10_000_000, 0)); } catch (StackOverflowError e) { System.out.println(e); }
    }
}
