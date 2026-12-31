// What java.util.Stack inherits, and what that allows.
import java.lang.reflect.*;
import java.util.*;

public class OpenStack {
    static long own(Class<?> c) { return Arrays.stream(c.getDeclaredMethods()).filter(m -> Modifier.isPublic(m.getModifiers()) && !m.isBridge()).count(); }
    static long all(Class<?> c) { return Arrays.stream(c.getMethods()).filter(m -> m.getDeclaringClass() != Object.class && !Modifier.isStatic(m.getModifiers()) && !m.isBridge()).count(); }

    public static void main(String[] args) {
        System.out.println("Java " + Runtime.version().feature());
        StringBuilder chain = new StringBuilder("Stack");
        for (Class<?> c = Stack.class.getSuperclass(); c != null; c = c.getSuperclass()) chain.append(" > ").append(c.getSimpleName());
        System.out.println(chain);
        System.out.println("public methods: written in Stack " + own(Stack.class) + ", callable on a stack " + all(Stack.class));

        Stack<String> stack = new Stack<>();
        for (String s : List.of("bottom", "middle", "top")) stack.push(s);
        stack.add(0, "slipped under");
        stack.remove(2);
        System.out.println("add(0, ...) and remove(2): " + stack);
        stack.addFirst("since Java 21");
        System.out.println("addFirst(...):             " + stack);

        Deque<String> deque = new ArrayDeque<>();
        for (String s : List.of("bottom", "middle", "top")) deque.push(s);
        deque.addLast("slipped under");
        System.out.println("ArrayDeque, addLast(...):  " + deque);
    }
}
