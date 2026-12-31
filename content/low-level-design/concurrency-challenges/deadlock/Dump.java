// Three workers, two transfers in opposite directions, and a health check. Started by dump.py, ends by itself after 30 s.
import com.sun.net.httpserver.HttpServer;
import java.lang.management.ManagementFactory;
import java.net.InetSocketAddress;
import java.util.concurrent.*;

class Dump {
    static class Account { long balance = 100; }
    static final Account a17 = new Account(), a42 = new Account();
    static final CountDownLatch both = new CountDownLatch(2), circle = new CountDownLatch(1);

    static void move(Account source, Account target, long amount) {
        synchronized (source) {
            both.countDown();                  // from here on both hold their first lock
            await(both);
            synchronized (target) {
                source.balance -= amount;
                target.balance += amount;
            }
        }
    }

    static void pay(Account account, long amount) { synchronized (account) { account.balance += amount; } }

    static void await(CountDownLatch latch) {
        try { latch.await(); } catch (InterruptedException e) { throw new IllegalStateException(e); }
    }

    static void answer(HttpServer server, String path, Callable<String> work) {
        server.createContext(path, call -> {
            String text;
            try { text = work.call(); } catch (Exception e) { text = "503 " + e.getClass().getSimpleName(); }
            call.sendResponseHeaders(text.startsWith("503") ? 503 : 200, text.length());
            call.getResponseBody().write(text.getBytes());
            call.close();
        });
    }

    public static void main(String[] args) throws Exception {
        var names = new java.util.ArrayDeque<>(java.util.List.of(args));          // the order in which the workers start
        ExecutorService workers = Executors.newFixedThreadPool(3, job -> { Thread t = new Thread(job, names.poll()); t.setDaemon(true); return t; });
        Runnable job = () -> {
            switch (Thread.currentThread().getName()) {
                case "Yusra" -> move(a17, a42, 30);
                case "Stellan" -> move(a42, a17, 50);
                default -> { await(circle); pay(a42, 10); }                       // Wren only needs 42
            }
        };
        for (int i = 0; i < 3; i++) workers.execute(job);
        var beans = ManagementFactory.getThreadMXBean();
        while (beans.findDeadlockedThreads() == null) Thread.sleep(1);
        circle.countDown();
        HttpServer server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        answer(server, "/health", () -> "ok");
        answer(server, "/work", () -> workers.submit(() -> "ok").get(300, TimeUnit.MILLISECONDS));
        server.start();
        System.out.println(server.getAddress().getPort());
        Thread.sleep(1000);                                                       // the start itself costs time
        long before = ProcessHandle.current().info().totalCpuDuration().get().toMillis();
        Thread.sleep(2000);
        System.out.println(ProcessHandle.current().info().totalCpuDuration().get().toMillis() - before);
        Thread.sleep(28000);
        System.exit(0);
    }
}
