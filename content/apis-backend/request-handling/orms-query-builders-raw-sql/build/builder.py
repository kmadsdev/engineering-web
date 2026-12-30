# A query builder in 25 lines, and why it is safer than gluing text.   python3 builder.py
from step1 import Db

class Query:
    def __init__(self, table, columns):
        self.table, self.columns, self.wheres, self.values, self.sort = table, columns, [], [], ""
    def check(self, column):                     # a name can't be a parameter, so it must be on the list
        if column not in self.columns:
            raise ValueError(f"no column {column!r} in {self.table}")
        return column
    def where(self, column, value):              # the value travels apart from the text
        self.wheres.append(self.check(column) + " = ?")
        self.values.append(value)
        return self
    def order_by(self, column):
        self.sort = " ORDER BY " + self.check(column)
        return self
    def sql(self):
        where = " WHERE " + " AND ".join(self.wheres) if self.wheres else ""
        return f"SELECT {', '.join(self.columns)} FROM {self.table}{where}{self.sort}"

def search(filters, sort="id"):                  # the search form of the office: any mix of fields
    query = Query("orders", ("id", "customer_id", "address", "status")).order_by(sort)
    for column, value in filters.items():
        query.where(column, value)
    return query

if __name__ == "__main__":
    db = Db()
    for filters in ({}, {"status": "open"}, {"status": "open", "customer_id": 17}, {"address": "' OR 1=1 --"}):
        query = search(filters)
        print(len(db.run(query.sql(), *query.values).fetchall()), "rows:", query.sql().split("orders", 1)[1].strip(), query.values)
    glued = f"SELECT id FROM orders WHERE address = '{filters['address']}'"
    print(len(db.run(glued).fetchall()), "rows from glued text:", glued[22:])
    try:
        search({}, sort="id; DROP TABLE orders")
    except ValueError as error:
        print("refused:", error)
