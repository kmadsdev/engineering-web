# Ana posts, Lua posts, Rui opens his feed. Run: python3 slow.py
from feed_model import READ     # name, kind, ms, CPU of each step
def t(ms): return f"20:00:{ms / 1000:06.3f}"
rows, x = [(0, "Ana taps Post, her photo is uploaded already")], 0
def add(ms, what):
    global x
    x += ms; rows.append((x, what))
add(11.5, "her phone's request reaches the front door")
add(0.6 + 1.9 + 5.0, "commit: the post and the job 'tell her followers' are stored")
add(11.5, "Ana sees her photo: 30.5 ms")
x = 19.0
add(300.0, "a worker takes the job, after 300 ms in the queue")
add(0.75, "it has read her 200 followers with a tray")
add(1.25, "her number lies in 200 trays, also in Rui's")
x = 2000.0; rows.append((x, "Lua taps Post"))
add(19.0, "commit: her post and a job are stored")
add(300.0, "a worker takes the job")
add(1.0, "her number is on her own wall: 1 note, not 20 million")
x = 4000.0; rows.append((x, "Rui opens his feed"))
for name, kind, ms, cpu in READ: add(ms, name)
if __name__ == "__main__":
    for ms, what in rows: print(t(ms), what)
    assert abs(rows[-1][0] - 4046.57) < 1e-6 and abs(rows[7][0] - 2000) < 1e-6 and abs(rows[6][0] - 321) < 1e-6
