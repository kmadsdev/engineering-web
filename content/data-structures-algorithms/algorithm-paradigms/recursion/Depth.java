// The deepest chain that count() survives in a thread with the given stack in KiB. java Depth.java 512 1024
class Depth {
    static class Folder { long photos; Folder child, next; }
    static int level;
    static long count(Folder f) {
        level++;
        long total = f.photos;
        for (Folder c = f.child; c != null; c = c.next) total += count(c);
        return total;
    }
    public static void main(String[] sizes) throws Exception {
        Folder top = new Folder();
        for (int i = 0; i < 1_000_000; i++) { Folder f = new Folder(); f.child = top; top = f; }
        Folder chain = top;
        for (String size : sizes) {
            Thread t = new Thread(null, () -> {
                int deepest = 0;
                for (int i = 0; i < 30; i++) { level = 0; try { count(chain); } catch (StackOverflowError e) { deepest = level; } }
                System.out.println(deepest);              // the last of 30 tries
            }, "deep", Long.parseLong(size) * 1024);
            t.start(); t.join();
        }
    }
}
