"""The mistake of 2026 in small: a layer that signs the function up, above or below the login check."""
pages = {}


def route(path):
    def sign_up(view):
        pages[path] = view          # it stores exactly the function that it gets ...
        return view                 # ... and gives the same one back
    return sign_up


def login_required(view):
    def layer(ticket):
        return view(ticket) if ticket == "gaspar" else "302 please log in"
    return layer


@route("/today")
@login_required
def today(ticket):
    return "200 today"


@login_required
@route("/notes")
def notes(ticket):
    return "200 all notes"


for path, view in pages.items():
    print(f"{path:10} stored: {view.__name__:8}  a stranger gets: {view(None)}")
print("called by its name in the file, notes says:", notes(None))
