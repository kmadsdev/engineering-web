import java.io.*;
import java.util.*;
import java.util.zip.*;

/** Three stream layers from Java's library around a target that counts. Run: java Streams.java order | flush */
public class Streams {
    static class Target extends OutputStream {
        final ByteArrayOutputStream got = new ByteArrayOutputStream();
        int calls;
        @Override public void write(int b) { calls++; got.write(b); }
        @Override public void write(byte[] b, int from, int n) { calls++; got.write(b, from, n); }
    }

    /** Counts the calls on their way to the next layer. */
    static class Tap extends FilterOutputStream {
        int calls;
        Tap(OutputStream out) { super(out); }
        @Override public void write(int b) throws IOException { calls++; out.write(b); }
        @Override public void write(byte[] b, int from, int n) throws IOException { calls++; out.write(b, from, n); }
    }

    static byte[] text() {
        StringBuilder text = new StringBuilder();
        for (int i = 0; text.length() < 1_000_000; i++) text.append("photo ").append(i * 7919 % 100_003).append(" of the snow\n");
        return text.substring(0, 1_000_000).getBytes();
    }

    static void order() throws IOException {
        byte[] text = text();
        for (String order : List.of("no buffer", "buffer outside", "buffer inside")) {
            Target target = new Target();
            Tap tap;
            OutputStream top;
            if (order.equals("no buffer")) top = tap = new Tap(new GZIPOutputStream(target));
            else if (order.equals("buffer outside")) top = new BufferedOutputStream(tap = new Tap(new GZIPOutputStream(target)), 8192);
            else top = tap = new Tap(new GZIPOutputStream(new BufferedOutputStream(target, 8192)));
            for (byte b : text) top.write(b);
            top.close();
            System.out.printf("%-15s compressor called %,9d times, target called %4d times, %,d bytes%n",
                              order, tap.calls, target.calls, target.got.size());
        }
    }

    static void show(String when, Target target) {
        StringBuilder hex = new StringBuilder();
        for (byte b : target.got.toByteArray()) hex.append(String.format("%02x ", b));
        System.out.printf("  %-12s %2d bytes  %s%n", when, target.got.size(), hex.toString().trim());
    }

    static void flush() throws IOException {
        for (boolean sync : new boolean[] {false, true}) {
            System.out.println("GZIPOutputStream(target, " + sync + ")");
            Target target = new Target();
            OutputStream top = new BufferedOutputStream(new GZIPOutputStream(target, sync));
            top.write("mittens".getBytes());
            show("after write", target);
            top.flush();
            show("after flush", target);
            top.close();
            show("after close", target);
        }
    }

    public static void main(String[] args) throws IOException {
        if (args.length == 1 && args[0].equals("order")) order();
        else if (args.length == 1 && args[0].equals("flush")) flush();
        else System.out.println("Run: java Streams.java order | flush");
    }
}
