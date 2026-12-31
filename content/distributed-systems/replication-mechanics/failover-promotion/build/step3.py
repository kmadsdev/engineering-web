# Step 3: every message carries an epoch. Whoever has seen epoch 2 takes nothing from epoch 1, and tells it so.
from step2 import CutNight

class EpochNight(CutNight):
    def accepts(self, t, server, who):
        newest = max(s.epoch for s in (self.L, self.F1, self.F2) if self.reachable(s))
        if server is self.L and self.reachable(server) and server.epoch < newest and server.on:
            server.on = False; self.say(t, f"L comes back with epoch {server.epoch} and hears of epoch {newest}. It takes no more writes")
        return super().accepts(t, server, who)

if __name__ == "__main__":
    night = EpochNight().run(); print()
    assert len(night.check()) == 2 + 34
