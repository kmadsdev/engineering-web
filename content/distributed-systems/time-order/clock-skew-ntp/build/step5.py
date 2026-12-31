# Step 5: four servers, one of them lies. The client believes what more than half of them can agree on.
from step2 import ask, serve

USNO_JUMP = -378_691_200                              # 4,383 days back, as on November 19, 2012

def select(answers):                                  # {name: (offset, delay)}
    spans = {name: (o - d / 2, o + d / 2) for name, (o, d) in answers.items()}
    best = []
    for low, _ in spans.values():                     # the best overlap begins where some span begins
        inside = [name for name, (a, b) in spans.items() if a <= low <= b]
        if len(inside) > len(best): best = inside
    if 2 * len(best) <= len(spans): return None, []
    return max(spans[n][0] for n in best), best

def survey(servers):
    answers = {name: ask(port) for name, port in servers.items()}
    for name, (offset, delay) in answers.items():
        print(f"  {name}: {offset:14,.1f} s, give or take {delay / 2:.1f}")
    _, believed = select(answers)
    print("  believed:", ", ".join(believed) if believed else "nobody, the clock isn't touched")

if __name__ == "__main__":
    survey({"North": serve(1.0, 0.9, 0.1, 0.3), "East ": serve(1.0, 0.4, 0.1, 0.4),
            "South": serve(1.0, 0.2, 0.1, 0.8), "Liar ": serve(1.0 + USNO_JUMP, 0.4, 0.1, 0.4)})
