"""Fastify's two readers of one Content-Type, rewritten from its files in Python. Run: python3 two_readers.py"""
import re

def parser_takes_json(value, tab_ends_it):                               # contentTypeParser.js, getParser
    low, json = value.lower(), "application/json"
    ends = ";" + " " + ("\t" if tab_ends_it else "")
    return low.startswith(json) and (len(low) == len(json) or low[len(json)] in ends)

def parser_584(value, _):                                                 # content-type.js, new in 5.7.2, as in 5.8.4
    kind, _, subtype = value.split(";")[0].partition("/")
    return kind.lstrip().lower() == "application" and subtype.rstrip().lower() == "json"

def check_530(value):                                                    # validation.js in 5.3.0
    return value.split(";")[0] == "application/json"

def check_532(value):                                                    # validation.js in 5.3.2 to 5.8.4
    return re.split("[ ;]", value)[0].strip().lower() == "application/json"

VERSIONS = {"5.3.0": (check_530, False), "5.3.2": (check_532, False), "5.7.1": (check_532, True), "5.8.4": (check_532, None)}

def result(value, check, tab):
    if not (parser_584 if tab is None else parser_takes_json)(value, tab):
        return "refused, 415"
    return "read and checked" if check(value) else "READ, NOT CHECKED"

if __name__ == "__main__":
    print(f"{'Content-Type':34}" + "".join(f"{v:>20}" for v in VERSIONS))
    for value in ("application/json", "application/json; charset=utf-8", "Application/JSON", "application/json ;charset=utf-8", "application/json\ta", " application/json", "text/plain-json"):
        print(f"{value!r:34}" + "".join(f"{result(value, *v):>20}" for v in VERSIONS.values()))
    assert result("Application/JSON", *VERSIONS["5.3.0"]) == result("application/json\ta", *VERSIONS["5.7.1"]) == result(" application/json", *VERSIONS["5.8.4"]) == "READ, NOT CHECKED"
