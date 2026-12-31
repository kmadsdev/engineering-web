"""One cache layer, a hundred threads that ask for the same page at the same moment. The server works or fails."""
import threading
import time
from concurrent.futures import Future

CROWD = 100


class Server:
    """Answers only when `ready` says that the crowd is in, so the hundred visits really overlap."""
    def __init__(self, works):
        self.works, self.calls, self.lock, self.ready = works, 0, threading.Lock(), lambda: True

    def __call__(self, ticket, path):
        with self.lock:
            self.calls += 1
        end = time.monotonic() + 20
        while not self.ready():
            if time.monotonic() > end:
                raise SystemExit("the crowd never came")
            time.sleep(.001)
        if not self.works:
            raise ConnectionError("error 503")
        return f"page of {path}"


def cache(inner):                                    # the one of step 3
    kept = {}
    def layer(ticket, path):
        if path not in kept:
            kept[path] = inner(ticket, path)
        return kept[path]
    return layer


def cache_with_lock(inner):                          # one at a time for each path
    kept, locks, guard = {}, {}, threading.Lock()
    def layer(ticket, path):
        with guard:
            lock = locks.setdefault(path, threading.Lock())
        with lock:
            if path not in kept:                     # look again: somebody may have been faster
                kept[path] = inner(ticket, path)
            return kept[path]
    return layer


def cache_shared(inner):                             # the first one asks, all others get the same result
    kept, running, guard = {}, {}, threading.Lock()
    def layer(ticket, path):
        with guard:
            layer.inside += 1
            if path in kept:
                return kept[path]
            first = path not in running
            answer = running.setdefault(path, Future())
        if not first:
            return answer.result()                   # waits, and raises the first one's error too
        try:
            page = inner(ticket, path)
        except BaseException as error:
            with guard:
                del running[path]                    # a failure isn't kept: the next visit may try again
            answer.set_exception(error)
            raise
        with guard:
            kept[path] = page
            del running[path]
        answer.set_result(page)
        return page
    layer.inside = 0
    return layer


def rush(title, wrap, works):
    server = Server(works)
    call, results = wrap(server), []
    if wrap is cache:
        server.ready = lambda: server.calls == CROWD
    if wrap is cache_shared:
        server.ready = lambda: call.inside == CROWD

    def visit():
        try:
            results.append(call("gaspar", "/fatou/today"))
        except ConnectionError:
            results.append(None)
    threads = [threading.Thread(target=visit) for _ in range(CROWD)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    pages = sum(result is not None for result in results)
    print(f"{title:16} server {'works' if works else 'fails'}: {pages:3} pages, {len(results) - pages:3} errors, asked {server.calls:3} times")


if __name__ == "__main__":
    for works in (True, False):
        for title, wrap in (("cache of step 3", cache), ("one lock a path", cache_with_lock), ("shared answer", cache_shared)):
            rush(title, wrap, works)
