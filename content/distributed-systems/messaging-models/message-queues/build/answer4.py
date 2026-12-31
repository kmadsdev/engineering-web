# Exercise 4: two mails for one receipt. A mail server that knows the number of the order sends one.
class MailServer:
    def __init__(self):
        self.sent, self.letters = set(), 0

    def send(self, key, text):
        if key not in self.sent:                      # looking and writing are one step in here
            self.sent.add(key)
            self.letters += 1

if __name__ == "__main__":
    for keys in (("tag 1", "tag 2"), ("receipt 7001", "receipt 7001")):
        server = MailServer()
        for key in keys:
            server.send(key, "your receipt")
        print(f"keys {keys}: {server.letters} mail(s)")
