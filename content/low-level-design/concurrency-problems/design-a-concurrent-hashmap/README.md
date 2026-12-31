<!-- HP-05.149 | deep | L -->
# Design a Concurrent HashMap
`HP-05.149` [Low-Level Design](../../README.md) › LLD Practice Problems › Concurrency Problems · about 67 minutes

A **concurrent hash map** is a table of keys and values that many parts of a program read and change at the same moment, without waiting for each other more than they must. Nearly every Java service has several, and "design one" is a common question in interviews, because it asks for locks, memory and a table that grows, all at once. After this page you can build one that grows while everybody works, prove with a program that it answers correctly, and read the source code of Java's.

**Needs**: [Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md), [Mutex](../../synchronization-primitives/mutex/README.md), [Compare-and-Swap (CAS)](../../synchronization-primitives/compare-and-swap/README.md). **Leads to**: [Design a Thread-Safe Cache with TTL](../design-a-thread-safe-cache-with-ttl/README.md), [Lock-Free Data Structures](../../synchronization-primitives/lock-free-data-structures/README.md), [Lock Contention](../../concurrency-challenges/lock-contention/README.md)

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
    <h8>A morning in the rain</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Door, Eight Hooks</a></td><td>Why sixteen jackets can take sixteen minutes, or two</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Moving to a Longer Row</a></td><td>How a wall can be exchanged while children hang up jackets</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Hooks to a Table in Memory</a></td><td>The words of this page, and where the picture ends</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Locks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Locks</h3>
    <h8>How much one thread keeps for itself</h8></td>
    <td nowrap><code>LO-04</code></td><td><a href="#lo-04">One Lock for All</a></td><td>The correct baseline, and what it costs</td></tr>
    <tr><td nowrap><code>LO-05</code></td><td><a href="#lo-05">Lock Striping</a></td><td>Sixteen locks instead of one, and how often two calls still meet</td></tr>
    <tr><td nowrap><code>LO-06</code></td><td><a href="#lo-06">One Lock per Bin</a></td><td>How two million locks can cost no memory</td></tr>
    <tr><td nowrap><code>LO-07</code></td><td><a href="#lo-07">Reading Without a Lock</a></td><td>Why somebody who only looks doesn't have to wait</td></tr>
    <!-- Growing and Counting -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Growing and Counting</h3>
    <h8>The arrow on the hook</h8></td>
    <td nowrap><code>GR-08</code></td><td><a href="#gr-08">Growing While Everybody Works</a></td><td>What readers and writers do when half of the table has moved</td></tr>
    <tr><td nowrap><code>GR-09</code></td><td><a href="#gr-09">A Size That's Only an Estimate</a></td><td>Why nobody knows exactly how many entries there are</td></tr>
    <!-- Using It -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>Safe calls and unsafe pairs of calls</h8></td>
    <td nowrap><code>CA-10</code></td><td><a href="#ca-10">Calls That Belong Together</a></td><td>Why a safe map doesn't make your program safe</td></tr>
    <tr><td nowrap><code>CA-11</code></td><td><a href="#ca-11">Walking Through a Living Map</a></td><td>What a loop over all entries sees while others write</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choosing</h3></td>
    <td nowrap><code>CH-12</code></td><td><a href="#ch-12">Which Map to Take</a></td><td>Five designs, and what each one is good at</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Inside Java's Map -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside Java's Map</h3>
    <h8>The source code of version 26</h8></td>
    <td nowrap><code>IN-13</code></td><td><a href="#in-13">Hash and Node</a></td><td>Why the highest bit of a hash is always 0</td></tr>
    <tr><td nowrap><code>IN-14</code></td><td><a href="#in-14">Four Ways Through putVal</a></td><td>The heart of the map in twenty lines of Java</td></tr>
    <tr><td nowrap><code>IN-15</code></td><td><a href="#in-15">Why Every Read Is Right</a></td><td>A proof in four cases that a reader without a lock hears the truth</td></tr>
    <!-- The Move -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Move</h3>
    <h8>Hook 3 becomes hooks 3 and 11</h8></td>
    <td nowrap><code>MV-16</code></td><td><a href="#mv-16">One More Bit Decides</a></td><td>Why two threads can move two bins without ever meeting</td></tr>
    <tr><td nowrap><code>MV-17</code></td><td><a href="#mv-17">The Move in Slow Motion</a></td><td>Who does what while the row is exchanged, step by step</td></tr>
    <tr><td nowrap><code>MV-18</code></td><td><a href="#mv-18">A Real Move, Stopped Halfway</a></td><td>What lies in the memory of Java's own map, byte by byte</td></tr>
    <tr><td nowrap><code>MV-19</code></td><td><a href="#mv-19">Every Order of Steps</a></td><td>A program that tries them all, and what four small mistakes do</td></tr>
    <!-- What It Costs -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>What It Costs</h3>
    <h8>Measured on one laptop</h8></td>
    <td nowrap><code>CO-20</code></td><td><a href="#co-20">Calls per Second With 1 to 10 Threads</a></td><td>How far each design gets, and where more threads stop helping</td></tr>
    <tr><td nowrap><code>CO-21</code></td><td><a href="#co-21">Who Pays for the Move</a></td><td>The longest single call while a map grows from 1 to 4 million entries</td></tr>
    <tr><td nowrap><code>CO-22</code></td><td><a href="#co-22">One Hot Key and Crowded Bins</a></td><td>Two cases that no number of locks can help</td></tr>
    <tr><td nowrap><code>CO-23</code></td><td><a href="#co-23">A Function Under a Lock</a></td><td>What computeIfAbsent holds while your code runs</td></tr>
    <!-- Other Designs -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Other Designs</h3></td>
    <td nowrap><code>OT-24</code></td><td><a href="#ot-24">Other Designs</a></td><td>How maps do it that have no garbage collector, or no locks at all</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3></td>
    <td nowrap><code>RC-25</code></td><td><a href="#rc-25">Fibonacci That Never Ends, 2015</a></td><td>A function in computeIfAbsent that uses the same map</td></tr>
    <tr><td nowrap><code>RC-26</code></td><td><a href="#rc-26">A Check That Was Never True, 2018</a></td><td>How a wrong line in the resize code lived for years</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">Go Exchanges Its Map, 2025</a></td><td>From two maps to a tree, without a change for the callers</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Java, and Python for the test</h8></td>
    <td nowrap><code>BY-28</code></td><td><a href="#by-28">One Lock, Then Sixteen</a></td><td>A complete map in ninety lines, with as many locks as you like</td></tr>
    <tr><td nowrap><code>BY-29</code></td><td><a href="#by-29">A Lock per Bin, Readers Without One</a></td><td>Compare-and-swap for the empty bin, the second look for the full one</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">Growing With Signs</a></td><td>The whole move in three functions</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">A Test That Looks for an Order</a></td><td>A thousand runs, and the question whether the answers fit together</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Exercises</a></td><td>Four tasks from a sum to a better computeIfAbsent, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-33</code></td><td><a href="#rf-33">The Interview</a></td><td>What's asked in which order, and what a strong answer contains</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas and Glossary</a></td><td>Four formulas with numbers, and the words of Level 3</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A cloakroom in a kindergarten, on two mornings. No computer needed.

<a id="id-01"></a>
## `ID-01` One Door, Eight Hooks
<!-- The Idea | A morning in the rain | Why sixteen jackets can take sixteen minutes, or two -->
A kindergarten has a cloakroom with 8 hooks, numbered 0 to 7. Sixteen children come every morning, and each has a number from 0 to 15. The rule for finding the hook is simple: count off eights and take what's left. Number 3 hangs on hook 3, and so does number 11, because 11 is 8 and 3 more. Nobody ever searches the wall.

![The cloakroom of a kindergarten: wooden rows of hooks along two walls, bags and jackets on some of them, benches below](./figures/cloakroom.jpg)

*Figure 1: The cloakroom of a kindergarten in Lutkówka, Poland. Look at the hooks: many hands can be at this wall at once, as long as they aren't at the same hook. Photo: Botev, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Szatnia_w_przedszkolu_przy_SP_w_Lutk%C3%B3wce_%281%29.jpg). Cropped and scaled down.*

At first the kindergarten has a careful rule: **only one child at a time may go in**. Hanging up a jacket takes a minute. Nothing ever gets mixed up. But at a quarter to nine all sixteen stand at the door, and the last one has waited 15 minutes in the rain.

The teachers, Mbali and Jacinta, look at what really goes wrong when two children go in together. Two children at hook 3 pull at the same loop, and one jacket ends up on the floor. A child at hook 3 and one at hook 4 don't even touch. So they change the rule: **only one child at a time per hook**. Now eight children hang up jackets side by side, two minutes later all sixteen are done, and nobody has waited longer than one minute.

And whoever only wants to look, "is my jacket still there?", doesn't have to wait at all. Looking disturbs nobody.

![Two pictures. Left: one child in the cloakroom, others wait outside in the rain. Right: eight children at eight hooks at the same time](./figures/two-rules.svg)
*Figure 2: Same wall, same children, same jackets. What changed is how much of the wall one child keeps for itself.*

<a id="id-02"></a>
## `ID-02` Moving to a Longer Row
<!-- The Idea |  | How a wall can be exchanged while children hang up jackets -->
In February new children are coming, numbers 16 and up. Three jackets on one hook is too many, so the kindergarten buys a second row with **16 hooks**. With 16 hooks you count off sixteens. Number 3 stays on hook 3. Number 11 now hangs on hook 11, and number 19, a new child, on hook 3.

The simple way: lock the cloakroom, carry everything over, open it again. Eight hooks at a minute each is eight minutes with a closed door, in the middle of the morning.

Mbali and Jacinta leave the door open. Mbali starts at the right end with hooks 7 and 6, Jacinta takes 5 and 4, then Mbali goes on with 3 and 2. They have three rules:

1. **One hook at a time.** Whoever moves hook 3 keeps only hook 3 for that minute. Its jackets can go to only two places: hook 3 of the new row, or hook 11, which is 8 further.
2. **Leave an arrow.** When a hook is empty, a sign goes on it: "moved, see the new row". An empty old hook without a sign would be a lie, because a child would think that its jacket was gone.
3. **Whoever wants to hang something up and finds an arrow helps first.** They take the next two hooks that nobody has taken yet, and hang up their own jacket afterwards.

![A comic in four pictures. Mbali carries the jackets of hook 3 over, Zofia still finds hers, an arrow hangs on hook 3, and Nilo, who only wanted to hang up a jacket, moves hooks 1 and 0](./figures/moving-day.svg)
*Figure 3: The longer row takes over hook by hook. A child finds either a jacket or an arrow, and both are good answers.*

Zofia is number 11. After two and a half minutes she wants her gloves. Hook 3 has no arrow yet, and Mbali is just taking the jackets off: there's hers. Two minutes later she wants them again, finds the arrow, and walks to hook 11 of the new row.

Nilo is new, number 19, and only came to hang up his jacket. Hook 3 shows him an arrow. Only hooks 1 and 0 are left, so he moves them. He is the last one to finish. He looks along the old row, sees eight arrows, and it can go. Then he hangs up his jacket. A small child who only wanted to get rid of a jacket has moved a quarter of the old row, and nobody ever closed the door.

<a id="id-03"></a>
## `ID-03` From Hooks to a Table in Memory
<!-- The Idea |  | The words of this page, and where the picture ends -->
A computer has exactly this cloakroom. Take the program behind a chat app. It keeps a table in its memory: for each person who's online, the connection to their phone. When a message for Zofia comes in, the program looks her up. It does that for thousands of people at once, with many workers, and at the same time people come and go.

![The same thing in a computer: four workers at a row of eight places, one holds place 3 locked, one waits for it, one only reads place 3, one writes at place 6](./figures/computer.svg)
*Figure 4: The wall is a row of places in memory, a child is a worker inside the program. Only the two who want to change the same place have to wait for each other.*

| In the kindergarten | In the computer | In plain words |
|---|---|---|
| The number of a child | **Key** | What you know and search with |
| The jacket | **Value** | What you want to find |
| The hooks | **Table** | A row of numbered places in memory |
| One hook with its jackets | **Bin** | One place in the table. It can hold several keys, one behind the other |
| A child who hangs up or looks | **Thread** | One of several workers inside a program. All of them see the same memory |
| "Only one at a time" | **Lock** | A rule for one spot: while one thread is there, others wait |
| The second, longer row | **Resize** | A new table, twice as long, into which everything moves |
| Mbali, Jacinta and Nilo, moving hooks | Threads that share the move | Any thread that writes can take part |
| The arrow | **Forwarding sign** | A mark in the old place that says where to go on |

- **Where the picture stops being true.** A jacket is in one place, and for a moment it's in Mbali's hands. Zofia can see that. A thread can't look at another one's hands, so the computer first makes copies, and the old list stays readable until the sign hangs. In a computer nobody is hired to move things: the thread that happens to put in one entry too many begins. And real maps don't wait until two keys hang in every bin.
- **Where you've met it.** Each time a website remembers that you're logged in, a chat delivers a message or a game shows who's online, a table like this may have been asked, together with thousands of other questions.

**In one breath**: Nobody needs the whole cloakroom, only one hook, so many can work at once, and whoever only looks never waits. When a longer row is needed, everything moves hook by hook, and on each empty hook an arrow says where to go. Whoever wants to hang something up and meets an arrow helps with the move first.

How does a program lock one hook, how can it be right to read without a lock, and what do you have to know when you use such a map?

# Level 2: How it works
The kindergarten becomes a service with a million keys and ten threads. The rules stay the same. **Read** means looking a key up (`get`), **write** means putting in, changing or removing one (`put`, `remove`). Two things happen **atomically** if no other thread can see or do anything in between.

A **hash** is a number that's computed from a key, always the same one for the same key. For a whole number it's simply that number, for a name it's mixed from the letters. What's left when you count off by the length of the table is the bin: 19 = 2 × 8 + 3, so it's bin 3. Programmers write "19 mod 8 = 3". Each entry in a bin also remembers where the next one lies. That note is called a **pointer**.

<!-- the parts and the way of one request -->
1. A thread calls `put(19, jacket)`. The hash of 19 is 19, the table has 8 bins, 19 mod 8 = 3.
2. It looks into bin 3. Empty? It writes the entry there in one atomic step.
3. Something is there? It locks this bin, walks along the list, changes the value or adds an entry at the end, and lets go.
4. There's a sign? It helps with the move, and starts again at step 2 in the new table.
5. If it added a new entry, it adds 1 to the count. Too many for this table? It starts a move. A changed value counts nothing.

```mermaid
flowchart TB
    P["put(key, value)"] --> H["hash chooses<br/>the bin"]
    H --> Q{"What's in it?"}
    Q -->|nothing| C["write the entry in<br/>one atomic step. Somebody<br/>was faster? Look again"]
    Q -->|entries| L["lock this bin,<br/>change or add"]
    Q -->|a sign| M["help to move"]
    M --> N["the new table"]
    N --> Q
    C --> A["count + 1,<br/>grow if too full"]
    L -->|added| A
    L -->|changed| D["done"]
```
*Figure 5: One `put`, all its ways. Only the way with the lock waits for anybody, and only for threads at the same bin.*

## Reference map
| Parameter | Value | Origin |
|---|---|---|
| Small map | 8 bins, keys 3 and 11 in bin 3, key 19 arrives | set |
| Large map | 1,000,000 keys, numbers of 8 bytes, each with a value of 8 bytes | set |
| Bins of the large map | 2,097,152 = 2^21. Java's map starts a move at 0.75 entries per bin: 1,048,576 bins would be enough for 786,432 | calc |
| Calls | 90 % reads, 10 % writes, 10 threads | set |
| Memory of the large map | 88 million bytes: 32 for each entry's own object (its **node**), 24 for the key, 24 for the value, 4 for each bin | calc |
| Machine | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. 8 fast and 2 slower cores. Java 26 | the computer used |

**set** is a value chosen for this page, **calc** is computed here by [`bits.py`](./bits.py).

<a id="lo-04"></a>
## `LO-04` One Lock for All
<!-- Locks | How much one thread keeps for itself | The correct baseline, and what it costs -->
The first rule of the kindergarten, one child at a time, is one lock around the whole map. It's correct, it takes one line, and for many programs it's enough:

```java
Map<Integer, String> map = Collections.synchronizedMap(new HashMap<>());
```

A map without any lock isn't an option when several threads write. Java's ordinary `HashMap` then loses entries, and in old versions two threads could even build a circle and walk around in it forever: [`RC-32`](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md#rc-32) of Hash Maps & Sets tells that case.

What one lock costs isn't the locking itself but the line at the door. On our machine one thread makes 9.4 million calls a second with it. Ten threads together make 7.9 million (both the best of 11 rounds). So nine more threads add nothing: only one of them can be inside, and the lock has to travel between the **cores**, the parts of a processor that each run one thread at a time. If a program spends 1 % of its time in the map, that's no problem. If ten threads do little else, it's the end of the road. Why a lock slows down in a crowd is the subject of [Mutex](../../synchronization-primitives/mutex/README.md).

<a id="lo-05"></a>
## `LO-05` Lock Striping
<!-- Locks |  | Sixteen locks instead of one, and how often two calls still meet -->
Between one lock and a lock for each hook lies a compromise: **lock striping**. The table is split among, say, 16 locks. Lock 3 guards the bins 3, 19, 35 and so on, always 16 further.

![Three rows of eight bins. In the first one lock covers all, in the second two locks each cover every second bin, in the third each bin has its own lock](./figures/stripes.svg)
*Figure 6: The table is the same each time. The colors show which bins share a lock.*

How much do 16 locks help ten threads? Less than it sounds, because the hash throws dice. The first call finds all 16 locks free, the second one 15 of 16, the third one 14 of 16, and the tenth 7 of 16. Multiplied, that's the chance that all ten get a lock of their own, under 3 %:

```text
$ python3 bits.py locks
Chance that ten calls at the same moment need ten different locks
          1 locks: 0.000 % all different, on average 1.00 locks in use
         16 locks: 2.643 % all different, on average 7.61 locks in use
         64 locks: 47.676 % all different, on average 9.33 locks in use
  2,097,152 locks: 99.998 % all different, on average 10.00 locks in use
```

With 16 locks some of the ten nearly always meet, and on average about 7.6 locks are in use. With a lock for each bin the ten hardly ever do.

- **The size of the lock table is fixed**, even if the map grows. Java's map had this design up to version 7: normally 16 **segments**, each a small hash map with a lock of its own and its own growth.
- **Calls that need everything**, such as an exact `size()` or "clear all", have to take all 16 locks, always in the same order, or two threads block each other forever.
- **When to take it**: in a language without a good concurrent map. A fast ordinary map with a lock, 64 or 256 times, is 40 lines of code and hard to get wrong.

Sources: [[1]](#r1)[[2]](#r2)

<a id="lo-06"></a>
## `LO-06` One Lock per Bin
<!-- Locks |  | How two million locks can cost no memory -->
The second rule of the kindergarten was one child per hook. For the large map that would be 2,097,152 locks. Java's map gets them for free with a trick: **the first entry in a bin is the bin's lock**. In Java any object can serve as a lock, and the first entry is an object that's there anyway.

Two questions remain, and the answers are half of the design:

- **What if the bin is empty?** Then there's nothing to lock. The thread writes its entry with a **compare-and-swap** (CAS): "put this in if the place is still empty". The processor does it in one step. If two threads try, one wins, and the other one looks again. [Compare-and-Swap](../../synchronization-primitives/compare-and-swap/README.md#us-05) shows the loop.
- **What if the first entry isn't the first any more?** While a thread waited for the lock, somebody may have removed this entry or moved the bin. The thread then holds the key to a hook that's no longer in use. So after locking it looks **once more**: is this still the first entry? If not, it lets go and starts again.

The second look is one line, and forgetting it is the classic mistake. In [`MV-19`](#mv-19) a program tries every order of steps without it: 120 of 145 orders lose an entry.

How often is the bin empty? If keys fall into the bins like dice, a share of e^(−a) of the bins stays empty with `a` entries per bin on average (e = 2.718). Just after a move, at 0.375, a new key finds an empty bin in 69 % of all cases, just before the next one, at 0.75, in 47 %. About every second new key takes no lock at all.

Sources: [[3]](#r3)

<a id="lo-07"></a>
## `LO-07` Reading Without a Lock
<!-- Locks |  | Why somebody who only looks doesn't have to wait -->
Zofia may look at hook 3 while somebody works there. In a program that's allowed only if a reader sees a sensible picture at **every** moment of a write. The map arranges its writes so that this is true:

- **A new entry is finished before it's hung up.** Key, value and hash are filled in first. Then one single write makes the entry visible. A reader sees it whole or not at all.
- **A value is exchanged in one write.** The reader gets the old value or the new one, never half of each.
- **A removed entry keeps its pointer to the next one.** A reader who stands on it at that moment still finds the way to the end of the list.
- **The writes are visible to others in this order.** Without a hint, a processor may show another core the pointer to a new entry **before** the key and value inside it. In Java the hint is the word `volatile` in front of a variable. It says: whoever sees this write also sees everything that was written before it. [Memory Models & Happens-Before](../../concurrency-basics/memory-models-happens-before/README.md) is about that rule.

What does a reader know then? What was true at some moment **during** the call. If a write is finished before the read starts, the read sees it. If both run at the same time, either answer is fine. Java's manual says that reads "do not entail locking" and that they reflect the most recently completed updates.

Reading without a lock also has a price: the old entries have to stay in memory as long as somebody may stand on them. Java's **garbage collector** takes care of that: a part of Java that frees memory only when nobody holds a pointer to it any more. In C or C++ it's a problem of its own: [`OT-24`](#ot-24).

Sources: [[4]](#r4)

<a id="gr-08"></a>
## `GR-08` Growing While Everybody Works
<!-- Growing and Counting | The arrow on the hook | What readers and writers do when half of the table has moved -->
When the table gets too full, the map makes one that's twice as long and moves bin by bin, as Mbali and Jacinta do. During the move both tables are valid, and the old one says for each bin which of them counts:

| In the old bin | A reader | A writer |
|---|---|---|
| Nothing | the key isn't there | puts its entry into the **old** bin |
| Entries | searches the list | locks the bin and changes the **old** list, which moves later |
| A sign | goes to the new table | helps to move, then goes to the new table |

- **Every operation starts at the old table** until the last bin has moved. Whoever goes to the new one directly, without a sign, misses entries.
- **Whoever moves a bin locks it**, so no write gets lost between reading the old list and hanging the sign. Two million bins aren't blocked, just one.
- **Writers who meet a sign help.** The more threads write, the more hands the move has. Threads take whole **ranges** of bins, so that they don't meet at every single one.
- **The last one to finish switches the tables.** From then on everybody starts at the new one.
- **The table never shrinks.** After 10 million entries it has 16,777,216 bins, 67 million bytes, even if nearly all entries are removed again. To get that memory back, build a new map, copy the entries, and let the program use the new one from then on.

Growing isn't free, only spread out. The thread that starts a move in Java's map carries on until no range is left. Its one `put` takes 72.01 ms in the calmest of 7 rounds, while the longest `get` takes 0.03 ms: [`CO-21`](#co-21).

If you know how many entries will come, say so, and no move happens at all:

```java
var map = new ConcurrentHashMap<Integer, String>(1_000_000);   // room for a million without growing
```

Sources: [[3]](#r3)[[4]](#r4)

<a id="gr-09"></a>
## `GR-09` A Size That's Only an Estimate
<!-- Growing and Counting |  | Why nobody knows exactly how many entries there are -->
How many jackets hang there? With sixteen children running around, the honest answer is "about fourteen". By the time you've counted the last hook, the first has changed.

A single counter would even spoil the map. Every thread would write to the same place in memory for each new entry, and all the locks per bin would be for nothing. So the count is split into several numbers, called **cells**, as if there were a tally list at each end of the cloakroom. Different threads mostly add to different cells and don't get in each other's way, and `size()` adds the cells up. [`US-08`](../../synchronization-primitives/compare-and-swap/README.md#us-08) of Compare-and-Swap measures such a counter.

- **`size()` is right when nobody writes.** Otherwise it's a number that may never have been true at any single moment. Java's manual allows it for monitoring, "but not for program control".
- **So `if (map.size() < 100) map.put(...)` isn't a limit.** Ten threads can all see 99. A limit needs a counter that's checked and changed in one step, such as a [semaphore](../../synchronization-primitives/semaphores/README.md), a box with a fixed number of permits.
- **`isEmpty()` has the same problem**: the answer can be out of date before you use it.

Sources: [[4]](#r4)

<a id="ca-10"></a>
## `CA-10` Calls That Belong Together
<!-- Using It | Safe calls and unsafe pairs of calls | Why a safe map doesn't make your program safe -->
Each call of a concurrent map is safe. Two calls in a row aren't, because somebody can come in between. This is the most common mistake with these maps, and no error message ever shows it:

```java
if (!map.containsKey(id)) {          // look
    map.put(id, new Cart());         // then write
}
```

```mermaid
sequenceDiagram
    participant A as Ana's click
    participant M as map
    participant B as Ana's second click
    A->>M: containsKey(7)?
    M-->>A: no
    B->>M: containsKey(7)?
    M-->>B: no
    A->>M: put(7, cart with a book)
    B->>M: put(7, empty cart)
    Note over M: the book is gone,<br/>every single call was right
```
*Figure 7: Both looked before either wrote. The map did exactly what it was told.*

It can run for months and then lose one cart in a thousand on the busiest evening. The cure is one call that does both, while the bin is locked:

| You want to | Call | Good to know |
|---|---|---|
| put in only if nothing is there | `putIfAbsent(k, v)` | returns what was there, or `null` if yours went in. The value `v` is built even if nobody needs it |
| build a value only if it's missing | `computeIfAbsent(k, f)` | `f` runs at most once per call and at most one thread runs it for this key. Others who write to the bin wait meanwhile |
| add to what's there | `merge(k, 1, Integer::sum)` | the usual way to count things per key |
| change if it's still the same | `replace(k, old, new)` | a compare-and-swap for one entry. Repeat it if it says `false` |
| remove if it's still the same | `remove(k, old)` | for "delete this connection, but not its successor" |

- **`f` has to be short**, because a lock is held while it runs, and **it mustn't touch the same map**. [`RC-25`](#rc-25) shows what happened to those who tried.
- **The value itself isn't protected.** `map.get(id).add(book)` changes the cart outside of any lock. The cart needs its own protection, or it's an [immutable object](../../building-blocks/immutable-objects/README.md), one that never changes and is exchanged as a whole.
- **`null` is forbidden** as a key and as a value. `get` returns `null` for "not there". If `null` could also be stored, you'd have to ask `containsKey` as well, and that would be two calls again.
- **Two keys at once** (move money from A to B) no call can do. That needs a lock of your own around both, or a different design.

The gap between looking and writing exists everywhere. [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md#rs-04) shows its four shapes.

Sources: [[4]](#r4)

<a id="ca-11"></a>
## `CA-11` Walking Through a Living Map
<!-- Using It |  | What a loop over all entries sees while others write -->
A teacher walks along the hooks and writes down who's there. Children come and go behind her and in front of her. Her list is useful, but it isn't a photo of one moment.

A loop over a concurrent map works like that. It's called **weakly consistent**:

- It never fails with an error because somebody changed the map. Java's `HashMap` usually stops with a `ConcurrentModificationException` when it notices that somebody added or removed something.
- An entry that's there during the whole walk is shown exactly once, even if the table grows meanwhile.
- What was put in or removed **during** the walk may or may not appear.

If the sum over all entries has to be right (all accounts, all seats), a walk over a living map isn't enough. Then keep the whole map as one immutable object behind a single reference, and exchange it with each change. A reader takes the reference and has a photo: [`SH-08`](../../building-blocks/immutable-objects/README.md#sh-08). [Iterator](../../behavioral-patterns/iterator/README.md) compares the ways to walk.

Sources: [[4]](#r4)

<a id="ch-12"></a>
## `CH-12` Which Map to Take
<!-- Choosing |  | Five designs, and what each one is good at -->
Don't build one for production if your language has one. The choice depends on who writes, and how often:

| Design | Take it when | It loses when | For example |
|---|---|---|---|
| An ordinary map in one thread | the program can give each thread its own data | others need it too | one map per worker |
| One lock | few calls, or several calls have to belong together | many threads do little else | `Collections.synchronizedMap` |
| Several maps, each with a lock | your language has a fast ordinary map and no concurrent one | one key gets most of the calls | 64 small maps (**shards**) in a C++ or Go program |
| A lock per bin, reads without one | many threads read and write, the usual case in Java | one key gets most of the **writes**, or you need a photo of everything | `ConcurrentHashMap` |
| A whole new copy per change | it's read all the time and changed a few times an hour | it's large or changes often | settings, lists of allowed users |

**Go** has `sync.Map` in its library, and its documentation says that "most code should use a plain Go map instead", with a lock. It names two cases for `sync.Map`: keys that are written once and read many times, and threads that work on different keys. [`RC-27`](#rc-27) looks inside.

A map inside one program ends at the edge of that program. If ten servers share the data, that's a cache or a database, and the questions start again: [Linearizability](../../../distributed-systems/consistency-models/linearizability/README.md).

You know now what the map promises. But how can the first entry be the lock, what exactly lies in memory when half of the table has moved, and how would you prove that no order of steps loses a jacket?

Sources: [[5]](#r5)

# Level 3: Under the hood
The same map as its builders see it: the source code of Java 26, a move stopped halfway, every order of steps, and measurements.

## Inside Java's map
| Name in the source | Value | What it's for |
|---|---|---|
| `table`, `nextTable` | arrays of `Node` | the row in use, and the new one while a move is running |
| `Node` | `final int hash; final K key; volatile V val; volatile Node next;` | one entry, 32 bytes with the usual settings |
| `MOVED`, `TREEBIN`, `RESERVED` | −1, −2, −3 | hash values of special nodes. A real hash is never negative |
| `sizeCtl` | an `int` | the limit for the next move, or a negative number: who's moving |
| `transferIndex` | an `int` | the bins below it haven't been taken by any mover |
| `MIN_TRANSFER_STRIDE` | 16 | the smallest range that a thread takes |
| `TREEIFY_THRESHOLD`, `MIN_TREEIFY_CAPACITY` | 8 and 64 | an entry that's added to a list of 8 or more turns it into a tree. With fewer than 64 bins the table grows instead |

All of it is in one file, [`ConcurrentHashMap.java`](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/ConcurrentHashMap.java), 6,413 lines in Java 26. Its long comment at the top is one of the best texts there are on this subject.

<a id="in-13"></a>
## `IN-13` Hash and Node
<!-- Inside Java's Map | The source code of version 26 | Why the highest bit of a hash is always 0 -->
Before a jacket goes on a hook, its number is worked over. Java does that in one line:

```java
static final int spread(int h) { return (h ^ (h >>> 16)) & HASH_BITS; }    // HASH_BITS = 0x7fffffff
```

- **`h ^ (h >>> 16)`** mixes the upper 16 bits into the lower ones. A table with 2^21 bins looks only at the lowest 21 bits, and keys that differ only further up would all land in one bin.
- **`& 0x7fffffff`** sets the highest bit to 0, so the hash is never negative. That makes negative numbers free for signs: one comparison, `hash == -1`, tells an entry from a forwarding sign. No extra field is needed.

A node takes 12 bytes for Java's object header, 4 for the hash and 3 × 4 for the pointers to key, value and next node: 28, rounded up to 32. Key and value are objects of 24 bytes each if they're numbers of 8 bytes. For the large map that's 1,000,000 × 80 + 2,097,152 × 4 = 88 million bytes, 5.5 times the 16 bytes per entry that the program really wanted to store.

Sources: [[3]](#r3)

<a id="in-14"></a>
## `IN-14` Four Ways Through putVal
<!-- Inside Java's Map |  | The heart of the map in twenty lines of Java -->
The numbered list at the start of Level 2 is nearly word for word a loop in the source. Here is its skeleton, from `putVal`, with the search in the list left out:

```java
for (Node<K,V>[] tab = table;;) {
    Node<K,V> f; int n, i, fh; K fk; V fv;
    if (tab == null || (n = tab.length) == 0)
        tab = initTable();                                       // 1: no table yet
    else if ((f = tabAt(tab, i = (n - 1) & hash)) == null) {
        if (casTabAt(tab, i, null, new Node<K,V>(hash, key, value)))
            break;                   // no lock when adding to empty bin   2
    }
    else if ((fh = f.hash) == MOVED)
        tab = helpTransfer(tab, f);                              // 3: a sign
    // ... putIfAbsent looks at the first node without a lock ...
    else {
        synchronized (f) {                                       // 4: lock the first node
            if (tabAt(tab, i) == f) {                            //    the second look
                // ... walk along the list or the tree, change or append ...
            }
        }
        // ... if the second look failed, the loop starts again
    }
}
addCount(1L, binCount);              // only for a new entry: a changed value returned before
```

- **`(n - 1) & hash`** is "hash mod n" for a table whose length is a power of two.
- **`tabAt` and `casTabAt`** read and write a place of the array as if it were `volatile`. Java has no way to declare the places of an array `volatile`, so the map uses an internal class, `Unsafe`. Our own map uses `AtomicReferenceArray`, which does the same.
- **New nodes go to the end of the list.** That's not a detail: "once a node is first in a bin, it remains first until deleted or the bin becomes invalidated", says the comment. If new ones went to the front, the lock would change with each insertion.
- **`remove` works the same way**: lock, second look, and then one write, `pred.next = e.next`, that takes the entry out of the list. Its own `val` and `next` stay as they were, for readers who are standing on it.
- **The table is created by the first `put`**, not by the constructor. A million empty maps cost little.

Sources: [[3]](#r3)

<a id="in-15"></a>
## `IN-15` Why Every Read Is Right
<!-- Inside Java's Map |  | A proof in four cases that a reader without a lock hears the truth -->
Zofia looks without asking anybody. For each thing that she can meet, there's a moment during her call at which her answer was true. That moment is called the **linearization point**.

| The reader meets | Moment at which the answer was true |
|---|---|
| an empty bin | when it read the bin |
| its key | when it read `val`. If the entry was removed meanwhile: just before that |
| the end of the list, no key | when it read the last `next`, which was `null`. A new key would have been put there. If that last entry was removed meanwhile: just before that |
| a sign | none yet. It goes on in the new table, where one of the three rows above applies |

The case with `remove` is harmless, because it happened during the reader's call: a call that starts after the removal never gets to that entry. The hard case is a reader on a list that has been replaced while it was walking. Say Zofia stands on the old list of bin 3, and Mbali hangs the sign. Then somebody changes the value of 11 in the **new** table. Zofia still reads the old value. Is that wrong?

No. Her call began before the sign was there, and the change came after the sign. So her read and the change ran at the same time, and "first the read, then the change" is an order that fits. What must never happen is that she asks **again** and gets a different old answer. It can't, because her next call starts at the table, finds the sign and goes to the new list.

This argument needs two things: the sign comes after both new lists are in place, and no memory is reused while a reader is on it. Our own map copies every node, so its old lists never change after the sign. Java's map takes over the end of the old list, as the next topic shows. (A bin that's a tree has one more rule: while a writer turns its branches, readers walk along its nodes as a list.) A reader on the old list may then already see a **newer** value or a newly added key there. That's right too, because those writes also happen during her call.

Sources: [[3]](#r3)

<a id="mv-16"></a>
## `MV-16` One More Bit Decides
<!-- The Move | Hook 3 becomes hooks 3 and 11 | Why two threads can move two bins without ever meeting -->
The jackets of hook 3 can only go to hook 3 or hook 11. That's what makes the move so easy to share: **no other old bin ever writes to these two new ones**.

```text
$ python3 bits.py bit
One more bit of the number decides, 8 hooks become 16
   3 = 00011  hook 3, bit 8 is 0, new hook  3
  11 = 01011  hook 3, bit 8 is 1, new hook 11
  19 = 10011  hook 3, bit 8 is 0, new hook  3
```

With 8 bins the lowest three bits of the hash choose the bin, with 16 bins the lowest four. So one more bit is looked at. If it's 0, the entry stays at its number, if it's 1, it goes 8 further. In the code that's `hash & n`, where `n` is the old length.

Java saves some work here. The nodes at the end of the list that all go to the same side are taken over as they are, without a copy. The source says that on average only "about one-sixth" of the nodes have to be copied. Our simulation with 786,432 random entries in 1,048,576 bins gives 16.6 %.

![Bin 3 before, during and after the move. Before: 3, 11, 19. During: the old list still stands and the bins to its right have signs. After: 3 and 19 in bin 3, 11 in bin 11, node 19 is the same object as before](./figures/bin-split.svg)
*Figure 8: One list becomes two. Node 19 is taken over, 3 and 11 are new copies, because their `next` changes. Printed by Look.java.*

Sources: [[3]](#r3)

<a id="mv-17"></a>
## `MV-17` The Move in Slow Motion
<!-- The Move |  | Who does what while the row is exchanged, step by step -->
This is the morning from Level 1 again, now with threads. A minute in the cloakroom is 50 ns here (set). Ranges of two bins keep the picture small. In Java a range has at least 16, so a move of 8 or 16 bins is always the work of one thread. From 32 bins on others can help.

![Slow motion: eight old bins get their signs from right to left. Mbali takes 7 and 6, then 3 and 2, Jacinta 5 and 4, Nilo meets the sign at 3 and takes 1 and 0, then the tables are switched](./figures/move.svg)
*Figure 9: The signs grow from right to left, and at no moment does anybody wait for the whole table. Times computed by timeline.py.*

```text
$ python3 timeline.py
0:00     0 ns  Mbali    takes hooks 7 and 6
1:00    50 ns  Mbali    hook 7 done, arrow hangs
1:30    75 ns  Jacinta  takes hooks 5 and 4
2:00   100 ns  Mbali    hook 6 done, arrow hangs
2:00   100 ns  Mbali    takes hooks 3 and 2
2:30   125 ns  Jacinta  hook 5 done, arrow hangs
2:30   125 ns  Zofia    looks at hook 3, finds 11: no arrow there yet
3:00   150 ns  Mbali    hook 3 done, arrow hangs
3:15   162 ns  Nilo     wants to hang 19 on hook 3 and finds the arrow
3:15   162 ns  Nilo     takes hooks 1 and 0
3:30   175 ns  Jacinta  hook 4 done, arrow hangs
3:30   175 ns  Jacinta  finds nothing left to take
4:00   200 ns  Mbali    hook 2 done, arrow hangs
4:00   200 ns  Mbali    finds nothing left to take
4:15   212 ns  Nilo     hook 1 done, arrow hangs
4:30   225 ns  Zofia    finds the arrow on hook 3, takes 11 from hook 11
5:15   262 ns  Nilo     hook 0 done, arrow hangs
5:15   262 ns  Nilo     all 8 arrows hang: the new row is the row
5:15   262 ns  Nilo     hangs 19 on hook 3 of the new row
```

Three things to look at:

- **At 125 ns Zofia finds 11 in the old list**, although Mbali has been copying it since 100 ns. At 225 ns she finds the sign. Both times her answer is right.
- **Nilo's `put` takes 100 ns longer**, because he moves two bins first. That's the price of helping, and why a range may not be too large for a small map.
- **Nilo switches the tables**, not Mbali who began. Whoever finishes last does it.

![A shop building with an empty front and a banner on the wall: WE HAVE MOVED TO DOUGHCLOYNE - T12 TR62](./figures/moved.jpg)

*Figure 10: A vacated shop in Cork, Ireland, 2023. That's a forwarding node: the old address holds nothing any more except the new one. Photo: Jnestorius, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Sign_with_eircode_of_new_address.jpg). Scaled down.*

<a id="mv-18"></a>
## `MV-18` A Real Move, Stopped Halfway
<!-- The Move |  | What lies in the memory of Java's own map, byte by byte -->
Can one see the signs in a real map? Yes, with a trick. [`Look.java`](./build/Look.java) puts 3, 11, 19, 4 and 5 into a `ConcurrentHashMap` with 8 bins. Then it takes the lock of bin 3 for itself. A second thread puts in 6, the sixth entry, and 0.75 × 8 = 6: the move begins. It runs from bin 7 down to bin 4 and then stands in front of the locked bin 3. Now there's time to look into the private fields:

```text
$ python3 java.py Look
Before, 8 bins:
  sizeCtl 00000006 = 6, transferIndex 0
  table[3]: 3 (hash 00000003, node 3) -> 11 (hash 0000000b, node 11) -> 19 (hash 00000013, node 19)
  table[4]: 4 (hash 00000004, node 4)
  table[5]: 5 (hash 00000005, node 5)
  nextTable: null
The move waits for bin 3:
  sizeCtl 801c0002 = -2145648638, transferIndex 0
  table[3]: 3 (hash 00000003, node 3) -> 11 (hash 0000000b, node 11) -> 19 (hash 00000013, node 19)
  table[4]: ForwardingNode, hash ffffffff = -1
  table[5]: ForwardingNode, hash ffffffff = -1
  table[6]: ForwardingNode, hash ffffffff = -1
  table[7]: ForwardingNode, hash ffffffff = -1
  nextTable[4]: 4 (hash 00000004, node 4)
  nextTable[5]: 5 (hash 00000005, node 5)
  nextTable[6]: 6 (hash 00000006, new node)
  get(11) meanwhile: jacket 11, get(4): jacket 4
After:
  sizeCtl 0000000c = 12, transferIndex 0
  table[3]: 3 (hash 00000003, new node) -> 19 (hash 00000013, node 19)
  table[4]: 4 (hash 00000004, node 4)
  table[5]: 5 (hash 00000005, node 5)
  table[6]: 6 (hash 00000006, node 6)
  table[11]: 11 (hash 0000000b, new node)
  nextTable: null
```

- **`ffffffff`** is the hash of the sign, −1. Bin 7 was empty and bin 6 held an entry, and both have one.
- **`get(11)` and `get(4)` answer**, although one bin is locked and the other one has moved.
- **After the move, node 19 is the old object**, 3 and 11 are new ones, as in the last topic. The 6 is "new" in the middle part only because the program sees it there for the first time.
- **`sizeCtl` is 12 at the end**: 0.75 × 16, the limit for the next move.

And `801c0002`? That's a whole protocol in one number:

![The 32 bits of sizeCtl during a move: the upper 16 bits are the stamp 0x801c for a table of 8 bins, the lower 16 bits are the number of moving threads plus one, 2](./figures/sizectl.svg)
*Figure 11: One field says "a move is running", "from which size" and "how many are at it". Whoever changes it does all three in one compare-and-swap. Bit 0 is the highest one here.*

| `sizeCtl` | Means |
|---|---|
| 6 | nobody moves, the next move starts at 6 entries |
| −1 | somebody is just creating the first table |
| `801c0002` | one thread moves a table of 8 bins |
| `801c0001` | the last one is finished, checks all bins once more and switches |
| `80190003` | two threads move a table of 64 bins |

The upper half, the **stamp**, is `0x8000` plus the number of leading zeros of the size: 8 is `1000` in binary, in 32 bits 28 zeros stand in front of it, and 28 is `1c`. The highest bit makes the number negative. Why a stamp at all? A slow thread could still hold the old table in its hands when that move is long over and the next one runs. With the stamp its compare-and-swap fails, because the size is a different one. That's the cure for the [ABA problem](../../concurrency-challenges/aba-problem/README.md) of [`CD-16`](../../synchronization-primitives/compare-and-swap/README.md#cd-16).

For the large map on this machine a range has 2,097,152 / 8 / 10 = 26,214 bins, so the move has 81 ranges.

Sources: [[3]](#r3)

<a id="mv-19"></a>
## `MV-19` Every Order of Steps
<!-- The Move |  | A program that tries them all, and what four small mistakes do -->
Does it always work? A test with real threads tries some orders of steps, by chance. For one call that meets one move there are so few that a program can try **all**. [`explore.py`](./explore.py) has a model in Python: a row of 2 bins becomes one of 4, bin 0 is empty, key 1 is in bin 1. A `yield` stands wherever another thread could come in between. Here is the `put` of the model:

```python
def put(w, key, mistake):
    tab = w.table
    while True:
        i = key % len(tab)
        yield
        b = tab[i]
        if b is None:
            yield
            if tab[i] is None:               # compare-and-swap: look and write in one step
                tab[i] = Bin([key])
                return
        elif b is SIGN:
            tab = w.new
        else:
            yield from lock(b)
            yield
            if tab[i] is b or mistake == "no second look":
                yield
                b.keys.append(key)
                b.locked = False
                return
            b.locked = False
```

The function `explore` in the same file plays each beginning again from the start, adds each thread that can go on, and so reaches every order:

```text
$ python3 explore.py
wrong / all orders                put(3), full hook put(2), empty hook             get(1)
none                                        0 / 361             0 / 80             0 / 65
no second look                            120 / 145             0 / 80             0 / 65
sign before the lists                       4 / 313             0 / 94            7 / 122
sign without compare-and-swap               0 / 361             8 / 80             0 / 65
reader takes a sign for empty               0 / 361             0 / 80            10 / 55
```

The first number in each cell counts the orders with a wrong end, the second one all orders. The first row is the promise of this page: **no order loses an entry or misses a key**. Each of the other rows leaves out one rule:

- **No second look.** `put(3)` waits for the lock, the mover copies the list and hangs the sign, and then `put` appends its entry to a list that nobody reads any more. Most of the orders end badly.
- **Sign before the lists.** A reader follows the arrow to an empty bin. A writer hangs up its entry there, and the mover's list then covers it.
- **Sign without compare-and-swap.** The mover sees an empty bin, a writer puts something in, and the mover writes its sign over it. Only an **empty** bin shows this mistake.
- **A reader takes a sign for an empty bin**, so a key is gone for a moment that was there all the time.

Every mistake is invisible in at least one column. A test with only full bins, or one that only checks `get`, would let some of them pass. What the model leaves out: it has one call and one move, no `remove` (the test in [`BY-31`](#by-31) has it), and it takes each step as visible to everybody at once, which real memory only does with `volatile`. The idea of such explorers is explained in [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md#by-22).

<a id="co-20"></a>
## `CO-20` Calls per Second With 1 to 10 Threads
<!-- What It Costs | Measured on one laptop | How far each design gets, and where more threads stop helping -->
The two rules of the kindergarten, measured. A million keys, 90 % reads, keys drawn at random. The three rows with locks are the same class, [`StripedMap`](./build/StripedMap.java), with a different number, so the only difference is the locks. [`Speed.java`](./build/Speed.java) does the work:

```text
$ python3 speed.py
Java 26, 1,000,000 keys, 90 % reads, million calls per second, best of 11 rounds (slowest)
threads                        1             2             4             8            10
one lock               9.4 (0.0)     7.9 (6.3)     8.4 (6.9)     8.2 (6.8)     7.9 (6.9)
16 locks              10.7 (8.2)   19.3 (16.6)   31.1 (23.6)   26.8 (22.0)   23.9 (21.8)
1,024 locks            9.8 (8.8)   22.0 (18.4)   41.6 (33.0)   69.9 (59.2)   73.2 (59.8)
our SignMap           11.2 (8.8)   24.0 (20.5)   47.9 (19.1)   95.5 (80.0)  100.7 (81.0)
ConcurrentHashMap     10.5 (0.0)   26.3 (22.1)   53.1 (45.3)  103.0 (86.0)  107.1 (88.1)
ConcurrentHashMap, 10 threads, median                   all keys                     one key
0 % writes                                  94.9 (93.2 to 115.5)     888.8 (869.9 to 1012.4)
10 % writes                               105.8 (104.0 to 106.4)         64.8 (64.5 to 65.2)
100 % writes                                 60.1 (53.4 to 60.5)         19.0 (18.6 to 19.8)
```

![Line graph: million calls per second against 1, 2, 4, 8 and 10 threads. One lock stays flat, 16 locks rise and stay flat from 4 threads on, 1,024 locks rise further, our map and Java's map rise together to about 100](./figures/speed.svg)
*Figure 12: With one lock more threads add nothing, with 16 the gain ends at four threads. Without locks for readers it goes on. Measured by speed.py.*

Other programs shared the computer, and they can only slow a round down. So the best of 11 rounds counts, the slowest stands in brackets, and gaps under a third are a tie. A 0.0 in brackets is Java's own doing: its garbage collector stops all threads now and then, for 40 to 50 ms here, and a round lasts only 20.

- **With one thread all five are about equal.** Locks that nobody waits for are cheap. The time goes into fetching entries from main memory: ten threads that read one single key, which lies in each core's own cache, are about nine times as fast (first of the last three rows).
- **16 locks stop at four threads, 1,024 don't.** The dice of [`LO-05`](#lo-05) don't explain it: by them, 8 threads would keep 6.5 of 16 locks busy, against 3.6 with 4 threads. What else holds them back we didn't measure, so nothing on this page rests on it.
- **Even 1,024 locks stay behind the maps whose readers take none.** The difference is that their readers write too: taking a lock is a write.
- **Our map from "Build your own" reaches more than nine tenths of Java's**, which counts as a tie here. The design makes the difference, not the tricks.
- **The step from 8 to 10 threads brings little.** The laptop has 8 fast cores and 2 slower ones.

The last three rows are for [`CO-22`](#co-22).

<a id="co-21"></a>
## `CO-21` Who Pays for the Move
<!-- What It Costs |  | The longest single call while a map grows from 1 to 4 million entries -->
A move of two million bins takes time, however cleverly it's shared. The question is who waits. [`Grow.java`](./build/Grow.java) lets four threads write three million new keys, a fifth one reads, and each notes its longest single call:

```text
$ python3 grow.py
Java 26, 4 writers and 1 reader, 1 to 4 million entries, ms, calmest of 7 rounds (median, largest)
                                   longest put               longest get    all puts
HashMap, one lock      90.07 ( 91.40,   94.77)   90.04 ( 91.40,   94.74)         814
ConcurrentHashMap      72.01 ( 72.81,   73.56)    0.03 (  0.04,    0.07)         598
SignMap, one range      0.33 (  0.34,    0.63)    0.03 (  0.06,    0.14)         895
ConcurrentHashMap has 8,388,608 bins at the end, and 2,097,152 when the keys come as 0, 1, 2, 3 ...
garbage collections during the rounds: 0
```

![Bar graph of the longest put and the longest get in milliseconds for three maps: with one lock both are above 90, in ConcurrentHashMap the put is above 70 and the get far below 1, in our map with one range per step both are small](./figures/grow.svg)
*Figure 13: Java's map doesn't make the longest write short. It takes the waiting away from the readers. The calmest of 7 rounds, measured by grow.py.*

- **One lock, all at once**: the writer that starts the move carries everything, and the reader waits as long as the writer.
- **`ConcurrentHashMap`**: readers don't notice the move. But a writer that joins stays until no range is left, so its one call takes nearly as long as with one lock. "Java's map grows without pauses" is true for readers only.
- **Our map with one range per step**: a writer moves 16 bins and goes on with its own work. The price is the total time in the last column, and that both tables stay in memory for longer. What's left of the longest `put` contains the making of the empty new row, which one thread does alone. [Amortized Analysis](../../../data-structures-algorithms/asymptotic-analysis/amortized-analysis/README.md#sy-17) computes such small steps.

The longest call of three million is a shaky number. While other programs worked, the median of our map moved between 0.4 and 30 ms from run to run, the calmest round only between 0.3 and 0.6. That's why the calmest round stands first. Take the ratios, not the digits.

**A surprise in the last lines.** With the keys 0, 1, 2, 3 and so on, Java's map stays at 2,097,152 bins with four million entries in it, nearly 2 per bin and not 0.75. The source explains it. As soon as the count is split into cells, a `put` checks the limit only if it met at least two entries in its bin (`if (check <= 1) return;`). Keys that are numbered without gaps spread so evenly that no `put` meets more than one. Nothing breaks, and the check that's saved is the expensive one: adding up all cells.

Sources: [[3]](#r3)

<a id="co-22"></a>
## `CO-22` One Hot Key and Crowded Bins
<!-- What It Costs |  | Two cases that no number of locks can help -->
If all sixteen children want to go to hook 3, eight hooks are of no use.

**One key that everybody writes.** The last rows of [`CO-20`](#co-20) show ten threads on one single key. Without writes it's fast, because each core keeps its own copy of that entry. With writes only, 19.0 million calls a second are left (between 2 and 19 in seventeen runs), against 60.1 million spread over all keys. All ten want the same lock. What helps:

- a value that can be split, such as a `LongAdder` per key instead of a number. Ask with `get` first: `LongAdder a = map.get(k); if (a == null) a = map.computeIfAbsent(k, x -> new LongAdder()); a.increment();`. The manual shows the short form without `get`. But `computeIfAbsent` does without the lock only if the key is the **first** in its bin, and `get` always does;
- collecting in each thread and adding to the map now and then, if a delay is allowed;
- for a hot key that's spread over many servers, the ways of [Hot Keys](../../../system-design/cache-operations/hot-keys/README.md).

**Many keys in one bin.** With a poor `hashCode`, or keys chosen by an attacker, thousands of entries share one bin and one lock, and each call walks along the list. When a list of 8 gets one more, Java turns it into a tree (from 64 bins on), whose depth grows with the logarithm: [`LM-22`](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md#lm-22). That makes the search short again if the hashes differ or the keys can be ordered (they're `Comparable`, as `String` and `Long` are). Keys with equal hashes and no order may still have to be searched one by one. And writers share the one lock in any case.

Sources: [[3]](#r3)[[4]](#r4)

<a id="co-23"></a>
## `CO-23` A Function Under a Lock
<!-- What It Costs |  | What computeIfAbsent holds while your code runs -->
A child stands at its hook, and before it hangs up the jacket it goes home to fetch it. Meanwhile the hook is taken. That's `computeIfAbsent` with a slow function.

If the bin is empty, there's no first entry that could be the lock. So Java makes a placeholder, a `ReservationNode` with the hash −3, locks **it**, puts it in, runs your function, and replaces the placeholder by the finished entry. From that follow four rules:

- **Another key in the same bin waits** until your function is done. With a function that asks a server for 200 ms, a stranger waits 200 ms, and which one is up to the hash.
- **A move waits too**, if it comes to this bin.
- **Readers don't wait.** They skip a placeholder and hear "not there".
- **The function must not write to the same map.** If it comes to its own bin, it meets its own placeholder.

For slow functions store a ticket instead of the value: exercise 4 does that. What does Java 26 do if the function uses the same map all the same? [`Recursive.java`](./build/Recursive.java) tries four cases:

```text
$ python3 java.py Recursive
Java 26
3 needs 19, the same bin: java.lang.IllegalStateException: Recursive update
3 needs 4, another bin: answer 2
fib(25), 16 bins at first: java.lang.IllegalStateException: Recursive update
two threads, 3 needs 4 and 4 needs 3: 2 threads wait for each other forever, states BLOCKED and BLOCKED
```

The last line is the one to remember. Two threads each hold a bin and want the other's. Java 26 recognizes a thread that gets in **its own** way, not two that block each other. No exception comes, and both hang until the program ends. The manual says plainly that the function "must not modify this map during computation", also where the second line above seems to work.

```mermaid
sequenceDiagram
    participant A as Thread A
    participant X as Bin 3
    participant Y as Bin 4
    participant B as Thread B
    A->>X: computeIfAbsent(3), locks it
    B->>Y: computeIfAbsent(4), locks it
    A--xY: its function needs 4: waits for B
    B--xX: its function needs 3: waits for A
    Note over A,B: nobody ever lets go
```
*Figure 14: Each holds what the other one needs. Any function that writes to the map again can end like this, and only when two threads come at the same moment.*

Sources: [[3]](#r3)[[4]](#r4)

<a id="ot-24"></a>
## `OT-24` Other Designs
<!-- Other Designs |  | How maps do it that have no garbage collector, or no locks at all -->
Java's map leans on two things that not every language has: any object can be a lock, and memory that a reader still uses is never given back.

| Design | How it writes | How it grows | Who frees old nodes |
|---|---|---|---|
| Java 5 to 7, segments | 16 locks, readers without one | each segment for itself, all at once | garbage collector |
| Java since 8 | lock per bin | together, with signs | garbage collector |
| Go's `sync.Map` since 1.24 | lock per node of a tree with 16 branches | a full place becomes a new small node, the rest stays | garbage collector |
| Folly's `ConcurrentHashMap` (C++) | 2^8 shards, each with a lock, readers without one | each shard for itself | **hazard pointers**: a reader announces what it's looking at |
| Click's `NonBlockingHashMap` (Java) | no locks, compare-and-swap for each step | writers help to copy, moves can even be nested | garbage collector |
| Relativistic tables (Triplett and others, 2011) | locks for writers | the new table first shares the old lists, then they're "unzipped" | waits until all readers that could see it have left |

- **Without a garbage collector** a removed entry can't be freed at once, because a reader may be standing on it. Folly's documentation says it openly: `erase()` takes the entry out, but it may be destroyed only much later.
- **Without any lock** no thread can be held up by another one that was paused at the wrong moment. The price is code that few people can check. Click's file needs a state machine for each pair of key and value.
- **A tree that branches by bits of the hash** never moves everything. Go took this way, and pays with several steps per search.

[Lock-Free Data Structures](../../synchronization-primitives/lock-free-data-structures/README.md) continues here.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[6]](#r6)[[7]](#r7)[[8]](#r8)

<a id="rc-25"></a>
## `RC-25` Fibonacci That Never Ends, 2015
<!-- Real Cases |  | A function in computeIfAbsent that uses the same map -->
**What people saw.** The title of a report to the Java project says it: "ConcurrentHashMap.computeIfAbsent stuck in an endless loop". In March 2015 the blog of the database library jOOQ showed how easily that happens. An older article of theirs had recommended a short program that remembers Fibonacci numbers in a `ConcurrentHashMap`, and a reader had noticed that it may never stop:

```java
return cache.computeIfAbsent(i, (key) -> {
    System.out.println("Slow calculation of " + key);
    return fibonacci(i - 2) + fibonacci(i - 1);          // asks the same map again
});
```

**What happened inside.** The outer call had placed its placeholder in an empty bin and held its lock. The inner call came to the same bin. The lock let it in, because in Java a thread may take a lock again that it already holds. Inside, the code of Java 8 knew two cases: a list (hash 0 or more) and a tree. The placeholder is neither. So the inner call did nothing, let go, and started its loop again. And again.

```mermaid
sequenceDiagram
    participant O as Outer call
    participant B as Bin
    participant I as Inner call,<br/>same thread
    O->>B: puts placeholder in, locks it
    O->>I: runs the function
    I->>B: takes the same lock: allowed
    B-->>I: neither list nor tree
    I->>I: lets go, starts again, forever
```
*Figure 15: The inner call waits for something that only the outer one could do, and the outer one waits for the inner.*

**The cause** was a missing third case. The rule itself had been in the manual from the start: the function "must not attempt to update any other mappings of this map".

**What was changed.** In October 2015 a change for Java 9 added the missing case, `else if (f instanceof ReservationNode)`, in six places of the file. Together with two further checks, eight new lines now say `throw new IllegalStateException("Recursive update")`. The title of the report stands in the list of that change. As [`CO-23`](#co-23) showed, Java 26 still throws this for `fib(25)`, and two threads can still block each other. We didn't run Java 8.

In the kindergarten: a child holds its own hook, wants to hang something else on the same one, and waits politely until it's done itself.

Sources: [[3]](#r3)[[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)

<a id="rc-26"></a>
## `RC-26` A Check That Was Never True, 2018
<!-- Real Cases |  | How a wrong line in the resize code lived for years -->
**What people saw.** Nothing. The report that reached the Java project in 2018 has a careful title: "probable bug in logic of ConcurrentHashMap.addCount()". Somebody had read the code. We found no report of a program that failed because of it.

**What happened inside.** Before a thread joins a move, it checks `sizeCtl`: is the limit of 65,535 movers reached, or is the move already at its end? In Java 8 the check looked like this:

```java
int rs = resizeStamp(n);                         // for 8 bins 0x0000801c, always positive
if (sc < 0) {
    if ((sc >>> RESIZE_STAMP_SHIFT) != rs || sc == rs + 1 ||
        sc == rs + MAX_RESIZERS || ...
```

**The cause.** Inside the `if`, `sc` is negative. `rs` is positive, because the stamp hasn't been moved to the upper half yet. A negative number never equals a positive one, so two of the conditions could never be true. The comparison without the stamp's shift, in all 27 table sizes from 8 bins on:

```text
$ python3 bits.py check
A move of 8 bins at its end: sizeCtl 801c0001. Old line compares it with 0000801d, new line with 801c0001
The check of 2014 against the one of 2018, for all 27 sizes from 8 to 2^29 bins
  the limit of 65,535 is recognized 0 times with the old line, 27 times with the new one
```

**What was changed.** On December 11, 2018 `rs` got its `<< RESIZE_STAMP_SHIFT` in both places that have the check, `addCount` and `helpTransfer`, and the first condition was dropped. For Java 8 somebody asked for the same repair in March 2022. Their message names the effect: the limit "does not take effect when multi-threaded expansion". Today's source of Java 8 has the repair.

Why did nobody notice? This part is our reading of the code. The limit matters only from 65,535 threads in one move on. And the end of a move is also recognized by the next conditions, which check whether any ranges are left. The lesson is that a condition that's never true looks exactly like one that's rarely true. A test that calls the check directly with the values of [`MV-18`](#mv-18) would have found it.

In the kindergarten: the sign at the door says "at most 65,535 helpers", but it hangs on the inside of a cupboard.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="rc-27"></a>
## `RC-27` Go Exchanges Its Map, 2025
<!-- Real Cases |  | From two maps to a tree, without a change for the callers -->
**What people saw.** Go's `sync.Map` was made for keys that are written once and read many times. Its own code explained why it was slow otherwise. It held **two** ordinary maps: `read`, which everybody could read without a lock, and `dirty`, behind one lock, for everything new. A key that wasn't in `read` was looked for in `dirty`, under the lock. After enough such misses, `dirty` became the new `read`. The next write of a new key then copied the whole map.

**The cause** of the slowness was the one lock: all writers of new keys met there.

**What was changed.** Go 1.24 (February 2025) replaced the inside by a tree. Each node has 16 places, chosen by 4 bits of the hash, and a lock of its own. The constant has a comment: 16 is "the sweet spot", with fewer branches reads would lose half of their speed or more, with 32 only about 1 % is won. The release notes say that in larger maps changes to different keys "are much less likely to contend", and that there's no "ramp-up time" any more until reads work without a lock.

![Left the old design: two maps, read without a lock and dirty behind one lock. Right the new one: a root with places, each leads to an entry or to a further node, and each node has its own lock](./figures/go-map.svg)
*Figure 16: The old map had two rooms and one key, the new one has a lock in every node. Nothing ever moves as a whole.*

Whoever had trouble could switch back when building the program, with `GOEXPERIMENT=nosynchashtriemap`. Later the old map was removed, "true by default for a full release" being the reason: in Go 1.26 `sync.Map` is only a thin cover over the tree. The documentation still recommends an ordinary map with a lock for most programs. We didn't run Go.

In the kindergarten: no second row at all. If two jackets meet on a hook, that hook gets a small board with 16 hooks of its own.

Sources: [[5]](#r5)[[6]](#r6)[[15]](#r15)[[16]](#r16)

# Build your own
Four files in Java, each adds one idea, and a test in Python that proves you right or wrong. You need Python 3.9 or newer and Java 22 or newer (free from [jdk.java.net](https://jdk.java.net), on a Mac also with `brew install openjdk`). All files lie in [`build/`](./build). Make an empty folder, copy the small starter [`java.py`](./build/java.py) into it, which finds Java by itself, and put the file of each step next to it. Every step uses the files before it, so keep them all.

<a id="by-28"></a>
## `BY-28` One Lock, Then Sixteen
<!-- Build Your Own | Java, and Python for the test | A complete map in ninety lines, with as many locks as you like -->
The smallest correct map: bins with lists, and a row of locks. With one lock it's rule one of the kindergarten, with eight it's rule two.

```java
// Step 1: a map with one lock, or with several. Run it with: java StripedMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;
import java.util.function.*;

class StripedMap<K, V> {
    static class Node<K, V> {
        final int hash; final K key; V val; Node<K, V> next;
        Node(int hash, K key, V val, Node<K, V> next) {
            this.hash = hash; this.key = key; this.val = val; this.next = next;
        }
    }

    final Node<K, V>[] bins;          // the hooks
    final Object[] locks;             // one or more, each guards every bin that ends in its number

    @SuppressWarnings("unchecked")
    StripedMap(int size, int lockCount) {
        if (Integer.bitCount(size) != 1 || Integer.bitCount(lockCount) != 1 || lockCount > size || lockCount < 1)
            throw new IllegalArgumentException("size and locks are powers of two, and locks <= size");
        bins = (Node<K, V>[]) new Node[size];
        locks = new Object[lockCount];
        for (int i = 0; i < lockCount; i++) locks[i] = new Object();
    }

    static int spread(Object key) {
        int h = key.hashCode();
        return (h ^ (h >>> 16)) & 0x7fffffff;      // never negative
    }

    private Node<K, V> find(int h, K key) {        // the caller holds the lock
        Node<K, V> e = bins[h & (bins.length - 1)];
        while (e != null && !(e.hash == h && e.key.equals(key))) e = e.next;
        return e;
    }

    V get(K key) {
        int h = spread(key);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            return e == null ? null : e.val;
        }
    }

    V put(K key, V val) {
        int h = spread(key), i = h & (bins.length - 1);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            if (e == null) { bins[i] = new Node<>(h, key, val, bins[i]); return null; }
            V old = e.val; e.val = val; return old;
        }
    }

    V computeIfAbsent(K key, Function<K, V> make) {
        int h = spread(key), i = h & (bins.length - 1);
        synchronized (locks[h & (locks.length - 1)]) {
            Node<K, V> e = find(h, key);
            if (e != null) return e.val;
            V val = make.apply(key);               // runs while the lock is held
            if (val != null) bins[i] = new Node<>(h, key, val, bins[i]);
            return val;
        }
    }

    public static void main(String[] args) throws Exception {
        for (int lockCount : new int[] {1, 2, 4, 8}) {
            var map = new StripedMap<Integer, String>(8, lockCount);
            var inside = new AtomicInteger(); var most = new AtomicInteger();
            var children = new Thread[16];
            for (int n = 0; n < 16; n++) {
                int number = n;
                children[n] = new Thread(() -> map.computeIfAbsent(number, k -> {
                    most.accumulateAndGet(inside.incrementAndGet(), Math::max);
                    try { Thread.sleep(50); } catch (InterruptedException e) { }
                    inside.decrementAndGet();
                    return "jacket " + k;
                }));
            }
            for (Thread t : children) t.start();
            for (Thread t : children) t.join();
            int hung = 0;
            for (int n = 0; n < 16; n++) if (("jacket " + n).equals(map.get(n))) hung++;
            System.out.printf("%d lock%s: %d jackets hang, at most %d children inside at the same time%n",
                    lockCount, lockCount == 1 ? " " : "s", hung, most.get());
        }
    }
}
```

The program sends sixteen children in at once. Each needs 50 ms at its hook, and the program counts how many are inside together:

```text
$ python3 java.py StripedMap
1 lock : 16 jackets hang, at most 1 children inside at the same time
2 locks: 16 jackets hang, at most 2 children inside at the same time
4 locks: 16 jackets hang, at most 4 children inside at the same time
8 locks: 16 jackets hang, at most 8 children inside at the same time
```

The number of locks is the limit, and it's reached. Both numbers are powers of two and `locks <= size`, so two keys in the same bin always have the same lock. With 3 locks and 8 bins that wouldn't be true.

<a id="by-29"></a>
## `BY-29` A Lock per Bin, Readers Without One
<!-- Build Your Own |  | Compare-and-swap for the empty bin, the second look for the full one -->
The locks disappear. The first node of a bin takes their place, `val` and `next` become `volatile`, and `get` has no lock.

```java
// Step 2: the first node of a bin is its lock, and nobody locks to read. Run it with: java HookMap.java
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

class HookMap<K, V> {
    static class Node<K, V> {
        final int hash; final K key;
        volatile V val; volatile Node<K, V> next;          // new: a reader sees each write at once
        Node(int hash, K key, V val, Node<K, V> next) {
            this.hash = hash; this.key = key; this.val = val; this.next = next;
        }
    }

    final AtomicReferenceArray<Node<K, V>> bins;

    HookMap(int size) {
        if (Integer.bitCount(size) != 1 || size < 1) throw new IllegalArgumentException("size is a power of two");
        bins = new AtomicReferenceArray<>(size);
    }

    V get(K key) {                                          // no lock at all
        int h = StripedMap.spread(key);
        for (var e = bins.get(h & (bins.length() - 1)); e != null; e = e.next)
            if (e.hash == h && e.key.equals(key)) return e.val;
        return null;
    }

    V put(K key, V val, boolean onlyIfAbsent) {
        if (val == null) throw new NullPointerException("null would look like 'not there'");
        int h = StripedMap.spread(key), i = h & (bins.length() - 1);
        while (true) {
            var first = bins.get(i);
            if (first == null) {                            // empty hook: one compare-and-swap, no lock
                if (bins.compareAndSet(i, null, new Node<>(h, key, val, null))) return null;
                continue;                                   // somebody was faster: look again
            }
            synchronized (first) {                          // the first node is the lock
                if (bins.get(i) != first) continue;         // still the first? otherwise it's the wrong lock
                for (var e = first; ; e = e.next) {
                    if (e.hash == h && e.key.equals(key)) {
                        V old = e.val;
                        if (!onlyIfAbsent) e.val = val;
                        return old;
                    }
                    if (e.next == null) { e.next = new Node<>(h, key, val, null); return null; }
                }
            }
        }
    }

    public static void main(String[] args) throws Exception {
        var map = new HookMap<Integer, String>(8);
        for (int n = 0; n < 16; n++) map.put(n, "jacket " + n, false);
        var nilo = new Thread(() -> map.put(19, "jacket 19", false));
        synchronized (map.bins.get(3)) {                    // somebody works at hook 3 and doesn't let go
            System.out.println("hook 3 is locked, looking for 11: " + map.get(11));
            System.out.println("hook 3 is locked, hanging 20 on hook 4: " + map.put(20, "jacket 20", false));
            nilo.start();
            while (nilo.getState() != Thread.State.BLOCKED) Thread.onSpinWait();
            System.out.println("hook 3 is locked, hanging 19 on hook 3: " + nilo.getState());
        }
        nilo.join();
        System.out.println("hook 3 is free again, looking for 19: " + map.get(19));
    }
}
```

```text
$ python3 java.py HookMap
hook 3 is locked, looking for 11: jacket 11
hook 3 is locked, hanging 20 on hook 4: null
hook 3 is locked, hanging 19 on hook 3: BLOCKED
hook 3 is free again, looking for 19: jacket 19
```

`main` takes the lock of hook 3 and keeps it. Reading at hook 3 works, writing at hook 4 works, and only Nilo, who wants to write at hook 3, is `BLOCKED`. The program waits for this state and not for a fixed time.

<a id="by-30"></a>
## `BY-30` Growing With Signs
<!-- Build Your Own |  | The whole move in three functions -->
Now the sign, and an object for the move that holds both rows. `next` says which bins nobody has taken yet, `left` counts the bins without a sign. Java packs the same into `transferIndex` and `sizeCtl`. The file is [`SignMap.java`](./build/SignMap.java). Its imports, `Node` (as in the last step) and `main` with four writers and two readers aren't repeated here: copy the file from that link into your folder, and read its core here. First the two new kinds of objects and the fields:

```java
    static final class Sign<K, V> extends Node<K, V> {       // "moved", with an arrow to the new row
        final AtomicReferenceArray<Node<K, V>> to;
        Sign(AtomicReferenceArray<Node<K, V>> to) { super(MOVED, null, null, null); this.to = to; }
    }

    static final class Move<K, V> {                          // one move from a row to a row twice as long
        final AtomicReferenceArray<Node<K, V>> from, to;
        final Sign<K, V> sign;
        final AtomicInteger next, left;                      // bins nobody has taken yet, bins without a sign
        Move(AtomicReferenceArray<Node<K, V>> from) {
            this.from = from;
            to = new AtomicReferenceArray<>(from.length() * 2);
            sign = new Sign<>(to);
            next = new AtomicInteger(from.length());
            left = new AtomicInteger(from.length());
        }
    }

    volatile AtomicReferenceArray<Node<K, V>> bins;
    volatile Move<K, V> move;                                // null: nobody is moving
    final AtomicBoolean growing = new AtomicBoolean();
    final LongAdder count = new LongAdder();
    final int stride, most;                                  // bins per range, ranges that one call carries

    SignMap(int size, int stride, int most) {
        if (Integer.bitCount(size) != 1 || size < 1 || stride < 1 || most < 1)
            throw new IllegalArgumentException("size is a power of two, stride and most are at least 1");
        bins = new AtomicReferenceArray<>(size); this.stride = stride; this.most = most;
    }
```

These two take the place of `get` and `put` from the last step. Each has one new case, the sign:

```java
    V get(K key) {
        int h = StripedMap.spread(key);
        var tab = bins;
        while (true) {
            var e = tab.get(h & (tab.length() - 1));
            if (e instanceof Sign<K, V> s) { tab = s.to; continue; }      // follow the arrow
            for (; e != null; e = e.next)
                if (e.hash == h && e.key.equals(key)) return e.val;
            return null;
        }
    }

    V put(K key, V val, boolean onlyIfAbsent) {
        if (val == null) throw new NullPointerException("null would look like 'not there'");
        int h = StripedMap.spread(key);
        var tab = bins;
        while (true) {
            int i = h & (tab.length() - 1);
            var first = tab.get(i);
            if (first == null) {
                if (tab.compareAndSet(i, null, new Node<>(h, key, val, null))) break;
                continue;
            }
            if (first instanceof Sign<K, V> s) {             // new: help first, then go to the new row
                var m = move;
                if (m != null) carry(m);
                tab = s.to;
                continue;
            }
            synchronized (first) {
                if (tab.get(i) != first) continue;           // now it can also be a sign
                Node<K, V> e = first;
                while (!(e.hash == h && e.key.equals(key)) && e.next != null) e = e.next;
                if (e.hash == h && e.key.equals(key)) {
                    V old = e.val;
                    if (!onlyIfAbsent) e.val = val;
                    return old;
                }
                e.next = new Node<>(h, key, val, null);
                break;
            }
        }
        count.increment();
        var m = move;
        if (m != null) carry(m); else grow(false);
        return null;
    }
```

And the move itself:

```java
    void grow(boolean always) {
        while (always || count.sum() >= bins.length() * 3L / 4) {         // 0.75 entries per bin
            if (!growing.compareAndSet(false, true)) return;              // one starts, the others help
            if (!always && count.sum() < bins.length() * 3L / 4) {        // look again: perhaps it's done
                growing.set(false);
                return;
            }
            var m = new Move<K, V>(bins);
            move = m;
            carry(m);
            if (always || most != Integer.MAX_VALUE) return;
        }
    }

    void carry(Move<K, V> m) {
        for (int r = 0; r < most && m.next.get() > 0; r++) {
            int end = m.next.getAndAdd(-stride);             // take a range, from the right
            if (end <= 0) return;                            // all are taken
            int start = Math.max(end - stride, 0);
            for (int i = end - 1; i >= start; i--) moveBin(m, i);
            if (m.left.addAndGet(start - end) == 0) {        // the last one switches the rows
                bins = m.to; move = null; growing.set(false);
            }
        }
    }

    void moveBin(Move<K, V> m, int i) {
        int n = m.from.length();
        while (true) {
            var first = m.from.get(i);
            if (first == null) {
                if (m.from.compareAndSet(i, null, m.sign)) return;        // an empty hook gets a sign too
                continue;
            }
            synchronized (first) {
                if (m.from.get(i) != first) continue;
                Node<K, V> low = null, high = null;
                for (var e = first; e != null; e = e.next)                // copies: readers keep the old list
                    if ((e.hash & n) == 0) low = new Node<>(e.hash, e.key, e.val, low);
                    else high = new Node<>(e.hash, e.key, e.val, high);
                m.to.set(i, low);
                m.to.set(i + n, high);
                m.from.set(i, m.sign);                       // the sign comes last
                return;
            }
        }
    }
```

```text
$ python3 java.py SignMap
200,000 keys put in by 4 threads, 200,000 found, size 200,000
the row grew from 8 to 524,288 bins while two readers looked: 0 misses
```

- **`grow`** has a second look too. Two threads see at the same time that the row is too full. One starts, finishes everything, and lets go of `growing`. The other one now gets `growing`, and without the second look it would double the row again for nothing.
- **`moveBin`** hangs the sign last. The table in [`MV-19`](#mv-19) shows what happens otherwise.
- **`most`** is how many ranges a thread takes in one go. The largest number there is behaves like Java, 1 is the variant with short pauses from [`CO-21`](#co-21).

<a id="by-31"></a>
## `BY-31` A Test That Looks for an Order
<!-- Build Your Own |  | A thousand runs, and the question whether the answers fit together -->
How do you test a map if every run is different? You can't compare with an expected output. But you can write down what everybody asked and heard, and then ask: **is there any order of these calls, one after the other, in which an ordinary map would have given the same answers?** The order has to respect time: a call that was over before another one began comes first. If there's such an order, the history is **linearizable**. [`BY-32`](../../../distributed-systems/consistency-models/linearizability/README.md#by-32) of Linearizability builds the smallest checker of this kind.

```python
def answer(state, call):
    """What a correct map says, and what it holds afterwards. state: a dict that's never changed."""
    kind, key, val = call[:3]
    old = state.get(key)
    if kind == "get" or (kind == "absent" and old is not None):
        return old, state
    rest = {k: v for k, v in state.items() if k != key}
    return old, rest if kind == "remove" else {**rest, key: val}

def explain(calls):
    """An order as a list of calls, or None. A call: (kind, key, value, heard, from, to)."""
    seen = set()
    def go(rest, state, order):
        if not rest:
            return order
        mark = (frozenset(rest), frozenset(state.items()))
        if mark in seen:
            return None
        seen.add(mark)
        first_end = min(calls[i][5] for i in rest)
        for i in rest:
            if calls[i][4] > first_end:          # another call was already over: it comes first
                continue
            heard, after = answer(state, calls[i])
            if heard == calls[i][3]:
                found = go([j for j in rest if j != i], after, order + [calls[i]])
                if found is not None:
                    return found
        return None
    return go(list(range(len(calls))), {}, [])
```

Try it by hand first:

```text
$ python3 history.py example
first there, then not: no order explains it
first not, then there: get(19) = None -> put(19) = None -> get(19) = 1
two children are told that hook 19 was empty: no order explains it
```

![Nilo's put runs from time 1 to 6. Zofia reads twice in the meantime. First she finds the jacket, then she doesn't](./figures/history.svg)
*Figure 17: While the `put` runs, both "there" and "not there" are allowed. But after "there" no "not there" may follow, whatever order you try.*

The rest of the file reads the recorded lines and prints. Now the real map. Copy three files into your folder: [`history.py`](./build/history.py), [`History.java`](./build/History.java), and [`RemoveMap.java`](./build/RemoveMap.java), which is our map with a `remove` (exercise 2 explains it). `History` sends three threads with up to four calls each (`get`, `put`, `putIfAbsent`, `remove`) to the keys 1 and 3, while a fourth thread makes the table grow six times, and repeats that 1,000 times:

```text
$ python3 history.py good
good: 1000 runs, at most 12 calls in one run
every run has an order that explains it
```

**Break it.** The same test with two planted mistakes. `blind` is a reader who takes a sign for an empty hook:

```text
$ python3 history.py blind
blind: 1000 runs, at most 12 calls in one run
some runs have no order: the map is wrong
```

`gap` asks with `get` and then calls `put`, instead of doing both under the lock:

```text
$ python3 history.py gap
gap: 1000 runs, at most 12 calls in one run
some runs have no order: the map is wrong
```

How many of the 1,000 runs show the mistake depends on the computer and the moment, so the program writes the count to a line that isn't printed here. On our machine it was 14 to 25 for `blind` and about 240 for `gap`. A green test proves less than a red one: 1,000 runs without a contradiction mean that this mistake is rarer than about one in a few hundred runs, or that the test can't see it. We tried four more mistakes. In ten tries of 1,000 runs each, a `put` and a `remove` without the second look were caught every time. A sign that hangs before the lists slipped through twice, and a `remove` that cuts the `next` of its entry all ten times. That's why [`explore.py`](./explore.py) stands next to it, which leaves no order out, and exercise 2 stops a reader exactly where it hurts.

The page's other programs lie one folder higher, next to this text: `python3 bits.py`, `python3 timeline.py`, `python3 explore.py`, and the two measurements `python3 speed.py` and `python3 grow.py`, which take up to a minute each.

<a id="by-32"></a>
## `BY-32` Exercises
<!-- Build Your Own |  | Four tasks from a sum to a better computeIfAbsent, with answers that have run -->
**1. How many locks?** (easy) Ten threads, all writing, each always inside the map. How many locks do you need so that ten calls at the same moment all have different ones in at least 90 % of the cases?

<details><summary>Answer</summary>

The chance that all differ is about e^(−45/L) for L locks, because ten calls form 10 × 9 / 2 = 45 pairs, and each pair meets with the chance 1/L. For 90 % we need 45/L ≤ −ln 0.9 = 0.105, so L ≥ 427. The next power of two is 512: e^(−45/512) = 91.6 %. That's 51 locks per thread, and it shows why "as many locks as threads" isn't enough.

</details>

**2. Take a jacket away.** (medium) Write `remove(key)` for `SignMap`. Think of the first entry in the bin, of the sign, and of a reader who's standing on the entry.

<details><summary>Answer</summary>

The core of [`RemoveMap.java`](./build/RemoveMap.java). The way to the bin is the same as in `put`, with the sign and the second look:

```java
Node<K, V> before = null, e = first;
while (e != null && !(e.hash == h && e.key.equals(key))) { before = e; e = e.next; }
if (e == null) return null;
if (before == null) tab.set(i, e.next); else before.next = e.next;
count.decrement();                          // e keeps its next: a reader standing on it can go on
return e.val;
```

If the first entry goes, the lock of the bin changes. A thread that waited for the old one notices with its second look. The test: four threads put in and remove, 200,000 calls each, on a map that grows from 2 bins. Then a reader is stopped on an entry, the entry is taken away, and the reader goes on. With `e.next = null` after the removal, the last line says `null`.

```text
$ python3 java.py RemoveMap
hung up - taken away = jackets there: true
size() says the same: true
a reader stands on an entry that's taken away, and goes on to: the next jacket
```

</details>

**3. Short pauses.** (medium) Create a `SignMap` with 64 bins, ranges of 16, and `most = 1`. Put in 48 keys and stop. What does the map look like, and what does it cost if nobody ever writes again?

<details><summary>Answer</summary>

```text
$ python3 java.py Idle
47 entries: 64 bins, 0 of them with a sign, 47 found
48 entries: 64 bins, 16 of them with a sign, 48 found
49 entries: 64 bins, 48 of them with a sign, 49 found
50 entries: 128 bins, 0 of them with a sign, 50 found
51 entries: 128 bins, 0 of them with a sign, 51 found
```

Printed by [`Idle.java`](./build/Idle.java). The 48th entry starts the move and carries one range. The 49th meets a sign, carries one range, hangs up its entry and carries a second one. The 50th finishes. If writing stops at 48, the map stays between two tables: every answer is right, but a reader of a moved bin always looks twice, and both tables stay in memory. A database that grows this way lets a background task do the rest. Java's map avoids the question, because whoever starts also finishes.

</details>

**4. A slow function.** (hard) `computeIfAbsent` holds a bin while its function runs. Build a `get(key, make)` in which the function runs once per key, but nobody else in the bin has to wait. What happens if the function fails?

<details><summary>Answer</summary>

Store a ticket for the value, not the value. The ticket goes in with `putIfAbsent`, which takes no time, and only the thread whose ticket won does the work. The core of [`Once.java`](./build/Once.java):

```java
    V get(K key, Function<K, V> make) throws Exception {
        var mine = new FutureTask<V>(() -> make.apply(key));
        var there = map.putIfAbsent(key, mine);          // the ticket goes in, not the value
        if (there == null) { there = mine; mine.run(); }  // only the owner of the ticket works
        try { return there.get(); }
        catch (ExecutionException e) { map.remove(key, there); throw e; }   // a failure isn't kept
    }
```

```text
$ python3 java.py Once
while 3 is being made, 19 of the same bin: jacket 19
8 threads asked for 3, the function ran 1 time
5 fails: no thread left
5 again: jacket 5
```

If the function fails, the ticket is removed, so that the next caller tries again. Everybody who was already waiting hears the same error. `remove(key, there)` removes only this ticket and not a newer one. What it doesn't cure: if the functions of two keys ask for each other, both wait forever here as well.

</details>

# Reference
Questions of an interview, common mistakes, formulas, words and sources.

<a id="rf-33"></a>
## `RF-33` The Interview
<!-- Reference |  | What's asked in which order, and what a strong answer contains -->
| Question | A good answer | A strong one adds |
|---|---|---|
| "Make this map safe for threads" | one lock, and why it's correct | how many calls a second that allows, and when it's enough ([`LO-04`](#lo-04)) |
| "It's too slow with ten threads" | stripes, chosen by the hash | how often ten calls still meet on 16 locks ([`LO-05`](#lo-05)) |
| "Can readers do without a lock?" | yes, if an entry is finished before it's visible | `volatile`, and at which moment the answer was true ([`IN-15`](#in-15)) |
| "What if two threads write to an empty bin?" | compare-and-swap | the second look after locking a full bin ([`LO-06`](#lo-06)) |
| "Now it has to grow" | both tables are valid, a sign in each moved bin | order of the writes, ranges, who switches, and who waits how long ([`GR-08`](#gr-08), [`CO-21`](#co-21)) |
| "What does `size()` return?" | an estimate | cells, and why a limit needs something else ([`GR-09`](#gr-09)) |
| "Is `containsKey` and then `put` safe?" | no, `putIfAbsent` | what `computeIfAbsent` holds meanwhile ([`CO-23`](#co-23)) |
| "How do you test it?" | many threads, many runs | a search for an order, all orders of a small model, and a planted mistake that the test must find ([`BY-31`](#by-31)) |

Ask back early: how many threads, what share of writes, one hot key or many, does the size have to be exact, is there a garbage collector? The answers decide between the rows of [`CH-12`](#ch-12).

<a id="rf-34"></a>
## `RF-34` What People Get Wrong
<!-- Reference |  | Eight sentences that sound right -->
| People say | In truth |
|---|---|
| "The map is thread-safe, so my code is" | Each call is. Two calls in a row aren't ([`CA-10`](#ca-10)) |
| "Java's map has 16 segments" | Until version 7. Since 8 it's one lock per bin ([`LO-06`](#lo-06)) |
| "It has no locks" | Readers take none. A write to a bin that isn't empty does |
| "It grows without pauses" | For readers. A writer that takes part stays until the end ([`CO-21`](#co-21)) |
| "It grows at 0.75 per bin" | At the earliest. Very even keys stayed at nearly 2 per bin ([`CO-21`](#co-21)) |
| "More locks always help" | Not with one hot key ([`CO-22`](#co-22)) |
| "Java notices when `computeIfAbsent` calls itself" | Within one thread and one bin. Two threads can still block each other ([`CO-23`](#co-23)) |
| "It ran for a day, so it's correct" | The rare order may come tomorrow. Search all orders in a small model ([`MV-19`](#mv-19)) |

<a id="rf-35"></a>
## `RF-35` Formulas and Glossary
<!-- Reference |  | Four formulas with numbers, and the words of Level 3 -->
| Formula | With numbers |
|---|---|
| New bin = old bin + (hash & n) | hash 11, n = 8: 3 + 8 = 11 |
| Chance that k calls need k different locks of L: ≈ e^(−k(k−1)/2L) | k = 10, L = 512: 91.6 %. For few locks multiply out: L = 16 gives 2.643 % |
| Share of empty bins with a entries per bin: e^(−a) | a = 0.75: 47 % |
| Range in Java: max(16, n / 8 / processors) | n = 2,097,152, 10 processors: 26,214 bins |

| Word | Meaning |
|---|---|
| **Bin** | One place of the table with its list of entries. Also called bucket |
| **Compare-and-swap** | Write only if the old value is still there, in one step |
| **Forwarding node** | Java's sign: a node with the hash −1 that leads to the new table |
| **Linearizable** | There's an order of all calls, true to time, that explains every answer |
| **Reservation node** | A placeholder that serves as the lock while `computeIfAbsent` runs for an empty bin |
| **Stamp** | The upper half of `sizeCtl`: which size is being moved |
| **Striping** | A fixed number of locks, each for a part of the table |
| **Weakly consistent** | A walk that tolerates changes and may or may not show them |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | The Java project, `ConcurrentHashMap.java` of Java 7 (tag jdk7-b147): segments [link](https://raw.githubusercontent.com/openjdk/jdk/jdk7-b147/jdk/src/share/classes/java/util/concurrent/ConcurrentHashMap.java) | `read` |
| <a id="r2"></a>2 | Meta, Folly, `ConcurrentHashMap.h`, comment at the top [link](https://raw.githubusercontent.com/facebook/folly/c2c51856fe839af399e79d6b44732b6e2a635a9d/folly/concurrency/ConcurrentHashMap.h) | `read` |
| <a id="r3"></a>3 | The Java project, `ConcurrentHashMap.java` of Java 26 (tag jdk-26-ga), code and comments [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/ConcurrentHashMap.java) | `read` |
| <a id="r4"></a>4 | Oracle, manual of `ConcurrentHashMap`, Java SE 26 [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/ConcurrentHashMap.html) | `read` |
| <a id="r5"></a>5 | The Go project, `sync/map.go` of Go 1.23: two maps, and when to use them [link](https://raw.githubusercontent.com/golang/go/go1.23.0/src/sync/map.go) | `read` |
| <a id="r6"></a>6 | The Go project, `internal/sync/hashtriemap.go` of Go 1.24 [link](https://raw.githubusercontent.com/golang/go/go1.24.0/src/internal/sync/hashtriemap.go) | `read` |
| <a id="r7"></a>7 | Cliff Click, `NonBlockingHashMap.java` [link](https://raw.githubusercontent.com/boundary/high-scale-lib/3654434eda00b68d37d22dcd70e4f65db9432d06/src/main/java/org/cliffc/high_scale_lib/NonBlockingHashMap.java) | `read` |
| <a id="r8"></a>8 | Triplett, McKenney, Walpole, "Resizable, Scalable, Concurrent Hash Tables via Relativistic Programming", USENIX ATC 2011 [link](https://www.usenix.org/legacy/event/atc11/tech/final_files/Triplett.pdf) | `read` |
| <a id="r9"></a>9 | The Java project, bug report JDK-8062841, "ConcurrentHashMap.computeIfAbsent stuck in an endless loop" [link](https://bugs.openjdk.org/browse/JDK-8062841) | `seen` |
| <a id="r10"></a>10 | Lukas Eder, "Avoid Recursion in ConcurrentHashMap.computeIfAbsent()", jOOQ blog, March 4, 2015 [link](https://blog.jooq.org/avoid-recursion-in-concurrenthashmap-computeifabsent/) | `read` |
| <a id="r11"></a>11 | The Java project, change of October 13, 2015 (JDK-8134853), which names JDK-8062841 [link](https://github.com/openjdk/jdk/commit/c38b0eaba5ae1cf87ad014a089fa8bfb45565014.patch) | `read` |
| <a id="r12"></a>12 | The Java project, `ConcurrentHashMap.java` of Java 8 (tag jdk8-b120) [link](https://raw.githubusercontent.com/openjdk/jdk/jdk8-b120/jdk/src/share/classes/java/util/concurrent/ConcurrentHashMap.java) | `read` |
| <a id="r13"></a>13 | The Java project, change of December 11, 2018 (JDK-8214427) [link](https://github.com/openjdk/jdk/commit/8846159987f902bb6e2b966eb4656da4b6d9469d.patch) | `read` |
| <a id="r14"></a>14 | Mailing list jdk8u-dev, May 29, 2022, with the request of March 19 for Java 8 [link](https://mail.openjdk.org/pipermail/jdk8u-dev/2022-May/015053.html), and `ConcurrentHashMap.java` of Java 8 as of December 2026 [link](https://raw.githubusercontent.com/openjdk/jdk8u/6600b275d35eca9bee9c8a2ddcbbc09046649e5b/jdk/src/share/classes/java/util/concurrent/ConcurrentHashMap.java) | `read` |
| <a id="r15"></a>15 | The Go project, release notes of Go 1.24, section `sync` [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/go1.24.md) | `read` |
| <a id="r16"></a>16 | The Go project, `sync/map.go` of Go 1.26, and change 690395, "sync: remove synchashtriemap GOEXPERIMENT" [link](https://raw.githubusercontent.com/golang/go/go1.26.0/src/sync/map.go) | `read` |
