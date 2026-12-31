"""Step 3: don't take apart what is in order already."""
import step1
import step2

def next_run(photos, start):
    """The sorted piece that begins at start, and the place behind it."""
    if start + 1 == len(photos):
        return photos[start:], start + 1
    rising = step1.may_go_first(photos[start], photos[start + 1])
    end = start + 2
    while end < len(photos) and step1.may_go_first(photos[end - 1], photos[end]) == rising:
        end += 1
    run = photos[start:end]
    return (run if rising else run[::-1]), end     # a falling piece is turned around

def find_runs(photos):
    runs, start = [], 0
    while start < len(photos):
        run, start = next_run(photos, start)
        runs.append(run)
    return runs

def sort(photos):
    piles = find_runs(photos)
    while len(piles) > 1:
        piles = step2.one_round(piles)
    return piles[0] if piles else []

def shoebox(films=25, length=32, cameras=3):
    """The film that was finished last lies on top. With several cameras the films overlap."""
    return [((films - f) * length + cameras * p, f"film {f + 1}") for f in range(films) for p in range(length)]

if __name__ == "__main__":
    print("eight photos:", step2.show(find_runs(step2.EIGHT)))
    box = shoebox()
    print(len(box), "photos lie in", len(find_runs(box)), "sorted pieces")
    for name, way in (("from single photos", step2.sort), ("from the pieces", sort)):
        step1.looks = 0
        way(box)
        print(f"{name:19} {step1.looks:5,} looks")
