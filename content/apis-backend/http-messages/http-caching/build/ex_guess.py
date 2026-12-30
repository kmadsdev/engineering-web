"""Exercise 4: nobody said how long. Guess like Chromium: a tenth of the time since the last change."""
from step1 import Answer
from step4 import Cache

DAY = 86400

class Guessing(Cache):
    def lifetime(self, answer):
        head = answer.headers
        if "Cache-Control" in head:
            return super().lifetime(answer)
        if "Last-Modified" in head and answer.status in (200, 203, 206):
            return max(0, head["Date"] - head["Last-Modified"]) / 10
        return float("inf") if answer.status in (300, 301, 308, 410) else 0

if __name__ == "__main__":
    browser = Guessing(None, "browser", False)
    for name, status, head in (("page, changed 10 days ago", 200, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("page, changed 5 minutes ago", 200, {"Date": 20 * DAY, "Last-Modified": 20 * DAY - 300}),
                               ("page without any date", 200, {"Date": 20 * DAY}),
                               ("301, changed 10 days ago", 301, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("404, changed 10 days ago", 404, {"Date": 20 * DAY, "Last-Modified": 10 * DAY}),
                               ("301 with max-age=60", 301, {"Date": 20 * DAY, "Cache-Control": "max-age=60"})):
        life = browser.lifetime(Answer(status, head))
        print("%-28s %s" % (name, "kept without end" if life == float("inf") else "kept for %s s" % format(round(life), ",")))
