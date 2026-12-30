"""The questions of this page, put to a real ORM: Django with SQLite in memory. Needs Django. Run it alone: python3 real.py"""
import gc, statistics, sys, time
try:
    import django
except ImportError:
    sys.exit(print("real.py needs Django, which is not installed for this Python"))
from django.conf import settings
settings.configure(DATABASES={"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": ":memory:"}}, DEFAULT_AUTO_FIELD="django.db.models.BigAutoField")
django.setup()
from django.db import connection, models
from django.test.utils import CaptureQueriesContext

class Customer(models.Model):
    name = models.TextField()
    class Meta: app_label = "shop"

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    address, status, version = models.TextField(), models.TextField(), models.IntegerField()
    class Meta: app_label = "shop"

with connection.schema_editor() as editor:
    editor.create_model(Customer)
    editor.create_model(Order)
Customer.objects.bulk_create(Customer(name=f"Customer {i}") for i in range(40))
Order.objects.bulk_create(Order(customer_id=i % 40 + 1, address="Mill Lane 4", status="open" if i < 100 else "packed", version=3) for i in range(10000))
print("Django", django.get_version())
waiting = Order.objects.filter(status="open")
for name, query in (("nothing said", waiting), ("prefetch_related", waiting.prefetch_related("customer")), ("select_related", waiting.select_related("customer"))):
    with CaptureQueriesContext(connection) as log:
        names = [order.customer.name for order in query]
    print(f"{name:17} {len(log):3} statements for {len(names)} orders of 40 customers")
visitor = "' OR 1=1 --"
glued = Order.objects.raw(f"SELECT * FROM shop_order WHERE address = '{visitor}'")
apart = Order.objects.raw("SELECT * FROM shop_order WHERE address = %s", [visitor])
print("raw(), glued into the text:", len(list(glued)), "orders | as a parameter:", len(list(apart)), "orders")
try:
    list(Order.objects.order_by("id; DROP TABLE shop_order"))
except Exception as error:
    print("order_by() with a stranger's text:", type(error).__name__)
print("order 17 twice: same object", Order.objects.get(id=17) is Order.objects.get(id=17))
order = Order.objects.get(id=17)
order.status = "packed"
with CaptureQueriesContext(connection) as log:
    order.save()
print("save():", log[0]["sql"])
for name, way in (("tuples", lambda: list(Order.objects.values_list())), ("objects", lambda: list(Order.objects.all()))):
    times = []
    for _ in range(12):
        gc.collect()
        start = time.perf_counter()
        kept = way()
        times.append(time.perf_counter() - start)
        assert len(kept) == 10000
        del kept
    print(f"10,000 orders as {name:8} {statistics.median(times) * 1e6 / 10000:5.1f} us each")
