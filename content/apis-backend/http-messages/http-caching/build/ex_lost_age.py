"""Exercise 2: the edge forgets to say how old its copy is."""
from step1 import PATH, Clock, hms
from step3 import Cache, shop

class Silent(Cache):
    def get(self, path, headers={}):
        answer = super().get(path, headers)
        del answer.headers["Age"]
        return answer

def last_old_look(edge_kind):
    Clock.now = 12 * 3600 - 19                      # 11:59:41, the edge gets its copy
    origin, _, _, _ = shop()
    edge = edge_kind(origin, "edge")
    samu = Cache(edge, "Samu")
    edge.get(PATH)
    Clock.now = 12 * 3600
    origin.version, origin.price = 18, 5900
    last = None
    for second in range(10, 200):                   # Samu looks every second from 12:00:10 on
        Clock.now = 12 * 3600 + second
        if "6500" in samu.get(PATH).body:
            last = Clock.now
    return hms(last)

if __name__ == "__main__":
    print("with Age    ", last_old_look(Cache))
    print("without Age ", last_old_look(Silent))
