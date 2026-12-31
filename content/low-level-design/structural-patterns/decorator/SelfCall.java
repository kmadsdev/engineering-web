import java.lang.reflect.*;

/** A layer made by the language itself. The inner call goes past it. Run: java SelfCall.java */
public class SelfCall {
    interface Album {
        void add(String photo);
        void addAll(String... photos);
    }

    static class Plain implements Album {
        public void add(String photo) { System.out.println("      stored " + photo); }
        public void addAll(String... photos) { for (String photo : photos) this.add(photo); }
    }

    /** The same work, but the inner call goes to a second object, through its layer. */
    static class Split implements Album {
        final Album one;
        Split(Album one) { this.one = one; }
        public void add(String photo) { one.add(photo); }
        public void addAll(String... photos) { for (String photo : photos) one.add(photo); }
    }

    /** Puts "begin" and "commit" around add, and around nothing else. */
    static Album withTransaction(Album inner) {
        InvocationHandler layer = (proxy, method, args) -> {
            boolean mine = method.getName().equals("add");
            if (mine) System.out.println("    begin");
            try {
                Object result = method.invoke(inner, args);
                if (mine) System.out.println("    commit");
                return result;
            } catch (InvocationTargetException wrapped) {
                if (mine) System.out.println("    rollback");
                throw wrapped.getCause();
            }
        };
        return (Album) Proxy.newProxyInstance(Album.class.getClassLoader(), new Class<?>[] {Album.class}, layer);
    }

    public static void main(String[] args) {
        Album album = withTransaction(new Plain());
        System.out.println("add from outside");
        album.add("snow");
        System.out.println("addAll from outside, it calls this.add");
        album.addAll("sled", "boots");
        System.out.println("addAll in an object of its own");
        new Split(album).addAll("sled", "boots");
    }
}
