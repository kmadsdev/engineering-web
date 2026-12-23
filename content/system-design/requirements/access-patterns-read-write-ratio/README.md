<!-- AD-07.04 | deep | M -->
# Access Patterns & Read/Write Ratio
`AD-07.04` [System Design](../../README.md) › Design Process › Requirements · about 65 minutes

A store can be sorted in only one way, and people ask it many different questions. An access pattern is one of those questions, with how it's asked and how often. The list of them decides how data should be stored, long before anyone names a database. After this page you can write that list, find the question that costs the most, and say which store should answer which question, with numbers.

**Needs**: [Functional Requirements](../functional-requirements/README.md). **Leads to**: [Cache-Aside](../../caching-strategies/cache-aside/README.md), [CQRS](../../event-patterns/cqrs/README.md), [Access-Pattern-First Modeling](../../../data-storage/non-relational-modeling/access-pattern-first-modeling/README.md), [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md), [Write Cost of Indexes](../../../data-storage/index-trade-offs/write-cost-of-indexes/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Six Hundred Drawers</a></td><td>How a tidier wall makes every customer wait five minutes</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Notebook, Tray & Signatures</a></td><td>Two ways to help without moving a drawer, and a rule that undoes them</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Pharmacy to Web Shop</a></td><td>Which part of a computer system is the drawer, the notebook and the tray</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Pattern Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Pattern Table</h3>
    <h8>Before the database</h8></td>
    <td nowrap><code>PT-04</code></td><td><a href="#pt-04">Query, Key, Rate, Size & Freshness</a></td><td>The columns that decide how data is stored</td></tr>
    <tr><td nowrap><code>PT-05</code></td><td><a href="#pt-05">Point, Range, Search & Aggregate Reads</a></td><td>Four shapes of question, and what each of them costs</td></tr>
    <tr><td nowrap><code>PT-06</code></td><td><a href="#pt-06">Read/Write Ratio</a></td><td>Why one shop has 194, 100 and 5 reads per write at the same moment</td></tr>
    <!-- Skew -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Skew</h3>
    <h8>Uneven load</h8></td>
    <td nowrap><code>SK-07</code></td><td><a href="#sk-07">Popular & Recent Keys</a></td><td>Why a small tray serves half of all customers, and when it doesn't</td></tr>
    <!-- Storage Choice -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Storage Choice</h3>
    <h8>From list to layout</h8></td>
    <td nowrap><code>SC-08</code></td><td><a href="#sc-08">Index, Replica, Cache & Precomputed Answer</a></td><td>Four ways to make reads cheap, and what each write pays</td></tr>
    <tr><td nowrap><code>SC-09</code></td><td><a href="#sc-09">One Store per Question</a></td><td>The storage plan of the whole shop, read off the list</td></tr>
    <tr><td nowrap><code>SC-10</code></td><td><a href="#sc-10">Split by Key</a></td><td>Which question stays on one server when the data no longer fits on one</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Layout on Disk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Layout on Disk</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>LO-11</code></td><td><a href="#lo-11">Scattered & Clustered Rows</a></td><td>The same 20 rows from 23 pages or from 4, page by page</td></tr>
    <tr><td nowrap><code>LO-12</code></td><td><a href="#lo-12">Row & Index Entry in Bytes</a></td><td>One order on its page and its line in the notebook, byte by byte</td></tr>
    <tr><td nowrap><code>LO-13</code></td><td><a href="#lo-13">Write Cost of Indexes</a></td><td>Six notebooks for one wall, measured: what each saves and what each costs</td></tr>
    <tr><td nowrap><code>LO-14</code></td><td><a href="#lo-14">Append & Update in Place</a></td><td>Why a store for many writes sorts later</td></tr>
    <!-- Cache & Copies -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cache & Copies</h3>
    <h8>How much, how old</h8></td>
    <td nowrap><code>CC-15</code></td><td><a href="#cc-15">Cache Size by Hit Ratio</a></td><td>Is a cache of 20 GB enough for 120 GB of copies?</td></tr>
    <tr><td nowrap><code>CC-16</code></td><td><a href="#cc-16">Read-Modify-Write</a></td><td>The question that no copy can answer: take one from stock</td></tr>
    <tr><td nowrap><code>CC-17</code></td><td><a href="#cc-17">Second Copy of the Data</a></td><td>When a number under every product costs 247 million rows a second</td></tr>
    <!-- Measurement -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measurement</h3>
    <h8>The list against reality</h8></td>
    <td nowrap><code>ME-18</code></td><td><a href="#me-18">Query Statistics (pg_stat_statements)</a></td><td>Three lines from a real database, read one by one</td></tr>
    <tr><td nowrap><code>ME-19</code></td><td><a href="#me-19">Reads That Write</a></td><td>A "last seen" line that makes the database write 29 times as many rows</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitLab's Last Activity, 2016</a></td><td>One timestamp per project, and three versions of when to write it</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Discord's Messages, 2015 to 2017</a></td><td>A list of questions chose the store, and the one that wasn't on it stopped it</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Facebook's Haystack, 2010</a></td><td>Photos that no cache holds, and three trips of a disk head for each</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Step by step</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Wall & Notebook</a></td><td>A sorted file, the wrong question, and a second list</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Whole Day, Favorites & Signatures</a></td><td>120 customers, one delivery, a tray, and a rule that turns reads into writes</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Five questions from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A pharmacy with a wall of drawers. No computer needed.

<a id="id-01"></a>
## `ID-01` Six Hundred Drawers
<!-- The Idea | A scene | How a tidier wall makes every customer wait five minutes -->
Marta's pharmacy has a wall of 600 drawers, one for each medicine. She sorted them the way people ask: by name. When Lena says "aspirin, please", Marta walks straight to A and is back in half a minute.

![A pharmacy wall with dozens of open wooden pigeonholes, with jars and boxes in them, and yellow boxes on the shelves below](./figures/pharmacy-wall.jpg)
*Figure 1: A wall like this has exactly one order. Whoever sorts it decides which question is quick. Pharmacy of the public hospital in Na Wa, Thailand. Photo: User:Mattes, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Hospital_Pharmacy.JPG). Scaled down.*

Once a day a delivery comes. It's always from one maker, with something for each of that maker's 30 drawers. They hang all over the wall, so filling them takes Marta half an hour.

Marta retires, and Tomás takes over. The half hour annoys him. One Sunday he sorts the wall by maker. Now the 30 drawers of a delivery hang side by side, and he fills them in ten minutes. He's proud of it until Monday, when Lena comes back.

![Four pictures. Marta finds aspirin at once in a wall sorted by name. Tomás sorts the wall by maker, and a delivery takes ten minutes. Lena asks for aspirin and he reads 300 labels. A line of people forms](./figures/two-walls.svg)
*Figure 2: The same drawers in another order. Each color is a maker, and the red circle is aspirin. The delivery won 20 minutes, and every customer lost four and a half.*

1. Marta's wall is sorted by name. Aspirin takes half a minute.
2. Tomás sorts by maker. The delivery takes 10 minutes and not 30.
3. Lena says "aspirin", and she doesn't know who makes it. Tomás reads label after label, a second for each. Sometimes the drawer is near the start and sometimes near the end. On average he reads 300 of 600, and that's 5 minutes.
4. A customer comes every 4 minutes, and each takes 5. The line grows until closing time.

Tomás did nothing foolish. His wall is *tidier* than Marta's. It's sorted for a question that's asked once a day, and the pharmacy lives from one that's asked 120 times.

<a id="id-02"></a>
## `ID-02` Notebook, Tray & Signatures
<!-- The Idea |  | Two ways to help without moving a drawer, and a rule that undoes them -->
Tomás doesn't want to move 600 drawers again. He takes an evening and writes a **notebook**: all names from A to Z, and next to each the number of its drawer.

![Tomás looks up aspirin in a notebook sorted by name, finds drawer 415, and walks to it. The wall is still sorted by maker](./figures/notebook.svg)
*Figure 3: The wall keeps its order, and the notebook adds a second one. Two steps, and no searching.*

Lena's aspirin now takes 15 seconds in the notebook and 30 seconds on the way: 45 in all. The price comes later. A new medicine has to be written down twice, on the wall and in the notebook. If somebody forgets the notebook, Tomás looks, finds nothing, and tells a customer "we don't have it" while it's lying in its drawer.

Then he notices something else. Half of all customers want the same thirty medicines. He puts a few packs of each on a **tray** on the counter. Now every second customer is served in ten seconds, and he doesn't go to the wall at all.

At the counter, 120 customers ask for something and 30 drawers are filled: 4 looks for each filling. At the wall, behind the tray, only 60 looks are left for the same 30, so 2 for each. That's the *read/write ratio*, and it depends on where you stand and count.

In spring a new rule arrives: whoever takes a pack out for a customer signs on a list at that drawer, with name, date and time. That takes a minute. No more customers come than before, and nobody asks for anything new. But from this day on, *looking* into a drawer means *writing*: 60 looks, and 90 times something is written.

![Two pictures. By day Tomás serves Lena from the tray and signs a list at the drawer for the next customer. With the cure he writes on one sheet on the counter, and carries it to the wall in the evening](./figures/tray.svg)
*Figure 4: The tray saves the walk. The signature brings it back, and one sheet on the counter takes it away again.*

![Bars of the work in a day. Marta 90 minutes, Tomás 610, with a notebook 100, with a tray 65, with signatures 125. A line marks the 480 minutes in which the shop is open](./figures/day.svg)
*Figure 5: One wall, five ways to run it. Only Tomás's first idea doesn't fit into the day, and a one-minute signature doubles the best one.*

| A day with 120 customers and one delivery | Customers | Delivery | Signatures | All |
|---|---:|---:|---:|---:|
| Marta: wall by name | 120 × ½ = 60 min | 30 min | | 90 min |
| Tomás: wall by maker | 120 × 5 = 600 min | 10 min | | 610 min |
| ... with a notebook | 120 × ¾ = 90 min | 10 min | | 100 min |
| ... and a tray | 60 × 10 s + 60 × 45 s = 55 min | 10 min | | 65 min |
| ... and signatures | 55 min | 10 min | 60 × 1 = 60 min | 125 min |

Look at the first and the third row. Marta's wall still beats Tomás's wall with its notebook. The best order for the wall is the one that the *most frequent* question wants, and a notebook is for the others. Tomás keeps his wall because ten minutes a day aren't worth another Sunday, and that's a good reason too.

The signatures have a cure as well. He puts one sheet on the counter, and everybody writes a line there in a few seconds. In the evening he goes along the wall once and carries the day's lines over. If the sheet gets lost, a day of signatures is gone. He has to ask whether that's allowed.

<a id="id-03"></a>
## `ID-03` From Pharmacy to Web Shop
<!-- The Idea |  | Which part of a computer system is the drawer, the notebook and the tray -->
A web shop has the same wall. Its products, customers and orders lie in a **database**, a program that keeps data safe and finds it again. It has an order too, and it's asked many different things in the same second: show me this teapot, what did I order last week, how much did we sell in March?

| Word | In the pharmacy | In plain words |
|---|---|---|
| **Access pattern** | "120 times a day somebody asks for a medicine by its name" | one question to the data, with how it's asked and how often |
| **Row** | a drawer | all that's stored about one thing |
| **Key** | the name, or the maker | what you must know to ask the question |
| **Read** | look into a drawer | get data without changing it |
| **Write** | fill a drawer, or sign its list | change data |
| **Index** | the notebook | a second list in another order, which says where the row is |
| **Cache** | the tray | a small, quick place for copies of what's wanted most |
| **Skew** | thirty of 600 medicines for half of all customers | a few things are asked for far more often than the rest |
| **Read/write ratio** | how many look, for each one who fills or signs | reads divided by writes |

**Where the picture stops being true.** Tomás opens one drawer. A computer always lifts out a whole piece of the wall with about a hundred drawers in it, even if it needs a single one. That makes neighbors even more important, and Level 3 shows how much. A pack on the tray is also missing in the drawer, while a copy in a computer takes nothing away from the original. But a copy can become outdated, and a pack of aspirin on the tray doesn't.

**Where you've met it.** The contacts in your phone are sorted by name. "What's Lena's number?" takes a moment. "Whose number ends in 42?" would mean reading them all, unless the phone keeps a second list. And some large pharmacies have a robot that puts every pack wherever it fits, without any order. Only the machine's own list knows where a pack is. One maker adds a "speed box" for the medicines that are wanted all the time. [[1]](#r1) That's a wall without order, a notebook and a tray.

**In one breath**: data can lie in only one order, so sort it for the question that's asked most often. Every other question needs a second list or a copy, and each of those has to be written as well. So before you choose where to store anything, write down who asks what, how often, and how often it changes.

What does such a list look like for a shop in which 9,000 pages are opened every second, and what do you read from it?

# Level 2: How it works
The pharmacy becomes a web shop. It's called Maré, and it has 2 million drawers and thousands of questions a second.

These words come up all the time from here on:

- A **server** is a computer that answers other computers over a network. `/s` means "a second": 46/s is 46 times a second.
- A **database** keeps data in **tables**. A table has rows, and each row has the same **columns**: number, name, price. PostgreSQL is a widely used database program.
- A **query** is a question to the database. `SELECT total FROM orders WHERE order_id = 7` asks for one column of one row.
- A **page** is the smallest piece that the database lifts out, 8,192 bytes in PostgreSQL. One page holds 120 orders here. Queries are compared by the number of pages that they touch.
- A **byte** is room for about one letter. 1 KB is 1,000 bytes, 1 MB a million, 1 GB a billion. KiB, MiB and GiB are slightly larger (1,024 instead of 1,000 at each step).
- A **hit** is a read that the cache can answer. After a **miss**, the database has to do it: that's a **load**.
- A **columnar copy** keeps the values of one column together, all quantities in one file and all prices in another. A report opens only the files that it needs.
- A **replica** is a second server that copies every change from the first, the **primary**, a moment later.

![Lena's phone asks a program. The program sends each question to one of four stores: a cache, a database, a search index and a columnar copy](./figures/parts.svg)
*Figure 6: One shop, four stores. Each is sorted for the questions that stand in its box.*

This is how one question goes through the shop:

1. Lena taps on the blue teapot. Her phone asks the shop's **program**, a list of instructions that a server carries out.
2. The program knows the kind of question: one product, by its number, and it may be a minute old.
3. So it asks the **cache** first. A product page is put together from about 11 pieces: the name with the price, the description, the reviews, the list of colors. Each piece has its own copy, and in 99 of 100 cases it's there.
4. After a miss it asks the **database**, which finds the row through an index, and leaves a copy in the cache.
5. If Lena orders, the program goes straight to the database. An order may not rest on an old copy.

## Reference shop
Maré is invented. Its values are chosen, the results are computed from them.

| Parameter | Value | Origin |
|---|---|---|
| Products | 2 M (million) | set |
| Orders | 1 M a day with 3 lines each, one line per product. In the busiest evening of a week 4 times the average: 46.3/s and 139 lines/s | set, calc |
| Page views | 9,000/s in that evening, so 9,000 / 4 × 86,400 = 194.4 M a day. One view shows one product | set, calc |
| Popularity | a few favorites and very many rare ones, both for products and for copies in the cache. Its measure is a "Zipf exponent" of 0.8, which [Popular & Recent Keys](#sk-07) explains | set |
| Placing an order | 5 statements (commands to the database) that write 7 rows: 1 order, 3 lines, 3 stock counters | set |
| Price changes | 200,000 a day = 2.3/s | set, calc |
| Cache | 100,000 reads/s for 9,000 views/s, so about 11 pieces for each page. 40 M different pieces (*fragments*) of 3 KB = 120 GB, 20 for each product. 99 % hits | set, calc |
| Database limit | 12,000 loads/s, so at least 88 % hits ([Cache-Aside](../../caching-strategies/cache-aside/README.md)) | set, calc |
| `orders` | 120 rows per page. One day has 8,334 pages, one year 365 M rows = 3,041,667 pages = 23.2 GiB | set, calc |
| Memory of the database for pages | 8 GiB | set |
| A visitor | opens a page every 30 s | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

**The example.** The blue teapot is product 31,007. On its best day it's opened 9,000 times, and four times somebody changes its row: two prices, one photo, one text. It's sold 139 times that day. (194.4 M views for 3 M order lines are 64.8 views per line, and 9,000 / 64.8 = 139. The whole shop has the same two numbers, but per second.) Lena is customer 4,711. She looks at the teapot, and later at her last 20 orders.

<a id="pt-04"></a>
## `PT-04` Query, Key, Rate, Size & Freshness
<!-- Pattern Table | Before the database | The columns that decide how data is stored -->
Tomás's mistake was a missing list. A list of *things* (products, customers, orders) says what exists. It doesn't say what has to be quick. For that you write one row per question.

| ID | Question | Key | Rate at peak | Size of the answer | May be old by | Skew |
|---|---|---|---:|---|---|---|
| Q1 | Show a product | product | 9,000/s | 1 row, 3 KB | 60 s | few popular ones |
| Q2 | List a category by price | category, price | 1,500/s | 24 products | 60 s | a few large categories |
| Q3 | Search by words | words | 500/s | 24 products | 5 min | popular words |
| Q4 | My last orders | customer, time | 200/s | 20 orders | 0 s for my own | the newest |
| Q5 | "Sold in 30 days" under a product | product | 9,000/s, with every Q1 | 1 number | 24 h | as Q1 |
| W1 | Place an order | new order | 46/s | 7 rows | must be exact | the newest |
| W2 | Take from stock (part of W1) | product | 139/s | 1 counter | must be exact | as Q1 |
| W3 | Change a price | product | 2.3/s | 1 value | must be exact | none |
| R1 | Sales of the last 30 days | time | 1 per night | reads 90 M lines | 1 day | none |

The rates of Q2 to Q4 and the column "may be old by" are **set**. The others come from the reference table.

- **The key decides the order.** Q1 and Q4 want the data sorted by different things. One table has one order, so one of the two gets a notebook or a copy.
- **"May be old by" decides whether a copy is allowed.** Q1 accepts 60 seconds, so a cache may answer. W2 accepts nothing, so only the original may.
- **Rate times size is what the network carries.** Q1: 9,000 × 3 KB of text = 27 MB a second, which is little. **calc**
- **Ask the people who own the product, not the tables.** "May the number of sold units be from yesterday?" saves more here than any index: [Second Copy of the Data](#cc-17) computes it.
- **Look for the questions that nobody lists**: exports, the search of the support desk, the deletion of a customer's data. In [Discord's case](#rc-21) a deletion was the one that hurt.

<a id="pt-05"></a>
## `PT-05` Point, Range, Search & Aggregate Reads
<!-- Pattern Table |  | Four shapes of question, and what each of them costs -->
"Aspirin, please" and "how many packs do we have in all?" are both one question. The first opens one drawer, the second all 600. The *shape* of a question tells you how much of the wall it touches.

![Four small tables of 64 pages. A point read touches one page, a range three neighbors, a search seven scattered pages, an aggregate all of them](./figures/shapes.svg)
*Figure 7: The shape of a question decides how much has to be read. Only the range can be repaired by sorting alone.*

| Shape | In the pharmacy | At Maré | What helps | Pages after one year (**calc**) |
|---|---|---|---|---:|
| **Point** | aspirin | one order by its number | an index on the key | 4 index + 1 table = 5 |
| **Range** | everything of one maker | Q4, my last 20 orders | neighbors in the answer are neighbors on disk | 4 + up to 20 = 24, or 5 if sorted for it |
| **Search** | something for a cough | Q3, words | a list of products for each word ([Inverted Indexes](../../../data-storage/index-types/inverted-indexes/README.md)) | depends on the words |
| **Aggregate** | how many packs in all? | R1, sales of 30 days | few columns of many rows, stored column by column | 90 M / 120 = 750,000 |

- **An aggregate has another cure.** No order of the rows helps, because all of them are needed. But a report needs only two columns of each row: the product (8 bytes) and the quantity (4). In a normal table the whole row comes along, with price, order number and all the rest: 750,000 pages × 8,192 bytes = 6.1 GB. So reports get a copy that's stored [column by column](../../../data-storage/engine-internals/row-vs-columnar-layout/README.md): one file with all the products, one with all the quantities. The report opens just those two, 90 M × 12 bytes = 1.1 GB, 5.7 times less. **calc**
- **4 and 5 are small because an index is a tree.** It's a notebook with a table of contents, which has a table of contents itself. A page at the bottom lists 366 orders, and each page above it lists 285 pages. So two steps reach 285 × 366 = 104,000 orders, three reach 30 M, and the fourth is enough for 365 M. By hand: an entry takes 20 bytes, so 407 fit on a page. PostgreSQL fills the bottom pages to 90 % and those above to 70 % [[19]](#r19). **calc** ([B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md)).

<a id="pt-06"></a>
## `PT-06` Read/Write Ratio
<!-- Pattern Table |  | Why one shop has 194, 100 and 5 reads per write at the same moment -->
"We have 194 reads per write" sounds like a fact about the shop. It's a fact about the place where somebody counted. In the pharmacy it was 4 to 1 at the counter and 2 to 1 at the wall, because the tray lies in between.

![Three boxes from left to right. Phone: 9,000 views and 46.3 orders, 194 to 1. Cache: 100,000 reads and 1,000 refills, 100 to 1. Database: 1,200 queries and 232 statements that write, 5 to 1](./figures/ratio.svg)
*Figure 8: Each place counts something else: pages and orders, pieces and their refills, queries and statements. Only the last box says what the database has to do.*

By hand: 9,000 / 46.3 = 194. 1 % of 100,000 reads miss, so 1,000 loads/s reach the database, and the 200/s of Q4 go there directly. On the other side are 46.3 orders × 5 statements = 232/s. 1,200 / 232 = 5.2. Many loads need several queries, so 5.2 is the lower end. **calc** The cache has taken away 99 % of its reads and not one order. Somebody who plans the database for "194 to 1" buys replicas for reads that the cache has already taken away.

| Real systems | Reads and writes | Source |
|---|---|---|
| Facebook's store for friends and likes, 2013 | 99.8 % reads = 499 : 1 | [[2]](#r2) |
| Facebook's photos, 2010, seen by the user | 80 to 100 billion views and 120 million uploads a day = about 670 to 830 : 1 | [[3]](#r3) |
| The same photos, at the servers that keep the files | 10 billion reads and 1.44 billion writes a day = 7 : 1 | [[3]](#r3) |
| Discord's messages, around the end of 2015 (told in 2017) | about 50/50 | [[4]](#r4) |
| 153 groups of cache servers at Twitter, 2020 | more than 35 % of the groups had over 30 % writes | [[5]](#r5) |

Rows two and three are the same day at the same company. Copies near the users answered most views, and each uploaded photo was written 12 times: in 4 sizes with 3 copies each. 120 M × 12 = 1.44 billion. **calc**

A ratio also hides three things:

- **How many rows.** The nightly report R1 is a single query. In one go it reads nearly as many rows as all customers in a day ([Query Statistics](#me-18)).
- **Writes that depend on a read.** Taking from stock is both, and it's the only place in the shop where customers wait for each other ([Read-Modify-Write](#cc-16)).
- **Reads that write.** A signature list, a view counter, a "last seen" ([Reads That Write](#me-19)).

**One row can have two ratios.** The teapot's text and price: 9,000 reads for 4 writes = 2,250 : 1. Its stock counter: 9,000 for 139 = 65 : 1. In one row together, each of the 139 sales would make the cached copy of text and photo outdated. So the counter gets a row of its own. **calc**

<a id="sk-07"></a>
## `SK-07` Popular & Recent Keys
<!-- Skew | Uneven load | Why a small tray serves half of all customers, and when it doesn't -->
Thirty of 600 drawers, 5 % of the wall, serve half of the customers. Almost everything that people ask for has such favorites, and the question is only how strong they are.

The usual description is **Zipf's law**: place 2 is asked for a bit less than place 1, place 100 much less, and place *r* gets a share proportional to 1 / r^s. Here *r* is the place in the list of favorites, and the exponent *s* says how steep the list falls. With 0, all are equally popular. With 0.8, place 10 gets 1 / 10^0.8 = 16 % of what place 1 gets, and place 100 gets 2.5 %. A study of web traffic in 1999 found 0.64 to 0.83 [[6]](#r6). Most groups of cache servers at Twitter lay between 1 and 2.5 [[5]](#r5). Maré has 0.8:

| The most popular of 2 M products | 0.1 % (2,000) | 1 % (20,000) | 10 % (200,000) | 50 % |
|---|---:|---:|---:|---:|
| Share of all views (**calc**) | 21 % | 37 % | 61 % | 86 % |

- **By hand**: the shares of all places have to add up to 1, and the sum of r^-0.8 over 2 M products is 86.59. The teapot stands on place 990. 990^-0.8 = 0.00401, divided by 86.59 = 0.0046 % of 194.4 M views = 9,010 a day. **calc**
- **Read the table from the right, too.** The less popular half still gets 14 % of the views. That's the long tail, and no small cache catches it. In [Facebook's case](#rc-22) the tail was the problem.
- **Never quote a hit ratio without the exponent and the number of keys.** How large a cache has to be is computed in [Cache Size by Hit Ratio](#cc-15).

Orders have no favorites. They have an **age**. A customer looks at an order until it arrives, then almost never. Facebook compared items less than a day old with items one year old: the new ones got more than 100 times as many requests, in all nine kinds of data [[7]](#r7).

| Orders of the last | Rows | Pages | Memory | Share of the year |
|---|---:|---:|---:|---:|
| 1 day | 1 M | 8,334 | 65 MiB | 0.27 % |
| 7 days | 7 M | 58,334 | 456 MiB | 1.9 % |
| 365 days | 365 M | 3,041,667 | 23.2 GiB | 100 % |

By hand: 7 M / 120 = 58,334 pages × 8 KiB = 456 MiB. **calc** The week that everybody reads fits into the database's 8 GiB of memory 17 times, and the year doesn't fit once. That works because new orders lie next to each other. If they were spread at random, each page of the year would hold two or three orders of this week, and nearly the whole year would have to stay in memory.

<a id="sc-08"></a>
## `SC-08` Index, Replica, Cache & Precomputed Answer
<!-- Storage Choice | From list to layout | Four ways to make reads cheap, and what each write pays -->
Notebook and tray have something in common: both store something twice. That's true for everything that makes reads cheaper. The reader saves, and each write pays.

| Means | In the pharmacy | What a read saves | What each write pays | Old by |
|---|---|---|---|---|
| **Index** | the notebook | from all pages to a few | one more place to write, at the same moment | 0 |
| **Replica** | a second pharmacy with the same wall | nothing for one query, but the readers are shared out | the whole write again, on each replica | the time a change needs to arrive, often milliseconds ([replication lag](../../../distributed-systems/replication-mechanics/replication-lag/README.md)) |
| **Cache** | the tray | the query itself | removing the old copy, and a miss for the next reader | up to its expiry time |
| **Precomputed answer** | a note "18 packs sold this month" | adding up, sorting | updating every answer that the change touches | as you choose |

- **Many reads per write** mean that many readers share the bill. With few, the copy costs more than it saves.
- **Replicas help little when there are many writes.** A replica holds everything, so it has to carry out every write too. Say a server can do 100 units of work a second, and the shop's writes need 80 (**set**). Then each server has only 20 left for reads, the replicas too. Five servers read 5 × 20 = 100 units: as much as a single server without any writes. **calc** (Repeating a write is taken to cost as much as the write itself.) From there on only splitting the data helps, so that each server gets a part of the writes.
- **Try them in this order**: index first, because it's never outdated. Then the cache, if an old answer is allowed. Then precompute. Replicas come last for speed, though most shops have one anyway, to survive the loss of a server.

<a id="sc-09"></a>
## `SC-09` One Store per Question
<!-- Storage Choice |  | The storage plan of the whole shop, read off the list -->
Now the list pays off. Each row goes to the store that its deciding column points at. **`Decision`** marks a choice for this shop.

| ID | Answered by | The column that decides |
|---|---|---|
| Q1 | the cache, filled from `products` by product number | rate, and 60 s are allowed |
| Q2 | an index on (category, price), behind the same cache | key: another order than Q1 |
| Q3 | a search index, brought up to date every few minutes | shape: words, and 5 min are fine |
| Q4 | an index on (customer, time), read on the primary | age: 0 s for my own orders |
| Q5 | one number per product, computed at night | rows per read, and 24 h are allowed |
| W1, W2 | PostgreSQL in one transaction (all of it happens or nothing), with the stock counter in its own row | it depends on a read, and must be exact |
| W3 | PostgreSQL, then the copy in the cache is deleted | rate: 2.3/s, any store could take it |
| R1 | a copy stored column by column, loaded once a day | size: 90 M rows, two columns |

Nine questions, four stores. (R1 and Q5 share the columnar copy's nightly run.) **`Decision`**: only PostgreSQL holds the truth. The cache, the search index and the columnar copy can be deleted and built again from it. If that isn't true for a copy, it isn't a copy any more, and nobody knows which of the two is right.

A smaller shop needs fewer. A hundredth of the traffic is 90 views/s, and the database can do 12,000 loads/s. There PostgreSQL answers Q1 to Q5 alone, with the same indexes. The list stays the same, only the rates change.

<a id="sc-10"></a>
## `SC-10` Split by Key
<!-- Storage Choice |  | Which question stays on one server when the data no longer fits on one -->
The pharmacy gets so large that it needs a second building. Which drawers go there? If medicines from A to L stay and M to Z move, "aspirin" is one walk to one building. "Everything of this maker" is now a walk to both.

When one server can't do the writes any more, the data is split over several. Each row goes to a server by one of its columns, the **shard key**. The pattern list chooses it: take the key of the question that's asked most and must be exact.

| Orders split over 10 servers by | Q4, my last orders (200/s) | "All sales of the teapot" | Placing an order (46/s) |
|---|---|---|---|
| customer | asks 1 server | asks all 10 | writes to 1 |
| product | asks all 10 = 2,000 queries/s | asks 1 | writes to up to 3, one for each line |

- **`Decision`**: by customer. Q4 and W1 stay on one server, and the sales of a product come from the columnar copy anyway. **calc**
- **A split doesn't help against one favorite.** All sales of the most popular product change the same stock row, and that row lies on one server, however many there are ([Hot Partitions](../../../distributed-systems/shard-operations/hot-partitions/README.md)).
- **It's hard to take back.** Another key means moving every row, as Tomás did on his Sunday. How to choose and change it is in [Choosing a Shard Key](../../../distributed-systems/shard-operations/choosing-a-shard-key/README.md).

What does a "page" cost, how is an index entry built, and why did Tomás's signature list double the work? That's the next level.

# Level 3: Under the hood
Pages, bytes and measurements. The outputs come from PostgreSQL 17.10 on an Apple M1 Max, and the programs lie next to this page.

<a id="lo-11"></a>
## `LO-11` Scattered & Clustered Rows
<!-- Layout on Disk | In slow motion | The same 20 rows from 23 pages or from 4, page by page -->
Lena asks for her last 20 orders. It's Monday in the pharmacy again: the wall is sorted for somebody else. Orders are stored as they arrive, and between two of Lena's orders lie thousands of other people's.

| Added for this level | Value | Origin |
|---|---|---|
| A small copy of the shop | 1,000,000 orders of one day, 20,000 customers with 50 orders each, 8,334 pages | set, measured |
| The yearly sale | 116,000 recorded clicks/s of 1 KB each: every tap and every scroll, not only page views. The most popular product sells 5.8 times/s, with 4 ms between reading and changing its stock | set |
| One page from the drive (an SSD, without moving parts) | 80 µs, and no page is in memory yet. 1 µs is a millionth of a second | set, from [Latency Numbers](../../capacity-estimation/latency-numbers/README.md) |

PostgreSQL can print how many pages a query touched. The same question, three walls:

```text
$ python3 pg.py plans
table: 8334 pages, 1,000,000 orders, 20,000 customers, 50 orders each
the last 20 orders of customer 4711     pages   rows thrown away  scan
1  sorted by arrival, no index          8,334            999,950  Seq Scan
2  sorted by arrival, with an index        23                  0  Index Scan
   levels of the index: 3
3  sorted by customer, with an index        4                  0  Index Scan
one order by its number: 4 pages. All orders counted: 8,334 pages
```

Row 1 is Tomás reading labels: every page, and 999,950 rows looked at and thrown away. Row 2 is his notebook: 3 pages of index and then 20 pages of the table. Row 3 is the wall sorted for this question. The table was rewritten in the order of the customers, so all 20 orders lie on one page.

![Slow motion in eight steps with two walls. Both read three index pages. On the left the orders come one by one from 20 different pages, on the right all 20 from a single page](./figures/scattered.svg)
*Figure 9: The notebook tells where the rows are. It doesn't bring them together. Page numbers from the small copy, 80 µs per page.*

| Time | Wall by arrival | Wall by customer |
|---:|---|---|
| 0 µs | Lena, customer 4,711, asks for her last 20 orders | the same question |
| 80 µs | top page of the index | top page of the index |
| 160 µs | middle page | middle page |
| 240 µs | leaf page: her 20 entries side by side | leaf page: the same |
| 320 µs | page 8234, 1 of her orders | one page, **all 20 orders, done** |
| 400 µs | page 8067, the 2nd order | |
| 1,040 µs | page 6734, the 10th order | |
| 1,840 µs | page 5067, the 20th order, **done** | |

- **By hand**: customer 4,711 orders once in 20,000 orders, and 20,000 / 120 = 167 pages. So two of her orders are never on one page. (3 + 20) × 80 = 1,840 µs against (3 + 1) × 80 = 320 µs. **calc**
- **On each left page, 119 of 120 rows are read for nothing.** They also take up room in memory that other pages could use.
- **On a [hard disk](../../../hardware-silicon/storage-hardware/hard-disks/README.md) the gap is felt.** A random read takes about 10 ms there: 230 ms against 40. **calc**
- **The wall by customer has Tomás's price.** New orders come from all customers at once. By arrival, 120 of them fill one page. By customer, each belongs on a different page, like Marta's delivery of 30 boxes to 30 drawers.
- **Who keeps the order?** PostgreSQL's `CLUSTER` sorts once, blocks all reads and writes meanwhile, and doesn't keep the order for new rows [[8]](#r8). MySQL's InnoDB always stores the rows in the order of the primary key [[9]](#r9), and so does Cassandra inside a partition ([Discord's case](#rc-21)). A third way is an index that holds all the wanted columns, so that nobody walks to the wall at all ([Covering Indexes](../../../data-storage/index-types/covering-indexes/README.md)).

![A narrow aisle between two high shelves full of medicine packs of all sizes. A robot arm on a mast stands on a rail between them](./figures/robot.jpg)
*Figure 10: A robot takes packs from the shelves in the pharmacy of the university hospital in Münster. The photo's description doesn't say in which order this one stores them. Photo: UKM Elisabeth Deiters-Keul, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Kommissionierroboter_in_der_Apotheke_der_Universit%C3%A4tsklinik_M%C3%BCnster.jpg). Scaled down.*

Some of these robots use *chaotic storage*: a pack goes wherever it fits, and only the robot's own list knows the place. That's row 2 in steel. A trade magazine gives about 14 seconds per pack for it, and about 4 seconds from a channel that holds only one medicine [[1]](#r1).

<a id="lo-12"></a>
## `LO-12` Row & Index Entry in Bytes
<!-- Layout on Disk |  | One order on its page and its line in the notebook, byte by byte -->
A drawer and its line in the notebook can be looked at. This is Lena's newest order as it lies on the disk:

```text
$ python3 pg.py row
row (8234,10) = 988090|4711|2026-12-21 23:42:50.976+00|47110|4|BRL
in the table: 7552 62 24 ba130f0000000000671200000000000000d73c2f2c06030006b800000000000004000942524c
page header: 504 512 8192 | rows on it: 120
in the index: 909 129 (8234,10) 24 67 12 00 00 00 00 00 00 00 d7 3c 2f 2c 06 03 00
```

`(8234,10)` is an address: page 8234, place 10. The row starts at byte 7,552 of its page and is 62 bytes long: 24 bytes of header (who wrote it, is it still valid) and then 38 bytes of data. The data is written in *hex*, two characters per byte, and numbers begin with their smallest byte:

| Bytes | Hex | Means |
|---:|---|---|
| 8 | `ba130f0000000000` | `order_id` 0x0f13ba = 988,090 |
| 8 | `6712000000000000` | `customer_id` 0x1267 = 4,711 |
| 8 | `00d73c2f2c060300` | `created_at`, microseconds since the year 2000 = 21 December 2026, 23:42:50.976 |
| 8 | `06b8000000000000` | `total_cents` 0xb806 = 47,110, so 471.10 |
| 2 | `0400` | `status` 4 |
| 4 | `0942524c` | `currency`: a length byte, then "BRL" |

![An index entry of 24 bytes: page and place 8234, 10, then two bytes of info, customer 4711 and the time](./figures/entry.svg)
*Figure 11: One line of the notebook. First where, then what it's sorted by: the customer and, for each customer, the time.*

- **120 rows per page, by hand**: 62 bytes are rounded up to 64, plus a pointer of 4 bytes at the start of the page = 68. (8,192 - 24) / 68 = 120.1. The page header says the same: the pointers end at 504 = 24 + 120 × 4, the rows begin at 512, and 8 bytes are free. **calc**
- **The entry repeats 16 bytes of the row**, the customer and the time. That's the second copy, and here you can see it: `67 12 00 ...` stands in both.
- **The order of the columns matters.** The entries are sorted by customer first and by time within one customer. So "the last 20 of customer 4711" is one piece of the list. "All orders of 21 December" is spread over the whole list, and this index doesn't help.

<a id="lo-13"></a>
## `LO-13` Write Cost of Indexes
<!-- Layout on Disk |  | Six notebooks for one wall, measured: what each saves and what each costs -->
If one notebook is good, are six better? Take an `orders` table of 200,000 rows and four questions about it: one order by its number, the last orders of one customer, the 20 newest, the 20 most expensive. Then add six indexes one by one, and insert 150,000 orders each time.

```text
$ python3 pg.py indexes
indexes   log per order   time per order   pages for 4 questions   the newest index
      0           96 B           3.6 µs                 6,668     -
      1          163 B           6.4 µs                 5,005     (order_id)
      2          254 B           7.0 µs                 3,352     (customer_id, created_at)
      3          320 B           7.5 µs                 1,689     (created_at)
      4          394 B           9.6 µs                    45     (total_cents)
      5          469 B          11.0 µs                    45     (status, order_id)
      6          545 B          14.3 µs                    45     (currency, order_id)
```

![Two bar charts. Pages for the four questions fall from 6,668 without an index to 45 with four, and stay there. The time per new order grows from 3.6 to 14.3 microseconds with six](./figures/indexes.svg)
*Figure 12: The first four indexes each answer a question. The last two answer none, and every new order still pays for them. Measured by pg.py on an Apple M1 Max.*

- **Reading, by hand**: without an index each of the four questions reads the whole table, 4 × 1,667 = 6,668 pages. Each index replaces one 1,667 by a handful. With four of them, 45 pages are left. **calc**
- **Writing**: each index adds about 75 bytes to the database's log, (545 - 96) / 6. The log is where every change is written first. An entry has 24 bytes, and the rest says where it belongs. **calc**
- **Time**: 14.3 µs with six indexes against 3.6 without = 4 times. The steps are uneven, and an earlier run of the same program gave 11.5 µs for six. Read the trend, not the step.
- **What this leaves out**: everything was in memory, all rows came in one transaction, and the log didn't hold the whole pages that PostgreSQL adds after each checkpoint (`full_page_writes = off`, here and in [Reads That Write](#me-19)). On a table larger than memory, an index in random order costs a page read and a page write per row. [Write Cost of Indexes](../../../data-storage/index-trade-offs/write-cost-of-indexes/README.md) measures that.
- **Does it matter?** For 139 order lines a second, no. For the 116,000 clicks a second of the yearly sale, 3.6 µs each keep 0.4 processor cores busy, and 14.3 µs keep 1.7 busy. **calc** The same index is free for one table and expensive for the next: rate decides.

An index that no question uses is Tomás keeping a notebook sorted by color. The view `pg_stat_user_indexes` shows how often each one was used. Look at it after a full month, because the index of the monthly report looks idle for 29 days.

<a id="lo-14"></a>
## `LO-14` Append & Update in Place
<!-- Layout on Disk |  | Why a store for many writes sorts later -->
Tomás's evening sheet is a design of its own: write each line where the pen is, and sort later. Stores for many writes work that way.

| Way to store 116,000 clicks/s of 1 KB | Written per second | Factor |
|---|---:|---:|
| Append each to the end of a file | 116,000 × 1 KB = 116 MB | 1 |
| Put each at once in its place, a random page of 8 KiB | 116,000 × 8,192 bytes = 950 MB | 8.2 |

- **When the second row holds**: the pages are chosen at random, and each is written out before a second click reaches it. If several clicks meet on one page in memory, it gets better. **calc**
- **Appending doesn't remove the sorting, it moves it.** A merge in the background does it (an *LSM tree*, as in Cassandra), or a job that writes one sorted file per hour. Until then a reader has to look in several places: on the wall and on the sheet. [B+ Trees vs LSM Trees](../../../data-storage/engine-internals/b-plus-trees-vs-lsm-trees/README.md) has the full bill.
- **Losing the sheet**: what's only in memory is gone after a crash. For clicks that may be fine, for orders it isn't. That's one more column for the list.

<a id="cc-15"></a>
## `CC-15` Cache Size by Hit Ratio
<!-- Cache & Copies | How much, how old | Is a cache of 20 GB enough for 120 GB of copies? -->
Tomás's tray holds 5 % of the medicines and serves half of the customers. Maré has 40 million cached pieces of 3 KB, 120 GB in all: about 20 for each of its 2 million products. Somebody proposes to save money with a cache of 20 GB. That's one sixth. Is it enough?

[zipf.py](zipf.py) computes two caches. "Ideal" always holds the most popular copies, because it knows the future. "LRU" throws out what wasn't read for the longest time, which is what a real cache can do.

```text
$ python3 zipf.py
small model, 400,000 keys, exponent 0.8, room for 1 key in 6
  ideal 67.7%   che 56.7%   sim 56.7%
40 M fragments of 3 KB, 100,000 reads/s
exponent    GB   ideal     LRU   misses/s with LRU
     0.8    10   59.8%   47.6%     52,396
     0.8    20   69.1%   58.5%     41,470
     0.8    40   79.7%   72.1%     27,853
     0.8    64   87.9%   83.2%     16,787
     0.8    78   91.5%   88.3%     11,666
     0.8   100   96.3%   95.1%      4,920
     0.6    20   48.8%   35.2%     64,787
     1.0    20   90.1%   86.1%     13,887
```

![Hit ratio against cache size. The real cache answers 58.5 percent with 20 GB and reaches the needed 88 percent only at 78 GB. A straight line shows the case without favorites](./figures/cache-size.svg)
*Figure 13: The favorites help, far above the straight line. But the curve is steep only at the start. Computed by zipf.py.*

- **No, 20 GB aren't enough.** 41,470 loads/s would reach a database that can do 12,000. The 88 % that it needs take 78 GB with LRU, which leaves 11,666.
- **Where do Maré's 99 % come from?** With 100 GB, LRU still misses 4,920 times a second. With 120 GB there's room for every copy. The last 1 % of misses has other causes, such as copies that have expired or are new ([Cache-Aside](../../caching-strategies/cache-aside/README.md) adds them up).
- **One value by hand.** The sum of r^-0.8 up to *n* is close to 5 × n^0.2 - 4.44. 20 GB hold 6.67 M copies, and that gives 111.4. All 40 M give 161.3. 111.4 / 161.3 = 69.1 %, the "ideal" of that row. **calc**
- **Can you trust the LRU column?** It comes from a formula, Che's approximation, which treats all keys as falling out after the same time without a read [[10]](#r10). In the small model at the top, a real LRU with 4 million reads gives the same 56.7 %.
- **Twice the memory doesn't halve the misses.** From 10 to 20 GB they fall by 21 %, from 20 to 40 GB by 33 %.
- **The last two rows are the warning.** The same 20 GB answer 35 % with exponent 0.6 and 86 % with 1.0. Whoever takes the exponent from a book buys the wrong cache. Count your own keys for a day.

The sizes are for the 3 KB of data only. Keys and bookkeeping come on top ([Cache & Memory Sizing](../../capacity-estimation/cache-memory-sizing/README.md)).

<a id="cc-16"></a>
## `CC-16` Read-Modify-Write
<!-- Cache & Copies |  | The question that no copy can answer: take one from stock -->
Two assistants see the last pack in the drawer, and both promise it to a customer. "Take one from stock" is neither a read nor a write. It's a write that depends on a read, so two of them on the same key can't happen at once. More replicas and a larger cache don't help, because only the original counts.

```sql
-- wrong: the program reads 5, another one reads 5, and both write 4
SELECT stock FROM stock WHERE product_id = 31007;
UPDATE stock SET stock = 4 WHERE product_id = 31007;

-- right: the database reads and writes in one step. 0 changed rows mean "sold out"
UPDATE stock SET stock = stock - 1 WHERE product_id = 31007 AND stock >= 1;
```

- **How often does it go wrong?** In the yearly sale the most popular product sells 5.8 times a second, with 4 ms between read and write. The chance that another sale starts in that gap is 1 - e^(-5.8 × 0.004) = 2.3 %. **calc** The teapot sells 139 times on its best day. There the mistake could hide for months.
- **There's a ceiling.** The row is locked until the transaction ends. If that takes 4 ms, one row can take at most 1 / 0.004 = 250 sales a second, however large the server is. **calc**
- **Mark these rows in your list.** They decide which data has to live together in one store with transactions. [Lost Updates & Write Skew](../../../data-storage/isolation-locking/lost-updates-write-skew/README.md) has the other cures.

<a id="cc-17"></a>
## `CC-17` Second Copy of the Data
<!-- Cache & Copies |  | When a number under every product costs 247 million rows a second -->
"Sold 4,170 times in the last 30 days" stands under the teapot. That's Q5, a small line of text. If each view counts the order lines, the teapot has 139 × 30 = 4,170 of them, if every day is like its best. The average view is worse, because the products that are looked at most also have the most lines: 27,400 per view. (90 M lines × 0.000305, the sum of the squared shares of all products. **calc**)

| Way to answer Q5 | Work | Age of the answer |
|---|---|---|
| Count at every view | 9,000 views/s × 27,400 = 247 M rows/s | 0 |
| Keep each answer for 1 h | at most 90 M lines / 3,600 s = 25,000 rows/s | up to 1 h |
| Add 1 to a row (product, day) at every sale | 139 more updates/s, and a view adds up 30 rows | 0 |
| Compute all of them once a night | 90 M rows a day, and a view reads 1 row | up to 24 h |

- **By hand, the second row**: if every product is asked for in every hour, each of the 90 M lines is read once an hour. 90 M / 3,600 = 25,000. **calc**
- **`Decision`**: once a night. The product team accepts 24 h, and the report R1 reads the same lines every night anyway. If they had asked for "now", it would be the third row, with 139 more updates a second in the shop's most important transaction.
- **The rule**: rows saved per read × reads, against rows written per change × changes. Here 27,400 × 9,000 against 139. Within a factor of 10, leave it. That limit is a judgment and no result: looking after a copy costs people, not rows.
- **What you owe afterwards**: one owner of the truth, a way to build the copy again, a number that says how old it is, and a check that compares both. Two models for reading and writing as a whole architecture are [CQRS](../../event-patterns/cqrs/README.md).

<a id="me-18"></a>
## `ME-18` Query Statistics (pg_stat_statements)
<!-- Measurement | The list against reality | Three lines from a real database, read one by one -->
The list is a guess until the shop is open. Then you count. PostgreSQL does it for you: the extension `pg_stat_statements` puts queries together that differ only in their values, and adds up calls, rows and pages [[11]](#r11).

```sql
SELECT calls, rows, shared_blks_hit + shared_blks_read AS pages, ...
FROM pg_stat_statements ORDER BY pages DESC;
```

The small copy of the shop, after 900 single orders, 200 customers' lists and one count:

```text
$ python3 pg.py stats
calls | rows | pages | rows_per_call | pages_per_call |                        query
-------+------+-------+---------------+----------------+------------------------------------------------------
     1 |    1 |  8334 |           1.0 |         8334.0 | SELECT count(*) FROM orders
   200 | 4000 |  4630 |          20.0 |           23.2 | SELECT order_id, total_cents FROM orders WHERE custo
   900 |  900 |  3600 |           1.0 |            4.0 | SELECT total_cents FROM orders WHERE order_id = $1
```

- **The first line was called once.** It read 8,334 pages, as many as all other 1,100 queries together (8,230), and returned a single row. `rows` counts what comes out, not what was looked at. Sort by pages, and never by calls only.
- **The second line is Lena's question** for 200 customers: 3 index pages + 20 table pages = 23. The 0.2 more are 30 customers whose entries begin on one leaf page and end on the next.
- **The third line** is a point read: 3 index pages and 1 page of the table. After a year the index is one level higher, and it's 5.
- **`$1` and `customer_id = ...`**: the values are gone, so this view can't show favorites. For those, count the keys in the program's log or in the cache.
- **What gets lost**: when there are more kinds of queries than `pg_stat_statements.max`, the least called ones are dropped. That's just where the nightly report stands. `dealloc` in `pg_stat_statements_info` counts how often this happened [[11]](#r11).

At Maré it's the same picture, only larger:

| Per day | Calls | Rows read | Share of the rows |
|---|---:|---:|---:|
| Loads for the cache, at least one row each | 21.6 M | 21.6 M | 11 % |
| Q4, my last 20 orders | 4.32 M | 86.4 M | 44 % |
| R1, the report over 30 days | 1 | 90 M | 45 % |

By hand: 1,000 loads/s at the peak are 250/s on average, × 86,400 = 21.6 M. Q4 has 50/s on average = 4.32 M calls with 20 rows each. **calc** One single query reads nearly as much as 26 million others. PostgreSQL protects its own memory from such a report: a large scan gets a ring of only 256 KB [[12]](#r12). The drive has no such protection. So the report goes to a replica or to the columnar copy.

Once a week, put the two lists side by side. A query that isn't in yours is an access that nobody planned. A rate that's off by three times means that the shop has changed, or the guess was wrong.

<a id="me-19"></a>
## `ME-19` Reads That Write
<!-- Measurement |  | A "last seen" line that makes the database write 29 times as many rows -->
Now the signature list. A team at Maré wants to show the support desk who's active at the moment. (This story is invented, the [next one](#rc-20) is real.) They add one line: with every page view, set `last_seen` in the customer's row.

| In the busy evening | Customer rows written/s | Rows written with orders/s | All |
|---|---:|---:|---:|
| Before | 0 | 46.3 × 7 = 324 | 324 |
| `last_seen` at every view | 9,000 | 324 | 9,324 |
| At most once in 5 minutes for each visitor | 900 | 324 | 1,224 |

By hand: 9,000 views/s, one per visitor every 30 s, are 270,000 visitors at a time. One write each in 300 s = 900/s. 9,324 / 324 = 29. **calc** The pages still come from the cache, so the graph of page views shows nothing unusual. The log, the replicas and the cleaning up get 29 times as many rows.

Then the support desk wants the list sorted, and somebody adds an index on `last_seen`:

```text
$ python3 pg.py shift
100,000 customers, each seen once            log per change  in-page changes
half-empty pages, no index on last_seen                80 B          100,000
half-empty pages, index on last_seen                  221 B                0
full pages, no index on last_seen                     243 B                0
full pages, index on last_seen                        309 B                0
```

![Left: without an index on last_seen only the row gets a new version. Right: with the index, the index on the number and the index on last_seen both get a new entry](./figures/hot.svg)
*Figure 14: PostgreSQL never overwrites a row, it writes a new version. If the page has room and no indexed column changes, that's all (left). Otherwise every index needs an entry for the new version (right).*

In the first row all 100,000 changes were what PostgreSQL calls *heap-only*: the new version lies on the same page, and no index needs an entry for it. It works only if no indexed column changes and the page has room [[13]](#r13). The index in the second row breaks the first condition. The new version still fits on the page, but both indexes need an entry for it. So not one change was heap-only, and the log grew from 80 to 221 bytes for each. At 9,000/s that's 2.0 MB/s where 0.7 would do. **calc**

The last two rows break the second condition. PostgreSQL fills pages to 100 % by default (`fillfactor`), so the first change of each row finds no room and goes to another page, with or without the index: 243 against 309 bytes. A table whose rows change all the time gets a lower `fillfactor`, 50 in this test.

**The cures, by what they save here:**

| Cure | Database writes/s | What you give up |
|---|---:|---|
| Keep it in the cache only, with an expiry of 5 minutes | 0 | the list is empty after a crash, and there's no history |
| Collect in memory, write each changed customer every 5 minutes | at most 900, in large batches | up to 5 minutes after a crash |
| Write only if the old value is older than 5 minutes | 900, each on its own | up to 5 minutes of accuracy |
| Drop the index on `last_seen` | still 9,000, at a third of the log if the pages have room | the sorted list |

Every Unix system had this problem. Each file has a time of last access, so reading a file causes a write. In 2007 the Linux developer Ingo Molnar called these updates "by far the biggest IO performance deficiency that Linux has today" [[14]](#r14). Since Linux 2.6.30 the default is the third cure: the time is written only if the file has changed since the last recorded access, or if that's more than a day old [[15]](#r15).

**The question for every review**: does this read write now?

<a id="rc-20"></a>
## `RC-20` GitLab's Last Activity, 2016
<!-- Real Cases | What happened | One timestamp per project, and three versions of when to write it -->
**What people saw.** GitLab stores projects and everything that happens in them. On 9 April 2016 an issue in its own tracker described a customer whose background jobs had piled up. Every push of code changed two columns in the row of its project: `last_activity_at` and a counter of pushes. The changes could "hammer the database to the point where the rate at which these locks get resolved is slower than the rate at which new locks are inserted" [[16]](#r16).

**What happened inside.** The project's row is the drawer with the signature list. All pushes to one project sign the same list, and only one can hold the pen: each waits for the lock of the one before. The report names a second cause: `last_activity_at` had an index, which was updated each time as well. That's the right half of Figure 14.

| When | What the program did when something happened in a project |
|---|---|
| Version 8.7 | `project.update_column(:last_activity_at, ...)`, each time [[17]](#r17) |
| 9 April 2016 | the issue. Stopgap: switch the updates off. Proposal: once every 60 seconds for each project |
| Version 8.8 | at most once in 60 s for each project, guarded by a lease (a lock that ends by itself) [[17]](#r17) |
| 15 September 2016 | a second issue: about 7,773 updates an hour, a number from the tracker of the team that runs GitLab.com [[18]](#r18) |
| Version 8.12 | at most once an **hour** [[17]](#r17) |

This is the program of version 8.12:

```ruby
RESET_PROJECT_ACTIVITY_INTERVAL = 1.hour

def reset_project_activity
  return unless project

  # Don't even bother obtaining a lock if the last update happened less than
  # 60 minutes ago.
  return if recent_update?
  return unless try_obtain_lease

  project.update_column(:last_activity_at, created_at)
end
```

**What decided.** In April it was the lock: many writes met on one row. How many isn't in the issue. The 7,773 an hour belong to September and to GitLab.com, and they are only 2.2 a second (**calc**). There the point was that nobody needed them: the column sorts a list of projects, and an hour more or less was accepted.

**One sentence doesn't fit the code.** The second issue says that the column is updated "every time an event is created". But versions 8.8 to 8.11 already had the limit of 60 seconds [[17]](#r17), so it can't be meant literally. With that limit, 7,773 writes in an hour come from at least 7,773 / 60 = 130 projects (**calc**). A limit of a minute holds back one busy project. It does nothing against many quiet ones with an event every few minutes, and a limit of an hour does. That's our reading, not GitLab's. How much the last step saved isn't in these sources.

**And the counter of pushes?** It got the limit of a minute in version 8.10. In 8.12 it left the database for Redis, a program that keeps its data in memory [[20]](#r20). That's the first cure of the table above, without the expiry.

**In the pharmacy**: whoever takes out a pack signs only if the last signature on that drawer is older than an hour.

<a id="rc-21"></a>
## `RC-21` Discord's Messages, 2015 to 2017
<!-- Real Cases |  | A list of questions chose the store, and the one that wasn't on it stopped it -->
**What people saw.** Discord is a chat service. In November 2015 it had 100 million stored messages in MongoDB, with one index on (channel, time). Then loading times became unpredictable [[4]](#r4).

**What happened inside.** Data and index no longer fitted into memory. The team wrote down its questions first: reads and writes were about 50/50, and the reads were "extremely random". A quiet voice server has perhaps 1,000 messages a year, and showing 50 of them could mean many random jumps on the disk. That's the left wall of Figure 9.

**What was changed.** They moved to Cassandra, with the wall sorted for the question "the newest messages of this channel":

```text
PRIMARY KEY ((channel_id, bucket), message_id)
              |           |        |
              |           |        sorted by time within the bucket: neighbors on disk
              |           about 10 days, so that no piece grows over 100 MB
              which channel: all of a bucket lies together
```

| When | What |
|---|---|
| November 2015 | 100 million messages in all, and memory is full |
| a week of testing before the switch | writes under 1 ms, reads under 5 ms |
| about 6 months after the switch | the database stops answering. It pauses for 10 seconds again and again, and one channel takes 20 seconds to load |
| January 2017, just over a year after the switch | over 120 million new messages a day = 1,389 a second on average (**calc**) |

**The question that wasn't on the list** was the deletion. The owners of that channel had deleted millions of messages and left one. Cassandra appends, so a deletion is a write too: a marker, called a *tombstone*, that stays for 10 days. To show a single message it had to read past millions of markers. The team cut their life from 10 days to 2, and the program now remembers which buckets are empty. The 2 days are safe only because a repair compares all copies every night. Without it, a server that missed the deletion could bring the message back after the marker is gone.

**In the pharmacy**: a maker gives up nearly all its medicines, but each drawer stays for ten days with a note "gone" in it. Whoever looks for the one that's left opens drawer after drawer and finds notes.

<a id="rc-22"></a>
## `RC-22` Facebook's Haystack, 2010
<!-- Real Cases |  | Photos that no cache holds, and three trips of a disk head for each -->
**What people saw.** Nothing broke. Facebook served over a million pictures a second at the peak, and the storage behind them became too expensive for what it could read [[3]](#r3).

**What happened inside.** Copies near the users caught the popular photos. But people also browse old albums, and those requests, the *long tail*, went through every cache to the disks. There a photo was a file. To read one file the disk had to look up the folder, then the file's record, then the photo.

![The tip of a metal arm with a tiny head, just above the mirror of a hard disk](./figures/disk-head.jpg)
*Figure 15: The head of a hard disk. For each random read this arm has to move and wait until the right spot comes round. Photo: Mfield, Matthew Field, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Hard_disk_head_on_platter.jpg). Scaled down.*

![Before: folder, file record and photo, three trips of the disk head. With Haystack: the place is in memory, one trip](./figures/haystack.svg)
*Figure 16: Two of three trips only asked where the photo is.*

**The value that decided.** Facebook's machine with 12 disks did 902 random reads a second in the paper's test. That's 75 for each disk, one in 13 ms. **calc** At three trips per photo the same disks deliver a third of the photos. The file record alone has 536 bytes in Linux. A machine with 10 TB of pictures of 77 KB (20 PB / 260 billion) holds 130 million of them, and 130 M × 536 bytes = 70 GB of records don't fit into its 48 GB of memory. **calc** (These two are our sums from the paper's averages, and not numbers of the paper.)

**What was changed.** Haystack puts millions of photos one after the other into one file of 100 GB. It keeps 10 bytes for each picture in memory: 1.3 GB instead of 70. So every read is one trip. The paper reports about 4 times as many reads per terabyte as before, at 28 % less cost.

**In the pharmacy**: for one pack Tomás walked three times. First to a list that says where the notebook lies, then to the notebook, then to the drawer. Now he has a tiny notebook in his pocket, and only the last walk is left.

# Build your own
A wall of drawers in a real file, with a counter for the pages that each question opens. It needs only Python 3.9 or later.

<a id="by-23"></a>
## `BY-23` Wall & Notebook
<!-- Build Your Own | Step by step | A sorted file, the wrong question, and a second list -->
The first step makes 600 medicines, sorts them, and writes them to a file: 20 drawers on a page, 30 pages. It keeps the first and last key of each page in memory, as a table of contents. Save it as `step1.py`, and all later steps in the same folder, because each one uses those before it.

```python
"""Step 1: a wall of 600 drawers in a file, and a counter for the pages that a question opens."""
import random, tempfile

A, B, C = "al be co do fe ga li me no pa", "bri cla dox fen lan mi pro ta vi zo", "cin dol lax mab ril xan"
NAMES = [a + b + c for a in A.split() for b in B.split() for c in C.split()]    # 10 x 10 x 6 = 600 invented names
NAMES[59] = "aspirin"
makers = [f"maker{i % 20 + 1:02}" for i in range(600)]                          # 20 makers with 30 medicines each
random.Random(1).shuffle(makers)
DRAWERS = list(zip(NAMES, makers))
NAME, MAKER = 0, 1                                                              # the two columns of a row

class Wall:
    def __init__(self, rows, order, per_page=20):
        self.order, self.opened, self.file = order, 0, tempfile.TemporaryFile()
        rows = sorted(rows, key=lambda row: row[order])                         # one wall has one order
        self.ends = []                                                          # first and last key of each page, in memory
        for i in range(0, len(rows), per_page):
            page = rows[i:i + per_page]
            self.file.write("\n".join(" ".join(row) for row in page).encode().ljust(1000))
            self.ends.append((page[0][order], page[-1][order]))

    def page(self, n):
        self.opened += 1
        self.file.seek(n * 1000)
        return [tuple(line.split()) for line in self.file.read(1000).decode().split("\n")]

    def find(self, key):                                                        # only pages that can hold the key
        return [row for n, (low, high) in enumerate(self.ends) if low <= key <= high
                for row in self.page(n) if row[self.order] == key]

if __name__ == "__main__":
    wall = Wall(DRAWERS, NAME)
    print(len(DRAWERS), "drawers on", len(wall.ends), "pages, sorted by name")
    print("aspirin:", wall.find("aspirin"), "| pages opened:", wall.opened)
```

```text
$ python3 step1.py
600 drawers on 30 pages, sorted by name
aspirin: [('aspirin', 'maker18')] | pages opened: 1
```

One page, because the table of contents names the only page on which "aspirin" can be. Now sort the wall as Tomás did, and ask both questions of both walls. New are two functions that use the order if it fits, and read label by label if it doesn't:

```python
"""Step 2: the same drawers, sorted by maker. What does each question cost now?"""
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall

def look_through(wall, column, value, only_one=False):      # the order doesn't help: label by label
    found = []
    for n in range(len(wall.ends)):
        found += [row for row in wall.page(n) if row[column] == value]
        if only_one and found: break
    return found

def by_name(wall, name):
    return wall.find(name) if wall.order == NAME else look_through(wall, NAME, name, only_one=True)

def by_maker(wall, maker):
    return wall.find(maker) if wall.order == MAKER else look_through(wall, MAKER, maker)

def pages(wall, ask, keys):                                 # pages per question, on average
    before = wall.opened
    for key in keys: ask(wall, key)
    return (wall.opened - before) / len(keys)

MAKERS = sorted({maker for _, maker in DRAWERS})
if __name__ == "__main__":
    print("pages per question   one medicine   all of one maker")
    for title, order in (("wall by name", NAME), ("wall by maker", MAKER)):
        wall = Wall(DRAWERS, order)
        print(f"{title:20}{pages(wall, by_name, NAMES):13.1f}{pages(wall, by_maker, MAKERS):19.1f}")
```

```text
$ python3 step2.py
pages per question   one medicine   all of one maker
wall by name                  1.0               30.0
wall by maker                15.5                2.0
```

By hand: someone who reads page after page and stops at the right one opens 1, 2, 3 ... or 30 pages, and (1 + 30) / 2 = 15.5 on average. In the scene it was half a minute against five. A maker's 30 drawers fill one and a half pages, so they always touch two.

Step 3 adds the notebook. It's a second wall, with small rows: a name and a page number.

```python
"""Step 3: a notebook, sorted by name, that says on which page of the wall a drawer is."""
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import MAKERS, by_maker, pages

class WallWithNotebook(Wall):
    def __init__(self, rows, order):
        super().__init__(rows, order)
        entries = [(row[NAME], str(n)) for n in range(len(self.ends)) for row in self.page(n)]
        self.notebook = Wall(entries, NAME, per_page=60)            # an entry is short: 60 fit on a page
        self.opened = 0

def by_notebook(wall, name):
    before = wall.notebook.opened
    entry = wall.notebook.find(name)                                # first the notebook ...
    wall.opened += wall.notebook.opened - before
    if not entry: return []
    return [row for row in wall.page(int(entry[0][1])) if row[NAME] == name]    # ... then one page of the wall

if __name__ == "__main__":
    wall = WallWithNotebook(DRAWERS, MAKER)
    print("aspirin:", by_notebook(wall, "aspirin"), "| pages opened:", wall.opened)
    print(f"one medicine {pages(wall, by_notebook, NAMES):.1f}, all of one maker {pages(wall, by_maker, MAKERS):.1f},",
          f"notebook {len(wall.notebook.ends)} pages")
```

```text
$ python3 step3.py
aspirin: [('aspirin', 'maker18')] | pages opened: 2
one medicine 2.0, all of one maker 2.0, notebook 10 pages
```

Now both questions cost two pages. The notebook itself takes 10 pages, a third of the wall, and somebody has to keep it up to date.

<a id="by-24"></a>
## `BY-24` Whole Day, Favorites & Signatures
<!-- Build Your Own |  | 120 customers, one delivery, a tray, and a rule that turns reads into writes -->
Step 4 plays a whole day. The customers have favorites: place *r* gets 1 / r^0.9. The tray holds the thirty medicines that last month's customers wanted most.

```python
"""Step 4: a whole day. 120 customers with a few favorites, one delivery, and a tray on the counter."""
import random
from collections import Counter
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import by_maker, by_name
from step3 import WallWithNotebook, by_notebook

def customers(n, s=0.9, seed=1):                            # Zipf: place r is asked for 1 / r^s times as often as place 1
    places = random.Random(0).sample(NAMES, 600)            # who is on place 1, 2, 3 ... stays the same all year
    return random.Random(seed).choices(places, [1 / r ** s for r in range(1, 601)], k=n)

def deliver(wall, maker):                                   # fill the 30 drawers of one maker
    if wall.order == MAKER: by_maker(wall, maker)
    else:                                                   # each box has its name on it
        for name, m in DRAWERS:
            if m == maker: by_name(wall, name)

def favorites(n):                                          # the n medicines that last month's 3,000 customers wanted most
    return {name for name, _ in Counter(customers(3000, seed=1000)).most_common(n)}

def day(wall, ask, tray=()):
    for name in customers(120):
        if name not in tray: ask(wall, name)                # what lies on the tray needs no page
    asked = wall.opened
    deliver(wall, "maker07")
    return asked, wall.opened - asked

if __name__ == "__main__":
    print("pages opened in a day      120 customers   1 delivery    all")
    for title, wall, ask, tray in (("wall by name", Wall(DRAWERS, NAME), by_name, ()), ("wall by maker", Wall(DRAWERS, MAKER), by_name, ()),
                                   ("... with a notebook", WallWithNotebook(DRAWERS, MAKER), by_notebook, ()),
                                   ("... and a tray of 30", WallWithNotebook(DRAWERS, MAKER), by_notebook, favorites(30))):
        a, d = day(wall, ask, tray)
        print(f"{title:25}{a:15,}{d:13}{a + d:7,}")
```

```text
$ python3 step4.py
pages opened in a day      120 customers   1 delivery    all
wall by name                         120           30    150
wall by maker                      1,759            2  1,761
... with a notebook                  240            2    242
... and a tray of 30                 128            2    130
```

These are the first four bars of Figure 5, counted in pages. By hand: 120 customers × 1 page + 30 boxes × 1 page = 150. With the notebook 120 × 2 + 2 = 242. The tray answered 56 of 120 customers, and the other 64 opened two pages each. Marta's wall is good with nothing added, because its order fits the question that comes 120 times.

Step 5 is the signature. Whoever opens a drawer writes its page back to the file.

```python
"""Step 5: a new rule. Whoever opens a drawer signs on the drawer's page. From now on, looking is writing."""
from step1 import DRAWERS, MAKER, NAME
from step3 import WallWithNotebook, by_notebook
from step4 import customers, favorites

class SignedWall(WallWithNotebook):
    written = 0

    def sign(self, name):                                   # the signature is a new version of the whole page
        self.write_page(self.where(name))

    def where(self, name):
        return int(self.notebook.find(name)[0][1])

    def write_page(self, n):
        self.written += 1
        self.file.seek(n * 1000); data = self.file.read(1000)
        self.file.seek(n * 1000); self.file.write(data)

def day(rule, tray):
    wall, pad = SignedWall(DRAWERS, MAKER), []
    asked = [name for name in customers(120) if name not in tray]
    for name in asked:
        by_notebook(wall, name)
        if rule == "at once": wall.sign(name)
        if rule == "in the evening": pad.append(name)       # a line on a pad: no page yet, and lost if the pad is lost
    for n in {wall.where(name) for name in pad}: wall.write_page(n)
    return len(asked), wall.opened, wall.written

if __name__ == "__main__":
    print("signature        drawers opened   pages read   pages written")
    for rule in ("none", "at once", "in the evening"):
        print("{:17}{:14}{:13}{:16}".format(rule, *day(rule, favorites(30))))
```

```text
$ python3 step5.py
signature        drawers opened   pages read   pages written
none                         64          128               0
at once                      64          128              64
in the evening               64          128              26
```

The pages read are the same in all three rows. "At once" writes one page for each opened drawer. "In the evening" writes 26, because several signatures of the day share a page, and it can never write more than 30. But if the program stops at noon, the pad is empty.

**Break it.** A new medicine arrives, and somebody forgets the notebook:

```python
"""Break it, twice. python3 break.py forgotten | cough"""
import sys
from step1 import DRAWERS, MAKER, NAME
from step2 import look_through
from step3 import WallWithNotebook, by_notebook

if sys.argv[1] == "forgotten":                              # a new medicine: on the wall, but not in the notebook
    new = ("zoprolan", "maker07")
    wall = WallWithNotebook(DRAWERS + [new], MAKER)
    old = WallWithNotebook(DRAWERS, MAKER)
    wall.notebook = old.notebook                            # the second write never happened
    print("notebook says:", by_notebook(wall, "zoprolan") or "we don't have it")
    print("the wall says:", look_through(wall, NAME, "zoprolan"))
    wrong = sum(by_notebook(wall, name) == [] for name, _ in DRAWERS)
    print("older medicines that the notebook can't find any more:", wrong)
if sys.argv[1] == "cough":                                  # a question for which nothing is sorted
    good_for = {name: "cough" if i % 50 == 7 else "other" for i, (name, _) in enumerate(DRAWERS)}
    wall = WallWithNotebook(DRAWERS, MAKER); wall.opened = 0
    found = [name for n in range(len(wall.ends)) for name, _ in wall.page(n) if good_for[name] == "cough"]
    print(len(found), "medicines for a cough | pages opened:", wall.opened, "of", len(wall.ends))
```

```text
$ python3 break.py forgotten
notebook says: we don't have it
the wall says: [('zoprolan', 'maker07')]
older medicines that the notebook can't find any more: 20
```

The first line is the failure from Level 1. The third is worse: the new drawer pushed others onto the next page, so the old notebook is now wrong about 20 medicines that nobody touched. A database changes the table and its indexes in one transaction, so that no reader ever sees one without the other. If your copy lives in *another* system, a cache or a search index, nobody does that for you.

And a question for which nothing is sorted:

```text
$ python3 break.py cough
12 medicines for a cough | pages opened: 30 of 30
```

Twelve answers, and all 30 pages. No error, just slow. That's how a missing row in the pattern list looks in production.

The delivery isn't signed here, as in the scene. The page's other programs print the tables of Level 3: `pg.py` (`plans`, `row`, `stats`, `shift`, `indexes`, needs PostgreSQL 17, its folder in `PGBIN`) and `zipf.py` (needs numpy).

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Five questions from easy to hard, with answers that have run -->
The answers to 1 to 4 are one program, `answers.py`, in the same folder as the steps. It begins like this, and each answer adds its part:

```python
"""Answers to the exercises. python3 answers.py 1 | 2 | 3 | 4"""
import sys
from step1 import DRAWERS, MAKER, NAME, NAMES, Wall
from step2 import by_maker, by_name, pages, MAKERS
from step4 import customers, favorites

```

**1.** Make "something for a cough" quick. How many pages does it open then?

<details><summary>Answer</summary>

Add a second list by complaint: one page of it holds all entries for "cough". Then the wall by name is opened once for each of the 12 medicines.

```python
if sys.argv[1] == "1":                                      # a list by complaint
    good_for = {name: "cough" if i % 50 == 7 else "other" for i, name in enumerate(NAMES)}
    wall = Wall(DRAWERS, NAME)
    by_complaint = Wall([(good_for[name], name) for name in NAMES], 0, per_page=60)
    names = [name for _, name in by_complaint.find("cough")]
    rows = [wall.find(name)[0] for name in names]
    print(len(rows), "medicines | list:", by_complaint.opened, "page, wall:", wall.opened, "pages")
```

```text
$ python3 answers.py 1
12 medicines | list: 1 page, wall: 12 pages
```

13 pages instead of 30. The list's cost grows with the *answer*, and the full look grows with the *wall*. At 60,000 drawers with still 12 medicines for a cough, it's about 13 pages against 3,000. If 2 % of the 60,000 were for a cough, it would be about 1,000 against 3,000.

</details>

**2.** The wall by name costs 30 pages per delivery, the wall by maker 2. How many deliveries a day would make Tomás's wall the better one, without a notebook?

<details><summary>Answer</summary>

120 × 1 + 30 × d = 120 × 15.5 + 2 × d, so d = 120 × 14.5 / 28.

```python
if sys.argv[1] == "2":                                      # how many deliveries a day turn the decision?
    cost = {o: (pages(Wall(DRAWERS, o), by_name, NAMES), d) for o, d in ((NAME, 30), (MAKER, 2))}
    even = 120 * (cost[MAKER][0] - cost[NAME][0]) / (30 - 2)
    assert abs(120 * 1 + 30 * even - (120 * 15.5 + 2 * even)) < 1e-6
    print(f"both walls cost the same at {even:.1f} deliveries a day")
```

```text
$ python3 answers.py 2
both walls cost the same at 62.1 deliveries a day
```

From 63 deliveries a day on, Tomás was right. The drawers and both walls are the same as before. Only the rates have changed, and with them the answer.

</details>

**3.** Marta keeps her wall by name and writes a notebook by *maker*. A maker calls all its medicines back. How many pages does Tomás open to collect the 30 packs, and is the notebook worth it?

<details><summary>Answer</summary>

```python
if sys.argv[1] == "3":                                      # a notebook by maker for the wall by name
    wall = Wall(DRAWERS, NAME)
    where = {row[NAME]: n for n in range(len(wall.ends)) for row in wall.page(n)}
    notebook = Wall([(maker, name) for name, maker in DRAWERS], 0, per_page=60)
    for maker in MAKERS: notebook.find(maker)
    spots = [len({where[name] for name, m in DRAWERS if m == maker}) for maker in MAKERS]
    print(f"notebook {notebook.opened / 20:.1f} pages, then {sum(spots) / 20:.1f} different pages of the wall. Without it: 30")
```

```text
$ python3 answers.py 3
notebook 1.0 pages, then 19.4 different pages of the wall. Without it: 30
```

About 20 pages against 30, so it hardly helps. The 30 drawers are spread over the wall, and the notebook doesn't move them together. An index is good for few rows out of many. When a question wants 5 % of the table, a database often prefers to read all of it. But if the question is only "*which* medicines do you have from this maker?", the notebook answers alone, with one page.

</details>

**4.** How large must the tray be so that 88 % of the customers never need the wall?

<details><summary>Answer</summary>

```python
if sys.argv[1] == "4":                                      # how large must the tray be?
    for n in (10, 30, 60, 120, 300):
        tray = favorites(n)
        hits = sum(name in tray for name in customers(100_000, seed=5)) / 100_000
        ideal = sum(r ** -0.9 for r in range(1, n + 1)) / sum(r ** -0.9 for r in range(1, 601))
        print(f"tray of {n:3}: {hits:5.1%} of the customers, with perfect knowledge {ideal:5.1%}")
    def answered(n): tray = favorites(n); return sum(name in tray for name in customers(100_000, seed=5)) / 100_000
    print("88 % need a tray of", next(n for n in range(300, 601, 10) if answered(n) >= 0.88), "medicines")
```

```text
$ python3 answers.py 4
tray of  10: 33.8% of the customers, with perfect knowledge 33.8%
tray of  30: 48.6% of the customers, with perfect knowledge 48.7%
tray of  60: 58.2% of the customers, with perfect knowledge 59.2%
tray of 120: 67.5% of the customers, with perfect knowledge 70.5%
tray of 300: 83.8% of the customers, with perfect knowledge 86.7%
88 % need a tray of 380 medicines
```

380 of 600, so no small tray does it. The first ten medicines get a third of the customers, and every further step brings less. The two columns drift apart because the tray is a guess: last month's 3,000 customers don't tell which of the rare ones comes next.

</details>

**5.** Write the pattern list for a chat: send a message, open a channel, search, count the unread ones. Which row reads more often than it seems, and which one is missing in most lists?

<details><summary>Answer</summary>

| Question | Key | Rate | May be old by | Store |
|---|---|---|---|---|
| Send a message | channel, time | as many as are sent | must be kept | append, sorted by (channel, time) |
| Open a channel: the newest 50 | channel, time | about as many as are sent | 0 s | the same, one range read |
| Search words | words | low | 1 min | a search index |
| Unread messages | user, channel | with every start of the app, **for each channel** | a few seconds | a counter per user and channel, in memory |

The unread count is asked for once per channel and not once per user. With 50 channels, that's 50 reads each time the app opens. Its counter is also changed whenever somebody reads, so it's a read that writes. The row that's usually missing is the deletion: of one message, of a channel, of everything a person ever wrote.

</details>

# Reference
Look something up: common mistakes, formulas, words and sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "Our ratio is 194 to 1, so we need read replicas" | That's the ratio at the phone. Behind the cache it's 5 to 1 ([Read/Write Ratio](#pt-06)) |
| "There's an index, so it's fast" | The index says where. 20 scattered rows still cost 20 pages ([Scattered & Clustered Rows](#lo-11)) |
| "One more index can't hurt" | Every new row pays for it, even if no question uses it ([Write Cost of Indexes](#lo-13)) |
| "80 % of the reads go to 20 % of the keys" | Only with one certain exponent. With 0.8 and 2 M keys, the top 10 % get 61 %. Measure it |
| "The report runs only once" | And in one go it reads nearly as many rows as all customers in a day ([Query Statistics](#me-18)) |
| "It's just a timestamp" | It turns each read into a write, all on the same row at worst ([GitLab](#rc-20)) |
| "Deleting makes it smaller" | In a store that appends, a deletion is a write, and readers step over it for days ([Discord](#rc-21)) |
| "First choose the database, then model the data" | The list of questions comes first. Often it needs only one store with the right order |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The sums of this page and its words -->
| To compute | Formula | Example |
|---|---|---|
| Pages for a range by index | levels + rows, if scattered | 3 + 20 = 23 |
| Pages for a range, clustered | levels + rows / rows per page, rounded up | 3 + 1 = 4 |
| Pages for reading everything | rows / rows per page, rounded up | 1,000,000 / 120 = 8,334 |
| Loads on the database | reads × (1 - hit ratio) | 100,000 × 0.01 = 1,000/s |
| Share of place *r* | r^-s / (sum of all r^-s) | 0.00401 / 86.59 = 0.0046 % |
| Is a copy worth it? | rows saved × reads against rows written × changes | 247 M against 139 |

| Word | Meaning |
|---|---|
| Clustered | the rows themselves lie in the order of a key |
| Heap-only update | a new version of a row that needs no new index entry |
| Hit ratio | share of the reads that the cache answers |
| Long tail | the many things that are rarely asked for, and together a lot |
| LRU | throw out what wasn't used for the longest time |
| LSM tree | a store that appends first and merges sorted files later |
| Read-modify-write | a write that depends on what was just read |
| Shard key | the column that decides on which server a row lies |
| Tombstone | a marker that says "deleted", until it's cleaned up |
| Zipf's law | the share of place *r* falls like 1 / r^s |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | "Robotic drug dispensing: the pharmacy goes digital", Pharmaceutical Technology, with quotes from the maker Omnicell [link](https://www.pharmaceutical-technology.com/features/robotic-drug-dispensing-digital-pharmacy/) | `read` |
| <a id="r2"></a>2 | Bronson et al., "TAO: Facebook's Distributed Data Store for the Social Graph", *USENIX ATC* 2013 [link](https://www.usenix.org/system/files/conference/atc13/atc13-bronson.pdf) | `read` |
| <a id="r3"></a>3 | Beaver, Kumar, Li, Sobel, Vajgel, "Finding a needle in Haystack: Facebook's photo storage", *USENIX OSDI* 2010, tables 3 and 4 [link](https://www.usenix.org/legacy/event/osdi10/tech/full_papers/Beaver.pdf) | `read` |
| <a id="r4"></a>4 | Vishnevskiy, "How Discord Stores Billions of Messages", Discord, January 13, 2017 [link](https://discord.com/blog/how-discord-stores-billions-of-messages) | `read` |
| <a id="r5"></a>5 | Yang, Yue, Rashmi, "A large scale analysis of hundreds of in-memory cache clusters at Twitter", *USENIX OSDI* 2020 [link](https://www.usenix.org/system/files/osdi20-yang.pdf) | `read` |
| <a id="r6"></a>6 | Breslau, Cao, Fan, Phillips, Shenker, "Web Caching and Zipf-like Distributions: Evidence and Implications", *IEEE INFOCOM* 1999, PostScript [link](https://pages.cs.wisc.edu/~cao/papers/zipf-like.ps.gz) | `read` |
| <a id="r7"></a>7 | Muralidhar et al., "f4: Facebook's Warm BLOB Storage System", *USENIX OSDI* 2014 [link](https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-muralidhar.pdf) | `read` |
| <a id="r8"></a>8 | PostgreSQL 17 documentation, CLUSTER [link](https://www.postgresql.org/docs/17/sql-cluster.html) | `read` |
| <a id="r9"></a>9 | MySQL 8.4 Reference Manual, 17.6.2.1 Clustered and Secondary Indexes [link](https://dev.mysql.com/doc/refman/8.4/en/innodb-index-types.html) | `read` |
| <a id="r10"></a>10 | Fricker, Robert, Roberts, "A versatile and accurate approximation for LRU cache performance", 2012 [link](https://arxiv.org/abs/1202.3974) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17 documentation, F.30 pg_stat_statements [link](https://www.postgresql.org/docs/17/pgstatstatements.html) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17.10, `src/backend/storage/buffer/README`, "Buffer Ring Replacement Strategy" [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/storage/buffer/README) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 documentation, 65.7 Heap-Only Tuples [link](https://www.postgresql.org/docs/17/storage-hot.html) | `read` |
| <a id="r14"></a>14 | Corbet, "Once upon atime", LWN.net, August 8, 2007 [link](https://lwn.net/Articles/244829/) | `read` |
| <a id="r15"></a>15 | mount(8), Linux manual page, option `relatime` [link](https://man7.org/linux/man-pages/man8/mount.8.html) | `read` |
| <a id="r16"></a>16 | GitLab issue 15094, "Updating `last_activity_at` and `pushes_since_gc` on every push can block the database", 9 April 2016 [link](https://gitlab.com/gitlab-org/gitlab-foss/-/issues/15094) | `read` |
| <a id="r17"></a>17 | GitLab, `app/models/event.rb` at the tags v8.7.0 to v8.12.0 [link](https://gitlab.com/gitlab-org/gitlab-foss/-/raw/v8.12.0/app/models/event.rb) | `read` |
| <a id="r18"></a>18 | GitLab issue 22213, "Throttle updates to `projects.last_activity_at`", 15 September 2016 [link](https://gitlab.com/gitlab-org/gitlab-foss/-/issues/22213) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17.10, `src/include/access/nbtree.h`, comment on the fill factors [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/access/nbtree.h) | `read` |
| <a id="r20"></a>20 | GitLab, `CHANGELOG` at the tag v8.12.0, entries on `pushes_since_gc` under 8.10.0 and 8.12.0 [link](https://gitlab.com/gitlab-org/gitlab-foss/-/raw/v8.12.0/CHANGELOG) | `read` |
