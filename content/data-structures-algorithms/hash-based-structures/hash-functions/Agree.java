// The Java service: UTF-8 bytes, but a Java byte goes from -128 to 127
import java.nio.charset.StandardCharsets;

class Agree {
    public static void main(String[] names) {
        for (String name : names) {
            long h = 0xcbf29ce484222325L;
            for (byte b : name.getBytes(StandardCharsets.UTF_8)) h = (h ^ b) * 0x100000001b3L;   // right: (b & 0xff)
            System.out.printf("%016x %d %d %d %d%n", h, Long.remainderUnsigned(h, 16), Long.remainderUnsigned(h, 12), h % 16, h % 12);
        }
    }
}
