"""Exercise 2: a cache that also keeps failures. Which numbers of the survey move?"""
from step2 import Failed
from step3 import LAYERS, ORDER
from step4 import report, survey


def cache_everything(inner, world):
    kept = {}

    def layer(ticket, path):
        if path not in kept:
            try:
                kept[path] = inner(ticket, path)
            except Failed as error:
                kept[path] = error
        if isinstance(kept[path], Exception):
            raise kept[path]
        return kept[path]
    return layer


if __name__ == "__main__":
    found = survey(ORDER, dict(LAYERS, cache=cache_everything))
    report(found)
    for order, kept in found.items():
        if kept["recovers"]:
            assert order.index("cache") < order.index("retry") < order.index("limit")
