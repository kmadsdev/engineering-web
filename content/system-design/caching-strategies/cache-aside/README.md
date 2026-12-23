<!-- AD-07.73 | deep | M -->
# Cache-Aside
`AD-07.73` [System Design](../../README.md) › Scaling & Caching › Caching Strategies · about 56 minutes

A shop assistant who is asked for the same price all day writes it on a notepad and stops walking to the office. Computers do the same: they keep the answers that people want most close at hand, and that's called a cache. The trouble starts when the price changes and the note doesn't. Facebook and Slack work this way. [[1]](#r1)[[2]](#r2) After this page you can build such a cache, say how long a wrong price survives and why, stop it, and size the database for the day when the cache is empty.

**Needs**: [Access Patterns & Read/Write Ratio](../../requirements/access-patterns-read-write-ratio/README.md), [Race Conditions & Critical Sections](../../../low-level-design/concurrency-basics/race-conditions-critical-sections/README.md). **Leads to**: [Cache Invalidation](../../cache-operations/cache-invalidation/README.md), [Cache Stampede](../../cache-operations/cache-stampede/README.md), [Read-Through](../read-through/README.md), [Cache & Memory Sizing](../../capacity-estimation/cache-memory-sizing/README.md), [Distributed Caches (Redis, Memcached)](../../cache-operations/distributed-caches/README.md), [Negative Caching](../../cache-operations/negative-caching/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Notepad on the Till</a></td><td>Why nobody walks to the back office twice for the same price</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Old Price on the Notepad</a></td><td>How a customer pays 59 after the price has become 49</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Shoe Shop to Web Shop</a></td><td>Which part of a computer system is the list, the notepad and the walk</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Read & Write Path -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Read & Write Path</h3>
    <h8>Look, ask, store</h8></td>
    <td nowrap><code>RW-04</code></td><td><a href="#rw-04">Hit & Miss Path</a></td><td>One trip for a hit, three for a miss, in milliseconds</td></tr>
    <tr><td nowrap><code>RW-05</code></td><td><a href="#rw-05">Commit, then Delete</a></td><td>What a price change does to the copy, and why it deletes instead of writing</td></tr>
    <tr><td nowrap><code>RW-06</code></td><td><a href="#rw-06">Expiry Time</a></td><td>How long a copy may live, and what a short life costs</td></tr>
    <tr><td nowrap><code>RW-07</code></td><td><a href="#rw-07">Keys & Values</a></td><td>What to store under which name, and how a new format goes live</td></tr>
    <!-- Database Load -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Database Load</h3>
    <h8>Behind the cache</h8></td>
    <td nowrap><code>DL-08</code></td><td><a href="#dl-08">Load by Hit Ratio</a></td><td>Why 98 % instead of 99 % is twice the work for the database</td></tr>
    <!-- Strategy Comparison -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Strategy Comparison</h3>
    <h8>The choice</h8></td>
    <td nowrap><code>CS-09</code></td><td><a href="#cs-09">Six Caching Strategies</a></td><td>Who loads, who writes, and when to take which</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Races & Repairs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Races & Repairs</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>RR-10</code></td><td><a href="#rr-10">Stale-Set Race</a></td><td>The schedule that leaves 59 in the cache after the price is 49</td></tr>
    <tr><td nowrap><code>RR-11</code></td><td><a href="#rr-11">Lease Tokens</a></td><td>How a token that the delete destroys refuses the late store</td></tr>
    <tr><td nowrap><code>RR-12</code></td><td><a href="#rr-12">Replica Lag & Versions</a></td><td>The same wrong price without any pause, and the store that never goes backwards</td></tr>
    <tr><td nowrap><code>RR-13</code></td><td><a href="#rr-13">Crash between Commit & Delete</a></td><td>The window that no order of two calls closes</td></tr>
    <!-- In Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Production</h3>
    <h8>Payloads, outages, warm-up</h8></td>
    <td nowrap><code>OP-14</code></td><td><a href="#op-14">Bytes on the Wire</a></td><td>What GET, SET and a token look like as bytes</td></tr>
    <tr><td nowrap><code>OP-15</code></td><td><a href="#op-15">Multi-Get & Deadlines</a></td><td>One page with 40 fragments, and a cache that doesn't answer</td></tr>
    <tr><td nowrap><code>OP-16</code></td><td><a href="#op-16">Cache Warm-Up</a></td><td>How long an empty cache of 120 GB hurts, and three ways to fill it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two outages and a cure</h8></td>
    <td nowrap><code>RC-17</code></td><td><a href="#rc-17">Facebook, 23 September 2010</a></td><td>How a repair that deletes wrong copies took a site down for 2.5 hours</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">Slack, 22 February 2022</a></td><td>How emptied cache servers and one expensive query kept each other going</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Facebook's Leases (Paper of 2013)</a></td><td>What the token changed in production, measured for a week</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-20</code></td><td><a href="#by-20">Look, Ask, Store, Expire</a></td><td>The smallest cache that works, and then a life of 60 s for each note</td></tr>
    <tr><td nowrap><code>BY-21</code></td><td><a href="#by-21">Break It, Then Repair It</a></td><td>Force the late note with two threads, then refuse it with a slip</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Measure It</a></td><td>Hits and walks for four lives of a note, next to the formula</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Five tasks from easy to hard, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Seven sentences that sound right, and what is true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas & Glossary</a></td><td>The five formulas of this page, and the words that Level 1 didn't have</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small shoe shop. No computer needed.

<a id="id-01"></a>
## `ID-01` Notepad on the Till
<!-- The Idea | A scene | Why nobody walks to the back office twice for the same price -->
Clara owns a shoe shop. All prices are on one list. It hangs in the office at the back, a minute's walk away, because one person keeps it for all the tills. When a customer asks for the price of the red shoe, Ana walks to the office, reads 59, walks back and says it. That's two minutes for one number.

![A small shoe shop that is open to the street. Hundreds of shoes, slippers and bags hang on the walls and lie on tables, and paper notes cover the table in front](./figures/shoe-shop.jpg)
*Figure 1: Hundreds of things to sell, and each has its own price. Nobody at the till knows them all by heart. Photo: Anna Frodesiak, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Shoe_shop_in_China_01.jpg).*

So Ana puts a notepad on the till. Whoever has looked up a price writes it down. The next customer who asks for the red shoe gets the answer after one glance.

![A shoe shop. In front a customer, the till with a notepad that says red shoe 59, and Ana. A dotted line shows the minute's walk to the office, where the price list hangs](./figures/shop.svg)
*Figure 2: One glance at the notepad saves two minutes of walking. The list in the office stays the place where prices are decided.*

The rule for everybody who works at the till has three steps:

1. **Look** at the notepad. If the price is there, say it. Done.
2. If not, walk to the office and **ask** the list.
3. **Note** the price on the notepad for the next customer, and say it.

The notepad holds copies. If somebody spills coffee on it, no price is lost. But now everybody walks again, and the corridor to the office holds only a few people. On a busy Saturday most customers wait in vain until the notes are back.

<a id="id-02"></a>
## `ID-02` Old Price on the Notepad
<!-- The Idea |  | How a customer pays 59 after the price has become 49 -->
A note is a copy, and a copy doesn't notice when the original changes. So Clara has a rule of her own: whenever she changes a price in the list, she goes to the till and crosses out the note. The next person who looks finds nothing, walks, and brings the new price.

That sounds complete. Now take a morning on which nobody has asked for the red shoe yet, so there's no note. Ana is at the till first, and Ben takes over from her.

![Four pictures. Ana reads 59 in the list. Clara changes the list to 49 and finds no note to cross out. Ana comes back and writes 59 on the notepad. Ben tells every customer 59](./figures/old-note.svg)
*Figure 3: Everybody followed the rules, and the notepad is wrong. Ana carried the old price in her head while Clara was crossing out.*

1. Ana reads 59 in the office and starts walking back.
2. Clara makes it 49 in the list. She checks the notepad, and there's nothing to cross out.
3. Ana arrives and writes down what she saw: 59.
4. Ben looks at the notepad. He tells every customer 59, and he has no reason to walk to the office.

Nobody made a mistake. The trouble is the walk. The way back takes a minute, and that's long enough for Clara to change the list while Ana still carries the old price. And the wrong note doesn't go away by itself, since each glance at it *succeeds*.

Two things help, and the rest of this page is about them:

- **Give every note an end.** Whoever writes a note adds the hour. A note that's older than a day isn't believed: whoever sees it crosses it out and walks. The wrong price then lives for one day at most, and never for ever.
- **Leave a numbered slip.** Before Ana walks, she puts a slip on the notepad: "7001 is asking for the red shoe". When Clara changes the price, she removes the slip as well. Ana comes back, doesn't find her slip, and knows that something happened. She tells her customer 59, but she writes nothing down.

![Four pictures. Ana leaves slip 7001 on the notepad and reads 59. Clara changes the list to 49 and takes the slip away. Ana finds no slip and writes nothing. Ben finds no note, walks and writes 49](./figures/slip.svg)
*Figure 4: The slip is how the notepad knows that something happened while Ana was away.*

If two people walk for the same shoe, the numbers tell their slips apart.

<a id="id-03"></a>
## `ID-03` From Shoe Shop to Web Shop
<!-- The Idea |  | Which part of a computer system is the list, the notepad and the walk -->
A web shop has the same problem. Its prices are in a **database**, which is careful and never forgets, and which can only answer so many questions at a time. In front of it stands a **cache**: a memory that holds copies of the answers that people want most.

![A shopper's phone asks the program. The program looks in the cache, asks the database if there is no note, and notes the answer. On the other side a price tool changes the database and then deletes the note in the cache](./figures/web-shop.svg)
*Figure 5: The program does the walking, and Clara's price tool does the crossing out. The cache and the database don't know each other, just as a notepad knows nothing about a list in another room.*

The program goes to the cache on its own and to the database on its own. The cache stands *aside*, next to the way to the database. That's where the name comes from.

The shopper is the customer. The **program** is Ana: a list of instructions that a computer carries out for each shopper. The **price tool** is Clara, a second program with which the shop's staff change prices.

| Word | In the shoe shop | In plain words |
|---|---|---|
| **Database** | the list in the office | where the truth is kept |
| **Cache** | the notepad | a fast place for copies. If it's lost, the truth isn't |
| **Key** | "red shoe" | the name under which a copy is found |
| **Hit** | the note is there | the cache had the answer |
| **Miss** | no note, so walk | the cache didn't have it, the database is asked |
| **Hit ratio** | how many of 100 customers are answered from the notepad | the share of questions that never reach the database |
| **Delete** | cross out the note | remove a copy because the original has changed |
| **Expiry** | a note older than a day is crossed out | a copy removes itself after a set time |
| **Race** | Ana walks while Clara changes the list | two people work at the same time, and the result depends on who is faster |

**Where the picture stops being true.** Ana serves one customer at a time, a web shop serves thousands in the same second. Her walk takes two minutes, the computer's takes two thousandths of a second. A change seldom falls into such a short gap. But a big web shop changes prices all day long, so now and then one does, and nobody sees it when it happens. Level 3 counts how often.

**Where you've met it.** Slack and Facebook keep caches like this one, and both had a bad day because of it, which Level 3 of this page tells: [Facebook](#rc-17) in 2010 and [Slack](#rc-18) in 2022. And when a shop's product list says one price and the basket another, an old copy is one of the likely reasons.

**In one breath**: a cache is the notepad of a web shop. The program looks there first, asks the database only if nothing is there, and notes the answer for the next shopper. When a price changes, the note is deleted. An old price can still be written down late, so every note expires, and careful shops hand out numbered slips.

How does a program do it, in which order, and how long should a note live?

# Level 2: How it works
Clara's shop grows. It's called Maré now, and 100,000 questions a second arrive instead of one now and then.

These words come up all the time from here on:

- A **server** is a computer that answers other computers over a network. A **request** is one such question.
- A **core** is the part of a processor (CPU) that does one job at a time. A server with 32 cores does 32 jobs at once.
- A **query** is a question to the database. A **load** is what a miss causes: ask the database and store the answer in the cache.
- A **commit** is the moment from which a change in the database is final. Every reader gets it, and a power cut can't undo it.
- A **replica** is a second server that receives all changes a little later and can stand in for the first, the **primary**.
- A **fragment** is a piece of a page that's stored as one copy: a price, a product card, a list of sizes.
- `ms` is a millisecond, a thousandth of a second.

## Reference shop
Maré is invented. Some of its values are chosen (**set**), and the others are computed from them (**calc**). **`Decision`** marks a choice that was made for this shop.

| Parameter | Value | Origin |
|---|---|---|
| Reads | 100,000/s with 99 % hits, so 1,000 misses/s | set, calc |
| Cache | 40 M fragments × 3 KB = 120 GB, on 6 primaries with one replica each. The program on them is Redis, Valkey or memcached, three widely used programs that keep values under keys in memory | set, calc |
| Trips | to the cache 0.25 ms, one price from the database 1.5 ms, there and back | set |
| Price changes | 200,000 a day = 2.3/s, for 2 M products with one price key each. The delete reaches the cache 0.5 ms after the commit | set, calc |
| How often a copy is read | the average fragment 100,000 / 40 M = 0.0025 times a second, once in 400 s. The 1,000 popular prices 10 times a second on average | calc, set |
| Expiry | 24 h, and 60 s for popular prices | set |
| Database | PostgreSQL 17, a widely used database program, on 32 cores, 24 of them for loads. A load keeps a core busy for 2 ms, as the mean of all fragments: most need several queries, a price only one row. So 24 × 500 = 12,000 loads/s | set, calc |

The red shoe has the key `price:88121`. This morning its price goes from 59 to 49. The database counts its changes: 59 is version 7, and 49 is version 8.

<a id="rw-04"></a>
## `RW-04` Hit & Miss Path
<!-- Read & Write Path | Look, ask, store | One trip for a hit, three for a miss, in milliseconds -->
Look, ask, store: the program does all three. The cache can only keep a value under a key and give it back. It doesn't know that a database exists. It understands three words: `GET` reads the copy under a key, `SET` stores one, and `DEL` deletes it.

```mermaid
sequenceDiagram
    autonumber
    participant P as Program
    participant C as Cache
    participant D as Database
    P->>C: GET price:88121
    C-->>P: nothing (miss), 0.25 ms
    P->>D: SELECT price ... id = 88121
    D-->>P: 59, after 1.5 ms
    P->>C: SET price:88121 59, expires in 60 s
    C-->>P: OK, after 0.25 ms
    Note over P,D: the next shopper
    P->>C: GET price:88121
    C-->>P: 59 (hit), 0.25 ms
```
*Figure 6: A miss costs three trips and 2.0 ms, each later hit one trip and 0.25 ms.*

The same in code. `SELECT` is the database's word for reading, and `UPDATE`, further down, its word for changing.

```python
def price(id):
    v = cache.get(f"price:{id}")                 # look: 0.25 ms
    if v is None:
        v = db.one("SELECT price FROM product WHERE id = %s", id)   # ask: 1.5 ms
        cache.set(f"price:{id}", v, ex=60)       # store: 0.25 ms, gone after 60 s
    return v
```

- **A miss is slower than no cache at all**: 0.25 + 1.5 + 0.25 = 2.0 ms against 1.5 ms. The cache pays only if hits are frequent. **calc**
- **The mean** is 0.99 × 0.25 + 0.01 × 2.0 = 0.2675 ms, more than five times faster than the database. **calc**
- **The slowest 1 % still waits for the database.** A cache makes the average reader fast, and hardly helps the unlucky one.
- **The answer to the shopper doesn't have to wait for message 5 of Figure 6.** A program that sends the SET and moves on saves 0.25 ms of a miss, and learns nothing if the SET fails.
- **Many keys at once**: a page with 40 fragments asks for all 40 in one request to each cache server ([Multi-Get](#op-15)).

<a id="rw-05"></a>
## `RW-05` Commit, then Delete
<!-- Read & Write Path |  | What a price change does to the copy, and why it deletes instead of writing -->
Clara first changes the list and then crosses out the note. A program does the same: first the commit in the database, then the delete in the cache.

```python
def change(id, new):
    db.run("UPDATE product SET price = %s WHERE id = %s", new, id)  # commit first
    cache.delete(f"price:{id}")                                     # then delete
```

**Why not the other way round?** If the note is crossed out first, a reader can come before the list has changed, find nothing, fetch 59 and write it down again. Microsoft's guide to the pattern gives the same order for the same reason. [[3]](#r3)

**The wrong order by accident.** A database can group several changes into a *transaction*, which becomes final at its commit. Web shops are often built on a *framework*, a ready-made skeleton for such programs, and it lets you name a function that it calls after each save: a *hook*. If the hook runs before the commit, a delete in it comes too early, and it looks right in the code. So send the delete only after the commit has returned. [Stale-Set Race](#rr-10) counts what this mistake costs.

**Why not write 49 onto the notepad?** It would save the next reader a walk. But say Clara has a partner who also changes prices. The two can reach the list in one order and the notepad in the other:

![Timeline of 5 ms. Clara commits 49 and is held up. Her partner commits 45 and reaches the cache first. If both write, the cache ends at 49 while the database says 45. If both delete, the cache ends empty](./figures/two-writers.svg)
*Figure 7: Whoever comes last wins in the cache, and that needn't be the one who came last in the database. Two deletes can't disagree.*

| ms | Clara: 49 | Her partner: 45 | Database | Cache if they write | Cache if they delete |
|---:|---|---|---:|---:|---:|
| 0 | commit | | 49 | 59 | 59 |
| 1 | is delayed | commit | 45 | 59 | 59 |
| 2 | | touches the cache | 45 | 45 | empty |
| 5 | touches the cache | | 45 | **49** | empty |

- **`Decision` delete.** Two deletes give the same result in any order and any number, so repeating one is harmless. Facebook chose it for that reason. [[1]](#r1)
- **What it costs**: at most one more miss per change, 2.3/s next to the 1,000 that happen anyway. **calc**

<a id="rw-06"></a>
## `RW-06` Expiry Time
<!-- Read & Write Path |  | How long a copy may live, and what a short life costs -->
A note that's older than a day is crossed out, whatever stands on it. An expiry (*time to live*, TTL) does this for each copy. It needs nobody's help, so it still works when everything else has a bug: "wrong until somebody notices" becomes "wrong for at most 60 s".

The price is hits. A copy that's read *r* times a second and lives for *T* seconds is fetched for 1 unlucky reader and then serves about *r × T* lucky ones. At 10 reads a second and 60 s that's 1 unlucky reader and 600 lucky ones. So of 1 + rT readers rT get a hit, and the hit ratio is rT / (1 + rT).

![Two curves over the expiry in seconds. The popular price has nearly 100 percent hits already at 60 seconds. The average fragment has 13 percent at 60 seconds and 99.5 percent at 24 hours](./figures/expiry.svg)
*Figure 8: A popular price can live for a short time at almost no cost. A rarely read fragment would lose its cache. Computed by [model.py](model.py).*

| Expiry T | Hits, average fragment (0.0025/s) | Hits, popular price (10/s) | Readers who see one wrong popular price (**calc**) |
|---:|---:|---:|---:|
| 60 s | 13.0 % | 99.83 % | 600 |
| 1 h | 90.0 % | 100.00 % | 36,000 |
| 24 h | 99.5 % | 100.00 % | 864,000 |

By hand, for the first row: 600 / 601 = 99.83 %. For the average fragment 0.0025 × 60 = 0.15, and 0.15 / 1.15 = 13 %.

- **`Decision` 60 s for popular prices, 24 h for the rest.** The 1,000 popular keys then cost 1,000 / 60 = 17 loads/s, and all other fragments together 457 ([model.py](model.py)). With 2.3 deletes that makes 477 of Maré's 1,000 misses/s. The rest is set: fragments that are new, or that were thrown out to make room.
- **The checkout reads the database.** A cached price is for looking, never for charging.
- **Don't extend the life on each read.** Some caches can start the 60 s again whenever somebody reads the copy (*sliding expiry*). A popular wrong price is read all the time, so it would never end.
- **Spread the ends.** Copies that were stored in the same second expire in the same second. A random 10 % more or less keeps their misses apart: with 24 h they spread over 4.8 h (**calc**). Otherwise all their readers run to the database together, which is called a [Cache Stampede](../../cache-operations/cache-stampede/README.md).

<a id="rw-07"></a>
## `RW-07` Keys & Values
<!-- Read & Write Path |  | What to store under which name, and how a new format goes live -->
On the notepad "red shoe" is enough. A program has to say exactly which copy it means, because everything that changes the answer belongs in the key: product, language, currency.

| What is stored | Key | One price change deletes | A hit saves |
|---|---|---|---|
| The row | `price:v3:88121` | 1 key | the query |
| The finished product card | `card:v3:88121:pt:BRL` | one per language and currency | the query and the drawing of the card |

- **`v3` is the version of the format.** While a new release is rolled out, old and new programs run side by side. Each reads only its own keys, so neither stumbles over the other's data.
- **A new version starts empty.** Maré's 2 M price keys at 12,000 loads/s need at least 167 s of all 24 cores for loads, with nothing left for the usual misses (**calc**). So switch it on for a small share of the traffic first.
- **What belongs to one person has that person in the key.** With `basket` as the whole key, everybody sees the basket that was stored last. `basket:user:4711` belongs to one shopper.

<a id="dl-08"></a>
## `DL-08` Load by Hit Ratio
<!-- Database Load | Behind the cache | Why 98 % instead of 99 % is twice the work for the database -->
The people in the back office don't notice how good the notepad is. They only see who walks in. With 99 hits of 100 one customer comes through, with 98 it's two: the notepad got one point worse, and the office has twice the work.

![A falling straight line. At 99 percent hits the database gets 1,000 loads a second, at 98 percent 2,000, and at 88 percent it reaches its limit of 12,000](./figures/load.svg)
*Figure 9: Each point of hit ratio is 1,000 loads per second. Below 88 % the database can't follow. Computed by [model.py](model.py).*

| Hits | Misses/s | Busy cores at 2 ms each (**calc**) | Of the 24 cores |
|---:|---:|---:|---|
| 99 % | 1,000 | 2 | 8 % |
| 98 % | 2,000 | 4 | 17 % |
| 88 % | 12,000 | 24 | 100 %, the limit |
| 82.5 % | 17,500 | 35 | 146 %: one of the 6 cache servers is empty |
| 0 % | 100,000 | 200 | 833 % |

The fourth row by hand: 100,000 / 6 = 16,667 reads/s lose their cache, and the other five servers keep their usual 833 misses/s. Together that's 17,500.

- **Watch misses per second, not the ratio.** A graph that falls from 99 to 98 % looks harmless.
- **A gone server is worse than an empty one.** An empty one fills again ([Cache Warm-Up](#op-16)). If it stays away and no other server takes over its keys, the 17,500 stay as well. That's why Maré pays for 6 replicas. Level 3 has the [other ways](#rr-13).
- **A small shop needs no cache.** At 1/100 of this traffic the database needs 2 cores for everything. **calc**

<a id="cs-09"></a>
## `CS-09` Six Caching Strategies
<!-- Strategy Comparison | The choice | Who loads, who writes, and when to take which -->
Two questions separate all the ways to use a cache: who fetches a missing copy, and what a change does to it. In the shoe shop: does Ana walk herself, or does the notepad have its own messenger?

![Six small pictures with program, cache and database. Blue arrows show who reads and loads, orange arrows who writes, and dashed ones what is deleted or comes later](./figures/strategies.svg)
*Figure 10: Follow blue to see who loads, and orange to see who writes. In cache-aside both start at the program, and the cache does nothing on its own.*

| Strategy | In the shoe shop | Who loads | Who writes | Take it when | What breaks |
|---|---|---|---|---|---|
| **Cache-aside** | Ana looks, walks and notes. Clara crosses out | the program | the program: database, then delete | reads are far more frequent than changes, and the cache may disappear | late store, lost delete |
| [Read-Through](../read-through/README.md) | the notepad has a messenger who walks for everybody | the cache | says nothing about writes | many programs need the same loading rule | cache down means no reads, and the same late store inside |
| [Write-Through](../write-through/README.md) | Clara always writes the list and the notepad in one go | either | both, in one request | what was written is read at once | slower writes, two writers in two orders |
| [Write-Behind](../write-behind/README.md) | Clara writes only on the notepad, and the list in the evening | either | the cache now, the database later | many writes to the same key | coffee on the notepad: accepted writes are lost |
| [Write-Around](../write-around/README.md) | Clara changes the list and ignores the notepad | either, on a later miss | the database only | what was written is rarely read | an old value until expiry |
| [Refresh-Ahead](../refresh-ahead/README.md) | somebody renews the most wanted notes before their day is over | a program that runs on a timer | says nothing about writes | a few keys must never be missing | loads that nobody reads |

They can be combined, because the first question is about reading and the second about writing.

**`Decision` cache-aside for Maré.** 100,000 reads/s stand against 2.3 changes/s, about 43,000 to 1 (**calc**). And a cache that holds only copies can be emptied without losing a price, but not at any load: see [Cache Warm-Up](#op-16).

Look, ask, store, and delete after a change. That's the whole pattern, and Figure 3 has shown that it can still go wrong. What exactly happens in those two milliseconds?

# Level 3: Under the hood
Two milliseconds in slow motion, the bytes on the wire, and three real cases.

<a id="rr-10"></a>
## `RR-10` Stale-Set Race
<!-- Races & Repairs | In slow motion | The schedule that leaves 59 in the cache after the price is 49 -->
Ana's walk is now a request that runs for two milliseconds. It copies a value from the database and stores it later. If a commit and a delete fall between the two, the delete finds nothing and the old copy arrives after it. Facebook calls this a *stale set*. [[1]](#r1)

![Slow motion in eight steps. Ana's request misses, reads 59, and is paused. Clara's request commits 49 and deletes nothing. Ana's request wakes up and stores 59. The cache says 59, the database 49](./figures/race.svg)
*Figure 11: The delete at 3.00 ms comes too early to help, and nothing comes after the store at 5.88 ms to correct it.*

| ms | Ana's request (reads) | Clara's request (writes) | Cache | Database |
|---:|---|---|---|---:|
| 0.00 | `GET price:88121` | | empty | 59 |
| 0.25 | miss, sends `SELECT` | | empty | 59 |
| 1.00 | the database reads version 7 | | empty | 59 |
| 1.75 | 59 arrives, then the process stops for 4 ms | | empty | 59 |
| 2.50 | | `COMMIT` 49, version 8 | empty | 49 |
| 3.00 | | `DEL price:88121` removes 0 keys | empty | 49 |
| 5.75 | sends `SET price:88121 59` | | empty | 49 |
| 5.88 | | | **59** | 49 |

The pause is a garbage collection: the language runtime stops the program while it cleans up memory. A lost packet or a busy core does the same. Without it the SET would arrive at 1.88 ms. How often does it happen? That depends on how many people look at the same copy, so Maré needs a few more values:

| Parameter | Value | Origin |
|---|---|---|
| Popularity | the fragment in place *n* gets 1 / n^0.8 times the reads of the first, a *Zipf distribution* | set |
| Hottest fragment | 620 reads/s. Place 1,000 gets 2.5, and the first 1,000 together 9.6 on average | calc, [model.py](model.py) |
| Changes of the 1,000 popular prices | 2,000 of the 200,000 a day | set |
| Dangerous window | 1 ms on average, pauses included: the time between reading and storing, minus the 0.5 ms by which the delete follows the commit | set |
| Lag | the database's replica is 20 ms behind | set |

The commit is dangerous only if it falls after the read and its delete arrives before the store. That window is 1.88 - 1.00 - 0.5 = 0.38 ms without the pause, and 5.88 - 1.00 - 0.5 = 4.38 ms with it. The table uses the mean of 1 ms. The chance per change is 1 - e^(-misses/s × window).

| Situation | Misses/s on that key | Chance per change | Changes/day | Stale stores/day (**calc**) |
|---|---:|---:|---:|---:|
| Average key: 1,000 misses/s over 40 M keys | 0.000025 | 0.0000025 % | 200,000 | 0.005, one in 200 days |
| Popular key that expires every 60 s | 0.017 | 0.0017 % | 2,000 | 0.033, one in 30 days |
| Popular key, second change just after the first delete | 10, all miss | 1.0 % | 2,000 | at most 20 |
| Hottest key, second change just after the first delete | 620, all miss | 46 % | not set | nearly every second one |
| Popular key, delete sent 6 ms *before* the commit (set) | 10, all miss | 4.9 % | 2,000 | 98 |

- **The third and fourth rows are the ones that happen.** A delete *creates* the miss. If a second change of the same product follows within milliseconds, readers are on their way at exactly the wrong moment. The 20 assumes that every change is such a pair, so it's an upper bound.
- **On the hottest key it's no accident any more.** While one reader loads for 2 ms, 620 × 0.002 = 1.2 others load the same value (**calc**). There the cures of the next two topics aren't optional.
- **The last row is the mistake in the hook** ([Commit, then Delete](#rw-05)). A reader needs 1 ms to get to the row, so the window is 5 ms, and the damage is five times the bound of the race.
- **It leaves no trace.** No error, no slow request, and the hit ratio is excellent. To find it, compare some cached values per second with the database and count the wrong ones.
- **A database transaction doesn't help.** It protects the rows inside the database, and the copy lies outside. For a fragment from several queries in one transaction the window even starts at the first query, because all of them see the database as it was then.

<a id="rr-11"></a>
## `RR-11` Lease Tokens
<!-- Races & Repairs |  | How a token that the delete destroys refuses the late store -->
Ana's numbered slip is called a *lease* here. On a miss the cache hands out a token, a number that belongs to this key and this moment. A delete destroys it. A store has to show its token, and without a valid one it's refused.

![The same eight steps with a token. The cache hands out token 7001 with the miss. Clara's delete removes the token. Ana's store with token 7001 is refused, and the cache stays empty](./figures/token.svg)
*Figure 12: The same schedule to the millisecond. This time the delete finds something to remove, and the late store fails.*

| ms | What happens | Cache without token | Cache with token |
|---:|---|---|---|
| 0.00 | Ana's request asks for the price | empty | empty |
| 0.25 | miss | empty | empty, 7001 is out |
| 1.00 | the database reads 59 | empty | empty, 7001 is out |
| 1.75 | Ana's request has 59 and pauses | empty | empty, 7001 is out |
| 2.50 | Clara commits 49 | empty | empty, 7001 is out |
| 3.00 | Clara deletes | empty | empty, 7001 is gone |
| 5.75 | Ana's request sends 59 | empty | empty |
| 5.88 | the store arrives | **59** | refused, empty |
| later | the next reader | gets 59 | misses, fetches 49 |

Ana's own shopper still sees 59 once. That's acceptable, because 59 was right when it was read.

**In Redis** (since 8.4) and Valkey (since 8.1) `SET ... IFEQ` does it without a script: store only if the current value equals the given one. [[4]](#r4)[[5]](#r5) If the key is missing, Redis doesn't create it. [[4]](#r4) The recipe depends on that, and Valkey's page doesn't state it, so test it there first.

```text
GET price:88121                                      -> (nil), or a value that starts with "lease:" = miss
SET price:88121 lease:9f3c61d2 NX PX 3000            -> OK, this reader may store
SELECT price FROM product WHERE id = 88121           -> 59
        (writer: COMMIT 49, DEL price:88121)            the token is gone
SET price:88121 59 IFEQ lease:9f3c61d2 EX 60         -> (nil), refused
```

- **The cost**: one more write per miss, so 0.25 ms and 1,000 writes/s (**calc**). memcached hands out the token together with the miss and saves that trip ([Bytes on the Wire](#op-14)).
- **The second reader** finds a token that isn't theirs. They load, answer their shopper and store nothing. Or they wait a moment and look again, which also tames a [Cache Stampede](../../cache-operations/cache-stampede/README.md).
- **`PX 3000`**: the token expires after 3 s. Otherwise a reader that dies on the way would block the key.
- **The limit**: a token notices a delete *during* the load. It can't notice that the source itself is behind, be it a replica or a commit that hasn't happened yet.

<a id="rr-12"></a>
## `RR-12` Replica Lag & Versions
<!-- Races & Repairs |  | The same wrong price without any pause, and the store that never goes backwards -->
Suppose the office has a second list for busy days, and somebody copies the changes over a little later. Ana reads there, honestly, just before the copy is made. No unlucky pause is needed.

Large sites load misses from such a second list, a *replica* of the database. PostgreSQL's replication is asynchronous by default, with a delay "typically under one second". [[6]](#r6)

![Four actors over time. The primary has 49 and deletes the copy at 0.5 ms. A reader misses at 4 ms, asks the replica, which still has 59, and stores 59 at 5.88 ms. The replica gets 49 only at 20 ms](./figures/replica.svg)
*Figure 13: The delete works, and the reader asks a database that hasn't heard the news. After 20 ms both databases agree, and the cache doesn't.*

| ms | What happens | Cache | Replica |
|---:|---|---|---:|
| 0 | the primary commits 49 | 59 | 59 |
| 0.50 | the delete arrives | empty | 59 |
| 4.00 | a reader asks the cache (a chosen moment, the trips are those of Figure 11) | empty | 59 |
| 5.00 | the replica reads its row | empty | 59 |
| 5.88 | the reader's store arrives | **59** | 59 |
| 20 | the change reaches the replica | **59** | 49 |

A reader falls into the trap if it starts after the delete (0.5 ms) and gets to the replica's row, 1 ms later, before the change does (20 ms). That's a window of 18.5 ms:

| Key | Reads/s | Chance per change | Changes/day | Stale stores/day (**calc**) |
|---|---:|---:|---:|---:|
| Average | 0.0025 | 0.0046 % | 200,000 | 9 |
| Popular | 10 | 17 % | 2,000 | 338 |
| Hottest | 620 | over 99.99 % | not set | every change |

For the popular key by hand: 1 - e^(-10 × 0.0185) = 16.9 %, times 2,000 = 338. That's 17 times the upper bound of the race above. Whoever loads from replicas solves the lag first.

A token doesn't help here: it was handed out after the delete, so it's valid. What helps is to know which value is *newer*. Each `UPDATE` adds 1 to a `version` column, and the cache refuses to go back:

```lua
-- store, KEYS[1] = pricev:88121   ARGV = version, value ("" = marker), seconds
local cur = redis.call('HGET', KEYS[1], 'v')
if cur and tonumber(cur) > tonumber(ARGV[1]) then return 0 end
redis.call('HSET', KEYS[1], 'v', ARGV[1], 'val', ARGV[2])
redis.call('EXPIRE', KEYS[1], ARGV[3])
return 1
-- read: HMGET pricev:88121 v val      no val, or an empty one = miss
```

The script follows the documentation and hasn't run on a server here. The key has another name than in Lease Tokens because it's a *hash*, a small table under one key, and Redis refuses to treat a plain value as one.

- **The writer leaves a marker** (version 8, no value) instead of an empty place. An empty place forgets that version 8 existed, and version 7 could return. Readers treat the marker as a miss.
- **Why a script**: `IFEQ` compares for equality and can't say "newer than". [[4]](#r4)
- **memcached** takes a version of your own as its token, with the flag `E`. [[8]](#r8)
- **The marker has to survive.** It must live longer than the largest lag: with 60 s and a replica 90 s behind, 59 comes back. A marker that's thrown out because memory is full, or that's lost with its server, forgets just the same.
- **It needs one number for everything in the copy.** A product card is built from several rows. The largest of their versions isn't enough: if one row has version 100 and the other goes from 7 to 8, the largest stays 100. Use a number that all changes share, such as the position in the database's log, read *before* the first query.

[stale_set.py](stale_set.py) forces the race, the lag and the early delete with two threads, against all three rules. A dictionary copies the rules of `SET`, `NX`, `IFEQ` and `DEL`, and `put_newer` makes the comparison of the script. So it tests the logic and not a real server.

```text
late store, primary   plain    reader: 59 stored   cache: (7, 59)    database: (8, 49)
late store, primary   lease    reader: 59 refused  cache: None       database: (8, 49)
late store, primary   version  reader: 59 refused  cache: (8, None)  database: (8, 49)
replica 40 ms behind  plain    reader: 59 stored   cache: (7, 59)    database: (8, 49)
replica 40 ms behind  lease    reader: 59 stored   cache: (7, 59)    database: (8, 49)
replica 40 ms behind  version  reader: 59 refused  cache: (8, None)  database: (8, 49)
delete before commit  plain    reader: 59 stored   cache: (7, 59)    database: (8, 49)
delete before commit  lease    reader: 59 stored   cache: (7, 59)    database: (8, 49)
delete before commit  version  reader: 59 refused  cache: (8, None)  database: (8, 49)
```

The fifth and the eighth line are the ones to remember: the token was valid, the store was allowed, and the price is wrong. In both the reader came after the delete and got 59 from a source that was behind. Only the version stops that. The program uses 40 ms of lag so that its sleeps are long enough to be reliable.

| Other cures for the lag | Closes it? | Price |
|---|---|---|
| Load misses from the primary | yes | 1,000 loads/s = 2 cores of the primary (**calc**) |
| Delete again after 1 s | only if the lag stays under 1 s | a timer that dies with its process |
| Delete when the replica has the change | yes, for that replica | a reader of the change stream |
| Marker "recently written" beside the key | almost | one more lookup per miss |

Facebook used the last one between regions: a miss that finds the marker reads from the master region. The paper admits that parallel changes of one key can remove it too early. [[1]](#r1) How replicas fall behind belongs to [Synchronous vs Asynchronous Replication](../../../distributed-systems/replication-mechanics/synchronous-vs-asynchronous-replication/README.md).

<a id="rr-13"></a>
## `RR-13` Crash between Commit & Delete
<!-- Races & Repairs |  | The window that no order of two calls closes -->
Clara changes the list, and on the way to the till the phone rings. The note stays. The commit and the delete go to two machines, so whatever comes second can be missing.

| Who deletes | A crash in between leaves | What repairs it |
|---|---|---|
| The program, after the commit | 49 in the database, 59 in the cache | expiry |
| A reader of the database's commit log | 49, and 59 until that reader is back | it continues where it stopped |

- **How often**: crashes are the small part. If one of the 6 cache servers can't be reached for 10 s, 2.3 changes/s × 10 s / 6 = about 4 deletes are lost. **calc**
- **Facebook's answer**: the keys to delete are written into the SQL statement. A daemon named *mcsqueal* reads them from the commit log and deletes them, and lost ones can be replayed. The web server still deletes in its own cluster, so that whoever made the change sees it. The daemons send each delete to every cluster of a region, and only 4 % of all deletes removed a copy. [[1]](#r1)
- **`Decision` for Maré**: delete in the request, plus expiry. The log reader comes when wrong prices cost more than running it: [Cache Invalidation](../../cache-operations/cache-invalidation/README.md).

**A cache server that doesn't answer** misses all deletes until it's back, and with an expiry of 24 h its copies can be wrong for a day. The rule: *a server that missed deletes is emptied before it serves again*. Its price is the [warm-up](#op-16) of one server. Until then somebody else needs to take its keys:

| Who takes over | Good | Bad |
|---|---|---|
| The other servers | no extra machine | one very popular key can overload its new server too |
| A spare (Slack [[2]](#r2)) | the others notice nothing | it starts empty |
| A small pool of spares for all, with a short expiry (Facebook's *Gutter*, about 1 % of the servers [[1]](#r1)) | absorbs the failure without any deletes | slightly old values |
| Its own replica (Maré) | warm at once | the last deletes may be missing |

**Three defaults of Redis 8.4 suit a database and not a cache.** [[10]](#r10)[[12]](#r12)

| Default | What it does to a cache | Set |
|---|---|---|
| no `maxmemory`, and `maxmemory-policy noeviction` | it grows until the server has no memory left. With a limit alone it refuses new copies | `maxmemory` below the server's memory, and `allkeys-lru`: throw out what wasn't read for long |
| snapshots to disk (`save 3600 1 300 100 60 10000`) | after a restart it loads old copies, whose deletes it never saw | `save ""` |
| asynchronous replication | a replica that takes over can lack the last deletes | nothing: expiry limits the damage |

<a id="op-14"></a>
## `OP-14` Bytes on the Wire
<!-- In Production | Payloads, outages, warm-up | What GET, SET and a token look like as bytes -->
A question to the cache is a short line of text. Redis and Valkey speak RESP. The bytes here are version 2, which a connection uses until it sends `HELLO 3`. `*` says how many words follow, `$` says how many bytes the next word has, and each part ends with the two bytes `\r\n`. The server never has to search for the end of a value, so a value can contain anything. In version 3 a miss is `_\r\n` instead of `$-1\r\n`. [[9]](#r9)

![The 31 bytes of GET price:88121 in five colored parts, and below them the answers: 5 bytes for a miss and 8 bytes for a hit with 59](./figures/resp.svg)
*Figure 14: A hit and a miss differ in one number: length 2 with a price, or length -1 with nothing. Built from the documentation by [wire.py](wire.py), not recorded from a server.*

```text
client  31 bytes  *2\r\n $3\r\nGET\r\n $11\r\nprice:88121\r\n                                    ask
server   5 bytes  $-1\r\n                                                                 miss
client  55 bytes  *5\r\n $3\r\nSET\r\n $11\r\nprice:88121\r\n $2\r\n59\r\n $2\r\nEX\r\n $2\r\n60\r\n     store for 60 s
server   5 bytes  +OK\r\n                                                                 stored
client  31 bytes  *2\r\n $3\r\nDEL\r\n $11\r\nprice:88121\r\n                                    after a change
server   4 bytes  :1\r\n                                                                  one key removed
```

The spaces are only for reading. The first line as it leaves the computer:

```text
0000  2a 32 0d 0a 24 33 0d 0a 47 45 54 0d 0a 24 31 31  *2..$3..GET..$11
0010  0d 0a 70 72 69 63 65 3a 38 38 31 32 31 0d 0a     ..price:88121..
```

In the race of Figure 11 the DEL is answered with `:0`. That's the only sign that something may be going on, and nobody looks at it, because it's also the normal answer for a key that isn't cached.

[build/mini_cache.py](build/mini_cache.py) is a toy that reads these bytes and answers them, in 25 lines and without a network. It prints:

```text
31 bytes in, 5 back: b'$-1\r\n'
55 bytes in, 5 back: b'+OK\r\n'
31 bytes in, 8 back: b'$2\r\n59\r\n'
31 bytes in, 4 back: b':1\r\n'
31 bytes in, 4 back: b':0\r\n'
```

Ask, store, ask again, delete, and delete once more: the last line is the answer that Clara gets in the race.

**memcached** has the token built in. Its *meta commands* have two letters and flags of one letter each. [[8]](#r8)

```text
client  mg price:88121 v c N30\r\n             value (v) and token (c), please. If missing, hold the place for 30 s (N30)
server  VA 0 c7001 W\r\n\r\n                    0 bytes, token 7001, and W: you won, go and load
client  md price:88121\r\n                     Clara's delete
server  HD\r\n                                 done, the place with its token is gone
client  ms price:88121 2 C7001 T60\r\n59\r\n     store 2 bytes for 60 s, only if the token is still 7001
server  NF\r\n                                 not found: refused
```

| Answer to `ms ... C7001` | It means |
|---|---|
| `HD` | stored, nothing happened in between |
| `NF` | the place is gone: a delete came in between, or the 30 s of `N30` ran out |
| `EX` | there's a place with another token: a delete came, and a new reader is already loading |

A second reader who asks while 7001 is out gets `Z` instead of `W`: somebody else is loading.

**The old price as a stopgap.** A delete creates the miss, and with it the crowd. With the flag `I` memcached marks the note as out of date instead of removing it. Say 59 is stored under token 7001:

```text
client  md price:88121 I T30\r\n               Clara's change: mark it as stale, keep it for 30 s
server  HD\r\n                                 done, and its token is another one now
client  mg price:88121 v c N30\r\n             the first reader
server  VA 2 c7002 X W\r\n59\r\n               59, stale (X), and you reload it (W)
client  mg price:88121 v c N30\r\n             the second reader
server  VA 2 c7002 Z X\r\n59\r\n               59, somebody reloads it (Z), stale (X)
client  ms price:88121 2 C7001 T60\r\n59\r\n     a late store with the old token
server  EX\r\n                                 refused
```

One reader walks, and the others choose: say 59 for a moment longer, or wait. The lines of memcached that decide it: [[11]](#r11)

```c
if (it->it_flags & ITEM_TOKEN_SENT) {
    META_CHAR(p, 'Z');                              // somebody else has won
}
if (it->it_flags & ITEM_STALE) {
    META_CHAR(p, 'X');
    if ((it->it_flags & ITEM_TOKEN_SENT) == 0) {
        won_token = true;                           // the first one who asks
    }
}
if (won_token) {
    META_CHAR(p, 'W');
    it->it_flags |= ITEM_TOKEN_SENT;                // from now on: Z
}
```

The comments are ours. The memcached listings follow the documentation and this code, and weren't recorded from a server.

<a id="op-15"></a>
## `OP-15` Multi-Get & Deadlines
<!-- In Production |  | One page with 40 fragments, and a cache that doesn't answer -->
Nobody walks to the office once per shoe if a customer asks for forty. A category page needs 40 fragments. One after the other costs 40 × 0.25 = 10 ms even if all are hits. One request with all the keys per cache server, sent in parallel, costs about one trip.

| Fragments per page | Pages with no miss at all (**calc**) | Mean misses per page |
|---:|---:|---:|
| 11 | 0.99¹¹ = 90 % | 0.11 |
| 40 | 0.99⁴⁰ = 67 % | 0.40 |
| 521 | 0.99⁵²¹ = 0.5 % | 5.2 |

- **One page in three goes to the database**, although the hit ratio is 99 %. Load all missing keys with one `WHERE id = ANY(...)`, not in a loop.
- **The last row is a real page.** One popular page of Facebook fetched 521 different items on average, in batches of 24 keys per request to the cache. [[1]](#r1) At Maré's hit ratio practically every such page would wait for the database.
- **A cache that hangs is worse than one that's gone**, because every request waits for it. Maré gives it 20 ms (set), 80 times the normal trip. At 1 s, 100,000 reads/s would mean 100,000 waiting requests. **calc**
- **After the deadline comes a limit.** At most 12,000 loads/s may go on to the database, 12 % of all reads (**calc**). The rest gets an older copy, a page without the fragment, or an error.
- **An error isn't an answer.** If the database fails, store nothing and delete nothing. Facebook's outage [below](#rc-17) shows why.

<a id="op-16"></a>
## `OP-16` Cache Warm-Up
<!-- In Production |  | How long an empty cache of 120 GB hurts, and three ways to fill it -->
Somebody has thrown away the whole notepad on a Saturday afternoon. Everyone walks, and the corridor holds only so many. An empty cache fills through the same 12,000 loads/s that must also serve the shop.

![A falling curve. 88 percent of the readers are refused at first, 28 percent after 10 minutes, and nobody after 36 minutes](./figures/warm-up.svg)
*Figure 15: The most popular fragments come back within a minute, the long tail takes half an hour. Until then the database works at its limit. Computed by [model.py](model.py). In this model no copy expires during the hour, no fragment is loaded twice, and the limiter lets exactly 12,000 loads/s through.*

| Minute | Hits | Readers refused |
|---:|---:|---:|
| 0 | 0 % | 88 % |
| 1 | 30.3 % | 57.7 % |
| 10 | 59.9 % | 28.1 % |
| 30 | 83.5 % | 4.5 % |
| 60 | 96.6 % | 0 % |

By hand: at the start 12,000 of 100,000 readers are served, so 88 % are refused. In each row until minute 30, hits and refused readers add up to 88 %, because the database serves the other 12 %. After 2,141 s (35.7 minutes) 2,141 × 12,000 = 25.7 M of the 40 M fragments are back. They carry 88 % of the reads, so the misses just fit through the limit. The 25.7 M most popular ones would carry 91 %, but fragments come back in the order in which somebody happens to ask.

What the model leaves out changes little. Only the hottest keys are loaded twice, and an expiry of 24 h doesn't end within the hour. But copies that came back within 36 minutes also expire within 36 minutes a day later, unless their ends are [spread](#rw-06).

If only one of the 6 servers is emptied, the same model refuses 5.5 % of the readers, and nobody any more after 15 s. That holds only with the limit in place. Without it queries time out, a query that times out stores nothing, and the next reader misses again.

| Way to fill | Time (**calc**) | Danger |
|---|---|---|
| Traffic only, limited | 36 min until nobody is refused, at least 40 M / 12,000 = 56 min for all fragments | refuses 88 % at first |
| Copy from the replica, 20 GB per server at 1 Gbit/s | 160 s | deletes that arrive during the copy |
| From a warm neighbor cluster | grows with traffic | copies the neighbor's old values |

Facebook filled a cold cluster from a warm one in a few hours instead of a few days. Every delete there blocked new stores of that key for two seconds, so that an old copy from the neighbor couldn't slip in behind it. [[1]](#r1)

<a id="rc-17"></a>
## `RC-17` Facebook, 23 September 2010
<!-- Real Cases | Two outages and a cure | How a repair that deletes wrong copies took a site down for 2.5 hours -->
**What people saw.** Facebook was down or unreachable for many for about 2.5 hours. The company called it its worst outage in over four years. [[7]](#r7)

**What happened inside.** Settings were kept in a database and copied into a cache. Each client checked the copy. If the value looked invalid, the client fetched it again from the database. That's a fine repair when the *copy* is damaged. That day someone changed the original, and the new value itself was taken for invalid.

```mermaid
flowchart TB
    A["The original gets a value<br/>that counts as invalid"] --> B["Every client tries<br/>to repair its copy"]
    B --> C["Hundreds of thousands of<br/>queries per second"]
    C --> D["The databases fail<br/>some of the queries"]
    D --> E["Error counts as invalid:<br/>the key is deleted"]
    E --> F["The next look is a miss"]
    F --> C
```
*Figure 16: The first box was corrected, and the loop below it went on. Each failed query produced the next one.*

| Order (the post gives no clock times) | What people saw | What the system did |
|---|---|---|
| 1 | nothing yet | somebody changes the original, and the new value counts as invalid |
| 2 | Facebook stops answering | every client tries to repair its copy: hundreds of thousands of queries a second |
| 3 | still down | the original is corrected, but each failed query deletes a copy and causes the next query |
| 4 | the site is turned off | no traffic reaches the databases, and they recover |
| 5 | people are let back slowly, after about 2.5 hours in all | the automatic repair stays off |

**The cause** was one decision in the code: an error from the database was treated like an invalid value, and the cache key was deleted. So the overload fed itself, even after the value had been corrected.

**What was changed.** The only way out was to stop all traffic to the databases, which meant turning off the site, and then to let people back slowly. The automatic repair was switched off. [[7]](#r7)

**For your cache**: a failed question proves nothing about the copy. Keep the old copy, count the errors, and limit how many may ask at once.

**In the shoe shop**: whoever finds the office door jammed crosses out the note as well, and joins the queue again.

<a id="rc-18"></a>
## `RC-18` Slack, 22 February 2022
<!-- Real Cases |  | How emptied cache servers and one expensive query kept each other going -->
**What people saw.** Just after 6 a.m. Pacific Time, people reported that they couldn't connect to Slack. [[2]](#r2)

**What happened inside.** Slack lost its cache slowly, by a routine upgrade. An *agent*, a small helper program on every server, was restarted. While it was away, its cache server counted as gone:

```mermaid
flowchart TB
    A["An upgrade restarts 25 %<br/>of the agents in turn"] --> B["A cache server is replaced<br/>by an empty one"]
    B --> C["Hit ratio falls while<br/>the day's peak arrives"]
    C --> D["Starting clients ask:<br/>who is in this group?"]
    D --> E["Each question goes to<br/>every part of the database"]
    E --> F["Queries time out"]
    F --> G["Nothing is stored<br/>in the cache"]
    G --> D
```
*Figure 17: The upgrade only pushed. The loop at the bottom kept running when the upgrade was paused.*

A spare starts empty, and a server that comes back is emptied first. That's the rule of [Crash between Commit & Delete](#rr-13). In Slack's words such servers "are flushed before being promoted to active, to avoid inconsistent data". [[2]](#r2) So the upgrade traded wrong values for misses, one server after the other.

| When | What people saw | What the system did |
|---|---|---|
| The week before | nothing | two steps of the upgrade, 25 % of the servers each, go well |
| 22 February, as the day's peak arrives | nothing yet | the third 25 %: cache servers leave one by one, empty ones take over, the hit ratio falls |
| Just after 6 a.m. Pacific Time | they can't connect | the queries of starting clients time out, so nothing is stored |
| Early in the incident | no change | the upgrade is paused, and the loop goes on |
| Then | whoever is in works nearly normally, the others wait | a strict limit on starting clients |
| Next | more errors again | the limit is raised too far, and lowered again |
| At the end | everybody is back | the query asks only for what's missing, also from replicas. The cache fills, and the limit rises in small steps |

**The cause** was two things that were harmless alone. Two earlier steps of the same upgrade, 25 % each, had passed without trouble the week before. And the expensive query had always been hidden: the members of a group message never change, so the copy lived long and was nearly always there. The table was divided by user, and the question was "who is in this group?". One missing copy meant asking every part. [[2]](#r2)

**What was changed.** Slack limited how many clients could start. People who were already in could work nearly normally again, and the others had to wait. The first increase was too large and the load rose again, so the limit went up in smaller steps while the cache filled. The expensive query was rewritten, and it now reads a table that's divided by channel, so it asks one part. [[2]](#r2)

- **For your cache**: restarting a cache server is a load test for the database. Wait for the hit ratio before the next one. And list the queries behind the cache by cost × rate *without* it.
- **For Maré**: two emptied servers at once would mean 33,333 + 667 = 34,000 loads/s against 12,000. **calc**

**In the shoe shop**: somebody replaced one notepad after the other by a blank one at the busiest hour, and each missing note meant a walk to every room of the office.

<a id="rc-19"></a>
## `RC-19` Facebook's Leases (Paper of 2013)
<!-- Real Cases |  | What the token changed in production, measured for a week -->
**What people saw.** This case is a cure and not an outage. The engineers saw popular keys that were changed and read all the time. Each delete sent a crowd of readers to the database, and some of them stored old values. [[1]](#r1)

**What happened inside.** One key, deleted again and again, was missing for many readers at once. All of them loaded the same value.

**What was changed.** memcached got the lease: a 64-bit token on a miss, by default at most one per key in 10 s. Other readers are told to wait a moment, and often find the value when they look again. A delete makes the token invalid. [[1]](#r1)

![Two bars. Without leases the peak was 17,000 database queries a second, with leases 1,300](./figures/leases.svg)
*Figure 18: One token per key took away 92 % of the peak. Measured by Facebook for one week, on keys that were especially prone to such crowds [[1]](#r1).*

17,000 / 1,300 = 13 times less (**calc**). The value that did it is the 10 s: in that time one reader per key walks, and the others wait. The number holds for that chosen set of keys and not for all of Facebook's traffic. A database has to be bought for its peak, so the peak is what counts.

**In the shoe shop**: ten people want the red shoe, one of them walks, and nine wait at the till for the note.

Can you make the late note happen on your own laptop, and refuse it?

# Build your own
A cache in front of a real database, in five steps and about 125 lines of Python. You need Python 3.9 or later and nothing else. Everything is in [build/shop.py](build/shop.py). You can type it from here, step by step into one file, or download it.

<a id="by-20"></a>
## `BY-20` Look, Ask, Store, Expire
<!-- Build Your Own | In five steps | The smallest cache that works, and then a life of 60 s for each note -->
The first program is the shoe shop. The price list is a small database (SQLite, a database program that comes with Python), the notepad is a dictionary, and `walks` counts how often somebody goes to the office.

```python
"""A cache in front of SQLite, in five steps. Run: python3 shop.py 1   (then 2, 3, 4, 5)"""
import random, sqlite3, sys, threading

# Step 1: look, ask, store
db = sqlite3.connect(":memory:", check_same_thread=False)   # the price list in the back office
db.execute("CREATE TABLE shoe (id INTEGER PRIMARY KEY, price INTEGER)")
db.execute("INSERT INTO shoe VALUES (88121, 59)")
notepad = {}                            # the notepad on the till
walks = 0                               # how often somebody went to the back office

def ask(shoe):
    global walks
    walks += 1
    return db.execute("SELECT price FROM shoe WHERE id = ?", (shoe,)).fetchone()[0]

def write_list(shoe, new):
    db.execute("UPDATE shoe SET price = ? WHERE id = ?", (new, shoe))
    db.commit()

def price(shoe):
    if shoe not in notepad:             # look
        notepad[shoe] = ask(shoe)       # ask, then store
    return notepad[shoe]

def step1():
    print("customer 1 pays", price(88121), "  walks:", walks)
    print("customer 2 pays", price(88121), "  walks:", walks)
    write_list(88121, 49)
    print("the list says 49, customer 3 pays", price(88121), "  walks:", walks)
    del notepad[88121]                  # cross out the note
    print("note crossed out, customer 4 pays", price(88121), "  walks:", walks)
```

Save it as `shop.py`. If you type along, write `step1()` on the last line, and replace it by `step2()` when you have step 2, and so on. [Measure It](#by-22) shows the last lines of the finished file, which start the step whose number you type.

Then open a terminal in the folder of the file and type what stands behind the `$`:

```text
$ python3 shop.py 1
customer 1 pays 59   walks: 1
customer 2 pays 59   walks: 1
the list says 49, customer 3 pays 59   walks: 1
note crossed out, customer 4 pays 49   walks: 2
```

The second customer costs no walk. The third pays the old price, because nobody crossed out the note. The fourth gets 49.

**Step 2: every note has an end.** The notepad becomes a class. Each note is stored with the second at which it stops counting. The clock is a variable that we move forward ourselves, so a minute passes at once.

```python
# Step 2: every note has an end
now = 0.0                               # our own clock in seconds, so that a minute takes no time

class Cache:
    def __init__(self, seconds): self.seconds, self.notes = seconds, {}
    def get(self, key):
        value, end = self.notes.get(key, (None, 0))
        return value if now < end else None
    def slip(self, key): return None    # step 4 fills this in
    def set(self, key, value, slip=None):
        self.notes[key] = (value, now + self.seconds)
        return "stored"
    def delete(self, key): self.notes.pop(key, None)

def read(cache, shoe, on_the_way=None):
    value = cache.get(shoe)             # look
    if value is None:
        slip = cache.slip(shoe)
        value = ask(shoe)               # ask
        if on_the_way: on_the_way()     # step 3 lets somebody in here
        result = cache.set(shoe, value, slip)                   # store
        if on_the_way: print(f"  Ana comes back with {value}: {result}")
    return value

def step2():
    global now
    cache = Cache(seconds=60)
    read(cache, 88121)
    write_list(88121, 49)               # and nobody crosses out the note
    for now in (1, 59, 60):
        print(f"second {now:2}: the list says 49, the customer pays {read(cache, 88121)}")
```

```text
$ python3 shop.py 2
second  1: the list says 49, the customer pays 59
second 59: the list says 49, the customer pays 59
second 60: the list says 49, the customer pays 49
```

Nobody crossed out anything, and after 60 s the price is right by itself. `slip` and `on_the_way` do nothing yet. The next steps need them. (If you type along, the last line is now `step2()`.)

<a id="by-21"></a>
## `BY-21` Break It, Then Repair It
<!-- Build Your Own |  | Force the late note with two threads, then refuse it with a slip -->
**Step 3: break it.** Two threads are two people who work at the same time. An `Event` is a flag on which one waits for the other. With two flags Ana always comes back too late, so the accident of Figure 3 happens in every run.

```python
# Step 3: force the race with two threads
def race(cache):
    global now
    has_read, has_deleted = threading.Event(), threading.Event()
    def pause():
        has_read.set()                  # Ana has 59 in her head
        has_deleted.wait()              # and is slow on the way back
    def clara():
        has_read.wait()
        write_list(88121, 49)           # first the list
        cache.delete(88121)             # then the note
        print("  Clara writes 49 into the list and finds no note to cross out")
        has_deleted.set()
    threads = [threading.Thread(target=read, args=(cache, 88121, pause)), threading.Thread(target=clara)]
    for t in threads: t.start()
    for t in threads: t.join()
    for now in (1, 59, 60):
        print(f"  second {now:2}: the customer pays {read(cache, 88121)}")

def step3(): race(Cache(seconds=60))
```

```text
$ python3 shop.py 3
  Clara writes 49 into the list and finds no note to cross out
  Ana comes back with 59: stored
  second  1: the customer pays 59
  second 59: the customer pays 59
  second 60: the customer pays 49
```

The list has said 49 since second 0, and customers pay 59 for a minute. Take away the expiry, and they pay it for ever.

**Step 4: the numbered slip.** `read` stays as it is. Only the notepad changes: it hands out a slip, wants to see it again before it accepts a note, and throws it away when a note is crossed out.

```python
# Step 4: a numbered slip for whoever goes to ask
class SlipCache(Cache):
    def __init__(self, seconds):
        super().__init__(seconds)
        self.slips, self.last = {}, 7000
    def slip(self, key):
        if key in self.slips: return None                       # somebody else is on the way
        self.last += 1
        self.slips[key] = self.last
        return self.last
    def set(self, key, value, slip=None):
        if slip is None or self.slips.get(key) != slip: return "refused"
        del self.slips[key]
        return super().set(key, value)
    def delete(self, key):
        super().delete(key)
        self.slips.pop(key, None)       # the slip goes with the note

def step4(): race(SlipCache(seconds=60))
```

```text
$ python3 shop.py 4
  Clara writes 49 into the list and finds no note to cross out
  Ana comes back with 59: refused
  second  1: the customer pays 49
  second 59: the customer pays 49
  second 60: the customer pays 49
```

Same people, same order, and the late note is refused. The customer of second 1 finds nothing, walks and brings 49.

<a id="by-22"></a>
## `BY-22` Measure It
<!-- Build Your Own |  | Hits and walks for four lives of a note, next to the formula -->
**Step 5.** 2,000 shoes, and 1,000 customers a second. A few shoes are asked for all the time and most of them rarely. How many customers still need a walk?

```python
# Step 5: measure hits and walks, 1,000 customers a second, 2,000 shoes
def step5():
    global now, walks
    db.executemany("INSERT OR REPLACE INTO shoe VALUES (?, 59)", ((n,) for n in range(1, 2001)))
    weight = [1 / n ** 0.8 for n in range(1, 2001)]             # shoe 1 is asked for most
    rate = [1000 * w / sum(weight) for w in weight]             # customers per second for each shoe
    print("notes live   hits      walks/s   formula")
    for seconds in (1, 10, 60, 600):
        random.seed(1)
        cache, reads = Cache(seconds), 1000 * max(120, 4 * seconds)
        cache.notes = {n: (59, random.uniform(0, seconds)) for n in range(1, 2001)}   # notes of every age
        for n, shoe in enumerate(random.choices(range(1, 2001), weight, k=reads)):
            now = n / 1000
            if n == reads // 2: walks = 0                       # the first half only warms the cache up
            read(cache, shoe)
        misses = walks / (reads / 2)
        formula = sum(r / (1 + r * seconds) for r in rate)      # one walk, then hits until the note ends
        print(f"{seconds:6} s   {100 * (1 - misses):6.2f} %  {1000 * misses:7.1f}  {formula:7.1f}")
```

The last lines of `shop.py`:

```python
if __name__ == "__main__":
    steps = {"1": step1, "2": step2, "3": step3, "4": step4, "5": step5}
    steps[sys.argv[1]]()                # the number behind "shop.py" in the terminal
```

```text
$ python3 shop.py 5
notes live   hits      walks/s   formula
     1 s    53.01 %    469.9    471.2
    10 s    85.89 %    141.1    141.6
    60 s    96.90 %     31.0     31.1
   600 s    99.67 %      3.3      3.3
```

The last column is the formula of [Expiry Time](#rw-06), added up over all shoes. It agrees with the count within half a percent, so the program does what the text says. From 1 s to 10 s the walks fall by 329 a second. From 60 s to 600 s they fall by only 28, and a wrong price lives ten times as long. The last step takes a few seconds, since it plays 40 minutes of customers.

The page's other programs print the tables and bytes of Levels 2 and 3: `python3 model.py`, `python3 stale_set.py` and `python3 wire.py` in the folder above, and `python3 mini_cache.py` next to `shop.py`.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Five tasks from easy to hard, with answers -->
1. **Easy.** In step 2, change `seconds=60` to `seconds=30`. What do the three lines print? Say it before you run it.
2. **Easy.** Another shop has 5,000 reads/s, and its database can do 400 loads/s. Which hit ratio does it need?
3. **Medium.** Ana takes slip 7001, and then goes home. What happens to the red shoe in step 4? Repair it.
4. **Medium.** Clara writes 49 onto the notepad instead of crossing out. Find an order of two changes in which the notepad ends up wrong.
5. **Hard.** The office gets a second list, which receives each change 20 ms later, and Ben reads from that one. Why does the slip not help? Write a notepad with `set(key, value, version)` that refuses his 59.

<details><summary>Answers</summary>

[build/answers.py](build/answers.py) runs the answers to 1, 3, 4 and 5. It borrows from `shop.py`, so the clock is called `shop.now` there.

1. `59`, `49`, `49`. At second 30 the note has ended, so the customer of second 59 causes a walk.
2. At most 400 of 5,000 may miss, 8 %. So it needs 92 % hits, and the alarm belongs on misses per second, well below 400.
3. The slip stays for ever. Each reader gets `None` from `slip`, walks, and is refused. The prices are right, but the red shoe has lost its cache. So a slip needs an end as well. Real cache programs do the same: `N30` in memcached, `PX 3000` in Redis.

   ```python
   class EndingSlips(SlipCache):
       ends = {}
       def slip(self, key):
           if shop.now >= self.ends.get(key, 0): self.slips.pop(key, None)   # the old slip has ended
           number = super().slip(key)
           if number: self.ends[key] = shop.now + 3                          # a new one counts for 3 s
           return number
   ```

   Four customers after Ana has gone home: `SlipCache` needs 4 walks, `EndingSlips` 2. The first one comes after 1 s, when the old slip still counts.
4. Clara writes 49 into the list and is held up. Her partner writes 45 into the list and 45 onto the notepad. Then Clara writes 49 onto the notepad. The list says 45, the notepad 49.
5. Ben starts *after* Clara has crossed out the note, so his slip is valid, and the old price is stored with full rights. What helps is a version with each note. Clara leaves a marker with version 8 and no price, and a lower version is refused.

   ```python
   class VersionCache:
       def __init__(self): self.notes = {}
       def set(self, key, value, version):
           if key in self.notes and self.notes[key][1] > version: return "refused"
           self.notes[key] = (value, version)
           return "stored"
   ```

   ```text
   second list still has 59, slip:    stored
   second list still has 59, version: refused
   second list has 49,       version: stored
   ```

</details>

Which sentences about caches sound right in a meeting, and are wrong?

# Reference
Mistakes, formulas and sources, to look up later.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look up | Seven sentences that sound right, and what is true -->
| What people say | What is true |
|---|---|
| "If the cache fails, we read from the database" | true for 12 readers of 100 at Maré. The others need an older copy or an error |
| "We delete after each write, so the cache is never wrong" | a reader who is on the way stores the old value after the delete |
| "98 % instead of 99 % is nearly the same" | it's twice the load on the database |
| "A longer expiry is always better" | for a popular key it adds almost no hits, and a wrong value lives longer |
| "Writing the new value into the cache is better than deleting" | two writers can arrive in two orders. Two deletes can't disagree |
| "A token makes the cache consistent" | not if misses are loaded from a replica that's behind, or if the delete is sent before the commit |
| "The cache makes the slowest requests fast" | the slowest 1 % are the misses, and they pay 0.5 ms more than without a cache |

<a id="rf-25"></a>
## `RF-25` Formulas & Glossary
<!-- Reference |  | The five formulas of this page, and the words that Level 1 didn't have -->
| Formula | With Maré's values |
|---|---|
| Mean time = h × hit + (1 - h) × miss | 0.99 × 0.25 + 0.01 × 2.0 = 0.2675 ms |
| Loads/s = reads/s × (1 - h) | 100,000 × 0.01 = 1,000 |
| Lowest hit ratio = 1 - limit / reads/s | 1 - 12,000 / 100,000 = 88 % |
| Hits of one key = rT / (1 + rT) | 600 / 601 = 99.83 % |
| Chance of a stale store = 1 - e^(-misses/s × window) | 1 - e^(-10 × 0.001) = 1.0 % |

| Term | Meaning |
|---|---|
| **TTL** | time to live, the expiry of a copy |
| **Commit** | the moment from which a change in the database is final and visible to others |
| **Stale** | out of date: a copy whose original has changed |
| **Lease, token** | a number given out with a miss. A store is accepted only with a valid one |
| **Primary, replica** | the server that takes the changes, and the one that receives them a little later |
| **RESP** | the text protocol of Redis and Valkey. Version 2 is the default, version 3 has its own sign for "nothing" |
| **Warm-up** | the time in which an empty cache fills |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Nishtala et al., "Scaling Memcache at Facebook", NSDI 2013 [link](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) | `read` |
| <a id="r2"></a>2 | Slack Engineering, "Slack's Incident on 2-22-22", 2022 [link](https://slack.engineering/slacks-incident-on-2-22-22/) | `read` |
| <a id="r3"></a>3 | Microsoft, "Cache-Aside pattern", Azure Architecture Center [link](https://learn.microsoft.com/en-us/azure/architecture/patterns/cache-aside) | `read` |
| <a id="r4"></a>4 | Redis documentation, `SET` (IFEQ since 8.4.0) [link](https://redis.io/docs/latest/commands/set/) | `read` |
| <a id="r5"></a>5 | Valkey documentation, `SET` (IFEQ since 8.1.0) [link](https://valkey.io/commands/set/) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17 documentation, 26.2 Log-Shipping Standby Servers [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r7"></a>7 | Robert Johnson, "More Details on Today's Outage", Facebook, 23 September 2010 [link](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/) | `read` |
| <a id="r8"></a>8 | memcached 1.6.47, `doc/protocol.txt`, meta commands [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/doc/protocol.txt) | `read` |
| <a id="r9"></a>9 | Redis documentation, "Redis serialization protocol specification" [link](https://redis.io/docs/latest/develop/reference/protocol-spec/) | `read` |
| <a id="r10"></a>10 | Redis 8.4.0, `redis.conf`: `save`, `maxmemory`, `maxmemory-policy` [link](https://raw.githubusercontent.com/redis/redis/8.4.0/redis.conf) | `read` |
| <a id="r11"></a>11 | memcached 1.6.47, `proto_parser.c`, meta get and meta delete [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/proto_parser.c) | `read` |
| <a id="r12"></a>12 | Redis documentation, "Redis replication" [link](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) | `read` |
