<!-- AD-08.63 | deep | M -->
# Choosing a Shard Key
`AD-08.63` [Distributed Systems](../../README.md) › Sharding › Shard Operations · about 60 minutes

When data no longer fits on one computer, it's divided over several. The shard key is the rule that says which row goes to which computer. It's chosen in an afternoon, and it decides for years which questions one computer can answer and which ones wake up all of them. After this page you can score the candidates for your own table with a pencil, find the one customer who breaks the best of them, and read in a database's plan whether your choice worked.

The trap: the evenest rule isn't the best one. It can fill all computers perfectly and still be the wrong rule, because nobody asks by it.

**Needs**: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md) and [Access Patterns & Read/Write Ratio](../../../system-design/requirements/access-patterns-read-write-ratio/README.md) help for Level 3. **Leads to**: [Rebalancing & Resharding](../rebalancing-resharding/README.md), [Hot Partitions](../hot-partitions/README.md), [Local vs Global Secondary Indexes](../local-vs-global-secondary-indexes/README.md), [Scatter-Gather Queries](../scatter-gather-queries/README.md).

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
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Sixteen Empty Rooms</a></td><td>Why one clerk drowns while fifteen drink coffee</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Question at the Counter</a></td><td>Why the evenest rule is useless to the people who come</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Airport Line</a></td><td>How the best rule breaks on one large value, and how it's repaired</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Rooms to Shards</a></td><td>The same choice, for the orders of half a million shops</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Scoring a Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Scoring a Key</h3>
    <h8>Questions first</h8></td>
    <td nowrap><code>KS-05</code></td><td><a href="#ks-05">Query Fan-Out per Key</a></td><td>How many shards have to work, for each candidate</td></tr>
    <tr><td nowrap><code>KS-06</code></td><td><a href="#ks-06">Cardinality, Skew & Growing Keys</a></td><td>Four tests that throw out a column before you count</td></tr>
    <tr><td nowrap><code>KS-07</code></td><td><a href="#ks-07">Co-Location & Transactions</a></td><td>Rows that change together, and tables that are read together</td></tr>
    <!-- Repairing a Key -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Repairing a Key</h3>
    <h8>The queries and the shop that don't fit</h8></td>
    <td nowrap><code>RK-08</code></td><td><a href="#rk-08">Compound Shard Keys</a></td><td>A large value gets several shards, all others keep one</td></tr>
    <tr><td nowrap><code>RK-09</code></td><td><a href="#rk-09">Second Ways In</a></td><td>What to do for queries that don't know the key</td></tr>
    <tr><td nowrap><code>RK-10</code></td><td><a href="#rk-10">Declaring the Key</a></td><td>The one line in five systems, and what each one forbids afterwards</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 21 minutes</td></tr>
    <!-- Fan-Out -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Fan-Out</h3>
    <h8>What a query touches</h8></td>
    <td nowrap><code>FO-11</code></td><td><a href="#fo-11">Ten Milliseconds of Queries</a></td><td>Which shards light up, for six queries and four keys at once</td></tr>
    <tr><td nowrap><code>FO-12</code></td><td><a href="#fo-12">Partition Pruning in PostgreSQL</a></td><td>How a real plan shows whether the query knew the key</td></tr>
    <tr><td nowrap><code>FO-13</code></td><td><a href="#fo-13">Cost of an Empty Shard Query</a></td><td>A shard that finds nothing works nearly as much as one that finds the row</td></tr>
    <!-- Skew -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Skew</h3>
    <h8>The fault that takes a year</h8></td>
    <td nowrap><code>SK-14</code></td><td><a href="#sk-14">The Largest Customer Grows</a></td><td>How a good key turns bad without a change in the program</td></tr>
    <!-- Moves -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Moves</h3>
    <h8>When the key isn't fixed</h8></td>
    <td nowrap><code>MV-15</code></td><td><a href="#mv-15">Rows That Change Their Key</a></td><td>An update that is really a delete and an insert</td></tr>
    <tr><td nowrap><code>MV-16</code></td><td><a href="#mv-16">Shard Bits in a 64-Bit ID</a></td><td>How a number finds its shard without asking anybody</td></tr>
    <tr><td nowrap><code>MV-17</code></td><td><a href="#mv-17">Changing the Key Later</a></td><td>What it takes, and whether to divide at all</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three companies and their key</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Foursquare Outage, 2010</a></td><td>A shard that outgrew its memory while the other one had room</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Slack, 2016 to 2020</a></td><td>From the workspace as the only key to a key for each kind of data</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Notion, 2021 to 2023</a></td><td>A customer as the key, 480 slots, and the regret about an ID</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">A Scorer for Shard Keys</a></td><td>From a table of questions to a key that needs one shard for nearly everything</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>The same data and the same shards, and another key wins</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>From a multiplication to a stranger's number</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Choosing by Access Pattern</a></td><td>Six kinds of systems, the usual key, and its warning</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A lost property office with sixteen rooms. No computer needed.

<a id="id-01"></a>
## `ID-01` Sixteen Empty Rooms
<!-- The Idea | A scene | Why one clerk drowns while fifteen drink coffee -->
A large railway collects what people leave on its trains: umbrellas, gloves, suitcases, once a tuba. The office moves to a new building with sixteen rooms and a clerk in each. Hester runs it, and she has one afternoon to say **which thing goes into which room**. Once the shelves are full, nobody will want to carry everything around again.

![Old suitcases and trunks piled up at a railway station](./figures/luggage.jpg)
*Figure 1: They have to go somewhere, and somebody has to find them again. Photo: Acabashi, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Baggage_cases_luggage_trunks_Epping-Ongar-Railway_North_Weald_Essex_England.jpg). Scaled down.*

Things are kept for sixteen weeks, and there are sixteen rooms. So Hester's first idea is a room for each week. It sounds tidy.

On Monday 640 things arrive. All of them were found this week, so all of them go to room 1, to Idris. A clerk needs 4 minutes to write a tag and find a shelf, which makes 120 things in a day of eight hours. In the evening 520 are still on the floor.

![Idris stands in room 1 before a mountain of suitcases: 120 shelved, 520 to go. The clerks of rooms 2 and 3 got nothing today, and one offers coffee](./figures/mountain.svg)
*Figure 2: There are enough clerks for 1,920 things a day. The rule sends all 640 to one of them.*

Next week the rule says room 2, and the mountain moves there. It never gets smaller. It only changes rooms.

<a id="id-02"></a>
## `ID-02` The Question at the Counter
<!-- The Idea |  | Why the evenest rule is useless to the people who come -->
Hester's second idea is a strict one. Every thing gets a tag with a number, and the number decides: 1 goes to room 1, 2 to room 2, 17 to room 1 again. Now each room gets 40 things a day, and nobody has a mountain.

Then Wendell comes in.

![Four pictures. Wendell asks for a blue umbrella, coast line, last Tuesday. Hester asks for its tag number, which he has never seen. Idris looks in room 1 and finds nothing. After fifteen times no, room 7 has it](./figures/umbrella.svg)
*Figure 3: The number knows the room. But nobody who lost an umbrella knows its number.*

One umbrella keeps sixteen clerks busy. On a normal day 320 people ask. A look into one room takes a minute, so that's 320 × 16 = 5,120 minutes, 320 for each clerk. Shelving 40 things takes another 160. Together that's 480 minutes, the whole day of eight hours, without a minute to spare. The rooms are filled perfectly, and the office is at its limit.

So Hester does what she should have done first. She stops looking at the things and **writes down the questions**. What do people know when they come? Nearly everybody knows what it is, and most know on which line they sat. About the day they often err. The tag number nobody knows.

![Four plans of the sixteen rooms. By week: one room gets everything, one room looks. By kind: umbrellas fill one room, one room looks. By tag number: all rooms even, all sixteen look. By line: the airport line overflows one room, one room looks](./figures/rules.svg)
*Figure 4: A rule has two sides: how evenly it fills the rooms (bars), and how many rooms one question needs (green dots).*

| Rule | One question needs | The fullest room gets, a day | What goes wrong |
|---|---|---|---|
| By week | 1 room, if the day is known | 640 things | one clerk does everything |
| By kind | 1 room | 120 umbrellas | its clerk is busy all day with shelving, and has no minute for questions. And a black case is a "case" until somebody opens it and finds a trumpet. Then it has to move |
| By tag number | 16 rooms | 40 | everybody looks for everything |
| By line | 1 room, for those who know their line | 160 from the airport line | room 1 can't keep up |

A room for each owner's name would be ideal. But an umbrella doesn't say whose it is, and a rule can only use what's known when the thing comes in.

<a id="id-03"></a>
## `ID-03` The Airport Line
<!-- The Idea |  | How the best rule breaks on one large value, and how it's repaired -->
Hester takes the line. It's fixed at the moment when a thing is found, it never changes, and most people know it. A pair of gloves from one train even stays together, because both came from the same line.

One thing spoils it. A quarter of everything comes from the airport line: 160 things a day, and a clerk manages 120. The other lines share fifteen rooms and leave them half asleep. More rooms don't help: if the whole airport line has to be in one room, a building with a hundred rooms has the same mountain in one of them.

So the airport line gets a rule of its own. Its things are dealt out in turn over four rooms: tag 1 to room 1, tag 2 to room 2, tag 5 to room 1 again. The other lines share the remaining twelve.

![Two plans. Before, room 1 gets 160 things a day from the airport line and all others 32. After, the airport line has rooms 1 to 4, and all sixteen rooms get 40](./figures/airport.svg)
*Figure 5: Four rooms for the one large line. A question about the airport now needs four rooms, any other still one.*

It has a price: whoever comes from the airport makes four clerks look. And a pair of gloves from the airport line, tags 5 and 6, now lies in two rooms. For all other lines nothing changes.

And there's a last trick. Some people get a letter from the office: "We have your bag, tag 4711." The letter knows nothing about a line. So from now on the tag **begins with the room**: 07-4711. Whoever holds the letter holds the room.

What remains are the people who changed trains three times and don't know their line. For them sixteen clerks have to look. There are few of them, and that's the point: Hester didn't find a rule that's good for every question. She found one that's good for the questions that come most.

<a id="id-04"></a>
## `ID-04` From Rooms to Shards
<!-- The Idea |  | The same choice, for the orders of half a million shops -->
You open a web shop's page and tap "my orders". Behind it lies a list of all orders that anybody ever placed. For a large company that's too much for one computer, so it's divided over sixteen. Each of these is called a **shard**, as in a piece of something broken. The rule that sends each order to its shard uses one of its facts: who bought it, which shop sold it, its number, or its day. That fact is the **shard key**.

If the orders are divided by shop, a shop sees its list at once: one computer has all of it. But your orders come from many shops, so for your page sixteen computers have to look.

![Sixteen computers, drawn twice. When a shop opens its list, one of them works. When a buyer opens "my orders", all sixteen work](./figures/bridge.svg)
*Figure 6: The orders are divided by shop. The shop is the traveler who knows the line, and you are Wendell under the rule of the tag.*

If they're divided by buyer, it's the other way round. No rule makes both fast.

| Word | In the office | In plain words |
|---|---|---|
| **Row** | a thing | one entry in a list, such as one order |
| **Shard** | a room with its clerk | one of several computers that share the data |
| **Shard key** | what the rule looks at: week, kind, tag number, line | the fact about a row that decides on which shard it lies |
| **Query** | the question at the counter | a program asks for data |
| **Scatter** | sixteen clerks look | a query has to ask all shards, because it doesn't know the key |
| **Skew** | the airport line | one value has far more rows than the others |
| **Compound key** | line, and for the airport also the tag number | a key made of two facts, to divide what's too large for one shard |

**Where the picture stops being true.** Sixteen computers look at the same time, so Wendell wouldn't wait sixteen times as long. But all sixteen have worked, and for that time none of them helped anybody else. A thing can only be in one room. A row can be copied, so a company can keep the same orders twice, once by shop and once by buyer. And lost things are fetched or thrown away after sixteen weeks, while orders stay for years, so a room that's too full doesn't empty by itself.

**Where you've met it.** Phone books are divided by town and then sorted by name. That's perfect for "Miller in Springfield", and useless for "whose number is 555-0142?". When you call a company and the first question is "your customer number, please?", it asks for its key.

**In one breath**: if data is too much for one computer, a rule spreads it over many, and the rule looks at one fact of each row. Choose the fact that most questions already know, or every question has to ask everybody. And look out for the one customer who's so large that a single computer can't hold them.

How do you find the best rule before the shelves are full? With a list of questions, a multiplication, and a look at the largest customer.

# Level 2: How it works
The office is a database now, and it belongs to Orchard, a platform on which 500,000 shops sell. A line is a shop, and the airport line is shop 1, the largest one. The airport line brought a quarter of everything. Shop 1 has only 4 % of all orders, and we'll see that this is enough to fill its shard more than half above the others.

These words come up from here on:

- A **database** keeps **tables**. A table has **rows** (one order) and **columns** (the facts about it: number, shop, buyer, day). SQL is the language in which programs ask it.
- An **ID** is a number that names one row, such as `order_id`.
- **PostgreSQL**, **MySQL**, **SQLite**, **MongoDB** and **DynamoDB** are databases. **Citus** divides a PostgreSQL over many servers, **Vitess** does it for MySQL. All of them come up as examples, and you don't have to know any.
- An **index** is a sorted list beside the table, like the register of a book. With it a shard finds one row among 60 million without reading the others.
- The **router** is the program that knows the rule and passes each query to the right shards.
- A **shard query** is the work of one shard for one query. A query that goes to all 16 shards makes 16 shard queries.
- A **transaction** is a group of changes of which either all happen or none.
- A **hash** turns any value into a number that looks random, and the same value always into the same number. `hash(shop) % 16`, the rest after a division by 16, is a shard from 0 to 15. How it works is in [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md).
- The opposite of a hash is a **range**: values from 1 to 1,000 on the first shard, 1,001 to 2,000 on the second. Neighbors stay together. More in [Range Partitioning](../../sharding-strategies/range-partitioning/README.md).
- A **GB** is a billion bytes, a **TB** a thousand GB.

![Shop 12 asks for its newest orders with shop_id, and the router sends the query to one shard. Buyer 4711 asks for their orders without a shop, and the router sends the query to all sixteen](./figures/parts.svg)
*Figure 7: The key is `shop_id`. The solid arrow is a query that knows it, the dashed ones are a query that doesn't.*

This is the way of one query:

1. A program sends it: "the newest 20 orders of shop 12".
2. The router looks for the shard key in it. It finds `shop_id = 12`.
3. It computes the hash and gets one shard. If the key is missing, it takes all sixteen.
4. Each shard that was asked searches its own index and answers.
5. The router passes the answer on. If several shards answered, it first merges their lists and cuts the result to 20.

## Reference platform
| Parameter | Value | Origin |
|---|---|---|
| Shops | 500,000, the largest has 40 million orders | set |
| Orders | 1 billion, 2 million new ones a day, so 500 days | set |
| Largest shop, share | 40 million of 1 billion = 4 % | calc |
| Largest shop when the key was chosen | 0.5 % | set |
| Sizes of the shops | shop number n has 1 / n^0.9133 of the orders of shop 1 | set |
| Size | 2 KB per order with its lines and indexes, 2 TB in all | set |
| Changes of status per order | 3 | set |
| Shards | 16, so 125 GB each on average | set |
| Queries at the busiest time | 20,000 a second, of six kinds | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

The six kinds of queries, and what each one knows (set):

| Query | A second | Columns that it knows |
|---|---:|---|
| Open one order (a shop is logged in) | 9,000 | `order_id`, `shop_id` |
| Newest 20 orders of a shop | 6,000 | `shop_id`, and "the newest" is a hint at `created_at` |
| My orders, for a buyer | 2,500 | `buyer_id` |
| Status of an order, from the link in a mail | 2,000 | `order_id` |
| Today's sales of a shop | 400 | `shop_id`, `created_at` |
| Place an order | 100 | all four |

Changes of an order's status, 300 a second, aren't in the list. Whoever makes one knows the order and the shop, so they'd add 300 shard queries under `order_id` and `shop_id` and 4,800 under the other two. The ranking stays the same.

<a id="ks-05"></a>
## `KS-05` Query Fan-Out per Key
<!-- Scoring a Key | Questions first | How many shards have to work, for each candidate -->
Hester wrote down the questions, how often each comes, and how many rooms it needs. That's the whole method. A query that knows the key asks 1 shard, any other asks 16. **Fan-out** is this number of shards per query. Multiply it by the rate, and add up.

```text
$ python3 step1.py
shards asked per question  a second    order_id    buyer_id     shop_id  created_at
open one order                9,000           1          16           1          16
newest orders of a shop       6,000          16          16           1           2
my orders, for a buyer        2,500          16           1          16          16
status, link in a mail        2,000           1          16          16          16
today's sales of a shop         400          16          16           1           1
place an order                  100           2           2           1           2
shard queries a second       20,000     153,600     281,100      87,500     228,600
```

One column by hand, for `shop_id`: four kinds of queries know the shop, 9,000 + 6,000 + 400 + 100 = 15,500, one shard each. The other two don't, (2,500 + 2,000) × 16 = 72,000. Together 87,500.

![Stacked columns of shard queries a second, in thousands: order_id 154, buyer_id 281, shop_id 87.5, created_at 229](./figures/fanout.svg)
*Figure 8: The same work, four rules. Color shows which question causes it. Computed by step1.py.*

Three cells need a word:

- **Place an order** writes two rows, the order and the number of pieces that the shop has left. The stock lies with its shop. So only `shop_id` has both on one shard.
- **Newest orders by `created_at`** begins with the shard of this month. If a small shop doesn't have 20 orders in it yet, the router goes on to the shard of the month before. So a list costs 1 or 2 shards, and the table has the 2.
- **16 is for the first 20 rows of a list.** Whoever clicks on to rows 1,001 to 1,020 costs more on many shards, because each of them has to send all its rows up to there: [Pagination](../../../apis-backend/contract-design/pagination/README.md).

Two things surprise most people. `order_id` spreads the rows best, and loses. And `buyer_id` sounds natural for a shop, but only 13 % of these queries know the buyer: 2,600 of 20,000.

**When the sum lies.** It counts a shard query that finds 20 rows like one that finds none. We measure below what that hides. And it's only as good as the rates. Take them from a day of real queries, not from a feeling: most databases can count them for you, in PostgreSQL the extension `pg_stat_statements`, as [Access Patterns](../../../system-design/requirements/access-patterns-read-write-ratio/README.md) shows.

<a id="ks-06"></a>
## `KS-06` Cardinality, Skew & Growing Keys
<!-- Scoring a Key |  | Four tests that throw out a column before you count -->
Some columns can't be a key, whatever the questions are. Four tests find them.

1. **Enough different values?** Their number is called the **cardinality**. An order's `status` has perhaps five values: new, paid, sent, returned, canceled. All rows with the same value go to the same shard, so at most 5 of 16 shards hold anything. Citus and MongoDB both warn of it in their manuals. [[1]](#r1)[[2]](#r2)
2. **No value too heavy?** That's **skew**. A value with the share s sits on one shard, together with that shard's part of the rest: s + (1 − s)/16. For shop 1 that's 4 % + 96 %/16 = 10 %, or 200 GB instead of 125.
3. **Doesn't it grow with the clock?** With `created_at`, and also with numbers that are simply counted up, all new rows have the highest values. If the shards hold ranges of them, every new row goes to the last shard. A hash of the value cures that, and takes away the ranges. [[2]](#r2)
4. **Does it stay the same?** If the value changes, the row has to move to another shard, like the case with the trumpet.

| Column | Values | Heaviest value | Grows with the clock | Can change | Verdict |
|---|---|---|---|---|---|
| `status` | 5 | most orders are "sent" in the end | no | several times | out |
| `created_at`, one range per shard | many | even | **yes** | no | out: all 20,000 queries a second meet on the newest shard |
| `order_id`, hashed | 1 billion | one row | no, thanks to the hash | no | possible |
| `buyer_id`, hashed | many millions | small | no | hardly | possible |
| `shop_id`, hashed | 500,000 | **4 %** | no | no | possible, with a cure for shop 1 |

How bad is it for each key on its busiest shard?

```text
$ python3 step2.py
key          fullest shard        busiest shard, queries/s   mean of all
order_id      6.2% = 125 GB                  9,600              9,600
buyer_id      6.2% = 125 GB                 17,569             17,569
shop_id       9.8% = 196 GB                  6,016              5,469
created_at    6.2% = 125 GB                 20,000             14,288
shop 1 lives on shard 12, which holds 9.8%. Shops 1 to 5: 4.0%, 2.1%, 1.5%, 1.1%, 0.9%
```

- With `created_at` the disks are perfectly even, and it's still the worst: every query either belongs to the newest month or has to ask everybody. Its shard does 20,000 of 20,000.
- With `shop_id` the fullest shard holds 9.8 %. The formula said 10 %. The difference is luck: the hash gave this shard a little less than its share of the other shops.
- Even so, the busiest shard under `shop_id` works less than any shard under `order_id`. An uneven key that the queries know beats an even one that they don't.

```mermaid
flowchart TB
  A["Write down the queries,<br/>with their rates"] --> B["Throw out columns with<br/>few values, a clock,<br/>or changes"]
  B --> C["For each one left:<br/>sum of rate × shards"]
  C --> D{"Largest value<br/>small enough?"}
  D -->|"yes"| E["Take the lowest sum"]
  D -->|"no"| F["Split that value:<br/>compound key"]
  F --> E
  E --> G["Give the queries that still<br/>scatter their own way in"]
```
*Figure 9: The order matters. The largest value is looked at after the sums, because it can be cured. A key that nobody knows can't.*

<a id="ks-07"></a>
## `KS-07` Co-Location & Transactions
<!-- Scoring a Key |  | Rows that change together, and tables that are read together -->
The two gloves of a pair belong in one room. For a database this means: **rows that are changed in one transaction get the same key.** On one shard a transaction costs nothing extra. Over two shards both first have to say "I can", and only then "do it" is sent. Between the two messages neither may let anybody else change these rows, and if the one who asks fails right then, they wait. That's called [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md).

So the choice is made for a family of tables, not for one. At Orchard:

| Table | Its own ID | Shard key | Why |
|---|---|---|---|
| `orders` | `order_id` | `shop_id` | |
| `order_lines` | `line_id` | `shop_id` | always read and written with its order. The column has to be in this table too, although the order knows it already |
| `stock` | `product_id` | `shop_id` | changes when an order is placed |
| `shops` | `shop_id` | `shop_id` | |
| `countries` | code | none | small and nearly never changed: every shard keeps a full copy |

Tables with the same key and the same rule are **co-located**: row for row, what belongs together lies together. Then the database can put orders and their lines together in one query (a **join**), and each shard does it alone. If `order_lines` were divided by `line_id`, the three lines of one order would lie on up to three shards.

At 100 orders a second, `shop_id` needs no transaction across shards, and each of the other three keys up to 100. (The cure for shop 1 in the next topic takes a little of that back.)

<a id="rk-08"></a>
## `RK-08` Compound Shard Keys
<!-- Repairing a Key | The queries and the shop that don't fit | A large value gets several shards, all others keep one -->
The airport line got four rooms. In the database the shard is computed from two columns: the shop, and for shop 1 also the last bits of the order's number. That's a **compound key**.

```text
$ python3 step4.py
parts of shop 1   fullest shard   its list asks   lists of all shops, shard queries/s
       1              9.8% = 196 GB         1               6,000
       2              8.1% = 161 GB         2               6,240
       4              7.5% = 150 GB         4               6,719
       8              7.4% = 149 GB         8               7,679
      16              7.7% = 154 GB        16               9,597
without shop 1 the fullest shard would hold 7.4%
```

- **Four parts are enough here.** The fullest shard falls from 196 to 150 GB. Eight parts save another 1 GB, because by then the fullest shard isn't full of shop 1 any more. It's full of the hash's luck with all the others. Sixteen parts make it worse again, 154 GB: now that shard gets a sixteenth of shop 1 on top.
- **Each part costs a shard query** for every list of this shop. With four parts 4 % of the lists ask 4 shards, which makes 5,760 + 240 × 4 = 6,720 instead of 6,000.
- **It breaks the rule of the last topic, for this one shop.** The orders are divided by their number and the stock by product, so with one product per order 3 of 4 new orders of shop 1 write on two shards: 100 × 4 % × 3/4 = 3 a second need a two-phase commit. Several products can mean more than two. The lines of an order go where their order goes. There's a way out: each part keeps its own share of every product's stock. Then an order stays on one shard, and pieces have to be moved when one part has sold its share.

So don't split all shops "to be safe". With sixteen parts for everybody, `shop_id` would be as bad as `order_id` for the most frequent list. The list of split shops is short, and the router has to know it.

Some databases do this by themselves. MongoDB with the key `{shop_id: 1, order_id: 1}` keeps ranges of (shop, order), and when shop 1 grows, it can cut its range between two orders and move one half. In others the first column alone picks the shard, and the second only sorts the rows there: [Partition & Clustering Keys](../../../data-storage/document-wide-column-engines/partition-clustering-keys/README.md).

<a id="rk-09"></a>
## `RK-09` Second Ways In
<!-- Repairing a Key |  | What to do for queries that don't know the key -->
With `shop_id` two queries still ask everybody: the link in the mail, and the buyer's own list. They make 72,000 of the 87,500 shard queries. Neither is a reason for another key. Each gets its own way in.

**Put the shard into the ID.** That's the tag that begins with the room. When an order is created, its shard is known, so the number gets it built in. A link with nothing but the number now leads to one shard. It costs nothing, but it has to be decided before the first number is given out. And **somebody has to read it**. A router of your own does, as in step 5 below, and Vitess lets you write such a function [[6]](#r6). PostgreSQL and Citus hash the column that you declare and don't look into your numbers. There the slot becomes a column of its own, that column is the key, and the program adds the slot to every query: `slot = 5120572 % 1024` for one order, and the slots of the shop for a shop's list. The same is needed to split only shop 1.

**Keep a second copy with another key.** Libraries did this for a century. A book stands on one shelf, but it has several cards: one under its author, one under its title, one under its subject.

![A dark wooden cabinet with small numbered drawers. Two handwritten signs stand on top](./figures/card-catalog.jpg)
*Figure 10: Card catalogs in the library of Chittagong University. The books stand elsewhere. A card only says where, and each further card for the same book is one more to write when it's new. Photo: Moheen Reeyad, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Card_catalogs,_Chittagong_University_Library_%2804%29.jpg). Scaled down.*

Orchard keeps a table `orders_by_buyer`, divided by `buyer_id`, with the few columns that the page shows. It costs one more write per order, 100 a second, and saves 2,500 × 15 = 37,500 shard queries. If the page shows the status too, each change of it is one more write: with three changes per order that's 400 a second, still a hundredth of what it saves. The copy lies on another shard than the original, so it isn't written in the same transaction. It follows a moment later: the first shard notes each new order in a list, in the same transaction, and a helper program works through the list and writes the copies. This is the [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md). The helper may write a copy twice after a crash, so the copy has the order's number as its key. A buyer who has just paid and looks at once may not see the order yet, so the page right after the purchase shows it from the answer of the purchase itself.

![Bars of shard queries a second: buyer_id 281,100, created_at 228,600, order_id 153,600, shop_id 87,500, with the slot in the ID 57,500, with a copy for buyers 20,100, with shop 1 in four parts 20,871](./figures/cures.svg)
*Figure 11: The key brings the first large step, the two ways in bring the rest. Splitting shop 1 costs a little and is done for the full shard, not for this sum. Computed by step1.py and step5.py.*

| Way in | Saves, shard queries a second | Costs | Doesn't help |
|---|---:|---|---|
| Copy by `buyer_id` | 37,500 − 100 | a second table that's a moment behind, and its space | a question that nobody foresaw |
| Shard in the ID | 30,000 | nothing, if done from the first row | IDs that exist already |
| Lookup table `order_id` → `shop_id` | 30,000 − 2,000 − 100 | a second step for each query, one more write per order, and a table as long as the orders | the first moment, if it's written later than the order |
| Leave it scattered | 0 | nothing to build | right for a report once an hour |

Some databases keep such a copy themselves, under the name **global index**: a sorted list over all shards that is divided by its own key: [Local vs Global Secondary Indexes](../local-vs-global-secondary-indexes/README.md).

<a id="rk-10"></a>
## `RK-10` Declaring the Key
<!-- Repairing a Key |  | The one line in five systems, and what each one forbids afterwards -->
In most systems the key is one line. Each of them hashes or sorts exactly the columns in it. What differs is whether you can take it back. (A **partition** is what PostgreSQL and DynamoDB call a piece of a table, and the VSchema is the file in which Vitess is told its keys.)

| System | The line | Afterwards |
|---|---|---|
| PostgreSQL, partitions on one server | `CREATE TABLE orders (...) PARTITION BY HASH (shop_id);` | An `UPDATE` of the key moves the row [[3]](#r3). A unique ID must contain the key [[4]](#r4) |
| Citus (PostgreSQL on many servers) | `SELECT create_distributed_table('orders', 'shop_id');` | `alter_distributed_table` divides the table anew by another column [[18]](#r18). Tables that are joined get the same column, and lie together [[1]](#r1) |
| Vitess (MySQL on many servers) | in the VSchema: `"column_vindexes": [{"column": "shop_id", "name": "xxhash"}]` [[5]](#r5) | The column can't be updated: "Vitess does not support" the move [[6]](#r6) |
| MongoDB | `sh.shardCollection("orchard.orders", {shop_id: 1, order_id: 1})` | One command adds columns at the end of the key (`refineCollectionShardKey`), and since version 5.0 another one changes it altogether (`reshardCollection`) [[2]](#r2) |
| DynamoDB | the partition key of `CreateTable` | One partition gives at most 3,000 read units and 1,000 write units a second, so one heavy value can reach a limit long before the table does [[7]](#r7) |

A read unit is one read a second of a small row. For MongoDB's change a complete new copy is built beside the old one, and the manual wants twice its size as free room: (data + indexes) × 2 / number of shards. The application has to stand two seconds without writes. [[8]](#r8) Orchard's 2 TB contain the indexes, so that's 2 × 2 TB / 16 = 0.25 TB free on each shard, twice what a shard holds.

Which shards are really asked? How much does a shard work that finds nothing? And what happens inside when a row gets another key?

# Level 3: Under the hood
Ten milliseconds of queries, the plan of a real database, a row that moves, 64 bits, and three companies.

| Object | Value | Origin |
|---|---|---|
| Hash of this page | first 8 bytes of SHA-256, modulo 1,024 = slot; slot modulo 16 = shard | set |
| Database for plans and moves | PostgreSQL 17, one server, 16 partitions, 200,000 orders of 5,000 shops | |
| Database for the timing | SQLite, 16 files with 100,000 orders each | |
| Machine of the measurements | Apple M1 Max, macOS 27.3 | |

A **partition** is a piece of a table inside one PostgreSQL server. It isn't a shard, but the rules are the same: a key, a hash, and a planner that leaves out the pieces it doesn't need. So everything about the key can be seen on a laptop.

The **slots** are a step between key and shard. The 1,024 slots are fixed for ever, and a short table says which server holds which slot. To move data, one changes the table and not the hash: [Hash Partitioning](../../sharding-strategies/hash-partitioning/README.md), [Rebalancing & Resharding](../rebalancing-resharding/README.md).

<a id="fo-11"></a>
## `FO-11` Ten Milliseconds of Queries
<!-- Fan-Out | What a query touches | Which shards light up, for six queries and four keys at once -->
Wendell made sixteen clerks look for one umbrella. Here are 200 queries that arrive within 10 ms, kind by kind, with four offices side by side, one for each rule. Each cell is a shard, and its number says for how many of these queries it has to work. Shops, orders and buyers were drawn at random and sent through the hash of step 2.

![Slow motion in seven steps. For each of six kinds of queries the shards that work light up under each key. The sums at the end: order_id 1,536, buyer_id 2,811, shop_id 875, created_at 2,286](./figures/tenms.svg)
*Figure 12: Watch the third row. For two steps each query is in one cell only, so the numbers are small. Then the buyers come, and every cell shows all 25 of them. Computed by tenms.py.*

The same as a table. Each cell is the sum up to this line:

```text
$ python3 tenms.py
                           in 10 ms    order_id    buyer_id     shop_id  created_at
open one order                   90          90       1,440          90       1,440
newest orders of a shop          60       1,050       2,400         150       1,560
my orders, for a buyer           25       1,450       2,425         550       1,960
status, link in a mail           20       1,470       2,745         870       2,280
today's sales of a shop           4       1,534       2,809         874       2,284
place an order                    1       1,536       2,811         875       2,286
shop_id, open one order, shard 0 to 15: 3 3 2 4 8 9 8 7 6 7 5 6 8 6 5 3
```

Read the column `shop_id`: 90, then 60 more, and then 25 buyers' pages add 400 at once. After 150 of 200 queries this key has made 150 shard queries, and the remaining 50 queries make 725. That's the reason why it pays to give exactly those two a way of their own.

The line "place an order" adds one shard query for `shop_id` and two for the others. That's the pair of gloves: the order and the stock. The line below the table shows the 90 opened orders under `shop_id`, shard by shard. They add up to 90, and they aren't even: shops of different size, and a hash that knows nothing about it.

<a id="fo-12"></a>
## `FO-12` Partition Pruning in PostgreSQL
<!-- Fan-Out |  | How a real plan shows whether the query knew the key -->
A router's decision can be read. In PostgreSQL the command `EXPLAIN` prints the plan of a query. If the planner leaves out partitions because of the key, that's called **pruning**.

```text
$ python3 pg_key.py plans
-- the question knows the shop
Index Scan using orders_02_pkey on orders_02 orders
  Index Cond: ((shop_id = 77) AND (order_id = 5076))
-- the question knows only the buyer
Append
  ->  Bitmap Heap Scan on orders_00 orders_1
        Recheck Cond: (buyer_id = 4711)
        ->  Bitmap Index Scan on orders_00_buyer_id_idx
              Index Cond: (buyer_id = 4711)
  ->  Bitmap Heap Scan on orders_01 orders_2
        Recheck Cond: (buyer_id = 4711)
  ... 16 partitions in all
-- one order number may exist only once
ERROR:  unique constraint on partitioned table must include all partitioning columns
DETAIL:  UNIQUE constraint on table "orders" lacks column "shop_id" which is part of the partition key.
```

- **The first plan** names one table, `orders_02`. The planner computed the hash of 77 and never looks at the other fifteen.
- **The second plan** is an `Append` with one part for each partition. Each has its own index on `buyer_id`, so each part is quick. There are sixteen of them all the same.
- **The error** shows what a key takes away. A partition can only check its own rows for duplicates, so PostgreSQL wants the key in every unique rule [[4]](#r4). Some sharded systems do offer a unique rule without the key, such as Vitess with a unique lookup table [[6]](#r6). They pay for it with one more write on another shard. The cheap way is to make order numbers unique by the way they're made, as in step 5.

On real shards the plan has the same two forms. Citus prints `Task Count: 32` for a query over 32 shards [[9]](#r9). **Look for that number in the plans of your ten most frequent queries**, before the first real row is stored. If it says 1, the key is right for this query.

A trap: the planner knows the key only if the condition compares it directly. `WHERE shop_id = 77` is pruned. `WHERE shop_id + 0 = 77` means the same and asks all sixteen, because the planner doesn't solve equations. The third thing it can't do is look into a number. Here is a table whose key is the slot itself:

```text
$ python3 pg_key.py slot
-- the number alone
16 partitions are searched
-- the program adds the slot, 5120572 % 1024 = 572
Index Scan using by_slot_12_pkey on by_slot_12 by_slot
  Index Cond: ((slot = 572) AND (order_id = 5120572))
```

The slot is in the order number, and PostgreSQL still asks everybody until the program writes it into the query.

<a id="fo-13"></a>
## `FO-13` Cost of an Empty Shard Query
<!-- Fan-Out |  | A shard that finds nothing works nearly as much as one that finds the row -->
Fifteen clerks who come back with empty hands have walked as far as the one who found the umbrella. Is that so for a database too? One would expect that a miss is much cheaper, because no row has to be read.

```text
$ python3 bench.py
                              rows found  median us   p99 us
one order, right shard               1.0       11.1     18.5
one order, wrong shard               0.0        9.8     16.5
one order, all 16                    1.0      151.0    280.0
list of a shop, right shard         20.0       61.9    100.7
orders of a buyer, all 16           10.0      185.5    338.6
control: right, one long read        1.0        4.5      8.9
control: wrong, one long read        0.0        3.5      7.4
```

- **A miss costs nearly as much as a hit**, if the hit is one row: 9.8 against 11.1 µs in the middle. (µs is a millionth of a second. The median is the value in the middle, and 99 of 100 are faster than the p99.)
- **Where the time goes**, the control says. In the last two lines all queries run inside one long read, so SQLite doesn't have to begin and end a read each time, with the locks on its file. Then hit and miss take 4.5 and 3.5 µs. More than half of the price of a small query is paid for being asked at all, and the row itself is the smallest part.
- **All sixteen, one after the other**, take 151.0 µs. On sixteen real servers they'd run at the same time, so the user waits less, but the work is the same.

There's no network in this measurement and only one user, so the microseconds say nothing about a real cluster. The proportion is the message.

A list of 20 rows is another matter: 61.9 µs, several times as much as a miss. So weigh each kind of query by its measured time if your answers differ much in length. At Orchard that doesn't change the winner. It widens the gap: under `order_id` each of the sixteen shards has to fetch up to 20 rows for the same list, and the router throws most of them away.

**The slowest one decides.** The router has to wait for all sixteen. If each shard is slow for 1 query in 100, then 1 − 0.99^16 = 14.9 % of the scattered queries meet at least one slow shard, if slowness strikes the shards independently. What helps against that is in [Scatter-Gather Queries](../scatter-gather-queries/README.md).

<a id="sk-14"></a>
## `SK-14` The Largest Customer Grows
<!-- Skew | The fault that takes a year | How a good key turns bad without a change in the program -->
When Hester made her rule, the airport was small. Nothing in the office changed, and one day its room was full.

At Orchard shop 1 had 0.5 % of all orders when the key was chosen. The fullest shard was at 134 GB, 7.5 % above the mean, and nobody noticed. Today it has 4 %.

```text
$ python3 growth.py
largest shop   its orders   fullest, 1 part   4 parts   16 parts   100 shards, 1 part
      0.5%          5 M      134 GB        127 GB        125 GB          30 GB = 1.5 x the mean
      1.0%         10 M      144 GB        129 GB        125 GB          40 GB = 2.0 x the mean
      2.0%         20 M      162 GB        132 GB        125 GB          60 GB = 3.0 x the mean
      4.0%         40 M      200 GB        140 GB        125 GB          99 GB = 5.0 x the mean
      8.0%         80 M      275 GB        155 GB        125 GB         178 GB = 8.9 x the mean
     16.0%        160 M      425 GB        185 GB        125 GB         337 GB = 16.8 x the mean
```

![Two lines over the share of the largest shop. With one part the fullest shard grows from 125 GB to 425 GB at 16 %, passing 200 GB at 4 %. With four parts it reaches only 185 GB](./figures/growth.svg)
*Figure 13: A hash spreads values, not rows. One value is one point, and it takes all of its rows along. The other shops are taken as even. Computed by growth.py.*

In units of a mean shard the formula becomes short: **fullest / mean = 1 + s × (N − 1)**, with s for the share of the largest value and N for the number of shards. By hand: 1 + 0.04 × 15 = 1.6.

The last column is the trap. With 100 shards the fullest one is smaller in GB, 99 instead of 200. But it's now 5 times the mean instead of 1.6 times. Shop 1 alone is 80 GB, and no number of shards makes it smaller. **More servers don't divide a value. Only a longer key does.**

**What to watch**: the share of the ten largest values, in rows and in queries, once a day. An alarm on the fullest disk comes late, because at that point the repair itself needs room and time, as Foursquare found out below. A useful line is s = 0.2 / (N − 1): then the largest value alone lifts its shard by at most 20 %. For 16 shards that's 1.3 %.

A shop can also be small in rows and large in queries, on the day of its great sale. That's a hot shard, and splitting the rows helps only if the queries are for many different rows: [Hot Partitions](../hot-partitions/README.md). A customer who is too large for everybody else may get a shard alone: [Tenant Isolation](../../../system-design/multi-tenancy/tenant-isolation/README.md).

<a id="mv-15"></a>
## `MV-15` Rows That Change Their Key
<!-- Moves | When the key isn't fixed | An update that is really a delete and an insert -->
The black case turned out to be a trumpet, and had to go to another room. In PostgreSQL one can watch that. The program changes order 5076 twice, once its status and once its shop, and then reads the database's own log of changes.

```text
$ python3 pg_key.py move
-- UPDATE orders SET status = 'sent' WHERE order_id = 5076
orders_02 | (83,10) | 5076 | 77 | sent
   log: Heap        UPDATE
   log: Btree       INSERT_LEAF
   log: Btree       INSERT_LEAF
   log: Transaction COMMIT
-- UPDATE orders SET shop_id = 78 WHERE order_id = 5076
orders_13 | (82,47) | 5076 | 78 | sent
   log: Heap        DELETE
   log: Heap        INSERT
   log: Btree       INSERT_LEAF
   log: Btree       INSERT_LEAF
   log: Transaction COMMIT
```

- **The status** changes inside partition 2. One record, `UPDATE`. (The two index entries come only because the page of 8 KB was full and the new version of the row landed on another one.)
- **The shop** changes from 77 to 78, and the row now lies in partition 13. The log has no update. It has a `DELETE` in one partition and an `INSERT` in the other, plus the index entries of the new place. The manual says the same: "Behind the scenes, the row movement is actually a DELETE and INSERT operation." [[3]](#r3)

What if somebody else wants to change the same row at this moment?

```mermaid
sequenceDiagram
  autonumber
  participant A as Session A
  participant D as PostgreSQL
  participant B as Session B
  A->>D: UPDATE ... shop_id = 78
  Note over D: deleted in no. 2,<br/>inserted in no. 13,<br/>not yet valid
  B->>D: UPDATE ... status = 'sent'
  Note over D: B found the row in<br/>partition 2 and waits
  A->>D: COMMIT
  D-->>B: ERROR 40001
```
*Figure 14: PostgreSQL's default level, Read Committed. Without a move B would simply continue with the new version of the row. Here its row is gone.*

```text
$ python3 pg_key.py race
-- session A moves the order to shop 78. Session B waits, then gets:
ERROR:  40001: tuple to be locked was already moved to another partition due to concurrent update
```

The old version of a row normally points to its successor. After a move PostgreSQL writes a special mark there that says "moved to another partition" [[10]](#r10), without saying where. So B can't follow, and its program has to try the whole transaction again. A program that never saw this error in ten years can see it on the first day after somebody chose a key that changes. (At the stricter levels, from Repeatable Read on, B gets an error 40001 for every such collision, moved or not.)

That was one server, with one log and one transaction. Between two real shards the delete and the insert happen on two computers. MongoDB does it, and warns that doing it regularly costs performance [[2]](#r2). Vitess refuses [[6]](#r6). **So take a column that's written once.** A buyer who merges two accounts, an order that's handed to another shop: if such things exist, count them before you choose.

<a id="mv-16"></a>
## `MV-16` Shard Bits in a 64-Bit ID
<!-- Moves |  | How a number finds its shard without asking anybody -->
The tag 07-4711 has the room in front. In a computer the number is a row of 64 bits, and some of them are kept for the shard. Instagram described its layout in 2012: 41 bits of time, 13 bits for one of several thousand logical shards, which are our slots, and 10 bits for a counter. [[11]](#r11)

![Two rows of 64 bits. The first: 41 bits time, 13 bits logical shard with 1341, 10 bits sequence with 905. The second: 54 bits number of the order with 5000, 10 bits slot with 572](./figures/bits.svg)
*Figure 15: Above Instagram's layout with the values of its own example, below the one that we build in step 5.*

```text
$ python3 id_bits.py
id      11637205501278089
hex     002957fa0c14f789
binary  00000000001010010101011111111010000011000 0010100111101 1110001001
back    (1387263000, 1341, 905)
ms from January 1 to September 9, 2011, 17:00: 21,747,600,000
1,387,263,000 ms after January 1 is 2011-01-17 01:21:03
41 bits last 69.7 years, a signed 64-bit number turns negative after 34.8
```

Step by step, as in the post: user 31341 belongs to logical shard 31341 % 2000 = 1341. The time is shifted left by 23 bits, the shard by 10, and the counter 5001 % 1024 = 905 fills the end. Reading goes backwards: shift right by 10, keep 13 bits, and there's 1341.

Two remarks for whoever copies this:

- **The time in the post's example doesn't fit its date.** 1,387,263,000 ms after January 1, 2011 is January 17, not September 9. The mechanism is right, the number in the example isn't.
- **41 bits of milliseconds last 69.7 years**, not the 41 that the post names. And in a signed 64-bit number the first bit is the sign, so the IDs turn negative after 34.8 years. Choose the epoch, the day on which the count starts, close to today.

Put the **slot** into the ID and never the server. The slot stays the same when data moves to new servers. And what's in the number can be read by everybody: ours tells which orders lie together, and Instagram's when something was made. A number in a link is no permission either. Whoever opens it must still be allowed to see that order.

<a id="mv-17"></a>
## `MV-17` Changing the Key Later
<!-- Moves |  | What it takes, and whether to divide at all -->
Could the office be sorted anew, after all? Yes: rent a second building with the new rule, take every new thing to both, carry the old ones over at night, compare, and one morning open the other door. That's how a shard key is changed, and each of these steps is a project: [Rebalancing & Resharding](../rebalancing-resharding/README.md) has the order of the steps. Figma needed nine months for its first sharded table. [[12]](#r12)

Three decisions keep the door open:

- **Store the likely second key in each table from the first day**, even if nothing uses it. In Notion's old database the workspace ID wasn't filled in yet, and the database was too busy to do it there. So it was added row by row, on the way to the shards. [[13]](#r13)
- **Let all queries go through one function** that takes the key. A query that can't name one is found when the program is written, and not at night.
- **Many slots, few servers.** Then a larger building needs no new rule.

And before all that: does it have to be divided? Orchard's 2 TB can lie on one large server, and copies of it can answer questions. After sharding, joins and transactions are cheap only inside one shard, and unique numbers need a plan. [Vertical vs Horizontal Scaling](../../../system-design/scaling-techniques/vertical-vs-horizontal-scaling/README.md) shows when it's time. But choose the key today, on paper, because it decides which columns your tables need.

<a id="rc-18"></a>
## `RC-18` Foursquare Outage, 2010
<!-- Real Cases | Three companies and their key | A shard that outgrew its memory while the other one had room -->
**What people saw.** On October 4, 2010, people who wanted to tell their friends where they were couldn't. Foursquare was down for "about 11 hours" [[14]](#r14), and on the next day it went down again. [[15]](#r15)

**What happened inside.** The numbers come from 10gen, the maker of MongoDB. Two months earlier Foursquare had divided its check-ins between two servers with 66 GB of memory each. All data had to fit into memory to be fast. The key was the user ID, cut into 200 even chunks, the first half on one server and the second on the other. Each began with about 33 GB. [[15]](#r15)

![Bars. Both shards begin at 33 GB. After about two months shard0 has 67 GB, above the memory of 66 GB, and the other one 50 GB](./figures/foursquare.svg)
*Figure 16: Together 117 GB in 132 GB of memory. It would have fitted. Values from 10gen's report [[15]](#r15), which gives only the beginning and the end.*

The chunks had been even in rows on the first day. They weren't even in growth: one half gained 34 GB, the other 17. When shard0 passed 66 GB, some of its queries had to go to disk, a queue formed, and the site went down.

**Why a third server didn't help at once.** They added one and moved 5 % of shard0's data to it. That should have made 67 × 0.95 = 63.7 GB. But the memory in use didn't shrink. A check-in was about 300 bytes, and memory is managed in pages of 4 KB. So a page holds 13 of them, from 13 different moments and mostly different users. If each is taken away with a chance of 5 %, then 0.95^13 = 51 % of the pages lose nothing, the others mostly one or two, and all 13 go with a chance of 0.05^13, which is never. (That calculation is ours.) So the pages got holes, and hardly one became free. On the second day they compacted the data with the system switched off. That took about 4 hours. Only then did shard0 need 5 % less memory, and the site could come back. [[15]](#r15)

**What was changed.** More shards, and the files compacted on the copies, which brought each shard down to about 20 GB. 10gen's own lesson is about time: with a warning 12 hours earlier, a third shard could have been added without an outage. [[15]](#r15)

**The rule**: a key is judged by how its values grow, and the alarm belongs at a level at which moving data still helps. In the office: Idris's shelves are full, somebody takes away every twentieth thing, and not one shelf becomes free.

<a id="rc-19"></a>
## `RC-19` Slack, 2016 to 2020
<!-- Real Cases |  | From the workspace as the only key to a key for each kind of data -->
**What people saw.** When one shard failed, every company on it was without Slack: no login, no messages. And the shards of the largest companies kept reaching the limits of their machine. [[16]](#r16)

**What happened inside.** The key was the workspace, which is a company that uses Slack. Everything about a company lay on one shard: messages, channels, direct messages. That was easy to build on and easy to debug. Then the customers grew. The shards of the largest ones reached the largest machine that could be had, while most of the others were hardly used. And new products connected several companies in one channel, for which "the shard of the company" has no answer. [[16]](#r16)

![Two sketches of eight shards. By workspace one shard is full with the messages of one company. By channel each of the eight holds a part of them](./figures/slack.svg)
*Figure 17: What the channel as the key does to the largest customer. A sketch, the amounts are invented.*

**The decision behind it.** One key for all tables, and that key was a customer. That's our `shop_id`, with shop 1 grown until it filled the building.

**What was changed.** From 2017 Slack moved to Vitess, where each group of tables can have its own key. For the messages the team wanted the channel, so that one large company is spread over many shards. The post names this as the aim and doesn't list the keys that each table got in the end, only that dividing by team alone is over. In December 2020, 99 % of the query load ran there, with 2.3 million queries a second at the peak. In March 2020, when offices closed, queries had grown by 50 % in one week, and a busy group could be split further. Without the move, Slack writes, that growth couldn't have been carried for its largest customers. [[16]](#r16)

**The rule**: the best key for one table isn't the best for all, and a customer is a good key until one of them is larger than a shard. In the office: the airport line didn't get a larger room. It got more rooms.

<a id="rc-20"></a>
## `RC-20` Notion, 2021 to 2023
<!-- Real Cases |  | A customer as the key, 480 slots, and the regret about an ID -->
**What people saw.** Five minutes of announced maintenance in 2021. [[13]](#r13) In the second round, in 2023, nothing. [[17]](#r17)

**What happened inside.** Notion's text lives in blocks, and all of them lay in one PostgreSQL database that was near its limit. The team took the workspace ID as the key, because "users typically query data within a single workspace at a time". Every table that hangs on a block got the same key, so that a block and its comments can be deleted in one transaction. The ID is a random number, so no hash of a counter was needed. There were 480 logical shards on 32 databases, 15 on each. [[13]](#r13)

480 was chosen for its many divisors: 480 / 32 = 15. A power of two would have forced them to double the servers with each step. Toward the end of 2022 some databases ran above 90 % of their processors at peak times, and in 2023 the same 480 pieces were spread over 96 machines, 5 on each. The key stayed, and no row got another slot. [[13]](#r13)[[17]](#r17)

**What they'd do differently.** Three things from their own list: start earlier, because the old database was so busy that even filling in the key was too much for it. Spend another week to avoid the five minutes. And build **one** combined ID out of row and workspace, because now the workspace ID has to be passed along through the whole program. [[13]](#r13)

**The rule**: key, slots and the form of the ID are one decision. In the office: write the room on the tag before the first thing comes in.

Others chose in the same way. Figma took a handful of keys (user, file, organization) and hashes them, because many of its IDs begin with a time stamp and would have filled a single shard [[12]](#r12). That's test 3 from Level 2.

# Build your own
Five small programs for Python 3.9 or later, with nothing to install. The first is a pencil calculation, the third asks sixteen real databases.

<a id="by-21"></a>
## `BY-21` A Scorer for Shard Keys
<!-- Build Your Own | Five steps | From a table of questions to a key that needs one shard for nearly everything -->
**Step 1: the sum.** Save each block under the name in its first line, all in one folder. This is Hester's list of questions. For your own system you change the two tables at the top.

```python
# step1.py, step 1: the questions, how often each comes, and one sum per key. Run: python3 step1.py
SHARDS = 16
QUESTIONS = {                          # times a second, and the columns that the question knows
    "open one order":          (9000, {"order_id", "shop_id"}),
    "newest orders of a shop": (6000, {"shop_id", "created_at"}),
    "my orders, for a buyer":  (2500, {"buyer_id"}),
    "status, link in a mail":  (2000, {"order_id"}),
    "today's sales of a shop": (400,  {"shop_id", "created_at"}),
    "place an order":          (100,  {"order_id", "shop_id", "buyer_id", "created_at"}),
}
KEYS = ["order_id", "buyer_id", "shop_id", "created_at"]


def shards_asked(question, key):
    """How many shards have to work for one question, at most."""
    if question == "place an order":                   # writes the order, and the stock of the shop
        return 1 if key == "shop_id" else 2
    if question == "newest orders of a shop" and key == "created_at":
        return 2                                       # this month, and for a small shop the month before
    return 1 if key in QUESTIONS[question][1] else SHARDS


def total(key, questions=QUESTIONS):
    return sum(rate * shards_asked(q, key) for q, (rate, _) in questions.items())


if __name__ == "__main__":
    print(f"{'shards asked per question':26}{'a second':>9}" + "".join(f"{k:>12}" for k in KEYS))
    for q, (rate, _) in QUESTIONS.items():
        print(f"{q:26}{rate:9,}" + "".join(f"{shards_asked(q, k):12}" for k in KEYS))
    print(f"{'shard queries a second':26}{sum(r for r, _ in QUESTIONS.values()):9,}"
          + "".join(f"{total(k):12,}" for k in KEYS))
    assert total("shop_id") == 9000 + 6000 + 2500 * 16 + 2000 * 16 + 400 + 100 == 87500      # by hand
    assert total("buyer_id") == (9000 + 6000 + 2000 + 400) * 16 + 2500 + 100 * 2 == 281100
```

Its output stands in [Level 2](#ks-05).

**Step 2: the fullest shard.** New are the hash, the sizes of 500,000 shops, and the load of the busiest shard.

```python
# step2.py, step 2: how full is the fullest shard? 500,000 shops, the largest has 4 % of all orders. Run: python3 step2.py
import hashlib
from step1 import KEYS, QUESTIONS, SHARDS, shards_asked

SHOPS, STEEPNESS, SLOTS, TERABYTES = 500_000, 0.9133, 1024, 2


def slot(value):
    """A hash: the same value always gets the same one of 1,024 slots."""
    return int.from_bytes(hashlib.sha256(str(value).encode()).digest()[:8], "big") % SLOTS


def shop_shares():
    """Shop 1 is the largest, shop n has 1 / n^0.9133 of its orders. All shares together are 1."""
    size = [n ** -STEEPNESS for n in range(1, SHOPS + 1)]
    whole = sum(size)
    return [s / whole for s in size]


def fill(shares, place=lambda shop: [slot(f"shop:{shop}")]):
    """The share of all orders on each shard. place() names the slots over which a shop is spread."""
    shards = [0.0] * SHARDS
    for shop, share in enumerate(shares, 1):
        slots = place(shop)
        for s in slots:
            shards[s % SHARDS] += share / len(slots)
    return shards


def busiest(key, rows):
    """Queries a second on the busiest shard. A question that asks one shard asks the one with its rows."""
    load = [0.0] * SHARDS
    for q, (rate, known) in QUESTIONS.items():
        n = shards_asked(q, key)
        for i in range(SHARDS):
            if key == "created_at" and n < SHARDS:     # new orders, new lists, today's sales: the newest shard
                load[i] += rate if i == SHARDS - 1 else rate * (n - 1) * (i == SHARDS - 2)
            else:
                load[i] += rate if n == SHARDS else rate * n * rows[i]
    return max(load), sum(load) / SHARDS


if __name__ == "__main__":
    shares = shop_shares()
    assert abs(shares[0] - 0.04) < 0.0001
    by_shop, even = fill(shares), [1 / SHARDS] * SHARDS
    print("key          fullest shard        busiest shard, queries/s   mean of all")
    for key in KEYS:
        rows = by_shop if key == "shop_id" else even
        top, mean = busiest(key, rows)
        print(f"{key:11}{max(rows):7.1%} = {max(rows) * TERABYTES * 1000:3.0f} GB{top:23,.0f}{mean:19,.0f}")
    home = slot("shop:1") % SHARDS
    print(f"shop 1 lives on shard {home}, which holds {by_shop[home]:.1%}. "
          f"Shops 1 to 5: " + ", ".join(f"{s:.1%}" for s in shares[:5]))
```

**Step 3: sixteen databases.** So far we've believed our own table. Now 40,000 orders lie in 16 SQLite databases in memory, and 2,000 queries in Orchard's mix are really asked, once for each key. The program checks that all keys give the same answers.

```python
# step3.py, step 3: 16 real databases, and a tenth of a second of Orchard's questions against each key. Run: python3 step3.py
import random
import sqlite3
from step1 import KEYS, QUESTIONS, SHARDS, total
from step2 import shop_shares, slot

ORDERS, BUYERS, DAYS = 40_000, 4_000, 496


def make_orders():
    dice = random.Random(8)
    shops = dice.choices(range(1, 500_001), weights=shop_shares(), k=ORDERS)
    return [(n, shop, dice.randrange(BUYERS), n * DAYS // ORDERS) for n, shop in enumerate(shops)]


def make_questions(orders):
    """2,000 questions in Orchard's mix, each about a real order. Lists are asked by the 20 largest shops."""
    dice = random.Random(63)
    large = [o for o in orders if o[1] <= 20]
    return [(q, dice.choice(large if "shop" in q else orders))
            for q, (rate, _) in QUESTIONS.items() for _ in range(rate // 10)]


class OneKey:
    """Every row goes where its key says. A question without the key goes to all shards."""
    def __init__(self, key):
        self.key = key

    def home(self, n, shop, buyer, day):
        if self.key == "created_at":
            return day * SHARDS // DAYS                               # 31 days on each shard
        return slot({"order_id": f"order:{n}", "buyer_id": f"buyer:{buyer}", "shop_id": f"shop:{shop}"}[self.key]) % SHARDS

    def stock(self, shop, n):
        return slot(f"shop:{shop}") % SHARDS                          # the stock lies with its shop

    def route(self, question, order):
        if question == "today's sales of a shop":
            order = order[:3] + (DAYS - 1,)
        if question == "newest orders of a shop" and self.key == "created_at":
            return list(range(SHARDS - 1, -1, -1))                    # from today backwards, until there are enough
        return [self.home(*order)] if self.key in QUESTIONS[question][1] else list(range(SHARDS))


SQL = {"open one order": ("n = ?", 0), "status, link in a mail": ("n = ?", 0), "my orders, for a buyer": ("buyer = ?", 2),
       "newest orders of a shop": ("shop = ?", 1), "today's sales of a shop": (f"day = {DAYS - 1} AND shop = ?", 1)}


def replay(layout, orders, questions):
    """Fills 16 databases, asks everything, and returns the shard queries a second and all answers."""
    shards = [sqlite3.connect(":memory:") for _ in range(SHARDS)]
    for db in shards:
        db.execute("CREATE TABLE orders (n INTEGER PRIMARY KEY, shop INT, buyer INT, day INT)")
        db.execute("CREATE TABLE stock (shop INT, sold INT)")
        db.execute("CREATE INDEX by_shop ON orders (shop, n)")
        db.execute("CREATE INDEX by_buyer ON orders (buyer, n)")
    for order in orders:
        shards[layout.home(*order)].execute("INSERT INTO orders VALUES (?, ?, ?, ?)", order)
    asked, answers, new = [0] * SHARDS, [], ORDERS
    for question, order in questions:
        if question == "place an order":
            row, new = (new, order[1], order[2], DAYS - 1), new + 1
            places = {layout.home(*row), layout.stock(order[1], row[0])}
            shards[layout.home(*row)].execute("INSERT INTO orders VALUES (?, ?, ?, ?)", row)
            shards[layout.stock(order[1], row[0])].execute("INSERT INTO stock VALUES (?, 1)", (order[1],))
            for s in places:
                asked[s] += 1
            continue
        where, column = SQL[question]
        enough = 3 if question == "newest orders of a shop" else 10 ** 9
        rows = []
        for s in layout.route(question, order):
            asked[s] += 1
            rows += shards[s].execute(f"SELECT n FROM orders WHERE {where} ORDER BY n DESC LIMIT {enough}", (order[column],))
            if getattr(layout, "key", "") == "created_at" and len(rows) >= enough:
                break
        answers.append(sorted(rows, reverse=True)[:enough])
    return [a * 10 for a in asked], answers


if __name__ == "__main__":
    orders = make_orders()
    questions = make_questions(orders)
    first = None
    print(f"{len(orders):,} orders, {len(questions):,} questions = 0.1 s of Orchard")
    print("key           measured   step 1 says   busiest shard")
    for key in KEYS:
        asked, answers = replay(OneKey(key), orders, questions)
        first = first or answers
        assert answers == first, "every key has to give the same answers"
        assert sum(asked) <= total(key)
        print(f"{key:12}{sum(asked):10,}{total(key):14,}{max(asked):16,}")
```

```text
$ python3 step3.py
40,000 orders, 2,000 questions = 0.1 s of Orchard
key           measured   step 1 says   busiest shard
order_id       153,600       153,600           9,790
buyer_id       281,100       281,100          17,620
shop_id         87,500        87,500           7,180
created_at     222,710       228,600          20,000
```

Three keys are counted exactly as step 1 said. (With `order_id` and `buyer_id` an order could by chance lie on the same shard as its stock and save one shard query. None of the ten new orders did.) `created_at` needs a little less, because most lists were full after one month. The busiest shard under `shop_id` works more than step 2 said, because in this small model only the 20 largest shops ask for lists.

**Step 4: shop 1 in four parts.** Its output is in [Compound Shard Keys](#rk-08).

```python
# step4.py, step 4: the largest shop gets several slots, by the number of the order. Run: python3 step4.py
from step1 import SHARDS
from step2 import SLOTS, fill, shop_shares, slot

LARGE = {1: 4}                         # shop: number of parts. All others have one


def slots_of(shop, large=LARGE):
    """Neighboring slots lie on different shards, so the parts never meet."""
    return [(slot(f"shop:{shop}") + part) % SLOTS for part in range(large.get(shop, 1))]


def slot_of_order(shop, n, large=LARGE):
    slots = slots_of(shop, large)
    return slots[n % len(slots)]


if __name__ == "__main__":
    shares = shop_shares()
    print("parts of shop 1   fullest shard   its list asks   lists of all shops, shard queries/s")
    for parts in (1, 2, 4, 8, 16):
        rows = fill(shares, lambda shop: slots_of(shop, {1: parts}))
        lists = 6000 * (1 - shares[0]) + 6000 * shares[0] * parts
        print(f"{parts:8}{max(rows):18.1%} = {max(rows) * 2000:3.0f} GB{parts:10}{lists:20,.0f}")
    whole = fill(shares, lambda shop: slots_of(shop, {1: 1}))
    others = [r - (shares[0] if i == slot('shop:1') % SHARDS else 0) for i, r in enumerate(whole)]
    assert max(others) < max(whole)
    print(f"without shop 1 the fullest shard would hold {max(others):.1%}")
```

The parts take neighboring slots. If each part got a hash of its own, two of the four would often meet on one shard: with a chance of 1 − (15 × 14 × 13) / 16³ = 33 %.

**Step 5: the slot in the ID, and the buyers' copy.**

```python
# step5.py, step 5: the slot travels inside the order number, and buyers get a copy of their own. Run: python3 step5.py
from step1 import QUESTIONS, SHARDS, total
from step2 import SLOTS, slot
from step3 import OneKey, make_orders, make_questions, replay
from step4 import slot_of_order, slots_of


def make_id(shop, n):
    return n * SLOTS + slot_of_order(shop, n)          # the last 10 bits are the slot


def shard_of_id(order_id):
    return order_id % SLOTS % SHARDS                   # no shop needed


class Orchard(OneKey):
    def __init__(self):
        self.key = "shop_id"

    def home(self, n, shop, buyer, day):
        return shard_of_id(make_id(shop, n))

    def stock(self, shop, n):                          # a large shop's stock is split by product, here product n // 4
        return slot_of_order(shop, n // 4) % SHARDS

    def route(self, question, order):
        if question in ("open one order", "status, link in a mail"):
            return [shard_of_id(make_id(order[1], order[0]))]
        return [s % SHARDS for s in slots_of(order[1])]


def replay_with_copy(orders, questions):
    """The buyers' copy is a second set of 16 shards by buyer_id. It costs one more write per order."""
    ours = [q for q in questions if q[0] != "my orders, for a buyer"]
    buyers = [q for q in questions if q[0] == "my orders, for a buyer"]
    asked, answers = replay(Orchard(), orders, ours)
    copy, copy_answers = replay(OneKey("buyer_id"), orders, buyers)
    for q, order in ours:
        if q == "place an order":
            copy[slot(f"buyer:{order[2]}") % SHARDS] += 10
    at = len([q for q in questions[:[q[0] for q in questions].index("my orders, for a buyer")]])
    return [a + b for a, b in zip(asked, copy)], answers[:at] + copy_answers + answers[at:]


if __name__ == "__main__":
    orders = make_orders()
    questions = make_questions(orders)
    before, answers = replay(OneKey("shop_id"), orders, questions)
    after, same = replay_with_copy(orders, questions)
    assert answers == same
    assert all(shard_of_id(make_id(s, n)) == Orchard().home(n, s, b, d) for n, s, b, d in orders)
    print(f"shop_id alone            {sum(before):7,} shard queries/s, busiest shard {max(before):6,}")
    print(f"split, slot in ID, copy  {sum(after):7,} shard queries/s, busiest shard {max(after):6,}")
    # the toy's lists come from the 20 largest shops only. With the shares of all 500,000 shops:
    lists = (6000 + 400) * (1 - 0.04 + 0.04 * 4)
    place = 100 * (1 + 0.04 * 3 / 4) + 100                             # order and stock, then the copy
    print(f"the same for Orchard     {9000 + 2000 + 2500 + lists + place:7,.0f} shard queries/s")
    print(f"questions asked          {sum(r for r, _ in QUESTIONS.values()):7,}")
    print(f"order 5000 of shop 1 has the number {make_id(1, 5000)}: "
          f"{make_id(1, 5000)} % 1024 = {make_id(1, 5000) % SLOTS}, % 16 = shard {shard_of_id(make_id(1, 5000))}")
```

```text
$ python3 step5.py
shop_id alone             87,500 shard queries/s, busiest shard  7,180
split, slot in ID, copy   25,260 shard queries/s, busiest shard  3,100
the same for Orchard      20,871 shard queries/s
questions asked           20,000
order 5000 of shop 1 has the number 5120572: 5120572 % 1024 = 572, % 16 = shard 12
```

The questions are the same, and the answers too. The toy needs 25,260 and not 20,871, because its lists come from the 20 largest shops, and shop 1 is more than a fifth of those.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | The same data and the same shards, and another key wins -->
Hester's rule was right for the people who came. What if other people come? Suppose that Orchard publishes an app for buyers, and "my orders" becomes the most frequent page.

```python
# Break it: the same shards, but buyers ask more and more. Run: python3 break.py
from step1 import KEYS, QUESTIONS, total


def with_buyers(rate):
    return {**QUESTIONS, "my orders, for a buyer": (rate, {"buyer_id"})}


print("my orders/s " + "".join(f"{k:>12}" for k in KEYS) + "   best key")
for rate in (2500, 10000, 15000, 16000, 30000):
    sums = {k: total(k, with_buyers(rate)) for k in KEYS}
    print(f"{rate:11,} " + "".join(f"{sums[k]:12,}" for k in KEYS) + f"   {min(sums, key=sums.get)}")
tie = (total("buyer_id", with_buyers(0)) - total("shop_id", with_buyers(0))) / 15
assert abs(total("buyer_id", with_buyers(tie)) - total("shop_id", with_buyers(tie))) < 1e-6
print(f"shop_id and buyer_id are equal at {tie:,.0f} a second")
```

```text
$ python3 break.py
my orders/s     order_id    buyer_id     shop_id  created_at   best key
      2,500      153,600     281,100      87,500     228,600   shop_id
     10,000      273,600     288,600     207,500     348,600   shop_id
     15,000      353,600     293,600     287,500     428,600   shop_id
     16,000      369,600     294,600     303,500     444,600   buyer_id
     30,000      593,600     308,600     527,500     668,600   buyer_id
shop_id and buyer_id are equal at 15,407 a second
```

No row has changed and no shard has become slower. Only the mix did, and above 15,407 a second the other key is better. By hand: under `shop_id` a buyer's query costs 16, under `buyer_id` it costs 1, so each one closes the gap by 15. Without any buyers the gap is 278,600 − 47,500 = 231,100, and 231,100 / 15 = 15,407.

That isn't a reason to change the key. The buyers' copy catches this growth for one more write per order and per change. It's a reason to count the mix again when a new product starts.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | From a multiplication to a stranger's number -->
**1. A seventh query.** Shops want to see "all orders of this buyer in my shop", 3,000 a second. It knows `buyer_id` and `shop_id`. Which key wins now?

<details><summary>Answer</summary>

Two keys are known, so for them it costs 3,000, and 48,000 for the others. `shop_id` stays ahead.

```text
$ python3 ex1.py
order_id    153,600 + 48,000 =  201,600
buyer_id    281,100 +  3,000 =  284,100
shop_id      87,500 +  3,000 =   90,500
created_at  228,600 + 48,000 =  276,600
```

```python
# Exercise 1: a seventh question. Run: python3 ex1.py
from step1 import KEYS, QUESTIONS, SHARDS, total

rate, known = 3000, {"buyer_id", "shop_id"}
for key in KEYS:
    more = rate * (1 if key in known else SHARDS)
    print(f"{key:11}{total(key):8,} + {more:6,} = {total(key) + more:8,}")
```
</details>

**2. How large may the largest shop be**, if its shard is to be at most 20 % above the mean? Compute it for 16, 64 and 1,024 shards.

<details><summary>Answer</summary>

1 + s × (N − 1) = 1.2, so s = 0.2 / (N − 1).

```python
# Exercise 2: how large may the largest shop be? Run: python3 ex2.py
def times_the_mean(share, shards):
    return 1 + share * (shards - 1)


for shards in (16, 64, 1024):
    limit = 0.2 / (shards - 1)
    assert abs(times_the_mean(limit, shards) - 1.2) < 1e-9
    print(f"{shards:5} shards: at most {limit:.2%} of all orders = {limit * 1e9:12,.0f}, and 4 % makes {times_the_mean(0.04, shards):5.1f} x the mean")
```

```text
$ python3 ex2.py
   16 shards: at most 1.33% of all orders =   13,333,333, and 4 % makes   1.6 x the mean
   64 shards: at most 0.32% of all orders =    3,174,603, and 4 % makes   3.5 x the mean
 1024 shards: at most 0.02% of all orders =      195,503, and 4 % makes  41.9 x the mean
```

The more shards, the smaller a "large" customer. With 1,024 shards one with 200,000 of a billion orders is already too heavy for this line. In GB that's only 0.4, so with many small shards one looks at the size and not at the ratio.
</details>

**3. Split shop 1 without moving anything.** Its first 3,000 orders have the old slot in their numbers. From order 3,000 on there are four parts. Are all old links still right? Is the list complete? What stays as it was?

<details><summary>Answer</summary>

```python
# Exercise 3: shop 1 is split on the day of its order 3,000. Nothing is moved. Run: python3 ex3.py
from collections import Counter
from step2 import SLOTS
from step4 import slot_of_order, slots_of
from step5 import shard_of_id

shards = {s: set() for s in range(16)}
numbers = []
for n in range(6000):
    parts = 1 if n < 3000 else 4
    number = n * SLOTS + slot_of_order(1, n, {1: parts})       # the number is written once and never changes
    numbers.append(number)
    shards[number % SLOTS % 16].add(number)
print("orders per shard:", dict(Counter(shard_of_id(x) for x in numbers)))
assert all(x in shards[shard_of_id(x)] for x in numbers)       # every old link still finds its order
newest = sorted((x for s in slots_of(1) for x in shards[s % 16]), reverse=True)[:20]
assert newest == sorted(numbers, reverse=True)[:20]            # and the list over four shards is complete
print("all 6,000 links and the list are right")
```

```text
$ python3 ex3.py
orders per shard: {12: 3750, 13: 750, 14: 750, 15: 750}
all 6,000 links and the list are right
```

Links and list are right, because the number says where an order lies and nobody computes it anew. What stays is the full shard: the first 3,000 orders are still there. The split takes away three quarters of its further growth, but it doesn't empty anything. For that the old rows would have to move, and their numbers would have to change.
</details>

**4. A stranger edits the link.** `shard_of_id` takes any number. Write a reader for the text from the address that lets through only what can be an order number.

<details><summary>Answer</summary>

```python
# Exercise 4: the number in the link comes from a stranger. Run: python3 ex4.py
import re
from step5 import make_id, shard_of_id


def read_number(text):
    """The shard for a number from outside, or None. Only plain digits, and no more than 64 bits with a sign hold."""
    if not isinstance(text, str) or not re.fullmatch(r"[1-9][0-9]{0,18}", text) or int(text) >= 2 ** 63:
        return None
    return shard_of_id(int(text))


for text in (str(make_id(1, 5000)), "0", "-5", "5120572\n", "\u00b2", "5120572 OR 1=1", "", "9" * 19, "9" * 5000, None, "5120573"):
    shown = repr(text) if text is None or len(text) < 25 else f"{len(text)} digits"
    print(f"{shown:24}{read_number(text)}")
```

```text
$ python3 ex4.py
'5120572'               12
'0'                     None
'-5'                    None
'5120572\n'             None
'²'                     None
'5120572 OR 1=1'        None
''                      None
'9999999999999999999'   None
5000 digits             None
None                    None
'5120573'               13
```

The last one passes: it's a proper number, and no order has it, or somebody else's does. The reader protects the program, not the order. Whether this person may see it has to be asked of the row itself.
</details>

The other programs of this page print its tables: `tenms.py`, `growth.py`, `id_bits.py`, `bench.py`, and `pg_key.py` with `plans`, `slot`, `move` or `race`, which needs PostgreSQL 17.

# Reference
The page in short: wrong sentences, usual keys, words and sources.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| Sentence | Why it's wrong |
|---|---|
| "The best key spreads the rows evenly" | `order_id` spreads them perfectly and needs 153,600 shard queries. The uneven `shop_id` needs 87,500 |
| "The primary key is the natural shard key" | It's the natural name of a row. The question is whether the queries know it |
| "Hashing takes care of large customers" | A hash spreads values. All rows of one value go to one shard |
| "Then we'll add more shards" | It makes the fullest shard smaller only down to the size of the largest value: 80 GB for shop 1 |
| "A shard that finds nothing costs nothing" | In our measurement it costs nearly as much as one that finds one row |
| "By date, because we always look at the newest" | That's exactly why all writes and reads meet on one shard |
| "We can change the key later" | True, with a second copy of everything and months of work |
| "A random ID can't be found without a lookup" | It can, if some of its bits are the slot |

<a id="rf-25"></a>
## `RF-25` Choosing by Access Pattern
<!-- Reference |  | Six kinds of systems, the usual key, and its warning -->
| System | Usual key | Watch out for |
|---|---|---|
| Software for companies | the customer (workspace, shop) | the largest one |
| Chat | the channel or conversation | "all my conversations" needs a second way in |
| Social network | the user | the user whom millions follow |
| Marketplace with two sides | one side, and a copy for the other | the copy is a moment behind |
| Measurements over time | device, then time | never time alone |
| Files edited together | the file | "all files of this team" |

**Formulas.** Shard queries a second = sum of rate × shards asked. Fullest / mean = 1 + s × (N − 1). Chance of at least one slow shard = 1 − (1 − p)^N.

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Word | In the office | Meaning |
|---|---|---|
| **Cardinality** | how many lines there are | number of different values in a column |
| **Co-location** | both gloves in one room | rows of several tables with the same key on the same shard |
| **Compound key** | line, and for the airport the tag number | a key made of several columns |
| **Fan-out** | how many clerks look | number of shards that work for one query |
| **Pruning** | the doors that stay closed | the planner leaves out pieces that can't have the row |
| **Router** | Hester at the counter | the program that knows the rule and passes queries on |
| **Scatter** | all sixteen look | a query without the key goes to all shards |
| **Shard** | a room with its clerk | one of several databases that share the data |
| **Shard key** | what the rule looks at | the column that decides where a row lies |
| **Skew** | the airport line | one value has far more rows or queries than the others |
| **Slot, logical shard** | the number on the door | a fixed small piece of the data. Servers hold many of them |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Citus 13.0 documentation, "Choosing Distribution Column" [link](https://docs.citusdata.com/en/stable/sharding/data_modeling.html) | `read` |
| <a id="r2"></a>2 | MongoDB manual, "Choose a Shard Key" [link](https://www.mongodb.com/docs/manual/core/sharding-choose-a-shard-key/) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 documentation, "UPDATE" [link](https://www.postgresql.org/docs/17/sql-update.html) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 documentation, "Table Partitioning", limitations [link](https://www.postgresql.org/docs/17/ddl-partitioning.html) | `read` |
| <a id="r5"></a>5 | Vitess documentation, "VSchema" [link](https://vitess.io/docs/reference/features/vschema/) | `read` |
| <a id="r6"></a>6 | Vitess documentation, "Vindexes" [link](https://vitess.io/docs/reference/features/vindexes/) | `read` |
| <a id="r7"></a>7 | Amazon DynamoDB Developer Guide, "Designing partition keys" [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/bp-partition-key-design.html) | `read` |
| <a id="r8"></a>8 | MongoDB manual, "Reshard a Collection" [link](https://www.mongodb.com/docs/manual/core/sharding-reshard-a-collection/) | `read` |
| <a id="r9"></a>9 | Citus 13.0 documentation, "Query Performance Tuning" [link](https://docs.citusdata.com/en/stable/performance/performance_tuning.html) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17.7 source code, `htup_details.h`, mark for moved rows [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_7/src/include/access/htup_details.h) | `read` |
| <a id="r11"></a>11 | Instagram Engineering, "Sharding & IDs at Instagram", 2012 [link](https://instagram-engineering.com/sharding-ids-at-instagram-1cf5a71e5a5c) | `read` |
| <a id="r12"></a>12 | Figma, "How Figma's Databases Team Lived to Tell the Scale", 2024 [link](https://www.figma.com/blog/how-figmas-databases-team-lived-to-tell-the-scale/) | `read` |
| <a id="r13"></a>13 | Notion, "Herding elephants: Lessons learned from sharding Postgres at Notion", October 2021 [link](https://www.notion.com/blog/sharding-postgres-at-notion) | `read` |
| <a id="r14"></a>14 | Foursquare, "So, that was a bummer.", October 5, 2010 [link](https://web.archive.org/web/2010/http://blog.foursquare.com/2010/10/05/so-that-was-a-bummer/) | `read` |
| <a id="r15"></a>15 | 10gen, "Foursquare outage post mortem", mailing list mongodb-user, October 2010 [link](https://groups.google.com/g/mongodb-user/c/UoqU8ofp134) | `read` |
| <a id="r16"></a>16 | Slack, "Scaling Datastores at Slack with Vitess", December 2020 [link](https://slack.engineering/scaling-datastores-at-slack-with-vitess/) | `read` |
| <a id="r17"></a>17 | Notion, "The Great Re-shard", July 2023 [link](https://www.notion.com/blog/the-great-re-shard) | `read` |
| <a id="r18"></a>18 | Citus 13.0 documentation, "Citus Utility Functions", `alter_distributed_table` [link](https://docs.citusdata.com/en/stable/develop/api_udf.html) | `read` |
