<!-- AD-07.80 | deep | M -->
# Eviction Policies (LRU, LFU, TTL)
`AD-07.80` [System Design](../../README.md) › Scaling & Caching › Cache Operations · about 69 minutes

A shelf is full, and one more book has to fit. Which one goes? Every computer that keeps copies of popular things at hand answers this question all day long, and the rule by which it answers is called an *eviction policy*. A good rule saves machines. A wrong one empties the shelf of everything people want. And at GitLab the work of throwing out set off traffic jams, in which about two million requests on every weekday waited longer than a second. [[6]](#r6) After this page you can choose a policy, say what it's worth in gigabytes, and build five of them yourself.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md). **Leads to**: [Distributed Caches](../distributed-caches/README.md), [Design an LRU Cache](../../../low-level-design/medium-problems/design-an-lru-cache/README.md), [Count-Min Sketch](../../../data-structures-algorithms/probabilistic-structures/count-min-sketch/README.md), [Page Cache](../../../operating-systems-virtualization/input-output/page-cache/README.md), [Buffer Pool](../../../data-storage/engine-internals/buffer-pool/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Shelf for Twenty Books</a></td><td>Why a small shelf saves most of the walks to the cellar</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Cousin's Afternoon</a></td><td>How one visitor empties a good shelf without doing anything wrong</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Strokes, Dots and a Tray</a></td><td>Three other rules, and what each of them gets wrong</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Shelf to Cache</a></td><td>Which part of a computer system is the shelf, the cellar and the rule</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Policies -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Policies</h3>
    <h8>The rules</h8></td>
    <td nowrap><code>PO-05</code></td><td><a href="#po-05">LRU & FIFO</a></td><td>The rule everybody starts with, and its even simpler neighbor</td></tr>
    <tr><td nowrap><code>PO-06</code></td><td><a href="#po-06">LFU & Aging</a></td><td>Counting reads, and why a count must be able to shrink</td></tr>
    <tr><td nowrap><code>PO-07</code></td><td><a href="#po-07">CLOCK (Second Chance)</a></td><td>Nearly LRU, for one bit per entry</td></tr>
    <tr><td nowrap><code>PO-08</code></td><td><a href="#po-08">Expiration vs Eviction</a></td><td>Too old and no space are two different reasons to leave</td></tr>
    <tr><td nowrap><code>PO-09</code></td><td><a href="#po-09">Worth of a Policy</a></td><td>The same hit ratio with 75, 79 or 86 GB</td></tr>
    <tr><td nowrap><code>PO-10</code></td><td><a href="#po-10">Settings & Choice</a></td><td>Which line in the configuration does what, and which one to take</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Under the Hood -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Under the Hood</h3>
    <h8>In slow motion</h8></td>
    <td nowrap><code>UN-11</code></td><td><a href="#un-11">Twelve Reads on Four Places</a></td><td>Which rule loses what, read by read, while an export and a campaign pass</td></tr>
    <tr><td nowrap><code>UN-12</code></td><td><a href="#un-12">List, Lock & One Bit</a></td><td>Why LRU turns every read into a write, and what that costs with eight threads</td></tr>
    <tr><td nowrap><code>UN-13</code></td><td><a href="#un-13">Scans, Shifts & Cycles</a></td><td>What an export and a new season cost each policy, and three ways to keep a scan out</td></tr>
    <tr><td nowrap><code>UN-14</code></td><td><a href="#un-14">24 Bits per Key</a></td><td>What Redis stores instead of a list, bit by bit, and why its LFU forgets too fast here</td></tr>
    <tr><td nowrap><code>UN-15</code></td><td><a href="#un-15">S3-FIFO, SIEVE & Admission</a></td><td>Why most newcomers should leave fast, and what traces of real caches say</td></tr>
    <tr><td nowrap><code>UN-16</code></td><td><a href="#un-16">Expired, but Still There</a></td><td>Who clears away what is too old, and what a full cache answers</td></tr>
    <!-- Measuring -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Measuring</h3>
    <h8>Your own reads</h8></td>
    <td nowrap><code>ME-17</code></td><td><a href="#me-17">Measuring Your Own Cache</a></td><td>How to find the right size and rule with a tenth of the data</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Four systems</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Atlas Computer, 1962</a></td><td>The first machine that had to choose, and how it did against people</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">GitLab, 2022</a></td><td>How throwing out a few megabytes stopped a server for seconds, every ten minutes</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Makeswift, 10 November 2025</a></td><td>A cache with an LRU policy that refused to store, and stopped an API for 82 minutes</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">PostgreSQL's Three Rules in 2005</a></td><td>Why a database changed its rule twice, for a patent and for a lock</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>On your computer</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Shelf in Five Steps</a></td><td>Five rules on the same 200 days, each with one new idea</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>An encyclopedia with 21 volumes on a shelf for 20</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>The bound, the dates, and SIEVE</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right, and what is true</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Five formulas with Maré's values, and the words that Level 1 didn't have</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bookshelf next to an armchair. No computer needed.

<a id="id-01"></a>
## `ID-01` Shelf for Twenty Books
<!-- The Idea | A scene | Why a small shelf saves most of the walks to the cellar -->
Henrik owns 400 books. They live in the cellar. Next to his armchair hangs a small shelf with room for twenty, and it's always full.

![Part of a bookshelf, seen from the front. About ten books of different sizes and colors stand close together and fill it from side to side](./figures/bookshelf.jpg)
*Figure 1: A full shelf. Whoever wants to put in one more book has to take one out first. Photo: Roman Eisele, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Part_of_a_bookshelf_containing_books_by_Aristotle_%281%29.jpg). Scaled down.*

Ten times a day he looks something up. If the book is on the shelf, he reaches out his hand. If not, he walks down to the cellar, brings it up, and one of the twenty has to go down in its place.

The shelf holds only one book in twenty, and it still saves most of the walks, because Henrik doesn't treat his books equally. Eight of his ten look-ups go to the same twelve favorites. The other two can be any book.

![Henrik stands next to a shelf with twenty books, twelve of them orange. On the right is the cellar with long rows of gray books. A dotted arrow leads there](./figures/shelf.svg)
*Figure 2: The question of this page. The new book has to stand somewhere, so one of the twenty must leave.*

Which one? If Henrik knew what he'll want next week, it would be easy: out goes the book that he needs last. Nobody knows that. So he needs a rule that guesses the future from the past. His first rule is the one most people would choose:

**Out goes the book that he hasn't touched for the longest time.**

With this rule he walks to the cellar 16 times in an ordinary week with its 70 look-ups. Most of those walks are for books that he seldom reads. The best rule of this page saves him three of the 16, and even somebody who knew the future would still walk 11 times.

<a id="id-02"></a>
## `ID-02` Cousin's Afternoon
<!-- The Idea |  | How one visitor empties a good shelf without doing anything wrong -->
One Sunday his cousin Liv comes to visit. She loves to leaf through books. She has twenty of them brought up, looks into each one once, puts it on the shelf and takes the next.

![Four pictures. At noon the shelf holds 12 favorites and 8 others. Liv leafs through books, and 5 favorites are left. In the evening all 20 books on the shelf are hers. The week after, Henrik walks to the cellar 27 times instead of 16](./figures/cousin.svg)
*Figure 3: Everybody kept to the rule, and the shelf is useless. In the evening it holds twenty books that nobody will ask for again.*

The rule did exactly what it says. Each of Liv's books had just been touched, and Henrik's favorites hadn't been touched since the morning. So the favorites left, one after the other. In the week after her visit he walks 27 times instead of 16.

The rule has confused two things: a book that was read *lately*, and a book that's read *often*.

<a id="id-03"></a>
## `ID-03` Strokes, Dots and a Tray
<!-- The Idea |  | Three other rules, and what each of them gets wrong -->
Henrik tries something else.

**Second rule: strokes.** Each time he reads a book, he makes a pencil stroke inside its cover. Out goes the book with the fewest strokes. Liv's books have one stroke each, so on her next visit they push out one another, and the favorites stay. Then Henrik takes up beekeeping. Twelve bee books become his new favorites, but the shelf is full of old ones with hundreds of strokes. One is the children's book that he read to his daughter every evening, years ago. In the first week he walks 46 times. The cure is an eraser: now and then he rubs out half of all strokes, so that old love fades.

**Third rule: paper dots.** Counting is a lot of work. So he only sticks a paper dot on the back of a book when he reads it, and if there is one already, he does nothing. When he needs a place, he goes along the shelf. A book with a dot may stay, but it loses the dot. The first book without one goes. Next time he continues from there.

**Fourth rule: a tray.** Two of the twenty places become a tray for newcomers. A book from the cellar lies there first. If two more newcomers arrive, it goes down again, and Henrik notes its title on a slip of paper. Only a book that he asks for *a second time*, while it's on the tray or on the slip, gets a place on the real shelf.

![On the left a shelf with paper dots on some books. A hand takes the dot off the first book, moves on, and finds the second one without a dot. On the right a tray with two books, a slip of paper with titles, and an arrow from the slip to the shelf](./figures/dots-tray.svg)
*Figure 4: The dots need almost no work while he reads. The tray keeps visitors like Liv away from the shelf.*

How good is each rule? Here are his walks to the cellar in one week, always for 70 look-ups. The program in "Build your own" counts them.

| Rule | Ordinary week | Week after Liv's visit | First week with the bees |
|---|---:|---:|---:|
| Longest untouched | 16 | **27** | 25 |
| Fewest strokes, never rubbed out | 13 | 14 | **46** |
| Fewest strokes, half rubbed out now and then | 13 | 14 | 38 |
| Paper dots | 15 | 25 | 25 |
| Tray for newcomers | 13 | 14 | 33 |

No row wins everywhere. Rules that keep Liv out are slow to let the bee books in, because at first both look the same: a book that nobody has asked for before.

One more thing has nothing to do with space. Three books on the shelf belong to the **library**, and each has a date on which it must go back. On that day it leaves, however often Henrik reads it and however empty the shelf is.

<a id="id-04"></a>
## `ID-04` From Shelf to Cache
<!-- The Idea |  | Which part of a computer system is the shelf, the cellar and the rule -->
A web shop has the same two places. Its **database** knows everything and is slow and busy, like the cellar. In front of it stands a **cache**, a memory that holds copies of the answers that people want most. Memory costs money, so it's often smaller than everything there is.

| Word | On Henrik's shelf | In plain words |
|---|---|---|
| **Cache** | the shelf | a small, fast place for copies |
| **Hit, miss** | the book is on the shelf, or it isn't | the cache has the answer, or the database must be asked |
| **Eviction** | a book goes down because its place is needed | something is thrown out for lack of space |
| **Policy** | his rule | how the cache chooses what to throw out |
| **LRU** | longest untouched | *least recently used* goes first |
| **LFU** | fewest strokes | *least frequently used* goes first |
| **Scan** | Liv's afternoon | somebody reads very many things, each of them once |
| **TTL** | the library's date | *time to live*: after this time the copy is no longer valid |

**Where the picture stops being true.** Henrik's strokes stay in the book, even in the cellar. A cache that throws something out usually forgets how often it was read. And Henrik is alone, while many programs read a cache at the same moment. If each of them had to move a book to the front of the shelf, they'd stand in line for the shelf. Level 3 measures that line.

**Where you've met it.** Your browser keeps pictures of the pages you visited and throws old ones out when its space is used up. Your phone closes apps that you haven't opened for a while when its memory runs short. Both follow a rule like Henrik's.

**In one breath**: a cache is a small shelf in front of a large cellar, and when it's full, something has to go. The usual rule throws out what nobody has touched for the longest time, and one visitor who leafs through everything once can ruin it. Better rules also ask how often something is wanted, or let newcomers wait on a tray until they're asked for a second time.

How does a program keep such a rule for millions of things, and how much is a better rule worth?

# Level 2: How it works
Henrik's shelf grows: 32 million places instead of twenty, and 100,000 look-ups a second instead of ten a day. A program can't walk along such a shelf and compare. It has to know at once who goes.

![The program asks a table whether the key is here. On a miss the database is asked, the answer is stored, the memory limit is checked, and the policy names the entry that has to go. The policy also hears about each read](./figures/parts.svg)
*Figure 5: The policy is a small part next to the table. It hears about every read, and it's asked only when the memory is full.*

The way of one read:

1. The program asks for a **key**, the name of what it wants: `sku:88121`, the red shoe. The **table** finds the **entry**, which is the key with its value, or finds nothing.
2. A hit is answered at once. On a miss the program loads the value from the database.
3. It stores the value in the cache. Is the memory now above its limit? Then the **policy** names a victim, and the cache deletes that entry.
4. In all cases the policy notes the read: a stroke, a dot, or a new place in a list.

Step 4 is the one that people forget. It happens on *every* read, step 3 only on a miss. So a policy has two prices: the misses that its bad guesses cause, and the work of its note-taking.

## Reference cache
The numbers come from Maré, an invented web shop. Its real cache is large enough for everything. This page asks what happens if it gets less.

| Parameter | Value | Origin |
|---|---|---|
| Everything there is | 40 M *fragments* (ready-made pieces of web pages, prices, texts) of 3 KB = 120 GB | set, calc |
| Memory on this page | 96 GB = 32 M places, unless a table says otherwise. That's 16 GB of the 32 GB in each of 6 servers. Names and bookkeeping, some dozens of bytes per entry, are left out | set, calc |
| Reads | 100,000/s. The fragment in place *n* of the popularity list gets 1 / n^0.8 times the reads of the first: number 2 gets 57 %, number 10 gets 16 %. A few get very many reads, and most get few (a *Zipf distribution*) | set |
| Average fragment | 100,000 / 40 M = 0.0025 reads/s, so once in 6.7 minutes | calc |
| Database | can load 12,000 fragments a second. So at least 88 of 100 reads must be hits | set, calc |
| Export | a program for a partner reads 5 M old product texts, each of them once, 5,000 a second for 17 minutes. Nobody else reads these | set |
| Model | [policies.c](policies.c) plays all this at 1/400: 100,000 fragments, 250 reads/s, 3 M reads. A fragment in the middle of the popularity list is read about as often as in the real shop | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The *hit ratio* is the share of reads that are hits.

<a id="po-05"></a>
## `PO-05` LRU & FIFO
<!-- Policies | The rules | The rule everybody starts with, and its even simpler neighbor -->
LRU is Henrik's first rule: out goes the entry that nobody has read for the longest time. It works because reads come in bursts. What was wanted a minute ago is likely to be wanted again.

To know who's next, LRU keeps all entries in a line. Every read moves its entry to the front. So the end of the line is always the one untouched for longest, and nobody has to search.

FIFO, *first in, first out*, leaves out the moving. New entries join at the front, the end goes, and reads change nothing. It's the cheapest rule there is, and it throws out a favorite just because it came early.

Many languages have LRU ready to use. This is Python's:

```python
# Python has an LRU cache in its standard library. Run: python3 library.py
from functools import lru_cache

@lru_cache(maxsize=4)                       # four places, as in the slow motion of Level 3
def price(sku):
    print("ask the database for", sku)      # only a miss gets here
    return 59

for sku in "C D A A B B x1 x2 x3 A B".split():
    price(sku)
print(price.cache_info())
```

```text
$ python3 library.py
ask the database for C
ask the database for D
ask the database for A
ask the database for B
ask the database for x1
ask the database for x2
ask the database for x3
ask the database for A
ask the database for B
CacheInfo(hits=2, misses=9, maxsize=4, currsize=4)
```

Eleven calls, two hits. The last two lines before the summary show Liv's afternoon in small: `A` and `B` had just been read twice, then three keys came that nobody wants again, and both are gone.

Use LRU if you know nothing about your reads. Use FIFO if everything fits nearly anyway, or if note-taking has to cost nothing.

<a id="po-06"></a>
## `PO-06` LFU & Aging
<!-- Policies |  | Counting reads, and why a count must be able to shrink -->
LFU is the rule with the strokes. Each entry has a counter, each read adds one, and the smallest counter goes. A scan can't hurt it much: keys that were read once push out one another.

Pure LFU has two faults:

- **It never forgets.** Yesterday's campaign has a million reads, today's has ten. So the counters must *age*. Either all of them are halved after a certain number of reads, or each one loses a point every few minutes, which is called *decay*. In Henrik's life halving brings the walks of a month later down from 34 a week to 13.
- **A newcomer is always the weakest.** It starts with one read and may be thrown out before its second. *Redis*, the most widely used program for shared caches, therefore starts its counters at 5 and not at 0. [[4]](#r4)

LFU fits when popularity changes slowly: product pages, thumbnails, fonts. It's wrong for news and sessions, where the newest is the most wanted.

<a id="po-07"></a>
## `PO-07` CLOCK (Second Chance)
<!-- Policies |  | Nearly LRU, for one bit per entry -->
CLOCK is the rule with the paper dots. All entries stand in a circle, and each has one *bit*, a switch that is 0 or 1. A hit sets the bit to 1, and if it's 1 already, nothing happens. When a place is needed, a hand goes round: it turns each 1 into 0 and stops at the first 0. That entry goes.

A bit says "read since the hand last came by". That's a rough form of "not read for long", so CLOCK behaves nearly like LRU, scans included. Its gain is the cheap hit. Nothing moves, so readers don't get in each other's way. That's why operating systems and databases like it: PostgreSQL's *clock sweep* is a CLOCK whose dot is a small counter. [[11]](#r11)

The hand needs no long walk on average. Each bit that it clears was set by a hit since its last visit, so all its extra steps together are at most as many as there were hits.

<a id="po-08"></a>
## `PO-08` Expiration vs Eviction
<!-- Policies |  | Too old and no space are two different reasons to leave -->
The library's date is a TTL. It answers another question than the policy does.

| | Expiration (TTL) | Eviction (policy) |
|---|---|---|
| Question | is this copy still *right*? | is this copy still *worth its place*? |
| When | at its time, also in an empty cache | only when the memory is full |
| Whom it hits | everybody, the most popular too | the ones the policy calls useless |
| If it's missing | wrong old values live on | the cache fills up, or refuses to store |

A cache needs both. A TTL alone doesn't keep the memory below its limit, since enough new keys can arrive before the old ones expire. A policy alone keeps a wrong price for as long as people ask for it.

TTLs do help against a full memory: what expires needn't be evicted. In a study of 153 cache clusters at Twitter more than half had an average TTL below one day. [[16]](#r16) If many copies are made at the same moment, give each a slightly different TTL (*jitter*), or they'll all be missing at the same moment too: [Cache Stampede](../cache-stampede/README.md).

<a id="po-09"></a>
## `PO-09` Worth of a Policy
<!-- Policies |  | The same hit ratio with 75, 79 or 86 GB -->
What does Maré gain by a better rule? All policies got the same 3 million reads, with memory from 6 to 108 GB. *Belady* is the rule that knows the future: out goes what's needed last. Nobody can build it. It shows how much is left to gain.

![Six rising curves of hit ratio against memory. Belady lies far above the others. LFU, LRU and FIFO follow in this order, and close in on each other toward 108 GB. A dashed line marks 88 percent](./figures/memory.svg)
*Figure 6: Follow the dashed line. LFU crosses it at 75 GB, LRU at 79 and FIFO at 86. An LFU that never forgets a count needs 71. Simulated by [policies.c](policies.c), dots are computed points.*

```text
$ python3 runc.py policies.c hits
hit ratio in %, start empty, reads 2,000,001 to 3,000,000
memory         Belady   LFU all       LFU   S3-FIFO     SIEVE Redis LFU     CLOCK       LRU Redis LRU      FIFO
   6 GB   5%      59.6      50.4      46.0      47.2      47.2      39.9      38.1      36.9      36.8      33.3   (decay 60: 46.7)
  12 GB  10%      69.1      59.2      54.6      55.6      55.4      48.6      48.1      46.9      46.7      42.8   (decay 60: 55.2)
  24 GB  20%      79.2      69.2      65.0      65.6      65.2      58.9      60.3      59.2      59.0      54.9   (decay 60: 65.4)
  48 GB  40%      89.4      80.6      77.8      77.9      77.8      72.7      75.3      74.5      74.4      70.6   (decay 60: 77.6)
  72 GB  60%      95.0      88.2      86.9      86.9      86.9      83.1      85.6      85.2      85.1      82.1   (decay 60: 86.3)
  80 GB  67%      96.2      90.4      89.5      89.5      89.5      86.2      88.5      88.2      88.0      85.5   (decay 60: 88.8)
  84 GB  70%      96.8      91.4      90.7      90.7      90.7      87.8      89.9      89.6      89.4      87.1   (decay 60: 90.1)
  96 GB  80%      98.1      94.4      94.1      94.1      94.1      92.0      93.6      93.5      93.3      91.7   (decay 60: 93.5)
 108 GB  90%      99.3      97.3      97.2      97.2      97.2      96.1      97.0      97.0      96.9      96.3   (decay 60: 96.8)
GB for 88%         45        71        75        75        75        85        79        79        80        86   (decay 60: 77)
the 50,000 most popular carry 85.8 % of all reads
LRU at 96 GB by formula: 93.5 %, and an entry that nobody reads again leaves after 27 minutes
```

"LFU" forgets the count of an entry that it throws out, like most caches. "LFU all" keeps the counts of everything it ever saw, like the strokes in Henrik's books. CLOCK is the rule with the dots. S3-FIFO is a tray with a slip of paper. SIEVE is the dots, except that a survivor stays where it stands. And "Redis" stands for the two approximations that Redis uses. Level 3 explains all four. Four things to read from the table:

- **In gigabytes**: for the 88 % that the database needs, LFU, S3-FIFO and SIEVE want 75 GB, LRU 79 and FIFO 86. "LFU all" needs only 71. Its counts for all 40 M fragments take 0.3 GB at 8 B each, and they save 4.
- **In database work**: at 96 GB LRU finds 93.5 % and LFU 94.1 %. That sounds like nothing. The misses are 6,500 and 5,900 a second, so the database does 9 % less.
- **More memory helps more than any rule.** From 72 to 84 GB LRU gains 4.4 points. From LRU to LFU at 72 GB it's 1.7.
- **A good rule with a wrong setting is a bad rule.** The LFU of Redis needs 85 GB with its default decay, more than LRU. With a slower decay (60) it needs 77.

One value by hand. If a cache always held the 50,000 most popular of the 100,000 fragments, its hit ratio would be their share of all reads. The first gets 1 part, the second 1 / 2^0.8 = 0.57, the third 0.42, and so on. Added up to place n that's close to 5 × n^0.2 - 4.44, a known approximation of this sum. So 50,000 places have 39.1 parts of 45.6, and that's 85.8 % at 60 GB. "LFU all" comes near this value, since that's what it tries to do: at 48 GB it has 80.6 %, at 72 GB 88.2 %. With all 40 M fragments instead of 100,000 the same sum gives 86.7 %, so the small model is about one point too low there. At 96 GB it's 0.3 points.

These reads are drawn by dice, and their popularity never changes. That's LFU's favorite weather. And no copy in the model expires. In the real shop expired and deleted copies cost up to 1,000 loads a second more ([Cache-Aside](../../caching-strategies/cache-aside/README.md)), whatever the policy is. So 88 % is the edge, and a plan needs at least 89. For your own system only your own reads count ([Measuring Your Own Cache](#me-17)).

<a id="po-10"></a>
## `PO-10` Settings & Choice
<!-- Policies |  | Which line in the configuration does what, and which one to take -->
In Redis two lines decide everything. Without the first there's no limit, and without the second a full cache refuses to store: the default policy is `noeviction`. [[3]](#r3)[[4]](#r4)

```text
maxmemory 16gb                  # on each of the 6 servers, which have 32 GB. The default is 0: no limit on a 64-bit system
maxmemory-policy allkeys-lru    # who goes. The default is noeviction
maxmemory-samples 5             # how many entries are compared (default)
lfu-decay-time 1                # only for LFU: minutes until a counter loses one point (default)
```

| Policy in Redis | Who may be thrown out | Take it when |
|---|---|---|
| `noeviction` | nobody. Commands that store get an error, reads still work | it isn't a cache: jobs, locks, sessions that must not vanish |
| `allkeys-lru` | any key, the longest unread first | you know little about your reads. The manual's own advice |
| `allkeys-lfu` | any key, the seldom read first | popularity is stable, and you've measured a fitting `lfu-decay-time` ([24 Bits per Key](#un-14)). With the default it's no protection against scans |
| `allkeys-lrm` | any key, the longest *unchanged* first (since 8.6) | what's no longer updated is no longer interesting |
| `allkeys-random` | any key, by chance | all keys are equally popular, or read in a circle |
| `volatile-lru`, `-lfu`, `-lrm`, `-random` | only keys that have a TTL | a cache and permanent data share one server. Two servers are better |
| `volatile-ttl` | only keys with a TTL, the soonest to expire first | your TTLs say how useful a copy is |

Sources for the table: [[3]](#r3)

- **A trap**: if no key has a TTL, each `volatile-` policy behaves like `noeviction`. [[3]](#r3) A forgotten TTL is enough to turn a cache into one that refuses to store.
- **Leave room.** Redis can send every change to a *replica*, a second server with the same content, and write it to a log on disk, to have it after a restart. The memory in which these changes wait isn't counted in `maxmemory`. [[3]](#r3) The process needs more than the limit says.
- **memcached**, the other well-known cache program, has no such choice. It splits its LRU into parts and moves entries between them, and [Scans, Shifts & Cycles](#un-13) shows why.

**`Decision`** for Maré with 96 GB: `allkeys-lru`, *and* the export reads around the cache, from a copy of the database.

- **On quiet days** LRU leaves 6,500 loads a second for a database that can do 12,000. The LFU of Redis with a slow decay (60) leaves as many, needs a setting that somebody has to measure, and learns a new season a little later.
- **During an export through the cache** that LFU is better: the shop's own misses rise to 8,400 a second instead of 11,300. But the export's 5,000 loads come on top, and both sums are above 12,000. So the export has to stay outside anyway ([Scans, Shifts & Cycles](#un-13)).
- **Around the cache isn't enough.** 6,500 + 5,000 = 11,500 loads would still go to the same database, and the expired copies add up to 1,000. So the export needs a copy of the database, or more time: at 2,000 a second it takes 42 minutes.

The decision has limits. This is where it loses:

| If this happens | LRU | What to do instead |
|---|---|---|
| Memory shrinks to 80 GB, because one of the six servers is gone | the LRU of Redis finds 88.0 %. That's 12,000 loads/s, exactly the limit, and the expired copies come on top. The slow LFU isn't much better: 88.8 %, 11,200 | more memory, not another rule. Each server has 32 GB. With 24 of them for the cache, the five that are left still have room for all 120. The first minutes after the loss are worse still: [Distributed Caches](../distributed-caches/README.md) |
| Scans that you can't send elsewhere, and a popularity that hardly changes | the favorites leave, as after Liv's visit | `allkeys-lfu` with a measured decay, or a cache program with one of the [young rules](#un-15) |
| The same keys in a circle, a little more than fit | finds nothing | `allkeys-random`, or room for the whole circle |
| Half of all reads move to other keys in one moment | about 17,500 loads/s at first | no rule helps. Load the new favorites before the campaign, and limit the loads: [Cache Stampede](../cache-stampede/README.md) |

And if everything fits, the policy is only a safety net. That's Maré's real cluster, with 24 GB on each server. [Distributed Caches](../distributed-caches/README.md) writes `allkeys-lfu` there. While nothing is evicted, that costs no hits, and it lets `redis-cli --hotkeys` find the most popular keys.

A policy is a guess, and a guess can be watched. What do the three rules do, read by read?

# Level 3: Under the hood
Twelve reads in slow motion, the lock behind every hit, 24 bits, and four real systems.

The people of the shelf are still here. Liv's twenty books are an export, the bee books are a campaign that starts at noon, and one of Henrik's favorites is `sku:88121`, the red shoe.

| What only this level needs | Value | Origin |
|---|---|---|
| Computer of the measurement | Apple M1 Max, 8 fast cores, [bench.c](bench.c) | measured |
| Redis | 8.12.2, one thread runs all commands | set |
| Last place at 96 GB | fragment number 32 M of the popularity list, read once in 27 minutes | calc |
| Database | PostgreSQL 17, pages of 8 KB | set |

The third row by hand: the first fragment gets 620 reads/s, number 32 M gets 620 / 32,000,000^0.8 = 0.00061. That's one read in 1,630 s.

<a id="un-11"></a>
## `UN-11` Twelve Reads on Four Places
<!-- Under the Hood | In slow motion | Which rule loses what, read by read, while an export and a campaign pass -->
Four places, twelve reads, three rules. A is the red shoe and B another popular product. Each of them has just been read twice. C and D were read once. Then three things happen within 60 ms that a cache meets every day: an export passes, shoppers come back for the favorites, and a campaign begins.

Two of the rules you know. This LFU keeps its strokes even for keys that have left, as Henrik does. The third, *SIEVE*, is a younger relative of the paper dots. Newcomers join on the right, and nobody ever moves. A hand walks from left to right, takes dots off, throws out the first entry without one, and waits there until the next time.

![Slow motion in twelve steps with three rows of four places, for LRU, LFU and SIEVE. LRU loses A and B to the export. LFU keeps them, but lets the campaign's keys push out one another. SIEVE keeps A and B and stumbles over the last read](./figures/twelve.svg)
*Figure 7: No row wins everywhere. LRU loses to the export, LFU loses to the campaign, and SIEVE loses once at the end. The states come from [twelve.py](twelve.py).*

The same steps as a table. `+` is a hit and `-` a miss, and the four places stand as they are *after* the read. The leftmost is the next to go for LRU and LFU. `A:3` means three strokes, `A*` a dot, and `^` is where the hand of SIEVE waits.

```text
$ python3 twelve.py
   ms read  LRU               LFU                   SIEVE
              C D A B           C:1 D:1 A:2 B:2       ^C D A* B*
  0.0 x1    - D A B x1        - D:1 x1:1 A:2 B:2    - ^D A* B* x1
  0.2 x2    - A B x1 x2       - x1:1 x2:1 A:2 B:2   - ^A* B* x1 x2
  0.4 x3    - B x1 x2 x3      - x2:1 x3:1 A:2 B:2   - A B ^x2 x3
  3.0 A     - x1 x2 x3 A      + x2:1 x3:1 B:2 A:3   + A* B ^x2 x3
  7.0 B     - x2 x3 A B       + x2:1 x3:1 A:3 B:3   + A* B* ^x2 x3
 20.0 E     - x3 A B E        - x3:1 E:1 A:3 B:3    - A* B* ^x3 E
 26.0 F     - A B E F         - E:1 F:1 A:3 B:3     - A* B* ^E F
 31.0 E     + A B F E         + F:1 E:2 A:3 B:3     + A* B* ^E* F
 38.0 G     - B F E G         - G:1 E:2 A:3 B:3     - ^A* B* E G
 44.0 F     + B E G F         - E:2 F:2 A:3 B:3     - A B ^G F
 52.0 G     + B E F G         - F:2 G:2 A:3 B:3     + A B ^G* F
 59.0 E     + B F G E         - G:2 A:3 B:3 E:3     - ^A B G E
hits        4                 3                     4
who knows the future finds 6, an LFU that forgets the counts of evicted keys 4
```

- **0.0 to 0.4 ms, the export.** LRU lets go of C and D, which is right, and then of A. The three export keys stand behind A only because they came later. LFU and SIEVE sacrifice an export key instead: one has only one stroke, the other has no dot.
- **3.0 and 7.0 ms, two shoppers.** For LRU both reads are misses, and the last export key leaves only with the second read of the campaign. This is Henrik's week after the visit.
- **20 to 59 ms, the campaign.** E, F and G are read again and again. LRU has them all from the second read on. LFU holds A and B with three strokes each, so the three new keys fight for two places: G pushes out F, F pushes out G. This is Henrik's first week with the bees.
- **38 and 44 ms, the hand of SIEVE.** At 38 ms the hand passes E, takes its dot off, and throws out F, the next one without a dot. At 44 ms F is back and needs a place. The hand takes the dots off A and B and meets E, whose dot is gone. So E leaves, 15 ms before it's wanted again.

**Belady** finds 6. That's easy to check: x1, x2, x3, E, F and G are read for the first time here, and no cache can have what was never read. 12 - 6 = 6. An LFU that forgets the counts of evicted keys finds 4 here, one more than the one with the good memory. That's luck: F and G come back with one stroke each, push out one another, and leave E in peace. Belady's rule is from 1966, and it's a yardstick, not a program. [[1]](#r1) It needs the end of the story before the story begins.

So each of the three rules is a guess about the same sentence, "this will be wanted again". LRU believes the last read, LFU believes the number of reads, SIEVE believes one second read.

<a id="un-12"></a>
## `UN-12` List, Lock & One Bit
<!-- Under the Hood | What it costs | Why LRU turns every read into a write, and what that costs with eight threads -->
Henrik puts a book back at the front with one movement. A program has to change six notes for it, and nobody else may touch the list meanwhile.

The list is *doubly linked*: each entry knows the one before it and the one behind it. Such a note is a *pointer*, the memory address of the other entry, 8 bytes long. The table finds the entry at once, and thanks to the two pointers it can be taken out without a walk along the list.

![Two rows of entries with arrows in both directions between neighbors. In the first row 88121 stands third behind 4711 and 990. In the second it stands first, and six arrows are orange and numbered](./figures/list.svg)
*Figure 8: One hit on the red shoe, six pointers written: 1 and 2 close the gap that it leaves, 3 and 4 are its own, 5 and 6 tell its new neighbors.*

A processor has several *cores* that calculate at the same time, and a program uses them with *threads*, workers that share one memory. When such a worker writes to something shared, it needs a *lock*, a sign on the door that says "one at a time". Two threads that change the same pointers at once would tear the list apart. So all hits of all threads stand in one line, although they only want to read. The measurement shows the price. It covers only what the policy adds to a hit, without the search in the table:

```text
$ python3 runc.py bench.c
threads   LRU, ns a hit   M hits/s   LRU, first hit only, M hits/s   one bit, M hits/s
      1              14         72                             531                 676
      2              72         28                             407                1175
      4             242         17                             367                1616
      8             883          9                             273                2268
```

![Three curves on a logarithmic axis. Hits per second with one bit rise from 1 to 8 threads. LRU that moves on every hit falls from 72 to 9 million](./figures/threads.svg)
*Figure 9: With LRU each thread that joins makes the whole computer slower. With one bit it helps. Measured on an Apple M1 Max by [bench.c](bench.c), every key in the cache, the best of five runs.*

- **Alone, LRU is cheap.** One thread needs about a hundredth of a microsecond for the lock and the six pointers.
- **Eight threads together do fewer hits than one.** Each core works on its own fast copy of a piece of memory, and only one core may have a copy that it writes to. So the lock and the front of the list travel from core to core, at every single hit.
- **The bit gets faster with threads**, because after the first hit nobody writes any more. The bit is already 1, so all cores can keep their own copy of it. That's the "if there's a dot already, he does nothing" of Level 1.
- **The middle column** moves an entry only at its first hit. It's much faster, but it still falls with more threads: the 100,000 first hits wait for the lock, and that's most of the time of the run. memcached has done something like it early on: at most one move in 60 seconds per entry. Its authors write that before their new LRU it was hard to use more than eight threads. [[19]](#r19)

Does this matter for Maré? Its 100,000 reads/s are spread over six servers, and Redis runs commands in one thread, so there is no line. It matters in a cache *inside* a program, in a database's page cache, in an operating system: places with millions of hits a second from many threads.

What each policy keeps and does, with 32 M entries:

| Policy | Kept per entry | For 32 M entries | Work of a hit | Work of a miss |
|---|---|---:|---|---|
| FIFO | place in a ring | 0 extra | nothing | take the oldest |
| CLOCK | 1 bit, and a place in the ring | 4 MB | set a bit, if it's 0 | the hand goes on to the next 0 |
| SIEVE | 1 bit and 2 pointers | 516 MB | set a bit, if it's 0 | the hand goes on to the next 0 |
| S3-FIFO | 2 bits, and 8 B for each key that left lately | 238 MB | add 1, up to 3 | look at the oldest in one of two queues |
| Redis, LRU or LFU | 24 bits | 96 MB | write the 24 bits | compare 5 at random |
| LRU | 2 pointers | 512 MB | lock, 6 pointers | take the last |
| LFU, exact, forgets | a count and a place in a *heap*, a tree with the smallest on top: 16 B | 512 MB | up to 25 steps in the tree | take the top, 25 steps |

(**calc**: 32 M × 16 B = 512 MB, 32 M / 8 = 4 MB, 2^25 = 33.6 M. S3-FIFO: 8 MB of bits plus 8 B for 0.9 × 32 M keys, a 4-byte hash and a 4-byte time as its paper proposes, [[14]](#r14) with ring buffers and not lists.)

At 3 KB per fragment 512 MB is half a percent of the memory, and nobody cares. At 100 B per entry the two pointers cost 16 %, and a policy without them wins before its first good guess.

<a id="un-13"></a>
## `UN-13` Scans, Shifts & Cycles
<!-- Under the Hood | What breaks it | What an export and a new season cost each policy, and three ways to keep a scan out -->
Now Liv's afternoon at full size. The export asks for 5 M old product texts through the cache, 5,000 a second for 17 minutes. The graph shows only what the *shop's own* reads lose by it.

![Curves of misses per second against minutes. While the export runs, LRU climbs from 6,400 to over 11,000 and needs half an hour to come back. The LFU of Redis with its default setting climbs higher. The exact LFU stays flat](./figures/export.svg)
*Figure 10: The export is over after 17 minutes, but LRU's damage lasts more than twice as long. Memory 96 GB, computed by [policies.c](policies.c).*

<details>
<summary>The numbers, one row for each 200 seconds</summary>

```text
$ python3 runc.py policies.c export
misses/s of the shop's own reads, memory 96 GB. The export runs from minute 0 to 17
minute    LFU all       LFU   S3-FIFO     SIEVE     CLOCK       LRU      FIFO Redis LFU  decay 60
  -3         5568      5960      5916      5960      6310      6338      8376      7974      6598
   0         5640      6042      5926      6042      6324      6496      8150      8122      6516
   3         5676      6132      6342      6132      6746      6902      8482      8734      6996
   7         5450      5912      6864      5912      7600      7768      9518     10090      7508
  10         5604      5790      7552      5790      8668      8918     10356     11232      8050
  13         5536      5982      7448      5982      9768      9910     13050     12048      8386
  17         5562      6000      7188      6000     10208     10898     15114     12652      8392
  20         5540      5906      7080      5906     10086     11312     15046     12496      8030
  23         5588      6148      6762      6148      9148     10182     14432     11880      7522
  27         5612      5846      6524      5846      9036     10080     14530     11798      7608
  30         5606      5850      6268      5850      8116      9024     14068     11312      7258
  33         5474      5924      5916      5924      7626      8482     13756     10830      6876
  37         5542      5948      5806      5948      7086      7840     13360     10594      6844
  40         5452      5758      5774      5758      6568      7252     11776     10392      6752
  43         5718      5872      6046      5872      6358      6796     10962     10308      6678
  47         5470      5716      5736      5716      6146      6380      9892     10024      6508
  50         5650      6026      5966      6026      6422      6600      9762      9868      6664
  53         5492      5794      5826      5794      6150      6362      9634      9528      6478
  57         5604      5942      5908      5942      6390      6462      9182      9708      6656
  60         5550      5854      5816      5854      6416      6458      9028      9348      6470
  63         5316      5860      5726      5860      6376      6418      8582      9342      6460
  67         5646      5978      5830      5978      6398      6412      8806      9394      6360
```

</details>

- **LRU and CLOCK** nearly double their misses, to 11,300 and 10,200 a second. After an hour they're back at their old value.
- **FIFO** gets worst, 15,100. It throws out old entries, and the favorites are old.
- **S3-FIFO** rises by a quarter. Its small queue catches the export, but the queue is also where the shop's own seldom-read fragments wait for their second read, and now they wait a shorter time.
- **LFU and SIEVE** notice nothing. Until the hand has gone round once, they even make the same choices: both throw out the oldest of the entries that were read only once.
- **The LFU of Redis** is another matter. With its default setting it reaches 12,700, more than LRU. With a slow decay (last column) it's 8,400. The next topic shows why. Who writes `allkeys-lfu` into the configuration and nothing else has no protection against scans.

And the database? It also loads the export's own 5,000 fragments a second. With LRU that makes 11,300 + 5,000 = 16,300, and it can do 12,000. Even the slow LFU of Redis makes 13,400. The exact LFU, which Redis doesn't have, would come to about 11,000, and the 1,000 loads for expired copies fill the rest. So the policy isn't the cure. **A scan shouldn't store anything**: the export reads past the cache, and the shop's misses stay at 6,500. And it shouldn't use the same database either, since 6,500 + 5,000 = 11,500 is nearly all that it can do. A copy of the database is the right place for it.

**The shift** is Henrik's new hobby. A new season begins, and half of all reads move to 5,000 other fragments of the model. Now it's bad to be stubborn:

![Curves of misses per second against minutes since the change. All jump. LRU, S3-FIFO and the slow LFU of Redis are back within ten to fifteen minutes. The exact LFU stays near 9,700 for the whole hour](./figures/shift.svg)
*Figure 11: Whoever ignored the export most stubbornly is the slowest to learn. LRU is back after 10 minutes, the exact LFU isn't after an hour. Memory 96 GB, computed by [policies.c](policies.c).*

<details>
<summary>The numbers of the shift</summary>

```text
$ python3 runc.py policies.c shift
misses/s of the shop's own reads, memory 96 GB. At minute 0 half of all reads move to other fragments
minute    LFU all       LFU   S3-FIFO     SIEVE     CLOCK       LRU      FIFO Redis LFU  decay 60
  -3         5568      5960      5916      5960      6310      6338      8376      7974      6598
   0         5640      6042      5926      6042      6324      6496      8150      8122      6516
   3         7576     10388      7638     10388      8212      8356      9984      9778      8742
   7         5848      9784      5924      9784      6534      6716      8498      8246      6962
  10         5596      9662      5834      9036      6490      6656      8174      8242      6724
  13         5526      9712      5952      7530      6404      6574      8248      8096      7040
  17         5516      9784      5702      7090      6356      6556      8098      7930      6670
  20         5502      9876      5808      6962      6484      6510      7958      7790      6580
  23         5482      9910      5700      6984      6094      6270      7516      7952      6438
  27         5560      9816      5926      6748      6558      6628      7838      8150      6678
  30         5522      9734      5850      6654      6260      6336      7608      7924      6544
  33         5416      9754      5880      6698      6360      6416      7944      7784      6462
  37         5490      9852      5712      6754      6324      6438      7924      7944      6658
  40         5354      9564      5680      6476      6352      6388      8384      7898      6450
  43         5668      9628      5926      6626      6408      6504      8572      7920      6536
  47         5380      9534      5682      6490      6290      6380      8318      8096      6360
  50         5580      9604      5874      6686      6448      6600      8504      8006      6492
  53         5430      9510      5732      6518      6190      6362      8412      7702      6360
  57         5506      9724      5914      6702      6374      6462      8770      8032      6392
  60         5488      9494      5754      6614      6382      6458      8516      8104      6442
  63         5272      9428      5676      6466      6376      6418      8490      7836      6328
  67         5602      9616      5850      6068      6458      6412      9598      7990      6452
at once     14051     13290     15734     13290     17919     17478     17942     18642     17965
```

</details>

**The first seconds** can't be seen in the graph, because each point is a mean of 200 s. The last line of the numbers shows them. At the moment of the change every rule misses more than the database can load, LRU 17,500 a second. By hand: LRU has about 78 % of the fragments that suddenly become popular. So 22 or 23 of 100 of those 50,000 reads miss, 11,300 a second, and about 6,100 of the other reads, together 17,400. The most popular ones are back after their first miss, and after roughly ten seconds LRU is below 12,000 again. No policy prevents this peak, since none knows today what's wanted tomorrow. Had the new favorites never been read before, all 50,000 would miss.

The exact LFU isn't stuck because of the old favorites alone. A new favorite comes in with one read, while everybody else has two or more, so it's the first to go. When it's wanted again, this LFU has forgotten that it was ever here, and it starts at one again. Two things help. *Aging* lowers the old counts. And *remembering* lets newcomers collect their reads: S3-FIFO with its list of names that left is back after 7 minutes, "LFU all" after 10. SIEVE makes the same choices as LFU at first, and recovers when its hand has gone round and has taken the old dots.

**Keeping scans out.** The systems that can't ask their callers to read around them have built it in. Three ways:

![A list of eight pages. The left five eighths are the young part, the right three eighths the old part. A page of a scan enters at the start of the old part and leaves at the end. A page that's read again after a second moves to the front of the young part](./figures/innodb.svg)
*Figure 12: InnoDB's list has a door in the middle. A page of a scan passes only through the last three eighths.*

- **A door in the middle: MySQL's InnoDB.** New pages enter at 3/8 from the end of the list. A read moves a page to the front only if its first read was more than 1,000 ms ago, since a scan touches the same page several times in quick succession. The two settings are `innodb_old_blocks_pct` (37) and `innodb_old_blocks_time` (1000). [[9]](#r9)
- **A tray of its own: PostgreSQL.** A sequential scan of a table larger than a quarter of the buffer memory gets a ring of 256 KB, 32 pages, and uses these again and again. [[11]](#r11)[[22]](#r22) Liv gets a small table of her own.
- **Four lists: memcached.** New entries enter HOT. Whoever was read at least twice goes on to WARM, everybody else to COLD, and COLD is where evictions happen. With an extra option, entries with a very short TTL wait in a fourth list, TEMP. A background thread does the moving, so most reads need no lock at all. There's one such set of lists for each *slab class*, the entries of about the same size. So an entry only competes with entries of its size. [[10]](#r10)[[19]](#r19)

**The cycle** is the scan's cousin that comes again every day: a job that reads the same table from front to back, over and over. If the table is one entry larger than the cache, LRU finds *nothing*. It always throws out exactly the entry that comes next. The more regular the reads, the worse its guess, and even dice do better. "Break It" measures it with an encyclopedia.

<a id="un-14"></a>
## `UN-14` 24 Bits per Key
<!-- Under the Hood | Payload | What Redis stores instead of a list, bit by bit, and why its LFU forgets too fast here -->
Redis has no list. It has 24 bits per key and a pair of dice. When it needs memory, it picks five keys at random and compares them. The good candidates stay in a *pool* of 16, so that a very old key found earlier isn't forgotten, and the best of the pool goes. [[5]](#r5) The manual calls it "approximated".

![Two bars of 24 bits. In the first all 24 hold seconds. In the second 16 hold minutes and 8 a counter](./figures/bits.svg)
*Figure 13: The same three bytes, read in two ways. The policy decides which.*

The approximation costs nearly nothing: in the table of [Worth of a Policy](#po-09) "Redis LRU" stays within 0.2 points of the real one. With LFU it's another story, and the story is in the 8 bits of the counter.

```text
$ python3 counter.py
reads      counter (mean of 9 runs)   redis.conf
      100            9                        10
    1,000           19                        18
  100,000          145                       142
1,000,000          255                       255
full (255) after about 311,500 reads without decay

reads/s      counter that decay of 1 a minute holds
620      hottest fragment   255
10       popular price      65
0.0025   average fragment   0 or 1: read once in 6.7 minutes, minus 1 each minute
all keys above 42 reads/s show 255

noon of 23 December 2026 = 1798027200 s = minute 29967120
LRU field  001010111011011111000000 = 0x2bb7c0, starts again after 194 days
LFU field  010000110001000001000001 = 0x431041 = minute 0x4310, counter 65, starts again after 45.5 days

the answer of a full cache that may not evict, 58 bytes: b"-OOM command not allowed when used memory > 'maxmemory'.\r\n"
```

**Counting to a million with 8 bits.** A counter of 8 bits ends at 255. So it doesn't count each read. From the start value 5 on, a read raises it only with the chance 1 / ((counter - 5) × 10 + 1): the first read always, the next one with 1/11, then 1/21. By hand, the way from 5 to 142 takes 137 + 10 × 137 × 136 / 2 = 93,297 reads, and `redis.conf` says 142 for 100,000. [[4]](#r4) The last rows of the first table show the edge: it's full after about 311,500 reads, and all larger numbers look the same.

**Forgetting.** The other 16 bits hold the minute in which the counter was last looked after. If `lfu-decay-time` is 1, each minute since then costs one point. And when a key is evicted, its 24 bits go with it. Redis keeps no slip of paper: a key that comes back starts at 5 again, however popular it was. [[5]](#r5)

**Why the default hurts Maré.** An average fragment is read once in 6.7 minutes. It gains at most one point per read and loses 6 or 7 until the next. Its counter is 0 or 1, and so is that of every other fragment in the lower half of the list. LFU then compares zeros with zeros, which is throwing dice. That's why Redis LFU found 92.0 % at 96 GB and LRU 93.5 %. With `lfu-decay-time 60` it's 93.5 % too, and at 72 GB it beats LRU by a point.

**Why it's weak against scans.** Each key of the export starts at 5, to have a chance. With the default decay most of the shop's seldom-read fragments stand at 0 or 1, so the newcomers look *better* than the residents. With the slow decay they look the same as a fragment that waits for its second read, and dice decide between them. The exact LFU gives a newcomer 1, less than nearly everybody else has.

**The rule for the setting**: the last entry that fits should be read at least once or twice per decay step. At Maré that entry is read every 27 minutes, so a step should be 27 to 60 minutes. The price stands on the other side: a key that's read every half hour then never loses a point, because each read starts the clock again. That's nearly no aging, and after a shift this LFU is behind LRU for a while (Figure 11). So measure a new value on days when something changes, too.

The last line of the output is the other end of the story. It's what a program gets when Redis is full and may not evict: 58 bytes that begin with a minus, the sign for an error in its protocol. [[20]](#r20)

- **The clocks run over.** 24 bits of seconds start again after 194 days, 16 bits of minutes after 45.5. A key untouched for 46 days can look fresh. For a cache this is harmless.
- **See it yourself**: `OBJECT IDLETIME key` with an LRU policy, `OBJECT FREQ key` with an LFU policy. Each works only with its own kind, since the bits are the same.

<a id="un-15"></a>
## `UN-15` S3-FIFO, SIEVE & Admission
<!-- Under the Hood | Young rules | Why most newcomers should leave fast, and what traces of real caches say -->
Henrik's tray rests on an observation: most books that he fetches, he needs only once. In the caches of large companies it's the same. A study of 6,594 traces, records of real reads, found that in a stretch which covers a tenth of all keys, 72 % of the keys are read exactly once (the median of the traces). [[14]](#r14) LRU gives each of them the whole way from the front to the end of the list.

**S3-FIFO** sends newcomers to a small queue first, with a tenth of the places.

![New keys enter a small queue. Those read at most once leave, and their key is remembered in a ghost list. Those read twice or more go to the main queue, as does a key that's asked for again while it's in the ghost list](./figures/s3fifo.svg)
*Figure 14: The tray is the small queue, the slip of paper is the ghost list. Nothing ever moves within a queue, so a hit needs no lock.*

1. A miss puts the new key into the small queue. If its name is on the ghost list, it goes to the main queue at once.
2. Each hit adds 1 to a counter of 2 bits, up to 3.
3. At the end of the small queue, a key with two or more hits moves on to main. All others leave, and only their names stay on the ghost list.
4. At the end of main, a key with a count above 0 loses 1 and goes round once more.

The paper reports the lowest mean miss ratio on 10 of its 14 collections, and 6 times the throughput of an optimized LRU with 16 threads. [[14]](#r14) Its authors built it, so ask your own reads too.

**SIEVE** is even smaller: one queue, one bit, one hand. The difference to CLOCK is a single line. CLOCK puts a survivor back among the newcomers, SIEVE leaves it where it stands. So the hand soon walks among the newcomers, and they have to prove themselves quickly. On 1,559 traces of web caches it had a lower miss ratio than nine other rules on more than 45 % of them. [[15]](#r15) Its own paper has a section with the title "SIEVE is not scan-resistant": in traces of disks, where scanned entries stand between popular ones, it was sometimes worse than LRU. [[15]](#r15) In Figure 10 LFU, which SIEVE follows there, does well because nobody else reads the export's keys. That's this export, not a promise.

**W-TinyLFU** asks a different question. Not only "who goes?", but "is the newcomer worth more than the one who would go for it?" This is called *admission*. It counts reads of all keys, also of those that aren't in the cache. That's the "LFU all" of [Worth of a Policy](#po-09), which needed 4 GB less than the forgetful one. To keep it small, the counts lie in a [Count-Min Sketch](../../../data-structures-algorithms/probabilistic-structures/count-min-sketch/README.md), a small table that estimates them, and are halved from time to time. [[27]](#r27) A small window in front lets bursts through. Caffeine, a cache library for Java, uses it, and adapts the size of the window by itself. [[18]](#r18)

At Maré S3-FIFO and SIEVE are worth 1.7 points at 72 GB (86.9 against LRU's 85.2), or 4 GB for the same hit ratio.

<a id="un-16"></a>
## `UN-16` Expired, but Still There
<!-- Under the Hood | The date of the library | Who clears away what is too old, and what a full cache answers -->
The date of a library book has passed. But who looks? A computer doesn't get up at 10:00 by itself to throw out one key. Redis does it in two ways:

- **Lazy**: somebody asks for the key, Redis sees the date, deletes it and answers "not there". Correct, but a key that nobody asks for would stay forever.
- **Active**: ten times a second it looks at groups of 20 keys that have a TTL. If more than 10 % of what it saw was expired, it goes on, else it stops. This work may take at most 25 % of the processor's time. [[4]](#r4)[[8]](#r8)

So Redis is content when about a tenth of the keys with a TTL are dead and still take memory. That's by design: looking for the last ones costs more than they're worth. Exercise 2 builds both ways.

What this means in practice:

- **Never read "expired" as "memory is free".** A server full of dead keys still evicts living ones.
- **Compare the TTL with the time after which an unread entry leaves anyway.** At Maré with LRU and 96 GB that's 27 minutes, printed by [policies.c](policies.c) in the last line of its table. Only a shorter TTL frees memory early. A longer one mostly limits how old the *popular* entries get, and each of them pays with a reload. The mean stay of all entries is longer, 32 M places / 6,500 new ones a second = 4,920 s = 82 minutes (**calc**), because the favorites stay for hours.
- **`noeviction` turns a full cache into an outage of all writes.** Reads still work, so half of the monitoring stays green. A job queue wants this error. A cache doesn't.
- **`volatile-` policies become `noeviction` when no key has a TTL.** [[3]](#r3) One deploy that forgets the TTL is enough.

<a id="me-17"></a>
## `ME-17` Measuring Your Own Cache
<!-- Measuring | Your own reads | How to find the right size and rule with a tenth of the data -->
Every table on this page comes from dice. Henrik's rule for his own shelf would be simpler: write down for a month what you look up, then play it through with each rule. That's a *trace*, and it's the only judge.

First, five numbers that Redis counts anyway (`INFO stats`): [[23]](#r23)

| Field | Tells you |
|---|---|
| `keyspace_hits`, `keyspace_misses` | the hit ratio = hits / (hits + misses). Take the difference over a minute, not the sum since the start |
| `evicted_keys` | rises steadily: normal for a full cache. In bursts: see GitLab below. Zero: the policy doesn't matter |
| `expired_keys` | leaving by age. If this is far above `evicted_keys`, the TTL decides who stays, not the policy |
| `total_eviction_exceeded_time` | milliseconds in which memory was above the limit. Eviction can't keep up |

Then the question that no counter answers: what would twice the memory bring, or another policy? A trace of all reads is too large. **Keep every tenth key, with all its reads, and give the model a tenth of the places.** The choice must fall on keys. A *hash function* turns each key into a number that looks random but is always the same for the same key. Keep the keys whose number ends in 0. Every tenth *read* would tear the pairs apart from which hits are made.

```text
$ python3 runc.py policies.c sample
hit ratio at 72 GB   all 3000000 reads   every tenth key, 357783 reads   the same, misses / expected reads
LFU                               86.9                        89.0                                  86.8
S3-FIFO                           86.9                        88.9                                  86.7
LRU                               85.2                        87.4                                  85.0
FIFO                              82.1                        84.8                                  81.9
```

The second column is 2 points too high. The dice have picked one of the very popular keys, and with it more than a tenth of the reads: 357,783 instead of 300,000. The third column repairs it. The misses are right, only the hits of that one key are too many. So divide the misses by the number of reads that you *expected*. For LRU: 12.6 % of 119,261 are 15,030 misses, of 100,000 expected reads that's 15.0 %, so 85.0 % hits against 85.2 in the full run. This is the method of SHARDS, whose authors needed less than 1 MB for traces of disks and were off by less than 0.01 on average. [[17]](#r17) The curve that comes out has its own page: [Cache & Memory Sizing](../../capacity-estimation/cache-memory-sizing/README.md).

<a id="rc-18"></a>
## `RC-18` Atlas Computer, 1962
<!-- Real Cases | Four systems | The first machine that had to choose, and how it did against people -->
**What people saw.** Programmers of early computers moved their data by hand between a small fast memory and a large slow *drum*, a turning magnetic cylinder. They wrote down in advance what goes when. The Atlas in Manchester was to do it by itself.

![A room of the early 1960s with gray metal cabinets as high as a person. In front of them a desk with a panel of colored lamps and switches, a printer and an empty chair](./figures/atlas.jpg)
*Figure 15: The Atlas of the University of Manchester in January 1963. The sign on the right reads "Central Computer". Its fast memory was Henrik's shelf, with 32 places. Photo: Iain MacCallum, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:University_of_Manchester_Atlas,_January_1963.JPG). Scaled down.*

**What happened inside.** The fast memory had 32 pages of 512 *words*, the unit in which this machine stored numbers. Each page had a "use" digit that the machine set to 1 when the page was touched. Every 1,024 instructions a program copied the 32 digits and set them back to 0. That's the paper dot. From them it kept two times per page: t, how long the page had been idle, and T, how long its last break had been. [[2]](#r2)

**The decision** came in three steps. First, a page whose break is already longer than its last one: it's probably finished. Otherwise the idle page that, if the pattern goes on, will be needed last. Otherwise the one with the longest last break. The second rule is Belady's idea with a guess in place of knowledge, four years before Belady's paper.

**What came of it.** The authors played a multiplication of two large tables on an older computer. Their "learning program" needed 274 transfers. Programmers who wrote a general solution needed 357 or more, and one written with great care for exactly this problem 234. [[2]](#r2)

In the language of the shelf: Henrik's dots are as old as the first shelf that a machine filled by itself.

<a id="rc-19"></a>
## `RC-19` GitLab, 2022
<!-- Real Cases |  | How throwing out a few megabytes stopped a server for seconds, every ten minutes -->
**What people saw.** About two million requests to GitLab's Redis cache took longer than a second on each weekday. They came in bursts of a few seconds, every few minutes, too short to set off an alarm. [[6]](#r6)

**What happened inside.** The cache was full and evicted with LRU, which is normal. But memory fell by 300 to 500 MB at a time, and then nothing was evicted for minutes. The cause is a loop:

```mermaid
stateDiagram-v2
    direction LR
    state "1 Filling<br/>7 to 15 minutes" as A
    state "2 Evicting<br/>6 to 8 seconds" as B
    state "3 Catching up<br/>30 to 60 seconds" as C
    A --> B: memory reaches<br/>maxmemory
    B --> B: waiting requests<br/>need memory too
    B --> C: clients stall,<br/>fewer new requests
    C --> A: backlog done,<br/>memory far below the limit
```
*Figure 16: The arrow from 2 to 2 is the accident. Evicting costs time, so requests wait, and waiting requests take memory, so more must be evicted. Times from GitLab's report. [[6]](#r6)*

Redis does everything in one thread, and that thread was already busy most of the time. Evictions pushed it over its limit, and the work done fell from 25,000 to 5,000 calls a second. Requests kept coming, and the waiting ones lay in buffers that count as used memory. Once the line was worked off, the buffers were empty and memory stood hundreds of megabytes below the limit.

A check of the size (**calc**, our own reading): at most 20,000 requests a second more arrive than leave. In 7 seconds that's 140,000 requests, and 400 MB / 140,000 = about 3 KB for each. That's a plausible size for a request with its answer.

**The cause** was one condition: a memory limit reached by a thread with no time left. Two obvious cures failed. The setting that makes each round of evictions shorter helped too little, and turning off deletion in the background didn't help at all.

**What was changed.** The default TTL went down in steps from 2 weeks to 8 hours, which "helped a lot". Memory stayed a little below the limit, and the bursts ended. Some keys also moved into the memory of the programs that ask for them, and one group of keys got a Redis of its own. The hit ratio didn't fall significantly. [[6]](#r6) So the copies that lay there longest were hardly read any more (our reading).

In the language of the shelf: Henrik was so busy carrying books down that people stood in line at his chair, and the line took up the room he was trying to clear. In the end he let the library's dates do the work.

<a id="rc-20"></a>
## `RC-20` Makeswift, 10 November 2025
<!-- Real Cases |  | A cache with an LRU policy that refused to store, and stopped an API for 82 minutes -->
**What people saw.** The API of Makeswift, a builder for websites, answered with errors for 1 hour and 22 minutes. [[7]](#r7)

| Time | Event |
|---|---|
| the week before | improvements to the caching are rolled out. The cache, never full until then, grows |
| 5:28 PM | Redis reaches its maximum memory. No errors yet |
| 6:11 PM | the team starts performance tests for the new version |
| 6:17 PM | the API answers 500. Redis says `OOM command not allowed under OOM prevention.` |
| 6:55 PM | the first alarm, from a check of live pages, 38 minutes later |
| 7:13 PM | the message is found and named as the probable cause |
| 7:39 PM | the cache is emptied, and everything works at once |

**What happened inside.** OOM means *out of memory*. Redis refused to store, and the API treated a failed store as a failed request. The company had chosen an LRU policy and expected old entries to go. Why they didn't isn't public: the report says that the growth "exceeded operational limits, triggering out-of-memory protection", and that the review goes on. [[7]](#r7)

The message is a clue. Redis 8.12.2 has another sentence for a full `maxmemory`, the 58 bytes of [24 Bits per Key](#un-14). Makeswift's wording stands in the documentation of Google's Memorystore, a service that runs Redis for its customers. There it means that the memory of the whole *machine* is used up, 100 % on a gauge called system memory usage ratio. [[26]](#r26) The policy doesn't look at that gauge. It begins when the data reach `maxmemory`, and Memorystore sets `maxmemory` to the full size that was bought. Gaps between entries and other extra memory can fill the machine all the same. If Makeswift's Redis ran there, that would explain why LRU didn't save it. The report doesn't say where it ran, so this is our reading and not the cause. In your own Redis, two known ways lead to the normal error in spite of an LRU policy:

- The policy is `volatile-lru`, and too few keys have a TTL. Then there's nothing that may go. [[3]](#r3)
- What fills the memory aren't keys. Buffers of slow clients count too, as at GitLab, and no eviction can remove them.

**What was changed.** Done: the cache was emptied, the changes that needed more memory were rolled back, and monitoring and alerts for Redis were expanded. Announced: an API that only gets slower when the cache fails, and a test environment closer to the real one. [[7]](#r7) The first announcement is the rule to take home: catch the error of a failed store and answer from the database, as long as the database can carry it. The second rule is an alarm on memory *near* the limit. Google advises 80 % of the machine's memory. [[26]](#r26) Even an alarm at the limit itself would have had 49 minutes here, from 5:28 to 6:17.

In the language of the shelf: the shelf was full, nobody took a book down, and Henrik stood there with the new one in his hand and stopped reading altogether.

<a id="rc-21"></a>
## `RC-21` PostgreSQL's Three Rules in 2005
<!-- Real Cases |  | Why a database changed its rule twice, for a patent and for a lock -->
**What people saw.** Nothing broke here. In January 2005 PostgreSQL left LRU for a rule that finds more. By November it had replaced that rule twice, and the hit ratio was the reason neither time.

| Release | Policy | Reason given |
|---|---|---|
| 8.0.0, 19 January 2005 | ARC, with four lists for "lately" and "often", whose sizes follow the load | under LRU a scan of a large table could push out useful pages [[24]](#r24) |
| 8.0.2, 7 April 2005 | 2Q, a tray and a shelf | a pending US patent on ARC. The notes say that 2Q might be a few percentage points slower for some loads [[12]](#r12) |
| 8.1, 8 November 2005 | *clock sweep*, a CLOCK with a small counter | the lock around the shared memory slowed down computers with several processors [[13]](#r13) |

**What happened inside.** ARC and 2Q move entries between lists, on hits too, and each move needs the lock. The clock sweep has no list that a hit would have to change: a hit adds 1 to a counter in the page's own header, so two threads meet only if they read the same page. The counter ends at 5. The source explains the choice: a high limit would come close to LRU, but the hand might have to go round up to six times until a page is at 0. [[11]](#r11)[[21]](#r21)

**The decision** is the table in [List, Lock & One Bit](#un-12) in one sentence: what a rule costs on every hit can matter more than how well it guesses. The notes don't say how the hit ratio changed with the clock sweep. Large scans got their own answer in version 8.3, the ring of 256 KB. [[11]](#r11)[[25]](#r25)

In the language of the shelf: they went from the tray to the paper dots, because too many people were reading at the same shelf.

# Build your own
Henrik's shelf in five steps, about 150 lines. You need Python 3.9 or later and nothing else. Save each step in the same folder, as `step1.py`, `step2.py` and so on, since each builds on those before it.

<a id="by-22"></a>
## `BY-22` Shelf in Five Steps
<!-- Build Your Own | On your computer | Five rules on the same 200 days, each with one new idea -->
**Step 1: longest untouched.** The class `Untouched` is a complete LRU cache in 12 lines, because a Python `dict` keeps its keys in the order in which they came. `life` plays 200 days with Henrik's favorites, Liv's visit on day 100 and the bees from day 150. `walks` counts his ways to the cellar.

```python
# Step 1: Henrik's shelf with his first rule. Run: python3 step1.py
import random

class Untouched:                                     # LRU: out goes the book nobody has touched for the longest time
    def __init__(self, places):
        self.places, self.shelf = places, {}         # a dict keeps its keys in the order in which they came
    def read(self, book):
        hit = book in self.shelf
        if hit:
            del self.shelf[book]                     # take it out, and put it back at the end
        elif len(self.shelf) == self.places:
            del self.shelf[next(iter(self.shelf))]   # the first key is the one untouched for longest
        self.shelf[book] = True
        return hit

def life(seed):                                      # 200 days, 10 look-ups a day, 400 books
    dice = random.Random(seed)
    for day in range(200):
        first = 0 if day < 150 else 200              # on day 150 a new hobby brings 12 new favorites
        for _ in range(10):
            favorite = dice.random() < 0.8           # 8 of 10 look-ups go to the 12 favorites
            yield day, first + dice.randrange(12) if favorite else dice.randrange(400)
        if day == 100:                               # Liv leafs through 20 books, each of them once
            for book in range(300, 320):
                yield None, book

WEEKS = {"an ordinary week": range(60, 95), "the week after Liv": range(101, 108),
         "first week of the hobby": range(150, 157), "a month later": range(179, 200)}

def walks(shelf, *args, lives=100):                  # Henrik's own walks to the cellar in 7 days, mean of 100 lives
    count = dict.fromkeys(WEEKS, 0)
    for seed in range(lives):
        s = shelf(*args)
        for day, book in life(seed):
            if not s.read(book) and day is not None:
                for name, days in WEEKS.items():
                    count[name] += (day in days) * 7 / len(days) / lives
    return count

def show(**rules):
    print(f"{'walks of 70 look-ups':24}" + "".join(f"{name:>12}" for name in rules))
    table = {name: walks(*rule) for name, rule in rules.items()}
    for week in WEEKS:
        print(f"{week:24}" + "".join(f"{table[name][week]:12.1f}" for name in rules))

if __name__ == "__main__":
    show(untouched=(Untouched, 20))
```

```text
$ python3 step1.py
walks of 70 look-ups       untouched
an ordinary week                16.1
the week after Liv              26.7
first week of the hobby         24.9
a month later                   16.1
```

These are the numbers of Level 1. One of them by hand: 14 of his 70 look-ups go to any of the 400 books, and one in twenty of those stands on the shelf. So 14 × 0.95 = 13.3 are walks. The other three are favorites that were pushed out.

**Step 2: the list by hand.** `dict` did the work of the list for us. Here it is with its pointers, as in Figure 8. The program compares both shelves on every read and counts what is written.

```python
# Step 2: the same rule without the dict's help. A list by hand: every book knows its two neighbors.
from step1 import Untouched, life

class Node:
    __slots__ = ("key", "prev", "next")

class LinkedLRU:
    def __init__(self, places):
        self.places, self.where, self.writes = places, {}, 0
        self.ends = e = Node()                       # one ring: e.next is the newest book, e.prev the oldest
        e.prev = e.next = e
    def unlink(self, n):
        n.prev.next, n.next.prev = n.next, n.prev
        self.writes += 2
    def to_front(self, n):
        e = self.ends
        n.prev, n.next = e, e.next
        e.next.prev = n
        e.next = n
        self.writes += 4
    def read(self, key):
        n = self.where.get(key)
        if n:
            self.unlink(n)                           # a HIT changes six pointers
            self.to_front(n)
            return True
        if len(self.where) == self.places:
            n = self.ends.prev                       # the oldest one leaves, and its node is used again
            self.unlink(n)
            del self.where[n.key]
        else:
            n = Node()
        n.key = key
        self.where[key] = n
        self.to_front(n)
        return False

if __name__ == "__main__":
    a, b, reads, hits = Untouched(20), LinkedLRU(20), 0, 0
    for _, book in life(1):
        before = b.writes
        hit = b.read(book)
        assert a.read(book) == hit                   # both shelves agree on every single read
        assert not hit or b.writes - before == 6
        reads, hits = reads + 1, hits + hit
    print(f"{reads} reads, {hits} hits, the same answers as step 1")
    print(f"{b.writes} pointers written, 6 on every hit")
```

```text
$ python3 step2.py
2020 reads, 1547 hits, the same answers as step 1
12080 pointers written, 6 on every hit
```

The list writes on hits, 6 pointers each time. That's the part that needs the lock.

**Step 3: strokes.** LFU in its pure form, and with an eraser every 200 reads.

```python
# Step 3: pencil strokes. Out goes the book with the fewest. With fade, half of all strokes are rubbed out now and then.
from collections import Counter
from step1 import Untouched, show

class Strokes:                                       # LFU
    def __init__(self, places, fade=None):
        self.places, self.fade = places, fade
        self.shelf, self.strokes, self.reads = {}, Counter(), 0
    def read(self, book):
        self.reads += 1
        if self.fade and self.reads % self.fade == 0:
            for b in self.strokes:
                self.strokes[b] //= 2
        self.strokes[book] += 1                      # the strokes are IN the book, so they survive the cellar
        hit = book in self.shelf
        if not hit and len(self.shelf) == self.places:
            del self.shelf[min(self.shelf, key=lambda b: (self.strokes[b], self.shelf[b]))]
        self.shelf[book] = self.reads                # equal strokes: the one untouched for longest leaves
        return hit

if __name__ == "__main__":
    show(untouched=(Untouched, 20), strokes=(Strokes, 20), fading=(Strokes, 20, 200))
```

```text
$ python3 step3.py
walks of 70 look-ups       untouched     strokes      fading
an ordinary week                16.1        13.2        13.2
the week after Liv              26.7        13.9        13.9
first week of the hobby         24.9        46.0        38.4
a month later                   16.1        33.5        13.4
```

Look at the last row. Without the eraser the old favorites still block the shelf a month after the bees arrived: 33.5 walks. With it, all is forgotten and he's at 13.4. To find the victim this program looks at all 20 books. For millions you'd need the heap of [List, Lock & One Bit](#un-12), or five samples, as Redis does.

**Step 4: paper dots.** The hit is one line, `self.dot[i] = True`.

```python
# Step 4: paper dots. A read sticks a dot on the book. The hand goes round and takes dots off until it finds a book without.
from step1 import Untouched, show
from step3 import Strokes

class Dots:                                          # CLOCK, also called second chance
    def __init__(self, places):
        self.places, self.shelf, self.dot, self.where, self.hand = places, [], [], {}, 0
    def read(self, book):
        i = self.where.get(book)
        if i is not None:
            self.dot[i] = True                       # all the work of a hit: one bit
            return True
        if len(self.shelf) < self.places:
            self.where[book] = len(self.shelf)
            self.shelf.append(book)
            self.dot.append(False)
            return False
        while self.dot[self.hand]:                   # a dot is good for one more round
            self.dot[self.hand] = False
            self.hand = (self.hand + 1) % self.places
        i = self.hand
        del self.where[self.shelf[i]]
        self.shelf[i], self.where[book] = book, i    # the newcomer takes the place, without a dot
        self.hand = (i + 1) % self.places
        return False

if __name__ == "__main__":
    show(untouched=(Untouched, 20), fading=(Strokes, 20, 200), dots=(Dots, 20))
```

```text
$ python3 step4.py
walks of 70 look-ups       untouched      fading        dots
an ordinary week                16.1        13.2        14.7
the week after Liv              26.7        13.9        25.2
first week of the hobby         24.9        38.4        25.2
a month later                   16.1        13.4        14.7
```

Dots behave like "untouched", with the same weakness for Liv. They're slightly better in an ordinary week, since a book that's never read again leaves at the first visit of the hand.

**Step 5: the tray.** Two places for newcomers, 18 with dots, and a slip with 40 titles.

```python
# Step 5: a tray for newcomers. Only a book that's asked for a second time gets a place on the shelf.
from step1 import Untouched, show
from step3 import Strokes
from step4 import Dots

class Tray:                                          # the idea of 2Q and S3-FIFO
    def __init__(self, places, tray=2, slip=40):
        self.tray, self.slip = {}, {}                # the tray holds books, the slip only the titles that left it
        self.tray_places, self.slip_lines = tray, slip
        self.shelf = Dots(places - tray)
    def read(self, book):
        if book in self.shelf.where:
            return self.shelf.read(book)
        hit = book in self.tray
        if hit or book in self.slip:                 # the second time: now it has earned a place
            self.tray.pop(book, None)
            self.slip.pop(book, None)
            self.shelf.read(book)
            return hit
        if len(self.tray) == self.tray_places:
            old = next(iter(self.tray))              # first in, first out
            del self.tray[old]
            self.slip[old] = True
            if len(self.slip) > self.slip_lines:
                del self.slip[next(iter(self.slip))]
        self.tray[book] = True
        return False

if __name__ == "__main__":
    show(untouched=(Untouched, 20), fading=(Strokes, 20, 200), dots=(Dots, 20), tray=(Tray, 20))
```

```text
$ python3 step5.py
walks of 70 look-ups       untouched      fading        dots        tray
an ordinary week                16.1        13.2        14.7        13.2
the week after Liv              26.7        13.9        25.2        14.0
first week of the hobby         24.9        38.4        25.2        32.5
a month later                   16.1        13.4        14.7        13.4
```

The tray does as well as strokes in ordinary weeks and after Liv, and it lets the bees in faster than fading strokes do. It never needs to count beyond "a second time".

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | An encyclopedia with 21 volumes on a shelf for 20 -->
Henrik reads an encyclopedia from the first volume to the last, and begins again. With 20 volumes everything is on the shelf. Then the publisher adds a volume.

```python
# Break it: Henrik reads an encyclopedia from front to back, again and again. How many volumes may it have?
import random
from step1 import Untouched
from step3 import Strokes
from step4 import Dots
from step5 import Tray

class Blind:                                         # no rule at all: any book may go
    def __init__(self, places):
        self.places, self.shelf, self.dice = places, [], random.Random(1)
    def read(self, book):
        hit = book in self.shelf
        if not hit:
            if len(self.shelf) == self.places:
                self.shelf.pop(self.dice.randrange(self.places))
            self.shelf.append(book)
        return hit

rules = dict(untouched=Untouched, strokes=Strokes, dots=Dots, tray=Tray, blind=Blind)
print("volumes" + "".join(f"{name:>11}" for name in rules) + "   % found on the shelf of 20")
for volumes in (18, 20, 21, 25, 40):
    row = []
    for rule in rules.values():
        shelf, hits = rule(20), 0
        for i in range(400 * volumes):
            hit = shelf.read(i % volumes)
            hits += hit and i >= 200 * volumes       # count the second half only
        row.append(100 * hits / (200 * volumes))
    if volumes > 20:                                 # by hand: a volume survives each miss with 19/20, and h = 0.95 ** misses in one round
        assert abs(row[-1] / 100 - 0.95 ** (volumes * (1 - row[-1] / 100))) < 0.02
    print(f"{volumes:7}" + "".join(f"{h:11.0f}" for h in row))
```

```text
$ python3 break1.py
volumes  untouched    strokes       dots       tray      blind   % found on the shelf of 20
     18        100        100        100        100        100
     20        100        100        100         91        100
     21          0          0          0         83         91
     25          0          0          0         62         63
     40          0          0          0         32         19
```

With 21 volumes three rules fall from 100 % to 0. LRU has just thrown out volume 1 when he asks for it, puts it in the place of volume 2, and so on for the rest of his life. Strokes and dots do the same, since all volumes are equally popular and all have or lack a dot.

"Blind" throws dice and finds 91 %. It can be worked out: a volume survives a miss with 19/20. If h is the share found, a round of 21 volumes has 21 × (1 - h) misses, so h = 0.95^(21 × (1 - h)), and that fits for h = 0.91: 0.95^1.9 = 0.91. The tray does well for another reason: its 18 good places are left alone, while the rest passes through the tray.

This is a real pattern: a nightly job over one table, a loop over an array that's slightly larger than the processor's cache. If your hit ratio falls off a cliff when the data grows by a few percent, look for a cycle.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | The bound, the dates, and SIEVE -->
**1. How good could a shelf be?** Write the rule that knows the future, and compare it with the tray. How much is left to gain?

<details>
<summary>Answer</summary>

Go through all reads from the end and note for each when the same book is read next. Out goes the one with the largest number.

```python
# Exercise 1: a shelf that knows the future. It's the bound for every rule, and nobody can build it.
from step1 import WEEKS, Untouched, life, walks
from step5 import Tray

def best(lives=100):
    count = dict.fromkeys(WEEKS, 0)
    for seed in range(lives):
        reads = list(life(seed))
        coming, soon = [0] * len(reads), {}
        for i in range(len(reads) - 1, -1, -1):      # from the end: when is this book read again?
            coming[i] = soon.get(reads[i][1], 10**9)
            soon[reads[i][1]] = i
        shelf = {}
        for i, (day, book) in enumerate(reads):
            hit = book in shelf
            if not hit and len(shelf) == 20:
                del shelf[max(shelf, key=shelf.get)] # out goes the one that's needed last
            shelf[book] = coming[i]
            if not hit and day is not None:
                for name, days in WEEKS.items():
                    count[name] += (day in days) * 7 / len(days) / lives
    return count

a, b, c = walks(Untouched, 20), walks(Tray, 20), best()
print(f"{'walks of 70 look-ups':24}{'untouched':>12}{'tray':>12}{'the future':>12}")
for week in WEEKS:
    print(f"{week:24}{a[week]:12.1f}{b[week]:12.1f}{c[week]:12.1f}")
    assert c[week] < min(a[week], b[week])
```

```text
$ python3 answer1.py
walks of 70 look-ups       untouched        tray  the future
an ordinary week                16.1        13.2        11.4
the week after Liv              26.7        14.0        12.1
first week of the hobby         24.9        32.5        21.2
a month later                   16.1        13.4        11.5
```

In an ordinary week the tray is 1.8 walks away from the best possible. When the hobby changes it's 11 walks, and "untouched" is nearer. No rule that only sees the past can reach the last column.

</details>

**2. Who clears away the old?** Books from the library have a date. Ten arrive per second, each is good for 10 minutes, and nobody ever asks for them. How many dead ones are on the shelf after an hour, if a book is only thrown out when somebody asks for it and its date has passed (*lazy*)? And if, in addition, somebody checks 20 random books ten times a second, and goes on as long as more than a tenth of them are dead? Redis does it in the same rhythm, but goes through its table piece by piece instead of throwing dice.

<details>
<summary>Answer</summary>

```python
# Exercise 2: books from the library have a date. Who clears away the ones that nobody asks for any more?
import random

class Dated:
    def __init__(self):
        self.until, self.keys, self.at = {}, [], {}  # a list next to the dict, so that the dice can pick a key
    def store(self, key, now, ttl):
        if key not in self.at:
            self.at[key] = len(self.keys)
            self.keys.append(key)
        self.until[key] = now + ttl
    def drop(self, key):
        i, last = self.at.pop(key), self.keys.pop()
        if last != key:
            self.keys[i], self.at[last] = last, i
        del self.until[key]
    def read(self, key, now):
        if key in self.until and self.until[key] <= now:
            self.drop(key)                           # lazy: noticed because somebody asked
        return key in self.until
    def sweep(self, now, dice):                      # active, after the example of Redis: 20 at random, again if over 10 % were dead
        looked = 0
        while self.keys:
            sample = dice.sample(self.keys, min(20, len(self.keys)))
            dead = [k for k in sample if self.until[k] <= now]
            for k in dead:
                self.drop(k)
            looked += len(sample)
            if len(dead) <= len(sample) // 10:
                return looked

for sweeping in (False, True):
    shelf, dice, looked = Dated(), random.Random(5), 0
    for second in range(3600):
        for n in range(10):                          # 10 new copies a second, each good for 10 minutes, never read again
            shelf.store((second, n), second, 600)
        if sweeping:
            for _ in range(10):                      # ten times a second, the rhythm of Redis
                looked += shelf.sweep(second, dice)
    alive = sum(until > 3599 for until in shelf.until.values())
    print(f"sweeping {str(sweeping):5}  alive {alive}  dead {len(shelf.until) - alive:6}  looked at {looked / 3600:.0f} a second")
```

```text
$ python3 answer2.py
sweeping False  alive 6000  dead  30000  looked at 0 a second
sweeping True   alive 6000  dead    309  looked at 211 a second
```

Lazy alone never deletes anything here, because nobody asks: 3,600 s × 10 = 36,000 arrived, 6,000 are alive, 30,000 dead ones stay. With the sweep one key in twenty is dead, less than the tenth at which it would go on. That's a balance: ten keys die per second, so ten must be found per second. Ten sweeps look at 20 keys each or a few more, together about 211, and 211 / 20 is about ten. With one sweep a second instead of ten the share of the dead settles near one in six.

</details>

**3. Build SIEVE.** Change the dots so that a survivor stays where it is. What gets better, what gets worse?

<details>
<summary>Answer</summary>

```python
# Exercise 3: SIEVE. Like the dots, but nobody moves: newcomers stand at the new end, and the hand keeps its place.
from step1 import Untouched, show
from step4 import Dots
from step5 import Tray

class Sieve:
    def __init__(self, places):
        self.places, self.row, self.dot, self.hand = places, [], {}, 0    # row[0] came first
    def read(self, book):
        if book in self.dot:
            self.dot[book] = True
            return True
        if len(self.row) == self.places:
            while self.dot[self.row[self.hand]]:
                self.dot[self.row[self.hand]] = False
                self.hand = (self.hand + 1) % self.places
            del self.dot[self.row.pop(self.hand)]
            if self.hand == len(self.row):           # it was the newest: start again at the oldest
                self.hand = 0
        self.row.append(book)
        self.dot[book] = False
        return False

show(untouched=(Untouched, 20), dots=(Dots, 20), sieve=(Sieve, 20), tray=(Tray, 20))
```

```text
$ python3 answer3.py
walks of 70 look-ups       untouched        dots       sieve        tray
an ordinary week                16.1        14.7        13.2        13.2
the week after Liv              26.7        25.2        14.0        14.0
first week of the hobby         24.9        25.2        43.0        32.5
a month later                   16.1        14.7        13.3        13.4
```

Better after Liv's visit, 14.0 instead of 25.2: the hand works near the newcomers, and they leave before the favorites are asked. Worse in the first week of the hobby, 43.0 instead of 25.2, for the same reason: the bee books are newcomers too. A rule that defends old favorites well is slow to accept new ones, whatever its name is.

</details>

The other programs of this page: `python3 runc.py policies.c hits` (also `export`, `shift` and `sample`), `python3 runc.py bench.c`, `python3 twelve.py`, `python3 counter.py` and `python3 library.py`. The two in C need a C compiler.

# Reference
To look something up, or to end a discussion.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right, and what is true -->
| What people say | What is true |
|---|---|
| "LRU is the best rule, that's why everybody uses it" | it's the simplest good guess. A scan empties it, and a cycle one entry too long brings it to 0 % |
| "LFU is better than LRU" | on reads whose popularity stays the same. After a new season it's worse, and with the default decay the LFU of Redis is worse at Maré from 24 GB on |
| "We set TTLs, so memory can't fill up" | new keys can arrive faster than old ones expire. Only a limit with a policy bounds the memory |
| "We set an LRU policy, so Redis never refuses a write" | a `volatile-` policy without TTLs does, and so does memory that isn't keys. A hosting service can have a limit of its own |
| "Expired means deleted" | Redis is content when a tenth of the keys with a TTL are dead and still in memory |
| "Evictions are a sign of trouble" | a full cache evicts all day. Trouble is a falling hit ratio, a burst, or memory above the limit |
| "Reading doesn't change anything" | with LRU each hit writes six pointers under a lock |
| "One point of hit ratio is nothing" | from 93.5 to 94.5 % the database does 15 % less |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Five formulas with Maré's values, and the words that Level 1 didn't have -->
| Formula | With Maré's values |
|---|---|
| Loads/s = reads/s × (1 - hit ratio) | 100,000 × 0.065 = 6,500 |
| Lowest hit ratio = 1 - what the database can do / reads/s | 1 - 12,000 / 100,000 = 88 % |
| Mean stay of an entry = places / new entries per second | 32 M / 6,500 = 82 minutes. An unread one leaves LRU after 27 |
| Best possible hits = reads - different keys read for the first time | 12 - 6 = 6 |
| Hit ratio from a sample = 1 - misses / *expected* reads | 1 - 15,030 / 100,000 = 85.0 % |

| Word | Meaning |
|---|---|
| **Admission** | the question whether a newcomer may enter at all |
| **Belady's rule** | out goes what is needed last. The upper bound, impossible to build |
| **Clock sweep** | PostgreSQL's CLOCK, with a counter up to 5 for a bit |
| **Decay, aging** | counts shrink with time, so that old popularity fades |
| **Ghost** | the name of an entry that has left, without its value |
| **Miss ratio curve** | misses against the size of the cache |
| **Scan resistance** | a scan can't push out the popular entries |
| **Trace** | a record of real reads, to play them again |
| **Zipf distribution** | the *n*th most popular entry gets 1 / n^a times the reads of the first |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | L. A. Belady, "A study of replacement algorithms for a virtual-storage computer", IBM Systems Journal 5(2), 1966 [link](https://doi.org/10.1147/sj.52.0078) | `lit` |
| <a id="r2"></a>2 | Kilburn, Edwards, Lanigan, Sumner, "One-Level Storage System", IRE Transactions on Electronic Computers, April 1962, section 5 [link](https://www.dcs.gla.ac.uk/~wpc/grcs/kilburn.pdf) | `read` |
| <a id="r3"></a>3 | Redis documentation, "Key eviction" [link](https://redis.io/docs/latest/develop/reference/eviction/) | `read` |
| <a id="r4"></a>4 | Redis 8.12.2, `redis.conf`: `maxmemory`, `maxmemory-policy`, `lfu-log-factor`, `lfu-decay-time`, `hz` [link](https://raw.githubusercontent.com/redis/redis/8.12.2/redis.conf) | `read` |
| <a id="r5"></a>5 | Redis 8.12.2, `src/evict.c`: pool, 24 bits, counter and decay [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/evict.c) | `read` |
| <a id="r6"></a>6 | GitLab, "How we diagnosed and resolved Redis latency spikes with BPF and other tools", 28 November 2022 [link](https://about.gitlab.com/blog/2022/11/28/how-we-diagnosed-and-resolved-redis-latency-spikes/) | `read` |
| <a id="r7"></a>7 | Makeswift, "Makeswift's Incident on Nov 10th 2025" [link](https://www.makeswift.com/incidents/2025-11-10) | `read` |
| <a id="r8"></a>8 | Redis 8.12.2, `src/expire.c`: active expire cycle [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/expire.c) | `read` |
| <a id="r9"></a>9 | MySQL 9.7 Reference Manual, 17.8.3.3 "Making the Buffer Pool Scan Resistant" [link](https://dev.mysql.com/doc/refman/9.7/en/innodb-performance-midpoint_insertion.html) | `read` |
| <a id="r10"></a>10 | memcached 1.6.47, `doc/new_lru.txt` [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/doc/new_lru.txt) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17.5, `src/backend/storage/buffer/README`: clock sweep and buffer rings [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/backend/storage/buffer/README) | `read` |
| <a id="r12"></a>12 | PostgreSQL 8.0.2, release notes, 7 April 2005 [link](https://www.postgresql.org/docs/release/8.0.2/) | `read` |
| <a id="r13"></a>13 | PostgreSQL 8.1, release notes, 8 November 2005 [link](https://www.postgresql.org/docs/release/8.1.0/) | `read` |
| <a id="r14"></a>14 | Yang et al., "FIFO Queues are All You Need for Cache Eviction", SOSP 2023 [link](https://jasony.me/publication/sosp23-s3fifo.pdf) | `read` |
| <a id="r15"></a>15 | Zhang et al., "SIEVE is Simpler than LRU", NSDI 2024 [link](https://www.usenix.org/system/files/nsdi24-zhang-yazhuo.pdf) | `read` |
| <a id="r16"></a>16 | Yang, Yue, Rashmi, "A large scale analysis of hundreds of in-memory cache clusters at Twitter", OSDI 2020 [link](https://www.usenix.org/system/files/osdi20-yang.pdf) | `read` |
| <a id="r17"></a>17 | Waldspurger et al., "Efficient MRC Construction with SHARDS", FAST 2015 [link](https://www.usenix.org/system/files/conference/fast15/fast15-paper-waldspurger.pdf) | `read` |
| <a id="r18"></a>18 | Caffeine wiki, "Efficiency" [link](https://github.com/ben-manes/caffeine/wiki/Efficiency) | `read` |
| <a id="r19"></a>19 | memcached, "Replacing the cache replacement algorithm in memcached" [link](https://memcached.org/blog/modern-lru/) | `read` |
| <a id="r20"></a>20 | Redis 8.12.2, `src/server.c`: the text of the error [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/server.c) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17.5, `src/include/storage/buf_internals.h`: `BM_MAX_USAGE_COUNT` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/include/storage/buf_internals.h) | `read` |
| <a id="r22"></a>22 | PostgreSQL 17.5, `src/backend/access/heap/heapam.c`: scans of more than a quarter of the buffers [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_5/src/backend/access/heap/heapam.c) | `read` |
| <a id="r23"></a>23 | Redis documentation, `INFO` [link](https://redis.io/docs/latest/commands/info/) | `read` |
| <a id="r24"></a>24 | PostgreSQL 8.0, release notes, 19 January 2005: "New buffer replacement strategy" [link](https://www.postgresql.org/docs/release/8.0.0/) | `read` |
| <a id="r25"></a>25 | PostgreSQL 8.3, release notes: large sequential scans [link](https://www.postgresql.org/docs/release/8.3.0/) | `read` |
| <a id="r26"></a>26 | Google Cloud, Memorystore for Redis, "Memory management best practices" [link](https://docs.cloud.google.com/memorystore/docs/redis/memory-management-best-practices) | `read` |
| <a id="r27"></a>27 | Einziger, Friedman, Manes, "TinyLFU: A Highly Efficient Cache Admission Policy", arXiv 1512.00727 [link](https://arxiv.org/pdf/1512.00727) | `read` |
