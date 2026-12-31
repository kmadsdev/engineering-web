# Ten ways to read the lines of a UTF-8 text file: what each user has to know, and what each one does.
# python3 ways.py         counts the list below
# python3 ways.py test    runs all ten on nasty files (needs Java 18 or newer, and Node)
import io
import os
import pathlib
import subprocess
import sys
import tempfile

KINDS = "names", "values", "swaps", "order", "outcomes", "defaults"
WORK = ["runs the loop that fetches all pieces", "a line that crosses two pieces", "a letter that crosses two pieces",
        "bytes to letters", "cuts at both kinds of line end", "right at the last line", "closes the file itself",
        "little memory for a large file"]
# WORK is this page's own list, made for this one job. swaps: calls with two values that can be swapped.
# The path and a missing file are the same for all ten and aren't counted.
# Java 26 and Python 3.9 to 3.14: older Javas have one thing more to know, the encoding. done: the numbers of WORK.
WAYS = {
    "os.open, os.read, os.close": dict(names=["os.open", "os.O_RDONLY", "os.read", "os.close"],
        values=["os.O_RDONLY", "number of the open file, to read", "size of a piece", "the number again, to close"],
        swaps=["os.open", "os.read"], order=["close, also after an error"],
        outcomes=["an empty piece is the end", "a piece can be shorter than asked"], defaults=[], done=[]),
    "FileIO, BufferedReader, TextIOWrapper": dict(names=["FileIO", "BufferedReader", "TextIOWrapper"],
        values=["the file goes into the buffer", "the buffer goes into the text"],
        order=["which one goes into which", "close, also after an error"], outcomes=["each line keeps its line end"],
        defaults=["encoding, before Python 3.15"], done=[1, 2, 3, 4, 5, 6, 8]),
    "open": dict(names=["open"], values=[], order=["close, also after an error"],
        outcomes=["each line keeps its line end"], defaults=["encoding, before Python 3.15"], done=[1, 2, 3, 4, 5, 6, 8]),
    "Path.read_text, splitlines": dict(names=["Path", "read_text", "splitlines"], values=[], order=[],
        outcomes=["cuts at eight other characters too"],
        defaults=["encoding, before Python 3.15", "the whole file in memory"], done=[1, 2, 3, 4, 5, 6, 7]),
    "FileInputStream, ...Reader, BufferedReader": dict(
        names=["FileInputStream", "InputStreamReader", "BufferedReader", "readLine"],
        values=["the file goes into the reader", "the reader goes into the buffer"],
        order=["which one goes into which", "close, also after an error"], outcomes=["null is the end", "IOException"],
        defaults=[], done=[1, 2, 3, 4, 5, 6, 8]),
    "Files.newBufferedReader": dict(names=["Files.newBufferedReader", "Path.of", "readLine"], values=[],
        order=["close, also after an error"], outcomes=["null is the end", "IOException"], defaults=[],
        done=[1, 2, 3, 4, 5, 6, 8]),
    "Files.lines": dict(names=["Files.lines", "Path.of"], values=[], order=["close, also after an error"],
        outcomes=["IOException", "UncheckedIOException later on"], defaults=[], done=[1, 2, 3, 4, 5, 6, 8]),
    "Files.readAllLines": dict(names=["Files.readAllLines", "Path.of"], values=[], order=[], outcomes=["IOException"],
        defaults=["the whole file in memory"], done=[1, 2, 3, 4, 5, 6, 7]),
    "Scanner": dict(names=["Scanner", "File", "hasNextLine", "nextLine"], values=[],
        order=["ask hasNextLine first", "close, also after an error"],
        outcomes=["an exception for a missing file only: ask ioException()", "cuts at three other characters too"],
        defaults=[], done=[1, 2, 3, 4, 5, 6, 8]),
    "fs.readFileSync, split": dict(names=["readFileSync", "split"], values=["the line end"], order=[],
        outcomes=["one empty line too many at the end", "\\r stays"],
        defaults=["without \"utf8\" it's bytes", "the whole file in memory"], done=[1, 2, 3, 4, 7]),
}


def bill(way):
    return [len(WAYS[way].get(kind, [])) for kind in KINDS]


def python_ways(path):
    fd, naive = os.open(path, os.O_RDONLY), []
    while True:
        piece = os.read(fd, 16)
        if not piece:
            break
        naive += piece.decode(errors="replace").split("\n")
    os.close(fd)
    with io.TextIOWrapper(io.BufferedReader(io.FileIO(path)), encoding="utf-8") as file:
        nested = [line.rstrip("\n") for line in file]
    with open(path, encoding="utf-8") as file:
        plain = [line.rstrip("\n") for line in file]
    return [naive, nested, plain, pathlib.Path(path).read_text(encoding="utf-8").splitlines()]


def other_ways(paths):
    names = "nested,newBufferedReader,lines,readAllLines,Scanner"
    here = os.path.dirname(os.path.abspath(__file__))
    out = subprocess.run(["java", os.path.join(here, "Ways.java"), names, *paths], capture_output=True, check=True)
    rows = [line.split("\t")[1].split("|") for line in out.stdout.decode().removesuffix("\n").split("\n")]
    script = "for (const p of process.argv.slice(1)) console.log(JSON.stringify(fs.readFileSync(p,'utf8').split('\\n')))"
    node = subprocess.run(["node", "-e", script, *paths], capture_output=True, check=True)
    import json
    ends = [json.loads(line) for line in node.stdout.decode().removesuffix("\n").split("\n")]
    return [rows[i * 5:i * 5 + 5] + [ends[i]] for i in range(len(paths))]


FILES = [("a line across two pieces", "418 birthday cake by six\n305 taxi at nine\n", ["418 birthday cake by six", "305 taxi at nine"]),
         ("a letter across two pieces", "212 of the soup, crème\n" + "è" * 9 + "\n", ["212 of the soup, crème", "è" * 9]),
         ("line ends of Windows", "418 cake\r\n305 taxi\r\n", ["418 cake", "305 taxi"]),
         ("no line end at the end", "418 cake\n305 taxi", ["418 cake", "305 taxi"]),
         ("U+2028 inside a line", "418 cake\u2028by six\n", ["418 cake\u2028by six"])]


def test():
    with tempfile.TemporaryDirectory() as folder:
        paths = [os.path.join(folder, str(i)) for i in range(len(FILES))]
        for path, (_, text, _) in zip(paths, FILES):
            with open(path, "wb") as file:
                file.write(text.encode())
        others = other_ways(paths)
        print(f"{'':<43}" + "".join(f"{letter:>4}" for letter in "ABCDE"))
        table = [python_ways(path) + rest for path, rest in zip(paths, others)]
        for number, way in enumerate(WAYS):
            right = [table[i][number] == FILES[i][2] for i in range(len(FILES))]
            print(f"{way:<43}" + "".join(f"{'yes' if ok else '-':>4}" for ok in right))
        for letter, (what, _, _) in zip("ABCDE", FILES):
            print(f"{letter}: {what}")


if __name__ == "__main__":
    if sys.argv[1:] == ["test"]:
        test()
    elif sys.argv[1:]:
        sys.exit("python3 ways.py, or python3 ways.py test")
    else:
        # step 2 of the page counts the same three calls from their signatures: without the path, with the name O_RDONLY
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "build"))
        from step2 import count
        assert count([os.open, os.read, os.close])["must know"] - 1 + 1 == sum(bill("os.open, os.read, os.close")[:3])
        print(f"{'to know':<43}" + "".join(f"{kind:>10}" for kind in KINDS) + "   sum  done")
        for way in sorted(WAYS, key=lambda way: sum(bill(way))):
            print(f"{way:<43}" + "".join(f"{n:>10}" for n in bill(way)) + f"{sum(bill(way)):>6}{len(WAYS[way]['done']):>4}/8")
