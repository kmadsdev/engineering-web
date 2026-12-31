<!-- AD-07.82 | deep | M -->
# Cache Stampede
`AD-07.82` [System Design](../../README.md) › Scaling & Caching › Cache Operations · about 58 minutes

A pot of coffee is empty just when forty people want a cup, and all of them start to make some. Nobody makes a mistake, and nobody gets coffee. Computers do the same when a popular answer that they had kept runs out: thousands of requests compute it again at the same moment, and none of them finishes. In June 2026 a crowd of this kind helped to break Google's Gemini for almost seven hours. [[1]](#r1) After this page you can say how large such a crowd gets, why it doesn't go away by itself, and which of four cures fits. You'll have built all four.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md). **Leads to**: [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md), [Refresh-Ahead](../../caching-strategies/refresh-ahead/README.md), [Metastable Failures](../../../reliability-performance/failure-modes/metastable-failures/README.md), [Hot Keys](../hot-keys/README.md), [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Empty Pot at Ten</a></td><td>Why forty sensible people end up without coffee</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Ways to Coffee</a></td><td>What a note, an old pot, a die and a messenger change</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Coffee Corner to Web Shop</a></td><td>Which part of a computer system is the pot, the kettle and the fuse</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Herd -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Herd</h3>
    <h8>How the crowd forms</h8></td>
    <td nowrap><code>HF-04</code></td><td><a href="#hf-04">Herd Size</a></td><td>How many requests want to be the one, and which number to shrink</td></tr>
    <!-- Cures -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Cures</h3>
    <h8>Four doors</h8></td>
    <td nowrap><code>CU-05</code></td><td><a href="#cu-05">Lock with an End</a></td><td>How one request works while the others wait, and what the note says</td></tr>
    <tr><td nowrap><code>CU-06</code></td><td><a href="#cu-06">Old Value, One Renewer</a></td><td>How nobody waits, and what a second clock has to do with it</td></tr>
    <tr><td nowrap><code>CU-07</code></td><td><a href="#cu-07">Early Refresh by Dice (XFetch)</a></td><td>How requests renew in time without talking to each other</td></tr>
    <tr><td nowrap><code>CU-08</code></td><td><a href="#cu-08">Merging in One Server</a></td><td>What one messenger per table is worth when there are 24 tables</td></tr>
    <tr><td nowrap><code>CU-09</code></td><td><a href="#cu-09">Choosing a Cure</a></td><td>Which cure fits which key, as a short list of questions</td></tr>
    <tr><td nowrap><code>CU-10</code></td><td><a href="#cu-10">Ready-Made Cures</a></td><td>What a web server, a cache and a browser already do, and which of it is switched off</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>Millisecond by millisecond</h8></td>
    <td nowrap><code>SL-11</code></td><td><a href="#sl-11">Five Seconds after 12:01</a></td><td>Why the database works all the time and nobody gets an answer</td></tr>
    <tr><td nowrap><code>SL-12</code></td><td><a href="#sl-12">Pool against Patience</a></td><td>Why fewer connections give the answer sooner, and how many are too many</td></tr>
    <!-- The Lock -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Lock</h3>
    <h8>Bytes and seconds</h8></td>
    <td nowrap><code>LK-13</code></td><td><a href="#lk-13">Lock on the Wire</a></td><td>Which bytes make a note that only its owner can take away, and how long it may hang</td></tr>
    <!-- The Die -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>The Die</h3>
    <h8>The arithmetic</h8></td>
    <td nowrap><code>XF-14</code></td><td><a href="#xf-14">The Die</a></td><td>How early the first request renews, and why it's three and not one</td></tr>
    <!-- Many Keys -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Many Keys</h3>
    <h8>A million at once</h8></td>
    <td nowrap><code>ME-15</code></td><td><a href="#me-15">Synchronized Expiry & Cold Start</a></td><td>What a crowd looks like that no lock can hold</td></tr>
    <!-- Compared -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Compared</h3>
    <h8>The same minute</h8></td>
    <td nowrap><code>CM-16</code></td><td><a href="#cm-16">Four Cures, One Key</a></td><td>What each cure costs in queries, waiting and age, and what happens if its worker dies</td></tr>
    <tr><td nowrap><code>CM-17</code></td><td><a href="#cm-17">Detection & Load Test</a></td><td>How to see a stampede before the visitors do, and how to cause one on purpose</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Google Gemini, 10 June 2026</a></td><td>How copies with a life of one minute helped to break an assistant for seven hours</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Honeycomb, 25 July 2023</a></td><td>How a cache that slowly went empty locked up a database</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In five steps</h8></td>
    <td nowrap><code>BY-20</code></td><td><a href="#by-20">The Crowd</a></td><td>200 readers, one missing value, and a database that shares its cores</td></tr>
    <tr><td nowrap><code>BY-21</code></td><td><a href="#by-21">The Cures</a></td><td>A lock with an owner, the old value, and dice, each in about forty lines</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It & Exercises</a></td><td>Killing the lock's holder, and four exercises with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-23</code></td><td><a href="#rf-23">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true instead</td></tr>
    <tr><td nowrap><code>RF-24</code></td><td><a href="#rf-24">Formulas & Glossary</a></td><td>The six sums and the words of this page</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The coffee corner of a school. No computer needed.

<a id="id-01"></a>
## `ID-01` Empty Pot at Ten
<!-- The Idea | A scene | Why forty sensible people end up without coffee -->
In the staff room of a school stands one big coffee pot. Making a new pot takes eight minutes, pouring a cup takes five seconds. So one person makes coffee, and everybody drinks from it. The pot has a card, "fresh until 10:00", because the staff room has a rule: coffee that's older than an hour is poured away.

![An orange coffee maker with a glass jug on a white hotplate, and one switch in front](./figures/coffee-maker.jpg)
*Figure 1: One switch, one jug, and several minutes for a new pot. As long as there's coffee in it, nobody thinks about the minutes. Photo: Tiia Monto, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Coffee_maker_Krups.jpg). Scaled down.*

At ten o'clock the long break starts. It lasts twenty minutes. Mia is the first one in. She looks at the card, pours the old coffee away, and stands in front of an empty pot. Behind her five teachers a minute come through the door, until all forty of the school are there at 10:08.

Next to the pot stands a row of kettles, from the time before the school had a big pot. So everybody who finds the pot empty does the sensible thing: they switch on a kettle for a cup of their own, which takes four minutes. All sockets of the coffee corner hang on one fuse, and that fuse carries two kettles.

![Four pictures. Mia pours the old coffee away. Five kettles are on and the fuse blows. Otto puts the fuse back and everybody presses their button again. The bell rings, and nobody has had coffee](./figures/break.svg)
*Figure 2: One pot at 10:00 would have been enough for all of them at 10:08. Five kettles at once make nothing at all.*

1. At 10:00 the pot is empty.
2. By 10:01 five people have switched on five kettles. The fuse holds for a moment, then it blows: click. The water in all five is lukewarm at best.
3. At 10:05 Otto, the caretaker, puts the fuse back. By now 25 people stand there, and all of them press their buttons. Click.
4. That repeats until the bell rings at 10:20. Nobody has had coffee.

Look at how many come. A new pot takes eight minutes, and five people come each minute, so **5 × 8 = 40 people arrive while there's no coffee**. If a pot took one minute, five would have found it empty, and the other 35 would have found coffee. The crowd is as large as the number who come while the pot is missing. How slowly coffee is made counts just as much as how many people want it.

And look at what Otto's fuse does: nothing. The fuse wasn't the trouble. As long as everybody makes their own, the crowd that blew it the first time stands ready to blow it again.

<a id="id-02"></a>
## `ID-02` Four Ways to Coffee
<!-- The Idea |  | What a note, an old pot, a die and a messenger change -->
The staff room needs a rule so that one person makes coffee and the others don't. Three rules do that, and a fourth helps where the fuse is stronger.

**A note on the pot.** Mia writes "Mia makes coffee" and hangs it on the pot. Whoever sees the note waits. One pot, eight minutes, and coffee for everybody.

The note has a trap. At 10:03 Mia is still looking for the coffee filters when she's called to the telephone, and she doesn't come back. The machine isn't even switched on, but her note hangs there. Everybody reads it, everybody waits politely, and nobody makes coffee. So each note says when it ends: "until 10:10". After that it counts for nothing, and the next person may write one.

![Four pictures. Mia hangs a note that ends at 10:10. She's called to the phone. At 10:10 Theo sees that her time is over and hangs up his own note. At 10:18 there's coffee](./figures/note.svg)
*Figure 3: The end on the note is what saves the break. Without it, forty people would wait for somebody who isn't there.*

**The old pot stays.** Why pour the coffee away before there's a new one? It's an hour old, and for eight more minutes that hurts nobody. Mia makes a new pot, and the others drink the old one meanwhile. Nobody waits at all.

**A die.** Teachers with a free hour drop in all morning. So whoever takes a cup shortly before ten rolls dice. At ten to ten it takes two sixes, at two minutes to ten one six is enough: whoever rolls it starts a new pot. Probably somebody has rolled it before the coffee gets too old. There's no note and nobody in charge, and if Mia is called away, the next one rolls.

**One from each table.** The staff room has eight tables of five. If each table sends one person, there are eight kettles instead of forty. That's better, and on this fuse still six too many: click. In a school with a stronger fuse it would be enough.

The best answer is mostly the second rule together with the first: keep the old pot, and hang up a note with an end, so that only one person makes the new one.

<a id="id-03"></a>
## `ID-03` From Coffee Corner to Web Shop
<!-- The Idea |  | Which part of a computer system is the pot, the kettle and the fuse -->
A web shop shows its ten best sellers on the home page. To find them, its **database** adds up the sales of the last hour, and that's hard work. So the shop does it once and keeps the result in a **cache**, a memory for finished answers. For a minute everybody gets the copy. Then the copy is too old and disappears, and the next visitor's request finds nothing.

![Above, visitors ask the program, which answers from the copy in the cache while the database rests. Below, the copy is gone, and the program sends the same question to the database for every visitor](./figures/web-shop.svg)
*Figure 4: The visitors are the same in both pictures. The only thing that has changed is that one copy ran out of time.*

The program that serves the pages is the teachers. Each request behaves like one of them: it looks for the copy, finds nothing, and starts the hard work itself.

| Word | In the staff room | In plain words |
|---|---|---|
| **Cache** | the pot | a place for finished answers, so that not everybody has to work one out |
| **Expiry** | the card "fresh until 10:00" | the moment at which a copy is too old and disappears |
| **Query** | making coffee | one question to the database, here a slow one |
| **Database** | the sockets and their fuse | the machine that works the answers out, and can only do so much at once |
| **Stampede** | five kettles and a click | many requests work out the same missing answer at the same time |
| **Lock** | the note on the pot | a sign that says who's at work, and until when |
| **Stale** | the old coffee that's still served | a copy past its time that's still good enough |

A stampede has other names, *thundering herd* and *dogpile*. They mean the same crowd.

**Where the picture stops being true.** Kettles don't slow each other down: they run, and then the fuse goes. A database gets slower first. Ten queries that share one processor take ten times as long, so even more requests arrive in the meantime. A kettle fills one cup, while a finished query fills the cache for everybody: the first one that's ready ends the crowd. And a pot runs dry after some cups. A copy can be read as often as you like, and only its age ends it. And a school break has one crowd a day. The copy in the shop ends every minute.

**Where you've met it.** On 10 June 2026 Google's Gemini answered "Something went wrong" to about half of what people typed, and copies that lived for only a minute were part of the reason. [Level 3](#rc-18) tells the story. A good example is the home page of The Guardian: it tells your browser that it may show the old page for six seconds while it fetches the new one. That's the old pot that stays.

**In one breath**: a cache keeps a finished answer so that not everybody has to work it out. When the answer runs out, everyone who comes before the new one is ready tries to work it out at the same time, and together they block the machine, so nobody finishes. The cure is that one does the work while the others get the old answer, and that somebody else takes over if that one disappears.

How many requests is that in a real shop, and how do you write a note that a program can read?

# Level 2: How it works
The staff room grows. It's now Maré, a web shop, and instead of five teachers a minute 2,000 requests a second ask for the best sellers.

These words come up all the time from here on:

- A **server** is a computer that answers other computers. A **request** is one such question, for example for the home page.
- A **core** is the part of a processor that does one job at a time. A database with 24 free cores works on 24 queries at full speed.
- A **key** is the name under which a copy is found, here `home:bestsellers`. A request that finds the copy is a **hit**, one that finds nothing is a **miss**.
- A **connection** is a line between a server and the database. Each query needs one. The lines of one server are its **pool**, and when all are taken, the next query stands in line.
- **ms** is a millisecond, a thousandth of a second.

![Browsers send 2,000 requests a second to 24 servers. Each server looks in the cache for home:bestsellers and has ten connections to the database, which has 24 cores and needs 0.8 s for the query](./figures/parts.svg)
*Figure 5: While the copy is there, only the green arrows are used. A stampede is all the blue ones at once.*

The normal way of one request:

1. The browser asks for the home page. The request lands on one of 24 servers.
2. The server asks the cache for `home:bestsellers`. That takes a quarter of a millisecond.
3. The copy is there. The server puts it into the page and sends it. Done.
4. Once a minute the copy has just expired. Then the server takes one of its ten connections and sends the query. The database works for 0.8 s.
5. The server stores the answer in the cache, for 60 s, and sends the page.

Steps 4 and 5 are written for one request. The code doesn't say what the 1,599 others do that arrive before step 5. That's the whole subject.

## Reference key
| Parameter | Value | Origin |
|---|---|---|
| Key | `home:bestsellers`, the ten best sellers of the last hour. It's on the home page and on every category page | set |
| Reads | 2,000/s for this one key. The product cards of [Cache-Aside](../../caching-strategies/cache-aside/README.md) are other keys, the hottest of them gets 620/s | set |
| Life | fresh for 60 s | set |
| Query | 0.8 s of work for one core | set |
| Servers | 24 with the same program, so 83 reads/s each | set, calc |
| Cache | Redis 8, a widely used program that keeps values under keys in memory, and can hang up a note | set |
| Database | PostgreSQL 17, a widely used database program, with 24 cores free for this kind of work | set |
| Connections | 10 per server, together 240 | set, calc |
| Patience | a request that has no answer after 5 s is given up, and the program cancels its query | set |
| Requests that wait | cost next to nothing: the program puts them aside and serves others meanwhile | set |
| For the cures | an old copy may be served until it's 10 minutes old, a lock ends after 3 s, whoever waits for it looks again every 50 ms | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Maré is invented.

<a id="hf-04"></a>
## `HF-04` Herd Size
<!-- Herd | How the crowd forms | How many requests want to be the one, and which number to shrink -->
The crowd is everyone who comes while the answer is missing. In the staff room that was 5 a minute × 8 minutes = 40. At Maré:

```text
herd = reads per second × seconds until the answer is back
     = 2,000 × 0.8 = 1,600 requests
```

- **How popular the key is and how slow its query is** count equally. A key with 10 reads/s and a query of 2 ms has a herd of 0.02: nearly never two at a time. Most keys need no cure. **calc**
- **The life of the copy isn't in the formula.** A life of ten minutes gives ten times fewer stampedes, and each one is as large as before.
- **Two factors to shrink**: make the query faster (an index, which is a sorted directory for a table, or a total that's kept up to date), or let fewer requests start it. The cures below do the second.
- **1,600 is the smallest herd, not the usual one.** It's right only if the database takes 0.8 s for all of them, as it does for one. It doesn't.

![A graph of waiting requests over ten seconds. With one renewer the line rises to 1,600 and falls to zero at 0.8 seconds. Without protection it rises to 10,000 at 5 seconds and stays there. With endless patience it rises to 15,450 at 7.7 seconds](./figures/waiting.svg)
*Figure 6: The small triangle at the lower left is the herd of the formula. The two others are what happens if everybody asks the database. The blue one falls to zero only if all who wait look into the cache once more. Computed by [stampede.py](stampede.py).*

The middle line never comes down. From second 5 on, each second 2,000 visitors leave without an answer and 2,000 new ones come. Level 3 shows why, step by step.

<a id="cu-05"></a>
## `CU-05` Lock with an End
<!-- Cures | Four doors | How one request works while the others wait, and what the note says -->
Mia's note is a second key in the cache. Whoever manages to create it does the work. The cache can do that in one step: *store this only if nothing is there*. Of 1,600 requests exactly one succeeds.

```python
def bestsellers():
    deadline = now() + 5
    while now() < deadline:
        value = cache.get("home:bestsellers")                      # look
        if value: return value
        me = random_token()                                        # a name that nobody else has
        if cache.set("lock:home:bestsellers", me, nx=True, px=3000):   # nx: only if absent. px: gone after 3,000 ms
            try:
                value = cache.get("home:bestsellers")              # look again
                if not value:
                    value = db.query(BESTSELLERS)                  # 0.8 s
                    cache.set("home:bestsellers", value, ex=60)
                return value
            finally:
                cache.delete_if_equal("lock:home:bestsellers", me)     # only my own note. Level 3 shows the real command
        sleep(0.050)                                               # somebody else is at work
    raise TooSlow
```

Four details decide whether this works:

- **The end** (`px=3000`): if the server dies while it holds the lock, the note disappears after 3 s and somebody else takes over.
- **The second look**: a request may find nothing, then the holder stores the answer and takes the note away, and only then does our request ask for the lock. It gets it, and without a second look it would do all the work again.
- **The name**: suppose the holder is slow, its note expires, and Theo has the lock now. If the first holder then deleted "the lock", it would tear down Theo's note.
- **The wait**: 1,600 requests that look every 50 ms make 1,600 × 20 = 32,000 extra reads per second at the end, all on the one cache server that holds this key (**calc**). A short wait answers sooner, a long one spares the cache. Without a bit of chance in the 50 ms, they also come in waves.

The visitors still wait up to 0.85 s, once a minute. For a home page that isn't good enough, and it doesn't have to be.

<a id="cu-06"></a>
## `CU-06` Old Value, One Renewer
<!-- Cures |  | How nobody waits, and what a second clock has to do with it -->
The old pot stays until the new one is ready. For that a copy needs two clocks: until when it's *fresh*, and until when it may be *served*. Maré keeps the best sellers for ten minutes and calls them fresh for one.

![A time line. From 12:00 to 12:01 the copy is fresh. From 12:01 to 12:10 it's old but still served, while one reader renews it](./figures/two-clocks.svg)
*Figure 7: The first clock says when to renew, the second when to stop serving. The nine minutes between them are the time that a renewal has to succeed.*

A request that finds an old copy tries to take the lock. If it gets it, it starts the renewal in the background. In both cases it answers at once with the old copy.

```mermaid
sequenceDiagram
    autonumber
    participant M as Mia's request
    participant T as Theo's request
    participant C as Cache
    participant D as Database
    M->>C: GET at 12:01:00.000
    C-->>M: copy, 60 s old
    M->>C: take the lock
    C-->>M: OK
    M->>D: query, in the background
    Note over M: answers with the old copy
    T->>C: GET, 0.5 ms later
    C-->>T: the same copy, 60 s old
    T->>C: take the lock
    C-->>T: no, it's taken
    Note over T: answers with the old copy
    D-->>M: new list, after 0.8 s
    M->>C: SET, then delete the lock
```
*Figure 8: Two requests of 1,600. Both answer in under a millisecond, and the database gets one query.*

- **The price** is age: the last visitor before the renewal sees a list that's 60.8 s old instead of 60. **calc**
- **If the renewal fails**, nothing breaks. The old list is served, and the next request tries.
- **It needs an old value.** After a restart of the cache, or for a key that nobody has asked for yet, there's none. Then the lock of the last topic has to do the work, waiting included.
- **A delete destroys the cure.** Programs often delete a copy when the data has changed. On a popular key that removes the old pot and calls the crowd. Mark the copy as old instead: end the first clock and leave the second.
- **Some values mustn't be old**: a balance, the last seat, a permission that was taken away. There only a lock helps, or a source that's fast enough.

[Refresh-Ahead](../../caching-strategies/refresh-ahead/README.md) goes one step further and renews before the first clock ends.

<a id="cu-07"></a>
## `CU-07` Early Refresh by Dice (XFetch)
<!-- Cures |  | How requests renew in time without talking to each other -->
In the staff room, whoever takes a cup shortly before ten rolls dice. In a program each request that finds the copy draws a random number of seconds, mostly a small one and seldom a large one. If the copy won't live that long any more, the request says "I'll do it". So 30 s before the end nobody volunteers, and in the last seconds somebody surely does. The rule fits in one line. It comes from a paper of 2015, whose authors call it XFetch. [[2]](#r2)

```python
entry = cache.get("home:bestsellers")
if entry is None: return renew()                          # nothing there: ask and wait
value, took, end = entry                                  # took: how long the query ran last time, 0.8 s
if -took * log(1 - random()) >= end - now():              # log() of a number below 1 is negative
    in_background(renew)
return value
```

- **The formula only makes the random number of seconds.** `1 - random()` is a number between 0 and 1. The logarithm `log` turns 0.5 into −0.69, 0.1 into −2.3, and 0.001 into −6.9. With the minus in front, half of all requests draw less than 0.69, one of ten draws more than 2.3, and one of a thousand more than 6.9. Times 0.8 s that makes 0.55, 1.8 and 5.5 s.
- **It adapts by itself.** A query of 0.8 s is renewed about 6 s before the end, one of 0.08 s less than a second before. A slow day makes `took` larger, and the renewal starts earlier.
- **About three requests renew, not one**: on average 2.7. With 24 cores nobody notices. **calc**, worked out in [The Die](#xf-14).
- **Nobody waits, nobody gets an old value, and there's no lock** that could be left behind. For that the renewal has to run in the background. If the request does it itself, as in the paper, the two or three who renew wait 0.8 s.
- **It needs readers.** With one read a second, 45 of 100 copies run out before anybody has rolled well enough. That does no harm: a key that's asked for once a second has no crowd. **calc**
- **It doesn't help an empty cache**, since there's no copy to roll for. And if somebody deletes the key, everybody comes at once.

<a id="cu-08"></a>
## `CU-08` Merging in One Server
<!-- Cures |  | What one messenger per table is worth when there are 24 tables -->
Each table sends one person. In a program: requests on the same server that want the same answer share one query. The first one asks, and the others wait for its result inside the program, without the cache and without a lock. Libraries call it *single flight*, and [Request Coalescing](../../../reliability-performance/performance-practice/request-coalescing/README.md) shows how it's built.

- **1,600 queries become 24**, one per server. Here that's exactly as many as the database has cores, so each runs at full speed and all are done after 0.8 s. **calc**
- **For these 0.8 s all 24 cores are busy.** Everything else that the shop asks the database stands behind them.
- **It has no trap.** Nothing has to expire. If the server dies, its own requests die with it, and nobody else notices.
- **It's the cheapest first step**, because it needs no other machine and works with an empty cache too.

It has one condition: few servers. Each of them sends a query, and all queries share the 24 cores. **calc**

| Servers | Queries at once | One query takes | |
|---:|---:|---:|---|
| 24 | 24 | 0.8 s | a core for each |
| 100 | 100 | 0.8 × 100 / 24 = 3.3 s | about four share a core |
| 200 | 200 | 0.8 × 200 / 24 = 6.7 s | longer than the 5 s that visitors wait, so the stampede is back |

<a id="cu-09"></a>
## `CU-09` Choosing a Cure
<!-- Cures |  | Which cure fits which key, as a short list of questions -->
Most keys need none of this. For the few that do, three questions decide.

```mermaid
flowchart TB
    A{"Herd over 1?<br/>reads/s × seconds"} -- no --> B["Do nothing"]
    A -- yes --> C{"May the answer<br/>be a little old?"}
    C -- yes --> F{"Can the shared<br/>cache lock?"}
    C -- no --> E["Lock with an end,<br/>the others wait"]
    F -- yes --> D["Keep the old value,<br/>one renews with a lock"]
    F -- no --> G["Dice"]
    D --> H["For the empty cache:<br/>merge in each server,<br/>limit the pool"]
    G --> H
    E --> H
```
*Figure 9: Follow it once with the best sellers: herd 1,600, a list that's a minute older is fine, Redis can lock, so the old value stays and one renews. The last box is for the day on which there's no old value.*

**`Decision`** for `home:bestsellers`: keep the old value for ten minutes, let one request renew it under a lock of 3 s, and merge requests inside each server for the day on which the cache is empty. The alternative was the lock alone. It costs 1,600 visitors a wait, once a minute, and saves one line of code.

**`Decision`** for the pool: at most 4 connections per server for this slow query, 96 in all, and each request that gets a connection looks into the cache once more before it asks. Then even without any other cure the first answer comes before visitors leave, and it serves all who wait. [Pool against Patience](#sl-12) computes it.

<a id="cu-10"></a>
## `CU-10` Ready-Made Cures
<!-- Cures |  | What a web server, a cache and a browser already do, and which of it is switched off -->
Often you don't have to write any of this. You have to switch it on.

**In the web server.** NGINX is a widely used program that stands between the visitors and your own program and passes requests on. It can keep copies of finished pages. Its lock and its background renewal are both off by default. [[3]](#r3)

```nginx
proxy_cache_lock              on;    # default off: one request per missing page goes through, the others wait
proxy_cache_lock_age          5s;    # default 5s: after that one more request is let through
proxy_cache_lock_timeout      5s;    # default 5s: whoever has waited so long goes through too, and stores nothing
proxy_cache_use_stale         updating error timeout;   # default off: serve the old page while somebody renews it
proxy_cache_background_update on;    # default off: the renewal doesn't keep its visitor waiting
```

Look at the third line. If the program needs longer than 5 s, each request that has waited 5 s goes through on its own. At 2,000 a second that's 2,000 a second from second 5 on, and none of their answers is stored. The lock has then only delayed the stampede.

And the lock guards only a page that isn't in the cache at all, "a new cache element" in the words of the manual. A page that has just expired is still there. For it the fourth line is the cure, and without that line every request goes through, lock or not. [[3]](#r3)[[14]](#r14)

**In HTTP**, the language between browsers and servers, the answer itself carries both clocks. This is the real answer of The Guardian's home page on 23 December 2026, with the two lines that matter here:

```text
GET /international HTTP/1.1
Host: www.theguardian.com

HTTP/1.1 200 OK
Cache-Control: max-age=60, stale-while-revalidate=6, stale-if-error=864000, private
Age: 0
```

- `max-age=60`: fresh for 60 s. That's the first clock.
- `stale-while-revalidate=6`: for 6 s more it may be shown while a new one is fetched. The standard says that a cache *should* try to renew it meanwhile. [[4]](#r4)
- `stale-if-error=864000`: if the site is broken, the old page may be shown for ten days (864,000 / 86,400). [[4]](#r4)
- `Age: 0`: this copy was made just now. A cache on the way counts the seconds here.
- `private`: this copy is for one browser, not for a cache that serves many people.

**In the cache.** memcached is a program that does nothing but keep copies in memory. It can hang up the note while it's being asked. The request is one line, `mg home:bestsellers v N30`: `mg` is "get", `v` is "give me the value", and `N30` is "if there's none, create an empty entry that lives for 30 s". The first who asks gets the letter `W` with the answer: you have *won*, go and work. All others get `Z`: somebody is at work already. With `R10` one of them wins early, when less than 10 s are left. [[5]](#r5) Facebook built the same idea and calls it a lease, a permission that ends. It took the peak on such keys from 17,000 queries a second to 1,300: [Facebook's Leases](../../caching-strategies/cache-aside/README.md).

**Varnish**, a cache for web pages, merges requests for the same page without being told, and serves old pages for as long as a setting called `grace` allows. That's the time between the two clocks. [[6]](#r6)

Why does the line in Figure 6 never come down, although the database works all the time?

# Level 3: Under the hood
One minute past twelve in slow motion, the bytes of a lock, the arithmetic of a die, and two real outages.

<a id="sl-11"></a>
## `SL-11` Five Seconds after 12:01
<!-- Slow Motion | Millisecond by millisecond | Why the database works all the time and nobody gets an answer -->
Otto puts the fuse back, and it blows again. This is the same moment in Maré's database. Mia's request is the first that finds nothing, and Theo's is the second, half a millisecond later. No cure is switched on.

![Slow motion in eight steps. The copy ends, Mia's and Theo's requests ask the database, after 12 ms the cores are shared, after 120 ms all 240 connections are taken, and after 5 seconds Mia's query is canceled with 527 of 800 ms done](./figures/herd.svg)
*Figure 10: Watch the line "Mia's query". It gets slower with every request that joins, and it's thrown away when two thirds are done.*

| After 12:01:00.000 | What happens | Mia's query has got |
|---:|---|---:|
| 0 | the copy ends, Mia's request finds nothing | 0 of 800 ms |
| 0.5 ms | Theo's request finds nothing either | 0.5 ms |
| 12 ms | 24 queries run, one per core. From here on they share | 12 ms |
| 120 ms | all 240 connections are taken, ten queries per core | 39 ms |
| 800 ms | alone, the query would be done. 1,361 requests stand in line | 107 ms |
| 2,000 ms | 3,761 in line | 227 ms |
| 5,000 ms | Mia's visitor has waited 5 s. The query is canceled, its work is lost | 527 ms |

```text
$ python3 stampede.py slow
     0 ms       1 came    1 run       0 in line   Mia's query has    0 of 800 ms
    12 ms      25 came   25 run       0 in line   Mia's query has   12 of 800 ms
   120 ms     241 came  240 run       1 in line   Mia's query has   39 of 800 ms
   800 ms   1,601 came  240 run   1,361 in line   Mia's query has  107 of 800 ms
 2,000 ms   4,001 came  240 run   3,761 in line   Mia's query has  227 of 800 ms
 5,000 ms  10,000 came  240 run   9,760 in line   Mia's query has  527 of 800 ms
visitors with endless patience: first result after 7.73 s, 15,452 have come (closed form 7.72 s)
their queries, if nobody looks again: 15,452 x 0.8 s / 24 cores = 515 s of work
visitors who leave after 5 s: first result after None, 1,200,000 have come in 600 s, 1,190,240 queries were started
```

By hand, for the row at 5 s. Until 12 ms the query has a core alone, 12 ms of work. While the crowd grows from 24 to 240, it gets a smaller share each moment, 12 × ln(240 / 24) = 27.6 ms. From 120 ms on it has a tenth of a core: (5,000 − 120) / 10 = 488 ms. Together 527.6 of 800 ms. **calc**

- **After that it gets worse.** The free connection goes to the request that has waited longest. It has waited 4.88 s and has 0.12 s left, enough for 12 ms of work. So from second 5 on the database starts 2,000 queries a second and finishes none. **calc**
- **Every core is busy, and nothing comes out.** A chart of the processor shows 100 %, exactly as on a good busy day. Look at *finished* queries.
- **It doesn't end by itself.** After ten minutes 1.2 million requests have come and none was answered. The cause, one expired copy, is long past. A system that stays broken after its cause is gone is called a [metastable failure](../../../reliability-performance/failure-modes/metastable-failures/README.md).
- **It needs a program that cancels.** PostgreSQL by default goes on working for a visitor who has left: its limit on the time of a query and its check whether the other side is still there are both off. [[12]](#r12)[[13]](#r13) Then the first query is ready after 7.7 s, and if the program still stores the answer, the crowd ends. Many teams set a limit, for good reasons, and so did Maré. A limit without one of the cures turns 8 bad seconds into an outage.
- **More patience doesn't save it either.** If nobody gave up, the first answer would come after 7.7 s. By then 15,452 requests have come. All of them found nothing, so if the program doesn't look into the cache again before it asks, they're all still going to ask: 515 s of work, while the answer has been there for a long time.
- **Other pages stop as well.** They need a connection from the same pool of ten, and the best sellers hold all ten.

<a id="sl-12"></a>
## `SL-12` Pool against Patience
<!-- Slow Motion |  | Why fewer connections give the answer sooner, and how many are too many -->
The staff room's fuse carries two kettles. If there were only two in the room, it would never blow, and after four minutes the first two cups would be ready. A pool is the number of kettles. And a query does more than a kettle: the first one that finishes serves everybody.

A query in the crowd takes about its own time × connections / cores. With 240 connections and 24 cores that's 0.8 × 10 = 8 s. The exact 7.7 s are a little less, because the first queries start while the crowd is still small. **calc**

![A graph of the time until the first result against the number of connections. It rises evenly from 0.8 s at 24 connections to 11.6 s at 360 and crosses the 5 second line of patience at about 150](./figures/pool.svg)
*Figure 11: Below the line one query finishes in time, and all others find the copy, if they look once more. Above it none ever finishes. Computed by [stampede.py](stampede.py).*

```text
$ python3 stampede.py pools
connections  a query takes  first result, visitors leave after 5 s  lost in line
         24       0.80 s    0.80 s                                  1,456
         48       1.58 s    1.58 s                                  3,024
         96       3.13 s    3.13 s                                  6,173
        144       4.67 s    4.67 s                                  9,201
        168       5.44 s    never                                   -
        240       7.73 s    never                                   -
        480      15.29 s    never                                   -
```

The last column, *lost in line*, is a trap. With 96 connections the copy is there after 3.1 s, but the 6,173 requests in line have already decided to ask. Only the 96 whose queries ran get their answer, and the others give up one after another in front of a full cache. The cure is a second look: whoever gets a connection looks into the cache again before the query starts. Then nobody gives up.

The border is where a query in the full crowd takes as long as visitors wait:

```text
largest pool = patience × cores / time of the query = 5 × 24 / 0.8 = 150 connections
```

That's 6 for each of the 24 servers. Maré takes 4, so 96: the first answer comes after 3.1 s, and there's room for a query that runs longer than usual.

Does a real database behave like this? [bench.py](bench.py) lets 1 to 128 connections ask PostgreSQL 17 the same question, "the ten products with the most sales among 600,000 order lines", again and again. The machine is an Apple M1 Max with 8 fast and 2 slow cores. Expected: flat up to about 8, then in proportion.

```text
$ python3 bench.py
connections  one query takes  queries/s
          1            69 ms         14
          4            70 ms         57
          8            80 ms         99
         16           192 ms         83
         32           398 ms         80
         64           687 ms         93
        128          1726 ms         74

What the database shows at 64 connections:
 count |                    query
-------+----------------------------------------------
    64 | SELECT product_id, sum(quantity) FROM order_
(1 row)
```

- **The last column is the message.** From 16 connections on the database finishes 74 to 93 queries a second, whether 16 ask or 128. More connections add only waiting: 128 / 74 per second = 1,726 ms. That's [Little's law](../../../reliability-performance/performance-laws/littles-law/README.md).
- **Up to eight connections the queries hardly disturb each other**, since each finds a fast core. From 16 on, twice as many connections take about twice as long.
- **The lower part is how a stampede looks from inside the database**: one text, dozens of times.

**A pool of its own.** If the slow query has its own small pool, it can't take the connections of the other pages. Houses do that with electricity.

![Two rows of black circuit breakers in a gray metal panel](./figures/breaker-panel.jpg)
*Figure 12: One breaker per circuit. If the kettles blow theirs, the light stays on. A pool per kind of query does the same, and is called a [bulkhead](../../../reliability-performance/resilience-patterns/bulkheads/README.md). Photo: Where at English Wikipedia, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:OpenClosedPanelboardEEUU(GE)CloseupTop.jpg). Scaled down.*

The limit protects the database whatever the cache does. It's the only cure on this page that also works against a crowd that nobody thought of.

<a id="lk-13"></a>
## `LK-13` Lock on the Wire
<!-- The Lock | Bytes and seconds | Which bytes make a note that only its owner can take away, and how long it may hang -->
A note needs a name, an end, and somebody who takes down only their own. Between a program and Redis that looks like this. The two bytes that end each line, `\r\n`, are printed as `|`.

```text
$ python3 wire.py
Mia     90 bytes  *6|$3|SET|$21|lock:home:bestsellers|$16|9f3c61d27b04e8a5|$2|NX|$2|PX|$4|3000|
Redis    5 bytes  +OK|
Theo    90 bytes  *6|$3|SET|$21|lock:home:bestsellers|$16|11d0a6be5520c97f|$2|NX|$2|PX|$4|3000|
Redis    5 bytes  $-1|
Mia     76 bytes  *4|$5|DELEX|$21|lock:home:bestsellers|$4|IFEQ|$16|9f3c61d27b04e8a5|
Redis    4 bytes  :1|
```

- `*6` says that six words follow, and `$21` that the next one has 21 bytes. The sum for Mia's note: 4 + 9 + 28 + 23 + 8 + 8 + 10 = 90 bytes.
- `NX` means "only if the key doesn't exist", `PX 3000` "gone after 3,000 ms". Both are part of one command. An older recipe sets the key first and the end with a second command. If the program dies between the two, the note has no end.
- `$-1` is "nothing": Theo's note wasn't stored, because Mia's hangs there.
- `DELEX ... IFEQ` deletes only if the value is still Mia's token. It answers `:1` if it did and `:0` if not. [[7]](#r7) It exists since Redis 8.4, like the `IFEQ` of `SET`. Before that, a small script on the server compares and deletes in one step. [[8]](#r8)

**How long may the note hang?** The holder is killed after 0.4 s, by a deploy for example. What then depends on that one number.

![Two time lines. With a life of 3 s, somebody takes over and the answer is there after 3.8 s, before the first visitor gives up. With a life of 10 s, 11,600 requests give up](./figures/orphan.svg)
*Figure 13: The dead holder is Mia at the telephone. With 3 s everybody still gets an answer, with 10 s nobody who comes in the first 5.8 s does.*

With 10 s the answer is there at 10 + 0.8 = 10.8 s. Whoever came before 10.8 − 5 = 5.8 s has given up: 5.8 × 2,000 = 11,600 requests. **calc**

```text
usual time of the query  <  life of the lock  <  patience − time of the query
                    0.8  <  3                 <  5 − 0.8 = 4.2
```

- **Too short is the smaller mistake.** If the query runs longer than the note, a second one starts beside it. That's two queries instead of one, and no harm. This lock saves work, and nothing becomes wrong if two hold it. Where two holders would do damage, such as paying out money twice, a note with an end isn't enough: [Distributed Locks & Fencing Tokens](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md).
- **A query that has become slow is the real danger.** Say it takes 60 s on a bad day. A new one starts every 3 s, until 20 of them hold 20 of the 24 cores for one list. If each is canceled after 5 s, at most two run, but none ever finishes: the old list is served until 12:10, and then everybody waits. So give the renewal in the background a time limit of its own, longer than the visitors' patience, let the lock outlive it, and sound an alarm when renewals fail. **calc**
- **With the old value the same accident is invisible.** The old list is served for 3.8 s, until the next one has renewed it.

<a id="xf-14"></a>
## `XF-14` The Die
<!-- The Die | The arithmetic | How early the first request renews, and why it's three and not one -->
Whoever rolls a high number makes the coffee. The die of XFetch has one formula, and everything else follows from it.

A request renews if −Δ · β · ln(random) is at least as large as the time that's left. Δ is how long the query takes, 0.8 s, and β is a wheel to turn, normally 1. The chance for that is

```text
chance per read = e^(−time left / (Δ · β))
```

One row by hand, 4 s before the end: 4 / 0.8 = 5, and e⁻⁵ = 0.0067. Each single request says "me" in 0.67 % of cases. But 2,000 of them come in a second, so 13.5 renewals would start per second.

![A graph with a logarithmic axis. Twelve seconds before the end hardly any refresh starts, one per second at about 6 seconds, and 2,000 per second at the end. A line marks the average first refresh at 6.4 seconds](./figures/dice.svg)
*Figure 14: Each grid line upward is ten times more. The curve reaches one per second at about 6 s before the end, and that's where the first renewal usually happens. Computed by [stampede.py](stampede.py).*

```text
$ python3 stampede.py dice
seconds left  chance per read  refreshes that start per second
          12        0.00003%       0.001
           8        0.00454%       0.091
           6        0.05531%       1.106
           4        0.67379%      13.476
           2        8.20850%     164.170
           1       28.65048%     573.010
beta 0.5: first refresh  2.9 s early (formula  2.9), 7.4 queries (formula 7.4), most in 300 runs 33
beta   1: first refresh  6.4 s early (formula  6.4), 2.6 queries (formula 2.7), most in 300 runs 13
beta   2: first refresh 13.7 s early (formula 13.8), 1.6 queries (formula 1.6), most in 300 runs 8
    1 reads/s: nobody rolls in time in  44.933% of the lifetimes
    5 reads/s: nobody rolls in time in   1.832% of the lifetimes
   20 reads/s: nobody rolls in time in   0.000% of the lifetimes
 2000 reads/s: nobody rolls in time in   0.000% of the lifetimes
5,000 rounds, requests at even distances: 2.75 queries on average (e = 2.72)
5,000 rounds, requests at random        : 2.73 queries on average (e = 2.72)
```

- **When?** On average Δ · β · (ln(reads per second × Δ · β) + 0.58) before the end: 0.8 × (ln 1,600 + 0.58) = 6.4 s. The new copy is stored 0.8 s later, so a copy is replaced after 60 − 6.4 + 0.8 = 54.4 s. With one renewer it's 60.8. That makes 12 % more rounds, each with 2.7 queries: three times as many queries as with a lock, and still only about three a minute. **calc**
- **Why not just one?** While the first query runs for 0.8 s, the others don't know about it and go on rolling, at chances that rise. On average e^(1/β) queries start, so 2.7. The last two lines above count it in 5,000 rounds each. The paper gives about 2.4, which seems a little low: its proof takes the chance at the start of each stretch of 0.8 s and leaves it there, while it really goes on rising. [[2]](#r2)
- **The unlucky case**: 13 at once in 300 rounds. With 24 cores that's fine. With 2 it isn't: then the queries slow each other down, and even more join.
- **β = 2** starts at 13.7 s and brings the 2.7 down to 1.6. It's the choice for a database with few cores.
- **In the code** `random()` may return exactly 0, and the logarithm of 0 is an error. That's why it says `log(1 - random())`.

Cloudflare explained the method in December 2024 with an example: a picture that's kept for a day and renewed by chance in its last five minutes. They use a version of it in one program of their own that can't use the built-in renewal, "as no new component has to be built". For most sites, they add, the ready-made cures of a cache are enough. [[9]](#r9)

<a id="me-15"></a>
## `ME-15` Synchronized Expiry & Cold Start
<!-- Many Keys | A million at once | What a crowd looks like that no lock can hold -->
So far one pot was empty. Now all pots of the school are empty at the same minute, because somebody filled them all at the same time.

A nightly job is the usual cause. Say it writes Maré's one million most-read fragments (pieces of pages) in ten seconds, each with the same life of 24 hours. Exactly one day later all of them end in the same ten seconds. No key has a crowd of its own, so a lock per key lets everybody through.

![A graph of misses per second. With the same life for all, the misses rise to 23,000 a second after ten seconds and stay above the free 11,000 until second 28. With 10 percent spread the line lies on zero](./figures/expiry.svg)
*Figure 15: The same million copies, and the same day of life. The flat line at the bottom is what a little chance in the life does. Computed by [stampede.py](stampede.py), with the popularity of [Cache-Aside](../../caching-strategies/cache-aside/README.md).*

```text
$ python3 stampede.py expiry
these fragments get 46,380 reads/s
same life for all: 22,958 misses/s at second 10, above the free 11,000/s from second 4.0 to 28.5, 15,724 on average there
24 h +/- 10 %:     at most 58 misses/s, for 4.8 hours
```

The database can do 12,000 of these small loads a second, and the normal misses take 1,000 of them. So for 24 s more arrives than fits, on average 1.4 times as much and at the peak twice as much. If each life is drawn between 21.6 and 26.4 h, a million ends are spread over 4.8 h: 1,000,000 / 17,280 s = 58 a second. **calc** One line does it:

```python
life = 86_400 * random.uniform(0.9, 1.1)     # one day, 10 % more or less
```

| What ended | Example | What doesn't help | What does |
|---|---|---|---|
| **one popular key** | the best sellers at 12:01 | a random life: it's still one key | old value with one renewer, lock, dice |
| **many keys at the same time** | a nightly job that writes them together | a lock per key | a life with chance in it |
| **everything** | the cache restarts empty, or a new version of the program changes all key names | old values, dice and a random life: there's nothing there | let in a part of the visitors, fill the cache first, a limit in front of the database |

The third row is the worst. With 100,000 reads a second and an empty cache, 100,000 loads want to go where 12,000 fit. Someone has to say no to 88 of 100, and raise that share as the cache fills. [Cache Warm-Up](../../caching-strategies/cache-aside/README.md) computes how long that takes, and [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md) shows how to say no.

Facebook had to do it by hand in September 2010. Crowds on one broken value kept its databases down, and the way out was to switch the site off and let people back in slowly. [[10]](#r10)

<a id="cm-16"></a>
## `CM-16` Four Cures, One Key
<!-- Compared | The same minute | What each cure costs in queries, waiting and age, and what happens if its worker dies -->
The same eight seconds after 12:01:00.000, once with each cure. The simulation sends 2,000 requests a second to 24 servers and counts.

```text
$ python3 stampede.py cures
way                                queries  at once  longest wait  oldest answer  failed
merge inside each server                24       24       0.80 s        60.0 s        0
lock, others look every 50 ms            1        1       0.80 s        60.0 s        0
old value, one renewer                   1        1       0.00 s        60.8 s        0
  the same, no old value there           1        1       0.80 s        60.0 s        0
lock of 3 s, its holder dies             2        1       3.80 s        60.0 s        0
old value, the renewer dies              2        1       0.00 s        63.8 s        0
lock of 10 s, its holder dies            2        1       5.00 s        60.0 s   11,680
```

| | Queries | Longest wait | Oldest answer | The worker dies | Empty cache |
|---|---:|---:|---:|---|---|
| **no cure** | without end | 5 s, then an error | none | makes no difference | the same herd |
| **merge in each server** | 24 | 0.8 s | 60 s | its own server's requests fail | works |
| **lock of 3 s** | 1 | 0.85 s | 60 s | 3.85 s of waiting | works |
| **old value, one renewer** | 1 | 0 | 60.8 s | nobody notices, 63.8 s | falls back to the lock |
| **dice** | 2.7 | 0 | 60 s, usually 54.4 | the next one rolls | doesn't help |

The table counts up to one look of 50 ms more than the simulation, for a request that has just missed the answer. "Oldest answer" counts from the moment of storing.

- **Two cures have a zero under "longest wait"**, and both need a copy that's still there. That's the reason to keep copies longer than they're fresh.
- **The dead worker costs most where everybody waits for one.** With a lock of 10 s, 11,680 requests failed. The sum by hand says 11,600. The 80 others came a moment later, and their last look fell just before the answer.
- **No single row wins.** The old value fails on an empty cache, and merging works there. That's why Maré combines them.

<a id="cm-17"></a>
## `CM-17` Detection & Load Test
<!-- Compared |  | How to see a stampede before the visitors do, and how to cause one on purpose -->
A stampede of 0.8 s hides in every chart that shows averages per minute. These four numbers show it:

| Look at | Healthy | A stampede |
|---|---|---|
| queries for the same key at the same time | 0 or 1 | dozens or more |
| started minus finished queries per second | about 0 | rises, and stays |
| processor of the database, one point per second | even | a tooth every 60 s |
| requests that wait for a connection | about 0 | hundreds |

The tooth is the friendly warning. As long as it's there, the crowd still clears itself. It becomes an outage on the day when the query is slower or the visitors are more, and Figure 11 says how far away that day is.

**The test** takes three commands, in a copy of the system with real traffic numbers:

1. Delete the hottest key at full load. Count its queries: 1, or 24 if servers merge.
2. Kill the server that holds the lock. The longest wait has to stay under the visitors' patience.
3. Empty the whole cache. The limit in front of the database has to hold, and the share of answered requests has to rise by itself.

`redis-cli --hotkeys` finds candidates, but only if Redis is set to make room by frequency of use (a `maxmemory-policy` with `lfu`). [[15]](#r15) Since Redis 8.6 the command `HOTKEYS` can measure for a while which keys cost the most processor time and traffic. [[16]](#r16) The program's own counter of misses per key is better than both, because it can also say how long each query took.

<a id="rc-18"></a>
## `RC-18` Google Gemini, 10 June 2026
<!-- Real Cases | What really happened | How copies with a life of one minute helped to break an assistant for seven hours -->
**What people saw.** Whoever asked Gemini something that morning got "Something went wrong", in about half of all attempts. It lasted 6 hours and 55 minutes, on the web, on phones and in Chrome. [[1]](#r1)

**What happened inside.** Gemini keeps a list of its tools and their versions in a database. In front of it, each program kept copies in its memory, and a copy lived for **one minute**. The database was already close to its limit when the number of requests rose. Google's report describes a circle:

```mermaid
flowchart TB
    A["More requests, database<br/>close to its limit"] --> B["Queries fail,<br/>up to 60 %"]
    B --> C["Copies end after 1 min<br/>and can't be renewed"]
    C --> D["Hit rate falls to 50 %"]
    D --> E["Over 10 times as many<br/>database calls"]
    E --> B
```
*Figure 16: The first box is Google's trigger. The other four feed each other: failed queries leave nothing to store, so more queries follow.*

**The causes.** Google names two. The first was an index, the sorted directory of a table: many rows had the same or an empty value there, so they all lay on a few machines, and these were overrun. The second was the life of one minute. A failed query means that there's nothing to store, so the next request asks again. Ten times as many calls and a hit rate of 50 % fit together if about 95 % were hits before: 50 % misses are ten times 5 %. **calc**, assuming the same number of requests. Google doesn't publish the rate before.

| Pacific time | |
|---|---|
| 03:30 | errors begin (the preliminary report says 03:20) |
| in between | limits on calls to the overrun machines, so that the caches can recover |
| | values in the index spread out |
| | life of a copy raised from **1 to 20 minutes** |
| | shorter deadlines for database queries, so that waiting ones don't pile up |
| 10:25 | error rate back to normal. Google confirms the full recovery later, 14 hours and 49 minutes after the start |

**Announced**: caches that behave differently when the database is in trouble, better alarms for uneven load, and *query coalescing*, which is the merging of [Merging in One Server](#cu-08). [[1]](#r1)

The 1 to 20 minutes shrink the number of renewals by up to twenty. They don't shrink the crowd at a single end. For that Google announced the merging. What would have kept the old copies in place is the second clock: a failed renewal then costs age and not an answer.

**In the staff room**: the pot was thrown out after a minute, the fuse was nearly at its limit already, and each blown fuse meant one more pot that wasn't there.

<a id="rc-19"></a>
## `RC-19` Honeycomb, 25 July 2023
<!-- Real Cases |  | How a cache that slowly went empty locked up a database -->
**What people saw.** Honeycomb collects measurements from other companies' programs. From 13:40 to 14:48 UTC nothing could be sent, stored or looked at: a complete outage of 68 minutes, "the most severe we've had since we had paying customers". [[11]](#r11)

**What happened inside.** For each arriving record the program has to know its schema, the list of its fields. The schemas lie in a MySQL database, with a shared cache in front. The cache knew what to keep warm from a time stamp, "last written", which another part of the system kept setting in the database.

| Time | |
|---|---|
| 24 July, late | the storage system is switched to its second cluster, a routine change |
| in the night | the time stamps are no longer written. The cache slowly loses what it should keep warm. Pages get a little slower, and it's left for the morning |
| in the morning | the engineers find missing writes and flip a switch back. It has no effect: a host that was once told to stop never starts again until it's rebooted |
| 25 July, 13:40 | the restart is prepared. Before it runs, the database locks up, and all connections are gone |
| after that | all traffic is blocked. The database can't be saved, and a copy takes over |
| | the time stamps of all schemas of the last day are set to "now" by hand, so the cache fills itself |
| 14:48 | traffic is let in again |

**The cause.** Three things in a row: the switch with its mistake, the cache that emptied, and a rare [deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md) inside MySQL, two threads that wait for each other forever. Honeycomb can't say for certain how the deadlock came about. They think that the flood of reads made it more likely. [[11]](#r11)

**What was changed**: the switch to the new storage system was completed, and all code that could turn off the writes behind the cache was removed. The engineers also expect to be faster next time, because they learned that handing over to the database's copy is the quickest way out of such a lock-up. [[11]](#r11)

**The decision to learn from** is the order of the repair. "Bringing ingest back without a cache would make it go down again", so they opened the door last: first the database, then the cache, then the traffic. That's the third row of the table in [Synchronized Expiry & Cold Start](#me-15).

**In the staff room**: Otto kept the door shut, repaired the fuse, had one full pot made, and only then let the teachers in.

Can you build a crowd like this, watch it get nothing, and then cure it in four ways?

# Build your own
A stampede and its four cures in about 180 lines of Python, in five small files. You need Python 3.9 or later and nothing else. Put all files into one folder, under the name in their run line. The numbers are Maré's, ten times faster and smaller: a query of 80 ms, visitors who leave after 0.5 s, a lock of 0.3 s, 2 cores and 20 connections, so again ten queries per core.

<a id="by-20"></a>
## `BY-20` The Crowd
<!-- Build Your Own | In five steps | 200 readers, one missing value, and a database that shares its cores -->
**Step 1.** A thread is a part of a program that runs beside the others. 200 of them play the readers. They wait at a gate (`Barrier`) and start at the same moment. Each one looks, finds nothing, and asks.

```python
# Step 1: 200 readers, one missing value, and everybody asks the database
import threading, time

def crowd(read, n=200):
    """n readers at the same moment. Prints how many got an answer."""
    gate, waits = threading.Barrier(n), []
    def one():
        gate.wait()
        start = time.monotonic()
        try:
            read()
            waits.append(time.monotonic() - start)
        except TimeoutError:
            pass
    readers = [threading.Thread(target=one) for _ in range(n)]
    for r in readers: r.start()
    for r in readers: r.join()
    longest = f"longest wait {max(waits):.2f} s" if waits else ""
    print(f"{n} readers: {len(waits)} answered, {n - len(waits)} gave up", longest)

if __name__ == "__main__":
    cache, queries = {}, []

    def read():
        value = cache.get("home")            # look
        if value is None:
            queries.append(1)
            time.sleep(0.080)                # ask: a query of 80 ms
            value = cache["home"] = "top ten"    # store
        return value

    crowd(read)
    crowd(read)
    print("queries:", len(queries))
```

```text
$ python3 step1.py
200 readers: 200 answered, 0 gave up longest wait 0.09 s
200 readers: 200 answered, 0 gave up longest wait 0.00 s
queries: 200
```

200 queries for one value. The second crowd finds the copy and asks nothing. All got their answer after a good 80 ms, because `sleep` doesn't get slower when 200 threads do it. A database does.

**Step 2.** This one has 2 cores and 20 connections. Each query consists of ten pieces, and a piece takes longer when many queries run. A `Semaphore` is a box with 20 tokens: a query takes one out, and waits if the box is empty. That's the pool.

```python
# Step 2: a database with 2 cores and 20 connections, and readers who leave after 0.5 s
import threading, time
from step1 import crowd

class Database:
    def __init__(self, cores=2, connections=20):
        self.cores, self.running, self.started, self.finished = cores, 0, 0, 0
        self.pool, self.guard = threading.Semaphore(connections), threading.Lock()

    def query(self, deadline):
        if not self.pool.acquire(timeout=max(0, deadline - time.monotonic())):
            raise TimeoutError("no free connection")
        if time.monotonic() > deadline:
            self.pool.release()
            raise TimeoutError("a connection, but too late")
        with self.guard: self.started += 1; self.running += 1
        try:
            for piece in range(10):          # ten pieces of 8 ms, slower when the cores are shared
                time.sleep(0.008 * max(1, self.running / self.cores))
                if time.monotonic() > deadline:
                    raise TimeoutError("the reader has left")
            self.finished += 1
            return "top ten"
        finally:
            with self.guard: self.running -= 1
            self.pool.release()

if __name__ == "__main__":
    db, cache = Database(), {}

    def read():
        if "home" not in cache:
            cache["home"] = db.query(time.monotonic() + 0.5)
        return cache["home"]

    for wave in range(3): crowd(read)
    print("queries:", db.started, "started,", db.finished, "finished")
```

```text
$ python3 step2.py
200 readers: 0 answered, 200 gave up
200 readers: 0 answered, 200 gave up
200 readers: 0 answered, 200 gave up
queries: 60 started, 0 finished
```

Three crowds, 600 readers, no answer. In each crowd 20 queries started and were given up: with 20 on 2 cores a query needs 0.8 s, and readers leave after 0.5. That's Figure 10 on your own computer. A fourth crowd would change nothing.

<a id="by-21"></a>
## `BY-21` The Cures
<!-- Build Your Own |  | A lock with an owner, the old value, and dice, each in about forty lines -->
**Step 3.** The note on the pot. `Cache` has the four commands that you know from Redis, and `read` is the program of [Lock with an End](#cu-05).

```python
# Step 3: a lock with an owner and an end
import threading, time, uuid
from step1 import crowd
from step2 import Database

class Cache:
    """Values with an end. The four commands are GET, SET, SET ... NX PX and DELEX ... IFEQ of Redis."""
    def __init__(self): self.data, self.guard = {}, threading.Lock()
    def get(self, key):
        value, end = self.data.get(key, (None, 0))
        return value if time.monotonic() < end else None
    def set(self, key, value, life): self.data[key] = (value, time.monotonic() + life)
    def set_if_absent(self, key, value, life):
        with self.guard:
            if self.get(key) is not None: return False
            self.set(key, value, life)
            return True
    def delete_if(self, key, value):
        with self.guard:
            if self.get(key) == value: del self.data[key]

def read(db, cache, lock_life=0.3, dies=False):
    deadline = time.monotonic() + 0.5
    while time.monotonic() < deadline:
        value = cache.get("home")
        if value is not None: return value
        me = uuid.uuid4().hex                              # my name on the note
        if cache.set_if_absent("lock:home", me, lock_life):
            if dies and db.started == 0:
                db.started += 1
                raise TimeoutError("killed, and the note stays")
            try:
                value = cache.get("home")                  # look again: somebody may have just finished
                if value is None:
                    value = db.query(deadline)
                    cache.set("home", value, 5)
                return value
            finally:
                cache.delete_if("lock:home", me)           # only my own note
        time.sleep(0.010)                                  # wait, then look again
    raise TimeoutError

if __name__ == "__main__":
    db, cache = Database(), Cache()
    crowd(lambda: read(db, cache))
    print("queries:", db.started)
```

```text
$ python3 step3.py
200 readers: 200 answered, 0 gave up longest wait 0.11 s
queries: 1
```

The same database and the same crowd: one query, and everybody has an answer after about a tenth of a second.

**Step 4.** The old pot stays. The new line is `if cache.get("home:fresh") is None`: the second clock.

```python
# Step 4: everybody gets the old value while one renews it
import threading, time, uuid
from step1 import crowd
from step2 import Database
from step3 import Cache, read as read_with_lock

FRESH, KEPT = 0.6, 5.0                                     # seconds

def renew(db, cache, me):
    try:
        cache.set("home", db.query(time.monotonic() + 0.5), KEPT)
        cache.set("home:fresh", "yes", FRESH)
    except TimeoutError:
        pass                                               # the old value stays, the next reader tries
    finally:
        cache.delete_if("lock:home", me)

def read(db, cache):
    value = cache.get("home")
    if value is None: return read_with_lock(db, cache)     # nothing old there: wait as in step 3
    if cache.get("home:fresh") is None:
        me = uuid.uuid4().hex
        if cache.set_if_absent("lock:home", me, 0.3):
            threading.Thread(target=renew, args=(db, cache, me)).start()
    return value                                           # fresh or old, but at once

if __name__ == "__main__":
    db, cache = Database(), Cache()
    cache.set("home", "yesterday's top ten", KEPT)         # old already
    crowd(lambda: read(db, cache))
    time.sleep(0.2)
    print("queries:", db.started, "| now in the cache:", cache.get("home"))
```

```text
$ python3 step4.py
200 readers: 200 answered, 0 gave up longest wait 0.01 s
queries: 1 | now in the cache: top ten
```

Nobody waited for the query. The 200 readers saw yesterday's list, and the next one sees the new list.

**Step 5.** Dice instead of a note. One loop reads about 900 times a second. The database gets 8 cores here, because dice start more than one query.

```python
# Step 5: dice instead of a lock (XFetch)
import math, random, threading, time
from step2 import Database

LIFE = 1.0
db, value, took, end = Database(cores=8), "top ten", 0.08, time.monotonic() + LIFE
found_nothing, rounds = 0, []

def renew():
    global value, took, end
    start = time.monotonic()
    try:
        value = db.query(start + 0.5)
        took, end = time.monotonic() - start, time.monotonic() + LIFE
    except TimeoutError:
        pass                                               # the next reader rolls too

def read():
    global found_nothing
    left = end - time.monotonic()
    if left <= 0: found_nothing += 1
    if -took * math.log(1 - random.random()) >= left:      # the die: rarely long before the end, often just before it
        if not rounds or left > rounds[-1][-1]: rounds.append([])
        rounds[-1].append(left)
        threading.Thread(target=renew).start()
    return value

if __name__ == "__main__":
    random.seed(1)
    while len(rounds) < 4:                                 # about 900 reads a second, until round 4 begins
        read()
        time.sleep(0.001)
    for n, r in enumerate(rounds[:3], 1):
        print(f"round {n}: {len(r)} queries, the first {r[0]:.2f} s before the end")
    print("readers who found an expired value:", found_nothing)
```

```text
$ python3 step5.py
round 1: 2 queries, the first 0.35 s before the end
round 2: 9 queries, the first 0.58 s before the end
round 3: 3 queries, the first 0.44 s before the end
readers who found an expired value: 0
```

How many queries a round has is luck, and it's different each time you start it: mostly 2 to 5, now and then around ten. The last line is what counts. No reader ever found the value gone, and there's no lock in this program.

<a id="by-22"></a>
## `BY-22` Break It & Exercises
<!-- Build Your Own |  | Killing the lock's holder, and four exercises with answers -->
**Break it.** Kill the reader who holds the lock. In `step3.py`, `dies=True` makes the first one disappear without taking its note down.

```python
# Break it: the reader who holds the lock is killed
from step1 import crowd
from step2 import Database
from step3 import Cache, read

for life in (0.3, 1.0):
    db, cache = Database(), Cache()
    print(f"lock with a life of {life} s:")
    crowd(lambda: read(db, cache, lock_life=life, dies=True))
```

```text
$ python3 break1.py
lock with a life of 0.3 s:
200 readers: 199 answered, 1 gave up longest wait 0.41 s
lock with a life of 1.0 s:
200 readers: 0 answered, 200 gave up
```

With 0.3 s only the dead one has no answer, and the others waited for the rest of the note's life and then for one query. With 1.0 s the note outlives everyone's patience, and one dead reader takes 199 others with it.

**1. By hand.** Another key of Maré has 300 reads/s and a query of 2 s. How large is its herd? How many connections may its pool have at most, if visitors wait 5 s?

<details><summary>Answer</summary>

The herd is 300 × 2 = 600 requests. The largest pool is patience × cores / time of the query = 5 × 24 / 2 = 60 connections, so 2.5 per server. Take 2, which makes 48 in all. The slower query allows a smaller pool, although fewer people ask.

</details>

**2. The smaller pool.** Give the database of step 2 only 5 connections. Is one answer enough to save all 200? If not, what's missing?

<details><summary>Answer</summary>

With 5 connections on 2 cores a query takes 0.2 s, so queries finish. But each waiting reader has already decided to ask, and asks, although the answer has been in the cache since the first round. The second look repairs it: whoever waits for a connection looks into the cache again.

```python
# Exercise 2: a smaller pool, first without and then with a second look
import time
from step1 import crowd
from step2 import Database

class Looks(Database):
    """Looks into the cache once more after waiting for a connection."""
    def fetch(self, cache, deadline):
        while not self.pool.acquire(timeout=0.005):
            if "home" in cache: return cache["home"]
            if time.monotonic() > deadline: raise TimeoutError
        self.pool.release()
        return cache["home"] if "home" in cache else self.query(deadline)

for name, again in (("five connections", False), ("five connections and a second look", True)):
    db, cache = Looks(connections=5), {}
    def read():
        deadline = time.monotonic() + 0.5
        if "home" not in cache:
            cache["home"] = db.fetch(cache, deadline) if again else db.query(deadline)
        return cache["home"]
    print(name)
    crowd(read)
    print("  queries:", db.started, "started,", db.finished, "finished")
```

```text
$ python3 answer2.py
five connections
200 readers: 10 answered, 190 gave up longest wait 0.46 s
  queries: 15 started, 10 finished
five connections and a second look
200 readers: 200 answered, 0 gave up longest wait 0.24 s
  queries: 5 started, 5 finished
```

The first try finishes ten queries, and 190 readers leave. The second needs five queries for everybody. At Maré the second look alone isn't enough: with 240 connections and 5 s of patience no query ever finishes, so there's nothing to find. First the pool has to be smaller than 150, then the look saves the ones in line.

</details>

**3. A note that's too short.** What happens in step 3 if the lock lives for 0.02 s and the query takes 0.08 s?

<details><summary>Answer</summary>

```python
# Exercise 3: a lock that ends before the query does
from step1 import crowd
from step2 import Database
from step3 import Cache, read

for life in (0.02, 0.3):
    db, cache = Database(), Cache()
    crowd(lambda: read(db, cache, lock_life=life))
    print(f"  lock of {life} s: {db.started} queries")
```

```text
$ python3 answer3.py
200 readers: 200 answered, 0 gave up longest wait 0.39 s
  lock of 0.02 s: 8 queries
200 readers: 200 answered, 0 gave up longest wait 0.11 s
  lock of 0.3 s: 1 queries
```

Every 0.02 s somebody else is allowed to start, and each new query slows the ones that run. Everybody still gets an answer, only later. At a short overlap the lock turns into a limit of a few queries.

</details>

**4. One messenger per table.** Merge the 200 readers inside the program, without a lock in the cache. What must happen if the query fails?

<details><summary>Answer</summary>

```python
# Exercise 4: merging inside one process, with a future instead of a lock
import time
from concurrent.futures import Future
from threading import Lock
from step1 import crowd
from step2 import Database

db, cache, flying, guard = Database(), {}, {}, Lock()

def read():
    with guard:
        if "home" in cache: return cache["home"]
        first = "home" not in flying
        if first: flying["home"] = Future()
        future = flying["home"]
    if first:
        try:
            cache["home"] = db.query(time.monotonic() + 0.5)
            future.set_result(cache["home"])
        except Exception as problem:
            future.set_exception(problem)                  # the others must hear of it too
        finally:
            with guard: del flying["home"]
    return future.result(timeout=0.5)

crowd(read)
print("queries:", db.started)
```

```text
$ python3 answer4.py
200 readers: 200 answered, 0 gave up longest wait 0.10 s
queries: 1
```

A `Future` is a box for a result that comes later. If the query fails, the error has to go into the box too. Otherwise 199 readers wait for a result that never comes. That's the note without an end once more.

</details>

**5. A thousand copies.** Give 1,000 values a life of 60 s, and then one of 54 to 66 s. How many end in the busiest second?

<details><summary>Answer</summary>

```python
# Exercise 5: 1,000 values with one life, and with a life that differs by 10 %
import random
random.seed(1)
for name, life in (("same life", lambda: 60), ("60 s +/- 10 %", lambda: random.uniform(54, 66))):
    ends = [life() for _ in range(1000)]
    busiest = max(sum(s <= e < s + 1 for e in ends) for s in range(50, 70))
    print(f"{name:14} {busiest:5} values end in the busiest second")
```

```text
$ python3 answer5.py
same life       1000 values end in the busiest second
60 s +/- 10 %    103 values end in the busiest second
```

Spread evenly over 12 s it would be 1,000 / 12 = 83 per second. Chance makes the busiest one a bit fuller.

</details>

The page's other programs print the tables of Level 3: `python3 stampede.py slow`, `pools`, `cures`, `dice` and `expiry`, `python3 wire.py`, and `python3 bench.py` if you have PostgreSQL 17.

# Reference
Sentences to unlearn, the sums and words of the page, and where the facts come from.

<a id="rf-23"></a>
## `RF-23` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true instead -->
| People say | True is |
|---|---|
| "It's over when the query is done" | With 240 connections and 5 s of patience no query is ever done |
| "More connections help the database to catch up" | From 16 on it finished no more per second, only later. The smaller pool answers first |
| "A longer life solves it" | It makes stampedes rarer. Each one is as large as before |
| "A random life protects my hottest key" | It spreads many keys. One key still ends at one moment |
| "The lock needs no end, we always release it" | A killed program releases nothing |
| "A generous end is the safe one" | With 10 s, one dead holder costs 11,600 requests. It must end before visitors lose patience |
| "Deleting the copy is the cleanest way to refresh it" | On a popular key it throws the old value away, and calls the crowd. Mark it as old |
| "NGINX does that for me" | Its lock and its background renewal are off by default, and the lock alone doesn't guard a page that has expired |

<a id="rf-24"></a>
## `RF-24` Formulas & Glossary
<!-- Reference |  | The six sums and the words of this page -->
| Sum | Formula | Here |
|---|---|---|
| Herd | reads/s × time of the query | 2,000 × 0.8 = 1,600 |
| Query in a full pool | time of the query × connections / cores | 0.8 × 240 / 24 = 8 s |
| Largest pool | patience × cores / time of the query | 5 × 24 / 0.8 = 150 |
| Life of a lock | between the time of the query and patience minus that time | 0.8 < 3 < 4.2 s |
| First roll of the die | Δβ × (ln(reads/s × Δβ) + 0.58) before the end | 6.4 s |
| Spread ends | keys / width of the spread | 1,000,000 / 17,280 s = 58/s |

| Word | Meaning | In the staff room |
|---|---|---|
| **Bulkhead** | a limit of its own for each kind of work | a fuse for the kettles, another for the light |
| **Cold start** | beginning with an empty cache | all pots empty |
| **Grace** | Varnish's word for the time between the two clocks | how long old coffee may still be poured |
| **Jitter** | a bit of chance in a time | not all pots are made at nine |
| **Lease** | a lock that the cache hands out together with the miss | the note already hangs on the empty pot |
| **Metastable** | stays broken after the cause is gone | the fuse blows again and again |
| **Single flight** | requests in one program share one query | one messenger per table |
| **Stale-while-revalidate** | serve the old copy while a new one is fetched | the old pot stays |
| **XFetch** | renewing early by chance, without a lock | the die |

<a id="rf-25"></a>
## `RF-25` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Google Workspace Status Dashboard, incident report on Gemini of 10 June 2026, final version of 16 June [link](https://www.google.com/appsstatus/dashboard/incidents/CzZUn98mhTcEiCJo27Kv) | `read` |
| <a id="r2"></a>2 | Vattani, Chierichetti, Lowenstein, "Optimal Probabilistic Cache Stampede Prevention", PVLDB 8(8), 2015 [link](https://www.vldb.org/pvldb/vol8/p886-vattani.pdf) | `read` |
| <a id="r3"></a>3 | NGINX, module `ngx_http_proxy_module`, read in December 2026 [link](https://nginx.org/en/docs/http/ngx_http_proxy_module.html) | `read` |
| <a id="r4"></a>4 | RFC 5861, HTTP Cache-Control Extensions for Stale Content, May 2010 [link](https://www.rfc-editor.org/rfc/rfc5861.txt) | `read` |
| <a id="r5"></a>5 | memcached 1.6.47, `doc/protocol.txt`, meta get [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/doc/protocol.txt) | `read` |
| <a id="r6"></a>6 | Varnish 7.7.0, user guide, "Grace mode and keep" [link](https://raw.githubusercontent.com/varnishcache/varnish-cache/varnish-7.7.0/doc/sphinx/users-guide/vcl-grace.rst) | `read` |
| <a id="r7"></a>7 | Redis, command `DELEX`, read in December 2026 [link](https://redis.io/docs/latest/commands/delex/) | `read` |
| <a id="r8"></a>8 | Redis, command `SET`, read in December 2026 [link](https://redis.io/docs/latest/commands/set/) | `read` |
| <a id="r9"></a>9 | Thibault Meunier, "Sometimes I cache: implementing lock-free probabilistic caching", Cloudflare, 26 December 2024 [link](https://blog.cloudflare.com/sometimes-i-cache) | `read` |
| <a id="r10"></a>10 | Robert Johnson, "More Details on Today's Outage", Facebook, 23 September 2010 [link](https://engineering.fb.com/2010/09/23/uncategorized/more-details-on-today-s-outage/) | `read` |
| <a id="r11"></a>11 | Honeycomb, "Incident Review: What Comes Up Must First Go Down", on 25 July 2023 [link](https://www.honeycomb.io/blog/postmortem-rds-clogs-cache-refresh-crash-loops) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17 manual, 19.11, `statement_timeout` [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 manual, 19.3, `client_connection_check_interval` [link](https://www.postgresql.org/docs/17/runtime-config-connection.html) | `read` |
| <a id="r14"></a>14 | NGINX, source code of December 2026, function `ngx_http_upstream_cache` [link](https://raw.githubusercontent.com/nginx/nginx/52f869bc2629281372a8cf5756881d467afec23b/src/http/ngx_http_upstream.c), and `ngx_http_file_cache_lock` in `ngx_http_file_cache.c` | `read` |
| <a id="r15"></a>15 | Redis, manual of `redis-cli`, read in December 2026 [link](https://redis.io/docs/latest/develop/tools/cli/) | `read` |
| <a id="r16"></a>16 | Redis, command `HOTKEYS`, read in December 2026 [link](https://redis.io/docs/latest/commands/hotkeys/) | `read` |
