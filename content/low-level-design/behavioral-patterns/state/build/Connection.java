// Connection.java: the same machine as types. A forgotten square doesn't compile. Needs Java 21 or later.
import java.util.Scanner;

public class Connection {
    sealed interface State permits Off, Opening, Open, Closing, Waiting {}
    record Off() implements State {}
    record Opening(int failed) implements State {}
    record Open() implements State {}
    record Closing() implements State {}
    record Waiting(int failed) implements State {}

    enum Event { OPEN, READY, CLOSE, LOST, BYE, TIMER }
    record Step(State next, String action) {}

    static Step handle(State state, Event event) {
        return switch (state) {
            case Off s -> switch (event) {
                case OPEN -> new Step(new Opening(0), "dial");
                case READY, CLOSE, LOST, BYE, TIMER -> stay(s);
            };
            case Opening s -> switch (event) {
                case READY -> new Step(new Open(), "show");
                case CLOSE -> new Step(new Closing(), "say bye");
                case LOST, TIMER -> waiting(s.failed() + 1, "");
                case BYE -> new Step(new Off(), "show busy");
                case OPEN -> stay(s);
            };
            case Open s -> switch (event) {
                case CLOSE -> new Step(new Closing(), "hide, say bye");
                case LOST -> waiting(1, "hide, ");
                case BYE -> new Step(new Off(), "hide");
                case OPEN, READY, TIMER -> stay(s);
            };
            case Closing s -> switch (event) {
                case LOST, BYE, TIMER -> new Step(new Off(), "");
                case OPEN, READY, CLOSE -> stay(s);
            };
            case Waiting s -> switch (event) {
                case OPEN, TIMER -> new Step(new Opening(s.failed()), "dial");
                case CLOSE -> new Step(new Off(), "stop");
                case READY, LOST, BYE -> stay(s);
            };
        };
    }

    static Step stay(State s) { return new Step(s, ""); }

    static Step waiting(int failed, String before) {
        return new Step(new Waiting(failed), before + "wait " + (failed > 3 ? 8 : 1 << failed - 1) + " s");
    }

    public static void main(String[] args) {                  // one row of events per line
        var in = new Scanner(System.in);
        var out = new StringBuilder();
        while (in.hasNextLine()) {
            State state = new Off();
            for (String word : in.nextLine().split(" ")) {
                Step step = handle(state, Event.valueOf(word.toUpperCase()));
                state = step.next();
                out.append(state.getClass().getSimpleName().toUpperCase()).append(' ').append(step.action()).append(';');
            }
            out.append('\n');
        }
        System.out.print(out);
    }
}
