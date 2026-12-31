# Mass assignment: a form writes every field that it names. The names are invented, GitHub didn't publish the request.
from urllib.parse import parse_qsl

class PublicKey:
    def __init__(self, user_id):
        self.user_id, self.title, self.key = user_id, "", ""

def update_all(record, form):
    for name, value in form.items():
        setattr(record, name, value)            # whatever the form says

def update_allowed(record, form):
    for name in ("title", "key"):               # the fields that a user may change
        if name in form:
            setattr(record, name, form[name])

body = "title=laptop&key=ssh-rsa+AAAAB3Nza&user_id=4223"
for update in (update_all, update_allowed):
    record = PublicKey(user_id="1001")
    update(record, dict(parse_qsl(body)))
    print(f"{update.__name__:15} the key now belongs to user {record.user_id}")
