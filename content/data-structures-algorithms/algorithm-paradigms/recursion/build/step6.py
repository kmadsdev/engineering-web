# Real folders, and a link that leads back up. python3 step6.py, or python3 step6.py FOLDER for one of yours
import os, sys, tempfile
from step1 import ZOO

def count(folder):
    total = 0
    for entry in os.scandir(folder):
        total += count(entry.path) if entry.is_dir() else 1
    return total

def count_safe(folder, waiting=()):     # waiting: the folders whose calls are still open
    status = os.stat(folder)
    me = (status.st_dev, status.st_ino) # which disk, which folder on it: the same by every path
    if me in waiting:
        return 0                        # already being counted further up
    total = 0
    for entry in os.scandir(folder):
        total += count_safe(entry.path, waiting + (me,)) if entry.is_dir() else 1
    return total

def build(place, path):                 # the zoo as folders, one empty file per animal
    os.mkdir(path)
    if isinstance(place, int):
        for number in range(place):
            open(os.path.join(path, f"{number + 1}.jpg"), "w").close()
    else:
        for name, inner in place.items():
            build(inner, os.path.join(path, name))

if __name__ == "__main__":
    if sys.argv[1:]:
        sys.exit(print(count_safe(sys.argv[1]), "files"))
    with tempfile.TemporaryDirectory() as home:
        zoo = os.path.join(os.path.realpath(home), "zoo")
        build(ZOO, zoo)
        print("without a link:", count(zoo), "photos")
        os.symlink(zoo, os.path.join(zoo, "reptiles", "tortoises", "all"))
        print("with the link zoo/reptiles/tortoises/all -> zoo")
        try:
            print("count:", count(zoo))
        except (OSError, RecursionError) as error:
            path = getattr(error, "filename", "") or ""
            print("count:", type(error).__name__, getattr(error, "strerror", error), "- the path has", path.count("/all"), "times /all")
        print("count_safe:", count_safe(zoo), "photos")
        print("os.walk with followlinks=True:", sum(len(files) for _, _, files in os.walk(zoo, followlinks=True)), "photos")
