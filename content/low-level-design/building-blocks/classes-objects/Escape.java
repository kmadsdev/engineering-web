// A constructor that shows its object to others before it is finished.
// javac -Xlint:this-escape -d /tmp/esc Escape.java && java -cp /tmp/esc Escape
public class Escape {
    static void audit(String how, long id, long balance) {
        System.out.println(how + ": id " + id + ", balance " + balance);
    }
    public static class Account {
        final long id, balance;
        public Account(long id, long balance) {
            this.id = id;
            report("constructor hands out this");
            this.balance = balance;
        }
        public void report(String how) { audit(how, id, balance); }
    }
    static class Savings extends Account {
        final long limit;
        Savings(long id, long balance, long limit) { super(id, balance); this.limit = limit; }
        @Override public void report(String how) { System.out.println("subclass, set after super(): limit " + limit); }
    }
    static class Early extends Account {
        final long limit;
        Early(long id, long balance, long limit) { this.limit = limit; super(id, balance); }
        @Override public void report(String how) { System.out.println("subclass, set before super(): limit " + limit); }
    }
    public static void main(String[] args) {
        var a = new Account(1001, 10_000);
        a.report("one line later");
        new Savings(1002, 10_000, 5_000);
        new Early(1003, 10_000, 5_000);
    }
}
