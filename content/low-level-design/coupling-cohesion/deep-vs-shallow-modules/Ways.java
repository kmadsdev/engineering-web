// Six ways to read the lines of a text file in Java. Started by ways.py: java Ways.java NAME FILE
import java.io.*;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;

class Ways {
    static List<String> all(BufferedReader reader) throws IOException {
        List<String> lines = new ArrayList<>();
        for (String line; (line = reader.readLine()) != null; ) lines.add(line);
        return lines;
    }

    static List<String> read(String way, String path) throws IOException {
        switch (way) {
            case "nested":
                try (var reader = new BufferedReader(new InputStreamReader(new FileInputStream(path)))) { return all(reader); }
            case "newBufferedReader":
                try (var reader = Files.newBufferedReader(Path.of(path))) { return all(reader); }
            case "lines":
                try (var lines = Files.lines(Path.of(path))) { return lines.toList(); }
            case "readAllLines":
                return Files.readAllLines(Path.of(path));
            case "readString":
                return Files.readString(Path.of(path)).lines().toList();
            case "Scanner":
                try (var scanner = new Scanner(new File(path))) {
                    List<String> lines = new ArrayList<>();
                    while (scanner.hasNextLine()) lines.add(scanner.nextLine());
                    return lines;
                }
            default: throw new IllegalArgumentException(way);
        }
    }

    public static void main(String[] args) throws IOException {
        var out = new PrintStream(new FileOutputStream(FileDescriptor.out), true, StandardCharsets.UTF_8);
        for (int i = 1; i < args.length; i++)
            for (String way : args[0].split(","))
                out.println(way + "\t" + String.join("|", read(way, args[i])));
    }
}
