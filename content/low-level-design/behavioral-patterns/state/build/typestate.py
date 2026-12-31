# typestate.py: each state is its own type, and only Open has a picture. Two mistakes, and who finds them.
import sys, tempfile
import java

TYPES = '''
public class Typestate {
    static class Off { Opening open() { return new Opening(); } }
    static class Opening { Open ready() { return new Open(); } Closing close() { return new Closing(); } }
    static class Open { String picture() { return "picture"; } Closing close() { return new Closing(); } }
    static class Closing { Off bye() { return new Off(); } }

    public static void main(String[] args) {
        Opening opening = new Off().open();
LINES
    }
}
'''
WRONG = {"early": "        System.out.println(opening.picture());",
         "late": "        Open open = opening.ready();\n        Closing closing = open.close();\n"
                 "        System.out.println(\"after close: \" + open.picture());"}

if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) == 2 else ""
    if which not in WRONG:
        sys.exit("python3 typestate.py early, or python3 typestate.py late")
    with tempfile.TemporaryDirectory() as folder:
        said = java.compile_java(TYPES.replace("LINES", WRONG[which]), folder, "Typestate")
        print(said.rstrip() if said else java.run_java(folder, [], "Typestate")[0])
