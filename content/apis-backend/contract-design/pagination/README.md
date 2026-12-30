<!-- ENG-14.32 | deep | M -->
# Pagination
`ENG-14.32` [Backend & APIs](../../README.md) › API Contracts › Contract Design · about 62 minutes

Pagination is the way to read a list that's too long for one answer: piece by piece, while the list goes on changing. It decides whether the last piece comes as fast as the first, and whether something is read twice or never. After this page you can build a list that a program can walk through from end to end, and you know what's still missing when it claims to have everything.

**Needs**: [GET (Retrieve data, safe, idempotent)](../../http-methods/get/README.md), [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md). **Leads to**: [Filtering & Sorting](../filtering-sorting/README.md), [Composite Indexes](../../../data-storage/index-types/composite-indexes/README.md), [Long-Running Operations](../long-running-operations/README.md), [Scatter-Gather Queries](../../../distributed-systems/shard-operations/scatter-gather-queries/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A village hall</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Thousand Cards on a Wall</a></td><td>Why a long list is copied in pictures of ten</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three New Cards</a></td><td>How cards get into two pictures, or into none, although Ida counts right</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Note with the Last Card</a></td><td>How a note about one card replaces the counting</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Order List of a Shop</a></td><td>The same wall in a computer, and the words that this page needs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Page Selection -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Page Selection</h3>
    <h8>Two rules for the next page</h8></td>
    <td nowrap><code>PS-05</code></td><td><a href="#ps-05">Offset Pagination</a></td><td>Why page 1,000 reads 100,000 rows to return 100</td></tr>
    <tr><td nowrap><code>PS-06</code></td><td><a href="#ps-06">Keyset Pagination</a></td><td>How one comparison jumps straight to the next page</td></tr>
    <tr><td nowrap><code>PS-07</code></td><td><a href="#ps-07">Sort Tie-Breakers</a></td><td>Why created_at alone loses orders that share a moment</td></tr>
    <tr><td nowrap><code>PS-08</code></td><td><a href="#ps-08">Opaque Cursors</a></td><td>What to put into a cursor, and why nobody else should read it</td></tr>
    <!-- List Contract -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>List Contract</h3>
    <h8>What the answer promises</h8></td>
    <td nowrap><code>LC-09</code></td><td><a href="#lc-09">Page Size & End of List</a></td><td>What limit=100 means, and how the client knows that it's finished</td></tr>
    <tr><td nowrap><code>LC-10</code></td><td><a href="#lc-10">Total Counts</a></td><td>Why "1 of 400,000" can cost far more than the page itself</td></tr>
    <tr><td nowrap><code>LC-11</code></td><td><a href="#lc-11">Backward & Random Access</a></td><td>What a user interface wants, and what a cursor can give</td></tr>
    <tr><td nowrap><code>LC-12</code></td><td><a href="#lc-12">Pagination Styles Compared</a></td><td>Which style for which list, and what each one costs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>The coffee in a third of a second</h8></td>
    <td nowrap><code>SM-13</code></td><td><a href="#sm-13">Four Pages in Slow Motion</a></td><td>What offset and cursor read while three orders come and three go</td></tr>
    <!-- Anatomy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Anatomy</h3>
    <h8>From the string to the block</h8></td>
    <td nowrap><code>AN-14</code></td><td><a href="#an-14">Bytes of Real Cursors</a></td><td>What Slack, Zendesk and GitLab write into their cursors</td></tr>
    <tr><td nowrap><code>AN-15</code></td><td><a href="#an-15">Page Depth Measured</a></td><td>What a deep page costs in rows, blocks and milliseconds</td></tr>
    <tr><td nowrap><code>AN-16</code></td><td><a href="#an-16">Row Comparison Traps</a></td><td>How a correct keyset query becomes as slow as OFFSET, or loses rows</td></tr>
    <!-- Consistency -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Consistency</h3>
    <h8>When the wall isn't still</h8></td>
    <td nowrap><code>CO-17</code></td><td><a href="#co-17">Mutable Sort Keys</a></td><td>Why a list sorted by updated_at can lose an order or show it twice</td></tr>
    <tr><td nowrap><code>CO-18</code></td><td><a href="#co-18">Commit-Order Gaps</a></td><td>How a sync misses an order that got its number before its commit</td></tr>
    <!-- Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Scale</h3>
    <h8>40 million orders</h8></td>
    <td nowrap><code>SC-19</code></td><td><a href="#sc-19">Snapshots & Bulk Export</a></td><td>When 400,000 requests should become one export</td></tr>
    <tr><td nowrap><code>SC-20</code></td><td><a href="#sc-20">Cross-Shard Pagination</a></td><td>How to merge many sorted lists, and what the cursor then holds</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three companies, one step</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Shopify's Page Numbers</a></td><td>How deep pages of some shops slowed down others</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Slack's Three Systems</a></td><td>How an API with no pages got pages without breaking its clients</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Zendesk's Missing Minute</a></td><td>An export that holds back the last minute on purpose, and sends some tickets twice</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Four small files</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">List with an Offset</a></td><td>Step 1: a list that loses three orders, although it counts right</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Keyset & Sealed Cursor</a></td><td>Steps 2 and 3: go on behind an order, and wrap the place into a string</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">API, Client & Broken Notes</a></td><td>Step 4: a real server and a client that walks, then two ways to break it</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four exercises with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">Common Mistakes</a></td><td>What people get wrong about pages, and what's true</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Formulas & Glossary</a></td><td>Three sums, and the terms with their image from the hall</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A wall of cards, a camera and a coffee. No computer needed.

<a id="id-01"></a>
## `ID-01` Thousand Cards on a Wall
<!-- The Idea | A village hall | Why a long list is copied in pictures of ten -->
In the hall of a village hangs a notice board, and it has grown along the whole wall. 1,000 cards hang on it: "Kittens to give away", "Choir on Tuesday", "Bicycle, almost new". Each card has a date and a number, and they hang in rows of ten. The newest card hangs at the front, at the top left, and the oldest at the very end.

![A stairwell with a gray board on the wall. More than ten sheets of paper hang on it in rows, beside a wooden door](./figures/village-board.jpg)
*Figure 1: The board in the town hall of Villard-Reculas, a village in the French Alps. Its sheets hang in rows, like Ida's cards. But on her wall a new card goes to the front, and every other card moves on. Photo: DimiTalen, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Bulletin_board_in_the_town_hall,_Villard-Reculas,_2026.jpg). Scaled down.*

Ida wants all of them for the village paper. Her camera gets ten cards into a picture, so she needs 100 pictures. The paper gave her a rule for each picture, and it sounds perfectly safe: **skip the cards you have, then take the next ten.** For picture 2 she skips 10. For picture 3 she skips 20.

![A wall with cards in rows of ten, numbered from 4730 at the top left downward. Ida stands beside it with a camera, and the second row, 4720 to 4711, is framed](./figures/wall.svg)
*Figure 2: The newest card, 4730, hangs at the front. Picture 2 is row 2: she skips ten cards and takes the next ten, 4720 to 4711.*

There's one small trouble with this rule, and one big one. The small one: she has to count from the front each time. For the last picture she counts 990 cards to photograph ten. The big one comes with the coffee.

<a id="id-02"></a>
## `ID-02` Three New Cards
<!-- The Idea |  | How cards get into two pictures, or into none, although Ida counts right -->
After picture 2 Ida drinks a coffee. Meanwhile Bruno, the caretaker, pins up three new cards. New cards go to the front, so all the others move on by three places. Ida comes back, skips 20 and takes her picture.

![Four pictures. Ida has taken row 2, 4720 to 4711. Bruno pins 4733, 4732 and 4731 to the front. Ida skips 20 cards and photographs 4713 to 4704. At home she finds 4713, 4712 and 4711 in picture 2 and in picture 3](./figures/coffee.svg)
*Figure 3: Ida counted right. But "skip 20" speaks about places, and the cards have changed their places.*

Three cards twice in the paper: that's embarrassing, but at least she can see it. The next thing she can't see. Before picture 4 Bruno takes three old cards down, all of them from the first two rows. The others close up.

![The wall before and after. Above, 4728, 4725 and 4719 are crossed out, and 4703 to 4701 hang at the start of row 4. Below, the cards have closed up, 4703 to 4701 hang at the end of row 3, and picture 4 frames row 4, which begins with 4700](./figures/gap.svg)
*Figure 4: 4703, 4702 and 4701 slipped from row 4 into row 3 while nobody was looking. Ida has finished row 3, so no picture shows them.*

Four pictures, 40 cards, just as many as she expected. Yet three are there twice and three are missing. Nothing at home tells her which ones are missing, or that any are.

<a id="id-03"></a>
## `ID-03` Note with the Last Card
<!-- The Idea |  | How a note about one card replaces the counting -->
Ida changes her rule. After each picture she writes down the last card in it: **"3 May, number 4711"**. For the next picture she doesn't count. She looks for that card and goes on below it.

![The wall with three new cards at the front. Ida's note says: last card, 3 May, number 4711. The frame of picture 3 begins right behind that card, at 4710, and ends with 4701](./figures/note.svg)
*Figure 5: The same wall after the same coffee. The note names a card, not a place on the wall, so picture 3 begins with 4710, whatever happened at the front.*

- **New cards at the front** don't disturb her. They hang before 4711, and she goes on behind it.
- **Old cards that disappear** don't disturb her either. What comes after 4711 still comes after 4711.
- **What if 4711 itself is gone?** The wall is sorted. She still sees where it would hang: behind 4712 and before 4710.
- **Why the number, and not just the date?** Three cards are from 3 May: 4712, 4711 and 4710. A note that only says "3 May" sends her on to the cards of 2 May, and 4710 is lost.

The note has a price. With "skip 560" Ida gets picture 57 at once. With notes nobody can say where picture 57 begins: she can start behind a card or at a date, but not at a number of pictures. And the three new cards aren't in her pictures at all: they came to the front after she had left it. For those she has a second note, with the first card of picture 1: "6 May, number 4730". Next week she starts at the front again and stops at the first card that isn't newer than this note, whether 4730 still hangs there or not. That finds cards that went to the front. It doesn't find cards that were corrected or taken down in the meantime. Level 3 deals with those.

<a id="id-04"></a>
## `ID-04` Order List of a Shop
<!-- The Idea |  | The same wall in a computer, and the words that this page needs -->
Every list on a screen is such a wall. A shop has thousands of orders, the newest first, and a program that wants all of them gets a piece at a time. The piece is called a **page**, and between two pages customers go on buying. Then it depends on what the program asks for: "skip 20 orders", or "what comes after order 4711"?

```mermaid
sequenceDiagram
    participant C as The program<br/>(Ida)
    participant S as The shop's computer<br/>(the wall)
    C->>S: The first ten orders, please
    S->>C: 4730 to 4721, "your place: 4721"
    C->>S: Ten more, after 4721
    S->>C: 4720 to 4711, "your place: 4711"
    Note over S: three new orders<br/>come in
    C->>S: Ten more, after 4711
    S->>C: 4710 to 4701, "your place: 4701"
```
*Figure 6: The shop's computer writes the note, and the program only hands it back. The new orders don't disturb anybody.*

| Word on this page | In the village hall | In plain words |
|---|---|---|
| **List** | the wall, sorted by date and number | many things of the same kind, in a fixed order |
| **Page** | a picture with ten cards | the piece of the list that comes in one answer |
| **Offset** | "skip 20" | how many things to pass over from the front |
| **Cursor** | the note "3 May, number 4711" | a mark that says where the last page ended |
| **Sort key** | the date | what the list is sorted by |
| **Tie-breaker** | the number on the card | what decides if two things have the same sort key |
| **Walk** | all 100 pictures | reading the list from the first page to the last |

**Where the picture stops being true.** Ida sees the whole wall at a glance and finds 4711 with her eyes. A computer sees nothing at a glance: it needs a sorted list of all the numbers, like the pages at the end of a book that say where each word stands. Without it, it has to look at every order to find one. And on the wall a card is either there or not. In a computer an order gets its number first and is saved a moment later. In between nobody else can see it, as if a card with a number were still in somebody's pocket. Level 3 shows how Ida can miss such a card even with her note. And a card on this wall never moves by itself. If the wall were sorted by the last correction, a corrected card would jump to the front, and Ida's note would no longer help her with that card.

**Where you've met it**

- **A book without a bookmark.** "I was on page 212" fails if you go on in another edition. A bookmark in your own copy doesn't.
- **A feed on your phone.** You scroll, and a post that you've just read comes again. That can be the coffee: somebody posted while you were reading, and the app counted places.
- **A shop with "page 2 of 38".** Between two clicks something is added or sold out, and one article moves from one page to the other.

**In one breath.** Ida copies a long wall of cards in pictures of ten, and if she counts places ("skip 20"), three new cards at the front make her photograph three cards twice, and three cards that are taken down make her miss three others without noticing. So she notes the last card instead, with date and number, and goes on right behind it: a card keeps its place in the order, no matter how many come or go before it. The price is that she can't jump to picture 57 anymore, and that she has to come back later for what's new.

So a page needs a mark that names a card. What does this mark look like in the messages between the two programs, who writes it, and what does the shop's computer do with it so that page 400,000 is as fast as page 1?

# Level 2: How it works
The wall grows. A big shop has 40,000,000 orders, and Ida is now a **sync client**: a program that copies them all, for example into the shop's bookkeeping. The wall is a table in a database, and Bruno is every customer who buys something and every clean-up that deletes something.

| Word | In plain words |
|---|---|
| **Table**, **row** | a list with fixed columns, and one line in it. One order is one row |
| **Database** | the program that keeps the tables and lets many others read and write at once. **PostgreSQL**, **MySQL** and **SQLite** are three of them |
| **Query**, **SQL** | a question to the database, and the language in which it's asked: `SELECT` reads, `WHERE` chooses rows, `ORDER BY` sorts, `LIMIT 100` stops after 100 rows, and `OFFSET 20` throws 20 away before |
| **Index** | a sorted register next to a table, like the one at the end of a book. It finds one entry among millions in a few steps, and the next entries stand right behind it |
| **Commit** | the moment from which a change counts, and others can see it |
| **API**, **endpoint** | the way in which programs ask a service for something, and one address of it |
| **GET** | a request that only reads. What stands behind the `?` in its address are the parameters |
| **JSON** | a way to write named values as text: `{"id":4711}` |
| **[API key](../../../security/authentication/api-keys/README.md)** | a secret string that a program sends with each request, so that the service knows who's asking |
| **Byte** | the unit for sizes. A plain letter takes one, so 26,210 bytes are about ten pages of a book |
| **Header** | a line `Name: value` at the top of a message, before its content |

```mermaid
flowchart TB
    C["Sync client<br/>(Ida)"] -->|"GET /v1/orders<br/>?limit=100&cursor=..."| A["API server<br/>opens and writes cursors"]
    A -->|"100 orders,<br/>next_cursor"| C
    A -->|"101 rows<br/>after this place"| I["Index<br/>sorted by time and id"]
    I -->|"where each row lies"| T["Table<br/>40,000,000 orders"]
```
*Figure 7: The parts of a list with cursors. The client carries the note, the API server writes and reads it, and the index finds the place.*

One request on its way:

1. The client asks for `limit=100` and hands back the cursor of the last page. For the first page it has none.
2. The API server opens the cursor. In it stands the last order of the last page: its time and its id.
3. The database goes to that place in the index and reads the next 101 entries.
4. The server sends 100 of them. Order 101 only tells it that there's more.
5. It writes the time and the id of order 100 into a new cursor, and the client keeps it.

This is a whole answer, with two orders per page instead of 100, so that it fits here. It comes from the small API that you build at the end of this page. The request is `GET /v1/orders?limit=2&cursor=...`, with the cursor of page 1:

```text
$ python3 step3.py answer
{
 "data": [
  {
   "id": 4728,
   "created_at": "2026-05-09"
  },
  {
   "id": 4727,
   "created_at": "2026-05-08"
  }
 ],
 "has_more": true,
 "next_cursor": "LFAuKUJv6s1Ao9G-WzEsWyIyMDI2LTA1LTA4Iiw0NzI3XSwiY3JlYXRlZF9hdCBkZXNjIl0"
}
```

- `data` holds the orders of this page, 4728 and 4727.
- `has_more` says that the list goes on.
- `next_cursor` is the note: "after 4727". It looks like noise, and that's on purpose ([`PS-08`](#ps-08)).

## Reference list
`GET /v1/orders` belongs to Orchard, a fictional platform for online shops. **set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

| Parameter | Value | Origin |
|---|---|---|
| Orders of the biggest shop | 40,000,000, newest first | set |
| New orders of all shops | 2,000,000 a day, and each is changed three times later | set |
| Page | `limit=100`, 26,210 bytes | set |
| Pages of a whole walk | 400,000 | calc: 40,000,000 / 100 |
| Request and answer on the road | 80 ms there and back | set |
| Requests that one API key may send | 100 a second | set |
| Connections to the database | 100, all equally busy | set |
| Order of the list | `created_at` downward, then `id` downward: the newest first, as people want it. A copy that has to stay up to date reads the other way round, by the last change ([`CO-17`](#co-17)) | set |
| Example orders | 4730 to 3731, three a day. 4712, 4711 and 4710 are from 3 May 2026, all with the same `created_at` | set |
| Database | PostgreSQL 17, or SQLite in "Build your own" | set |

Outside, Orchard's orders have names such as `ord_7Q2M9KX4`. This page prints the numbers of their rows, because you can see their order.

<a id="ps-05"></a>
## `PS-05` Offset Pagination
<!-- Page Selection | Two rules for the next page | Why page 1,000 reads 100,000 rows to return 100 -->
"Skip 20, take ten" is the rule that everybody writes first. It needs one line of SQL, and a user can type any page number:

```sql
-- GET /v1/orders?page=3&per_page=10
SELECT * FROM orders WHERE shop_id = 817
ORDER BY created_at DESC, id DESC LIMIT 10 OFFSET 20;
```

The database has no way to jump to place 21. An index knows where 4711 stands, but not that it's the twentieth. So the database does what Ida does: it reads from the front, throws 20 rows away and returns ten. The manual of PostgreSQL says that skipped rows "still have to be computed inside the server" [[1]](#r1).

- **One deep page.** Page 1,000 with 100 orders each reads 1,000 × 100 = 100,000 rows and returns 100 of them (**calc**).
- **A whole walk.** Page 1 reads 100 rows, page 2 reads 200, and so on. For *n* pages of *s* rows that's *s* × *n* × (*n* + 1) / 2, because 1 + 2 + 3 + ... + 100 is 100 × 101 / 2. Ida touches 10 × 100 × 101 / 2 = 50,500 cards for her 1,000. The big shop's 400,000 pages touch 8,000,020,000,000 rows (**calc**, `walk.py`).
- **Twice the list is four times the walk**, because the number of pages stands in the formula twice.

And the places move, as in Level 1. An insert before your place shows you rows again, a delete before it hides rows from you.

Some services set a limit for it. Zendesk answers `400` to a page number behind the first 10,000 records since 15 August 2023, and points to cursors [[20]](#r20). GitLab has a largest offset too, and whoever runs their own GitLab can change it [[7]](#r7).

**When it's still right**: a list that's short (some thousand rows), read by people who want to see "page 3 of 12", where a double or a missing row does no harm.

Sources: [[1]](#r1)[[7]](#r7)[[20]](#r20)

<a id="ps-06"></a>
## `PS-06` Keyset Pagination
<!-- Page Selection |  | How one comparison jumps straight to the next page -->
Ida's note as a query: "the ten orders that come after 3 May, number 4711". The **keyset** is the set of columns that fix the order of the list, here `created_at` and `id`. Other names for the same thing are seek method and cursor pagination.

```sql
-- the last page ended with created_at = '2026-05-03', id = 4711
SELECT * FROM orders WHERE shop_id = 817 AND (created_at, id) < ('2026-05-03', 4711)
ORDER BY created_at DESC, id DESC LIMIT 10;
```

`(created_at, id) < (x, y)` compares two rows like two words in a dictionary: first the first column, and only if that's equal the second [[2]](#r2). "Smaller" means older here, so it means "further down in the list".

![An index with three pages of ten entries. The way called OFFSET 20 starts at 4730 and counts over 4721, 4720 and 4711 up to 4710. The way called keyset leads straight to 4710](./figures/two-ways.svg)
*Figure 8: Two ways to page 3. OFFSET starts at the front, walks along the entries and counts them. The comparison goes down through the index to one place, and reads on from there.*

This needs an index with the same columns in the same order. The table holds the orders of many shops, and a list is always that of one shop, so the shop comes first:

```sql
CREATE INDEX orders_by_time ON orders (shop_id, created_at, id);
```

It's sorted like a phone book, first by town and then by name. If you don't say the town, you have to leaf through all of it: without `shop_id = 817` in the query, PostgreSQL reads and sorts the whole table for each page. The index goes upward and the list downward, but that's no problem. The database reads the index from its end to its beginning, as you can read a phone book from Z to A.

This is the form for PostgreSQL and SQLite. MySQL needs another one ([`AN-16`](#an-16)).

Now each page reads 101 rows, no matter how deep it lies: the 100 that it returns, and one that says whether there's more. The big shop's whole walk reads 40.4 million rows instead of 8 trillion (**calc**). How the entries lie in the index stands in [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md), and which columns come first in [Composite Indexes](../../../data-storage/index-types/composite-indexes/README.md).

Sources: [[2]](#r2)[[3]](#r3)

<a id="ps-07"></a>
## `PS-07` Sort Tie-Breakers
<!-- Page Selection |  | Why created_at alone loses orders that share a moment -->
Three cards are from 3 May, and a note that says only "3 May" loses one of them. A time in a database has the same problem. An import writes 5,000 orders with one time stamp. Two customers pay in the same millisecond.

| The cursor holds | The query says | Page 3 begins with | Lost |
|---|---|---|---|
| `created_at` | `created_at < '2026-05-03'` | 4709 | 4710 |
| `created_at` | `created_at <= '2026-05-03'` | 4712 | nothing, but 4712 and 4711 come twice. If a whole page shares one time, the walk stands still for ever |
| `created_at` and `id` | `(created_at, id) < ('2026-05-03', 4711)` | 4710 | nothing |

The rule: **the last column of the sort order must be unique**. Usually that's the primary key, the column that names each row exactly once.

Offsets need the tie-breaker too. Without it the database may return rows with equal times in any order, and in another one for the next page. PostgreSQL's manual warns that different `LIMIT` and `OFFSET` values give inconsistent results unless `ORDER BY` fixes a unique order [[1]](#r1).

Sources: [[1]](#r1)

<a id="ps-08"></a>
## `PS-08` Opaque Cursors
<!-- Page Selection |  | What to put into a cursor, and why nobody else should read it -->
A cursor is a bookmark that the library puts into the book for you. You keep it, you hand it back, and you don't care what's printed on it.

![Two closed books seen from the side. A yellow ribbon hangs out of the upper one, a slip of paper sticks out of the lower one](./figures/bookmarks.jpg)
*Figure 9: A ribbon and a slip of paper. Neither says "page 212". They mark a place between two pages, and they'd still mark it if somebody tore out the first chapter. Photo: PJeganathan, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Ribbon_bookmark_and_a_paper_bookmark.jpg). Scaled down.*

**Opaque** means: for the client it's just a string. Three reasons speak for it:

- **You can change your mind.** If clients see `after_id=4711`, some will compute their own, and you can never again sort by anything else. Google calls the cursor a page token. Its rule for its APIs says that users who can read what's inside will do so, and that its format then becomes a part of the API [[4]](#r4).
- **It holds more than one value**: the time, the id, the order, the filter.
- **It can hold anything**, even an offset. So an old endpoint can move to cursors first and to a better query later. Slack described this way in 2017 ([`RC-22`](#rc-22)).

![Four parts of a cursor in a row. Seal, 12 bytes. Version, 3 bytes. Place, 20 bytes: 2026-05-03, 4711. Question, 18 bytes: created_at desc](./figures/cursor-parts.svg)
*Figure 10: The cursor that you build in step 3 below. 53 bytes, written as 71 letters.*

| Inside | What for | If it's missing |
|---|---|---|
| **Place**: every column of the sort order | where to go on | orders get lost at equal times |
| **Direction**, if the list can also be read backward | the same place has a page on each side | "back" and "next" need two kinds of cursor |
| **Question**: order and filter, or a short hash of them | a cursor for "paid orders" must not go on in "all orders" | the walk changes its list in the middle, and nobody notices |
| **Version** | the format will change, and old cursors are still on their way | after an update every running walk breaks |
| **Seal** (signature) | shows that nobody changed a byte | clients build their own cursors, and send you values that you never tested |

Base64, the usual way to write bytes as letters, hides nothing: everybody can turn it back. A seal doesn't hide anything either. It shows that the server wrote these bytes, but not for whom or when: a copied cursor has a good seal in a stranger's hands too, and next year as well. So put nothing in that the caller may not see, such as a password, an internal note or another customer's name. If the list is sorted by such a value, encrypt the cursor or keep it on the server. And a cursor is no permission: check on each request whether this caller may read this shop, with the caller's own key and never with a shop number from the cursor.

A wrong or expired cursor gets `400` and a clear error. Never start again from the front in silence: the client would walk in a circle. The usual way into this trap is an *empty* cursor, `?cursor=`, from a client whose variable was empty. Only a request with no cursor at all means page 1.

Sources: [[4]](#r4)

<a id="lc-09"></a>
## `LC-09` Page Size & End of List
<!-- List Contract | What the answer promises | What limit=100 means, and how the client knows that it's finished -->
The client asks for a page size, and the server has the last word. Three questions belong into the documentation: what if nothing is given, what's the maximum, and may a page hold fewer?

| API | Default | Maximum | Where the next page stands |
|---|---:|---:|---|
| Stripe [[5]](#r5) | 10 | 100 | `has_more`, then `starting_after=` with the last id |
| Slack [[6]](#r6) | depends on the method | 1,000, may vary by method | `next_cursor`, empty at the end |
| GitLab [[7]](#r7) | 20 | 100 | `Link` header |
| Google's rule [[4]](#r4) | set by the API | set by the API, larger values are lowered to it | `next_page_token`, left out at the end |

**A short page isn't the end.** Slack and Google both reserve the right to return fewer than asked for, although more follow [[4]](#r4)[[6]](#r6). A server does that if it filters after reading, or if its time runs out. So a client that stops at the first page that isn't full loses the rest. It has to look at the sign: `has_more`, a missing `next_cursor`, a missing `next` link.

**How the server knows.** It reads one row more than it returns. 101 rows came: there's more, send 100. At most 100 came: this is the last page. Without this trick a list of exactly 1,000 orders needs an eleventh request that comes back empty.

**Which cursor to keep at the end.** A client that comes back tomorrow for what's new needs a place to go on from, also after the last page. So a list that's read from old to new sends a cursor with its last page too, and says with a second sign that this was the end. Zendesk does it with `end_of_stream` ([`RC-23`](#rc-23)).

Two ways to say it. In the body, as Stripe does:

```json
{"object":"list","url":"/v1/charges","has_more":true,"data":[{"id":"ch_...","object":"charge"}]}
```

Or in a header, as GitHub does. Above the empty line stands the request, below it the beginning of the answer. This is a real answer of 23 December 2026, for the history of the program Git, with 2 changes per page:

```http
GET /repos/git/git/commits?per_page=2 HTTP/1.1
Host: api.github.com

HTTP/1.1 200 OK
Content-Type: application/json; charset=utf-8
Link: <https://api.github.com/repositories/36502/commits?per_page=2&page=2>; rel="next", <https://api.github.com/repositories/36502/commits?per_page=2&page=41669>; rel="last"
Content-Length: 6903
```

Each address stands between `<` and `>`, and `rel` (relation) says what it leads to: `rel="next"` to the next page, `rel="last"` to the last one [[8]](#r8)[[9]](#r9). The client follows the address as it is and builds nothing itself. And 41,669 pages of 2 say that there are 83,337 or 83,338 changes: a total number, hidden in a link.

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)

<a id="lc-10"></a>
## `LC-10` Total Counts
<!-- List Contract |  | Why "1 of 400,000" can cost far more than the page itself -->
"How many cards hang there?" Ida would have to count them all, and by the time she's done Bruno has pinned up another one. A database does the same: PostgreSQL has no ready number for "orders of this shop", so it counts them.

In the measurement of [`AN-15`](#an-15) a page took 0.02 ms, and counting its 1,000,000 orders 36.9 ms. For 40 million it would be 40 times as much, on each page, for a number that's old when it arrives.

| What the user needs | What to send |
|---|---|
| "Is there more?" | `has_more`. It costs one row |
| "About how many?" | count up to a limit and show "more than 10,000", or an estimate that says that it's one |
| "Exactly how many?" | an endpoint of its own, or `include=total`, so that only those pay who ask |

GitLab leaves out the headers with the number of records and pages, and the link to the last page, if a query returns more than 10,000 records, "for performance reasons" [[7]](#r7).

Sources: [[7]](#r7)

<a id="lc-11"></a>
## `LC-11` Backward & Random Access
<!-- List Contract |  | What a user interface wants, and what a cursor can give -->
Ida can go on from her note, but she can't say "picture 57, please". People at a screen want this now and then, and there are answers for most of it.

| The reader wants | With a cursor | How |
|---|---|---|
| **one page back** | works | turn the comparison and the sort order round, read ten, and turn the result round again: `(created_at, id) > (…) ORDER BY created_at, id`. The place is the *first* row of the current page |
| **"go to 3 May"** | works | the place doesn't have to be an order that exists: `(created_at, id) < ('2026-05-04', 0)` begins with the newest order of 3 May |
| **"go to page 57"** | doesn't work | if the interface really needs it, use an offset, and set a limit for it |
| **an endless list** | works | "next" is enough. Keep the place in the address of the web page, or the "back" button throws the reader to the top |

The second row is what most people mean when they jump to page 57.

In front of page 1 the way back can find a short page: just the orders that have come since. Stripe calls the two directions `starting_after` and `ending_before` [[5]](#r5). [Exercise 2](#by-27) builds the way back.

Sources: [[5]](#r5)

<a id="lc-12"></a>
## `LC-12` Pagination Styles Compared
<!-- List Contract |  | Which style for which list, and what each one costs -->
Ask first who reads: a person who looks at three pages, or a program that wants everything.

```mermaid
flowchart TB
    A["Who reads the list?"] -->|"a program, all of it"| B["More than about<br/>an hour of requests?"]
    A -->|"a person, some pages"| C["More than some<br/>thousand rows?"]
    B -->|no| D["Cursor"]
    B -->|yes| E["Export as a file,<br/>then a cursor for changes"]
    C -->|no| F["Page numbers<br/>with OFFSET"]
    C -->|yes| G["Cursor, plus a jump<br/>to a date or a search"]
```
*Figure 11: Two questions choose the style. The limits are orders of magnitude, not laws.*

| Style | Page *n* reads | New and deleted rows | Jump to page 57 | Use it for |
|---|---|---|---|---|
| **No pages** | everything | one answer, one moment | not needed | lists with a limit that can't grow, such as the countries |
| **Offset** | *n* × size rows | doubles and gaps | yes | short lists for people |
| **Keyset cursor** | size + 1 rows | what's there from start to end comes exactly once, as long as its sort key doesn't change | no | nearly every list of an API |
| **Export** | everything, once, in the background | one moment for the whole list, if it's read in one go | not needed | millions of rows |

**Take the cursor from the first day**, also for a list that's short today. Slack's advice after three systems is to page every list, no matter how small it seems [[10]](#r10). Adding pages later breaks every client that believes the first answer is all there is.

Now each page is quick and begins in the right place. Does the sync client really have every order at the end? With this query, on a busy database, the answer is still no. Why?

Sources: [[10]](#r10)

# Level 3: Under the hood
The coffee in milliseconds, the bytes of real cursors, a measurement on a million orders, and the gap that stays when every query is right.

<a id="sm-13"></a>
## `SM-13` Four Pages in Slow Motion
<!-- Slow Motion | The coffee in a third of a second | What offset and cursor read while three orders come and three go -->
Two sync clients copy the same list at the same time, one with an offset and one with a cursor. It's Ida's afternoon again: the same cards, the same three from Bruno, the same three taken down. Only the coffee lasts milliseconds here. A request takes 40 ms to the server and the answer 40 ms back, so page *n* is read in the database at 40, 120, 200 and 280 ms.

![Animation in 5 steps with two boards of four rows of ten orders. A green box on both boards names the three inserted orders. Then the offset reads 4713 to 4704, the cursor 4710 to 4701. A yellow box names the three deleted ones. Then both read 4700 to 4691. Red boxes on the upper board: twice 4713 4712 4711, never 4703 4702 4701](./figures/slow-motion.svg)
*Figure 12: Orange is what a step reads. Watch the frames at 200 ms, and the red boxes on the upper board. The upper client reads a row of the board, the lower one goes on behind an order. The lists are the same.*

| Time | In the shop | In the hall | Offset reads | Cursor reads |
|---:|---|---|---|---|
| 40 ms | page 1 is read | picture 1 | 4730 to 4721 | 4730 to 4721 |
| 120 ms | page 2 is read | picture 2 | 4720 to 4711 | 4720 to 4711 |
| 180 ms | 4731, 4732 and 4733 are committed, while request 3 is on its way | the coffee: Bruno pins three cards to the front | | |
| 200 ms | page 3 is read | picture 3 | 4713 to 4704, **three again** | 4710 to 4701 |
| 260 ms | 4728, 4725 and 4719 are deleted, while request 4 is on its way | Bruno takes three cards down | | |
| 280 ms | page 4 is read | picture 4 | 4700 to 4691, **4703 to 4701 never** | 4700 to 4691 |
| 320 ms | the last answer arrives | at home | 40 read, 37 different | 40 read, 40 different |

The upper client has 40 orders, as many as it expected. A check that only counts finds nothing. If it saves the orders by their id, the doubles even disappear, and it's left with 37 and no hint.

Both lack 4731 to 4733. They came in at the front, behind the clients' backs. For a copy that has to be complete, somebody has to read what's new later. That sounds easy, and [`CO-18`](#co-18) shows why it isn't.

The cells of this figure come out of `build/step1.py` and `build/step2.py`. The times are **calc**, from 40 ms each way.

<a id="an-14"></a>
## `AN-14` Bytes of Real Cursors
<!-- Anatomy | From the string to the block | What Slack, Zendesk and GitLab write into their cursors -->
Three companies print a cursor in their documentation [[6]](#r6)[[7]](#r7)[[11]](#r11). To a client they're noise. One line of Python opens them:

```python
"""Three cursors that companies print in their documentation, opened with one line of Python. Run: python3 cursors.py"""
import base64, datetime

for who, cursor in (("Slack", "dXNlcjpVMEc5V0ZYTlo="),
                    ("Zendesk", "MTU4MDc1Mzc5OC4wfHw0MzJ8"),
                    ("GitLab", "eyJuYW1lIjoiRmxpZ2h0anMiLCJpZCI6IjI2IiwiX2tkIjoibiJ9")):
    raw = base64.b64decode(cursor)
    print(f"{who:<8} {len(cursor)} characters hold {len(raw)} bytes")
    print(f"  bytes  {raw[:12].hex(' ')} ...")
    print(f"  text   {raw.decode()}")
print("1580753798 seconds after 1 January 1970:", datetime.datetime.fromtimestamp(1580753798, datetime.timezone.utc))
```

```text
$ python3 cursors.py
Slack    20 characters hold 14 bytes
  bytes  75 73 65 72 3a 55 30 47 39 57 46 58 ...
  text   user:U0G9WFXNZ
Zendesk  24 characters hold 18 bytes
  bytes  31 35 38 30 37 35 33 37 39 38 2e 30 ...
  text   1580753798.0||432|
GitLab   52 characters hold 39 bytes
  bytes  7b 22 6e 61 6d 65 22 3a 22 46 6c 69 ...
  text   {"name":"Flightjs","id":"26","_kd":"n"}
1580753798 seconds after 1 January 1970: 2020-02-03 18:16:38+00:00
```

- **Slack** holds a kind of thing and an id. Ids are unique, so it needs no tie-breaker.
- **Zendesk** holds two values between bars: `1580753798`, a moment on 3 February 2020 as seconds since 1970, and `432`. The documentation doesn't say what they are. Our reading: the time up to which was read, and the id of a ticket. That would be Ida's note exactly, "3 May, number 4711".
- **GitLab** sorts by name here. The cursor holds the last name, the id as tie-breaker, and `"_kd":"n"`. Our reading of the last one: the direction, *n* for next.

None of the three has a visible seal. A client could write its own `user:...`, encode it and send it. For a list that its key may read anyway, that's no hole. It is one if the server believes the cursor more than the key.

The first three letters often tell you what you have in front of you: a cursor that begins with `eyJ` is Base64 of `{"`, the beginning of a JSON object.

Sources: [[6]](#r6)[[7]](#r7)[[11]](#r11)

<a id="an-15"></a>
## `AN-15` Page Depth Measured
<!-- Anatomy |  | What a deep page costs in rows, blocks and milliseconds -->
How much does Ida's counting cost a real database? The program fills PostgreSQL 17 with 1,000,000 orders of one shop and asks for 100 orders at six depths. Each time is the median of nine runs. A **block** is the piece of 8 KiB in which PostgreSQL reads and keeps its tables. [B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md) calls it a page, but that word is taken here.

```text
$ python3 depth.py
              OFFSET                    keyset                 keyset written with OR
skipped       rows  blocks      ms      rows  blocks     ms      rows  blocks      ms
    100        200      12    0.02       100       9   0.02       200      12    0.03
  1,000      1,100      44    0.09       100       8   0.02     1,100      44    0.10
 10,000     10,100     375    0.71       100       6   0.02    10,100     375    0.88
100,000    100,100   3,690    8.08       100       7   0.02   100,100   3,690   10.26
500,000    500,100  18,423   40.54       100       7   0.02   500,100  18,423   47.05
900,000    900,100  33,155   72.98       100       8   0.02   900,100  33,155   85.94

OFFSET 100000
  Index Scan Backward using orders_by_time on orders
  Index Cond: (shop_id = 817)
  rows touched 100,100, handed on 100

(created_at, id) < (..., ...)
  Index Scan Backward using orders_by_time on orders
  Index Cond: ((shop_id = 817) AND (ROW(created_at, id) < ROW('2026-03-11 10:40:00+00', 900001)))
  rows touched 100, handed on 100

created_at < ... OR (created_at = ... AND id < ...)
  Index Scan Backward using orders_by_time on orders
  Index Cond: (shop_id = 817)
  Filter: ((created_at < '2026-03-11 10:40:00+00') OR ((created_at = '2026-03-11 10:40:00+00') AND (id < 900001)))
  Rows Removed by Filter: 100000
  rows touched 100,100, handed on 100

OFFSET 100000 that skips in the index alone: 894 blocks, 6.69 ms
OR with created_at <= ... in front of it: 102 rows, 7 blocks, 0.02 ms
count(*) of all 1,000,000: 4,907 blocks, 36.9 ms

1,000 pages one after the other (100,000 orders)
  OFFSET: 3.28 s
  keyset: 0.05 s
  rows touched with OFFSET: 50,050,000
table 27,028 blocks, index 4,928 blocks, a row 214 bytes
```

![Graph with logarithmic axes. OFFSET and the keyset written with OR rise from 0.03 to about 80 ms between 100 and 900,000 skipped orders. The keyset stays at 0.02 ms](./figures/depth.svg)
*Figure 13: From 1,000 skipped orders on, ten times deeper is about ten times slower. The keyset doesn't notice the depth. Both axes are logarithmic. Measured by depth.py on an Apple M1 Max.*

**One row by hand.** To skip 100,000 orders, OFFSET touches 100,100 rows in 8.08 ms, about 81 billionths of a second for each. It touches 3,690 blocks, about 30 MB, for a page of 100 orders. The keyset touches a handful of blocks: a few on the way down through the index, then the entries and their rows.

- **The walk.** 1,000 pages one after the other took 3.28 s with OFFSET and 0.05 s with the keyset. OFFSET touched 50,050,000 rows for it, so a row cost about 65 billionths of a second. (Single pages above came out at 70 to 82 from 1,000 skipped orders on. Our reading: `EXPLAIN` counts rows and blocks there, and that costs time too.) At this pace, OFFSET would keep one core of the database busy for 6.0 days with the big shop's 400,000 pages (**calc**, `walk.py`).
- **Skipping in the index alone** is a repair for lists that have to keep their page numbers: first find 100 ids in the index, then fetch only those 100 rows. 894 blocks instead of 3,690, but still 6.69 ms, because the entries are still counted.
- **`count(*)`** reads the whole index, 4,907 blocks.

This is the best case for OFFSET. Everything lies in memory, the orders were written in the order of their time, so neighbors lie in the same block, and there's only one shop. If a thousand shops share the table, a skipped order can cost a block of its own, and if that block isn't in memory, a read from the disk.

Settings: `shared_buffers=1GB`, `autovacuum=off`, `fsync=off`, the rest as delivered.

<a id="an-16"></a>
## `AN-16` Row Comparison Traps
<!-- Anatomy |  | How a correct keyset query becomes as slow as OFFSET, or loses rows -->
The table above has a third column, and it should worry you. "Older than 3 May, or from 3 May with a smaller number" says exactly the same as `(created_at, id) < (…)`, and many libraries write it that way. It returns the same 100 orders and is as slow as OFFSET.

The plans in the output show the reason. In the good query the comparison stands under `Index Cond`: the database uses it to find the place. In the one with `OR` it stands under `Filter`: the database starts at the front and asks every order whether it's old enough. 100,000 times the answer is no.

| Trap | What happens | Way out |
|---|---|---|
| Comparison written with `OR` | right result, reads everything before the place | the row comparison. If your library can't write it, put `created_at <= '2026-05-03' AND` in front of the brackets. The index can use that part: 102 rows and 0.02 ms at a depth of 100,000 |
| Two directions: `created_at DESC, id ASC` | the row comparison means something else now: some orders get lost, others come twice | use one direction for all columns. If you can't: `created_at <= x AND (created_at < x OR id > y)`, and an index with the same directions |
| No index that fits | the whole table is read and sorted, for each page | one index per sort order that you allow, so allow few |
| The sort column may be empty (`NULL`) | a comparison with `NULL` is neither true nor false [[2]](#r2). Downward, PostgreSQL puts the empty rows first. If a page ends on one, the next page is empty, and the walk ends with nearly the whole list unread. Upward they come last, and no page with a cursor ever shows them | sort only by columns that are `NOT NULL` |
| The cursor rounds the time | PostgreSQL keeps millionths of a second [[21]](#r21), and JavaScript's `Date` thousandths [[22]](#r22). 12:00:00.123456 becomes .123, and on the way from new to old everything between .123000 and .123456 is lost | write the time into the cursor as the database prints it, or store it with three digits: `timestamptz(3)` |

**MySQL needs the other form.** The manual of MySQL 8.4 has this very case: `c1 = 1 AND (c2, c3) > (1, 1)`, with an index on the three columns. MySQL then uses only `c1` to find the place, and reads the rest of the shop from there. Written out with `OR`, it uses all three [[26]](#r26). So on MySQL the first row of this table turns round. Not tried here: ask MySQL with `EXPLAIN` and look at `key_len`.

**Test it with the plan, not with the result.** All of these queries look right on a table with 50 rows. Ask for a page behind 100,000 orders and look at `rows` and at `Rows Removed by Filter`.

Sources: [[2]](#r2)[[21]](#r21)[[22]](#r22)[[26]](#r26)

<a id="co-17"></a>
## `CO-17` Mutable Sort Keys
<!-- Consistency | When the wall isn't still | Why a list sorted by updated_at can lose an order or show it twice -->
Bruno lets people correct their cards. If the wall is sorted by the last change, a corrected card jumps to the front, and now a card can move while Ida is on her way. A cursor names a place in the order, and this order moves.

Step 1 of the reader's program has the list, and `break.py` lets a customer edit order 4705 in the middle of a walk:

```text
$ python3 break.py moving
newest first, edited before we get there: 4705 is read 0 times
oldest first, edited after we read it:    4705 is read 2 times
```

| Direction of the walk | An order that's edited ... | Result |
|---|---|---|
| newest change first | before you get there, jumps to the front, behind your back | **never read** in this walk |
| oldest change first | after you've read it, jumps to the end, in front of you | **read twice**, and the second time with the newer content |

So the rule for a sync: **walk upward, from the oldest change to the newest.** No edit makes you lose an order, and a double is a newer version that replaces the older one, if you save by id. For people who scroll, sort by something that never changes, such as `created_at`.

Upward has a second advantage. New orders appear at the end, where the walk still has to go. The last cursor of today is the first one of tomorrow. That's nearly true, and the next topic is about the "nearly".

And a deletion? It leaves nothing behind that could have a newer time. A client that must know about it needs a mark instead of a gap: set `deleted_at`, **and `updated_at` in the same statement**. Without the second one the row stays where it was, behind the cursor, and nobody hears of it. The marked row stays in the list for some weeks. A client that was away longer has to copy everything again.

<a id="co-18"></a>
## `CO-18` Commit-Order Gaps
<!-- Consistency |  | How a sync misses an order that got its number before its commit -->
Back in the hall. Numbers come from a roll of tickets at Bruno's desk. Anna tears off 4734 and goes home to write her card. Ben tears off 4735 and pins his card up at once. Ida comes by and asks for "everything above 4733". She photographs 4735, writes "4735" on her note and leaves. In the evening Anna pins up 4734. Tomorrow Ida asks for everything above 4735. **Nobody will ever show her 4734.**

A database gives out numbers in the same way. Two orders that are saved at the same time get their numbers first, and commit in any order. Numbers aren't given back or held back, because then every order would have to wait for the one before it [[12]](#r12). The same holds for `created_at`: PostgreSQL's `now()` is the time at which the transaction *began*, not that of its commit [[23]](#r23).

![Four columns: Anna, database, Ben and sync, with time running down. Anna inserts 4734 and doesn't commit. Ben inserts 4735 and commits. The sync asks for everything above 4733 and gets 4735. Then Anna commits. The sync asks for everything above 4735 and gets nothing](./figures/commit-gap.svg)
*Figure 14: Each query is right at its moment. But the sync's note already says 4735 when 4734 can be seen at last, so no later question asks for it.*

Usually the gap is open for milliseconds, as long as Anna's transaction takes. One setting makes it more than an hour. With `CREATE SEQUENCE ... CACHE 1000` each connection takes 1,000 numbers at once and hands them out from its own block [[24]](#r24). It's a good cure for [many writers at one leaf of the index](../../../data-storage/index-types/b-tree-indexes/README.md). But 2,000,000 orders a day are 23.1 a second. Spread evenly over the 100 connections, a block lasts 1,000 × 100 / 23.1 = 4,300 seconds, or 72 minutes (**calc**), and longer on a connection with little to do. If Anna's connection holds 1 to 1,000 and Ben's 1,001 to 2,000, then a sync that goes by `id` and has seen 1,001 never finds what Anna's still has to give out.

Here it is with two real connections. The second part shows a cure:

```text
$ python3 gap.py
1. The sync remembers its last id
  Anna    BEGIN, INSERT, doesn't commit yet           gets 4734
  Ben     INSERT, commits at once                     gets 4735
  sync    reads what's new                            finds [4735]
  Anna    COMMIT                                      4734 can be seen now
  sync    reads what's new                            finds nothing
  missing for ever: [4734]

2. The sync goes by transaction, and stops in front of the oldest open one
  Anna    BEGIN, INSERT, doesn't commit yet           gets 4736
  Ben     INSERT, commits at once                     gets 4737
  sync    reads what's new                            finds nothing
  Anna    COMMIT                                      4736 can be seen now
  sync    reads what's new                            finds [4736, 4737]
  missing for ever: []
...
```

`gap.py` stores with each order the number of its transaction, `tx`. PostgreSQL knows the oldest transaction that's still open: `pg_snapshot_xmin(pg_current_snapshot())`. Everything below that number is either committed and visible, or rolled back and dead [[13]](#r13). So the sync goes by `(tx, id)` and stops in front of it:

```sql
SELECT tx, id FROM orders
WHERE shop_id = 817 AND (tx, id) > ($1, $2) AND tx < pg_snapshot_xmin(pg_current_snapshot())
ORDER BY tx, id LIMIT 100;
```

The table needs a column, a trigger and an index for it. The **trigger** is a small program that the database runs at each insert and each edit. It renews `tx`, so that no part of the shop can forget it:

```sql
SET lock_timeout = '2s';            -- if this fails, try again: a waiting ALTER stops everybody behind it
BEGIN;                              -- column and trigger together, so that no edit slips in between
ALTER TABLE orders ADD COLUMN tx xid8 NOT NULL DEFAULT pg_current_xact_id();
CREATE FUNCTION renew_tx() RETURNS trigger LANGUAGE plpgsql AS
  $$ BEGIN NEW.tx := pg_current_xact_id(); RETURN NEW; END $$;
CREATE TRIGGER orders_tx BEFORE INSERT OR UPDATE ON orders FOR EACH ROW EXECUTE FUNCTION renew_tx();
COMMIT;
RESET lock_timeout;                 -- a time limit would leave a broken index behind
CREATE INDEX CONCURRENTLY orders_by_tx ON orders (shop_id, tx, id);
```

`tx.py` does all this on a table with 10,000 orders of two shops, and then edits one order of each shop:

```text
$ python3 tx.py
edits that touch no index, before: 1000 of 1000
table rewritten: False   different tx in the old orders: 1
edits that touch no index, after:  0 of 1000
edited: 4705 of shop 818 and 4706 of shop 817. The sync of shop 818 gets [4705]
```

- **The table isn't rewritten.** All old orders get the same number, that of the `ALTER` itself. The `id` in the cursor tells them apart.
- **The index has a price.** PostgreSQL can often change a row without touching the indexes of its table, but not if the edit changes a column that stands in one of them [[25]](#r25). Before, all 1,000 edits spared the indexes. After, none did: each writes new entries into every index of the table. An index on `updated_at` has the same price. With 2,000,000 orders a day, each changed three times, that's 6,000,000 such edits a day (**calc**).

![The same four columns. Anna inserts 4736 and doesn't commit, Ben inserts 4737 and commits. The sync asks what's finished and gets nothing yet. After Anna's commit it asks again and gets 4736 and 4737](./figures/commit-cure.svg)
*Figure 15: The second part of the output. The sync waits for Anna, so Ben's order arrives later too, but none gets lost.*


| Cure | What's new arrives | It holds as long as | It fails or hurts when |
|---|---|---|---|
| **Stop at the oldest open transaction** (above) | as soon as all older ones are finished | you read the primary, and stay in this database: a restore into a new one begins with other numbers | one forgotten open transaction that has written something holds everybody up, also one in another database of the same server. One that only reads doesn't |
| **Read some minutes again**, each time, by `created_at` or `updated_at`, and save by id | at once, and late ones with the next round | no transaction takes longer than the overlap | the same rows travel again and again |
| **A margin**: go by time too, and show nothing that's younger than 60 s | 60 s late | no transaction takes longer than 60 s. Set `transaction_timeout` [[14]](#r14) below it, for example 30 s, for the users that write orders and not for the whole server: it ends the connection of everybody who takes longer, also that of a long report. Prepared transactions aren't covered | you read from a copy of the database that's further behind than the rest of the margin |
| **The log of changes** ([Change Data Capture](../../../data-engineering/pipelines/change-data-capture/README.md)) | in the order of the commits | the log is kept until you've read it | it's one more system to run |

The two cures in the middle go by time, and the database has to write that time, not a server with a clock of its own. A margin for numbers doesn't help: with `CACHE 1000` the number 2 can be given out an hour after 1,001. The first cure goes by the transaction, so `CACHE` doesn't disturb it.

Zendesk's export uses the margin ([`RC-23`](#rc-23)). A sync without one of the four has the gap. The gap needs two writers in the same moment and a reader between them, so it doesn't show in a test with one user. So compare both sides once a night: the `id` and `updated_at` of last week's orders, or a hash of these pairs for each day. Leave out what has changed since the sync's last place, or you compare with orders that are still on their way. And take some older days along each night, because an edit of an old order can get lost too. The number of orders isn't enough. It doesn't see an edit that was lost, and an order that was deleted on one side only hides one that's missing.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)[[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="sc-19"></a>
## `SC-19` Snapshots & Bulk Export
<!-- Scale | 40 million orders | When 400,000 requests should become one export -->
Could somebody just lock the hall while Ida works? Or take one large photo of the whole wall? Both exist in databases, and only the second one is a good idea.

**What the walk costs**, for the big shop (**calc**, `walk.py`):

```text
$ python3 walk.py
...
Big shop: 400,000 pages of 100      8,000,020,000,000 rows touched with OFFSET
Big shop: 400,000 pages, 101 read          40,400,000 rows touched with a cursor
At 65 ns per row that's 6.0 days of one core, all in memory
Volume: 10.48 GB in 400,000 answers
One after the other at 80 ms: 8.9 h. At the limit of 100/s: 67 min
```

Each cursor comes out of the page before it, so one walk is one long chain. 8.9 hours pass with waiting for the road. To use the limit of 100 a second you need 100 × 0.08 = 8 chains at the same time. Split the list by time, for example one chain per month, and each chain has its own cursor.

**Keeping one moment open.** Within one transaction at the level `REPEATABLE READ`, PostgreSQL shows the same moment to every query [[15]](#r15). For a walk of 8.9 hours that's a bad trade:

- The transaction lives in one connection. The next request may arrive at another server.
- As long as it's open, the database can't clean up the old versions of any row that it could still see [[16]](#r16). At 2,000,000 orders a day, each changed three times, 8.9 hours leave 2,000,000 × 3 × 8.9 / 24 = 2.2 million old versions (**calc**).

**One export** turns it round. The client asks once, the server reads the whole list in one go and one snapshot, writes files and says when they're ready. How such a job is started and watched stands in [Long-Running Operations](../long-running-operations/README.md).

| | 400,000 pages | One export |
|---|---|---|
| Requests | 400,000 | 1 to start, some to ask, then a download |
| Moment | each page has its own | one for all |
| If it breaks | go on with the last cursor | start again, or build it in parts |
| First order arrives after | 80 ms | minutes |

The usual whole for a sync: **one export for the beginning, then a cursor for the changes.** Take the place for the changes *before* the export starts, and take one that [`CO-18`](#co-18) makes safe: the oldest open transaction, or the time now minus the margin. The newest id isn't safe. The third part of `gap.py` tries both, while Anna's order is still open:

```text
$ python3 gap.py
...

3. An export of everything, then the changes. Anna's order is open when the export starts
  Anna    BEGIN, INSERT, doesn't commit yet           gets 4738
  Ben     INSERT, commits at once                     gets 4739
  sync    notes its place, then exports               has no 4738, has 4739
  Anna    COMMIT                                      4738 can be seen now
  place = the newest id: twice [], missing for ever [4738]
  place = the oldest open transaction: twice [4739], missing for ever []
```

With the newest id, 4738 is in neither the export nor the changes. With the oldest open transaction, Ben's 4739 comes twice and nothing is missing. Orders that are deleted during the export are still in the copy, unless they're marked as in [`CO-17`](#co-17).

Sources: [[15]](#r15)[[16]](#r16)

<a id="sc-20"></a>
## `SC-20` Cross-Shard Pagination
<!-- Scale |  | How to merge many sorted lists, and what the cursor then holds -->
Now there are four walls in four villages, each sorted, and the paper wants one list, the newest first. If a table is too big for one machine, it's cut into **shards**, and each machine holds a part of the rows.

![A router with four shards below. It sends after 4711 to each of them. Shard 0 offers 4708 to 4672, shard 1 4709 to 4673, shard 2 4710 to 4674, shard 3 4707 to 4671. Above the router stands the page: 4710 to 4701](./figures/shards.svg)
*Figure 16: Nobody knows which shard has the next ten orders, so each one has to offer ten. The router gets 40, merges the sorted lists and keeps the first ten.*

- **With a cursor**, 16 shards send 101 rows each: 16 × 101 = 1,616 rows for a page of 100, at any depth (**calc**).
- **With an offset**, no shard knows how many of the skipped rows are its own. To skip 10,000, each has to send its first 10,100: 161,600 rows for the same page (**calc**). Elasticsearch has the same problem and refuses by default if offset and size together are above 10,000 [[17]](#r17). Its way out is `search_after`, a keyset with a tie-breaker [[18]](#r18).
- **What the cursor holds**: one place is enough, as long as all shards sort by the same unique key. `(created_at, id)` means the same on each of them. If the lists have different keys, the cursor needs one place per shard. Slack describes one with two ids, for the team's shard and the organization's [[10]](#r10).
- **One slow shard** makes the whole page slow, and one that's down leaves a hole. Say so in the answer, or fail. Never send a list with a silent hole.

The best cure is a shard key that keeps a list together. If all orders of a shop lie on one shard, its list needs one machine. The merge itself is the subject of [Scatter-Gather Queries](../../../distributed-systems/shard-operations/scatter-gather-queries/README.md), and [exercise 3](#by-27) builds one.

Sources: [[10]](#r10)[[17]](#r17)[[18]](#r18)

<a id="rc-21"></a>
## `RC-21` Shopify's Page Numbers
<!-- Real Cases | Three companies, one step | How deep pages of some shops slowed down others -->
**What people saw.** Apps for Shopify copied whole catalogs, some of more than 100,000 products, with `products.json?page=25&limit=100` and so on to the end. In 2019 Shopify wrote that such deep pages made queries slow or let them time out, and not only for the shop in question [[19]](#r19).

**What happened inside.** Page 25 meant `OFFSET 2400`. On a test shop with 14 million products Shopify measured, as the average of five runs:

| Products before the page | With the offset | With the last id | With title and id |
|---:|---:|---:|---:|
| 10 | 6.54 ms | 5.32 ms | 6.64 ms |
| 100 | 7.72 ms | 5.78 ms | 6.22 ms |
| 1,000 | 8.46 ms | 5.76 ms | 6.50 ms |
| 10,000 | 79.82 ms | 6.04 ms | 9.18 ms |
| 100,000 | 2,221.60 ms | 5.24 ms | 6.00 ms |
| 1,000,000 and more | timed out | | |

![Graph with logarithmic axes. With the offset the time rises from 6.54 ms over 8.46 ms at 1,000 to 2,221.60 ms at 100,000. With the last id it stays between 5 and 6 ms](./figures/shopify.svg)
*Figure 17: Up to 1,000 skipped products nobody notices anything, and tests end there. Source: Shopify's own table, August 2019 [[19]](#r19). Both axes are logarithmic.*

Two things differ from our measurement. Up to 1,000 both ways cost 5 to 8 ms, because there everything around the query costs more than the skipping. And from 10,000 to 100,000 the time grows 28 times, not ten times. The post doesn't say why. Our reading, not Shopify's: from some depth on the rows were no longer in memory.

**The cause of the damage to others.** Several shops share one database. Slow queries hold its connections, more come in than are finished, and quick queries of other shops wait until they time out. The wall belonged to everybody, and one visitor who counted stood in front of it.

**What was changed.** The API got relative cursors, handed out as finished addresses in a `Link` header. At first apps could choose them. The first numbers for the products endpoint: about 11 times faster on average than page numbers. The post announced that from July 2020 no endpoint would support page numbers anymore. Whether that date held isn't in it.

**In the hall**: Ida may no longer say "skip 2,400". Bruno gives her a note with each picture, and she shows it to get the next one.

The rule that would have prevented it: [`PS-06`](#ps-06), and a maximum for the offset from the first day.

Sources: [[19]](#r19)

<a id="rc-22"></a>
## `RC-22` Slack's Three Systems
<!-- Real Cases |  | How an API with no pages got pages without breaking its clients -->
**What people saw.** Endpoints such as `users.list` were built for some hundred entries. By 2017 some of them returned hundreds of thousands [[10]](#r10).

**What happened inside.** The API had grown in layers, and each layer stayed, because clients used it:

| Stage | Rule | Why it wasn't enough |
|---|---|---|
| 1 | everything in one answer | the answer grows with the customer |
| 2 | `page` and `count`, with a total | the database reads all skipped rows, and new messages push old ones into the next page |
| 3 | `cursor` and `limit`, from 2017 | no total, no jump to a page. Slack accepted that |

**The decision that made it possible** was the opaque string. Slack's cursor for a list of users opens as `user:W07QCRPA4`. For `files.list`, which still counted places, the post describes what Slack *could* do: pack the offset into the same kind of string. Then all endpoints would look the same from outside, and each could get its better query later, without a word to the clients. Whether it was done isn't in the post. Today's documentation still lists `files.list` among the methods with page numbers [[6]](#r6).

The string in the post, `b2Zmc2VoOjEw`, opens as `offseh:10`, with a slip of the pen in the middle. No client would have noticed, and that's the point of an opaque cursor.

**What was changed.** New requests use the cursor, and on some methods it's mandatory [[6]](#r6). Slack's cursors expire, and its documentation asks clients not to keep them for hours or days.

**In the hall**: the note is now a sealed envelope. It holds "number 4711", and it could just as well hold "skip 20". Ida couldn't tell, and that's why Bruno may change it whenever he likes. But an envelope with "skip 20" inside would still give her doubles and gaps.

The rule behind it: [`PS-08`](#ps-08).

Sources: [[6]](#r6)[[10]](#r10)

<a id="rc-23"></a>
## `RC-23` Zendesk's Missing Minute
<!-- Real Cases |  | An export that holds back the last minute on purpose, and sends some tickets twice -->
**What people see.** Zendesk keeps the support tickets of other companies, and those copy them with an export of everything that has changed since a given time. The newest tickets are missing in it for a minute. Some tickets come twice. [[11]](#r11).

**What happens inside.** The documentation gives the reasons:

- **The minute.** "To prevent race conditions", the ticket export returns nothing from the most recent minute [[11]](#r11). It's the margin of [`CO-18`](#co-18), built into the server, so that not every client has to know about it.
- **The doubles.** The older export has only a time as its mark, no tie-breaker. Three tickets change in the same second, and a page of 50 ends after the first of them. "Later than this second" would skip the other two. So the next page starts *at* the second, and what was there comes again.
- **The size.** A page holds up to 1,000 tickets, but more if they share one time. Otherwise the walk would stand still at that second.

| The same three tickets, page size 50 | Page 1 ends with | Page 2 begins with |
|---|---|---|
| mark = time, "later than" | ticket 1 of 3 | what follows ticket 3. Two are lost |
| mark = time, "at or later than" (the older export) | ticket 1 of 3 | ticket 1 again |
| mark = cursor (recommended by Zendesk) | ticket 1 of 3 | ticket 2, if the cursor names the ticket. That's our reading of its bytes in [`AN-14`](#an-14) |

**What the client has to do.** Zendesk says it plainly: stop at `end_of_stream` and not at a count, keep the last cursor for the next export, and with the older export throw out the doubles by `id` and `updated_at` together. By `id` alone a client that keeps the *first* one would throw away the newer version.

**In the hall**: Bruno closes the first row with a cloth, for one minute after each new card. What Ida can see is finished.

Sources: [[11]](#r11)

# Build your own
Ida's wall as a program: first with counting, then with a note, then with a sealed cursor, then as a real API with a client. For the four steps you need Python 3.9 or newer and nothing else. The database is SQLite, a small one that comes with Python and lives in memory here. Save the files of [`build`](build/) side by side. Each one imports the one before.

<a id="by-24"></a>
## `BY-24` List with an Offset
<!-- Build Your Own | Four small files | Step 1: a list that loses three orders, although it counts right -->
1,000 orders, three a day, numbered like the cards. Between the pages the program does what Bruno did.

```python
import sqlite3, sys
from datetime import date, timedelta

db = sqlite3.connect(":memory:", check_same_thread=False)     # step 4 reads it from a second thread
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, created_at TEXT)")
db.execute("CREATE INDEX orders_by_time ON orders (created_at, id)")

def add(first, last):                       # three orders a day, 4710 to 4712 are from 3 May
    for id in range(first, last + 1):
        day = date(2026, 5, 3) + timedelta(days=id // 3 - 1570)
        db.execute("INSERT INTO orders VALUES (?, ?)", (id, day.isoformat()))

def by_offset(skip, take=10):
    rows = db.execute("SELECT id FROM orders ORDER BY created_at DESC, id DESC LIMIT ? OFFSET ?", (take, skip))
    return [id for (id,) in rows]

add(3731, 4730)                             # 1,000 orders
if __name__ == "__main__":
    pages = [by_offset(0), by_offset(10)]
    add(4731, 4733)                                                         # three new ones
    pages.append(by_offset(20))
    db.execute("DELETE FROM orders WHERE id IN (4728, 4725, 4719)")         # three old ones go
    pages.append(by_offset(30))
    for number, page in enumerate(pages, 1): print(f"page {number}:", *page)
    seen = sum(pages, [])
    print(len(seen), "orders, twice:", sorted({id for id in seen if seen.count(id) > 1}),
          " never:", [id for id in range(4691, 4731) if id not in seen])
```

```text
$ python3 step1.py
page 1: 4730 4729 4728 4727 4726 4725 4724 4723 4722 4721
page 2: 4720 4719 4718 4717 4716 4715 4714 4713 4712 4711
page 3: 4713 4712 4711 4710 4709 4708 4707 4706 4705 4704
page 4: 4700 4699 4698 4697 4696 4695 4694 4693 4692 4691
40 orders, twice: [4711, 4712, 4713]  never: [4701, 4702, 4703]
```

It's Figure 4 as numbers. Pages 1 and 2 are fine. Page 3 begins with three old friends, and between page 3 and page 4 three orders are missing. No error, 40 orders, exit code 0.

<a id="by-25"></a>
## `BY-25` Keyset & Sealed Cursor
<!-- Build Your Own |  | Steps 2 and 3: go on behind an order, and wrap the place into a string -->
Step 2 replaces the counting by a comparison. `START` is a place that's newer than every order, so that page 1 needs no query of its own. With the argument `4711` the program also deletes the order on the note.

```python
import sys
from step1 import add, db

def after(place, take=10):                  # place = (created_at, id) of the last order that was read
    return db.execute("""SELECT created_at, id FROM orders WHERE (created_at, id) < (?, ?)
                         ORDER BY created_at DESC, id DESC LIMIT ?""", (*place, take)).fetchall()

START = ("9999", 0)                         # newer than every order

if "plan" in sys.argv:                      # how does SQLite find each page?
    for name, query, values in (("OFFSET", "ORDER BY created_at DESC, id DESC LIMIT 10 OFFSET 20", ()),
                                ("keyset", "WHERE (created_at, id) < (?, ?) ORDER BY created_at DESC, id DESC LIMIT 10", START)):
        for step in db.execute("EXPLAIN QUERY PLAN SELECT created_at, id FROM orders " + query, values):
            print(f"{name}: {step[-1]}")
elif __name__ == "__main__":
    pages = [after(START)]
    pages.append(after(pages[-1][-1]))
    add(4731, 4733)
    if "4711" in sys.argv: db.execute("DELETE FROM orders WHERE id = 4711")     # the place itself goes
    pages.append(after(pages[-1][-1]))
    db.execute("DELETE FROM orders WHERE id IN (4728, 4725, 4719)")
    pages.append(after(pages[-1][-1]))
    for number, page in enumerate(pages, 1):
        print(f"page {number}:", *[id for _, id in page], " place:", page[-1])
```

```text
$ python3 step2.py 4711
page 1: 4730 4729 4728 4727 4726 4725 4724 4723 4722 4721  place: ('2026-05-06', 4721)
page 2: 4720 4719 4718 4717 4716 4715 4714 4713 4712 4711  place: ('2026-05-03', 4711)
page 3: 4710 4709 4708 4707 4706 4705 4704 4703 4702 4701  place: ('2026-04-30', 4701)
page 4: 4700 4699 4698 4697 4696 4695 4694 4693 4692 4691  place: ('2026-04-26', 4691)
```

Four pages without a double and without a gap, although three orders came, three went, and 4711 itself is gone too. The comparison needs only its values, not the row.

The index from step 1 serves both ways, but not equally well. SQLite says how it finds page 3:

```text
$ python3 step2.py plan
OFFSET: SCAN orders USING COVERING INDEX orders_by_time
keyset: SEARCH orders USING COVERING INDEX orders_by_time (created_at<?)
```

`SCAN` begins at the front and counts, `SEARCH` goes down through the index to the place. Take the index out of step 1 and ask again: then the keyset reads and sorts the whole table too.

Step 3 makes an API answer out of it. `pack` writes version, place and question as text and puts a seal in front: an **HMAC**, a check value that only somebody with the secret can compute. `list_orders` reads one row more than it returns.

```python
import base64, hashlib, hmac, json, sys
from step2 import START, after

SECRET = b"only the server knows this"

def pack(place, query):                     # place and question, readable, plus a seal
    raw = json.dumps([1, place, query], separators=(",", ":")).encode()
    seal = hmac.new(SECRET, raw, hashlib.sha256).digest()[:12]
    return base64.urlsafe_b64encode(seal + raw).decode().rstrip("=")

def unpack(cursor, query):
    try:
        data = base64.urlsafe_b64decode(cursor + "=" * (-len(cursor) % 4))
    except ValueError:
        raise ValueError("400 this isn't a cursor")
    seal, raw = data[:12], data[12:]
    if not hmac.compare_digest(seal, hmac.new(SECRET, raw, hashlib.sha256).digest()[:12]):
        raise ValueError("400 this cursor was changed")
    version, *rest = json.loads(raw)
    if version != 1:                        # a newer format reads the old one too, as long as walks with it are running
        raise ValueError("400 this cursor has an unknown format")
    place, old_query = rest
    if old_query != query:
        raise ValueError("400 this cursor belongs to another question")
    return place

def list_orders(cursor=None, limit=10, query="created_at desc"):
    limit = max(1, min(limit, 100))
    rows = after(START if cursor is None else unpack(cursor, query), limit + 1)     # one more than asked for
    page, more = rows[:limit], len(rows) > limit
    return {"data": [{"id": id, "created_at": at} for at, id in page],
            "has_more": more, "next_cursor": pack(page[-1], query) if more else None}

if "answer" in sys.argv:                    # one whole answer, as a client gets it
    print(json.dumps(list_orders(list_orders(limit=2)["next_cursor"], limit=2), indent=1))
elif __name__ == "__main__":
    page2 = list_orders(list_orders()["next_cursor"])
    cursor = page2["next_cursor"]
    print("page 2 ends at", page2["data"][-1])
    print("cursor", cursor)
    print("holds ", base64.urlsafe_b64decode(cursor + "=" * (-len(cursor) % 4))[12:].decode())
    for name, bad in (("one letter changed", cursor[:-1] + "A"), ("invented", "page-3"), ("empty", "")):
        try:
            list_orders(bad)
        except ValueError as error:
            print(f"{name}: {error}")
    try:
        list_orders(cursor, query="total desc")
    except ValueError as error:
        print("other order:", error)
```

```text
$ python3 step3.py
page 2 ends at {'id': 4711, 'created_at': '2026-05-03'}
cursor wniB-H5XVPFahwyAWzEsWyIyMDI2LTA1LTAzIiw0NzExXSwiY3JlYXRlZF9hdCBkZXNjIl0
holds  [1,["2026-05-03",4711],"created_at desc"]
one letter changed: 400 this cursor was changed
invented: 400 this cursor was changed
empty: 400 this cursor was changed
other order: 400 this cursor belongs to another question
```

The third line shows how little Base64 hides: the place is readable for everybody. The last four lines are the refusals. A changed byte breaks the seal, and `page-3` never had one. (Only the last letter has some room: 71 letters hold two bits more than 53 bytes, and Python ignores them. The bytes inside stay the same.) The empty cursor is refused too, because `list_orders` asks whether there's a cursor at all (`is None`), and not whether it's empty. The shorter `if cursor` would send that client back to page 1. And a cursor from the list by time isn't accepted for a list by total.

<a id="by-26"></a>
## `BY-26` API, Client & Broken Notes
<!-- Build Your Own |  | Step 4: a real server and a client that walks, then two ways to break it -->
Now with HTTP. The client `walk` knows two things: ask again with `next_cursor`, and stop at `has_more: false`. It never looks into the string.

```python
import json, threading, urllib.error, urllib.parse, urllib.request
from http.server import BaseHTTPRequestHandler, HTTPServer
from step1 import add
from step3 import list_orders

class Api(BaseHTTPRequestHandler):
    def do_GET(self):
        ask = dict(urllib.parse.parse_qsl(urllib.parse.urlsplit(self.path).query, keep_blank_values=True))
        try:
            status, answer = 200, list_orders(ask.get("cursor"), int(ask.get("limit", 10)))
        except ValueError as error:
            status, answer = 400, {"error": str(error)}
        body = json.dumps(answer).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def log_message(self, *words): pass

def walk(address, limit):                   # the client: it never looks into the cursor
    cursor, pages = None, 0
    while True:
        ask = {"limit": limit} | ({"cursor": cursor} if cursor is not None else {})
        with urllib.request.urlopen(f"{address}?{urllib.parse.urlencode(ask)}") as answer:
            page = json.load(answer)
        pages += 1
        yield pages, page
        if not page["has_more"]:
            return
        cursor = page["next_cursor"]

if __name__ == "__main__":
    server = HTTPServer(("127.0.0.1", 0), Api)          # 0 = any free port
    threading.Thread(target=server.serve_forever, daemon=True).start()
    seen = []
    for number, page in walk(f"http://127.0.0.1:{server.server_port}/v1/orders", 10):
        seen += [order["id"] for order in page["data"]]
        if number == 2: add(4731, 4733)                 # three new orders, while the client drinks a coffee
        if number in (1, 2, 3, 100):
            print(f"page {number:>3}: {seen[-10]} to {seen[-1]}, has_more {page['has_more']}")
    print(f"{number} requests, {len(seen):,} orders, {len(seen) - len(set(seen))} twice, "
          f"{len(set(range(3731, 4731)) - set(seen))} missing")
```

```text
$ python3 step4.py
page   1: 4730 to 4721, has_more True
page   2: 4720 to 4711, has_more True
page   3: 4710 to 4701, has_more True
page 100: 3740 to 3731, has_more False
100 requests, 1,000 orders, 0 twice, 0 missing
```

100 requests, each order once, in spite of three new orders after page 2. Those three aren't in the walk. "0 missing" speaks about the 1,000 that were there at the start.

**Break it.** What if the note holds only the date? Ask for the page behind 3 May, once with `<` and once with `<=`. Then somebody imports 12 orders with one and the same time:

```text
$ python3 break.py ties
page 2 ends with 4712 4711
page 3, created_at <  the note: 4709 4708 4707 ...
page 3, created_at <= the note: 4712 4711 4710 ...
after an import, <=: page 1 5012 to 5003  page 2 5012 to 5003  page 3 the same, for ever
```

With `<`, 4710 is gone, the third card of 3 May. With `<=`, 4712 and 4711 come again. After the import, `<=` never gets past the first page, and a client that trusts `has_more` asks for it until somebody stops it. That's what the tie-breaker of [`PS-07`](#ps-07) is for. Here is the program, with the moving order from [`CO-17`](#co-17) in its second half:

```python
import sys
from step1 import db
from step2 import START, after

def ids(rows): return [id for _, id in rows]

if "ties" in sys.argv:                      # the note says "3 May" and nothing else
    page = after(after(START)[-1])
    def by_day(compare, day):
        return ids(db.execute(f"SELECT created_at, id FROM orders WHERE created_at {compare} ? ORDER BY created_at DESC, id DESC LIMIT 10", (day,)))
    print("page 2 ends with", *ids(page)[-2:])
    print("page 3, created_at <  the note:", *by_day("<", page[-1][0])[:3], "...")
    print("page 3, created_at <= the note:", *by_day("<=", page[-1][0])[:3], "...")
    db.executemany("INSERT INTO orders VALUES (?, '2026-05-20')", [(id,) for id in range(5001, 5013)])      # an import: 12 orders, one time
    one, two = by_day("<=", "9999"), by_day("<=", "2026-05-20")
    print("after an import, <=: page 1", one[0], "to", one[-1], " page 2", two[0], "to", two[-1], " page 3 the same, for ever")
    assert one == two

if "moving" in sys.argv:                    # sorted by a time that changes: a customer edits order 4705
    db.execute("ALTER TABLE orders ADD COLUMN updated_at TEXT")
    db.execute("UPDATE orders SET updated_at = created_at")
    def walk(compare, direction, place, stop):
        seen = []
        while rows := db.execute(f"""SELECT updated_at, id FROM orders WHERE (updated_at, id) {compare} (?, ?)
                                     ORDER BY updated_at {direction}, id {direction} LIMIT 10""", place).fetchall():
            seen += ids(rows)
            place = rows[-1]
            if stop in ids(rows):
                db.execute("UPDATE orders SET updated_at = '2026-05-10' WHERE id = 4705")
        return seen.count(4705)
    print("newest first, edited before we get there: 4705 is read", walk("<", "DESC", START, 4711), "times")
    db.execute("UPDATE orders SET updated_at = created_at")
    print("oldest first, edited after we read it:    4705 is read", walk(">", "ASC", ("", 0), 4705), "times")
```

**Measure it.** `depth.py` next to this page compares both ways on a million orders ([`AN-15`](#an-15)). It needs PostgreSQL 17 on your computer. `pg_config --bindir` prints its `bin` folder: put that into the environment variable `PGBIN`. The program starts a database of its own in a temporary folder and removes it at the end.

**Extend it.** Give the table of step 1 a column `status` and make every second order `paid`. Then add the filter `status=paid`, put it into the question of the cursor, and create the index `(status, created_at, id)`.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four exercises with answers that have run -->
**1.** A list has 5,000 orders, a page 50. How many rows does the database touch in a whole walk, with OFFSET and with a cursor that reads one row more?

<details><summary>Answer</summary>

There are 5,000 / 50 = 100 pages. With OFFSET: 50 × 100 × 101 / 2 = 252,500 rows. With the cursor 99 pages read 51 rows, and the last one finds only 50: 99 × 51 + 50 = 5,099. That's 50 times less, for a list that most people would call short.

</details>

**2.** Write `before(place)`: the page in front of a given order, in the same direction as all other pages.

<details><summary>Answer</summary>

Turn the comparison and the order round, take ten, and turn the result round. If you only turn the comparison, you get the ten newest orders of the whole list.

```python
from step1 import add, db
from step2 import START, after

def before(place, take=10):                 # the nearest newer ones, then turned round
    rows = db.execute("""SELECT created_at, id FROM orders WHERE (created_at, id) > (?, ?)
                         ORDER BY created_at, id LIMIT ?""", (*place, take)).fetchall()
    return rows[::-1]

one = after(START); two = after(one[-1]); three = after(two[-1])
back = before(three[0])
print("page 3 begins with", three[0][1])
print("page before it:", *[id for _, id in back])
assert back == two
add(4731, 4733)
newer = [id for _, id in before(one[0])]
print("before page 1, after the coffee:", *newer)
assert newer == [4733, 4732, 4731]
```

```text
$ python3 ex2.py
page 3 begins with 4710
page before it: 4720 4719 4718 4717 4716 4715 4714 4713 4712 4711
before page 1, after the coffee: 4733 4732 4731
```

The last line is the way back from page 1, after Bruno's three new cards: a page of three. An app that shows it as page 1 looks half empty, so load the first page anew instead.

</details>

**3.** The orders lie on four machines (shards), by `id % 4`, the rest when you divide the id by 4: 4711 lies on machine 3. Write a router that gives out the same pages as before, and count the rows that it receives.

<details><summary>Answer</summary>

Each shard gets the same place and offers ten orders. `heapq.merge` joins lists that are already sorted.

```python
import heapq
from step1 import db
from step2 import START

SHARDS = 4

def shard_page(shard, place, take):         # what one machine does
    return db.execute("""SELECT created_at, id FROM orders WHERE id % ? = ? AND (created_at, id) < (?, ?)
                         ORDER BY created_at DESC, id DESC LIMIT ?""", (SHARDS, shard, *place, take)).fetchall()

def page(place, take=10):                   # what the router does
    lists = [shard_page(s, place, take) for s in range(SHARDS)]
    return list(heapq.merge(*lists, reverse=True))[:take], sum(map(len, lists))

place, seen, read = START, [], 0
while True:
    rows, touched = page(place)
    read += touched
    if not rows: break
    seen += rows
    place = rows[-1]
print("page 3:", *[id for _, id in seen[20:30]])
print(f"{len(seen):,} orders, {len(set(seen)):,} different, {read:,} rows sent to the router")
```

```text
$ python3 ex3.py
page 3: 4710 4709 4708 4707 4706 4705 4704 4703 4702 4701
1,000 orders, 1,000 different, 3,940 rows sent to the router
```

Almost four rows arrive for each one that's used. It isn't exactly four, because at the end of the list the shards have fewer than ten left.

</details>

**4.** A list has exactly 1,000 orders, and `limit` is 100. How many requests does a client need that looks at `has_more`, and how many one that stops at the first page that isn't full?

<details><summary>Answer</summary>

Ten and eleven. The tenth page is full, so the second client has to ask once more and gets nothing. Worse: if the server ever sends a short page in the middle, that client stops there and believes that it's finished.

```python
from step1 import by_offset
from step3 import list_orders

pages, cursor = 0, None
while True:
    page = list_orders(cursor, 100)
    pages += 1
    if not page["has_more"]: break
    cursor = page["next_cursor"]
print("1,000 orders, limit 100, one row more is read:", pages, "requests")
pages = 0
while len(by_offset(pages * 100, 100)) == 100: pages += 1
print("the same, stopped by the first page that isn't full:", pages + 1, "requests")
```

```text
$ python3 ex4.py
1,000 orders, limit 100, one row more is read: 10 requests
the same, stopped by the first page that isn't full: 11 requests
```

</details>

The other programs of this page: `python3 walk.py` (the sums), `python3 cursors.py` (three real cursors), and three that need PostgreSQL 17: `python3 gap.py` (the lost order), `python3 tx.py` (the table for the safe sync) and `python3 depth.py` (the measurement).

# Reference
To look things up: common mistakes, formulas, terms and sources.

<a id="rf-28"></a>
## `RF-28` Common Mistakes
<!-- Reference | Look it up | What people get wrong about pages, and what's true -->
| Wrong | Right |
|---|---|
| "The index makes OFFSET fast" | The index gives the order, not the place. The skipped entries are still read |
| "A cursor gives a frozen list" | It fixes where you go on, not what's there. Each page shows its own moment |
| "A cursor catches everything" | Not what comes in before its place, and not what gets its number early and is committed late |
| "`created_at` is precise enough" | One import gives thousands of rows the same time. The last sort column has to be unique |
| "A page with 80 of 100 is the last one" | Only the sign says so: `has_more`, or no next cursor |
| "An empty cursor means page 1" | Only a missing one does. An empty one is a client's mistake, and page 1 as the answer makes it walk in a circle |
| "The count was right, so nothing is missing" | Three doubles hide three gaps |
| "Base64 protects the cursor" | It's a way of writing. Everybody can open it |
| "The keyset query returns the right rows, so it's fine" | Look at the plan. With `OR`, PostgreSQL reads as much as OFFSET, and MySQL with the row comparison may too |
| "OFFSET is always wrong" | For a short list with page numbers it's simple and good enough |

**calc**: each line is shown on this page by a program, a plan or a source.

<a id="rf-29"></a>
## `RF-29` Formulas & Glossary
<!-- Reference |  | Three sums, and the terms with their image from the hall -->
| Quantity | Formula | Example (**calc**) |
|---|---|---|
| Rows of a deep page | page × size | 1,000 × 100 = 100,000 |
| Rows of a whole walk with OFFSET | size × pages × (pages + 1) / 2 | 10 × 100 × 101 / 2 = 50,500 |
| Rows of a whole walk with a cursor | about pages × (size + 1) | 400,000 × 101 = 40,400,000 |
| Time of one chain | pages × time of a request | 400,000 × 0.08 s = 8.9 h |
| Rows for one page from *k* shards | *k* × (size + 1) | 16 × 101 = 1,616 |

| Term | Meaning | In the hall |
|---|---|---|
| Keyset, seek method | the columns that fix the order, used to find the next page | date and number on the note |
| Opaque | the client can't rely on what's inside | a sealed envelope |
| Predicate | the condition in `WHERE` | "below 4711" |
| Snapshot | one moment of the database, the same for several queries | one photo of the whole wall |
| Transaction | changes that count together, from the commit on | writing the card at home, until it hangs |
| Shard | one of several machines, each with a part of the rows | one of four walls |
| Sync | a program that keeps a copy up to date | Ida, who comes back for what's new |

<a id="rf-30"></a>
## `RF-30` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17 documentation, 7.6 LIMIT and OFFSET [link](https://www.postgresql.org/docs/17/queries-limit.html) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 documentation, 9.25 Row and Array Comparisons [link](https://www.postgresql.org/docs/17/functions-comparisons.html) | `read` |
| <a id="r3"></a>3 | SQLite documentation, Row Values, 3.1 Scrolling Window Queries [link](https://www.sqlite.org/rowvalue.html) | `read` |
| <a id="r4"></a>4 | Google, API Improvement Proposal 158: Pagination [link](https://google.aip.dev/158) | `read` |
| <a id="r5"></a>5 | Stripe API reference, Pagination [link](https://docs.stripe.com/api/pagination?locale=en-US) | `read` |
| <a id="r6"></a>6 | Slack developer documentation, Pagination [link](https://docs.slack.dev/apis/web-api/pagination) | `read` |
| <a id="r7"></a>7 | GitLab documentation, REST API, Pagination [link](https://docs.gitlab.com/api/rest/) | `read` |
| <a id="r8"></a>8 | GitHub documentation, Using pagination in the REST API [link](https://docs.github.com/en/rest/using-the-rest-api/using-pagination-in-the-rest-api), and an answer of api.github.com, 23 December 2026 | `read` |
| <a id="r9"></a>9 | RFC 8288, Web Linking, October 2017 [link](https://www.rfc-editor.org/rfc/rfc8288.txt) | `read` |
| <a id="r10"></a>10 | Slack Engineering, "Evolving API Pagination at Slack", 15 August 2017 [link](https://slack.engineering/evolving-api-pagination-at-slack/) | `read` |
| <a id="r11"></a>11 | Zendesk, Using the Incremental Exports API [link](https://developer.zendesk.com/documentation/ticketing/managing-tickets/using-the-incremental-export-api/) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 documentation, 9.17 Sequence Manipulation Functions [link](https://www.postgresql.org/docs/17/functions-sequence.html) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 documentation, 9.27 System Information Functions [link](https://www.postgresql.org/docs/17/functions-info.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 documentation, 19.11 Client Connection Defaults, transaction_timeout [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17 documentation, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17 documentation, 24.1 Routine Vacuuming [link](https://www.postgresql.org/docs/17/routine-vacuuming.html) | `read` |
| <a id="r17"></a>17 | Elasticsearch reference, index.max_result_window [link](https://www.elastic.co/docs/reference/elasticsearch/index-settings/index-modules) | `read` |
| <a id="r18"></a>18 | Elasticsearch reference, Paginate search results [link](https://www.elastic.co/docs/reference/elasticsearch/rest-apis/paginate-search-results) | `read` |
| <a id="r19"></a>19 | Drew Martin, "Pagination with Relative Cursors", Shopify Engineering, 12 August 2019 [link](https://shopify.engineering/pagination-relative-cursors) | `read` |
| <a id="r20"></a>20 | Zendesk API reference, Pagination, Offset pagination limit [link](https://developer.zendesk.com/api-reference/introduction/pagination/) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17 documentation, 8.5 Date/Time Types [link](https://www.postgresql.org/docs/17/datatype-datetime.html) | `read` |
| <a id="r22"></a>22 | MDN Web Docs, Date [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date) | `read` |
| <a id="r23"></a>23 | PostgreSQL 17 documentation, 9.9.5 Current Date/Time [link](https://www.postgresql.org/docs/17/functions-datetime.html) | `read` |
| <a id="r24"></a>24 | PostgreSQL 17 documentation, CREATE SEQUENCE [link](https://www.postgresql.org/docs/17/sql-createsequence.html) | `read` |
| <a id="r25"></a>25 | PostgreSQL 17 documentation, 65.7 Heap-Only Tuples (HOT) [link](https://www.postgresql.org/docs/17/storage-hot.html) | `read` |
| <a id="r26"></a>26 | MySQL 8.4 Reference Manual, 10.2.1.22 Row Constructor Expression Optimization [link](https://dev.mysql.com/doc/refman/8.4/en/row-constructor-optimization.html) | `read` |
