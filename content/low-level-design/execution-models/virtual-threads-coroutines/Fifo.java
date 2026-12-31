// Does a file read that doesn't return get an extra carrier? Two carriers, two virtual threads that
// read from an empty pipe (or sleep), and a third that only wants to say hello. Started by pipe.py.
import java.io.FileInputStream;
import java.io.RandomAccessFile;
import java.util.concurrent.CountDownLatch;
import java.util.concurrent.TimeUnit;

public class Fifo {
    public static void main(String[] args) throws Exception {
        boolean reads = args[1].equals("read");
        try (var writer = new RandomAccessFile(args[0], "rw"); var pipe = new FileInputStream(args[0])) {
            var started = new CountDownLatch(2);
            var done = new CountDownLatch(2);
            var guest = new CountDownLatch(1);
            for (int i = 0; i < 2; i++) Thread.ofVirtual().start(() -> {
                started.countDown();
                try {
                    if (reads) pipe.read(); else Thread.sleep(1500);
                } catch (Exception e) {
                    System.out.println(e);
                }
                done.countDown();
            });
            started.await();
            Thread.sleep(200);                          // time to get into the read
            Thread.ofVirtual().start(guest::countDown);
            boolean served = guest.await(1, TimeUnit.SECONDS);
            System.out.println("two virtual threads " + (reads ? "read from an empty pipe" : "sleep") + ", a third is served within a second: " + served);
            if (reads) writer.write(new byte[] {1, 2});     // now both reads return
            if (!done.await(5, TimeUnit.SECONDS)) System.out.println("the two never came back");
        }
    }
}
