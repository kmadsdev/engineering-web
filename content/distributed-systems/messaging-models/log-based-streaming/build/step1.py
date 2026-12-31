# Step 1: a log is a file that grows at its end. Every line gets the next number, and no line is ever changed.
import os, struct, tempfile
HEAD = struct.Struct(">QI")                        # the number of the line (8 bytes), the length of its text (4 bytes)

class Log:
    def __init__(self, path, first=0):
        self.path, self.next, end = path, first, 0
        open(path, "ab").close()
        for number, text, end in self.scan():      # read once to find out where the book ends
            self.next = number + 1
        os.truncate(path, end)                     # half a line at the end, left by a crash, goes away

    def scan(self, position=0):                    # gives number, text and the position behind the line
        with open(self.path, "rb") as f:
            f.seek(position)
            while len(head := f.read(HEAD.size)) == HEAD.size:
                number, length = HEAD.unpack(head)
                text = f.read(length)
                if len(text) < length:
                    return
                position += HEAD.size + length
                yield number, text.decode(), position

    def append(self, text):
        data = text.encode()
        with open(self.path, "ab") as f:           # "a" = append: the file can only grow at its end
            f.write(HEAD.pack(self.next, len(data)) + data)
        self.next += 1
        return self.next - 1

EVENTS = {812: "port left Bergen", 813: "crew Maja fever", 814: "fuel +40", 817: "fuel -6", 819: "port back in Bergen",
          821: "crew M~~~ ~~~~~", 825: "fuel -7", 830: "crew Maja well", 833: "storm 9", 838: "fuel -8",
          845: "crew Mikkel broken-arm", 849: "fuel -5", 851: "port back in Bergen"}

def week():                                        # 40 lines, eight a day from Monday to Friday
    return [EVENTS.get(number, "watch all quiet") for number in range(812, 852)]

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        book = Log(folder + "/812.log", first=812)
        for text in week()[:3]:
            print("Osman writes line", book.append(text), "=", text)
        data = open(book.path, "rb").read()
        print("the file has", len(data), "bytes, and its last 20 are", data[-20:].hex(" "))
        again = Log(book.path)                     # another program opens the same file
        print("opened again, the next line will be", again.next)
