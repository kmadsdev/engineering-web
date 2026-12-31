<!-- AD-07.85 | deep | L -->
# Distributed Caches (Redis, Memcached)
`AD-07.85` [System Design](../../README.md) › Scaling & Caching › Cache Operations · about 80 minutes

A big store writes its prices on blackboards, so that nobody has to walk to the office for each one. A big website does the same with the memory of several computers. That's a distributed cache: very fast, shared by all programs, and allowed to forget. Facebook ran one that answered more than a billion requests a second. [[6]](#r6) After this page you can follow one question letter by letter through Redis and Memcached, say what's lost when a machine dies and what your database feels at that moment, and build a small cluster of your own.

**Needs**: [Cache-Aside](../../caching-strategies/cache-aside/README.md), [Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md). **Leads to**: [Hot Keys](../hot-keys/README.md), [Cache Stampede](../cache-stampede/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md), [Single-Threaded Command Loops](../../../data-storage/in-memory-engines/single-threaded-command-loops/README.md), [Compact Memory Encodings](../../../data-storage/in-memory-engines/compact-memory-encodings/README.md), [Distributed Locks & Fencing Tokens](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md), [Snapshots & Append-Only Files](../../../data-storage/in-memory-engines/snapshots-append-only-files/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Blackboards in the Corridor</a></td><td>Why forty tills share six boards instead of forty notepads</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Read Me Everything</a></td><td>How one long question makes thirteen people wait</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Board That Falls</a></td><td>Why the loss of one board in six is too much for the office</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Board Next Door</a></td><td>What a second board saves, what it can't know, and why the office needs a guard</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Corridor to Cluster</a></td><td>Which computer is the board, the keeper, the plan and the office</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 19 minutes</td></tr>
    <!-- The Cluster -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Cluster</h3>
    <h8>From key to answer</h8></td>
    <td nowrap><code>CL-06</code></td><td><a href="#cl-06">Way of One GET</a></td><td>Who does what when a program asks for the red shoe</td></tr>
    <tr><td nowrap><code>CL-07</code></td><td><a href="#cl-07">Commands You Need</a></td><td>Eight commands that cover most of the work of a cache</td></tr>
    <tr><td nowrap><code>CL-08</code></td><td><a href="#cl-08">Hash Slots</a></td><td>How a key becomes one of 16,384 slots, and a slot one of six nodes</td></tr>
    <tr><td nowrap><code>CL-09</code></td><td><a href="#cl-09">MOVED Redirects</a></td><td>What happens when a program asks the wrong node</td></tr>
    <tr><td nowrap><code>CL-10</code></td><td><a href="#cl-10">Hash Tags & Multi-Key Commands</a></td><td>How to keep two keys on one node, and what it costs</td></tr>
    <tr><td nowrap><code>CL-11</code></td><td><a href="#cl-11">Connections, Pools & Proxies</a></td><td>How 600 processes fill 10,000 connections, and what a proxy changes</td></tr>
    <!-- Running It -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>What you decide</h8></td>
    <td nowrap><code>OP-12</code></td><td><a href="#op-12">Copies & Failover</a></td><td>What a replica is for, and what it doesn't promise</td></tr>
    <tr><td nowrap><code>OP-13</code></td><td><a href="#op-13">What May Live in a Cache</a></td><td>How a cache turns into a database that nobody has saved</td></tr>
    <tr><td nowrap><code>OP-14</code></td><td><a href="#op-14">Settings That Matter</a></td><td>Which defaults are wrong for a cache, and what to write instead</td></tr>
    <tr><td nowrap><code>OP-15</code></td><td><a href="#op-15">Redis, Valkey, Memcached or DAX</a></td><td>Which of the four to take, and by which difference</td></tr>
    <tr><td nowrap><code>OP-16</code></td><td><a href="#op-16">Cost of 120 GB</a></td><td>What the cache costs, against the databases it replaces</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 37 minutes</td></tr>
    <!-- The Command Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Command Path</h3>
    <h8>From bytes to memory</h8></td>
    <td nowrap><code>CP-17</code></td><td><a href="#cp-17">RESP & Memcached Protocols</a></td><td>What 28 bytes ask, and what 3,009 bytes answer</td></tr>
    <tr><td nowrap><code>CP-18</code></td><td><a href="#cp-18">Where 250 µs Go</a></td><td>How much of a GET is work, and how much is the way</td></tr>
    <tr><td nowrap><code>CP-19</code></td><td><a href="#cp-19">Entry in Memory</a></td><td>Why 3,000 bytes need 3,147, and 10 bytes need 91</td></tr>
    <!-- One Thread -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>One Thread</h3>
    <h8>Nuno's working day</h8></td>
    <td nowrap><code>TH-20</code></td><td><a href="#th-20">Event Loop & Its Limit</a></td><td>Why one thread is enough for 16,667 reads a second, and when it isn't</td></tr>
    <tr><td nowrap><code>TH-21</code></td><td><a href="#th-21">Blocking Commands</a></td><td>What KEYS does to 4,444 other people</td></tr>
    <tr><td nowrap><code>TH-22</code></td><td><a href="#th-22">I/O Threads vs Worker Threads</a></td><td>How Redis got helpers, and why Memcached always had them</td></tr>
    <!-- When a Node Dies -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>When a Node Dies</h3>
    <h8>Twenty seconds</h8></td>
    <td nowrap><code>DL-23</code></td><td><a href="#dl-23">Node Dies in Slow Motion</a></td><td>What each part knows and does between the death and the new primary</td></tr>
    <tr><td nowrap><code>DL-24</code></td><td><a href="#dl-24">Failure Detection Time</a></td><td>Why it takes 15 to 25 seconds, and what a shorter timeout costs</td></tr>
    <tr><td nowrap><code>DL-25</code></td><td><a href="#dl-25">Asynchronous Replication Loss</a></td><td>Which writes a failover forgets, and why the deletes hurt</td></tr>
    <tr><td nowrap><code>DL-26</code></td><td><a href="#dl-26">Split-Brain Primaries</a></td><td>What happens if node 3 is alive but cut off</td></tr>
    <tr><td nowrap><code>DL-27</code></td><td><a href="#dl-27">Fork & Copy-on-Write</a></td><td>Why a snapshot can need as much memory again as the data</td></tr>
    <tr><td nowrap><code>DL-28</code></td><td><a href="#dl-28">Node Loss & Database Load</a></td><td>How many nodes a cluster needs so that the database survives the loss of one</td></tr>
    <!-- Growing & Watching -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growing & Watching</h3>
    <h8>A cluster changes</h8></td>
    <td nowrap><code>SC-29</code></td><td><a href="#sc-29">Slot Migration</a></td><td>How a seventh node gets its share without a wave of misses</td></tr>
    <tr><td nowrap><code>SC-30</code></td><td><a href="#sc-30">Key Metrics</a></td><td>Nine numbers that tell you about trouble before the shop does</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-31</code></td><td><a href="#rc-31">ChatGPT Data Leak, 2023</a></td><td>How a canceled request gave one user the data of another</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Slack, 22 February 2022</a></td><td>How a careful rollout emptied the cache faster than it filled</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">GitHub, 28 January 2016</a></td><td>Why a site couldn't start without its Redis servers</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">Memcached at Facebook, 2013</a></td><td>How one company ran a billion requests a second on a cache without promises</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 12 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Six steps</h8></td>
    <td nowrap><code>BY-35</code></td><td><a href="#by-35">Server That Speaks RESP</a></td><td>The 28 bytes, a dictionary, expiry and an event loop</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Three Nodes & MOVED</a></td><td>Slots, a plan, and a client that learns</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Node That Dies</a></td><td>Count the walks to the database, and find the price that came back</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break It</a></td><td>One long command, and one canceled read</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Five questions from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">What People Get Wrong</a></td><td>Eight sentences that sound right, and what is true</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas & Glossary</a></td><td>The formulas of this page, and the words that Level 1 didn't have</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Clara's shoe shop has become a big store. No computer needed.

<a id="id-01"></a>
## `ID-01` Blackboards in the Corridor
<!-- The Idea | A scene | Why forty tills share six boards instead of forty notepads -->
Clara's store has 40 tills now. The prices are on one list in the office, and the office can look up five prices a minute. When the shop was small, each till had a notepad with the prices that somebody had already asked for. With forty notepads that went wrong: one till said 59 for the red shoe, the next one 49, because Clara had crossed out the old price on some of them and not on all.

So the notepads are gone. In the corridor behind the tills hang six blackboards, and everybody uses the same ones. In front of each board stands a keeper with a piece of chalk. Nuno keeps board 3.

![Two large blackboards side by side on a wall, covered with handwriting in chalk](./figures/blackboards.jpg)
*Figure 1: Everybody in the room can read a board, and whoever wipes it loses nothing that's written down elsewhere. Photo: by alegri / 4freephotos.com, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Blackboard1257.jpg). Scaled down.*

How does Ana at till 12 know which of the six boards has the red shoe? There's a rule and a plan:

1. The red shoe is article 88121. **Add up its digits**: 8 + 8 + 1 + 2 + 1 = 20.
2. **Look at the plan** on the wall. It says that the sums 20 to 22 are on board 3.
3. **Ask Nuno.** He looks at his board and says "59". It takes a glance.

![A corridor with a plan on the wall and three of the six blackboards. Ana works out that the red shoe is on board 3 and sends her one question there, to Nuno, its keeper. The office with the price list is far to the right](./figures/corridor.svg)
*Figure 2: The rule turns an article number into a sum, and the plan turns the sum into a board. Nobody has to search six boards.*

If the price isn't on the board, Ana walks to the office, asks there, and gives the answer to Nuno, who writes it down. That happens with one question of a hundred. Each till asks about one price a minute, so 40 questions a minute come to the corridor, and fewer than one of them goes on to the office.

The rule has a second use. When a seventh board arrives one day, the sums stay as they are. Only the plan changes: some sums move to the new board.

<a id="id-02"></a>
## `ID-02` Read Me Everything
<!-- The Idea |  | How one long question makes thirteen people wait -->
Nuno serves one person at a time, from the first word to the last. That's his strength: two people can never write on his board at once, and nobody has to wait for a lock or a key. He's so quick that there's hardly ever a line.

Then somebody from the stockroom comes and says: "Read me everything on your board." Nuno has 100 prices. He reads for two minutes. Nearly seven people a minute come to board 3, so in the end 13 of them stand behind the man from the stockroom, and each only wanted one number.

![The man from the stockroom asks Nuno to read out everything. Behind him stands a line of people who each want one price](./figures/line.svg)
*Figure 3: The board isn't slow, and neither is Nuno. One long question makes everybody behind it slow.*

The other five boards don't notice. That's a small comfort for the people in this line, because the red shoe is only here.

<a id="id-03"></a>
## `ID-03` Board That Falls
<!-- The Idea |  | Why the loss of one board in six is too much for the office -->
On a Saturday the hook of board 3 breaks. The board falls, and the chalk is gone. No price is lost, because all of them are in the office. Clara isn't worried: five boards of six are still there.

![Four pictures. Ana gets 59 from Nuno. Board 3 falls and is empty. Seven people a minute walk to the office, which can answer five. Ben waits behind them with a question that was never on a board](./figures/fall.svg)
*Figure 4: The boards took the load off the office for so long that nobody remembered how little the office can do.*

1. Ana asks Nuno for the red shoe and gets 59, as always.
2. The board falls. A sixth of all prices is gone from the corridor.
3. A sixth of the 40 questions a minute is almost seven. All of these people walk to the office now, which can answer five a minute.
4. Every minute two more people stand in the office than the minute before. Ben waits among them. He has a question that was never on any board, so on a normal day he would have been served at once.

The board isn't the problem. Once it hangs again, it fills up with every answer that somebody brings back. The problem is the office. It was built for the one question in a hundred that the boards can't answer, and now it gets seventeen.

<a id="id-04"></a>
## `ID-04` Board Next Door
<!-- The Idea |  | What a second board saves, what it can't know, and why the office needs a guard -->
Clara does two things after that Saturday.

**A copy next door.** Beside every board hangs a second one with a keeper of its own. Rita stands next to Nuno. Whatever he writes or crosses out, he calls over to her, and she does the same a moment later. If board 3 falls, the other keepers agree that Nuno doesn't answer any more, and the plan gets a new line: "sums 20 to 22: ask Rita".

**A guard at the office.** At most five people a minute go in. Everybody else hears: "Not now." At the till they say "one moment, please" to the customer, and that's better than a line that never ends.

![On the left Nuno's board falls while Rita's board beside it still says red shoe 59. On the right a guard lets five people a minute into the office and sends the others back](./figures/cure.svg)
*Figure 5: The copy ends the trouble, and the guard gets the store through the minutes until everybody knows about the copy.*

The copy has a weak spot. Suppose Clara makes the red shoe 49 and tells Nuno to cross out the 59. He does, and at that moment his board falls, before he has called over to Rita. Her board still says 59. Nobody will correct it, since Clara has done her part.

![Four pictures. Clara says that the shoe costs 49 now, and Nuno crosses out 59. His board falls before he has called over to Rita. Ana asks Rita and hears 59. The list in the office says 49](./figures/lost.svg)
*Figure 6: Everybody did their job, and the price is wrong. The message was on its way when the board fell.*

That's why every price on a board has an end: a day after it was written, it's crossed out, whatever it says.

<a id="id-05"></a>
## `ID-05` From Corridor to Cluster
<!-- The Idea |  | Which computer is the board, the keeper, the plan and the office -->
A web shop has the same corridor. Its many programs are the tills. The boards are computers that keep copies in their memory, and the office is the database, which is careful, slow by comparison, and never forgets.

![Two programs on the left hold a plan each. Six nodes with memory are on the right, each with a copy beside it. A program asks node 3. The database is below the programs, and one question of a hundred goes there](./figures/cluster.svg)
*Figure 7: The same corridor in a data center. Every program has its own copy of the plan, and it walks to the right board straight away.*

| Word | In the store | In plain words |
|---|---|---|
| **Cache** | the boards | a fast place for copies. If it's lost, the truth isn't |
| **Node** | one board with its keeper | one computer that holds a part of the copies in memory |
| **Cluster** | all the boards together | several nodes that share one job |
| **Key** | article 88121 | the name under which a copy is found |
| **Slot** | the sum of the digits | a number that's computed from the key |
| **Slot map** | the plan on the wall | the list that says which node has which slot |
| **Replica** | Rita's board | a second node that repeats everything a moment later |
| **Failover** | "ask Rita from now on" | the replica takes the place of a node that has died |
| **Miss** | the price isn't on the board | the cache doesn't have it, so the database is asked |

**Where the picture stops being true.** Nuno sees at once that his board has fallen. Computers can't see each other. They only notice that no answer comes, and they wait for a while before they believe it, because a slow machine looks exactly like a dead one. With the usual settings that takes about twenty seconds, and in a computer that's a very long time. A till also asks one question at a time, but a program in a web shop asks hundreds in the same second.

**Where you've met it.** ChatGPT kept facts about its users in such a cluster. In March 2023 some people saw the titles of other people's conversations, because answers from it reached the wrong person. [[3]](#r3) Slack was hard to reach for many people on a February morning in 2022: its boards were wiped faster than they filled up, and everybody stood in the office. [[4]](#r4) GitHub was gone for two hours in January 2016. One reason was that its programs refused to start without their boards. [[5]](#r5) Level 3 tells all three.

**In one breath**: a distributed cache is a row of blackboards for a website. A rule and a plan say which board has which note, so that thousands of programs find it with one question. The boards may forget everything, and the hard part is to keep the database alive when one does.

How does a program find the right node among many, and what does it say to it?

# Level 2: How it works
Clara's store is called Maré now, and sells on the web. Instead of 40 questions a minute, 100,000 a second come to its corridor.

These words come up all the time from here on:

- A **server** is a computer that answers other computers over a network. A **process** is one running copy of a program. Maré's shop runs as 600 processes on many servers.
- A **byte** is the space for one letter or a small number. 1,000 are a kilobyte (KB), a billion a gigabyte (GB). GiB, the unit in which memory is sold, is 7 % more than GB.
- A **command** is one question or order to the cache, such as `GET` (read) or `SET` (write).
- A **primary** is the node that decides for its slots. A **replica** repeats what the primary does, and stands in for it if it dies.
- A **client** is the part of a program that talks to the cache. It's a library, a piece of code that others wrote, such as `redis-py`.
- A **connection** is an open line between two programs. A **pool** is a stock of open connections that the requests of a process borrow and give back.
- A **hit** is a question that the cache can answer. The **expiry** of a note is the time after which it's thrown away.
- A **load** is what a miss causes: ask the database, and put the answer into the cache.
- A **thread** is a worker inside a process that does one thing after the other. A **core** is the part of the processor that carries it out.
- `ms` is a thousandth of a second, `µs` a thousandth of that. A cache answers in about 250 µs, a quarter of a millisecond.
- **Redis**, **Valkey** and **Memcached** are the three programs that most of this page is about. Valkey began as a copy of Redis 7.2.4 in 2024 and works the same way unless the text says otherwise. [[19]](#r19)

## Reference cluster
| Parameter | Value | Origin |
|---|---|---|
| Copies | 40 million, 3,000 bytes each = 120 GB | set |
| Nodes | 6 primaries and 6 replicas with 32 GB of memory each | set |
| On one primary | 6,666,667 keys, 20 GB of values, 21.0 GB with everything around them | calc, [model.py](model.py) |
| Reads | 100,000/s at the peak, 16,667/s at each primary | set, calc |
| Hits | 99 of 100, so 1,000 misses/s | set, calc |
| Database | can do 12,000 loads/s at 2 ms of processor time each | set |
| Way to the cache and back | 250 µs, of which 100 µs are the wire | set |
| Client gives up waiting | after 50 ms | set |
| Price changes | 200,000 a day | set |
| Expiry | 24 h | set |
| The example | `GET sku:88121`, slot 6457, node 3. The price goes from 59 to 49 | set, calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="cl-06"></a>
## `CL-06` Way of One GET
<!-- The Cluster | From key to answer | Who does what when a program asks for the red shoe -->
The rule and the plan are inside the program that asks. No machine stands in the middle that knows where everything is, and that's why the cluster has no center that can be overloaded.

![The client computes slot 6457 from the key, finds node 3 in its map and sends GET. Only on a miss it asks the database](./figures/way.svg)
*Figure 8: Steps 1 to 3 cost no network at all. The program walks once, to the right node.*

1. A shopper opens the page of the red shoe. The program needs the note with the key `sku:88121`.
2. Its client computes the **slot** of the key: 6457.
3. It looks into its **map**: slot 6457 belongs to node 3.
4. It takes a connection to node 3 from the pool and sends `GET sku:88121`.
5. Node 3 finds the key in its table and answers with 3,000 bytes.
6. On a miss the answer is "nothing". Then the program asks the database, and sends the result to node 3 with `SET`. This order of steps is called cache-aside, and [its own page](../../caching-strategies/cache-aside/README.md) tells what can go wrong with it.

The nodes don't help each other with an answer. A node that doesn't have the slot says who does, and that's all.

<a id="cl-07"></a>
## `CL-07` Commands You Need
<!-- The Cluster |  | Eight commands that cover most of the work of a cache -->
You talk to a cache in short sentences. These run in `redis-cli`, the command line of Redis, and in Valkey the same way:

```text
SET sku:88121 "red shoe 59" EX 86400     store it for 86,400 seconds = 24 hours        -> OK
GET sku:88121                                                                          -> "red shoe 59"
TTL sku:88121                            how many seconds does it still have?          -> 86391
DEL sku:88121                            the price has changed                         -> 1
MGET {88121}:price {88121}:stock         two keys with one question                    -> 1) "49"  2) "7"
SET sku:88121 "red shoe 49" EX 86400 NX  only if there's nothing yet                   -> OK
INCR views:88121                         add one, and nobody can come between          -> 1
UNLINK list:old                          delete, and free the memory in the background -> 1
```

Memcached has fewer: `get`, `set`, `add` (only if nothing's there), `delete`, `incr`, and a few more. Its values are strings of bytes and nothing else.

**Redis also knows shapes.** A value can be a list, a set, a hash (a small table of its own) or a *sorted set*, in which every member has a number and stays in order by it. That moves work to where the data is:

| You want | With plain values | With a shape |
|---|---|---|
| the ten best-selling shoes of today | read all counters, sort them in the program | `ZINCRBY best 1 88121` at each sale, `ZRANGE best 0 9 REV` to read |
| one field of a customer's record | read 3,000 bytes, use 10 | `HGET customer:7 name` |
| the last 100 orders on a screen | read, change, write back, and lose a change if two do it at once | `LPUSH` and `LTRIM`, each done in one piece |

`ZINCRBY best 1 88121` means: in the sorted set `best`, add 1 to the number of the member 88121. `LPUSH` puts something at the front of a list, and `LTRIM orders 0 99` keeps the first 100 and throws the rest away.

The price is that the shapes live in Redis alone. A shape isn't a copy that can be thrown away unless you can build it again from the database. That question comes back in [What May Live in a Cache](#op-13).

<a id="cl-08"></a>
## `CL-08` Hash Slots
<!-- The Cluster |  | How a key becomes one of 16,384 slots, and a slot one of six nodes -->
The sum of the digits is Clara's way to turn any article into a small number. Redis Cluster uses a better mixer, `CRC16`, which makes a number from 0 to 65,535 out of any text. It runs over the letters one after the other and mixes each into the number so far, so that a single other letter gives a completely different result. You don't have to do that by hand: step 3 of [Build your own](#by-36) does it in one line. The remainder after dividing by 16,384 is the slot. [[1]](#r1)

![The key sku:88121 goes through CRC16, which gives 0x9939 = 39,225. The remainder by 16,384 is slot 6457. A bar with 16,384 slots is cut into six pieces, and slot 6457 is in the third](./figures/slots.svg)
*Figure 9: The formula never changes. What changes when nodes come and go is the bar below it.*

By hand: `CRC16("sku:88121")` gives 0x9939. That's how programmers write numbers, with 16 digits (0 to 9, then a to f) instead of ten, and `0x` in front as a sign for it. In the usual digits it's 39,225. Then 39,225 - 2 × 16,384 = **6,457**. Six primaries have about 2,731 slots each, and slots 5,461 to 8,191 belong to node 3 (**calc**).

- **Why not simply "number modulo 6"?** Because with a seventh node nearly every key would get another place at once, and the cache would be as good as empty. With slots only every seventh one moves. Memcached's clients reach the same goal in another way, with a ring of nodes: [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md).
- **Neighbors land far apart.** `sku:88122`, one article further, is slot 10,586 on node 4. Six nodes share the work evenly without anybody planning it.
- **Even keys aren't even load.** If one shoe gets a tenth of all reads, its node gets them, and no rule helps. That's [Hot Keys](../hot-keys/README.md).

Sources: [[1]](#r1)

<a id="cl-09"></a>
## `CL-09` MOVED Redirects
<!-- The Cluster |  | What happens when a program asks the wrong node -->
Ana walks to board 3, and Nuno says: "That's on board 7 now." She gets the price there, and next time she goes to board 7 directly. In Redis this sentence is called `MOVED`.

```mermaid
sequenceDiagram
    autonumber
    participant P as Program<br/>(old map)
    participant N3 as Node 3
    participant N7 as Node 7
    P->>N3: GET sku:88121
    N3-->>P: MOVED 6457 10.20.7.1:6379
    Note over P: writes into its map:<br/>slot 6457 is on node 7
    P->>N7: GET sku:88121
    N7-->>P: 3,000 bytes
    P->>N7: next time, straight away
```
*Figure 10: A wrong map costs one extra trip per change, and then it's right. No answer is ever wrong because of it.*

This one answer corrects one line of the map. But if one slot has moved, others probably have as well. So good clients ask any node for the whole map after the first `MOVED` (the command is `CLUSTER SHARDS`, and the answer lists each node with its slots), and replace theirs. A client that doesn't know clusters at all prints `MOVED` as an error, and that's a common first evening with Redis Cluster: `redis-cli` needs the option `-c` to follow.

Memcached has nothing like it. Its nodes don't know of each other, and the list of nodes is only in the clients. Two programs with different lists use two different nodes for the same key. Then a delete reaches one of the two copies, and the other one stays wrong until it expires.

Sources: [[1]](#r1)

<a id="cl-10"></a>
## `CL-10` Hash Tags & Multi-Key Commands
<!-- The Cluster |  | How to keep two keys on one node, and what it costs -->
One question for two prices works only if both are on the same board. Nuno can't read what's on board 5. So a command with several keys is refused in a cluster if the keys have different slots, even when one node has both slots: `CROSSSLOT Keys in request don't hash to the same slot`. [[32]](#r32)

A **hash tag** solves it. If a part of the key stands in braces, only that part goes into the formula. [[1]](#r1)

| Key | What's hashed | Slot (**calc**) | Node |
|---|---|---:|---:|
| `sku:88121` | all of it | 6457 | 3 |
| `{88121}:price` | `88121` | 4345 | 2 |
| `{88121}:stock` | `88121` | 4345 | 2 |

- **Tag by the small thing**, one product or one customer. A tag like `{shop}` puts everything on one node, and the other five have nothing to do.
- **A client can split for you.** It sorts 100 keys by slot, which makes almost 100 small commands, and sends them to the six nodes at the same time. In redis-py the call is `mget_nonatomic`, a name that warns you: another program can change something between the parts. [[29]](#r29) The answer is as slow as the slowest node. Facebook's pages fetched 521 items on average for one popular page, so this spreading of one question over many nodes, called *fan-out*, decided how fast they were. [[6]](#r6)

<a id="cl-11"></a>
## `CL-11` Connections, Pools & Proxies
<!-- The Cluster |  | How 600 processes fill 10,000 connections, and what a proxy changes -->
A **proxy** is a program in the middle: it takes the questions of many processes, knows the map, and passes them on over a few lines of its own. Without one, every process keeps lines open to every primary, because opening one costs an extra trip. That multiplies faster than people expect.

![On the left every process has lines to all six nodes, 6,000 at each node. On the right the processes talk to a few proxies, and each node has only a few hundred lines](./figures/proxy.svg)
*Figure 11: A proxy trades one more stop on the way for far fewer lines and simple clients.*

Maré has 600 processes with a pool of 10 connections per node (**set**): 600 × 10 = **6,000** at each node. Redis allows 10,000 by default (`maxclients`). [[15]](#r15) That looks fine until a new version of the shop is rolled out and the old and the new processes run side by side for a few minutes: 12,000 want in, and 2,000 of them, 17 %, are refused (**calc**).

| | Client knows the map | Proxy in between |
|---|---|---|
| Way | one trip | two, so about 250 µs more (**calc** from the table) |
| Connections per node | processes × pool = 6,000 | proxies × pool, such as 20 × 10 = 200 |
| Who learns of a change | every client library, in each language | the proxy |
| Can fail as well | nothing new | the proxy, so you need several |
| Examples | redis-py, Jedis, Lettuce | Envoy [[38]](#r38), twemproxy [[39]](#r39), mcrouter at Facebook [[6]](#r6) and Slack [[4]](#r4), and the one built into Memcached since version 1.6.23 [[40]](#r40) |

The authors of twemproxy give the number of connections as the main reason why they built it. [[39]](#r39) Start with clients that know the map. Take a proxy if you have thousands of short-lived processes, or programs in many languages of which some have a poor client.

<a id="op-12"></a>
## `OP-12` Copies & Failover
<!-- Running It | What you decide | What a replica is for, and what it doesn't promise -->
Rita repeats what Nuno does. A replica gets every change from its primary over one connection, in the same order, a moment later. The primary doesn't wait for it: the program has its `OK` before the replica knows anything. That's *asynchronous* replication.

```mermaid
stateDiagram-v2
    [*] --> Well
    Well --> Suspected: no answer for 15 s
    Suspected --> Well: it answers
    Suspected --> Dead: 4 of 6 primaries<br/>say the same
    Dead --> Replaced: the replica gets<br/>4 votes
    Replaced --> Well: the old node returns<br/>as a replica
```
*Figure 12: No single node decides that another one is dead. A majority of the primaries has to agree, twice.*

- **It takes a while.** A node that says nothing for 15 seconds is suspected, by default. That time is the setting `cluster-node-timeout`. Then the others have to agree that it's dead, and vote for the replica: each primary has one vote, and it needs four of six. In a simulation Maré's cluster needs about 21.7 seconds from the death to the new primary. [Node Dies in Slow Motion](#dl-23) shows where they go.
- **It may have old data.** What the primary hadn't passed on is gone, deletes included.
- **It isn't a backup.** A wrong `FLUSHALL` (delete everything) reaches the replica a moment later as well.
- **Do you need replicas at all?** For a cache that's a question of money against the database. Memcached has none by default. The section [Node Loss & Database Load](#dl-28) answers it with numbers.

Sources: [[1]](#r1)[[2]](#r2)[[15]](#r15)

<a id="op-13"></a>
## `OP-13` What May Live in a Cache
<!-- Running It |  | How a cache turns into a database that nobody has saved -->
Clara may wipe a board every evening. That's only true as long as nobody writes something on it that's written nowhere else. "Mr. Lopes will collect the blue boots on Friday" looks like all the other notes, and it's the one that hurts.

| What moves in | What happens when the node is empty | Belongs there? |
|---|---|---|
| prices, pages, results of queries | loaded again | yes |
| counters of views | today's number is too small | yes, if nobody is paid by it |
| rate limits (at most 10 tries a minute) | the count starts again, for a minute too many are let in | mostly yes |
| sessions (who's logged in) | everybody is logged out and logs in at the same time | only with a copy in a database, or if you accept that evening |
| shopping baskets | they're gone | no |
| locks ("I'm working on order 7001") | two workers do the same order | not alone: [Distributed Locks & Fencing Tokens](../../../distributed-systems/coordination-services/distributed-locks-fencing-tokens/README.md) |

**A test that finds the answer**: empty one node of the test system on a normal Tuesday. Whatever breaks and doesn't heal by itself wasn't a cache. If a team needs Redis as a real store, give it a cluster of its own, with other settings for persistence and eviction. One `maxmemory-policy` can't be right for both.

<a id="op-14"></a>
## `OP-14` Settings That Matter
<!-- Running It |  | Which defaults are wrong for a cache, and what to write instead -->
Redis can be a database and a cache, and its defaults are careful, as for a database. For Maré's cache seven lines change:

```text
maxmemory 24gb                       # 32 GB minus room for buffers and copies. Default: no limit
maxmemory-policy allkeys-lfu         # when full, throw away what's seldom used. Default: noeviction
save ""                              # no snapshots on disk. Default: a snapshot every now and then
cluster-node-timeout 5000            # suspect a node after 5 s. Default: 15000
cluster-require-full-coverage no     # one dead node must not stop the others. Default: yes
lazyfree-lazy-user-del yes           # DEL of something big doesn't block. Default: no
maxclients 20000                     # two versions of the shop at once. Default: 10000
```

- **`save ""` has a trap.** A primary that crashes and is restarted within seconds comes back empty. Nobody has declared it dead, so it stays the primary, and its replica copies the emptiness. Redis's documentation warns of exactly this. [[26]](#r26) So don't let a dead node restart by itself at once. Wait until the replica has taken over.
- **`noeviction` is the one that surprises people.** A full Redis with this default doesn't forget old notes. It answers every write with an error, so new prices can't be stored, and the hit ratio falls slowly from then on. Which policy to take: [Eviction Policies](../eviction-policies/README.md).
- **Valkey is different in one line.** Its `DEL` and `FLUSHALL` free memory in the background by default, so it doesn't need `lazyfree-lazy-user-del`. [[42]](#r42)
- **On the client's side**: a time limit for each call (50 ms at Maré), at most one more try, and a limit on loads per second to the database. No server setting replaces those three.
- **Take away dangerous words.** Redis has access rules (ACL): `ACL SETUSER shop on >secret ~* +@all -@dangerous +info`. Read it from the left: the user `shop` is switched on, has the password `secret`, may touch all keys (`~*`) and use all commands (`+@all`), except those that Redis itself calls dangerous, such as `KEYS`, `FLUSHALL` and `CONFIG`. [[30]](#r30) `INFO` is one of them, and many clients need it, so it's allowed again.

Sources: [[2]](#r2)[[15]](#r15)

<a id="op-15"></a>
## `OP-15` Redis, Valkey, Memcached or DAX
<!-- Running It |  | Which of the four to take, and by which difference -->
Next to the three open programs stands **DAX**, a cache that Amazon sells for its own database DynamoDB and for nothing else. All four answer in well under a millisecond, so speed seldom decides. What decides is what you need besides `GET` and `SET`, and who has to run it.

| | Redis 8.12 | Valkey 9.2 | Memcached 1.6.47 | DynamoDB DAX |
|---|---|---|---|---|
| Values | strings and many shapes | the same | strings of bytes, 1 MB by default | items and results of DynamoDB |
| Runs commands with | one thread, helpers for the network | the same | several threads, 4 by default | not public |
| Splitting over nodes | built in, 16,384 slots | the same | the client or a proxy does it [[40]](#r40) | none, every node has a full copy [[31]](#r31) |
| Copies | replicas | replicas | none in the server, a proxy can write twice | replicas |
| Survives a planned restart | snapshot or log on disk | the same | yes with `-e` on a memory file | no need, several nodes |
| License | RSALv2, SSPLv1 or AGPLv3 [[20]](#r20) | BSD [[19]](#r19) | BSD | a service of AWS only |
| Take it if | you need its newest shapes, or add-ons for search and the like | you want the same with a permissive license | you need only copies of bytes, and many cores for them | your data is in DynamoDB already, and slightly old reads are fine [[21]](#r21) |

- **The licenses** say what you may do with the program. BSD allows nearly everything. The three of Redis, of which you choose one, have conditions for those who offer it to others as a service. Read them before you do that.
- **DAX is another kind of thing.** It stands *in* the way to the database, not aside. The program asks DAX, and DAX asks DynamoDB: [Read-Through](../../caching-strategies/read-through/README.md).
- **DAX doesn't split.** One node is the primary, and the others are read replicas. More nodes answer more questions, but they don't hold more notes. Maré's 120 GB would have to fit into one.
- **Rented or your own?** The same three open programs are for rent at every large cloud. You pay about twice the price of the bare machine (next topic), and somebody else gets up at night for a broken node.

Sources: [[10]](#r10)[[15]](#r15)[[25]](#r25)

<a id="op-16"></a>
## `OP-16` Cost of 120 GB
<!-- Running It |  | What the cache costs, against the databases it replaces -->
Boards cost money too. Is the corridor cheaper than a bigger office?

| | How it's computed | USD a month (**calc**) |
|---|---|---:|
| 12 own nodes, `r7g.xlarge`, 32 GiB | 12 × 0.2142 × 730 h | 1,876 |
| 12 rented nodes, `cache.r7g.xlarge`, 26 GiB | 12 × 0.437 × 730 h | 3,828 |
| No cache, nine database servers with 32 cores | 100,000/s × 2 ms = 200 cores, 24 per server for loads, 9 × 1.7136 × 730 h | 11,258 |

- **The prices** are those of Amazon's cloud (AWS), which rents out computers by the hour, in Virginia and without a contract. They come from Vantage, a site that compares cloud prices, in December 2026. [[22]](#r22)[[23]](#r23) A month has 730 hours (h), and `r7g.xlarge` is the name of a size: 4 cores and 32 GiB. A server with 32 cores (`r7g.8xlarge`) counts as eight of the small ones: 8 × 0.2142 = 1.7136.
- **The cache isn't only cheaper.** It answers in 250 µs instead of 2 ms and more. But it doesn't replace *all* the databases, it replaces those that you'd need for reading. And on the day it's empty, the shop needs them after all. That's the bill that the table doesn't show.
- **Memory is the expensive part.** Memcached can move values that nobody has asked for lately to flash storage, and keep only the keys in memory. The feature is called `extstore`. Its documentation recommends it for values much larger than their keys, if keeping them longer would bring more hits. [[37]](#r37)

Six boards, a plan, a copy next door. But what does Nuno really do in the quarter of a millisecond, and what exactly happens in the twenty seconds after his board falls?

# Level 3: Under the hood
The bytes, the thread, the twenty seconds after a death, and four companies.

These values are only needed from here on:

| Parameter | Value | Origin |
|---|---|---|
| Versions | Redis 8.12.2, Valkey 9.2, Memcached 1.6.47, redis-py 8.2.1 | December 2026 |
| One request on the thread of a node | 5.55 µs, from 180,180 requests/s in Redis's own example of its benchmark. Those are `SET`s of 3 bytes, so it's a lower bound for 3,000 | [[11]](#r11) |
| `KEYS` | 40 ms for each million keys on an entry level laptop | [[12]](#r12) |
| Replication lag | 1 ms on a normal day | set |
| `cluster-node-timeout` | 15 s, the default | [[15]](#r15) |
| Machine of the measurements | Apple M1 Max with macOS | |

<a id="cp-17"></a>
## `CP-17` RESP & Memcached Protocols
<!-- The Command Path | From bytes to memory | What 28 bytes ask, and what 3,009 bytes answer -->
"Red shoe?" - "59." The sentence that a program sends to Nuno has 28 bytes. Redis's language is called RESP. A command is a list of words, and each word comes with its length, so the server never has to search for the end. [[7]](#r7)

![The 28 bytes of GET sku:88121 in RESP, in five parts: star 2, dollar 3, GET, dollar 9, sku:88121, each closed by carriage return and line feed](./figures/resp.svg)
*Figure 13: The length comes before the word. A server that has read "$9" knows that 11 bytes follow, 9 of the key and 2 that close the line.*

| Bytes | Sent by the client | Means |
|---:|---|---|
| 4 | `*2\r\n` | a list of 2 words |
| 4 + 5 | `$3\r\nGET\r\n` | a word of 3 bytes |
| 4 + 11 | `$9\r\nsku:88121\r\n` | a word of 9 bytes |
| **28** | | |

`\r\n` are two bytes, 0d and 0a, that end a line. The first byte of an answer says what kind it is:

| Answer | Bytes | When |
|---|---|---|
| found | `$3000\r\n` + 3,000 bytes + `\r\n` = 3,009 | the value itself, without quotes or escapes |
| not there | `$-1\r\n`, or `_\r\n` in version 3 of the protocol | a miss |
| a number | `:1\r\n` | `DEL` removed one key |
| fine | `+OK\r\n` | `SET` |
| another node | `-MOVED 6457 10.20.7.1:6379\r\n` | the map is old |
| no node at all | `-CLUSTERDOWN The cluster is down\r\n` | a slot has no owner, see [Node Dies in Slow Motion](#dl-23) |

Memcached's older text protocol does the same with a line and no count: [[8]](#r8)

```text
get sku:88121\r\n                            15 bytes
VALUE sku:88121 0 3000\r\n                   24 bytes: key, flags, length
<3,000 bytes>\r\n                         3,002
END\r\n                                       5
```

- **The answer names no question.** RESP's reply doesn't say which key it belongs to. The first answer belongs to the first question, the second to the second, and that's all that connects them. It's what makes *pipelining* possible: send 100 commands at once, read 100 answers, one trip. It's also the hole through which [ChatGPT lost data](#rc-31).
- **Memcached's answer does name the key**, so a client could notice a mix-up, if it compares.
- **3,009 bytes are three packets** on a normal network, with 1,448 bytes of content in each (**typ**). At 16,667 answers a second a node sends 401 Mbit/s (**calc**). With values of 100 KB the network card would be full long before the processor.

<a id="cp-18"></a>
## `CP-18` Where 250 µs Go
<!-- The Command Path |  | How much of a GET is work, and how much is the way -->
Ana needs a minute for the corridor and a glance for the board. A `GET` has the same proportions. This program does the three steps of the real work in C, with as many keys as one of Maré's nodes has, and then sends the same question through the network functions of one computer to itself:

```text
$ python3 path.py
parse the bytes            4 ns
find the key             182 ns
build the answer         575 ns
together                 761 ns
round trip, loopback   22875 ns in the middle, 79459 at p99
share of the work        3.3 %
```

Expected: a few nanoseconds for reading 28 bytes that always look alike, two or three visits to main memory at about 100 ns each for the key, some more for 3,000 bytes that aren't in any processor cache. The sum should stay under a microsecond, and it does. (*p99* is the time that 99 of 100 requests stay under.) The round trip never leaves the computer and is still more than 20 times as long, because the system has to wake the other side up, twice.

![Bars for the parts of 250 microseconds: 100 the wire, 144 system and software on both sides, almost 5 the node's work for the network, and 0.8 the real work](./figures/latency.svg)
*Figure 14: One of the 250 µs is work. The rest is the way there and back. The work is measured by path.py, the rest is from the table below.*

| Part | µs | Where from |
|---|---:|---|
| The wire and the switches, both ways | 100 | set, reference cluster |
| The node reads from and writes to its connections | 4.75 | 5.55 - 0.8 |
| Parse, find, copy | 0.8 | measured above, rounded |
| Client library, both operating systems, waking up | 144.45 | what's left of 250 |

So a faster hash table changes nothing that a user could feel. What helps is **fewer trips**: `MGET`, pipelining, or a small cache inside the process for the few hottest keys. A page that asks for 20 notes one after the other waits 20 × 0.25 = 5 ms. With one pipeline per node it waits for the slowest of at most six trips.

<a id="cp-19"></a>
## `CP-19` Entry in Memory
<!-- The Command Path |  | Why 3,000 bytes need 3,147, and 10 bytes need 91 -->
A note on the board needs more room than its number: the name of the shoe, the end, a line around it. In Redis 8.12 a key and its small data are one block of memory, and a larger value is a second one. [[9]](#r9)

![From one bucket of the table a pointer leads to a block of 40 bytes with expiry, object, flags and the key. From there a pointer leads to a second block of 3,072 bytes with a header of 5 bytes, the value and 66 bytes that stay empty](./figures/entry.svg)
*Figure 15: Two jumps from the slot's table to the value. Each one is likely to be a visit to main memory.*

| Part of `sku:88121` | Bytes | Why |
|---|---:|---|
| expiry | 8 | a time in milliseconds, in front of the object |
| object | 16 | type, encoding, when it was last used, a counter, a pointer to the value |
| flags | 1 | |
| key | 11 | header 1 + 9 + closing zero 1 |
| together 36, given out as | **40** | the allocator has fixed sizes |
| value: header 5 + 3,000 + 1 = 3,006, given out as | **3,072** | the next fixed size |
| its share of two tables | **35** | pointers of 8 bytes, one table for keys and one for expiries |
| | **3,147** | (**calc**) |

The tables by hand: node 3 has 6,666,667 keys in 2,731 slots, and each slot has a table of its own with 2,441 keys and 4,096 buckets. A bucket is a pointer of 8 bytes, so 4,096 × 8 / 2,441 = 13.4 bytes per key. A key that shares its bucket with another needs 16 more for the link, which is one in four and makes 3.9. That's 17.3, and twice that is 35. How such a table works and grows: [Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md).

```text
$ python3 model.py 1
1  One entry: sku:88121 with an expiry, in bytes
   value    Redis: key + value + tables      Memcached: item in its chunk
      10    56 +    0 + 35 =    91  ( 11% value)       78 in    96  ( 10% value)
     100    40 +  112 + 35 =   187  ( 54% value)      168 in   192  ( 52% value)
    1000    40 + 1024 + 35 =  1099  ( 91% value)     1068 in  1184  ( 84% value)
    3000    40 + 3072 + 35 =  3147  ( 95% value)     3068 in  3632  ( 83% value)
   one of 6 nodes: 6,666,667 keys x 3,147 = 21.0 GB of 32. In 3000-byte values 20 GB. Memcached: 24.2 GB
```

- **Redis asks a general allocator** (jemalloc). [[27]](#r27) It has about four sizes for each doubling, so at most a fifth is wasted. After months of values that grow and shrink, the holes between them can't be used by others. That's *fragmentation*, and `mem_fragmentation_ratio` shows it.
- **Memcached cuts memory itself.** It takes pages of 1 MB and cuts each into chunks of one size, and each size is 1.25 times the one before. [[10]](#r10) An item of 3,068 bytes lands in a chunk of 3,632, and 15 % stay empty. For Maré that's 24.2 GB per node instead of 21.0. The other way to lose: if yesterday's values had 100 bytes and today's have 3,000, the pages belong to the wrong size until a background job moves them. [[8]](#r8)
- **Small values are expensive.** 10 bytes need 91. If you have millions of tiny counters, put a few hundred of them into one hash: [Compact Memory Encodings](../../../data-storage/in-memory-engines/compact-memory-encodings/README.md).

![A green memory module with black chips on one side and gold contacts along the bottom edge](./figures/memory-module.jpg)
*Figure 16: This is what a board is made of. Two modules of 16 GiB like this one hold everything that one node of Maré knows, and all of it is gone when the power is. Photo: PantheraLeo1359531, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:16_GiB-DDR4-RAM-Riegel_RAM019FIX_Small_Crop_90_PCNT.png). Scaled down.*

<a id="th-20"></a>
## `TH-20` Event Loop & Its Limit
<!-- One Thread | Nuno's working day | Why one thread is enough for 16,667 reads a second, and when it isn't -->
Nuno works alone and has thousands of open lines in front of him. He doesn't wait at any of them. He asks the operating system "who has said something?", gets a list, and serves it one by one. This is the [event loop](../../../low-level-design/execution-models/event-loop/README.md), in short:

```text
forever:
    ready = ask the system which connections have bytes      (epoll on Linux, one call for all)
    for each connection in ready:
        read the bytes, cut out whole commands
        run each command, from start to end                  (nobody else touches the data)
        put the answer into the connection's buffer
    write the answers out, do a little housekeeping (expiry, table growth)
```

**Why alone?** One command takes under a microsecond of real work. Two threads on the same table would need locks, and a contested lock costs as much as the work itself. Alone, each command is *atomic* for free: `INCR` can't lose a count, and a `SET ... NX` has one winner.

**How far does it reach?** Redis's benchmark page shows 180,180 `SET`s a second from one instance, so 5.55 µs for each, network included. [[11]](#r11) Maré's nodes get 16,667 reads a second: 16,667 × 5.55 µs = **9.3 %** busy (**calc**). That's a lower bound, because the example sends values of 3 bytes, and an answer of 3,000 bytes is more work. A slower example on the same page, with random keys, reaches 72,145 a second. Even with that one the thread would be busy for 23 %. The wait in line grows with the load, and slowly at first:

![Mean waiting time against load for one thread. It's under 3 microseconds at 50 percent, 11 at 80 and 53 at 95. Maré stands at 9 percent, almost at zero](./figures/load.svg)
*Figure 17: Up to 80 % load the line costs less than a tenth of the way through the network. Close to 100 % it goes up like a wall. Simulated by one_thread.py, the curve is the formula.*

```text
$ python3 one_thread.py
load   GETs/s   mean wait us   formula   p99 us
 9.2%   16,667           0.28      0.28      5.2
25.0%   45,045           0.93      0.93      9.2
50.0%   90,090           2.78      2.78     18.4
70.0%  126,126           6.29      6.48     35.3
80.0%  144,144          11.15     11.10     57.7
90.0%  162,162          25.07     24.98    120.7
95.0%  171,171          53.56     52.73    246.1
...
```

One row by hand, at 80 %: the mean wait of a line with random arrivals and equal work is load × S / (2 × (1 - load)) = 0.8 × 5.55 / 0.4 = 11.1 µs. The formula is from [Queueing & Utilization](../../../reliability-performance/performance-laws/queueing-utilization/README.md).

So Maré has six primaries for the **memory** and not for the speed. That's the usual case for a cache with values of a few kilobytes. With values of 50 bytes or 2 million reads a second it turns around.

<a id="th-21"></a>
## `TH-21` Blocking Commands
<!-- One Thread |  | What KEYS does to 4,444 other people -->
The man from the stockroom is back. In Redis his sentence is `KEYS *`: give me the name of every key. The documentation says 40 ms for a million keys on an entry level laptop. [[12]](#r12) Node 3 has 6.67 million, so **267 ms** (**calc**). In that time nobody else is served.

![Waiting time of a GET against the moment of its arrival. Whoever comes right after KEYS waits 267 ms, whoever comes later waits less, and after 294 ms the line is gone](./figures/keys.svg)
*Figure 18: 267 ms of one command cost 4,900 others up to 267 ms each. Simulated by one_thread.py.*

```text
$ python3 one_thread.py
...

KEYS * runs for 267 ms. 4,922 GETs wait longer than 1 ms, the last of them arrives 294 ms after it
arrives ms after KEYS       0    50   100   150   200   250   300   350
waits ms                  267   221   176   130    85    40     0     0
```

By hand: 16,667 × 0.267 = 4,444 requests arrive while `KEYS` runs. Working them off takes another 27 ms, in which 450 more get in line. Maré's programs give up after 50 ms, so most of the 4,444 take the node for dead, and ask the database. One curious question has become a small failure of node 3.

| Looks harmless | Why it isn't | Instead |
|---|---|---|
| `KEYS sku:*` | looks at every key | `SCAN`, which returns a few per call and lets others in between. A key can come twice [[34]](#r34) |
| `SMEMBERS`, `HGETALL` on 2 million members | copies all of them into one answer | `SSCAN`, `HSCAN`, or smaller sets |
| `DEL` of such a set | frees two million small blocks | `UNLINK`, a background thread frees them [[35]](#r35) |
| a Lua script with a loop | a script is one command | short scripts |
| `FLUSHALL` | the same on everything | `FLUSHALL ASYNC` |
| 1,000,000 keys that expire in the same second | housekeeping gets busy | spread the expiry by some random minutes |

`SLOWLOG GET 10` shows the last ten commands that took longer than 10 ms, the newest first. By default the log keeps 128 of them. [[15]](#r15) It counts only the work and not the wait in line, so the 4,444 victims aren't in it. You find them on the side of the clients.

<a id="th-22"></a>
## `TH-22` I/O Threads vs Worker Threads
<!-- One Thread |  | How Redis got helpers, and why Memcached always had them -->
Nuno's glance takes one second and the talking takes five. So give him helpers who listen and speak, and let him alone touch the board.

| | Redis and Valkey with `io-threads` | Memcached |
|---|---|---|
| Who reads and writes the network | several threads | several threads |
| Who runs commands | one thread | every thread, with locks on parts of the table |
| Default | 1, so no helpers [[15]](#r15) | 4 worker threads [[10]](#r10) |
| Commands on shapes are atomic | without any lock | there are no shapes |
| Limit | the one thread that's left | the hottest lock, then the network |

Valkey's developers measured what this brings: version 8.0 with 8 I/O threads reached 1.19 million requests a second where version 7.2 had reached 360,000, with `SET`s of 512 bytes from 650 clients on a server with 64 virtual cores (`c7g.16xlarge`). Not all of it comes from the threads. Version 8.0 also asks for memory before it needs it. [[16]](#r16)

- **It works because of the proportions of [Where 250 µs Go](#cp-18).** About five of the 5.55 µs are network and only one is work.
- **It doesn't help against `KEYS`.** The helpers can listen as well as they like, the board is occupied.
- **For Maré it's useless today**: the thread is busy for about a tenth of the time. Turn it on when one core of the node is near 100 % and the reason is many small commands.

Sources: [[10]](#r10)[[15]](#r15)[[16]](#r16)

<a id="dl-23"></a>
## `DL-23` Node Dies in Slow Motion
<!-- When a Node Dies | Twenty seconds | What each part knows and does between the death and the new primary -->
This is the Saturday from Level 1, with real times. Node 3 loses its power one millisecond after Clara's price tool has deleted the old price of the red shoe.

![Slow motion in eight steps. Clara's DEL reaches node 3 but not its replica. Node 3 dies. Ana's program waits 50 ms and asks the database. After 15 seconds the first primary suspects node 3, after 21 four of them agree, a second later the replica is the new primary, and it answers 59](./figures/failover.svg)
*Figure 19: For more than 20 seconds nothing seems to happen in the cluster. In the database everything happens. Times by failover.py.*

| Time | Cluster | Ana's program | Database |
|---:|---|---|---|
| -0.001 s | node 3 runs `DEL sku:88121` and answers 1. The copy hasn't heard of it | | has 49 |
| 0 s | node 3 loses its power | sends `GET sku:88121`, 28 bytes that nobody reads | 1,000 loads/s |
| 0.05 s | nobody has noticed | gives up waiting and asks the database | 17,500 loads/s arrive, 12,000 fit |
| 15.25 s | the first primary has waited 15 s for a sign of life: "node 3 *may* be dead" | the same for each read of node 3 | the same |
| 20.77 s | four of six primaries say so: `FAIL`. By default **all** nodes refuse now, because some slots have no owner | gets `CLUSTERDOWN` for every key | up to 100,000 loads/s arrive |
| 21.73 s | the replica has asked for votes, got four, and owns slots 5,461 to 8,191 | asks for the new map | 1,000 loads/s again |
| a moment later | the new primary answers `59` | shows 59 | has 49 |
| up to 24 h | the note ends | loads 49 | |

What the rules in the source code say, step by step: [[2]](#r2)

1. **Pings.** Each node asks another one "are you there?" once a second, and everybody it hasn't heard of for half the timeout, 7.5 s. The answers also carry news about others.
2. **Suspicion.** If a ping stays without an answer for the whole timeout of 15 s, the node is marked `PFAIL`, possibly failed. That's one node's private opinion.
3. **Agreement.** The opinions travel with the pings. Whoever counts a majority, 4 of 6 primaries, marks the node `FAIL` and tells everybody.
4. **The wait before the vote.** The replica waits 500 ms, so that the news gets around, plus 0 to 500 ms by chance, plus a second for each other replica of the same primary with newer data.
5. **The vote.** Each primary has one vote. With 4 the replica takes the slots.

**What if the machine comes back after 5 seconds?** Then nobody has noticed anything, node 3 is still the primary, and without a snapshot it's empty. Its replica copies the emptiness. That's worse than the [failover](../../../distributed-systems/replication-mechanics/failover-promotion/README.md), and [Settings That Matter](#op-14) says what helps.

**Two surprises.** The step from 0.05 to 15 seconds isn't spent working, it's spent *not being sure*. And the full stop at `FAIL` comes from the setting `cluster-require-full-coverage`. For a database it's right to refuse everything rather than half. For a cache it's wrong: write `no`, and the five living nodes go on.

<a id="dl-24"></a>
## `DL-24` Failure Detection Time
<!-- When a Node Dies |  | Why it takes 15 to 25 seconds, and what a shorter timeout costs -->
When is Nuno's silence long enough? If the others wait too little, they replace a keeper who only dropped his chalk. If they wait too long, the office is overrun.

![Two curves with the share of 300 deaths that have a new primary after so many seconds. With a timeout of 5 s all are done between 6 and 9 seconds, with 15 s between 18 and 25](./figures/detect.svg)
*Figure 20: The timeout moves the whole curve. The rest is about chance: when the last ping was sent, and how fast the news travels. Simulated by failover.py.*

```text
$ python3 failover.py
node timeout 15 s, 300 deaths: a new primary after 17.9 s at best, 21.7 in the middle, 24.6 at worst
  the run in the middle: first suspicion   15.25 s
  the run in the middle: FAIL              20.77 s
  the run in the middle: new primary       21.73 s
seconds  17.9 19.4 19.9 20.3 20.6 20.9 21.1 21.4 21.5 21.5 21.7 21.9 22.1 22.2 22.3 22.4 22.6 22.9 23.2 23.4 24.6
```

```text
$ python3 failover.py 5000
node timeout 5 s, 300 deaths: a new primary after 6.3 s at best, 7.9 in the middle, 9.0 at worst
  the run in the middle: first suspicion    5.27 s
  the run in the middle: FAIL               7.24 s
  the run in the middle: new primary        7.89 s
seconds  6.3 7.2 7.2 7.3 7.4 7.5 7.6 7.7 7.7 7.8 7.9 8.0 8.0 8.1 8.1 8.2 8.2 8.3 8.4 8.5 9.0
```

The bounds by hand, for 15 s: the ping that stays unanswered leaves between 0 and 7.5 s after the death. So a node suspects after 15 to 22.5 s. The vote adds 0.5 to 1 s, the news up to some seconds. The specification says it in one sentence: the timeout "plus a few more seconds". [[1]](#r1)

- **5 s is a good start for a cache.** The gap shrinks from 21.7 to 7.9 seconds, which is 64 % fewer lost reads.
- **What 1 s costs**: a snapshot stops a node for 210 ms (see [Fork & Copy-on-Write](#dl-27)), `KEYS` for 267, a hiccup of a [virtual machine](../../../cloud/compute/virtual-machines/README.md) for more. Each comes closer to a false alarm. And a false alarm isn't free, since the old primary comes back as a replica, and may have to copy all 21 GB. [[26]](#r26)
- **The simulation knows no slow networks** and no restarts. Take the shape from it, and your own numbers from a test: switch off a node, and measure at the clients.

Sources: [[1]](#r1)[[2]](#r2)

<a id="dl-25"></a>
## `DL-25` Asynchronous Replication Loss
<!-- When a Node Dies |  | Which writes a failover forgets, and why the deletes hurt -->
Rita hears everything a moment after Nuno has done it. What he did in his last moment, she never hears.

The change is applied, the client gets its answer, and then it goes to the replica. In a cache a lost `SET` that filled an empty place is no harm: the next reader misses and loads again. A lost `DEL` is another thing, since the replica has the *old* value and will say it with full confidence. A lost `SET` that replaced a value is just as bad.

| How a delete gets lost | Per failover of one node (**calc**) | Wrong until |
|---|---:|---|
| still on the way to the replica, [lag](../../../distributed-systems/replication-mechanics/replication-lag/README.md) 1 ms | 0.0004 | expiry |
| the same with a lag of 10 s, during a large copy or a network problem | 3.9 | expiry |
| sent while the node was dead, so nobody took it | **8.4** | expiry |

By hand: 200,000 changes a day / 86,400 s / 6 nodes = 0.386 deletes a second for node 3. Times 21.7 s that's 8.4.

- **The third row is the largest**, and easy to forget. The price tool sends its `DEL` to a dead node, gets an error after 50 ms, writes a line into a log, and that was it. Twenty seconds later the replica takes over with the old price.
- **The cure is to not give up on a delete.** Put it into a queue and try again until a node says yes. Facebook reads the changes from the log of its database and sends the deletes from there, so that they can be repeated. [[6]](#r6) More ways are in [Cache Invalidation](../cache-invalidation/README.md).
- **And an expiry on every key**, because no list of cures is complete.
- **`WAIT 1 50`** makes a program wait up to 50 ms until one replica has its writes, and answers how many have them. It narrows the gap and doesn't close it. If the answer is 0, the write stays on the primary all the same, and with several replicas another one may win the vote. [[33]](#r33) `min-replicas-to-write` (0 by default) lets a primary refuse writes when no replica is near.

Sources: [[1]](#r1)[[6]](#r6)[[15]](#r15)

<a id="dl-26"></a>
## `DL-26` Split-Brain Primaries
<!-- When a Node Dies |  | What happens if node 3 is alive but cut off -->
Suppose the board didn't fall. Somebody locked the door between the corridors. Nuno is still there, with a few tills on his side, and he has no idea that the plan on the other side says "ask Rita".

![Node 3 and some programs are cut off. Node 3 answers and takes writes for about 18 seconds, then it stops by itself. On the other side the replica becomes the primary after about 22 seconds. When the network is back, node 3 throws its data away](./figures/split.svg)
*Figure 21: The cut-off node stops itself, nearly always before the others have a new primary. What it wrote until then is lost. Times by failover.py.*

A primary that can't reach the majority of the primaries for longer than the timeout stops answering. [[1]](#r1) It finds that out by the same rule as everybody else: three of the five others must have left a ping without an answer for 15 seconds. [[2]](#r2) So it doesn't stop at 15 seconds sharp. The simulation again, with node 3 alive and cut off:

```text
$ python3 failover.py 15000 cut
node timeout 15 s, node 3 cut off 300 times
  node 3 stops  after 16.0 s at best, 18.4 in the middle, 21.0 at worst
  new primary   after 18.2 s at best, 22.0 in the middle, 24.2 at worst
  two primaries at once in 9 runs, for 1.1 s at most
```

That's why two nodes hardly ever work for the same slots at the same time. But "hardly ever" isn't "never": in 9 of the 300 runs both did, for up to 1.1 seconds. The price is on the other side: everything that programs wrote to node 3 before it stopped disappears when the network is back, because node 3 then becomes a replica of its successor and copies its data.

- **For a cache** it means old prices in two places: programs on Nuno's side read what he had, and deletes from the other side never reached him.
- **For a lock or a basket** it means damage. That's one more reason for the table in [What May Live in a Cache](#op-13).
- **Memcached has no split brain**, because no node has an opinion about others. It has something related: two clients with different lists of nodes.

The general problem: [Split Brain](../../../distributed-systems/failure-models/split-brain/README.md).

<a id="dl-27"></a>
## `DL-27` Fork & Copy-on-Write
<!-- When a Node Dies |  | Why a snapshot can need as much memory again as the data -->
How do you copy a board while people keep changing it? Redis has a trick for its snapshots, and it also needs it whenever a new replica wants all the data. It splits itself in two with a [system call](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md) named `fork`. The child sees the memory as it was at that moment and writes it out. The parent goes on. Both share all memory until the parent changes a piece, a *page*, and only then that page is copied: [Copy-on-Write](../../../operating-systems-virtualization/memory-management/copy-on-write/README.md).

| For 21 GB on node 3 | Result (**calc**) | How |
|---|---:|---|
| Standstill for `fork` itself | 210 ms | 10 ms per GB, measured on a newer type of AWS machine. The older type beside it in Redis's documentation needed 239 [[13]](#r13) |
| What's copied in that time | 41 MB | the page table: 8 bytes for each 4,096 |
| Writing the snapshot | 100 s | 20 GB of values at 200 MB/s (**set**) |
| Extra memory with pages of 4 KiB | 0.27 GB | 167 writes a second make 16,667 in that time, and each touches 4 pages (**set**) |
| Extra memory with *huge pages* of 2 MiB | **17 GB** | 21 GB are only 10,000 such pages. The same 16,667 writes, spread by chance, touch 81 % of them |

- **The last row kills nodes.** 21 GB of data and 17 GB of copies don't fit into 32 GB, and the operating system ends the process. Redis's documentation tells you to turn *transparent* [huge pages](../../../operating-systems-virtualization/memory-management/huge-pages/README.md) off. [[13]](#r13)
- **Reads could do the same.** Redis notes in each object when it was last used, so each `GET` is a small write. While a child is running it leaves that out. The comment in the source gives the reason: it "will trigger a copy on write madness". [[24]](#r24)
- **Turning off snapshots isn't enough.** Every replica that comes without data, such as a node that died and is back, makes its primary fork. [[26]](#r26) So `maxmemory` is 24 GB and not 32.
- **Does a cache need a snapshot at all?** Its use is a warm start: after a planned restart the node loads 20 GB from disk and doesn't begin empty. What it loads is old, though, and deletes from the meantime are missing. The two formats, snapshot (RDB) and log (AOF), are in [Snapshots & Append-Only Files](../../../data-storage/in-memory-engines/snapshots-append-only-files/README.md). [[14]](#r14)

<a id="dl-28"></a>
## `DL-28` Node Loss & Database Load
<!-- When a Node Dies |  | How many nodes a cluster needs so that the database survives the loss of one -->
Seven people a minute at an office that can answer five: that was one board of six. With computers the same sum decides how many nodes you need.

loads per second = reads × (lost share + remaining share × miss rate)

![Loads per second against the number of lost primaries, for clusters of 6, 9, 12 and 24 primaries. A line at 12,000 marks what the database can do. With 6 primaries the first loss is above it, with 9 exactly on it, with 24 even the second is below](./figures/loss.svg)
*Figure 22: The same 120 GB on more and smaller nodes: each loss hurts less. Computed by model.py.*

```text
$ python3 model.py 3
3  Primaries lost without a copy: loads/s that reach the database (it can do 12,000)
   lost                0        1        2        3      all
   of  6 nodes     1,000   17,500   34,000   50,500  100,000
   of  9 nodes     1,000   12,000   23,000   34,000  100,000
   of 12 nodes     1,000    9,250   17,500   25,750  100,000
   of 24 nodes     1,000    5,125    9,250   13,375  100,000
   the loss of one fits from 9 primaries on: (100,000 - 1,000) / (12,000 - 1,000) = 9
```

By hand, one of six: 100,000 × (1/6 + 5/6 × 0.01) = 16,667 + 833 = **17,500** loads/s against 12,000.

- **Nine nodes instead of six** solve it on paper, and exactly at the limit, without any reserve. Twelve with 10 GB each leave a quarter free.
- **Replicas don't solve it alone.** They end the gap after 21.7 s, or 7.9 with the shorter timeout. For 21.7 s the database gets 146 % of what it can do. Its line grows by 5,500 every second, to about 119,000, and soon nearly every query takes longer than anybody waits. When the replica takes over, the hits are back and the line gets shorter. If the node comes back *empty* it's worse: the loads that time out never reach the cache, so the misses stay, and the trouble keeps itself alive. That was Slack's morning.

**The cures, sorted by how much of the trouble they take away:**

| Cure | What it does at Maré | What it doesn't |
|---|---|---|
| Limit the loads to 12,000/s | the database lives. 5,500 reads/s get an old page or an error, 5.5 % of all | those 5.5 % aren't happy |
| More and smaller primaries | from 9 on the loss of one fits | loss of a whole zone with a third of the nodes |
| Shorter timeout, 5 s | a gap of 7.9 s instead of 21.7 | the first second |
| *Gutter* nodes: a small spare pool that takes over at once with short expiry | the most popular notes are back after seconds, with no vote | it starts empty. Maré needs 33 % hits there to stay under 12,000 loads/s (**calc**). Facebook's got past 35 % in under four minutes [[6]](#r6) |
| One load per key at a time | helps for the hottest keys: [Cache Stampede](../cache-stampede/README.md) | 6.7 million different keys |

The first one is the guard at the office, and it's the only one that also works against causes nobody has thought of. How to refuse well: [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md). One detail belongs to it: each request to the dead node waits 50 ms, so 16,667 × 0.05 = 833 requests of the shop hang there at any moment (**calc**). A [Circuit Breaker](../../../reliability-performance/resilience-patterns/circuit-breaker/README.md) that stops asking node 3 after some errors gives them back.

<a id="sc-29"></a>
## `SC-29` Slot Migration
<!-- Growing & Watching | A cluster changes | How a seventh node gets its share without a wave of misses -->
A seventh board arrives. The quick way is to change the plan and leave the new board empty. Then a seventh of all questions goes to the office at once: 15,143 loads/s (**calc**), too many again.

The careful way copies the notes first. The new node gets 2,340 slots with 17.1 GB, which takes 171 s at 100 MB/s (**set**). The question is who answers for a slot that's half here and half there.

| Moment | Node 3 (old) | Node 7 (new) |
|---|---|---|
| before | owns slot 6457 | |
| moving | answers for keys that it still has. For others: `ASK 6457 10.20.7.1:6379` | answers only if the client says `ASKING` first |
| after | `MOVED 6457 10.20.7.1:6379` | owns it |

`ASK` means "this once", `MOVED` means "from now on". A client that mixes them up writes a wrong map. [[1]](#r1)

Since version 8.4 Redis can move slots in one piece (`CLUSTER MIGRATION IMPORT`). The new node copies them like a replica, while the old one goes on answering. At the end the old one holds back writes for a moment, and the owner changes in one step, so nobody needs `ASK`. [[28]](#r28)[[41]](#r41) Memcached has no migration. Facebook warmed up a new cluster by letting its misses ask an old one instead of the database. [[6]](#r6)

- **Move at night.** Each key that's read, sent and deleted costs the one thread some time.
- **A large key moves as one.** A set of 500 MB is five seconds at 100 MB/s, and with the older way the node stands still for it.

<a id="sc-30"></a>
## `SC-30` Key Metrics
<!-- Growing & Watching |  | Nine numbers that tell you about trouble before the shop does -->
What would Clara look at when she walks through the corridor? The line, the empty spots, and whether Rita keeps up.

| Look at | In `INFO` or at the client | Worry when (**set** for Maré) |
|---|---|---|
| hit ratio per node | `keyspace_hits / (hits + misses)` | under 95 %: 5,000 loads/s, five times the usual |
| slowest requests **at the client** | p99 and p99.9, the time that 99 of 100 and 999 of 1,000 stay under | over 5 ms. The server's own numbers don't contain the line |
| one core of the node | processor time of the main thread | over 60 % |
| memory | `used_memory` against `maxmemory` | over 90 % |
| thrown out | `evicted_keys` per second | it rises and the hit ratio falls |
| fragmentation | `mem_fragmentation_ratio` | over 1.5, and under 1 means that memory was swapped to disk |
| connections | `connected_clients` | over 60 % of `maxclients` |
| the copy | `master_link_status`, `master_last_io_seconds_ago` | not `up`, or over 5 |
| loads at the database | the shop's own counter | over 6,000/s, half of what fits |

**The last row is the most important and isn't on any cache dashboard.** The cache's health is good to know. The distance between today's loads and the 12,000 is what decides whether the next failure is a story or an outage.

<a id="rc-31"></a>
## `RC-31` ChatGPT Data Leak, 2023
<!-- Real Cases | What happened to others | How a canceled request gave one user the data of another -->
**What people saw.** On Monday, 20 March 2023, some users of ChatGPT saw titles of conversations that weren't theirs. OpenAI took the service offline. Later it found that more was possible. In a window of nine hours, from 1 a.m. to 10 a.m. Pacific time, others may have seen the payment details of 1.2 % of the ChatGPT Plus subscribers who were active then: name, email address, payment address, and the type, the last four digits and the expiry date of the card. Whole card numbers were never visible. [[3]](#r3)

**What happened inside.** OpenAI keeps user information in a Redis Cluster and asks it through `redis-py` from Python programs with *asyncio*, where many requests share a pool of connections. RESP's answers don't name their question. Everything depends on each question being followed by the reading of its answer.

![Sequence of messages. Ana's request sends GET and is canceled. Her answer waits in the connection. Ben's request takes the connection, sends its own GET and reads the first answer, which is Ana's. Elif gets Ben's](./figures/leak.svg)
*Figure 23: One canceled read shifts the connection by one answer. In the yellow bar Ana's card waits for somebody to read it. From then on everybody gets the one before.*

| Time | What happened |
|---|---|
| 17 March | a developer opens issue 2624 in the project: cancel at the right moment, and the connection is "off by 1" [[17]](#r17) |
| 20 March, 1 a.m. | OpenAI brings out a change that by accident causes many more canceled Redis requests |
| until 10 a.m. | on some connections a question was sent and its answer not read. The next user reads it. Mostly the type doesn't fit, and that gives an error. Sometimes it fits |
| that Monday | ChatGPT goes offline |
| 24 March | the report. It says that the library is repaired |

**The cause** is a missing step: when a request was canceled between sending and reading, the connection went back into the pool as if nothing had happened. **The change**: the client closes such a connection. In version 8.2.1 it's `except BaseException`, `disconnect`, `raise`. [[18]](#r18) OpenAI also wrote that it added checks that the data from the cache belongs to the user who asks. How many people really saw foreign data isn't public. The report calls the number "extremely low".

**In the language of the store**: Ana asked for a card, ran away before Nuno answered, and Ben, who stood behind her, was told what was on Ana's card.

**The rule**: put the owner into the value, `{"user": "ben", ...}`, and compare it after reading. It costs a few bytes, and it would have turned every wrong answer into an error. You can cause this failure yourself in [Break It](#by-38).

<a id="rc-32"></a>
## `RC-32` Slack, 22 February 2022
<!-- Real Cases |  | How a careful rollout emptied the cache faster than it filled -->
**What people saw.** Just after 6 a.m. Pacific time many people couldn't connect to Slack. [[4]](#r4)

**What happened inside.** Slack was updating a small program (the agent of Consul, which tells who's alive) on 25 % of its machines, one after the other. Two such steps in the week before had gone well. When the agent restarts on a Memcached node, the node vanishes from the list for a moment. A control program, Mcrib, does its job: it puts a spare node in its place, which is empty. When the old node comes back it's wiped, so that it can't say anything old. Every restart cost the cache a piece.

```mermaid
flowchart TB
    A["Agent restarts on<br/>one cache node after<br/>the other"] --> B["Empty nodes take<br/>their places"]
    B --> C["More misses"]
    C --> D["Database: one miss asks<br/>every shard"]
    D --> E["Queries time out"]
    E --> F["The cache can't be<br/>filled again"]
    F --> C
```
*Figure 24: The circle at the bottom turns by itself. The restarts only had to push it once.*

**The cause** was three things at once: the loss of nodes at the hour with the most users, a query for group conversations that had to ask *every* part (shard) of the database for each miss, and programs that tried again when they failed. The report says that the database load grew faster than the share of misses.

**What was changed**, in this order: Slack throttled the start of its app, so that people who were already in could work. It raised the limit too fast once, and had to lower it again. It changed the query so that it asked only for what was missing, and let it read from replicas. Later the query got a table that's split over the shards by conversation, so that one miss asks one shard and not all of them. How far the hit ratio fell isn't in the report. The same morning, told from the side of the query: [Cache-Aside](../../caching-strategies/cache-aside/README.md#rc-18).

**In the language of the store**: somebody took the boards down for cleaning, one after the other, in the busiest hour, and each came back wiped. **The rule** is [Node Loss & Database Load](#dl-28): one node at a time, and the next one only when the hit ratio is back.

<a id="rc-33"></a>
## `RC-33` GitHub, 28 January 2016
<!-- Real Cases |  | Why a site couldn't start without its Redis servers -->
**What people saw.** GitHub was unavailable for two hours and six minutes. [[5]](#r5)

| Time (UTC) | What happened |
|---|---|
| 00:23 | a short disturbance of the power in the main data center. A bit more than 25 % of the servers restart |
| 00:32 | the status page turns red, eight minutes after the site was gone |
| the next minutes | many errors about connections to Redis. The team looks for a fault in the network, and raises its defenses against an attack that isn't one |
| then | several Redis clusters are gone completely: all their machines were of one hardware type, in different racks, and that type didn't find its disks after the restart |
| then | the application processes don't start. They need Redis for that |
| about 02:30 | the clusters are rebuilt on other hardware, the application starts, the site is back |

**The cause** of the two hours wasn't the power, which was gone only briefly. GitHub wrote: "We had inadvertently added a hard dependency on our Redis cluster being available within the boot path of our application code." The load balancers and many of the application's servers had never been off. They couldn't start the application without Redis.

**What was announced**: a test that the application starts while such systems are missing, better circuit breakers, and new firmware against the lost disks. The report doesn't say what was in those Redis clusters. It speaks of data that was restored, so they were probably more than a cache.

**In the language of the store**: the shop didn't open because the boards were missing, though the office was open. **The rule**: start your program once with the cache switched off, in every test run. And spread copies over different kinds of machines, not only over different racks.

<a id="rc-34"></a>
## `RC-34` Memcached at Facebook, 2013
<!-- Real Cases |  | How one company ran a billion requests a second on a cache without promises -->
**What people would have seen** is slow pages: a popular page needed 521 items on average, from hundreds of Memcached servers. The paper of 2013 is the best description of a large cache that a company has published. [[6]](#r6) It's a design and not an accident, and each part answers a failure from this page.

```mermaid
flowchart LR
    W["Web servers"] -->|"get, over UDP"| M["Hundreds of<br/>Memcached nodes"]
    W -.->|"a node doesn't answer"| G["Gutter: about 1 %<br/>of the nodes"]
    W -->|"a miss, or a change"| D[("MySQL")]
    D --> Q["mcsqueal reads<br/>the commit log"]
    Q -->|"delete"| R["mcrouter"]
    R --> M
```
*Figure 25: The way of reading is above. A change goes the way below: into the database, out of its log, and to the nodes as a delete that can be sent again.*

| Trouble | Their answer |
|---|---|
| a node dies, and its load falls on the database | the *gutter*: about 1 % spare nodes. A client that gets no answer asks there, and stores the result there for a short time |
| the same key is loaded by thousands | *leases*: one gets the permission to load, the others wait a moment |
| a delete gets lost | deletes come from the database's log and are repeated |
| too many answers arrive at one moment | clients limit how many questions are open |
| a whole new cluster is empty | its misses ask a warm cluster first |

The gutter reduced the failures that clients see by 99 %. When a server failed completely, more than 35 % of the questions to the gutter were hits after less than four minutes. Compare the other choice, to spread the keys of the dead node over the living ones: if one key alone has 20 % of a node's load, its new home may fall next, and then the next one.

**In the language of the store**: beside the six boards hangs a small empty one. When a board falls, people use the small one until the hook is repaired, and nobody has to agree on anything first.

# Build your own
A small Redis in Python, with nothing but its standard library: first the bytes, then a server, then a cluster that loses a node.

<a id="by-35"></a>
## `BY-35` Server That Speaks RESP
<!-- Build Your Own | Six steps | The 28 bytes, a dictionary, expiry and an event loop -->
All files are in [build/](build/). Put them into one folder and start each with `python3`. The first step has no network. It turns a command into bytes, bytes into a command, and runs it on a dictionary.

```python
"""Step 1: one command as bytes, a dictionary, and the answer as bytes. No network yet."""

def pack(*words):                       # what a client sends: how many words, then each with its length
    out = b"*%d\r\n" % len(words)
    for w in words:
        w = w if isinstance(w, bytes) else str(w).encode()
        out += b"$%d\r\n%s\r\n" % (len(w), w)
    return out

def read(buf):                          # the first whole command in buf and its length in bytes
    end = buf.find(b"\r\n")
    if end < 0:
        return None                     # not even the first line is here yet
    words, pos = [], end + 2
    for _ in range(int(buf[1:end])):
        end = buf.find(b"\r\n", pos)
        if end < 0:
            return None
        start, size = end + 2, int(buf[pos + 1:end])
        pos = start + size + 2
        if len(buf) < pos:
            return None                 # the word is cut off: wait for more bytes
        words.append(bytes(buf[start:start + size]))
    return words, pos

class Store:
    def __init__(self):
        self.notes = {}

    def run(self, words):               # one command, start to end, nothing in between
        name, key = words[0].upper(), words[1] if len(words) > 1 else None
        if name == b"SET":
            self.notes[key] = words[2]
            return b"+OK\r\n"
        if name == b"GET":
            value = self.notes.get(key)
            return b"$-1\r\n" if value is None else b"$%d\r\n%s\r\n" % (len(value), value)
        if name == b"DEL":
            return b":%d\r\n" % (self.notes.pop(key, None) is not None)
        return b"-ERR unknown command\r\n"

if __name__ == "__main__":
    store = Store()
    for words in (("SET", "sku:88121", "red shoe 59"), ("GET", "sku:88121"), ("GET", "sku:88122")):
        sent = pack(*words)
        print(len(sent), "bytes", sent)
        print("       ->", store.run(read(sent)[0]))
    print("half a command:", read(pack("GET", "sku:88121")[:20]))
```

```text
$ python3 step1.py
46 bytes b'*3\r\n$3\r\nSET\r\n$9\r\nsku:88121\r\n$11\r\nred shoe 59\r\n'
       -> b'+OK\r\n'
28 bytes b'*2\r\n$3\r\nGET\r\n$9\r\nsku:88121\r\n'
       -> b'$11\r\nred shoe 59\r\n'
28 bytes b'*2\r\n$3\r\nGET\r\n$9\r\nsku:88122\r\n'
       -> b'$-1\r\n'
half a command: None
```

The 28 bytes are those from [RESP & Memcached Protocols](#cp-17). The last line shows why `read` may answer "not yet": a network delivers bytes and not commands, and a command can arrive in two halves.

**Step 2** adds what makes it a cache server: notes with an end, and one thread for all connections. `Server.run` is Nuno. `select` tells him who has said something.

```python
"""Step 2: notes with an end, and one thread that serves every connection in turn."""
import selectors, socket, threading, time
from step1 import Store, pack, read

class Timed(Store):
    def __init__(self):
        super().__init__()
        self.ends = {}

    def run(self, words):
        name, key = words[0].upper(), words[1] if len(words) > 1 else None
        if key in self.ends and time.monotonic() >= self.ends[key]:
            self.notes.pop(key, None)               # nobody watches the clock: the next reader finds it expired
            del self.ends[key]
        if name in (b"SET", b"DEL"):
            self.ends.pop(key, None)
        if name == b"SET" and len(words) == 5 and words[3].upper() == b"PX":
            self.ends[key] = time.monotonic() + int(words[4]) / 1000
        return super().run(words)

class Server(threading.Thread):
    def __init__(self, store):
        super().__init__(daemon=True)
        self.store, self.door = store, socket.create_server(("127.0.0.1", 0))
        self.port, self.alive = self.door.getsockname()[1], True
        self.start()

    def run(self):                                  # the event loop: whoever has bytes for us is next
        ready = selectors.DefaultSelector()
        ready.register(self.door, selectors.EVENT_READ, None)
        while self.alive:
            for item, _ in ready.select(0.02):
                if item.data is None:
                    conn = self.door.accept()[0]
                    ready.register(conn, selectors.EVENT_READ, bytearray())
                    continue
                conn, buf = item.fileobj, item.data
                try:
                    data = conn.recv(65536)
                except OSError:
                    data = b""
                if not data:
                    ready.unregister(conn)
                    conn.close()
                    continue
                buf += data
                while (found := read(buf)):         # several commands may have arrived together
                    del buf[:found[1]]
                    conn.sendall(self.store.run(found[0]))
        for item in list(ready.get_map().values()):
            item.fileobj.close()                    # the machine is gone, and all connections with it

class Client:
    def __init__(self, port):
        self.sock = socket.create_connection(("127.0.0.1", port), timeout=5)
        self.file = self.sock.makefile("rb")

    def send(self, *words):
        self.sock.sendall(pack(*words))

    def answer(self):
        line = self.file.readline()
        if not line:
            raise ConnectionError("the node is gone")
        kind, rest = line[:1], line[1:-2]
        if kind == b"$":
            return None if rest == b"-1" else self.file.read(int(rest) + 2)[:-2].decode()
        return int(rest) if kind == b":" else rest.decode()

    def ask(self, *words):
        self.send(*words)
        return self.answer()

if __name__ == "__main__":
    server = Server(Timed())
    ana, ben = Client(server.port), Client(server.port)
    print("Ana  SET ", ana.ask("SET", "sku:88121", "red shoe 59", "PX", 200))
    print("Ben  GET ", ben.ask("GET", "sku:88121"))
    time.sleep(0.25)
    print("Ben  GET ", ben.ask("GET", "sku:88121"), " after 250 ms, the note ended at 200")
    for n in range(3):
        ana.send("SET", "n", n)                     # three commands on their way, no answer read yet
    print("Ana  pipeline ", [ana.answer() for _ in range(3)])
```

```text
$ python3 step2.py
Ana  SET  OK
Ben  GET  red shoe 59
Ben  GET  None  after 250 ms, the note ended at 200
Ana  pipeline  ['OK', 'OK', 'OK']
```

- **Expiry without a clock.** Nobody watches the notes. The next reader finds that the note has ended and removes it. Real Redis does that too. Ten times a second it also walks through a part of its table and throws out what has ended, so that notes nobody asks for don't stay for ever. [[36]](#r36)
- **The last line is a pipeline**: three questions on their way at once, and the answers come in the same order.
- **What's missing** against the real one: slow readers. `sendall` waits if a client doesn't pick up its answer, and with it waits everybody else. Redis keeps the rest in a buffer for each client.

<a id="by-36"></a>
## `BY-36` Three Nodes & MOVED
<!-- Build Your Own |  | Slots, a plan, and a client that learns -->
**Step 3** is the plan on the wall. `slot` is the formula of Redis Cluster, and the `assert` compares it with the test value from the specification. A `Node` refuses keys that aren't its own.

```python
"""Step 3: three nodes share 16,384 slots. Whoever asks the wrong one is told the right one."""
import binascii
from step2 import Client, Server, Timed

def slot(key):
    key = key if isinstance(key, bytes) else key.encode()
    start = key.find(b"{")
    end = key.find(b"}", start + 1)
    if start >= 0 and end > start + 1:              # a hash tag: only the part in braces counts
        key = key[start + 1:end]
    return binascii.crc_hqx(key, 0) % 16384         # CRC16/XMODEM, as in Redis Cluster

class Node(Timed):
    def __init__(self, plan, me):
        super().__init__()
        self.plan, self.me = plan, me               # plan: slot -> number of the node, shared by all nodes

    def run(self, words):
        if len(words) > 1:
            s = slot(words[1])
            if self.plan[s] != self.me:
                return b"-MOVED %d node%d\r\n" % (s, self.plan[s])
        return super().run(words)

def share(count):                                   # equal pieces, one after the other
    return [s * count // 16384 + 1 for s in range(16384)]

class Cluster:
    """The client. It keeps its own copy of the plan and learns from every MOVED."""
    def __init__(self, ports, plan):
        self.ports, self.plan, self.lines, self.moved = ports, list(plan), {}, 0

    def ask(self, name, key, *rest):
        for _ in range(5):
            n = self.plan[slot(key)]
            if n not in self.lines:
                self.lines[n] = Client(self.ports[n])
            got = self.lines[n].ask(name, key, *rest)
            if not str(got).startswith("MOVED"):
                return got
            self.moved += 1
            _, s, node = got.split()
            self.plan[int(s)] = int(node[4:])

if __name__ == "__main__":
    plan = share(3)
    ports = {n: Server(Node(plan, n)).port for n in (1, 2, 3)}
    assert slot("123456789") == 0x31C3 % 16384      # the test value of the specification
    for key in ("sku:88121", "sku:88122", "{88121}:price", "{88121}:stock"):
        print(f"{key:14} slot {slot(key):5}  node {plan[slot(key)]} of 3")
    print("asking node 1:", Client(ports[1]).ask("GET", "sku:88121"))
    old = Cluster(ports, [1] * 16384)               # a client that believes node 1 has everything
    for n in range(300):
        old.ask("SET", f"sku:{n}", n)
    first, old.moved = old.moved, 0
    for n in range(300):
        assert old.ask("GET", f"sku:{n}") == str(n)
    print(f"300 writes with a wrong plan: {first} redirects. 300 reads after that: {old.moved}")
```

```text
$ python3 step3.py
sku:88121      slot  6457  node 2 of 3
sku:88122      slot 10586  node 2 of 3
{88121}:price  slot  4345  node 1 of 3
{88121}:stock  slot  4345  node 1 of 3
asking node 1: MOVED 6457 node2
300 writes with a wrong plan: 199 redirects. 300 reads after that: 0
```

With three nodes the red shoe is on node 2. Its slot is still 6457: the rule stays, the plan is another one. The client that thought node 1 has everything was sent on 199 times and learned one slot each time. After that it never asked the wrong node again.

<a id="by-37"></a>
## `BY-37` Node That Dies
<!-- Build Your Own |  | Count the walks to the database, and find the price that came back -->
**Step 4** gives each node a copy that hears of every change a moment later. Then Clara changes a price, and the node dies before the copy has heard.

```python
"""Step 4: a node dies. Count who walks to the database, then let a copy take over that is a little behind."""
from step2 import Server, Timed
from step3 import Cluster, Node, share, slot

class Primary(Node):
    def __init__(self, plan, me, copy):
        super().__init__(plan, me)
        self.copy, self.late, self.link = copy, [], True

    def run(self, words):
        answer = super().run(words)
        if words[0].upper() in (b"SET", b"DEL") and not answer.startswith(b"-"):
            self.late.append(words)                 # the client gets its OK now, the copy hears of it later
            if self.link:
                self.pass_on()
        return answer

    def pass_on(self):
        while self.late:
            self.copy.run(self.late.pop(0))

if __name__ == "__main__":
    plan, prices = share(3), {f"sku:{n}": "59" for n in range(88000, 91000)}
    copies = {n: Timed() for n in (1, 2, 3)}
    stores = {n: Primary(plan, n, copies[n]) for n in (1, 2, 3)}
    nodes = {n: Server(stores[n]) for n in (1, 2, 3)}
    shop = Cluster({n: nodes[n].port for n in nodes}, plan)
    loads = 0

    def price(key):                                 # cache-aside: look, else ask the database
        global loads
        try:
            got = shop.ask("GET", key)
        except OSError:                             # the node is gone, and that must not stop the shop
            shop.lines.pop(shop.plan[slot(key)], None)
            got = None
        if got is None:
            loads += 1
            return prices[key]
        return got

    def everybody(when):
        global loads
        loads = 0
        wrong = sum(price(key) != prices[key] for key in prices)
        print(f"{when:34} {loads:5} of {len(prices)} reads load from the database, {wrong} wrong prices")

    for key, value in prices.items():
        shop.ask("SET", key, value)
    everybody("all nodes well")

    dead = plan[slot("sku:88121")]
    stores[dead].link = False                       # from here on, nothing reaches the copy any more
    prices["sku:88121"] = "49"
    print("Clara: 59 becomes 49, DEL answers", shop.ask("DEL", "sku:88121"))
    nodes[dead].alive = False                       # and the node dies with the DEL in its buffer
    nodes[dead].join()
    nodes[dead].door.close()
    everybody(f"node {dead} is dead")

    nodes[dead] = Server(copies[dead])              # the copy becomes the primary
    shop.ports[dead] = nodes[dead].port
    everybody("its copy has taken over")
    print("price of the red shoe:", price("sku:88121"), " in the database:", prices["sku:88121"])
```

```text
$ python3 step4.py
all nodes well                         0 of 3000 reads load from the database, 0 wrong prices
Clara: 59 becomes 49, DEL answers 1
node 2 is dead                       987 of 3000 reads load from the database, 0 wrong prices
its copy has taken over                0 of 3000 reads load from the database, 1 wrong prices
price of the red shoe: 59  in the database: 49
```

A third of the nodes is dead, and 987 of 3,000 reads go to the database, a third. When the copy takes over, the loads are gone at once, and one price is wrong: the red shoe costs 59 again. Nothing in the output of the cache says so. Only the comparison with the database finds it.

<a id="by-38"></a>
## `BY-38` Break It
<!-- Build Your Own |  | One long command, and one canceled read -->
**Step 5**: five clients ask for one price again and again. Then somebody sends `KEYS`.

```python
"""Step 5, break it: one long command, and everybody waits."""
import sys, threading, time
from step2 import Client, Server, Timed

class Talkative(Timed):
    def run(self, words):
        if words[0].upper() == b"KEYS":             # looks at every key there is, like the real one
            found = sum(key.startswith(words[1]) for key in self.notes)
            return b":%d\r\n" % (found)
        return super().run(words)

if __name__ == "__main__":
    store = Talkative()
    store.notes = {b"sku:%d" % n: b"59" for n in range(1_000_000)}
    server = Server(store)
    sys.setswitchinterval(0.0005)
    waits, stop = [], threading.Event()

    def ben():
        line = Client(server.port)
        while not stop.is_set():
            start = time.perf_counter()
            line.ask("GET", "sku:88121")
            waits.append((time.perf_counter() - start) * 1000)
            time.sleep(0.001)

    others = [threading.Thread(target=ben) for _ in range(5)]
    for t in others:
        t.start()
    time.sleep(0.5)
    calm = sorted(waits)
    waits.clear()
    start = time.perf_counter()
    count = Client(server.port).ask("KEYS", "sku:")
    took = (time.perf_counter() - start) * 1000
    time.sleep(0.05)
    stop.set()
    for t in others:
        t.join()
    print(f"before:        half of all GETs under {calm[len(calm) // 2]:.2f} ms")
    print(f"KEYS sku:      {count:,} keys in {took:.0f} ms")
    print(f"meanwhile:     the five slowest GETs {', '.join(f'{w:.0f}' for w in sorted(waits)[-5:])} ms")
```

```text
$ python3 step5.py
before:        half of all GETs under 0.17 ms
KEYS sku:      1,000,000 keys in 118 ms
meanwhile:     the five slowest GETs 116, 116, 116, 116, 116 ms
```

Expected: some 100 ms for a million keys in Python, and each of the five clients is caught once. That's what the last line shows: five waits, almost as long as the command. Whoever asked in the first moment waits longest.

**Step 6** is the failure of [ChatGPT's data leak](#rc-31). Ana's request is canceled after the question was sent and before the answer was read.

```python
"""Step 6, break it again: a canceled read leaves its answer in the connection for the next user."""
import asyncio, sys
from step1 import pack
from step2 import Server, Timed

class Line:
    """One connection that all requests of a program take in turns."""
    def __init__(self, port, careful):
        self.port, self.careful, self.pipe = port, careful, None

    async def ask(self, *words, slow=0):
        if self.pipe is None:
            self.pipe = await asyncio.open_connection("127.0.0.1", self.port)
        reader, writer = self.pipe
        try:
            writer.write(pack(*words))
            await asyncio.sleep(slow)               # the answer is on its way, and we aren't back yet
            size = int((await reader.readline())[1:])
            return (await reader.readexactly(size + 2))[:-2].decode()
        except asyncio.CancelledError:
            if self.careful:                        # the cure: a connection with an open question is thrown away
                writer.close()
                self.pipe = None
            raise

async def main(careful):
    server = Server(Timed())
    for name in ("ana", "ben", "elif"):
        server.store.notes[b"user:" + name.encode()] = b"card of " + name.encode()
    line = Line(server.port, careful)
    request = asyncio.create_task(line.ask("GET", "user:ana", slow=0.2))
    await asyncio.sleep(0.05)
    request.cancel()                                # Ana closes the page
    await asyncio.wait([request])                   # let her request end before anybody takes the line
    for name in ("ben", "elif"):
        print(f"{name:5} asks for user:{name:5} and gets: {await line.ask('GET', 'user:' + name)}")

asyncio.run(main(careful="careful" in sys.argv))
```

```text
$ python3 step6.py
ben   asks for user:ben   and gets: card of ana
elif  asks for user:elif  and gets: card of ben
```

```text
$ python3 step6.py careful
ben   asks for user:ben   and gets: card of ben
elif  asks for user:elif  and gets: card of elif
```

Without care, Ben gets Ana's card and Elif gets Ben's. The connection stays wrong for ever, one answer behind. With care, the canceled request closes its connection, and the next request opens a new one. That costs one extra trip. It has to happen before anybody else takes the connection, so `main` waits until Ana's request has really ended. Real pools make sure of it by lending a connection to one request at a time.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own |  | Five questions from easy to hard, with answers that have run -->
**1.** On which node is `sku:31007`, with six nodes and with three? Compute the slot with `slot` from step 3.

<details><summary>Answer</summary>

```text
$ python3 answers.py 1
slot 14117, node 6 of 6, node 3 of 3
```

By hand: slots 13,653 to 16,383 belong to node 6 of 6, and 14,117 is one of them.
</details>

**2.** How many primaries does Maré need so that the database survives the loss of *two* at once, both without a copy? Use the formula of [Node Loss & Database Load](#dl-28).

<details><summary>Answer</summary>

With n nodes: 100,000 × (2/n + (1 - 2/n) × 0.01) = 1,000 + 198,000/n. That has to be at most 12,000, so n is at least 198,000 / 11,000 = **18**. Each one would hold 6.7 GB of values. `model.py` checks it with an `assert`.
</details>

**3.** After step 4 the wrong price stays for ever, because the notes have no end. Give the note an end of 300 ms and show that it heals.

<details><summary>Answer</summary>

Store with `PX 300`. The copy knows the end as well, since it's part of the command. This is `three` in [answers.py](build/answers.py):

```python
def three():                                        # a note with an end corrects itself
    copy = Timed()                                  # the copy never heard of the DEL
    copy.run([b"SET", b"sku:88121", b"59", b"PX", b"300"])
    shop = Cluster({1: Server(copy).port}, [1] * 16384)
    print("after the failover:", shop.ask("GET", "sku:88121"))
    time.sleep(0.35)
    print("after the end:     ", shop.ask("GET", "sku:88121"), " so the shop loads 49")
```

```text
$ python3 answers.py 3
after the failover: 59
after the end:      None  so the shop loads 49
```

At Maré the end is after 24 hours. For popular prices choose a minute.
</details>

**4.** The database in step 4 can do 360 loads in the time of the 3,000 reads, 12 of 100 as at Maré. Build the guard. How many readers are sent away while node 2 is dead?

<details><summary>Answer</summary>

```python
def four():                                         # the guard at the office
    plan, allowed = share(3), 360                   # 12 of 100 reads, like Maré's database
    keys = [f"sku:{n}" for n in range(88000, 91000)]
    loads = sum(plan[slot(key)] == 2 for key in keys)          # node 2 is dead
    print(f"{loads} loads wanted, {min(loads, allowed)} served, {max(0, loads - allowed)} of {len(keys)} readers hear: not now")
```

```text
$ python3 answers.py 4
987 loads wanted, 360 served, 627 of 3000 readers hear: not now
```

That's 21 % of all readers. At Maré it's 5.5 %, because there a sixth is lost and not a third. Without the guard all 987 would have to wait for a database that never catches up.
</details>

**5.** (hard) Add a fourth node to step 3 and give it every fourth slot, once with an empty board and once with the notes. Count misses and redirects.

<details><summary>Answer</summary>

```python
def five(move):                                     # a fourth node, with or without its notes
    plan = share(3)
    stores = {n: Node(plan, n) for n in (1, 2, 3, 4)}
    shop = Cluster({n: Server(stores[n]).port for n in stores}, plan)
    keys = [f"sku:{n}" for n in range(88000, 91000)]
    for key in keys:
        shop.ask("SET", key, 59)
    for s in range(0, 16384, 4):                    # every fourth slot goes to node 4
        if move:
            old = stores[plan[s]].notes
            for key in [k for k in old if slot(k) == s]:
                stores[4].notes[key] = old.pop(key)
        plan[s] = 4                                 # all nodes know it now, the client doesn't
    misses = sum(shop.ask("GET", key) is None for key in keys)
    print(f"{'notes moved' if move else 'plan changed only':18} {misses:4} misses, {shop.moved} redirects")
```

```text
$ python3 answers.py 5
plan changed only   740 misses, 740 redirects
notes moved           0 misses, 740 redirects
```

The redirects are the same in both runs, since the client has the old map either way. The misses are the difference: whoever changes only the plan sends a quarter of all readers to the database. This version moves a slot between two commands. A real cluster can't stop for that, and that's what `ASK` is for.
</details>

The other programs: `python3 model.py` prints every sum of Levels 2 and 3, `python3 one_thread.py` the line in front of one thread, `python3 failover.py 5000` the deaths with a shorter timeout, and `python3 path.py` measures a `GET` on your computer.

# Reference
Mistakes, formulas and sources, to look up later.

<a id="rf-40"></a>
## `RF-40` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right, and what is true -->
| What people say | What is true |
|---|---|
| "We have replicas, so losing a node is no problem" | they take over after 18 to 25 s with default settings. The database has to live through that |
| "Redis is fast because it's written in C and its table is good" | the work is 1 of 250 µs. It's fast because it needs one trip and no disk |
| "One thread can't be enough" | at Maré it's busy for about a tenth of the time. The nodes are there for the memory |
| "The cache is only an optimization" | not if the database can do 12 of 100 reads |
| "It's a cache, so losing writes is harmless" | losing one that filled an empty place is. Losing a `DEL`, or a `SET` that replaced something, brings an old price back |
| "32 GB of memory hold 32 GB of data" | 21 to 24, because of the copies during a `fork`, buffers and fragmentation |
| "`KEYS` took only 267 ms" | for the one who asked. 4,444 others waited as well |
| "More nodes make each request faster" | they make the loss of one smaller. A request takes the same 250 µs, and an `MGET` over more nodes gets slower |

<a id="rf-41"></a>
## `RF-41` Formulas & Glossary
<!-- Reference |  | The formulas of this page, and the words that Level 1 didn't have -->
| Formula | With Maré's values |
|---|---|
| slot = CRC16(key) mod 16,384 | 39,225 mod 16,384 = 6457 |
| loads/s = reads × (lost + (1 - lost) × miss rate) | 100,000 × (1/6 + 5/6 × 0.01) = 17,500 |
| primaries needed = reads × (1 - miss) / (limit - reads × miss) | 99,000 / 11,000 = 9 |
| memory per key = key block + value block + tables | 40 + 3,072 + 35 = 3,147 bytes |
| wait of one thread = load × S / (2 × (1 - load)) | 0.093 × 5.55 / 1.81 = 0.28 µs |
| time to a new primary = timeout + 0 to half a timeout + vote | 15 + 0 to 7.5 + 0.5 to 1 s, and some for the news |
| connections per node = processes × pool | 600 × 10 = 6,000, twice that during a rollout |

| Word | Meaning |
|---|---|
| **RESP** | the language of Redis: each word with its length |
| **Pipelining** | several questions on their way at once, answers in the same order |
| **`PFAIL`, `FAIL`** | one node suspects, and the majority agrees |
| **Slab** | a page of memory that's cut into chunks of one size |
| **jemalloc** | the allocator that gives Redis its memory in fixed sizes |
| **I/O threads** | helpers that read and write the network, while one thread runs the commands |
| **Gutter** | a small spare pool for the questions of dead nodes |
| **Eviction** | throwing a note out because the memory is full |

<a id="rf-42"></a>
## `RF-42` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Redis documentation, "Redis cluster specification", opened December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/reference/cluster-spec/) | `read` |
| <a id="r2"></a>2 | Redis 8.12.2, `src/cluster_legacy.c`: pings, `PFAIL`, `FAIL`, election [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/cluster_legacy.c) | `read` |
| <a id="r3"></a>3 | OpenAI, "March 20 ChatGPT outage: Here's what happened", 24 March 2023 [link](https://openai.com/index/march-20-chatgpt-outage/) | `read` |
| <a id="r4"></a>4 | Slack Engineering, "Slack's Incident on 2-22-22", 2022 [link](https://slack.engineering/slacks-incident-on-2-22-22/) | `read` |
| <a id="r5"></a>5 | GitHub, "January 28th Incident Report", 3 February 2016 [link](https://github.blog/2016-02-03-january-28th-incident-report/) | `read` |
| <a id="r6"></a>6 | Nishtala et al., "Scaling Memcache at Facebook", NSDI 2013 [link](https://www.usenix.org/system/files/conference/nsdi13/nsdi13-final170_update.pdf) | `read` |
| <a id="r7"></a>7 | Redis documentation, "Redis serialization protocol specification" [link](https://redis.io/docs/latest/develop/reference/protocol-spec/) | `read` |
| <a id="r8"></a>8 | Memcached 1.6.47, `doc/protocol.txt` [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/doc/protocol.txt) | `read` |
| <a id="r9"></a>9 | Redis 8.12.2, `src/object.h`: layout of a key with its value [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/object.h) | `read` |
| <a id="r10"></a>10 | Memcached 1.6.47, `memcached.c` and `memcached.h`: defaults and the item [link](https://raw.githubusercontent.com/memcached/memcached/1.6.47/memcached.c) | `read` |
| <a id="r11"></a>11 | Redis documentation, "Redis benchmark" [link](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/benchmarks/) | `read` |
| <a id="r12"></a>12 | Redis documentation, "KEYS" [link](https://redis.io/docs/latest/commands/keys/) | `read` |
| <a id="r13"></a>13 | Redis documentation, "Diagnosing latency issues": fork times, huge pages [link](https://redis.io/docs/latest/operate/oss_and_stack/management/optimization/latency/) | `read` |
| <a id="r14"></a>14 | Redis documentation, "Redis persistence" [link](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) | `read` |
| <a id="r15"></a>15 | Redis 8.12.2, `src/config.c`: all defaults [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/config.c) | `read` |
| <a id="r16"></a>16 | Touitou, Yagelnik, "Unlock 1 Million RPS", Valkey blog, 5 August 2024 [link](https://valkey.io/blog/unlock-one-million-rps/) | `read` |
| <a id="r17"></a>17 | redis-py, issue 2624, "Off by 1 - Canceling async Redis command leaves connection open", 17 March 2023 [link](https://github.com/redis/redis-py/issues/2624) | `read` |
| <a id="r18"></a>18 | redis-py 8.2.1, `redis/asyncio/connection.py` [link](https://raw.githubusercontent.com/redis/redis-py/v8.2.1/redis/asyncio/connection.py) | `read` |
| <a id="r19"></a>19 | Linux Foundation, "Linux Foundation Launches Open Source Valkey Community", 2024 [link](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) | `read` |
| <a id="r20"></a>20 | Redis, "Licenses" [link](https://redis.io/legal/licenses/) | `read` |
| <a id="r21"></a>21 | AWS, "In-memory acceleration with DynamoDB Accelerator (DAX)" [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.html) | `read` |
| <a id="r22"></a>22 | Vantage, r7g.xlarge, price in December 2026 [link](https://instances.vantage.sh/aws/ec2/r7g.xlarge) | `read` |
| <a id="r23"></a>23 | Vantage, cache.r7g.xlarge, price in December 2026 [link](https://instances.vantage.sh/aws/elasticache/cache.r7g.xlarge) | `read` |
| <a id="r24"></a>24 | Redis 8.12.2, `src/db.c`: `lookupKey` [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/db.c) | `read` |
| <a id="r25"></a>25 | Memcached documentation, "Warm Restart" [link](https://docs.memcached.org/features/restart/) | `read` |
| <a id="r26"></a>26 | Redis documentation, "Redis replication": a primary without persistence [link](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) | `read` |
| <a id="r27"></a>27 | Redis 8.12.2, `deps/Makefile`: how jemalloc is built [link](https://raw.githubusercontent.com/redis/redis/8.12.2/deps/Makefile) | `read` |
| <a id="r28"></a>28 | Redis documentation, "CLUSTER MIGRATION" [link](https://redis.io/docs/latest/commands/cluster-migration/) | `read` |
| <a id="r29"></a>29 | redis-py 8.2.1, `redis/commands/cluster.py`: `mget_nonatomic` [link](https://raw.githubusercontent.com/redis/redis-py/v8.2.1/redis/commands/cluster.py) | `read` |
| <a id="r30"></a>30 | Redis documentation, "ACL" [link](https://redis.io/docs/latest/operate/oss_and_stack/management/security/acl/) | `read` |
| <a id="r31"></a>31 | AWS, "DAX cluster components" [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.cluster.html) | `read` |
| <a id="r32"></a>32 | Redis 8.12.2, `src/cluster.c`: `CROSSSLOT` and the other answers of a cluster [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/cluster.c) | `read` |
| <a id="r33"></a>33 | Redis documentation, "WAIT" [link](https://redis.io/docs/latest/commands/wait/) | `read` |
| <a id="r34"></a>34 | Redis documentation, "SCAN" [link](https://redis.io/docs/latest/commands/scan/) | `read` |
| <a id="r35"></a>35 | Redis documentation, "UNLINK" [link](https://redis.io/docs/latest/commands/unlink/) | `read` |
| <a id="r36"></a>36 | Redis 8.12.2, `src/expire.c`: how ended keys are found [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/expire.c) | `read` |
| <a id="r37"></a>37 | Memcached documentation, "Flash Storage" [link](https://docs.memcached.org/features/flashstorage/) | `read` |
| <a id="r38"></a>38 | Envoy documentation, "Redis" [link](https://www.envoyproxy.io/docs/envoy/latest/intro/arch_overview/other_protocols/redis) | `read` |
| <a id="r39"></a>39 | Twitter, "twemproxy", README [link](https://github.com/twitter/twemproxy) | `read` |
| <a id="r40"></a>40 | Memcached documentation, "Built-in proxy" [link](https://docs.memcached.org/features/proxy/) | `read` |
| <a id="r41"></a>41 | Redis 8.12.2, `src/cluster_asm.c`: moving slots in one piece [link](https://raw.githubusercontent.com/redis/redis/8.12.2/src/cluster_asm.c) | `read` |
| <a id="r42"></a>42 | Valkey 9.2.2, `valkey.conf` [link](https://raw.githubusercontent.com/valkey-io/valkey/9.2.2/valkey.conf) | `read` |
