// Reads the same file with ten designs. Started by bytes_run.py: java --enable-native-access=ALL-UNNAMED Bytes.java count|time
import java.io.*;
import java.lang.foreign.*;
import java.lang.invoke.MethodHandle;
import java.nio.file.*;

class Bytes {
    static final int SIZE = 1 << 20;                      // 1,048,576 bytes
    static long calls;                                    // how often somebody asks the file itself

    static class Counted extends FileInputStream {        // stands below the buffer and counts
        Counted(String path) throws IOException { super(path); }
        @Override public int read() throws IOException { calls++; return super.read(); }
        @Override public int read(byte[] b, int off, int len) throws IOException { calls++; return super.read(b, off, len); }
    }

    static class Plain extends InputStream {              // the control: bytes from memory, without a lock
        final byte[] memory; int next;
        Plain(byte[] memory) { this.memory = memory; }
        @Override public int read() { return next < memory.length ? memory[next++] & 255 : -1; }
    }

    static class Locked extends Plain {                   // the same, and each call takes a lock
        Locked(byte[] memory) { super(memory); }
        @Override public synchronized int read() { return next < memory.length ? memory[next++] & 255 : -1; }
    }

    static long oneByOne(InputStream in) throws IOException {
        long sum = 0;
        try (in) { for (int b; (b = in.read()) != -1; ) sum += b; }
        return sum;
    }

    static long inPieces(InputStream in, int size) throws IOException {
        long sum = 0;
        byte[] piece = new byte[size];
        try (in) { for (int n; (n = in.read(piece, 0, size)) != -1; ) for (int i = 0; i < n; i++) sum += piece[i] & 255; }
        return sum;
    }

    static final String[] NAMES = {"no buffer, byte by byte", "buffer of 16", "buffer of 128", "buffer of 1,024",
        "buffer of 8,192 (default)", "buffer of 65,536", "pieces of 8,192, no buffer", "bytes from memory, no file", "own class in memory, a lock", "own class in memory, no lock"};

    static long run(int row, String path, byte[] memory, boolean counted) throws IOException {
        if (row == 7) return oneByOne(new ByteArrayInputStream(memory));
        if (row == 8) return oneByOne(new Locked(memory));
        if (row == 9) return oneByOne(new Plain(memory));
        InputStream file = counted ? new Counted(path) : new FileInputStream(path);
        return switch (row) {
            case 0 -> oneByOne(file);
            case 1 -> oneByOne(new BufferedInputStream(file, 16));
            case 2 -> oneByOne(new BufferedInputStream(file, 128));
            case 3 -> oneByOne(new BufferedInputStream(file, 1024));
            case 4 -> oneByOne(new BufferedInputStream(file));
            case 5 -> oneByOne(new BufferedInputStream(file, 65536));
            default -> inPieces(file, 8192);
        };
    }

    // macOS tells a program how many calls it made to the system: task_info(..., TASK_EVENTS_INFO)
    static long systemCalls() throws Throwable {
        Linker linker = Linker.nativeLinker();
        SymbolLookup lib = linker.defaultLookup();
        MethodHandle info = linker.downcallHandle(lib.find("task_info").orElseThrow(), FunctionDescriptor.of(
            ValueLayout.JAVA_INT, ValueLayout.JAVA_INT, ValueLayout.JAVA_INT, ValueLayout.ADDRESS, ValueLayout.ADDRESS));
        int self = lib.find("mach_task_self_").orElseThrow().reinterpret(4).get(ValueLayout.JAVA_INT, 0);
        try (Arena arena = Arena.ofConfined()) {
            MemorySegment eight = arena.allocate(ValueLayout.JAVA_INT, 8), n = arena.allocateFrom(ValueLayout.JAVA_INT, 8);
            if ((int) info.invoke(self, 2, eight, n) != 0) throw new IOException("task_info");
            return Integer.toUnsignedLong(eight.getAtIndex(ValueLayout.JAVA_INT, 6));    // the field syscalls_unix
        }
    }

    public static void main(String[] args) throws Throwable {
        Path file = Files.createTempFile("wishes", ".txt");
        byte[] line = "418 birthday cake by six\n".getBytes(), memory = new byte[SIZE];
        for (int i = 0; i < SIZE; i++) memory[i] = line[i % line.length];
        Files.write(file, memory);
        String path = file.toString();
        System.out.println("Java " + System.getProperty("java.version"));
        long truth = run(7, path, memory, false);
        try {
            if (args[0].equals("count")) {
                systemCalls();
                for (int row = 0; row < 8; row++) {
                    calls = 0;
                    if (run(row, path, memory, true) != truth) throw new AssertionError(NAMES[row]);
                    long mine = calls, before = systemCalls();
                    run(row, path, memory, false);
                    long system = systemCalls() - before;
                    // the system also counts opening, closing and what Java does in the background
                    boolean fits = system >= mine && system < mine + 1000;
                    System.out.printf("%-28s %,10d questions to the file, macOS counts %s%n", NAMES[row], mine,
                        fits ? "as many and under 1,000 more" : String.format("%,d", system));
                }
                return;
            }
            long[] best = new long[10];
            java.util.Arrays.fill(best, Long.MAX_VALUE);
            for (int round = 0; round < 13; round++)
                for (int row = 0; row < 10; row++) {
                    long start = System.nanoTime();
                    if (run(row, path, memory, false) != truth) throw new AssertionError(NAMES[row]);
                    best[row] = Math.min(best[row], System.nanoTime() - start);
                }
            for (int row = 0; row < 10; row++)
                System.out.printf("%-28s %8.2f ms %8.2f ns a byte%n", NAMES[row], best[row] / 1e6, (double) best[row] / SIZE);
        } finally {
            Files.delete(file);
        }
    }
}
