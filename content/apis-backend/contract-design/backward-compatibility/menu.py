# The blackboard of Level 1: six readers, three improvements. Run: python3 menu.py
OLD = [("Lentil soup", "green"), ("Goulash", None), ("Plum cake", "green")]
READERS = {                                                                  # what each one takes from a board
    "Mrs. Abel": lambda b: b[1][0],                                          # the second line, the main dish
    "Finn": lambda b: sorted(d for d, dot in b if dot),                      # no dot is meat, any dot is without
    "helper": lambda b: f"{len(b)} plates",
    "Dilnoza": lambda b: "listed" if len(b) == 3 and all(c in (None, "green") for _, c in b) else "app says no",
    "Lorenz": lambda b: b[-1][0],                                            # the last line, the dessert
    "tourist": lambda b: sorted(d for d, dot in b if dot == "green")}
def right(name, board):                                                      # what each one came for
    dishes = [(d, c) for d, c in board if not d.startswith("We close")]
    green = sorted(d for d, c in dishes if c == "green")
    main = next(d for d, c in dishes if c != "green")
    return {"Mrs. Abel": main, "Finn": green, "helper": f"{len(dishes)} plates", "Dilnoza": "listed",
            "Lorenz": "Plum cake", "tourist": green}[name]
def line(board): return board + [("We close at two", None)]
def dot(board): return [("Baked trout", "yellow") if d == "Goulash" else (d, c) for d, c in board]
def az(board): return sorted(board, key=lambda x: x[0])
BOARDS = {"Monday": OLD, "extra line": line(OLD), "yellow dot": dot(OLD), "A to Z": az(OLD), "all three": az(dot(line(OLD)))}
if __name__ == "__main__":
    for name, board in BOARDS.items(): print(f"{name:11}", " | ".join(d + (f" ({c})" if c else "") for d, c in board))
    print(f"\n{'':10}" + "".join(f"{b:>13}" for b in BOARDS))
    for who, read in READERS.items():
        print(f"{who:10}" + "".join(f"{'fine' if read(b) == right(who, b) else 'wrong':>13}" for b in BOARDS.values()))
    wrong = [w for w, read in READERS.items() if read(BOARDS["all three"]) != right(w, BOARDS["all three"])]
    print("\nall three:", len(wrong), "of 6 go wrong")
    assert len(wrong) == 5
