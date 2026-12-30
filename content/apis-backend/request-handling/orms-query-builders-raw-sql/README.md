<!-- ENG-14.59 | deep | M -->
# ORMs, Query Builders & Raw SQL
`ENG-14.59` [Backend & APIs](../../README.md) › Server-Side Engineering › Request Handling · about 67 minutes

A program keeps its data in a database, and somebody has to carry it back and forth. An ORM is a helper who does that without being asked. A query builder is a form that you fill in, and SQL is going yourself. All three work, and each is the wrong choice for something. After this page you can say what `order.customer.name` really sends, find a page that sends 101 statements instead of 2, save a change without erasing somebody else's, and build a small ORM of your own.

**Needs**: nothing for Level 1. For Level 2 it helps to know [Connection Pooling](../../../data-storage/query-performance/connection-pooling/README.md). **Leads to**: [N+1 Queries](../../../data-storage/query-performance/n-plus-1-queries/README.md), [Unit of Work](../../../low-level-design/application-patterns/unit-of-work/README.md), [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), [Query Planner & Statistics](../../../data-storage/query-performance/query-planner-statistics/README.md), [SQL Injection](../../../security/web-vulnerabilities/sql-injection/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Museum Office & Cellar</a></td><td>Who walks when the curator asks for something</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Hundred & One Trips</a></td><td>How a helpful assistant turns one list into a lost morning</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Trips Instead</a></td><td>What changes when she says beforehand what she will need</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Pencil & Evening Round</a></td><td>Why a change that looks saved isn't saved yet</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Museum to a Web Shop</a></td><td>What Basil, the stairs and the pencil are in a computer</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Object Mapping -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Object Mapping</h3>
    <h8>From a row to a thing</h8></td>
    <td nowrap><code>OM-06</code></td><td><a href="#om-06">Object Mapping</a></td><td>What a class tells the ORM, and where rows and objects don't fit together</td></tr>
    <tr><td nowrap><code>OM-07</code></td><td><a href="#om-07">Session & Unit of Work</a></td><td>What lies on the desk during one request, and when it's filed</td></tr>
    <!-- Data Loading -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Data Loading</h3>
    <h8>What a dot costs</h8></td>
    <td nowrap><code>DL-08</code></td><td><a href="#dl-08">Lazy & Eager Loading</a></td><td>How 101 statements become 2, or 1</td></tr>
    <!-- Tools Compared -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tools Compared</h3>
    <h8>Form, plan and own walk</h8></td>
    <td nowrap><code>TC-09</code></td><td><a href="#tc-09">Query Builders</a></td><td>How a filter is added safely, and what can't be a parameter</td></tr>
    <tr><td nowrap><code>TC-10</code></td><td><a href="#tc-10">Raw SQL & Choosing a Tool</a></td><td>How plain SQL stays safe, and which of the three takes which work</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Order 17 on its way</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Session Timeline</a></td><td>Which lines of code send something, and when another change is noticed</td></tr>
    <tr><td nowrap><code>WI-12</code></td><td><a href="#wi-12">Statement on the Wire</a></td><td>Which bytes one dot sends, and where the value travels</td></tr>
    <!-- Data Loading -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Data Loading</h3>
    <h8>Trips, rows, columns</h8></td>
    <td nowrap><code>DL-13</code></td><td><a href="#dl-13">Round Trips & Distance</a></td><td>What 101, 2 and 1 statements cost at five distances</td></tr>
    <tr><td nowrap><code>DL-14</code></td><td><a href="#dl-14">Row Multiplication</a></td><td>Why a join of two lists is larger than both lists together</td></tr>
    <tr><td nowrap><code>DL-15</code></td><td><a href="#dl-15">Column Projection & Hydration</a></td><td>What 60 columns cost when the screen shows 5, and what an object costs</td></tr>
    <!-- Object Mapping -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Object Mapping</h3></td>
    <td nowrap><code>OM-16</code></td><td><a href="#om-16">Partial Updates & Version Columns</a></td><td>Which columns a save writes back, and who notices a second change</td></tr>
    <!-- In Production -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>In Production</h3>
    <h8>Pools, reports, budgets, migrations</h8></td>
    <td nowrap><code>PR-17</code></td><td><a href="#pr-17">Long Transactions & Pool Exhaustion</a></td><td>How one slow partner stops a service whose database is idle</td></tr>
    <tr><td nowrap><code>LI-18</code></td><td><a href="#li-18">Sets, Reports & Bulk Changes</a></td><td>The same report as objects, as groups and as one statement</td></tr>
    <tr><td nowrap><code>PR-19</code></td><td><a href="#pr-19">Statement Budgets & SQL Comments</a></td><td>How a team notices the 101st statement before its customers do</td></tr>
    <tr><td nowrap><code>PR-20</code></td><td><a href="#pr-20">Generated Migrations</a></td><td>What a tool writes when it compares classes with tables, and what it can't know</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost others</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Stack Overflow & Dapper, 2011</a></td><td>How a site found its ORM in the processor's time</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitLab's Statement Counter</a></td><td>Why their tests count twice instead of naming a number</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">GitHub, March 4, 2012</a></td><td>One extra field in a form, and a stranger's key in the Rails project</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A mini ORM</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">Objects, a Dot & a Map</a></td><td>Steps 1 and 2: 101 statements, and why the map alone doesn't save you</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Eager Loading, Flush & Budget</a></td><td>Steps 3 to 5: two trips, a save that notices others, a test that counts</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four programs and a sum, from easy to hard</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">Common Mistakes</a></td><td>What people get wrong, and what holds instead</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Formulas, Checklist & Glossary</a></td><td>Four sums, seven questions for a pull request, and the words of the page</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A museum with its office under the roof and its store in the cellar. No computer needed.

<a id="id-01"></a>
## `ID-01` Museum Office & Cellar
<!-- The Idea | A scene | Who walks when the curator asks for something -->
Thea is the curator of a small museum. Her desk stands under the roof, where the light is good. The paintings that aren't on show are in the cellar, and so are the drawers with the cards: one card for each painting, one for each painter.

![A storage vault of a museum. Framed paintings of different sizes hang close together on a tall metal grid, and more grids stand behind it like the pages of a book](./figures/vault.jpg)
*Figure 1: Paintings in a storage vault of the Benton Museum of Art. In Thea's museum the store lies 96 steps below her desk. Photo: Sdkb, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Benton_Museum_of_Art_collections_vault.jpg). Scaled down.*

Thea never goes down. She has Basil, and Basil is very helpful. She says what she wants, he takes the stairs, and two minutes later it lies on her desk.

![A house cut open. Thea sits at her desk in the office under the roof and asks for the 100 paintings of the exhibition. Basil is on a stair of 96 steps, and in the cellar stand drawers for the paintings, the painters and everything else](./figures/house.svg)
*Figure 2: Thea sees her desk and Basil's smile. She doesn't see the stairs.*

It's a good arrangement. Thea can think about paintings instead of drawers, and she doesn't have to know how the cellar is sorted. There's only one thing that nobody has told her: **what a question costs**. From her chair, a question that Basil can answer from the desk and a question that sends him down 96 steps sound the same.

<a id="id-02"></a>
## `ID-02` One Hundred & One Trips
<!-- The Idea |  | How a helpful assistant turns one list into a lost morning -->
Thea prepares an exhibition with 100 paintings, each by a different painter. She needs a list: title and name of the painter. At nine o'clock she asks for the 100 cards.

![Four pictures. At nine Thea asks for the 100 paintings, one trip. She takes the first card and asks who painted it, second trip. She asks the same for the second card, third trip. Past noon Basil brings the last name, after 101 trips](./figures/trips.svg)
*Figure 3: Nobody made a mistake that they could see. The list took 101 trips because the questions came one at a time.*

1. Basil goes down and brings the 100 cards. That's one trip.
2. On a painting's card stands only the *number* of its painter. The name is on another card, in the cellar.
3. Thea takes the first card: "Who painted this one?" Basil goes down and comes back with the name.
4. She takes the second card and asks again. And so on, a hundred times.

That makes 1 + 100 = 101 trips. At two minutes each, Basil spends 202 minutes on the stairs, and it's well past noon.

Each single answer came quickly, so there was no moment at which Thea could have said "this is slow". She only notices that lists take long. And Basil doesn't complain. He's helpful, and that's the problem: he did exactly what she asked, one question after the other.

<a id="id-03"></a>
## `ID-03` Two Trips Instead
<!-- The Idea |  | What changes when she says beforehand what she will need -->
The next day Thea says half a sentence more.

![Three pictures. Thea asks for the 100 paintings and says that she'll need the painters. Basil brings 100 cards and writes down the numbers of the painters. After the second trip he has all the names](./figures/one-go.svg)
*Figure 4: The same list and the same helper. Only the order was better.*

Basil brings the 100 cards, copies the painters' numbers onto one slip of paper, and goes down a second time with the whole slip. **Two trips, 4 minutes on the stairs.** In the cellar he still has to open a drawer for each painter, as he did before. What he saves is the way.

There's a third form. Basil could match the two drawers down there and write each painter's name next to the title before he comes up. That's one trip. It's the best way for a list like this one. If each painting had several restorers and several earlier owners, his sheet would grow long, because he'd have to write down every combination. Level 3 counts that.

<a id="id-04"></a>
## `ID-04` Pencil & Evening Round
<!-- The Idea |  | Why a change that looks saved isn't saved yet -->
Basil has more habits, and they're useful too:

- **The same card twice.** If Thea asks for painting 17 again, he doesn't go down. He points at the card on her desk. So there are never two cards 17 in front of her that say different things.
- **Pencil.** If she corrects something on a card, he says nothing. He'll take it down later.
- **The evening round.** At six he compares each card on the desk with how it looked when he brought it up. The changed ones he files in one go.

So "I've changed it" and "it's changed in the cellar" are two moments, with a whole day between them. One day it goes like this:

![Three pictures. In the morning Thea changes the place of painting 17 from store to hall with a pencil, while the card in the drawer says store and change number 3. At noon Odile from the workshop writes workshop on the card in the drawer, and its change number becomes 4. In the evening Basil finds change 4 where he had taken change 3, and files nothing](./figures/pencil.svg)
*Figure 5: The change number tells Basil that the card in the drawer isn't the one he brought up.*

Odile repairs paintings. Painting 17 has a crack, so she goes to the drawer herself and writes "workshop". Thea can't know that. In the evening Basil sees the number: he brought up change 3, and here lies change 4. He files nothing and tells Thea. She's annoyed, because she hears it at six and not at nine. But without the number he would have written "hall" over Odile's word, and a cracked painting would be hanging in the hall.

<a id="id-05"></a>
## `ID-05` From the Museum to a Web Shop
<!-- The Idea |  | What Basil, the stairs and the pencil are in a computer -->
Maré is a web shop. In its warehouse, a packer opens a page on a screen: the 100 orders that wait to be packed, with the name of each customer. The page is made by a program, and the orders lie in a **database**, a second program, usually on another computer, that keeps the shop's data.

![A packer opens a page. The page asks the ORM with a dot, and the ORM makes trips to the database. The page is Thea, the ORM is Basil, the database is the cellar](./figures/shop.svg)
*Figure 6: The page never talks to the database itself. It writes a dot, and the ORM decides whether that needs a trip.*

The programmer who wrote the page typed `order.customer.name`: "of this order, the customer, and of the customer, the name". It looks like reading a card that's on the desk. The second dot really is that. **The first one can be a trip to the cellar.** With 100 orders on the page, it's 100 trips.

The program that goes for you is called an **ORM**, short for object-relational mapper. There are two other ways to get at the data. You can fill in a printed form with fields to tick: which drawer, which condition, sorted by what. That's a **query builder**. Or you go down yourself, with a plan of the cellar in your hand, and you're allowed to do anything there. That's **SQL**, the language of the database.

| Word | In the museum | In plain words |
|---|---|---|
| **ORM** | Basil | a program that fetches and files the data for you, so that you only handle things such as "the order" |
| **Query builder** | the printed form | you say exactly what you want, and the form keeps you from writing nonsense |
| **SQL** | going down yourself, with the plan | the database's own language. It can do everything, and you write every word yourself |
| **Statement** | what Basil is told to get or to file | one sentence to the database |
| **Round trip** | down the 96 steps and up again | the way of one statement to the database and of its answer back |
| **Lazy loading** | "Who painted this one?", card by card | fetching something only when it's touched |
| **Eager loading** | "and I'll need the painters" | fetching it beforehand, together |
| **Flush** | the evening round | the moment at which collected changes are sent |
| **Version** | the change number on the card | a counter that shows that somebody else was here |

**Where the picture stops being true.** Basil needs two minutes, and a round trip between two computers in one building takes about half a thousandth of a second. So nobody feels one of them, and even 101 make only a twentieth of a second. The trouble starts when a page needs thousands of them, or when the database is far away. Not every helper of this kind is as tidy as Basil: some do put a second card 17 on the desk, and some file each change at once. Basil can only be on the stairs once, while a shop has many programs that go to the cellar at the same time. And a computer's "evening" comes after a few thousandths of a second, at the end of each **request**: a request is one page that somebody opens, or one button that they press. Two people meet in that gap much more rarely than Thea and Odile, and it still happens, because a shop has so many of these gaps.

**Where you've met it.** A list in an app that loads quickly, while the small pictures next to the names arrive one after the other. An online form that says at the very end that something on its first page was wrong. A shop's search page on which you tick size, color and price: behind it stands a form that is turned into one question.

**In one breath**: an ORM is a helper who runs to the cellar for you, and he's so quiet that you forget the stairs. So tell him beforehand everything that you'll need, and he goes twice instead of a hundred and one times. What you change is filed later, and a number on the card tells him if somebody else has changed it in between.

How does a program do all that with nothing but a dot, and when is the form or your own walk the better way?

# Level 2: How it works
The museum becomes Maré, a shop with a million orders a day. Thea is the page of the packer, Basil is the ORM, and painting 17 is order 17.

Some words first. A database keeps **tables**: lists with fixed **columns**, in which each line is a **row**. Each row has an **id**, a number that names it, also called its **primary key**. When a row of `orders` holds the number of a customer, that's a **foreign key**, like the painter's number on a painting's card. An **index** is a sorted list next to a table, so that a row is found without reading all of them. SQL has four common verbs: `SELECT` reads, `INSERT` adds, `UPDATE` changes, `DELETE` removes, and `WHERE` says which rows. A **join** is a `SELECT` that matches the rows of two tables. A **transaction** is a group of statements that count together or not at all. It starts with `BEGIN`, and `COMMIT` makes it valid, while `ROLLBACK` throws it away. A **connection** is an open line to the database. A program keeps a few of them ready in a **pool**. A **lock** lets only one transaction change a row, and others wait until it ends. The description of all tables with their columns is the **schema**.

In a program, a **class** is a kind of thing, such as Order, and an **object** is one thing of that kind, such as order 17, with its **attributes**: `order.status`. A **service** is one of the programs that make up the shop: one takes orders, another knows the stock. Inside a service, several **threads** work side by side, each on another request. And some languages, such as Java, Go and Rust, are **compiled**: a tool translates the whole program before it runs, and finds many mistakes while doing so.

```mermaid
sequenceDiagram
  participant P as Page (Thea)
  participant S as Session of the<br/>ORM (Basil)
  participant D as Database<br/>(the cellar)
  P->>S: the open orders, with customers
  S->>D: SELECT ... FROM orders
  D-->>S: 100 rows
  S->>D: SELECT ... FROM customers<br/>WHERE id IN (...)
  D-->>S: 100 rows
  S-->>P: 100 objects
  P->>S: order.customer.name
  S-->>P: from memory, no trip
  Note over P: order.status = "packed"<br/>(in memory only)
  P->>S: commit
  S->>D: BEGIN, UPDATE, COMMIT
```
*Figure 7: Two trips to read, three to save. Between them the page works on objects in its own memory. Many ORMs send `BEGIN` before the first `SELECT` already.*

1. The page asks for the open orders and says that it needs the customers.
2. The ORM writes the SQL and sends it. Rows come back.
3. It makes an object of each row and remembers it in its **session**, the desk of one request.
4. The page reads `order.customer.name`. The customer is on the desk already.
5. The page changes `order.status`. Only the object changes.
6. At `commit()` the session looks for changed objects, writes one `UPDATE` for each, and ends the transaction.

## Reference shop
| Parameter | Value | Origin |
|---|---|---|
| Page in the example | 100 orders that wait to be packed, each of another customer | set |
| One order | 3 items, 4 events (created, paid, checked, queued for packing) | set |
| Order in the example | order 17, status `open`, version 3 | set |
| Round trip from the program to the database | 0.5 ms (thousandths of a second), both in one city | set, shared by the pages about Maré |
| New orders | 46/s on the strongest evening of a week, 116/s on the busiest day of the year | set, shared by the pages about Maré |
| Pool of the order service | 20 connections. With 12 services, that's the 240 that the database takes | set |
| Time of one order in the database | 5 ms of statements | set |
| Card payment at the partner | 160 ms | set, as in [Aggregates](../../../system-design/domain-driven-design/aggregates/README.md) |
| Database | PostgreSQL 17, a widely used free database program | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Measurements ran on an Apple M1 Max with 100,000 orders and 200,000 customers, all of them in memory.

<a id="om-06"></a>
## `OM-06` Object Mapping
<!-- Object Mapping | From a row to a thing | What a class tells the ORM, and where rows and objects don't fit together -->
A row is a line of values, and an object is a thing with a name and connections. Somebody has to translate, in both directions, for every table. An ORM lets you describe it once. In Python, with a library called SQLAlchemy, it looks like the lines below. Each says: this attribute belongs to that column.

```python
class Order(Base):
    __tablename__ = "orders"
    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[str]
    version: Mapped[int]
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
    customer: Mapped["Customer"] = relationship()
```

The last two lines are the interesting ones. `customer_id` is the number on the card. `customer` is a promise: whoever reads it gets the customer, wherever the data is right now.

| In the database | In the program | What gets lost on the way |
|---|---|---|
| table, row, column | class, object, attribute | little. That's the easy part |
| foreign key, a number | a reference, `order.customer` | the price. A reference in memory costs some billionths of a second, this one may cost a round trip, half a thousandth |
| rows found by their key from both sides | a direction: from the order to the customer | the way back, `customer.orders`, has to be described too |
| the same row can come in ten answers | one object, or ten? | the ORM must decide. It takes one, see [OM-07](#om-07) |
| sets: "all orders older than a day" | one object after the other | set operations. See [LI-18](#li-18) |

So an ORM saves the most tiresome code of a backend, and it can't make the two worlds equal. Martin Fowler, who described many of these patterns, puts it this way: the problem is hard because you're "synchronizing between two quite different representations of data", one in the database and one in memory.

Sources: [[1]](#r1)[[2]](#r2)

<a id="om-07"></a>
## `OM-07` Session & Unit of Work
<!-- Object Mapping |  | What lies on the desk during one request, and when it's filed -->
The session is Thea's desk. It lives as long as one request and keeps three things for each loaded row: the object, where to find it, and how the row looked when it came.

![A session in the middle. The variable order points to an object with status packed and version 3. A map leads from the pair Order and 17 to the same object. Below it lies a photo of the row with status open. The two are compared, and the difference becomes an UPDATE to the orders table](./figures/session.svg)
*Figure 8: The object is what you change, the photo is how it was. The difference between them is the UPDATE.*

- **Identity map.** A table in memory from (class, id) to the object. Asking for order 17 a second time gives the same object, so a change made in one place is seen in all others. As a side effect it saves a trip.
- **Dirty checking.** At saving time the session compares each object with its photo. Some libraries note each change when it's made instead. The result is the same: you never write the `UPDATE` yourself.
- **Flush** sends the changes, **commit** makes them valid. Two steps, because a flush often happens earlier: before the ORM asks the database something, it sends what it has collected, so that the answer includes your own changes. SQLAlchemy calls this autoflush.

The whole pattern is called **unit of work**: collect all changes of one piece of work, then write them together in one transaction.

**Not all ORMs have a desk.** There are two families:

| | With a session | Active Record |
|---|---|---|
| For example | SQLAlchemy, Hibernate, Entity Framework | Django, Rails |
| Order 17 loaded twice | one object | two objects, and one of them can be out of date |
| A change is sent | at the flush, together with others | when you call `order.save()`, at once |
| Good to know | much happens by itself | what you see is what's sent, except for the lazy dot |

Rails had an identity map for a while: version 3.1 brought it, turned off by default, and version 4.0 removed it. The rest of this topic is about the first family. Lazy loading, versions and all that follows concern both.

Three consequences of the session surprise nearly everybody once:

1. **An error arrives late.** `order.status = "pakced"` passes without a word. The database refuses it at the flush, and the error message points to the line with `commit()`.
2. **After a failed commit the objects are wrong.** They still say what you wanted, not what the database has. The session has to be emptied, and the work starts again from fresh rows.
3. **A session belongs to one request.** Shared by two threads it mixes their changes. Kept open all day, it gives you the rows of this morning.

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)[[34]](#r34)[[35]](#r35)[[36]](#r36)

<a id="dl-08"></a>
## `DL-08` Lazy & Eager Loading
<!-- Data Loading | What a dot costs | How 101 statements become 2, or 1 -->
This is Thea's list. A page with 100 orders and their customers can be loaded in three ways, and they differ in one short addition to the query:

```python
query = select(Order).where(Order.status == "open")

orders = session.scalars(query).all()                   # 1 statement
for order in orders:
    print(order.id, order.customer.name)                # and 100 more, one for each customer

query.options(selectinload(Order.customer))             # with this query: 2 in all
query.options(joinedload(Order.customer))               # with this one: 1
```

| Way | Statements | What goes to the database |
|---|---:|---|
| **Lazy** | 1 + 100 | the orders, then `... FROM customers WHERE id = $1` a hundred times |
| **Second statement** | 1 + 1 | the orders, then `... FROM customers WHERE id IN ($1, ..., $100)` |
| **Join** | 1 | `... FROM orders JOIN customers ON ...`, each row holds an order and its customer |

The first pattern has a name, **N+1**: one statement for the list and one more for each of its N rows. If only 40 different customers stood behind the 100 orders, an identity map would make it 41. Django, which has none, sent 101 all the same ([DL-15](#dl-15)). The subject has [a page of its own](../../../data-storage/query-performance/n-plus-1-queries/README.md).

Why is the expensive way so often the default? Because the library can't know at line 1 what line 50 will touch. Loading everything beforehand would be worse: from an order to its customer, to all their orders, to all items, until half the shop is in memory. So most ORMs start lazy, and give you a way to say more. Here is the same question put to the documentation of four of them:

| | If you say nothing | To say it beforehand | To forbid the quiet trip |
|---|---|---|---|
| **SQLAlchemy 2.1** | lazy | `selectinload`, `joinedload` | `raiseload` |
| **Django 6.1** | lazy, a mode called `FETCH_ONE` | `prefetch_related`, `select_related` | mode `FETCH_RAISE` |
| **Rails 8.1** | lazy | `includes`, `preload`, `eager_load` | `strict_loading` |
| **Hibernate 7.4** | a list is lazy, a single thing such as `order.customer` is fetched at once | `JOIN FETCH`, entity graphs | outside of a session, touching a missing part is an error |

Two of them deserve a second look. Django 6.1 has a mode `FETCH_PEERS`: the first dot fetches the missing customer for *all* orders that came from the same query. It's Basil who has learned something. And Hibernate's default for single things isn't safe either: with a query that doesn't mention the customer, it sends a second statement for each. Its own guide advises making everything lazy and naming what you need in each query.

**Rule of thumb** for a page with a list: a join for a single thing (the customer), a second statement for a list (the items). [DL-14](#dl-14) shows why.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="tc-09"></a>
## `TC-09` Query Builders
<!-- Tools Compared | Form, plan and own walk | How a filter is added safely, and what can't be a parameter -->
The search form of Maré's office has ten fields, and everybody fills in others. That makes 2¹⁰ = 1,024 possible questions. Nobody writes 1,024 statements, and gluing pieces of text together is how shops get robbed. A **query builder** is the printed form: functions that put a statement together from parts.

The idea is older than computers in offices. This card was a row that you could ask questions with a needle:

![Front and back of a paper card with a row of round holes along all four edges. Some holes are cut open to the edge. The front has fields for color, number, name and state](./figures/keysort.jpg)
*Figure 9: A McBee Keysort card, used from 1932 to the 1980s. The holes along the edge stand for the values typed in the box: color, code, name, state. Put a needle through one hole of the whole stack and lift: cards that are notched there fall out. One needle is one condition. Photo: Museum of Obsolete Media, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:McBee-Keysort-cards-front-and-rear.jpg).*

A builder in 25 lines is enough to see how it works. Save it next to `step1.py` from [Build your own](#build-your-own), where the test database `Db` comes from.

```python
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
```

```text
$ python3 builder.py
100 rows: ORDER BY id []
100 rows: WHERE status = ? ORDER BY id ['open']
1 rows: WHERE status = ? AND customer_id = ? ORDER BY id ['open', 17]
0 rows: WHERE address = ? ORDER BY id ["' OR 1=1 --"]
100 rows from glued text: WHERE address = '' OR 1=1 --'
refused: no column 'id; DROP TABLE orders' in orders
```

The output, line by line:

- **Lines 1 to 3**: each filter that's filled in adds a condition, and all others leave no trace.
- **Lines 4 and 5** are the reason to use one. A clever visitor typed `' OR 1=1 --` as an address. Through the builder it's only a strange address, and nobody lives there: 0 rows. Glued into the text, it became part of the statement, and all 100 orders came out. That's [SQL injection](../../../security/web-vulnerabilities/sql-injection/README.md).
- **The last line** is what many forget. A value can travel apart from the text, but a **name** of a column or table can't. So a builder must compare names with a list. A sort field taken from the web address and passed on as raw text is an open door in every library that has a function for raw text.

What good builders add to this: they know your tables. jOOQ for Java makes classes from the schema of the database, so a column that was renamed yesterday is an error when the program is compiled. And they know all of SQL, windows and locks included, which ours doesn't. What stays the same with every builder: **you see each statement in the code, and no dot sends one behind your back**.

Sources: [[10]](#r10)

<a id="tc-10"></a>
## `TC-10` Raw SQL & Choosing a Tool
<!-- Tools Compared |  | How plain SQL stays safe, and which of the three takes which work -->
Going down yourself has two old problems. A typing mistake shows only when the statement runs, and you have to turn the rows into something useful by hand. Two kinds of tools solve them without taking SQL away from you.

| Tool | You write | When it checks | You get |
|---|---|---|---|
| **sqlc** | a file with SQL, each statement with a name: `-- name: GetOrder :one` | when you run `sqlc generate`, against the schema in your files | functions with typed parameters and results, for Go and others |
| **sqlx** for Rust | SQL inside the program, in `query!(...)` | while compiling. It asks a real database, or uses answers saved earlier | a result with typed fields |
| **Dapper** for .NET | SQL inside the program | when it runs | objects, and nothing else: no session, no lazy loading |

The first two have limits too. A statement whose text is put together at run time can't be checked beforehand, so the search form still wants a builder. And they check that a statement is *valid*, not that it's fast. The word for tools like Dapper is **micro-ORM**: rows become objects, and that's all.

**Raw SQL inside an ORM is where injection comes back.** Every ORM has a door for it, such as `text()` in SQLAlchemy and `raw()` in Django. Behind that door the library no longer keeps values and text apart for you:

```python
Order.objects.raw(f"SELECT * FROM shop_order WHERE address = '{address}'")          # wrong
Order.objects.raw("SELECT * FROM shop_order WHERE address = %s", [address])         # right

SORTS = {"newest": "-id", "address": "address"}                                     # the allow list
Order.objects.order_by(SORTS.get(sort, "-id"))                                      # right
```

With the visitor's `' OR 1=1 --` as the address, Django 4.2.30 answers:

```text
raw(), glued into the text: 10000 orders | as a parameter: 0 orders
order_by() with a stranger's text: FieldError
```

(Two lines from the output of [`build/real.py`](build/real.py), which needs Django.) A **value** goes in as a parameter, without quotes around its place. A **name** can't, so it comes from a list of your own. Django does compare the names in `order_by()` with its classes, but it accepts each of their fields, also one that a visitor shouldn't sort by.

**Which tool, then?** It isn't a decision for a whole program. One program can use all three, each for its own kind of work. Stack Overflow used two side by side, see [RC-21](#rc-21).

```mermaid
flowchart TB
  A["What does the code do?"] --> B{"Change a few things<br/>that belong together?"}
  B -->|yes| O["ORM: load, change, commit.<br/>With a version column"]
  B -->|no| C{"Does the text of the query<br/>depend on the user's input?"}
  C -->|"yes: search form,<br/>filters, sorting"| Q["Query builder"]
  C -->|no| D{"Sums, rankings, or a change<br/>to thousands of rows?"}
  D -->|yes| S["SQL, checked at<br/>build time if possible"]
  D -->|"no: a list for a screen"| E["Any of the three. Name the<br/>columns and the partners"]
```
*Figure 10: The question isn't how good the library is, but what the code does with the data.*

| | ORM | Query builder | SQL |
|---|---|---|---|
| Strong at | loading and saving things with parts, one at a time | questions whose form changes | everything the database can do |
| Weak at | showing its cost. Sets and sums | saving a changed object: you write each `UPDATE` | search forms with optional parts |
| Hidden trips | yes, unless forbidden | none | none |
| Forgotten version check | the library adds it, once it's configured | you, each time | you, each time |
| To change the database product | easier, never free | easier, if you kept to common functions | each statement is looked at |

Two rules keep the mix healthy. **One connection and one transaction for all three**: an ORM's changes that aren't flushed yet are invisible to a SQL statement next to it. And **a bulk change in SQL goes past the session**: objects on the desk don't know about it, as exercise 4 shows.

Hibernate's own guide says that its generated SQL "is meant to be used in conjunction with handwritten SQL". So a hand-written report next to an ORM isn't a defeat. It's how the tool was meant.

What does one session look like when you watch every trip, and where exactly do the milliseconds, the rows and other people's changes get lost?

Sources: [[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[39]](#r39)

# Level 3: Under the hood
One session in slow motion with its bytes, then every place where time, rows or other people's changes get lost. The statements come from the small ORM of [Build your own](#build-your-own), which talks here to a real PostgreSQL 17.

<a id="sm-11"></a>
## `SM-11` Session Timeline
<!-- Slow Motion | Order 17 on its way | Which lines of code send something, and when another change is noticed -->
This is Thea's day with painting 17, in three milliseconds. The program loads order 17, a customer cancels it from another server, and the program marks it as packed. A delay in the client stands for the 0.5 ms round trip.

![Slow motion in nine steps. The program loads order 17 as object and photo with version 3. A second load costs nothing. Somebody else changes the row to canceled, version 4. The program sets the object to packed. At commit it sends BEGIN and an UPDATE with version 3 in its condition. The answer is 0 rows, and the session is emptied](./figures/session-run.svg)
*Figure 11: Until step 7 the database doesn't know that we want to change something. Times from session.py, second run.*

| t in ms | In the program | On the wire | In the museum |
|---:|---|---|---|
| 0 | `session.get(Order, 17)` | `SELECT ... WHERE id = 17` | Basil goes down |
| 0.63 | object and photo exist, version 3 | 1 row | the card lies on the desk |
| 0.64 | `get(Order, 17)` again: the same object | nothing | he points at the desk |
| 1.31 | nothing. The object still says `open` | another connection: `UPDATE`, version 4 | Odile writes "workshop" |
| 1.32 | `order.status = "packed"` | nothing | the pencil |
| 1.32 | `commit()` starts | `BEGIN` goes out | six o'clock |
| 1.89 | flush: object and photo differ | `BEGIN` is answered. `UPDATE ... WHERE id = 17 AND version = 3` goes out | down he goes with the card |
| 2.54 | nobody changed, so this is an error | the answer is 0 rows. `ROLLBACK` goes out | change 4, not 3 |
| 3.12 | `Stale` is raised, the session is emptied | `ROLLBACK` is answered | he tells Thea |

The program prints a line when an answer has arrived, so the statement went out one round trip earlier.

```text
$ python3 session.py
--- alone
   0.95 ms  SELECT id, customer_id, address, status, version ... SELECT 1
   0.98 ms  load 17 again: same object True, no statement
   0.99 ms  order.status = 'packed': no statement, noted as {'status': 'packed'}
   1.58 ms  BEGIN ... BEGIN
   2.44 ms  UPDATE orders ... UPDATE 1
   3.16 ms  COMMIT ... COMMIT
--- somebody else cancels the order
   0.63 ms  SELECT id, customer_id, address, status, version ... SELECT 1
   0.64 ms  load 17 again: same object True, no statement
   1.31 ms  (the other server: UPDATE 1)
   1.32 ms  order.status = 'packed': no statement, noted as {'status': 'packed'}
   1.89 ms  BEGIN ... BEGIN
   2.54 ms  UPDATE orders ... UPDATE 0
   3.11 ms  ROLLBACK ... ROLLBACK
   3.12 ms  Stale: orders 17: version 3 is gone
--- the server's log of the first session
23:47:13.460 LOG:  duration: 0.060 ms
23:47:13.460 LOG:  duration: 0.059 ms
23:47:13.460 LOG:  execute <unnamed>: SELECT id, customer_id, address, status, version FROM orders WHERE id = $1
23:47:13.460 DETAIL:  Parameters: $1 = '17'
23:47:13.460 LOG:  duration: 0.032 ms
23:47:13.461 LOG:  duration: 0.005 ms
23:47:13.461 LOG:  duration: 0.002 ms
23:47:13.461 LOG:  execute <unnamed>: BEGIN
23:47:13.461 LOG:  duration: 0.008 ms
23:47:13.462 LOG:  duration: 0.050 ms
23:47:13.462 LOG:  duration: 0.039 ms
23:47:13.462 LOG:  execute <unnamed>: UPDATE orders SET status = $1, version = version + 1 WHERE id = $2 AND version = $3
23:47:13.462 DETAIL:  Parameters: $1 = 'packed', $2 = '17', $3 = '3'
23:47:13.462 LOG:  duration: 0.161 ms
23:47:13.462 LOG:  duration: 0.004 ms
23:47:13.462 LOG:  duration: 0.002 ms
23:47:13.462 LOG:  execute <unnamed>: COMMIT
23:47:13.463 LOG:  duration: 0.127 ms
```

Three things to read here:

- **Setting an attribute takes about 0.01 ms and no statement.** Most of the time is the way: in the first run, four statements at 0.5 ms make 2.0 ms of the 3.16.
- **The server's log names each statement with its values.** This is the most honest view of an ORM, and any database can show it: here with the settings `log_statement = 'all'` and `log_duration = on`. Turn them on for a test server. In production, `all` writes a line for every statement, customers' data included.
- **Each statement has three times**: reading it, planning it, running it. For the first `SELECT` the first two together are longer than the third. The library that repeats a statement can have it *prepared* once and save the reading, and often the planning too.
- **`COMMIT` looks cheaper here than it is.** With PostgreSQL's default settings on a Mac it doesn't wait until the drive has really stored the change. On a server that waits, count on about 1 ms more (typ).

One thing is special about our small ORM: it opens its transaction only at `commit()`. SQLAlchemy sends `BEGIN` before its first `SELECT` and keeps the connection from there on, which [PR-17](#pr-17) is about. The `UPDATE` and its version check happen at the same moment in both.

What if the order isn't canceled at 1.31 ms but between our `UPDATE` and our `COMMIT`? Then the other server's `UPDATE` waits for the lock on the row until we commit, and it's their version check that fails. One of the two always finds out, provided that **both** check.

Sources: [[15]](#r15)

<a id="wi-12"></a>
## `WI-12` Statement on the Wire
<!-- Slow Motion |  | Which bytes one dot sends, and where the value travels -->
`order.customer` for customer 17 is one trip. This is all that crosses the wire, both ways, printed by a client of 60 lines that speaks PostgreSQL's protocol:

```text
$ python3 wire.py
to the server
Parse             62 B  50 00 00 00 3d 00 53 45 4c 45 43 54 20 69 ...  P...=.SELECT id, name, country FROM customers WHERE id = $1...
Bind              19 B  42 00 00 00 12 00 00 00 00 00 01 00 00 00 ...  B..............17..
Describe           7 B  44 00 00 00 06 50 00                           D....P.
Execute           10 B  45 00 00 00 09 00 00 00 00 00                  E.........
Sync               5 B  53 00 00 00 04                                 S....
back
ParseComplete      5 B  31 00 00 00 04                                 1....
BindComplete       5 B  32 00 00 00 04                                 2....
RowDescription    77 B  54 00 00 00 4c 00 03 69 64 00 00 00 40 00 ...  T...L..id...@...............name...@...............country...@....
DataRow           34 B  44 00 00 00 21 00 03 00 00 00 02 31 37 00 ...  D...!......17....Customer 17....PT
CommandComplete   14 B  43 00 00 00 0d 53 45 4c 45 43 54 20 31 00      C....SELECT 1.
ReadyForQuery      6 B  5a 00 00 00 05 49                              Z....I
103 bytes there, 141 bytes back, for [(17, 'Customer 17', 'PT')]
```

- **Each message** begins with a letter and a length of 4 bytes. `00 00 00 3d` in the first line is 61, and with the letter that's the 62 bytes shown.
- **Parse holds the text, Bind holds the value.** The `17` never becomes part of the SQL. That's why `' OR 1=1 --` is harmless as a value: the text was read before the value was looked at.
- **RowDescription** names each column with its type and takes 77 bytes, more than twice the row itself, which has 34. A single row is an expensive way to transport data: of 244 bytes in both directions, 15 are the customer (`17`, `Customer 17` and `PT`). In a list of 100 rows the description comes once.
- **ReadyForQuery** ends with `I` for idle. In an open transaction it's `T`, the state in which a connection must not be left lying around, see [PR-17](#pr-17).

All five messages go out in one packet, so it's one round trip and not five.

Sources: [[15]](#r15)[[16]](#r16)

<a id="dl-13"></a>
## `DL-13` Round Trips & Distance
<!-- Data Loading | Trips, rows, columns | What 101, 2 and 1 statements cost at five distances -->
How bad are 101 trips? That depends on the stairs. The program below loads the packing page in three ways and adds a delay to every round trip, from 0 to 5 ms.

```text
$ python3 trips.py
PostgreSQL 17, 100 orders of 100 customers, median in ms of 21 pages (lazy) and 101 pages (others)
added round trip   101 statements   2 statements   1 join
     0 ms                   4.53           0.72        0.56
   0.1 ms                  15.34           0.98        0.70
   0.5 ms                  57.96           1.74        1.10
     1 ms                 107.05           2.75        1.56
     5 ms                 514.74          10.81        5.63
lazy     101 trips,  10,796 bytes sent,  20,965 received
second     2 trips,   1,684 bytes sent,  10,374 received
join       1 trips,     235 bytes sent,   9,635 received
```

![Time for the page against the added round trip, from 0 to 5 milliseconds. With 101 statements it climbs in a straight line above 500 milliseconds. The lines for 2 statements and 1 join stay at the bottom](./figures/distance.svg)
*Figure 12: With 101 statements the page is a multiple of the distance. The dots are measured by trips.py on one Mac, where the client adds the distance by waiting. The lines start at the time measured for 0 ms and add statements × round trip.*

![The same graph without the 101 statements. The line for 2 statements climbs twice as steeply as the line for 1 join](./figures/distance-near.svg)
*Figure 13: Between 2 statements and 1 lies one round trip. Measured by trips.py with the same added wait, the lines are computed as above.*

By hand, for 0.5 ms: 101 × 0.5 = 50.5 ms of way. Measured are 57.96 ms. The rest is the work of client and server, less than a tenth of a millisecond for each statement.

- **On a developer's laptop you can't see it.** The database runs on the same computer, the way is close to 0, and the page takes 4.53 ms. The first line of the table is the reason why N+1 reaches production.
- **At 5 ms it's half a second.** That's a database in another city, or one behind several proxies.
- **Beware of 100 in the example.** The test data has 3 orders, and production has 3,000. The number of statements grows with the data, so a page that was tested becomes slow without anybody changing it.

The join wins here, but it hands one decision to the database: *how* to find the customers. The same join, with a small and a large table of customers:

```text
$ python3 plans.py
customers  random_page_cost   guessed open orders   Hash Join, reads all    Nested Loop, index
   20,000                 4             87 to 127   15 times, 1.73 ms        5 times, 0.10 ms
   20,000               1.1             73 to 117    0 times                20 times, 0.11 ms
  200,000                 4             73 to 123    0 times                20 times, 0.12 ms
```

Each line stands for 20 new samples of the table with `ANALYZE`. With 200,000 customers PostgreSQL always looks up each of the 100 in the index. With 20,000 it changes its mind: 15 times out of 20 it reads the whole table instead, which takes more than ten times as long. The truth is 100 open orders, and the sample makes it a little less or a little more. Close to the border that decides. By default PostgreSQL assumes that a page at another place costs 4 times as much as the next one, and our tables lie in memory, where that isn't so. With the setting at 1.1 it always uses the index. The documentation warns against changing it because of a few experiments like this one, since it moves the plans of all other statements as well. The [Query Planner](../../../data-storage/query-performance/query-planner-statistics/README.md) has a page of its own.

Sources: [[31]](#r31), measured by trips.py and plans.py

<a id="dl-14"></a>
## `DL-14` Row Multiplication
<!-- Data Loading |  | Why a join of two lists is larger than both lists together -->
Basil's long sheet from [ID-03](#id-03). Order 17 has 3 items and 4 events. A join gives every *combination* that fits, and since items and events have nothing to do with each other, all of them fit.

![Above, twelve cells: each of three items next to each of the four events created, paid, checked and queued. Below, three cells for the items and four for the events](./figures/multiply.svg)
*Figure 14: 3 × 4 = 12 rows carry 7 facts. Each item comes four times, each event three times.*

| One order with | Join of both lists | Separate statements |
|---|---:|---:|
| 3 items, 4 events | 12 rows | 7 rows |
| 20 items, 10 events | 200 | 30 |
| 100 items, 50 events | 5,000 | 150 |

Rows are only the first cost. Every row also repeats the columns of the order itself. Measured with 100 orders and 0.5 ms round trip, and in the same program two other habits that waste a trip:

```text
$ python3 rows.py
100 orders with 3 items and 4 events each
one join, 1,200 rows          1 trips    79,626 B    3.97 ms
three statements, 800 rows    3 trips    25,117 B    3.29 ms
one statement, lists as JSON  1 trips    12,024 B    1.27 ms
100 products of 60 columns
SELECT all 60 columns         1 trips   138,436 B    2.69 ms
SELECT the 5 on the screen    1 trips     5,226 B    0.82 ms
100 orders become 'packed'
one UPDATE for each          102 trips     3,565 B   57.04 ms
one UPDATE for all            1 trips        37 B    0.73 ms
```

- **The join of three tables sends 79,626 bytes for what fits into 25,117.** At this size it isn't slow yet, and at 20 items and 10 events it would be 20,000 rows for a page of 100 orders.
- **It can also give wrong sums.** `sum(items.price)` over the joined rows counts each item four times. The page looks fine, and the total is four times too high.
- **The third way** lets the database pack each list into one field, with `json_agg`. One trip, no multiplication, and the smallest answer. The price: the types are gone, a date is text again.

That's the reason for the rule in [DL-08](#dl-08). Hibernate's guide gives it too: a join for single things and for at most one list, and separate statements for further lists. SQLAlchemy's `selectinload` asks for up to 500 parents in one statement, so 3,000 orders are 1 + 6 statements and not 3,001.

Why in portions? Each number in the `IN` list is a parameter, and a statement carries only so many: 65,535 in PostgreSQL, and 32,766 in SQLite unless it was built with a higher limit. An empty list is a case of its own. PostgreSQL refuses `IN ()` as a syntax error, SQLite takes it and finds nothing. So a good loader sends nothing when there are no orders, like `load` in step 3 of Build your own.

And a limit on rows changes its meaning: `LIMIT 100` on the join cuts after 100 *combinations*. That's 8 orders and a part of the ninth.

Sources: [[5]](#r5)[[8]](#r8)[[37]](#r37)[[38]](#r38)

<a id="dl-15"></a>
## `DL-15` Column Projection & Hydration
<!-- Data Loading |  | What 60 columns cost when the screen shows 5, and what an object costs -->
An ORM that loads "a product" loads all its columns, because the object should be complete. Maré's `products` has 60 of them (set), and a list shows 5. The output above has the comparison: 138,436 bytes against 5,226, for the same 100 lines on the screen. Naming the columns is one call in every library, for instance `load_only()` in SQLAlchemy or `only()` in Django. Careful: a column that's left out is lazy too. Touch it in a loop, and N+1 is back through another door.

Turning rows into objects has a price of its own, called **hydration**. First with 10,000 orders and the small sessions of Build your own, where you can see what the price consists of:

```text
$ python3 hydrate.py
rows as they come             0.84 us and  230 B for each row
plain objects (step 1)        1.40 us and  262 B for each row
with map and photo (step 4)   1.91 us and  537 B for each row
```

Object, place in the map and photo together more than double the time and the memory of a row. A real ORM does more for each object. This is Django with SQLite on the same computer. The measured version is 4.2.30, older than the 6.1 whose documentation the tables of this page quote:

```text
Django 4.2.30
nothing said      101 statements for 100 orders of 40 customers
prefetch_related    2 statements for 100 orders of 40 customers
select_related      1 statements for 100 orders of 40 customers
order 17 twice: same object False
save(): UPDATE "shop_order" SET "customer_id" = 17, "address" = 'Mill Lane 4', "status" = 'packed', "version" = 3 WHERE "shop_order"."id" = 17
10,000 orders as tuples     0.6 us each
10,000 orders as objects    4.5 us each
```

(The other lines of [`build/real.py`](build/real.py), with Python 3.9. It's the only program of this page that needs a library. Without Django it says `real.py needs Django, which is not installed for this Python` and stops.)

Here an object takes 4.5 µs and a bare row 0.6 µs. For a page with 100 orders that's about half a millisecond, as long as one round trip, and it doesn't matter. For an export of a million rows it's 4 to 5 seconds of processor time for objects that nobody will ever change. **Reading for a screen or a file doesn't need a session**: ask for rows, or use the library's read-only mode, and take large results in portions.

[RC-21](#rc-21) tells of a site whose processors were busy with the step before that: building, again and again, the code that turns a row into an object.

Sources: [[5]](#r5)[[6]](#r6)

<a id="om-16"></a>
## `OM-16` Partial Updates & Version Columns
<!-- Object Mapping |  | Which columns a save writes back, and who notices a second change -->
Two people change order 17 at the same time. What survives depends on one setting that few people have looked up: which columns does a save write? The program tries three ways to save against two changes made by somebody else:

```text
$ python3 break.py
the customer sends a new address while we pack:
  all columns      Mill Lane 4  packed     LOST, nobody is told
  changed columns  Harbor 9     packed     kept, nobody is told
  with version     Harbor 9     open       kept, we are told
the customer sends a cancellation while we pack:
  all columns      Mill Lane 4  packed     LOST, nobody is told
  changed columns  Mill Lane 4  packed     LOST, nobody is told
  with version     Mill Lane 4  cancelled  kept, we are told
```

- **All columns**: the customer moved to Harbor 9, and our save wrote Mill Lane 4 back, although we never touched the address. The parcel goes to the wrong house.
- **Changed columns only**: the address survives. But when both change the *same* column, the last one wins, and a canceled order is packed.
- **With a version**: both survive, and we're told. In the first case that's stricter than needed. The two changes didn't touch each other, and we have to load and pack again.

So writing only the changed columns makes collisions rarer, and only the version makes them visible. What real libraries do:

| | A save writes | Version check |
|---|---|---|
| **Hibernate 7.4** | all columns. Only the changed ones with `@DynamicUpdate` | with a field marked `@Version` |
| **Django 6.1** | all fields. Fewer with `save(update_fields=[...])` | not part of `save()` |
| **SQLAlchemy 2.1** | the changed attributes | with `version_id_col` |
| **Rails 8.1** | the changed attributes (`partial_updates` is on) | with a column named `lock_version` |

Hibernate's reason for writing everything: the text of the `UPDATE` is then always the same, so it can be prepared once and sent in batches. That's a good reason, as long as there's a version column.

The version has its own gap. It protects a row from being changed between *our* load and *our* save. If the packer looks at the page for ten minutes, the version has to travel to the browser and back, or the request that saves will load version 4 and overwrite it happily. The rest is in [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).

**Counters need another cure.** The most common collision isn't two people with a form, but `product.stock -= 1` in two requests at once. Both load 5, both write 4, and one sale is missing. A version column would notice it, but at a product that everybody wants, one of two buyers would always have to start again. So let the database count, in one statement:

```text
$ python3 counter.py
product.stock -= 1, twice: 4
SET stock = stock - 1, seven buyers: 0 left, rows changed: [1, 1, 1, 1, 1, 0, 0]
```

Seven buyers, five kettles: the first five statements change a row, the last two change none, and that's how the program learns that nothing is left. Django writes this as `F("stock") - 1`, SQLAlchemy as `Product.stock - 1`. If the decision needs more than one line of SQL, `SELECT ... FOR UPDATE` locks the row for the length of a short transaction. The program is [`counter.py`](build/counter.py).

**Which columns may a visitor write at all?** The convenient call `order.update(form)` sets every attribute whose name appears in the form, also `customer_id`, if somebody adds it to the form by hand. The cure is a list of allowed names for each form. This is called **mass assignment**, and [RC-23](#rc-23) is its best-known case.

Sources: [[8]](#r8)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)[[32]](#r32)

<a id="pr-17"></a>
## `PR-17` Long Transactions & Pool Exhaustion
<!-- In Production | Pools, reports, budgets, migrations | How one slow partner stops a service whose database is idle -->
Imagine that Basil waits at the open drawer while Thea makes a phone call, and that nobody else gets past him. A transaction takes a connection for as long as it's open. SQLAlchemy opens one quietly at the first statement, also for reading, and gives the connection back at commit or rollback. In Django each statement stands alone until you ask for a transaction, for instance with `transaction.atomic()` around the whole request. Then it's the same.

```python
order = session.get(Order, 17)        # takes a connection from the pool
bank.charge(order)                    # 160 ms, and the database has nothing to do
order.status = "paid"
session.commit()                      # gives it back
```

The pool has 20 connections, and each order keeps one for 5 + 160 = 165 ms. So there's room for 20 / 0.165 = **121 orders a second**, by [Little's Law](../../../reliability-performance/performance-laws/littles-law/README.md). Without the call it would be 20 / 0.005 = 4,000.

![Orders per second that a pool of 20 connections has room for, against the time in which the partner answers. The curve falls from 364 at 50 milliseconds to 121 at 160 and 33 at 600. It crosses the line for the busiest day, 116 a second, at 167 milliseconds, and the line for the evening peak, 46 a second, at 430](./figures/pool.svg)
*Figure 15: At 160 ms the pool is just large enough for the busiest day. If the partner needs 8 ms more, it's too small. Computed by pool.py.*

```text
$ python3 pool.py
the partner  room for   at 46 orders/s               at 116 orders/s
answers in   orders/s   wait p50, p99 ms  refused    wait p50, p99 ms  refused
      0 ms     4,000         0       0    0.0 %            0       0    0.0 %
    160 ms       121         0       0    0.0 %           56     387    0.0 %
    200 ms        98         0       0    0.0 %        4,975   5,000   15.6 %
    400 ms        49        50     452    0.0 %        4,982   5,000   57.3 %
    500 ms        40     4,928   4,999   13.5 %        4,981   5,000   65.7 %
  2,000 ms        10     4,952   4,999   78.2 %        4,982   5,000   91.4 %
```

A request waits at most 5 s for a free connection (set) and is refused after that. Read the row for 200 ms: the partner is 40 ms slower, which no customer would notice, and on the busiest day the typical request waits 5 s and one in six is refused. The database is nearly idle meanwhile. The pages that never pay anything stand in the same line, because they want connections from the same pool.

**The cure is to let go before you call.** One short transaction writes "payment started", the call runs without a connection, and a second short transaction writes the result:

```python
order = session.get(Order, 17)
order.status = "paying"
amount, key = order.total_cents, f"order-{order.id}"     # copied out while the connection is ours
session.commit()                                       # gives it back

bank.charge(amount, key=key)                           # no order.something in this line

order = session.get(Order, 17)                         # a new, short transaction
if order.status == "paying":                           # nobody cancelled during the call
    order.status = "paid"
else:
    order.refund_due = True                            # the money has to go back
session.commit()
```

The third line is there for a reason. After a commit, SQLAlchemy regards all objects as out of date. The next dot loads them again, opens a transaction and takes a connection. Write `bank.charge(order.total_cents)`, and the cure is gone without a word. (The setting `expire_on_commit=False` turns the reloading off. Then the objects may be out of date, and you have to remember that.)

The question before `paid` is new as well. While the call ran, nobody held the row, so a customer could cancel.

Even if each of the two took the full 5 ms, that's 10 ms for each order and room for 2,000 a second, however slow the partner is. The threads of the program still wait for the partner, but they no longer hold what the others need. The price is a state in between: the program can die after the call and before the second transaction. So the call needs a key that makes a repetition harmless ([Idempotency](../../correctness-patterns/idempotency/README.md)) and somebody who looks for payments that stay at "started".

GitLab's rules for its programmers say the same: a transaction should contain only database statements, and they list what to avoid inside: HTTP calls, sending emails, starting background jobs, `sleep`, long computations. As a safety net, PostgreSQL can end a session that sits idle in an open transaction, with `idle_in_transaction_session_timeout`. Its default is 0, which means never.

Sources: [[3]](#r3)[[21]](#r21)[[22]](#r22)[[33]](#r33)

<a id="li-18"></a>
## `LI-18` Sets, Reports & Bulk Changes
<!-- In Production |  | The same report as objects, as groups and as one statement -->
"For each country, the three customers who spent the most." Thea could ask for all cards and add them up at her desk. Or somebody who can add stands in the cellar. The data: 100,000 orders of 20,000 customers.

```sql
SELECT country, name, total FROM (
  SELECT country, name, total,
         row_number() OVER (PARTITION BY country ORDER BY total DESC, name) AS place
  FROM (SELECT c.country, c.name, sum(o.total_cents)::int
        FROM orders o JOIN customers c ON c.id = o.customer_id
        GROUP BY c.id) AS spent(country, name, total)) AS ranked
WHERE place <= 3 ORDER BY country, place
```

`row_number() OVER (PARTITION BY ...)` numbers the rows within each country. It's a [window function](../../../data-storage/sql/window-functions/README.md), and Django, SQLAlchemy and Hibernate can say it too, each in its own spelling. What counts isn't the spelling, but that the database does the work.

```text
$ python3 report.py
objects, computed in the program  2 trips  7,346,229 B   318.6 ms
GROUP BY, places in the program   1 trips    808,001 B    93.4 ms
one SQL statement                 1 trips        733 B    79.2 ms
--- the plan of the last one
Incremental Sort (actual rows=15 loops=1)
  Sort Key: spent.country, (row_number() OVER (?))
  Presorted Key: spent.country
  Full-sort Groups: 1  Sort Method: quicksort  Average Memory: 25kB  Peak Memory: 25kB
  ->  WindowAgg (actual rows=15 loops=1)
        Run Condition: (row_number() OVER (?) <= 3)
        ->  Sort (actual rows=20000 loops=1)
              Sort Key: spent.country, spent.total DESC, spent.name
              Sort Method: quicksort  Memory: 1550kB
              ->  Subquery Scan on spent (actual rows=20000 loops=1)
                    ->  HashAggregate (actual rows=20000 loops=1)
                          Group Key: c.id
                          Batches: 1  Memory Usage: 3601kB
                          ->  Hash Join (actual rows=100000 loops=1)
                                Hash Cond: (c.id = o.customer_id)
                                ->  Seq Scan on customers c (actual rows=200000 loops=1)
                                ->  Hash (actual rows=100000 loops=1)
                                      Buckets: 131072  Batches: 1  Memory Usage: 5712kB
                                      ->  Seq Scan on orders o (actual rows=100000 loops=1)
--- its first rows
BR Customer 57771 102490
BR Customer 102221 102465
BR Customer 146671 102440
DE Customer 115551 102480
```

- **As objects**: 7,346,229 bytes cross the wire for 15 rows of result. With one lazy load for each customer it would be 20,001 trips, 10 s of way alone.
- **GROUP BY in the database, places in the program**: this is as far as a builder like the one in [TC-09](#tc-09) could be stretched with little work. One row for each customer comes back, 20,000 in all.
- **One statement**: 733 bytes. The plan reads from the bottom up. Both tables are read whole, matched (`Hash Join`), added up to 20,000 sums, sorted, and `Run Condition` stops counting in each country after place 3.

Notice how little the last step gained in time. Nearly all of the 79.2 ms is reading and adding 100,000 rows, and all three ways need that. The large step is to compute **where the data lies**. Whether it's written with an ORM's functions, a builder or by hand matters less.

The same holds for changes. In the output of [DL-14](#dl-14), marking 100 orders one by one took 57.04 ms, nearly all of it way, and one `UPDATE ... WHERE` took 0.73. Good ORMs can send many changes in one packet, which removes the way and leaves the 100 statements. The single statement also skips what the objects would have done: checks written in the class, events, the photo in the session.

Sources: [[8]](#r8)[[32]](#r32)

<a id="pr-19"></a>
## `PR-19` Statement Budgets & SQL Comments
<!-- In Production |  | How a team notices the 101st statement before its customers do -->
Nobody sees the stairs, so somebody has to count. Two tools do it, one before the release and one after.

**A budget in the test.** The test opens the page and fails if it sends more statements than allowed. Django has it built in (`assertNumQueries`), and step 5 of Build your own writes it in ten lines. Count statements, not milliseconds: on the test computer the way costs nothing. And give the test at least two orders with *different* customers. With a single one, N+1 is 1 + 1 and passes.

**A comment in the SQL.** A slow statement in the database's log looks like this, and nobody knows which of 800 places in the code wrote it:

```sql
SELECT id, name, version FROM customers WHERE id = $1
/*application='mare-orders',controller='packing',action='index'*/
```

The second line answers it. Rails adds such tags with one setting (`query_log_tags_enabled`), and the project sqlcommenter does it for other libraries, in the same format. Keep the values few: a comment with the number of the request makes each statement a new text, and a statement that's never the same twice can't be reused as a prepared one.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="pr-20"></a>
## `PR-20` Generated Migrations
<!-- In Production |  | What a tool writes when it compares classes with tables, and what it can't know -->
You add an attribute to the class, and a tool compares the classes with the tables and writes the `ALTER TABLE`. That's a **migration**. The tool sees two states, before and after. It doesn't see what you *meant*.

You rename `customer_id` to `buyer_id` in the class. The comparison finds one column too many and one too few:

```sql
ALTER TABLE orders ADD COLUMN buyer_id bigint;
ALTER TABLE orders DROP COLUMN customer_id;      -- and with it who bought what
```

Alembic, the tool for SQLAlchemy, says so in its documentation: it can't detect changes of column names, they come out as a pair of add and drop. So a generated migration is a draft, and somebody reads it.

The second thing that it can't know is the size of the table. On a million rows, a new column that may be empty took 0.5 ms, and one with a different random value for each row 1.2 s, during which nobody could use the table. Both look equally harmless in a class. [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md) has these measurements and the safe order of steps.

And a rename is never one step, even when it's written correctly: for some minutes, old programs that ask for `customer_id` and new ones that ask for `buyer_id` run side by side.

Sources: [[26]](#r26)

<a id="rc-21"></a>
## `RC-21` Stack Overflow & Dapper, 2011
<!-- Real Cases | What it cost others | How a site found its ORM in the processor's time -->
**What people saw.** In early 2011, the web servers of Stack Overflow ran hot, often at 100 % of their processors. Sam Saffron, one of the developers, described the search in March 2011. There were several causes. Google fetched up to 10 pages a second, and showing a question page could start an expensive job for its list of related questions, at times 100,000 times a day. They fixed that, and the performance problems persisted.

**What happened inside.** A question page fetches questions, answers, comments and users by their keys. In the traces of the processor, one thing kept coming back. When a dot fetched something (`EntityRef.get_Entity` in the trace), LINQ to SQL, their ORM, first generated and compiled a small function that turns such a row into an object. The next time it did so again, hundreds of times a second. Not the copying of values was the work, but building the same function "over and over".

**The measurement.** He loaded 100 random posts and turned them into objects, on his own computer:

| Way | Time |
|---|---:|
| Entity Framework 4.1 | 550 ms |
| LINQ to SQL | 335 ms |
| LINQ to SQL, SQL written by hand | 242 ms |
| LINQ to SQL, compiled query | 207 ms |
| his own small mapper | 174 ms |
| everything by hand | 164 ms |

335 − 174 = 161 ms for 100 posts. In his words, those extra 160 ms are processor time on the web server, which could otherwise be waiting idle for the database.

**What was changed.** The new mapper generates its translating code once for each kind of query and keeps it. It was published as Dapper. They kept LINQ to SQL where speed didn't matter and moved the SQL that they had already written by hand. The question page went from 200 ms at its worst to 50 ms, by "a massive amount of rewriting, hardware tuning and such", so not by the mapper alone. And his advice was not to throw the ORM out, but to measure, find the bottlenecks and fix the ones that matter.

Both products of 2011 have changed since, so the table says nothing about today's versions. In the language of the museum: before each trip Basil wrote himself new instructions on how to copy a card, followed them once, and threw them away.

Sources: [[27]](#r27)

<a id="rc-22"></a>
## `RC-22` GitLab's Statement Counter
<!-- Real Cases |  | Why their tests count twice instead of naming a number -->
**What they saw.** This case is a rule and not an accident. GitLab is a large program written with Rails, whose ORM loads lazily. Its handbook for developers describes the trap: you add the missing eager loading, and later a new feature touches one more relation and "can silently reintroduce the problem".

**What they built.** `QueryRecorder` counts the statements while a page is made. The test doesn't say "at most 12". It compares the page with itself:

```ruby
it "avoids N+1 database queries", :request_store, :use_sql_query_cache do
  visit_some_page                                   # warm-up
  control = ActiveRecord::QueryRecorder.new(skip_cached: false) { visit_some_page }
  create_list(:issue, 3)
  expect { visit_some_page }.to issue_same_number_of_queries_as(control)
end
```

**Why it works.** With three more issues in the list, an N+1 adds three statements, and a healthy page adds none. The test fails if the count goes up, and also if it goes down. The test doesn't have to be changed when the page gets a new, honest statement. A fixed budget would have to be raised, and a number that's raised every month protects nothing. What it can't see is a page that sends 80 statements for *every* list, short or long. For that you do need a number.

The details carry the experience: the first visit is a warm-up, so that things which are loaded only once don't count. And `skip_cached: false` also counts the statements that Rails answers from its own memory, because that memory can hide an N+1.

In the language of the museum: ask for 3 paintings more, and see whether Basil takes the stairs more often.

Sources: [[23]](#r23)

<a id="rc-23"></a>
## `RC-23` GitHub, March 4, 2012
<!-- Real Cases |  | One extra field in a form, and a stranger's key in the Rails project -->
**What people saw.** On a Sunday morning a file appeared in the source code of Ruby on Rails that nobody on the team had put there. The author was Egor Homakov, who had wanted to show a weakness.

**What happened inside.** GitHub is written with Rails. Users could change their public keys, the keys that let them write to their projects, in a form. Homakov added one field to it:

```html
<input name="public_key[user_id]" value="4223">
```

4223 is the number of the account `rails`. According to his description, the server did something like this:

```ruby
@key = PublicKey.find(params[:id])
@key.update_attributes(params[:public_key])     # sets every column that the form names
```

The ORM did its job. It found an attribute `user_id`, set it, noticed the change and wrote the `UPDATE`. His key now belonged to the account of Rails, so he could write to its projects.

| Time in San Francisco | |
|---|---|
| 8:49 | the key is added to the Rails organization, according to GitHub |
| then | he pushes a file. GitHub detects it, removes the key and suspends the user |
| 9:53 | a fix is in place, 64 minutes after the start |

**The cause** in GitHub's words: "a failure to properly check incoming form parameters", known as mass assignment. Three accounts were affected, `rails` and two that seemed to have been trials.

**What was changed.** GitHub fixed the form and started a full check of its code for the same pattern, which was still running when it reported. The rule is in [OM-16](#om-16): the program lists which columns a form may set. In Rails 8.1 a form's values are refused until they're named with `permit` or `expect`.

In the language of the museum: a visitor handed in a form with an extra line, "the owner of this painting is now me". And Basil, who is very helpful, filed it.

Sources: [[28]](#r28)[[29]](#r29)[[30]](#r30)

# Build your own
A small ORM in Python, with nothing to install. The database is SQLite, a small one that comes with Python and here lives in memory. Every statement passes one counter, the stairs. Put the files into one folder, or take them from [`build`](build/).

<a id="by-24"></a>
## `BY-24` Objects, a Dot & a Map
<!-- Build Your Own | A mini ORM | Steps 1 and 2: 101 statements, and why the map alone doesn't save you -->
**Step 1** makes objects of rows. The heart is the class `Ref`. In Python, an object with a method `__get__` that's stored in a class is asked whenever somebody reads the attribute. So `order.customer` looks like a value and calls a function.

```python
# Step 1: rows become objects, and a dot becomes a statement.   python3 step1.py
import sqlite3

class Db:                                        # the stairs: every statement passes here and is counted
    def __init__(self, customers=100):
        self.con, self.log = sqlite3.connect(":memory:", isolation_level=None), []
        self.con.execute("CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT, version INTEGER)")
        self.con.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, customer_id INTEGER, address TEXT, "
                         "status TEXT CHECK (status IN ('open', 'packed', 'cancelled')), version INTEGER)")
        for i in range(1, 101):                  # 100 orders that wait to be packed
            self.con.execute("INSERT INTO customers VALUES (?, ?, 1)", (i, f"Customer {i}"))
            self.con.execute("INSERT INTO orders VALUES (?, ?, 'Mill Lane 4', 'open', 3)", (i, (i - 1) % customers + 1))

    def run(self, sql, *values):
        self.log.append(sql)
        return self.con.execute(sql, values)

class Ref:                                       # the dot: reading order.customer calls __get__
    def __init__(self, key, target):
        self.key, self.target = key, target
    def __get__(self, obj, owner=None):
        return obj.session.get(self.target(), getattr(obj, self.key))

class Customer:
    table, columns = "customers", ("id", "name", "version")

class Order:
    table, columns = "orders", ("id", "customer_id", "address", "status", "version")
    customer = Ref("customer_id", lambda: Customer)

class Session:
    def __init__(self, db):
        self.db = db
    def make(self, cls, row):                    # one row in, one object out
        obj = cls()
        obj.session = self
        for name, value in zip(cls.columns, row):
            setattr(obj, name, value)
        return obj
    def select(self, cls, rest="", *values):
        sql = f"SELECT {', '.join(cls.columns)} FROM {cls.table} {rest}"
        return [self.make(cls, row) for row in self.db.run(sql, *values)]
    def get(self, cls, id):
        found = self.select(cls, "WHERE id = ?", id)
        return found[0] if found else None       # nobody there, or deleted meanwhile

if __name__ == "__main__":
    db = Db()
    orders = Session(db).select(Order, "WHERE status = 'open' ORDER BY id")
    print(len(db.log), "statement for", len(orders), "orders")
    page = [f"{order.id} {order.customer.name}" for order in orders]
    print(len(db.log), "statements for the page:", page[0], "...", page[-1])
    for sql in db.log[:3]:
        print("  ", sql)
    assert len(db.log) == 1 + 100
```

```text
$ python3 step1.py
1 statement for 100 orders
101 statements for the page: 1 Customer 1 ... 100 Customer 100
   SELECT id, customer_id, address, status, version FROM orders WHERE status = 'open' ORDER BY id
   SELECT id, name, version FROM customers WHERE id = ?
   SELECT id, name, version FROM customers WHERE id = ?
```

There they are, Basil's 101 trips, and the line that causes them is `order.customer.name`. Nothing in it looks like a database.

**Step 2** gives the session a memory, the identity map:

```python
# Step 2: the session remembers what it has loaded.   python3 step2.py
import step1
from step1 import Customer, Db, Order

class Session(step1.Session):
    def __init__(self, db):
        super().__init__(db)
        self.seen = {}                           # the identity map: (class, id) -> the one object
    def make(self, cls, row):
        key = (cls, row[0])
        if key not in self.seen:                 # known already: the object stays, the new row is dropped
            self.seen[key] = super().make(cls, row)
        return self.seen[key]
    def get(self, cls, id):
        return self.seen.get((cls, id)) or super().get(cls, id)

if __name__ == "__main__":
    db = Db()
    session = Session(db)
    a, b = session.get(Order, 17), session.get(Order, 17)
    print("same object:", a is b, "with", len(db.log), "statement")
    for customers in (100, 40, 1):
        db = Db(customers)
        for order in Session(db).select(Order, "WHERE status = 'open'"):
            order.customer.name
        print(f"100 orders of {customers:3} customers: {len(db.log):3} statements")
        assert len(db.log) == 1 + customers
```

```text
$ python3 step2.py
same object: True with 1 statement
100 orders of 100 customers: 101 statements
100 orders of  40 customers:  41 statements
100 orders of   1 customers:   2 statements
```

The map saves the trips for customers who come twice. For 100 different ones it saves nothing.

<a id="by-25"></a>
## `BY-25` Eager Loading, Flush & Budget
<!-- Build Your Own |  | Steps 3 to 5: two trips, a save that notices others, a test that counts -->
**Step 3**: say beforehand what you'll need. `load` collects the keys, fetches all partners with one statement and puts them into the map. After that, the dot finds everything on the desk. `Ref` didn't change at all.

```python
# Step 3: say beforehand what you will need.   python3 step3.py
import step2
from step1 import Customer, Db, Order

class Session(step2.Session):
    def load(self, objects, name):               # one trip for all: SELECT ... WHERE id IN (...)
        if not objects:
            return objects
        ref = type(objects[0]).__dict__[name]
        ids = sorted({getattr(obj, ref.key) for obj in objects})
        self.select(ref.target(), f"WHERE id IN ({', '.join('?' * len(ids))})", *ids)
        return objects
    def orders_joined(self):                     # one trip in all: each row holds an order and its customer
        rows = self.db.run("SELECT o.id, o.customer_id, o.address, o.status, o.version, c.id, c.name, c.version "
                           "FROM orders o JOIN customers c ON c.id = o.customer_id WHERE o.status = 'open'")
        return [(self.make(Customer, row[5:]), self.make(Order, row[:5]))[1] for row in rows]

if __name__ == "__main__":
    def names(way, load):
        db = Db()
        page = [order.customer.name for order in load(Session(db))]
        print(f"{way:22} {len(db.log):3} statements, {len(page)} names")
        return page
    waiting = "WHERE status = 'open'"
    a = names("lazy", lambda s: s.select(Order, waiting))
    b = names("second statement, IN", lambda s: s.load(s.select(Order, waiting), "customer"))
    c = names("join", lambda s: s.orders_joined())
    assert a == b == c
```

```text
$ python3 step3.py
lazy                   101 statements, 100 names
second statement, IN     2 statements, 100 names
join                     1 statements, 100 names
```

**Step 4** adds the photo, the evening round and the change number:

```python
# Step 4: pencil, evening round, and the number on the card.   python3 step4.py
import sqlite3
import step3
from step1 import Customer, Db, Order

class Stale(Exception):
    pass

class Session(step3.Session):
    def __init__(self, db):
        super().__init__(db)
        self.as_loaded = {}                      # a photo of each row, taken when it was loaded
    def make(self, cls, row):
        self.as_loaded.setdefault((cls, row[0]), row)
        return super().make(cls, row)
    def changes(self, obj):                      # dirty checking: compare the object with its photo
        old = self.as_loaded[type(obj), obj.id]
        return {name: getattr(obj, name) for name, was in zip(obj.columns, old) if getattr(obj, name) != was}
    def flush(self):                             # now the pencil marks become statements
        for obj in self.seen.values():
            changed = self.changes(obj)
            if changed:
                self.write(obj, changed)
    def write(self, obj, changed):
        sets = "".join(f"{name} = ?, " for name in changed)
        done = self.db.run(f"UPDATE {obj.table} SET {sets}version = version + 1 WHERE id = ? AND version = ?",
                           *changed.values(), obj.id, obj.version)
        if done.rowcount == 0:                   # somebody else was here since we loaded it
            raise Stale(f"{obj.table} {obj.id}: version {obj.version} is gone")
        obj.version += 1
        self.as_loaded[type(obj), obj.id] = tuple(getattr(obj, name) for name in obj.columns)
    def commit(self):
        self.db.run("BEGIN")
        try:
            self.flush()
            self.db.run("COMMIT")
        except Exception:
            self.db.run("ROLLBACK")
            self.seen.clear()                    # the objects no longer match the rows: load them again
            self.as_loaded.clear()
            raise

if __name__ == "__main__":
    db = Db()
    session = Session(db)
    order = session.get(Order, 17)
    order.status = "packed"
    print("changed:", session.changes(order), "| statements so far:", len(db.log))
    session.commit()
    print("\n".join(db.log[1:]))

    print("--- a customer cancels between load and commit")
    session = Session(db)
    order = session.get(Order, 18)
    db.con.execute("UPDATE orders SET status = 'cancelled', version = version + 1 WHERE id = 18")
    order.status = "packed"
    try:
        session.commit()
    except Stale as error:
        print("Stale:", error)
    status = db.con.execute("SELECT status FROM orders WHERE id = 18").fetchone()[0]
    print("in the database:", status)
    assert status == "cancelled"

    print("--- a typing mistake is noticed late")
    order = Session(db).get(Order, 19)
    order.status = "pakced"
    print("line with the mistake: passed")
    try:
        order.session.commit()
    except sqlite3.IntegrityError as error:
        print("commit:", error)
```

```text
$ python3 step4.py
changed: {'status': 'packed'} | statements so far: 1
BEGIN
UPDATE orders SET status = ?, version = version + 1 WHERE id = ? AND version = ?
COMMIT
--- a customer cancels between load and commit
Stale: orders 18: version 3 is gone
in the database: cancelled
--- a typing mistake is noticed late
line with the mistake: passed
commit: CHECK constraint failed: status IN ('open', 'packed', 'cancelled')
```

Look at the last lines. The typing mistake passed on its own line and was refused at `commit`, one step too late to point at the culprit. And after an error the session forgets everything, because its objects no longer agree with the rows.

**Step 5** guards the page with a budget. `at_most` is used with `with`: the part before `yield` runs first, then the indented block of whoever uses it, then the part after `yield`.

```python
# Step 5: a page has a budget of statements.   python3 step5.py
from contextlib import contextmanager
from step1 import Db, Order
from step4 import Session

@contextmanager
def at_most(limit, db):                          # the test counts the trips, not the milliseconds
    before = len(db.log)
    yield
    used = len(db.log) - before
    if used > limit:
        raise AssertionError(f"{used} statements, allowed are {limit}. The last one: {db.log[-1]}")

def packing_page(session, fixed):
    orders = session.select(Order, "WHERE status = 'open'")
    if fixed:
        session.load(orders, "customer")
    return [f"{order.id} {order.customer.name}" for order in orders]

if __name__ == "__main__":
    for fixed in (True, False):
        db = Db()
        try:
            with at_most(2, db):
                packing_page(Session(db), fixed)
            print("fixed =", fixed, "-> ok")
        except AssertionError as error:
            print("fixed =", fixed, "->", error)
```

```text
$ python3 step5.py
fixed = True -> ok
fixed = False -> 101 statements, allowed are 2. The last one: SELECT id, name, version FROM customers WHERE id = ?
```

**Break it.** You've seen the output of `break.py` in [OM-16](#om-16). This is the program: two other ways to write, each in a few lines, and somebody who changes the order in between. Take the version away, and a canceled order is packed.

```python
# Break it: two people change order 17, and three ways to save.   python3 break.py
from step1 import Db, Order
from step4 import Session, Stale

class SaveAll(Session):                          # writes every column back, as it was when loaded
    def write(self, obj, changed):
        self.db.run("UPDATE orders SET customer_id = ?, address = ?, status = ? WHERE id = ?",
                    obj.customer_id, obj.address, obj.status, obj.id)

class SaveChanged(Session):                      # writes only what changed
    def write(self, obj, changed):
        sets = ", ".join(f"{name} = ?" for name in changed)
        self.db.run(f"UPDATE orders SET {sets} WHERE id = ?", *changed.values(), obj.id)

results = []
for other, what in (("address = 'Harbor 9'", "a new address"), ("status = 'cancelled'", "a cancellation")):
    print(f"the customer sends {what} while we pack:")
    for name, cls in (("all columns", SaveAll), ("changed columns", SaveChanged), ("with version", Session)):
        db = Db()
        session = cls(db)
        order = session.get(Order, 17)
        db.con.execute(f"UPDATE orders SET {other}, version = version + 1 WHERE id = 17")
        order.status = "packed"
        try:
            session.commit()
            told = "nobody is told"
        except Stale:
            told = "we are told"
        row = db.con.execute("SELECT address, status FROM orders WHERE id = 17").fetchone()
        kept = other.split("'")[1] in row
        print(f"  {name:16} {row[0]:12} {row[1]:10} {'kept' if kept else 'LOST'}, {told}")
        results.append(kept)
assert results == [False, True, True, False, False, True]
```

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four programs and a sum, from easy to hard -->
**1.** Give orders a list: `order.items`. First lazy, then with one more statement for all orders. How many statements does the page need with customers and items, lazy and eager?

<details><summary>Answer</summary>

201 and 3. The key lies in the other table now, so the condition is `order_id = ?`. An order without items needs an empty list as well, or its dot would go down again. And without any orders nothing is sent.

```python
# Exercise 1: a list behind the dot, order.items.   python3 ex1.py
import step4
from step1 import Customer, Db, Order

class Item:
    table, columns = "items", ("id", "order_id", "sku")

class Many:                                      # like Ref, but the key lies in the other table
    def __init__(self, name, key, target):
        self.name, self.key, self.target = "_" + name, key, target
    def __get__(self, obj, owner=None):
        if self.name not in obj.__dict__:
            obj.__dict__[self.name] = obj.session.select(self.target(), f"WHERE {self.key} = ?", obj.id)
        return obj.__dict__[self.name]

Order.items = Many("items", "order_id", lambda: Item)

class Session(step4.Session):
    def load_items(self, orders):
        if not orders:                           # IN () is an error in PostgreSQL
            return
        marks = ", ".join("?" * len(orders))
        for order in orders:
            order._items = []                    # also for an order without items
        for item in self.select(Item, f"WHERE order_id IN ({marks}) ORDER BY id", *[order.id for order in orders]):
            self.seen[Order, item.order_id]._items.append(item)

if __name__ == "__main__":
    for eager in (False, True):
        db = Db()
        db.con.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, order_id INTEGER, sku TEXT)")
        db.con.executemany("INSERT INTO items (order_id, sku) VALUES (?, ?)", [(i // 3 + 1, f"SKU-{i}") for i in range(300)])
        session = Session(db)
        orders = session.select(Order, "WHERE status = 'open'")
        if eager:
            session.load(orders, "customer")
            session.load_items(orders)
        count = sum(len(order.items) for order in orders if order.customer.name)
        print("eager:" if eager else "lazy: ", len(db.log), "statements,", count, "items")
        assert (len(db.log), count) == ((3, 300) if eager else (201, 300))
```

```text
$ python3 ex1.py
lazy:  201 statements, 300 items
eager: 3 statements, 300 items
```

</details>

**2.** Teach Basil Django's `FETCH_PEERS`: the first dot fetches the partners of all orders that came with the same statement. When does it not help?

<details><summary>Answer</summary>

Each object remembers who came with it. It helps with lists and does nothing when the orders were loaded one by one.

```python
# Exercise 2: the first dot fetches for all.   python3 ex2.py
import step4
from step1 import Customer, Db, Order

class Session(step4.Session):
    def select(self, cls, rest="", *values):
        found = super().select(cls, rest, *values)
        for obj in found:
            obj.__dict__.setdefault("peers", found)      # who came with me?
        return found

class PeerRef:
    def __init__(self, key, target):
        self.key, self.target = key, target
    def __get__(self, obj, owner=None):
        if (self.target(), getattr(obj, self.key)) not in obj.session.seen:
            obj.session.load(obj.peers, "customer")      # one trip for the whole group
        return obj.session.get(self.target(), getattr(obj, self.key))

Order.customer = PeerRef("customer_id", lambda: Customer)

if __name__ == "__main__":
    db = Db()
    names = [order.customer.name for order in Session(db).select(Order, "WHERE status = 'open'")]
    print(len(db.log), "statements,", len(names), "names")
    db = Db()
    session = Session(db)
    for id in range(1, 101):                             # loaded one by one: nobody has peers
        session.get(Order, id).customer.name
    print(len(db.log), "statements when each order was loaded alone")
    assert len(db.log) == 200
```

```text
$ python3 ex2.py
2 statements, 100 names
200 statements when each order was loaded alone
```

</details>

**3.** Set order 17 to `packed` and ask for the open orders before the commit. What comes back? Repair it.

<details><summary>Answer</summary>

Without a flush the database answers from the old rows, and order 17 is in the list, although the object says `packed`. Autoflush sends the changes first. They have to stay in one open transaction until the commit, or they'd be valid too early. So `BEGIN` moves to the first flush. If a flush fails halfway, everything sent before it is taken back, also when it was only a question that caused the flush.

```python
# Exercise 3: a question asked while the pencil marks are still on the desk.   python3 ex3.py
import step4
from step1 import Db, Order

class Autoflush(step4.Session):
    def send(self, then=()):                             # one transaction, however often we flush
        try:
            if not self.db.con.in_transaction:
                self.db.run("BEGIN")
            self.flush()
            for sql in then: self.db.run(sql)
        except Exception:                                # nothing of a half flush may stay
            self.db.run("ROLLBACK")
            self.seen.clear()
            self.as_loaded.clear()
            raise
    def select(self, cls, rest="", *values):
        if any(self.changes(obj) for obj in self.seen.values()):
            self.send()                                  # first the pencil marks, then the question
        return super().select(cls, rest, *values)
    def commit(self):
        self.send(["COMMIT"])                            # step 4 begins by itself, so it can't be used here

for cls in (step4.Session, Autoflush):
    db = Db()
    session = cls(db)
    session.get(Order, 17).status = "packed"
    waiting = session.select(Order, "WHERE status = 'open'")
    print(f"{cls.__name__:9} {len(waiting)} orders are open, order 17 among them: {17 in [order.id for order in waiting]}")
    session.commit()
    print("          after the commit:", db.con.execute("SELECT status, version FROM orders WHERE id = 17").fetchone(), "in", len(db.log), "statements")
```

```text
$ python3 ex3.py
Session   100 orders are open, order 17 among them: True
          after the commit: ('packed', 4) in 5 statements
Autoflush 99 orders are open, order 17 among them: False
          after the commit: ('packed', 4) in 5 statements
```

</details>

**4.** All 100 orders are packed. Do it with objects and with one statement. What does an object that was loaded before say afterwards?

<details><summary>Answer</summary>

102 statements for the change (`BEGIN`, 100 `UPDATE`, `COMMIT`) and one for loading, against a single one. The object on the desk still says `open`: the statement went past the session. If it's changed and saved now, the version check refuses it, because the version was raised by the statement. Had we forgotten `version = version + 1` there, nobody would notice.

```python
# Exercise 4: all 100 orders are packed. One by one, or in one statement?   python3 ex4.py
from step1 import Db, Order
from step4 import Session

db = Db()
session = Session(db)
orders = session.select(Order, "WHERE status = 'open'")
for order in orders:
    order.status = "packed"
session.commit()
print("one by one:", len(db.log), "statements")

db = Db()
session = Session(db)
order = session.get(Order, 17)
before = len(db.log)
db.run("UPDATE orders SET status = 'packed', version = version + 1 WHERE status = 'open'")
print("in one:", len(db.log) - before, "statement")
print("the object on the desk still says:", order.status)
```

```text
$ python3 ex4.py
one by one: 103 statements
in one: 1 statement
the object on the desk still says: open
```

</details>

**5.** The service holds a connection during the payment, 165 ms for each order. How many connections are busy on the busiest day, with 116 orders a second? Why are 20 too few in practice, and how many are busy after the cure of [PR-17](#pr-17)?

<details><summary>Answer</summary>

116 × 0.165 = 19.1 on average. That's 96 % of 20, and orders don't arrive evenly: in the output of `pool.py`, half of the requests already wait 56 ms or more, and one in a hundred waits about 0.4 s. After the cure it's 116 × 0.010 = 1.2 connections.

</details>

The other programs lie next to the page and need PostgreSQL 17: `trips.py`, `plans.py`, `rows.py`, `report.py`, `session.py` and `wire.py` start a server of their own with the help of `pg.py` and remove it afterwards. `hydrate.py` and `pool.py` need only Python, and `build/real.py` needs Django.

# Reference
The page in short form.

<a id="rf-27"></a>
## `RF-27` Common Mistakes
<!-- Reference | Look it up | What people get wrong, and what holds instead -->
| People say | What holds |
|---|---|
| "ORMs are slow" | Most of the time is trips and rows that nobody needed, and both can be seen in the log. For a page with 100 orders the objects cost half a millisecond (Django, measured), the 100 extra trips 50 |
| "Then we load everything eagerly" | Two lists in one join multiply, and defaults that always load load too much. Name what each page needs |
| "A join is always better than two statements" | For a single partner, usually. For two lists it was the largest answer of all |
| "I changed it, so it's saved" | After flush *and* commit. Before that, only your object knows |
| "In a transaction nobody can interfere" | At PostgreSQL's default level, a row that you've read can be changed by others until you write it. See [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md) |
| "With an ORM there's no SQL injection" | True for values. Raw fragments, column names and sort fields taken from the web are as dangerous as ever, see [TC-10](#tc-10) |
| "With an ORM we can change the database any time" | The simple statements move. Locks, upserts, JSON, plans and migrations don't |
| "Raw SQL means text glued together" | No. SQL with parameters keeps the value out of the text, exactly like the builder |
| "The identity map is a cache" | It lives as long as one request and never hears about others' changes. It keeps objects unique. Django and Rails have none. The saved trips are a gift |

Sources: [[2]](#r2)[[3]](#r3)

<a id="rf-28"></a>
## `RF-28` Formulas, Checklist & Glossary
<!-- Reference |  | Four sums, seven questions for a pull request, and the words of the page -->
| Quantity | Formula | Example |
|---|---|---|
| Statements of a lazy list | 1 + N for each relation, with N = different partners | 1 + 100 + 100 = 201 |
| Time on the way | statements × round trip | 101 × 0.5 ms = 50.5 ms |
| Rows of a join over two lists | parents × items × events | 100 × 3 × 4 = 1,200 |
| Room in a pool | connections / seconds held | 20 / 0.165 = 121/s (**calc**) |

Seven questions when you read code that uses an ORM:

1. Is there a dot, a template or a JSON conversion inside a loop that touches another table?
2. Does the list name its columns and its partners?
3. Is there a limit on the number of rows?
4. Does anything slow happen between the first statement and the commit?
5. Is there a version column, and does the bulk `UPDATE` raise it?
6. Which columns can the form set?
7. Has somebody read the generated migration?

| Term | Meaning | In the museum |
|---|---|---|
| **ORM** | translates between rows and objects | Basil |
| **Session** | the loaded objects of one request, with their changes | the desk |
| **Identity map** | (class, id) → the one object | never two cards 17 on the desk |
| **Dirty checking** | finding what was changed | comparing the card with how it was |
| **Unit of work** | collected changes, written in one transaction | the evening round |
| **Flush, commit** | send the changes, make them valid | filing the cards, closing the drawer |
| **Lazy, eager** | fetch when touched, fetch beforehand | card by card, with one slip |
| **N+1** | one statement for the list and one for each row | 1 + 100 trips |
| **Hydration** | making objects of rows | writing out a card |
| **Projection** | asking only for some columns | "only title and size, please" |
| **Mass assignment** | setting every attribute that a form names | the form with an extra line |
| **Micro-ORM** | rows to objects, and nothing else | a messenger without a memory |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Martin Fowler, "OrmHate", 2012 [link](https://martinfowler.com/bliki/OrmHate.html) | `read` |
| <a id="r2"></a>2 | SQLAlchemy 2.1 documentation, Session Basics [link](https://docs.sqlalchemy.org/en/21/orm/session_basics.html) | `read` |
| <a id="r3"></a>3 | SQLAlchemy 2.1 documentation, Data Manipulation with the ORM [link](https://docs.sqlalchemy.org/en/21/tutorial/orm_data_manipulation.html) | `read` |
| <a id="r4"></a>4 | Martin Fowler, Identity Map, catalog of "Patterns of Enterprise Application Architecture" [link](https://martinfowler.com/eaaCatalog/identityMap.html) | `read` |
| <a id="r5"></a>5 | SQLAlchemy 2.1 documentation, Relationship Loading Techniques [link](https://docs.sqlalchemy.org/en/21/orm/queryguide/relationships.html) | `read` |
| <a id="r6"></a>6 | Django 6.1 documentation, QuerySet API reference [link](https://docs.djangoproject.com/en/6.1/ref/models/querysets/) | `read` |
| <a id="r7"></a>7 | Django 6.1 documentation, Fetch modes [link](https://docs.djangoproject.com/en/6.1/topics/db/fetch-modes/) | `read` |
| <a id="r8"></a>8 | Hibernate ORM 7.4 User Guide, fetching, flushing, dynamic updates, best practices [link](https://docs.jboss.org/hibernate/orm/7.4/userguide/html_single/Hibernate_User_Guide.html) | `read` |
| <a id="r9"></a>9 | Ruby on Rails 8.1 Guides, Active Record Query Interface [link](https://guides.rubyonrails.org/v8.1/active_record_querying.html) | `read` |
| <a id="r10"></a>10 | jOOQ 3.21 manual, jOOQ as a SQL builder with code generation [link](https://www.jooq.org/doc/3.21/manual/getting-started/use-cases/jooq-as-a-sql-builder-with-code-generation/) | `read` |
| <a id="r11"></a>11 | sqlc documentation, Getting started with PostgreSQL, opened December 2026, newest release 1.32.0 [link](https://docs.sqlc.dev/en/latest/tutorials/getting-started-postgresql.html) | `read` |
| <a id="r12"></a>12 | sqlx documentation, macro `query!`, opened December 2026, newest release 0.9.1 [link](https://docs.rs/sqlx/latest/sqlx/macro.query.html) | `read` |
| <a id="r13"></a>13 | Dapper 2.1.79, Readme [link](https://raw.githubusercontent.com/DapperLib/Dapper/2.1.79/Readme.md) | `read` |
| <a id="r14"></a>14 | "A Short Guide to Hibernate 7", version 7.4 [link](https://docs.jboss.org/hibernate/orm/7.4/introduction/html_single/Hibernate_Introduction.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17 documentation, Message Flow [link](https://www.postgresql.org/docs/17/protocol-flow.html) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17 documentation, Message Formats [link](https://www.postgresql.org/docs/17/protocol-message-formats.html) | `read` |
| <a id="r17"></a>17 | Django 6.1 documentation, Model instance reference, "Specifying which fields to save" [link](https://docs.djangoproject.com/en/6.1/ref/models/instances/) | `read` |
| <a id="r18"></a>18 | SQLAlchemy 2.1 documentation, Configuring a Version Counter [link](https://docs.sqlalchemy.org/en/21/orm/versioning.html) | `read` |
| <a id="r19"></a>19 | Rails 8.1.4 source, `attribute_methods/dirty.rb` [link](https://raw.githubusercontent.com/rails/rails/v8.1.4/activerecord/lib/active_record/attribute_methods/dirty.rb) | `read` |
| <a id="r20"></a>20 | Ruby on Rails 8.1 Guides, Active Record Query Interface, optimistic locking [link](https://guides.rubyonrails.org/v8.1/active_record_querying.html#optimistic-locking) | `read` |
| <a id="r21"></a>21 | GitLab developer documentation, Transaction guidelines, opened December 2026 [link](https://docs.gitlab.com/development/database/transaction_guidelines/) | `read` |
| <a id="r22"></a>22 | PostgreSQL 17 documentation, Client Connection Defaults [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r23"></a>23 | GitLab developer documentation, QueryRecorder, opened December 2026 [link](https://docs.gitlab.com/development/database/query_recorder/) | `read` |
| <a id="r24"></a>24 | Rails 8.1 API, `ActiveRecord::QueryLogs` [link](https://api.rubyonrails.org/v8.1/classes/ActiveRecord/QueryLogs.html), and the project [sqlcommenter](https://google.github.io/sqlcommenter/) | `read` |
| <a id="r25"></a>25 | Django 6.1 documentation, Testing tools, `assertNumQueries` [link](https://docs.djangoproject.com/en/6.1/topics/testing/tools/) | `read` |
| <a id="r26"></a>26 | Alembic 1.20.1 documentation, Auto Generating Migrations [link](https://alembic.sqlalchemy.org/en/latest/autogenerate.html) | `read` |
| <a id="r27"></a>27 | Sam Saffron, "How I learned to stop worrying and write my own ORM", March 30, 2011 [link](https://samsaffron.com/archive/2011/03/30/How+I+learned+to+stop+worrying+and+write+my+own+ORM) | `read` |
| <a id="r28"></a>28 | GitHub, "Public Key Security Vulnerability and Mitigation", March 4, 2012 [link](https://github.blog/news-insights/the-library/public-key-security-vulnerability-and-mitigation/) | `read` |
| <a id="r29"></a>29 | Egor Homakov, "Hacking rails/rails repo", March 4, 2012 [link](https://homakov.blogspot.com/2012/03/how-to.html) | `read` |
| <a id="r30"></a>30 | Ruby on Rails 8.1 Guides, Action Controller Overview, strong parameters [link](https://guides.rubyonrails.org/v8.1/action_controller_overview.html) | `read` |
| <a id="r31"></a>31 | PostgreSQL 17 documentation, Query Planning, `random_page_cost` [link](https://www.postgresql.org/docs/17/runtime-config-query.html) | `read` |
| <a id="r32"></a>32 | Django 6.1 documentation, Query Expressions, `F()` and `Window` [link](https://docs.djangoproject.com/en/6.1/ref/models/expressions/) | `read` |
| <a id="r33"></a>33 | Django 6.1 documentation, Database transactions [link](https://docs.djangoproject.com/en/6.1/topics/db/transactions/) | `read` |
| <a id="r34"></a>34 | Ruby on Rails 3.1 Release Notes, "Identity Map" [link](https://guides.rubyonrails.org/3_1_release_notes.html) | `read` |
| <a id="r35"></a>35 | Ruby on Rails 4.0 Release Notes, "Remove IdentityMap" [link](https://guides.rubyonrails.org/4_0_release_notes.html) | `read` |
| <a id="r36"></a>36 | Microsoft, EF Core documentation, Tracking vs. No-Tracking Queries, opened December 2026 [link](https://learn.microsoft.com/en-us/ef/core/querying/tracking) | `read` |
| <a id="r37"></a>37 | PostgreSQL 17 documentation, PostgreSQL Limits [link](https://www.postgresql.org/docs/17/limits.html) | `read` |
| <a id="r38"></a>38 | SQLite documentation, Limits In SQLite, opened December 2026 [link](https://www.sqlite.org/limits.html) | `read` |
| <a id="r39"></a>39 | Django 6.1 documentation, Performing raw SQL queries [link](https://docs.djangoproject.com/en/6.1/topics/db/sql/) | `read` |
