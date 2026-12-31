<!-- HP-05.118 | deep | L -->
# Design an LRU Cache
`HP-05.118` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems · about 67 minutes

An LRU cache is a small store that keeps what was used last and lets go of what nobody has asked for in the longest time. It sits in phones, databases and browsers, and it's one of the best-known questions in job interviews for programmers. After this page you can explain at dinner why six hands are enough for a line of a thousand dancers, write the cache without a library, prove with a test that it's right, and say why reading from it is really writing.

**Needs**: nothing for Level 1. For Level 2, [Hash Maps & Sets](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md) and [Classes & Objects](../../building-blocks/classes-objects/README.md) help. **Leads to**: [Eviction Policies](../../../system-design/cache-operations/eviction-policies/README.md), [Mutex](../../synchronization-primitives/mutex/README.md), [Design a Thread-Safe Cache with TTL](../../concurrency-problems/design-a-thread-safe-cache-with-ttl/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Cyprian's Line</a></td><td>How a line of dancers knows by itself who hasn't been called for the longest time</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Board on the Wall</a></td><td>How to find Delphine without walking along the line, and who has to wipe her name</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Two Voices at Once</a></td><td>What happens when two neighbors are called in the same second, and why nobody notices</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Living Room to a Cache</a></td><td>The same party inside a computer, its nine words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Map and List -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Map and List</h3>
    <h8>Two parts, one job</h8></td>
    <td nowrap><code>MA-05</code></td><td><a href="#ma-05">What a Map or a List Alone Can't Do</a></td><td>Why the cache needs two structures that hold the same entries</td></tr>
    <tr><td nowrap><code>MA-06</code></td><td><a href="#ma-06">get & put</a></td><td>What each of the two methods does, case by case</td></tr>
    <tr><td nowrap><code>MA-07</code></td><td><a href="#ma-07">Six Pointers</a></td><td>The six lines of code that move one entry, and what each one writes</td></tr>
    <tr><td nowrap><code>MA-08</code></td><td><a href="#ma-08">Empty Nodes at Both Ends</a></td><td>Why Cyprian and his aunt dance along, and how many special cases that saves</td></tr>
    <tr><td nowrap><code>MA-09</code></td><td><a href="#ma-09">The Key in the Node</a></td><td>What the eviction needs from the last node, and what happens if it isn't there</td></tr>
    <!-- Using It -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>Don't write it yourself</h8></td>
    <td nowrap><code>US-10</code></td><td><a href="#us-10">Ready-Made Caches</a></td><td>One line in Python, five in Java, and the surprises of both</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Places or Bytes</a></td><td>What a limit should count when a value can be small or huge</td></tr>
    <tr><td nowrap><code>US-12</code></td><td><a href="#us-12">What a Hit Is Worth</a></td><td>Why the six pointers don't matter in one program and decide everything in another</td></tr>
    <!-- The Interview -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Interview</h3>
    <h8>A question that thousands have heard</h8></td>
    <td nowrap><code>IN-13</code></td><td><a href="#in-13">Forty-Five Minutes</a></td><td>What to say, draw, write and test, minute by minute</td></tr>
    <tr><td nowrap><code>IN-14</code></td><td><a href="#in-14">What's Asked Next</a></td><td>Five follow-ups with a short answer each, and where the long one stands</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- Pointers -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Pointers</h3>
    <h8>Every single hand</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">get(3) and put(8) in Slow Motion</a></td><td>Twelve steps, twelve pointers, and which one is written when</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">Order of the Writes</a></td><td>How many of the 720 orders of the six lines keep the list whole</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">Two Callers in 924 Orders</a></td><td>Every way in which two hits can mix, and what's left of the line</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">Finding a Torn List</a></td><td>One comparison that notices a wrong pointer, and why Linux makes it</td></tr>
    <!-- Memory -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Memory</h3>
    <h8>Payload</h8></td>
    <td nowrap><code>ME-19</code></td><td><a href="#me-19">One Entry, Byte by Byte</a></td><td>What Delphine looks like in memory, before and after her call</td></tr>
    <tr><td nowrap><code>ME-20</code></td><td><a href="#me-20">1,000 Entries of 1 KB</a></td><td>What the cache really costs in three languages, and the 24 bytes that cost 232</td></tr>
    <!-- Speed -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Speed</h3>
    <h8>In nanoseconds</h8></td>
    <td nowrap><code>HI-21</code></td><td><a href="#hi-21">What a Hit Costs</a></td><td>The same cache by hand, from the library and in C, with one thread</td></tr>
    <!-- Many Threads -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Many Threads</h3>
    <h8>One spoon</h8></td>
    <td nowrap><code>TH-22</code></td><td><a href="#th-22">Reading Is Writing</a></td><td>Why a read-write lock is useless here, and what one lock costs with ten threads</td></tr>
    <tr><td nowrap><code>TH-23</code></td><td><a href="#th-23">Sixteen Small Caches</a></td><td>What 16 parts with a lock each bring, what they cost, and when they lose</td></tr>
    <tr><td nowrap><code>TH-24</code></td><td><a href="#th-24">Write It Down, Replay Later</a></td><td>How reads get by without waiting, and why some may be lost</td></tr>
    <tr><td nowrap><code>TH-25</code></td><td><a href="#th-25">Borrowed Values</a></td><td>Why a lock around get isn't enough in C and C++, and what LevelDB counts</td></tr>
    <!-- Tests -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Tests</h3>
    <h8>Who tests the test?</h8></td>
    <td nowrap><code>TE-26</code></td><td><a href="#te-26">Planted Mistakes</a></td><td>Ten typical mistakes, and how long a row of calls must be to see each</td></tr>
    <tr><td nowrap><code>TE-27</code></td><td><a href="#te-27">The Leak With the Perfect Hit Rate</a></td><td>What happens when nobody wipes the board, and why the graph looks wonderful</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From one list to four</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">memcached Replaces Its LRU</a></td><td>How a cache that everybody uses got rid of its waiting threads</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Caffeine Writes Reads Down</a></td><td>How a Java library made the list invisible to its readers</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Python's lru_cache Loses a Place (2019)</a></td><td>How a function that calls itself took one place out of the cache for good</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a slow list to sixteen rooms</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Cache in Five Steps</a></td><td>What to type, and what each step can do</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>Take the spoon away and look what's left of the line</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Three extensions, from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">What People Get Wrong</a></td><td>Ten sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas & Glossary</a></td><td>The sums of this page, and its words after Level 1</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A birthday party in a small living room. No computer needed.

<a id="id-01"></a>
## `ID-01` Cyprian's Line
<!-- The Idea | A scene | How a line of dancers knows by itself who hasn't been called for the longest time -->
Cyprian turns nine. Twelve guests are here, and each one wears a number on the shirt and a hat in a color that nobody else has. Each child can do one trick: Delphine, number 3 with the yellow hat, can whistle with two fingers.

![A line of women in black and red dresses dances across a meadow. Each holds the next one by a red cloth, and several wear a round badge with a number](./figures/dance.jpg)

*Figure 1: Everybody in this line holds a neighbor on both sides, and many wear a number. At the festival Logu i Bjeshkëve in 2017. Photo: Albinfo, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Logu_i_Bjeshk%C3%ABve_2017_%E2%80%93_second_dance_2.jpg). Scaled down.*

The game goes like this. Cyprian leads a line through the living room, and his aunt Winifred walks at its end. Between the two there's room for four dancers. All others wait in the garden. Cyprian calls a number, because he wants to see that trick.

- **The child is in the line.** It lets go, shows its trick, and joins the line again right behind Cyprian. That takes five seconds.
- **The child is in the garden.** Somebody has to run and fetch it, and that takes a minute. It shows its trick and joins right behind Cyprian too. Now there are five, one too many, so the dancer in front of Winifred goes out into the garden.

Why that one? Because each child that's called goes to the front, the others slide back. Whoever stands at the end hasn't been called for the longest time. Nobody has to remember anything or look at a clock. The order of the line **is** the memory. It's a good guess too: Cyprian has his favorites, and whom he called a moment ago he'll probably call again.

Now look at the hands, because they're the clever part. Everybody holds the neighbor in front with one hand and the neighbor behind with the other. Cyprian calls "Three!", and Delphine stands in the middle.

![Three rows of dancers between Cyprian and Winifred. In the first the order is 5, 7, 3, 1. In the second Delphine, number 3, has let go, and the hands of 7 and 1 have met. In the third she stands behind Cyprian, and six hands are numbered](./figures/called.svg)
*Figure 2: Six hands change, and nobody else notices. 1 and 2 close the gap, 3 and 4 are Delphine's own, 5 and 6 take her in at the front.*

Ignace and Thibault, her two neighbors, take each other's hand. That's two hands. Delphine gives one hand to Cyprian and one to Balthasar, who was first until now: two more. And those two take her hands: six. It would be six in a line of a thousand dancers as well.

<a id="id-02"></a>
## `ID-02` Board on the Wall
<!-- The Idea |  | How to find Delphine without walking along the line, and who has to wipe her name -->
Cyprian calls a number, but where in the line is it? With four dancers he looks along the line. With a thousand he'd walk past hundreds, and the clever hands would be useless.

So a board hangs on the wall, with a row for each number. Next to the number of everybody who is in the line stands the color of the hat. Cyprian looks at row 3, reads "yellow", and sees the yellow hat at once. If a row is empty, the child is in the garden.

![Three pictures. Cyprian reads yellow in row 3 of the board. Petronella, number 8 with the purple hat, comes in from the garden. Aunt Winifred reads the number on Thibault's shirt and wipes row 1](./figures/board.svg)
*Figure 3: The board finds, the line remembers the order. When somebody comes or goes, both have to change.*

Cyprian calls "Eight!". Row 8 is empty. Petronella is fetched from the garden, yodels and joins at the front, and "purple" is written into row 8. The room is one too full. Thibault dances in front of Winifred, so he has to go. She looks at the **number on his shirt**, a 1, and wipes row 1.

If she forgot that, the board would say "1: red" although no red hat is dancing. The number on the shirt looks like a detail. But without it Winifred would hold a child by the hand, and wouldn't know which row to wipe.

<a id="id-03"></a>
## `ID-03` Two Voices at Once
<!-- The Idea |  | What happens when two neighbors are called in the same second, and why nobody notices -->
The line is back in its first order: Balthasar, Ignace, Delphine, Thibault. Cyprian calls "Three!", and in the same second his little brother Gaspard calls "Seven!". Delphine and Ignace are neighbors, and both do exactly what the rule says.

![Four pictures. Both are called. Both have let go, and Balthasar and Thibault hold hands. Both stand behind Cyprian and reach for the same two hands. In the end Cyprian and Balthasar hold Ignace, and Delphine holds on to two people who don't hold her](./figures/voices.svg)
*Figure 4: Everybody followed the rule. Still the line has lost Delphine, and she doesn't know it.*

Both let go, and the gap closes behind them. Both step up behind Cyprian. Delphine takes his hand and Balthasar's. A blink later Ignace takes the same two hands, and a hand can hold only one other. So Cyprian and Balthasar now hold Ignace. Delphine clutches two sleeves and dances on. She thinks she's in the line.

Nobody notices, because there's music and everybody moves. The board still says "3: yellow", so she's found when she's called. But whoever goes along the line from hand to hand never meets her. She can't slide back to the end, so she isn't sent out, however long nobody calls her. And if she is called, it gets stranger: she lets go of "her" neighbors, tells them to take each other's hands, and in doing so she pushes Ignace out of the line.

The cure is a wooden spoon.

![Two pictures. Cyprian holds the spoon and calls three, while Gaspard waits with a closed mouth. Then the line is whole, Cyprian hands him the spoon, and he calls seven](./figures/spoon.svg)
*Figure 5: Only one voice at a time. The line stays whole, and everybody else waits.*

Whoever wants to call must hold the spoon, until the six hands are done. That works, and it has a price. Gaspard doesn't want to change anything. He only wants to **see** a trick. But at this party seeing changes the line, so even those who only look have to wait for each other. With two callers that's fine. With a hundred, nearly all of them stand and wait for a spoon.

<a id="id-04"></a>
## `ID-04` From the Living Room to a Cache
<!-- The Idea |  | The same party inside a computer, its nine words, and where you used it today -->
Computers have a garden too. It's the disk, which keeps everything while the computer is switched off, or a database (the large store in which a shop keeps all its prices and orders), or a computer on another continent. Fetching something from there takes long. So a program keeps a few things close by in its memory, the fast workspace of a computer, and has to decide what goes when there's no more room. If it always lets go of what hasn't been used for the longest time, it's called **LRU**: *least recently used*.

![Two rows, each with a program, a small cache and a large database. Above, the program asks for 3 and the cache answers at once. Below, it asks for 8, the cache has to ask the database, and 1 is pushed out](./figures/computer.svg)
*Figure 6: The same two calls in a computer. Cyprian and Gaspard are now the parts of a program that ask. What's in the cache comes at once, everything else has to be fetched.*

| At the party | In the computer | In plain words |
|---|---|---|
| The living room with its four places | **Cache** | A small, fast store in front of a large, slow one. |
| The number on the shirt | **Key** | What you ask with: a name, a number, an address. |
| The trick | **Value** | What you want to have: a price, a picture, a page. |
| In the line, or in the garden | **Hit** and **miss** | It was in the cache, or it had to be fetched. |
| The line | **List** | An order in which each entry knows its two neighbors. |
| A hand, and the color of a hat | **Pointer** | A note that says where in memory something is. |
| The board | **Map** | Finds the place that belongs to a key, without searching. |
| Thibault goes into the garden | **Eviction** | An entry has to leave because the cache is full. |
| The wooden spoon | **Lock** | A sign that says "one at a time". |

- **Where the picture stops being true.** Dancers walk to the front. Entries in a computer never move: only the hands change, the notes about who comes before and after whom. A color fits one hat here because there are twelve guests, a computer gives each place in memory a number of its own. A garden is a minute away and the line five seconds, that's 12 times. In the program below it will be thousands of times. And real dancers notice in the end when somebody holds their sleeve. A program with a wrong pointer goes on for weeks.
- **Where you've met it.** The list of recently opened files in many programs works like this line: what you open goes to the top, and the last one drops out at the bottom. An app that shows a thousand photos keeps the ones that you saw last, so that scrolling back is instant.

**In one breath**: A board tells you at once where somebody is, and a line of hands remembers who was called last. Whoever is called goes to the front, so the one at the end is the one to send away, and it takes only six hands however long the line is. But that means even looking at somebody changes the line, so only one may look at a time.

How do you write a board and a line, so that both always say the same?

# Level 2: How it works
The living room becomes a program with 1,000 places, and the garden a database. One child fetched from the garden is now a question that takes 1.5 thousandths of a second.

**Words of this level.** The **memory** of a computer is one long row of numbered places, each a **byte** in size, enough for one letter. The number of a place is its address, and a pointer holds such an address. An **array** is a row of values side by side in memory. A **dict** is Python's map: `board[3]` finds what belongs to the key 3. A **node** is a small object that holds one entry: its key, its value and two pointers, `prev` to the neighbor in front and `next` to the one behind. A **method** is a function that belongs to an object. The two methods of a cache are called `get` (ask for a key) and `put` (store a value under a key). A **thread** is one of several workers inside a program that run at the same time and share its memory: Cyprian and Gaspard are two. A **ns**, nanosecond, is a billionth of a second, a **µs** has 1,000 of them, a **ms** a million. **Constant time**, written O(1), means that the work doesn't grow with the number of entries, see [Big O](../../../data-structures-algorithms/asymptotic-analysis/big-o-omega-theta/README.md).

![A board with the rows 1, 3, 5, 7 and 8. Arrows lead from its rows to four boxes in a line between a head and a tail. Each box holds a number and a trick](./figures/parts.svg)
*Figure 7: The same four children as data. The map points to nodes, the nodes point to each other, and each node carries its key.*

The way of one question, `get(3)`:

1. The program asks the cache for key 3.
2. The map finds the node that belongs to it. No node? Then it's a miss, and the program asks the database.
3. The two neighbors of the node are joined with each other.
4. The node is put behind the head.
5. The value goes back to the program.

## Reference cache
| Parameter | Value | Origin |
|---|---|---|
| Example with names | 4 places. From the front: 5 Balthasar, 7 Ignace, 3 Delphine, 1 Thibault. Then 8 Petronella | set |
| Large cache | 1,000 entries | set |
| Key | a whole number of 8 bytes | set |
| Value | 1 KB = 1,024 bytes | set |
| Fetching a value from the database | 1.5 ms, as in [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md) | set |
| A hit in the cache of this page, Python 3.15 | 221 ns | measured, `hit.py` |
| Popular keys for the simulations | 20,000 keys, key number *r* is asked for with weight 1/*r*, 400,000 reads | set |

**set** is a value chosen for this page, **calc** is computed here, and measured values name their program.

<a id="ma-05"></a>
## `MA-05` What a Map or a List Alone Can't Do
<!-- Map and List | Two parts, one job | Why the cache needs two structures that hold the same entries -->
The board alone doesn't know who was called last. The line alone doesn't know where Delphine is. Each one is slow at exactly what the other one does at once:

| | Find a key | Move to the front | Find the oldest | Take out the oldest |
|---|---|---|---|---|
| Map alone | at once | has no order | doesn't know it | at once, if somebody names the key |
| Array, front first | look through it | shift all others | at once | at once |
| List with pointers alone | walk along it | six pointers, if you hold the node | at once | at once |
| Map with a time stamp per entry | at once | write one number | look at all | at once, when found |
| **Map and list** | **at once** | **six pointers** | **at once** | **at once** |

With 1,000 entries "look at all" means 1,000 steps for each new entry in a full cache. A [heap](../../../data-structures-algorithms/trees/heaps-priority-queues/README.md), a tree of entries that always has the oldest at its top, would bring that down to about 10 steps. But here nobody needs an order by any number: each entry that's touched becomes the newest. For that a list is enough, and its work is constant.

The price is a promise that the program has to keep: **after each call the map and the list hold the same entries.** Nearly every mistake on this page breaks this one sentence.

<a id="ma-06"></a>
## `MA-06` get & put
<!-- Map and List |  | What each of the two methods does, case by case -->
`get` has two cases and `put` has three. Whoever writes them down first gets the program nearly for free.

```mermaid
flowchart TB
    P["put(key, value)"] --> K{"key in the map?"}
    K -- yes --> U["write the new value,<br/>move the node to the front"]
    K -- no --> N["new node: into the map,<br/>and to the front of the list"]
    N --> F{"more entries<br/>than places?"}
    F -- no --> D["done"]
    F -- yes --> E["take out the node before the tail,<br/>delete its key from the map"]
```
*Figure 8: Only a new key can push somebody out. Whoever asks "is it full?" before "do I know the key?" evicts an entry for nothing.*

- **`put` on a known key counts as a use.** The entry goes to the front, as with `get`.
- **`get` on a miss changes nothing.** The caller fetches the value and calls `put`. In the time between, somebody else may have fetched the same value: [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md) is about that.
- **How does `get` say "not here"?** If it returns `None` for a miss, a stored `None` looks like a miss. So the caller passes a default, as with Python's `dict.get`. Java's version on this page refuses `null`, Java's word for "nothing", as a value.
- **First add, then evict.** With this order a cache with 0 places works without a special case: the new entry comes in and leaves at once. The other way round it would crash, as [Planted Mistakes](#te-26) shows.

<a id="ma-07"></a>
## `MA-07` Six Pointers
<!-- Map and List |  | The six lines of code that move one entry, and what each one writes -->
In the scene six hands changed. In the program six lines each write one pointer:

```python
    def take_out(self, node):
        node.prev.next = node.next                  # 1  the one in front takes the hand of the one behind
        node.next.prev = node.prev                  # 2  and the other way round

    def put_in_front(self, node):
        node.prev = self.head                       # 3
        node.next = self.head.next                  # 4
        self.head.next.prev = node                  # 5
        self.head.next = node                       # 6
```

They are the only lines on this page that you should know by heart. `node.prev.next = node.next` reads: "the one in front of me now holds the one behind me". The numbers are those of Figure 2.

- **No loop.** That's the whole point: 4 entries or 4 million, it's six writes.
- **`take_out` leaves the node's own two pointers as they were.** They still point to the old neighbors. That's harmless if `put_in_front` follows at once, and it's what makes Delphine push somebody out of the line in [Two Callers in 924 Orders](#sm-17).
- **The order of the lines matters.** The first two read the node's pointers, and lines 3 and 4 overwrite them. How many orders are right? That's counted in [Order of the Writes](#sm-16).

<a id="ma-08"></a>
## `MA-08` Empty Nodes at Both Ends
<!-- Map and List |  | Why Cyprian and his aunt dance along, and how many special cases that saves -->
Cyprian and Winifred are never called and never leave. They seem to be there for decoration. Without them, the program would need four versions of `take_out`:

| The node that leaves is | Without the two | With them |
|---|---|---|
| in the middle | two neighbors to tell | lines 1 and 2 |
| the first | no one in front, and "who is first?" changes | lines 1 and 2 |
| the last | no one behind, and "who is last?" changes | lines 1 and 2 |
| the only one | both at once | lines 1 and 2 |

![Two lines. In the first the head and the tail point to each other and the cache is empty. In the second one node stands between them](./figures/sentinels.svg)
*Figure 9: An empty cache isn't nothing. Head and tail point to each other, so there's always a neighbor on both sides.*

Such a node without an entry is called a *sentinel*. The two cost two nodes per cache, not per entry. Some programs use only one: Python's `lru_cache` closes the list to a ring, in which a single sentinel is both the head and the tail. [[1]](#r1) LevelDB, a database from Google, does the same. [[2]](#r2)

There's one trap left. In an empty cache "the node before the tail" is the head, and whoever evicts it tears the list apart. Whoever evicts first and adds afterwards must know two things: that the key is really new, and that the cache has a place at all. Whoever adds first and evicts then needs neither check, so this page does that.

<a id="ma-09"></a>
## `MA-09` The Key in the Node
<!-- Map and List |  | What the eviction needs from the last node, and what happens if it isn't there -->
The map leads from the key to the node. Eviction goes the other way: it starts at the end of the list, holds a node, and has to delete its key from the map. That's why the node stores the key a second time. It's the number on Thibault's shirt.

```python
    def evict(self):
        last = self.line.tail.prev
        self.line.take_out(last)
        del self.board[last.key]                    # that's why a node knows its own key
```

In an interview this is the line that's forgotten most easily, and the program still seems to work. The entry has left the line, the length of the line is right, and `get` even finds more than it should. What happens after some hours is measured in [The Leak With the Perfect Hit Rate](#te-27).

**Both structures hold the same object.** The node isn't copied, the map and the neighbors all point to one and the same. So the key costs a second pointer, not a second key: 8 bytes, or 4 in Java.

<a id="us-10"></a>
## `US-10` Ready-Made Caches
<!-- Using It | Don't write it yourself | One line in Python, five in Java, and the surprises of both -->
At work you'd seldom write this cache yourself. Python has it in one line above a function:

```python
from functools import lru_cache

@lru_cache(maxsize=1000)
def price(product):
    return ask_the_database(product)
```

The line with the `@` puts a cache in front of the function below it: called twice with the same product, the function runs once.

Java has `LinkedHashMap`, a map whose entries also hold each other by both hands (a *doubly linked list*). The third argument, `true`, orders it by last access, and one method says when the oldest has to go: [[3]](#r3)

```java
    static <K, V> Map<K, V> readyMade(int places) {
        return new LinkedHashMap<>(16, 0.75f, true) {           // true: ordered by the last access
            @Override protected boolean removeEldestEntry(Map.Entry<K, V> eldest) { return size() > places; }
        };
    }
```

If you don't read Java: only two things matter here, the word `true` and the comparison `size() > places`. The rest says "a new map in which this one method is replaced".

| | Python `lru_cache` | Python `OrderedDict` | Java `LinkedHashMap` |
|---|---|---|---|
| You write | one line | `move_to_end`, `popitem(last=False)` | `removeEldestEntry` |
| Limit | `maxsize`, 128 if you name none | your own check | your own check |
| Several threads | list and map stay whole. The function may run twice for one key [[4]](#r4) | needs a lock if you do two steps | needs a lock, **also for `get`** |
| Surprise | it keeps the arguments alive, on a method that's `self`: an object lives until it leaves the cache [[5]](#r5) | the *newest* stands at the end | the newest stands at the end, and a loop over the keys that calls `get` ends in an [error](#by-31) |

- **`lru_cache` on a method** holds one common cache for all objects of the class, and the object is part of the key. 1,000 entries can keep 1,000 large objects in memory that nobody else needs.
- **It never forgets by time.** A price that has changed stays wrong until the entry is evicted. Limits in time are the business of [Eviction Policies](../../../system-design/cache-operations/eviction-policies/README.md#po-08).

<a id="us-11"></a>
## `US-11` Places or Bytes
<!-- Using It |  | What a limit should count when a value can be small or huge -->
Four places are four dancers, and dancers are about the same size. Values often aren't. A cache with room for 1,000 pictures holds 20 MB of small ones or 5 GB of photos.

So many caches count a *weight*, mostly bytes. Then one new entry can push out several, and three rules join:

- **Too large for the whole cache?** Refuse it. Otherwise it pushes out everybody else and then has to leave itself.
- **A new value for a known key** changes the sum by the difference. If the new value is refused, the old one has to go all the same, or `get` returns something outdated.
- **The weight of an entry must not change while it's inside.** If a list in the cache grows, the sum is wrong when the entry leaves. Android's `LruCache` says so in its comment and throws an error if its sum doesn't work out. [[6]](#r6)

LevelDB calls the weight `charge` and evicts in a loop, `while (usage_ > capacity_ ...)`. [[2]](#r2) [Exercise 3](#by-33) builds it.

<a id="us-12"></a>
## `US-12` What a Hit Is Worth
<!-- Using It |  | Why the six pointers don't matter in one program and decide everything in another -->
Is it worth moving pointers at every read? It depends on how far away the garden is. A read takes this long on average:

mean time = share of hits × time of a hit + share of misses × time of a miss

| Hits | From hits | From misses | Mean | Questions to the database, of 1,000 |
|---:|---:|---:|---:|---:|
| 99 % | 0.2 µs | 0.01 × 1,500 = 15 µs | 15.2 µs | 10 |
| 95 % | 0.2 µs | 75 µs | 75.2 µs | 50 |
| 90 % | 0.2 µs | 150 µs | 150.2 µs | 100 |

(**calc**, with a hit of about 0.2 µs in Python and a miss of 1.5 ms.)

From 95 to 90 % sounds like a small step, and it doubles the work of the database. **One point more hits saves 15 µs per read, and that's about a hundred times the 150 ns that moving costs.** So with a database behind it, and one thread, the list is as good as free. It becomes expensive when the value would be close anyway (a page of memory, a result of 1 µs), or when many threads want to read at once. Both belong to Level 3.

What does the order bring at all? With the popular keys of the reference table, a cache that never moves anything finds 56.9 % and LRU 61.4 %. How other rules do is measured in [Worth of a Policy](../../../system-design/cache-operations/eviction-policies/README.md#po-09).

<a id="in-13"></a>
## `IN-13` Forty-Five Minutes
<!-- The Interview | A question that thousands have heard | What to say, draw, write and test, minute by minute -->
"Design a cache with `get` and `put`, both in constant time, that evicts the least recently used entry." The question is known, so nobody is impressed by the finished code alone. What's judged is whether you see where it can break.

| Minutes | What you do | What it shows |
|---|---|---|
| 0 to 5 | Ask the four questions below | you know that they change the design |
| 5 to 10 | Table of what a map and a list can't do, then the picture with both | you derive it, you don't recite it |
| 10 to 12 | Say the promise aloud: "after each call both hold the same entries" | you know what a test has to check |
| 12 to 27 | Write node, `take_out`, `put_in_front`, then `get` and `put` | small functions, no special cases |
| 27 to 33 | Play `put 1, put 2, get 1, put 3` with 2 places on paper. Then 0 places, 1 place, the same key twice | you look for your own mistakes |
| 33 to 45 | Threads, time limits, several servers | what you'd do at work |

The four questions, and what each answer changes:

| Ask | If the answer is | then |
|---|---|---|
| Does `put` on a known key count as a use? | yes, as usual | move it to the front |
| Is the limit entries or bytes? | bytes | a weight per entry, evict in a loop, refuse giants |
| One thread or many? | many | a lock, for `get` too, and then talk about parts |
| Can a value be empty, can the limit be 0? | yes | `get` needs a clear sign for a miss, and you add first and evict then |

"May I use `LinkedHashMap`?" is a good question as well. Many say: show me first how it works inside.

<a id="in-14"></a>
## `IN-14` What's Asked Next
<!-- The Interview |  | Five follow-ups with a short answer each, and where the long one stands -->
A good interviewer goes on until you reach something you don't know. These five come up again and again:

| "And if ..." | Short answer | Long answer |
|---|---|---|
| "... entries should be valid for 60 seconds?" | Store the end time in the node and check it in `get`. That alone doesn't free the memory of keys that nobody asks for any more | [Expired, but Still There](../../../system-design/cache-operations/eviction-policies/README.md#un-16) |
| "... 10 threads read at once?" | First one lock. A *read-write lock*, which lets readers in together and writers only alone, is useless: `get` writes too. Then 16 parts, then write reads down and replay them later | [Reading Is Writing](#th-22) |
| "... 1,000 threads miss the same key?" | One fetches, the others wait for its answer | [Merging in One Server](../../../system-design/cache-operations/cache-stampede/README.md#cu-08) |
| "... there are ten servers?" | Ten small caches hold popular values ten times and can disagree. Or one shared cache over the network, about 1,000 times slower per hit than one in the process | [Distributed Caches](../../../system-design/cache-operations/distributed-caches/README.md) |
| "... somebody reads all keys once?" | Then LRU throws out everything useful. Let newcomers prove themselves first | [Scans, Shifts & Cycles](../../../system-design/cache-operations/eviction-policies/README.md#un-13) |

("About 1,000 times" is **calc**: a trip to the cache of [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md) takes 0.25 ms, a hit here about 0.2 µs, 250 / 0.2 = 1,250.)

You can now write the cache and explain it. What happens in memory, pointer by pointer, how long does it take, and why did the caches of large companies give up this list?

# Level 3: Under the hood
The same four children, now as bytes, pointers and nanoseconds. And then more callers than one.

| Measured on | |
|---|---|
| Machine | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. 8 fast cores and 2 efficient ones |
| Programs | Python 3.15 for `hit.py`, `sizes.py` and `leak.py`, Java 26, clang with `-O2`. The programs in `build/` run from Python 3.9 on |
| Java's pointers | 4 bytes, because the heap is small. Object headers take 12 bytes in Java 26, 8 bytes by default from Java 27 on [[7]](#r7) |

<a id="sm-15"></a>
## `SM-15` get(3) and put(8) in Slow Motion
<!-- Pointers | Every single hand | Twelve steps, twelve pointers, and which one is written when -->
Cyprian calls the 3, then the 8. This is Figure 2 and Figure 3 again, now with every pointer. No box moves: Delphine's node stays where it is in memory. Only the arrows change.

![Animation in twelve steps. Boxes H, 5, 7, 3, 1, 8, T stay in place. For get(3) the arrows between 7, 3 and 1 change, then those between H, 5 and 3. For put(8) four arrows bring in 8, two let go of 1, and the map loses key 1](./figures/slow.svg)
*Figure 10: Orange is what the step writes. Above the boxes run the `next` pointers, below them the `prev` pointers. The line at the bottom is what somebody meets who walks from H to T.*

| Step | What happens | Written | Walk from the front |
|---:|---|---|---|
| 1 | `get(3)`: the map leads to the node of 3 | nothing | 5 7 3 1 |
| 2 | line 1: 7 takes the hand of 1 | `7.next = 1` | 5 7 1 |
| 3 | line 2: and 1 that of 7 | `1.prev = 7` | 5 7 1 |
| 4 | line 3 | `3.prev = H` | 5 7 1 |
| 5 | line 4 | `3.next = 5` | 5 7 1 |
| 6 | line 5: 5 has a new neighbor in front | `5.prev = 3` | 5 7 1 |
| 7 | line 6: and only now 3 is back in the line | `H.next = 3` | 3 5 7 1 |
| 8 | `put(8)`: not in the map. A new node, and `8` goes into the map | map | 3 5 7 1 |
| 9 | lines 3 and 4 for the new node | `8.prev = H`, `8.next = 3` | 3 5 7 1 |
| 10 | lines 5 and 6 | `3.prev = 8`, `H.next = 8` | 8 3 5 7 1 |
| 11 | 5 entries, 4 places: the node before T leaves | `7.next = T`, `T.prev = 7` | 8 3 5 7 |
| 12 | its key 1 is deleted from the map | map | 8 3 5 7 |

- **In real time**: finding the node takes about 71 ns in Python, the six pointers with their three calls another 150. The whole `put` with its eviction takes 411 ns.
- **From step 2 to step 6 the line is wrong.** Delphine is on the board and not in the line. Whoever looks in just then sees a cache that breaks its promise. The same goes for steps 8 to 11 of the `put`. Alone, nobody looks. With two threads somebody does.
- **`put` with an eviction also writes six pointers**, four for the one who comes and two for the one who leaves.

<a id="sm-16"></a>
## `SM-16` Order of the Writes
<!-- Pointers |  | How many of the 720 orders of the six lines keep the list whole -->
Must it be this order? Six lines can be written in 6! = 720 orders. A program has tried them all, for each of the four children:

```text
$ python3 orders.py alone
moving 5 to the front:  32 of 720 orders of the six lines are right
moving 7 to the front:  28 of 720 orders of the six lines are right
moving 3 to the front:  28 of 720 orders of the six lines are right
moving 1 to the front:  28 of 720 orders of the six lines are right
```

28 of 720 is one in 26. So whoever writes the six lines from memory and mixes them up will nearly always tear the list. The rule behind it takes two sentences. **Lines 1 and 2 read the node's own pointers, so they come before 3 and 4, which overwrite them. Lines 4 and 5 read `head.next`, so they come before 6.** The four extra orders for number 5 exist because it stands in front already: there some mistakes cancel each other out.

Mistakes that work for the first entry only are the reason why a test must touch the middle and both ends.

![Links of a thick chain, brown with rust, each one closed around the next](./figures/chain.jpg)

*Figure 11: To take one link out of a real chain you have to cut steel. A link in memory is only an address, written in a nanosecond, and nothing holds you back from writing a wrong one. Each link here is about 30 cm long. Photo: W.carter, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Very_rusty_chain.jpg). Scaled down.*

<a id="sm-17"></a>
## `SM-17` Two Callers in 924 Orders
<!-- Pointers | Gaspard's voice | Every way in which two hits can mix, and what's left of the line -->
Cyprian calls 3 and Gaspard calls 7. Each of the two runs the same six lines, on two processor cores at the same time. Which of the twelve steps comes first is up to chance. There are 12! / (6! × 6!) = 924 ways to mix them, and `orders.py` plays them all:

```text
$ python3 orders.py two
3 and 7 are called at once, 924 orders:
  399  somebody is missing from both ends
  252  a circle: a walk that never ends
  168  the two directions tell two stories
  105  right
```

Only 105 of 924 leave a whole line. The most common accident is that of Level 1: somebody is missing. It happens when the two simply take turns, line by line:

![The line after both calls. H points to 7, 7 to 5, 5 to 1. The box of 3 has arrows that lead to H and 5, but no arrow leads to it](./figures/lost.svg)
*Figure 12: Delphine's node holds two hands. Nobody holds hers. The map still leads to her, so `get(3)` works.*

```text
$ python3 orders.py later
3 and 7 at once, in turns   from the front [7, 5, 1]   3 still says: in front of me H and behind me 5
then 3 is called, alone    from the front [3, 5, 1]
then 5 is called, alone    from the front [5, 3, 1]
then 7 is called, alone    from the front [7, 5, 3, 1]
```

- **Ordinary calls carry the damage on.** The next `get(3)` runs alone and does everything right. But line 1 reads her old pointers, and line 1 for `H` and `5` throws out 7.
- **The last line looks whole again.** The call for 7 has brought 7 back, until then it was gone. A fault that comes and goes by itself is the kind that nobody finds in the evening.
- **A circle is worse**: 252 orders end so that a walk in one direction never arrives. Then a loop over the entries runs forever, and one processor core with it.
- **What this count leaves out**: each line counts as one step here. A real processor can stop in the middle of a line, and two cores can see each other's writes late. So the real number of bad orders is larger, not smaller. How such orders are counted and tried is the subject of [Race Conditions & Critical Sections](../../concurrency-basics/race-conditions-critical-sections/README.md).

<a id="sm-18"></a>
## `SM-18` Finding a Torn List
<!-- Pointers |  | One comparison that notices a wrong pointer, and why Linux makes it -->
A torn list makes no noise. But each hand can be checked by asking the other side: if 3 says "7 is in front of me", then 7 has to say "3 is behind me".

Linux keeps doubly linked lists in nearly every part of its kernel. Built with `CONFIG_DEBUG_LIST`, it asks this question before each removal, and reports a wrong answer like this (its comment names the reason: such an error means corrupted memory, "and possibly an exploit attempt"): [[8]](#r8)

```text
list_del corruption. prev->next should be ffff8881047c0a80, but was ffff8881047c0b00. (prev=ffff8881047c09c0)
```

(The text is the kernel's, the three addresses are made up.) In your own cache that's two lines at the start of `take_out`:

```python
assert node.prev.next is node, "the one in front doesn't hold me"
assert node.next.prev is node, "the one behind doesn't hold me"
```

Delphine in Figure 12 is caught by it at her next call: `H.next` is 7 and not 3. The check costs two reads of nodes that are written a moment later anyway. It doesn't prevent anything, but the program stops at the first torn hand and not three weeks later. And it doesn't see everything: a node that nobody calls again isn't checked.

<a id="me-19"></a>
## `ME-19` One Entry, Byte by Byte
<!-- Memory | Payload | What Delphine looks like in memory, before and after her call -->
This is number 3 in C, 40 bytes. The program places the head at address `100000000000`, the tail 40 (hexadecimal) behind it, then the nodes of 1, 3, 7 and 5. So the yellow hat is the address `1000000000c0`.

```text
$ python3 start.py entry.c
entry 3 before get(3)
1000000000c0  prev   00 01 00 00 00 10 00 00
              next   80 00 00 00 00 10 00 00
              key    03 00 00 00 00 00 00 00
              value  77 68 69 73 74 6c 65 73
                     00 00 00 00 00 00 00 00
entry 3 after get(3)
1000000000c0  prev   00 00 00 00 00 10 00 00   <- written
              next   40 01 00 00 00 10 00 00   <- written
              key    03 00 00 00 00 00 00 00
              value  77 68 69 73 74 6c 65 73
                     00 00 00 00 00 00 00 00
all pointers that get(3) has written, last 3 hex digits of each address
  H.next  140 -> 0c0
  1.prev  0c0 -> 100
  3.prev  100 -> 000
  3.next  080 -> 140
  7.next  0c0 -> 080
  5.prev  000 -> 0c0
```

- **`prev` before: `00 01 00 00 00 10 00 00`.** This processor stores the lowest byte first. Read from the back it's `100000000100`, the node of 7. After the call it's `100000000000`, the head.
- **`key`** is an 8-byte 3. **`value`** starts with `77 68 69 73`, the letters "whis".
- **16 of the node's 40 bytes were written**, the two pointers. Only 3 bytes got a new value, because the addresses lie close together. Four more pointers changed in four other nodes: H, 1, 7 and 5. That's the six again: `H.next` has taken the yellow hat, `0c0`.

So one hit writes to up to five nodes in five places of memory. For one thread that's a few nanoseconds if they're in the processor's cache. For several threads it's the heart of the problem.

<a id="me-20"></a>
## `ME-20` 1,000 Entries of 1 KB
<!-- Memory |  | What the cache really costs in three languages, and the 24 bytes that cost 232 -->
1,000 entries × (8 + 1,024) bytes are 1.03 MB. What do they take in a real program? Three programs have counted:

```text
$ python3 start.py bytes.cpp
a node with a value of 1,024 bytes: 1048 bytes of fields, malloc hands out 1280
a node with a value of 1,000 bytes: 1024 bytes of fields, malloc hands out 1024
the map: a table of 1009 places in 8192 bytes, and 32 bytes for each pair of key and pointer
per entry: 1280 + 32 + 8192 / 1,000 = 1320.2 bytes
```

```text
$ python3 start.py Bytes.java
Java 26
key (Long) 24, value (byte[1024]) 1,040, node with prev and next 32, table of 2,048 references 8,208
entry of a HashMap 32, entry of a LinkedHashMap 40
per entry by hand: 24 + 1,040 + 32 + 32 + 8,208 / 1,000 = 1,136.2 bytes
per entry with LinkedHashMap: 24 + 1,040 + 40 + 8,208 / 1,000 = 1,112.2 bytes
```

```text
$ python3 sizes.py
Python 3.15: key 28, value 1,057, node 64 bytes
our own cache     1,189 bytes per entry,  104 of them are neither key nor value
OrderedDict       1,174 bytes per entry,   89 of them are neither key nor value
lru_cache         1,183 bytes per entry,   98 of them are neither key nor value
```

![Bars for C++, Java and Python. Each has 1,032 bytes of key and value, and on top 288, 104 and 157 bytes](./figures/bytes.svg)
*Figure 13: Above the 1,032 raw bytes: headers of objects, the node, the entry in the map, and in C++ what `malloc` rounds up. Printed by bytes.cpp, Bytes.java and sizes.py. Python's 157 are 53 for the wrapping of key and value, and the 104 of the output.*

- **In Python and Java the order is cheap.** Two pointers are 16 bytes in Python and 8 in Java. The larger share is the wrapping: the header of each object, a key that's an object of its own, the entry in the map.
- **C++ pays the most here, and not for the list.** The node has 1,048 bytes of fields. The `malloc` of this Mac doesn't hand out blocks of that size, the next one has 1,280. The two pointers and the key pushed the node over 1,024 bytes, and that cost 232 bytes more. With values of 1,000 bytes the node fits exactly.
- **With small values it turns around.** An 8-byte value in Java still takes a key of 24, a node of 32, an entry of 32 and 8 for the table: 96 bytes around 8. [Memory per Entry](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md#ls-26) has the bill for maps alone.
- **One object can be both.** Java's `LinkedHashMap` puts the two pointers into the map's own entry: 40 bytes instead of 32 + 32. LevelDB does the same, its `LRUHandle` holds `next_hash` for the map and `next` and `prev` for the list. [[2]](#r2)

<a id="hi-21"></a>
## `HI-21` What a Hit Costs
<!-- Speed | In nanoseconds | The same cache by hand, from the library and in C, with one thread -->
The same 1,000 entries, asked 40,000 times for random keys that are all inside:

```text
$ python3 hit.py
Python 3.15, 1,000 entries, median of 15 rounds, the empty loop taken off
dict, no order kept                       28 ns
functools.lru_cache                       50 ns
OrderedDict, move_to_end                  83 ns
our cache, only finds                     71 ns
our cache, finds and moves               221 ns
our cache, a new entry pushes one out    411 ns
so the six pointers and three more calls: 150 ns
```

![Bars of nanoseconds per hit. dict and lru_cache are shortest, our cache is longest](./figures/hit.svg)
*Figure 14: The order costs 150 ns if Python moves the pointers, and little if C does it. Measured by hit.py.*

- **`lru_cache` does all we do, in C**: it finds, moves six pointers, and counts the hits as well. 50 ns against 221.
- **Our cache spends its time on Python, not on memory.** The part that only finds already takes 71 ns, although the map alone takes 28. The rest is the call of a method.
- **In Java** the same six lines, a lock included, take just under 20 ns: 52.9 million hits a second with one thread, in the table of the next topic.

So writing it yourself in Python makes sense if you need something that `lru_cache` can't do: deleting one key, a limit in bytes, a look inside.

<a id="th-22"></a>
## `TH-22` Reading Is Writing
<!-- Many Threads | One spoon | Why a read-write lock is useless here, and what one lock costs with ten threads -->
Gaspard only wants to look, and still he needs the spoon. That's the surprise of this data structure: **`get` changes six pointers, so to a lock each reader is a writer.** A read-write lock, which lets many readers in at once, brings nothing: all of them would need its writing side. Java's manual has a sentence for it: in an access-ordered map "merely querying the map with get is a structural modification". [[3]](#r3) And the wiki of RocksDB, Meta's database, says that the list "makes every cache read a likely write". [[9]](#r9)

What does that cost? `Threads.java` asks four designs, each with 1 to 10 threads. In the left half each thread does about 1 µs of other work between two hits, as a real program would. In the right half it does nothing but hits.

```text
$ python3 start.py Threads.java
Java 26, 1,000 entries, every read is a hit, millions of hits a second, median of 7 rounds
          about 1 us of other work between two hits          nothing but hits
threads   no cache  one lock  16 parts  written down (lost)  one lock  16 parts  own part each  written down (lost)
      1       1.05      1.03      1.02          1.03 ( 0 %)      52.9      28.4           25.9          55.1 ( 0 %)
      2       2.10      2.04      2.03          2.05 ( 4 %)       8.7      28.0           51.4          69.9 (43 %)
      4       4.21      4.04      4.03          4.05 (10 %)      25.1      30.1          102.9         121.0 (69 %)
      8       8.33      1.68      6.31          7.89 (33 %)      25.3      12.9          178.6         117.2 (81 %)
     10       9.92      1.72      6.04          8.89 (33 %)      25.5      12.0          201.6         123.2 (79 %)
```

![Four curves over 1 to 10 threads. Without a cache the work grows to nearly 10 million a second. With one lock it keeps up to four threads, and with eight it's lower than with two. 16 parts reach about 6, and hits that are written down nearly as many as the work alone](./figures/threads.svg)
*Figure 15: With 1 µs of work between two hits. One lock keeps up with four threads here, and with eight it does less than with two. Measured by Threads.java.*

- **Up to two threads one lock costs nothing.** Two do 2.04 million hits a second, twice as many as one.
- **With ten threads it's 1.72 million**, less than with two. One second divided by that number is more than half a microsecond per hit, although the hit itself takes about 0.02 µs. Nearly all of it is handing over the spoon: threads fall asleep and are woken. [Ten Threads, One Lock](../../synchronization-primitives/mutex/README.md#lc-20) takes that apart.
- **The row with four threads moves most.** On a quiet computer one lock kept up with them in both runs, at 4 million hits a second. In three runs beside other busy programs it managed only 1.6 to 2.6. So a lock that's just fast enough in a test can be too slow on the day when the computer has more to do. The other rows of this half stayed within a third.
- The next two topics are the two other curves.

A lock is needed in Python too, although its threads take turns. A thread can lose its turn between two of the six lines. [Break It](#by-32) shows how often.

<a id="th-23"></a>
## `TH-23` Sixteen Small Caches
<!-- Many Threads | One spoon per room | What 16 parts with a lock each bring, what they cost, and when they lose -->
Sixteen living rooms, each with its own line, its own board and its own spoon. The number on the shirt decides which room a child belongs to. Two callers only wait if they want the same room.

This is called *sharding* or *lock striping*. LevelDB does exactly this, with a fixed 16 parts: [[2]](#r2)

```cpp
static const int kNumShardBits = 4;
static const int kNumShards = 1 << kNumShardBits;
...
static uint32_t Shard(uint32_t hash) { return hash >> (32 - kNumShardBits); }
```

`hash >> 28` leaves the upper 4 of 32 bits, a number from 0 to 15. RocksDB takes up to 64 parts by default, and none smaller than 512 KB. [[9]](#r9)

With ten threads and 1 µs of work, 16 parts manage 6.04 million hits a second instead of 1.72. What about the hit rate? Each part now evicts the oldest **of its own room**, not of the whole house:

```text
$ python3 parts.py
parts   places in each   hits %
    1             1000     61.4
    4              250     61.4
   16               62     61.4
   64               15     61.3
  250                4     61.3
 1000                1     58.9

hits written down   hits %
           1 in 1     61.4
           1 in 2     60.1
          1 in 10     58.1
         1 in 100     57.1
             none     56.9

1,000 keys 0, 16, 32 ... in 16 parts: with key % 16 the fullest part gets 1,000, mixed 65
```

- **16 parts cost nothing measurable** in hits, even 250 parts with 4 places each lose only a tenth of a point here. With one place per part there's no order left, and LRU has become a plain table.
- **The hash must mix.** If all keys are multiples of 16 and the part is `key % 16`, all of them land in one part: 15 sixteenths of the cache stay empty. That's the last line of the output.
- **One popular key has one spoon.** If everybody asks for the same product, they all stand in front of the same room. The author of Caffeine names this as the reason why the benefit of splitting tends to be limited. [[10]](#r10)
- **The largest value** must now fit into a sixteenth of the cache.

**When it loses.** Look at the right half of the table in [Reading Is Writing](#th-22), where threads do nothing but hits:

![Four curves on a logarithmic axis for threads that do nothing but hits. One lock ends above 20 million, 16 parts below 15. 16 parts where each thread keeps to its own part, and hits that are written down, reach more than 100](./figures/hammer.svg)
*Figure 16: Nothing but hits. 16 parts fall behind one lock, unless each thread stays in its own part. Measured by Threads.java.*

With eight and ten threads, 16 parts now manage clearly less than a single lock. (This half of the table moves more from run to run than the left one. In C, with another kind of lock, a single lock fell from 72 to 9 million with eight threads, see [List, Lock & One Bit](../../../system-design/cache-operations/eviction-policies/README.md#un-12). So don't take these curves for a rule.) The control run beside it has the same code and the same 16 locks, but thread 1 only asks for keys of part 1, and so on. Then it reaches 201.6 million. So the locks aren't what's slow. It's that several cores **write to the same nodes and the same lock**, and each time the memory has to travel from core to core. Why a single lock does better than 16 in this extreme case, this run doesn't show. (The curve "written down" belongs to the next topic. It doesn't do all the work: with eight threads 81 % of its notes are thrown away.) A benchmark without other work would have told you to throw the 16 parts away. With 1 µs of work they're more than three times as fast.

<a id="th-24"></a>
## `TH-24` Write It Down, Replay Later
<!-- Many Threads | A pencil instead of the spoon | How reads get by without waiting, and why some may be lost -->
What if nobody has to dance at once? Each caller gets a slip of paper. They look at the board, see the trick, and only write "3" on the slip. When 16 numbers stand on it, they try to take the spoon. If it's free, they move all 16. If not, they **throw the slip away** and go on.

```mermaid
sequenceDiagram
    participant A as Thread A
    participant M as Map
    participant L as List and lock
    A->>M: get(3)
    M-->>A: "whistles", at once
    Note over A: writes 3 on<br/>its own slip
    Note over A: the slip holds<br/>16 notes now
    A->>L: is the lock free?
    alt free
        A->>L: move 16 nodes, one lock for all
    else taken
        Note over A: throws the slip away,<br/>doesn't wait
    end
```
*Figure 17: A hit never waits. The list learns about it later, or not at all.*

```java
        public byte[] get(Long key, int thread) {
            Node node = board.get(key);
            if (node == null) return null;
            Node[] mine = notes[thread];
            long[] count = counts[thread];
            mine[(int) count[0]++] = node;
            if (count[0] == 16) {
                if (lock.tryLock()) {
                    try { for (int i = 0; i < 16; i++) line.toFront(mine[i]); count[1] += 16; } finally { lock.unlock(); }
                } else count[2] += 16;
                count[0] = 0;
            }
            return node.value;
        }
```

- **It keeps up with the work**: 8.89 million hits a second with ten threads, where the work alone reaches 9.92.
- **And it loses 33 % of the notes.** Is that bad? The second table of `parts.py` says what missing notes cost: with every second hit written down the hit rate is 60.1 % instead of 61.4, with one in ten 58.1. (In the simulation single notes are missing, here whole slips of 16. So take it as an estimate.) A popular entry is asked for again soon, and then its note arrives.
- **What it needs**: a map that many threads can read at once, such as `ConcurrentHashMap`. And a rule for late notes: a slip may name an entry that has left the cache in the meantime. Whoever replays it has to notice, or a dead node comes back into the line. `Threads.java` evicts nothing, so it doesn't need that rule. A real cache does.
- **Only reads may be lost.** A `put` that never reaches the list would be an entry that can't be evicted.

Five ways to spare the list, side by side:

| Way | A hit does | The price | In use at |
|---|---|---|---|
| Move seldom | nothing, if it moved within the last minute | the order is a minute old | memcached up to 1.4 |
| Mark now, move later | sets a mark, a thread in the background moves entries between several lists | not exactly LRU any more | memcached from 1.5.0 on, [RC-28](#rc-28) |
| Write down and replay | one note | a few lost notes, more code | Caffeine |
| Only set a mark | one bit, no list to move | another policy, not LRU | [List, Lock & One Bit](../../../system-design/cache-operations/eviction-policies/README.md#un-12) |
| No list at all | write the time | eviction compares a few entries at random | Redis, [24 Bits per Key](../../../system-design/cache-operations/eviction-policies/README.md#un-14) |

<a id="th-25"></a>
## `TH-25` Borrowed Values
<!-- Many Threads | Out of the cache, still in use | Why a lock around get isn't enough in C and C++, and what LevelDB counts -->
Delphine is sent into the garden while somebody is still looking at her trick. At the party that's harmless. In C and C++ it's a crash.

`get` takes the lock, finds the entry, gives back a pointer to the value, and lets go of the lock. Now another thread evicts this entry and frees its memory. The first thread still holds the pointer and reads memory that belongs to somebody else by now. The lock was right at every moment, and it didn't help, because the value is used **after** it.

LevelDB therefore gives out a *handle* and counts. Each entry knows how many hold it, and the cache itself is one of them. `Lookup` adds one, and whoever has finished reading must call `Release`: [[2]](#r2)

```cpp
void LRUCache::Unref(LRUHandle* e) {
  assert(e->refs > 0);
  e->refs--;
  if (e->refs == 0) {  // Deallocate.
    assert(!e->in_cache);
    (*e->deleter)(e->key(), e->value);
    free(e);
  } else if (e->in_cache && e->refs == 1) {
    // No longer in use; move to lru_ list.
    LRU_Remove(e);
    LRU_Append(&lru_, e);
  }
}
```

- **Entries in use can't be evicted.** They stand in a second list, `in_use_`, and come back into the LRU list at the last `Release`. So if many entries are in use at once, the cache holds more than its limit allows.
- **Deleted or replaced, they live on for a while.** The key is off the board at once, and the cache gives back its own share. The memory is freed by whoever lets go last.
- **A forgotten `Release`** is a leak that no eviction ever clears.
- **In Java and Python** the garbage collector keeps a value alive as long as somebody holds it. Another problem remains: all callers get the *same* object. Whoever appends to a list from the cache changes it for everybody. So store things that can't change ([Immutable Objects](../../building-blocks/immutable-objects/README.md)), or hand out copies.

<a id="te-26"></a>
## `TE-26` Planted Mistakes
<!-- Tests | Who tests the test? | Ten typical mistakes, and how long a row of calls must be to see each -->
How do you know that the cache is right? You compare it with one that's so simple that it can't be wrong: a list that's searched from the front. That's step 1 of [Build your own](#by-31). Both get the same calls, and after each one they have to agree. But a test that finds nothing proves something only if it **would** find something. So here are ten mistakes that are easy to make:

```text
$ python3 mistakes.py
mistake                                           places  shortest row, looking inside                shortest row, only the answers
the one who leaves stays on the board                  2  put(1) put(2) put(3)                        put(1) put(2) put(3) get(1)
put on a known key doesn't move it                     2  put(1) put(2) put(1)                        put(1) put(2) put(1) put(3) get(1)
put on a known key makes a second node                 2  put(1) put(1)                               put(1) put(2) put(1) put(3) get(1)
one place too many                                     2  put(1) put(2) put(3)                        put(1) put(2) put(3) get(1)
get doesn't move                                       2  put(1) put(2) get(1)                        put(1) put(2) get(1) put(3) get(1)
step 2 is forgotten                                    2  put(1) put(2) put(1)                        put(1) put(2) put(1) put(3) get(1)
looks for a place before it looks for the key          2  put(1) put(2) put(2)                        put(1) put(2) put(2) get(1)
takes an empty value for a miss                        2  put(1) get(1)                               put(1) get(1)
makes room for a new key before it adds it             0  put(1)                                      put(1)
the last one with 1 or 2 places: not found in 9,330 rows each
a hit moves one place forward, not to the front: not found in 9,330 rows with 2 places,
    but at random call 27 with 4 places
```

- **Nine show themselves within three calls**, if the test looks inside and compares board and line. That's why the test tries all rows of up to 6 calls on 3 keys.
- **The tenth needs more places.** With 2 places, one step forward *is* the front, so no row on 2 places can find it. That's what the random calls on 4, 50 and 100 places are for.
- **A test that only compares answers needs up to five calls**, and has to ask for exactly the right key at the end. "I put three things in and got two out" finds only some of them.
- **And one mistake needs fewer.** The one in the last row of the table crashes a cache with 0 places, and is invisible with 1 or 2. Borders get a test of their own.
- **The empty value** is found because the test stores a `None` on purpose. With ordinary values nobody would have seen it.
- **What the test can't see**: a misunderstanding. If you think that `put` on a known key doesn't count as a use, both the cache and the simple list will say so. That's why `Lru.java` compares itself with a cache that somebody else wrote, `LinkedHashMap`, over 100,000 calls. And it runs with one thread, so it says nothing about two.

<a id="te-27"></a>
## `TE-27` The Leak With the Perfect Hit Rate
<!-- Tests | A fault that takes hours | What happens when nobody wipes the board, and why the graph looks wonderful -->
Winifred sends Thibault into the garden and forgets to wipe row 1. In the program that's one missing line, `del self.board[last.key]`. Here it runs beside the right cache, both with 1,000 places and the same 400,000 reads:

```text
$ python3 leak.py
            right cache                    the one that forgets the board
  reads     hits %  on board  in line      hits %  on board  in line
 50,000      60.9     1,000    1,000        81.1     9,430       50
100,000      61.6     1,000    1,000        92.5    13,176       51
150,000      60.9     1,000    1,000        95.6    15,395      106
200,000      61.0     1,000    1,000        97.1    16,861       67
250,000      61.4     1,000    1,000        98.1    17,808      123
300,000      61.6     1,000    1,000        98.8    18,429       90
350,000      61.3     1,000    1,000        99.1    18,866      119
400,000      61.9     1,000    1,000        99.4    19,161       30
```

![The number of entries on the board over 400,000 reads. The right cache stays at 1,000, the one that forgets climbs to 19,161, close to all 20,000 keys](./figures/leak.svg)
*Figure 18: The hit rate climbs to 99.4 %, because this cache never lets go of anything. Computed by leak.py.*

- **Everything looks better than before.** 99.4 % hits, no error, a database with nearly nothing to do.
- **The memory grows with the number of keys.** 19,161 entries × 1.2 KB are 23 MB instead of 1.2. With 20,000 keys it ends there. With keys that keep coming, such as session numbers, it ends when the memory is full, in the middle of some night.
- **The line has collapsed**: only 30 nodes are still in it. An entry that was sent away is still on the board. When it's called, `take_out` follows its old pointers and joins two nodes that aren't neighbors any more. Everybody between them is cut off.

**How to notice it**: report the size of the *map*, not the number that the program believes in, and raise an alarm when it's above the limit. And be suspicious of a hit rate that rises for hours without anybody having changed something.

<a id="rc-28"></a>
## `RC-28` memcached Replaces Its LRU
<!-- Real Cases | From one list to four | How a cache that everybody uses got rid of its waiting threads -->
memcached is a cache server that many programs share over the network. One of its developers, known as Dormando, told in October 2018 how its LRU was replaced. The new one is the default from version 1.5.0 on. [[11]](#r11)

**What people saw.** It was hard to make the server faster with more than 8 threads. Fetching hundreds of entries in one go caused bursts of waiting, uneven answer times and extra processor load. And expired entries stayed in memory until somebody asked for them or they reached the end.

**What happened inside.** In 1.4.x and earlier it was the list of this page, with a head and a tail. Each hit took the lock and moved the entry, which the article calls "bumping". Early on they had added a rule: at most one bump in 60 seconds per entry. But a user who comes back after a break asks for hundreds of entries whose last bump is long ago, and then all of them move.

**What was changed.** Each list was split into four with a lock of its own, and a thread in the background does the moving:

```mermaid
flowchart LR
    N["new entry"] --> H["HOT<br/>nobody is moved"]
    H -- "asked for twice" --> W["WARM<br/>only the last one<br/>is moved to the front"]
    H -- "not" --> C["COLD<br/>its end is evicted"]
    W -- "not asked for again" --> C
    C -- "asked for again:<br/>noted, moved later" --> W
```
*Figure 19: The path of an entry in the new memcached. The fourth list, TEMP, is for entries with very short lives and is off by default.*

In HOT no hit moves anything. In WARM an entry is only looked at when it has reached the end. In COLD a hit puts a note into a queue for the background thread, and if the queue is full, the note is dropped. The article reports nearly linear growth up to 48 cores for loads that mostly read, "once optimizations were made".

*In the language of the party: nobody runs to the front any more when they're called. They get a dot on the shirt, and Winifred looks at it when they arrive at the end.*

<a id="rc-29"></a>
## `RC-29` Caffeine Writes Reads Down
<!-- Real Cases |  | How a Java library made the list invisible to its readers -->
Caffeine is a cache library for Java by Ben Manes. His article "Design of a Modern Cache" and the project's notes describe how it keeps its lists without letting readers wait. [[10]](#r10)[[12]](#r12)

**What people saw.** The usual ways out all had a flaw, he writes: one lock is a bottleneck, splitting helps little when some entries are very popular, and giving up the list means choosing victims at random or in order of arrival.

**The idea** comes from databases, which write changes into a log first and apply them later. A read is noted in a ring of 16 places, [[13]](#r13) and which ring it is depends on the **thread**, not on the key. So a popular product doesn't bring all threads to the same place. When threads collide at a ring, more rings are added. When a ring is full, somebody tries to take the lock and replays the notes. If the lock is taken, they simply go on.

**What it gives up.** Notes can be lost while a ring is full, and the caller gets the value all the same. Writes go through a queue of their own that never loses anything. Since notes can arrive late or in the wrong order, each entry has a state: *alive* (in map and list), *retired* (gone from the map, not yet from the list) and *dead* (gone from both).

**What came out**, by the author's own measurement: reads grow linearly with the number of processors, at about 33 % of what the map alone could do. Writes lose 10 %.

*In the language of the party: everybody has a slip of paper. The line is a little late, and nobody waits to look.*

<a id="rc-30"></a>
## `RC-30` Python's lru_cache Loses a Place (2019)
<!-- Real Cases |  | How a function that calls itself took one place out of the cache for good -->
On 19 January 2019 Raymond Hettinger, who works on Python itself, opened a report about the C version of `lru_cache`: board and line could disagree. [[14]](#r14)

**What could be seen**: nearly nothing. The report says itself that the code "likely doesn't fail in any spectacular way". A cache with 10 places suddenly held 9 entries and never got back to 10.

**What happened inside.** On a miss `lru_cache` calls your function. That takes time, and in that time the function can ask the same cache for the **same key**, or another thread can.

1. The cache is full. `f(20)` isn't in it, so the function is called.
2. The function asks for `f(20)` itself. Still not there. The inner call finishes first and stores 20 in a node.
3. The outer call comes back and stores 20 as well, in a **second** node. The board now points to the second one.
4. The first node is still in the line, but no row of the board leads to it. The report calls it an orphan.

![The line with two nodes that both carry key 20. The map points to the newer one only](./figures/orphan.svg)
*Figure 20: Two nodes for one key. The older one takes up a place that nobody can use.*

5. The older node reaches the end first. The cache deletes row 20 of the board, but that row belongs to the newer node. The older one is used again for a new key, and now the newer one is the orphan.
6. One call later that node reaches the end. There's no row 20 any more. The old code threw the node away and returned, without storing the new result. The mark "full" stayed set, so no new node was ever made for the lost one. [[15]](#r15)

`case.py` rebuilds the old code from 3.7.2 with the nodes of this page and runs the example from the report:

```text
$ python3 case.py
(entries on the board, nodes in the line)      full      after f(20)   1,000 calls later
as in 3.7.2                                  (10, 10)    (9, 10)       (9, 9)
looks again                                  (10, 10)    (10, 10)      (10, 10)
lru_cache of this Python, currsize           10          10            10
```

**The cause** is a gap between looking and storing, with a stranger's function in between. **What was changed**: after the function returns, the cache looks once more whether the key has come in meanwhile. If so, it only hands back the result. And whether it's full is now counted each time and no longer remembered in a mark. [[1]](#r1) The repair is in Python 3.7.3. [[16]](#r16) Our `put` had this right from the start, because it looks for the key itself and never relies on an earlier `get`.

*In the language of the party: Petronella was fetched from the garden twice, stood in the line twice, and the board knew only one of her.*

# Build your own
Five small files in Python, each about 20 to 60 lines, and one in Java. Everything runs from Python 3.9 on. Go into the folder `build/` first.

<a id="by-31"></a>
## `BY-31` Cache in Five Steps
<!-- Build Your Own | From a slow list to sixteen rooms | What to type, and what each step can do -->
**Step 1: slow, and obviously right.** The whole party in one Python list. It's searched from the front, so it's far too slow for 1,000 entries. But you can see that it's right, and that's why it comes back in step 4 as the judge.

```python
# Step 1: the whole party in one list, searched from the front. Slow, and easy to believe. Run: python3 step1.py
class SlowCache:
    def __init__(self, places):
        self.places = places
        self.line = []                              # front first, each entry is (number, trick)

    def get(self, key, default=None):
        for entry in self.line:
            if entry[0] == key:
                self.line.remove(entry)
                self.line.insert(0, entry)          # whoever is called goes to the front
                return entry[1]
        return default

    def put(self, key, value):
        self.line = [entry for entry in self.line if entry[0] != key]
        self.line.insert(0, (key, value))
        del self.line[self.places:]                 # whoever has no place leaves at the end


if __name__ == "__main__":
    party = SlowCache(4)
    for number, trick in [(1, "cartwheel"), (3, "whistles"), (7, "handstand"), (5, "juggles")]:
        party.put(number, trick)
    print("in line ", [number for number, trick in party.line])
    print("call 3  ", party.get(3), [number for number, trick in party.line])
    party.put(8, "yodels")
    print("8 joins ", [number for number, trick in party.line])
    print("call 1  ", party.get(1, "not in the room"))
```

```text
$ python3 step1.py
in line  [5, 7, 3, 1]
call 3   whistles [3, 5, 7, 1]
8 joins  [8, 3, 5, 7]
call 1   not in the room
```

**Step 2: hands.** Nodes and a line with a head and a tail. `keys` can walk in both directions, because each direction can be wrong alone.

```python
# Step 2: a line in which everybody holds two hands. Leaving and joining cost six steps. Run: python3 step2.py
class Node:
    __slots__ = ("key", "value", "prev", "next")    # prev: the hand toward the front, next: toward the end

    def __init__(self, key=None, value=None):
        self.key, self.value, self.prev, self.next = key, value, None, None


class Line:
    def __init__(self):
        self.head, self.tail = Node("head"), Node("tail")   # Cyprian and Winifred: they never leave
        self.head.next, self.tail.prev = self.tail, self.head

    def take_out(self, node):
        node.prev.next = node.next                  # 1  the one in front takes the hand of the one behind
        node.next.prev = node.prev                  # 2  and the other way round

    def put_in_front(self, node):
        node.prev = self.head                       # 3
        node.next = self.head.next                  # 4
        self.head.next.prev = node                  # 5
        self.head.next = node                       # 6

    def keys(self, way="next"):
        node = getattr(self.head if way == "next" else self.tail, way)
        while node is not self.head and node is not self.tail:
            yield node.key
            node = getattr(node, way)


if __name__ == "__main__":
    line, dancer = Line(), {}
    for number in (1, 3, 7, 5):
        dancer[number] = Node(number)
        line.put_in_front(dancer[number])
    print("front to end", list(line.keys()), "  end to front", list(line.keys("prev")))
    line.take_out(dancer[3])
    print("3 let go    ", list(line.keys()), "     end to front", list(line.keys("prev")))
    line.put_in_front(dancer[3])
    print("3 in front  ", list(line.keys()), "  end to front", list(line.keys("prev")))
```

```text
$ python3 step2.py
front to end [5, 7, 3, 1]   end to front [1, 3, 7, 5]
3 let go     [5, 7, 1]      end to front [1, 7, 5]
3 in front   [3, 5, 7, 1]   end to front [1, 7, 5, 3]
```

**Step 3: the board.** This is the cache. Read it once more with the promise in mind: which line changes the map, and which line right beside it changes the list?

```python
# Step 3: the board finds, the line remembers the order. This is the LRU cache. Run: python3 step3.py
from step2 import Line, Node


class LRUCache:
    def __init__(self, places):
        if places < 0:
            raise ValueError("a cache can't have fewer than 0 places")
        self.places, self.board, self.line = places, {}, Line()     # board: number -> node

    def get(self, key, default=None):
        node = self.board.get(key)
        if node is None:
            return default
        self.move_to_front(node)
        return node.value

    def put(self, key, value):
        node = self.board.get(key)
        if node is not None:                        # known already: new trick, and to the front
            node.value = value
            self.move_to_front(node)
            return
        node = self.board[key] = Node(key, value)
        self.line.put_in_front(node)
        if len(self.board) > self.places:
            self.evict()

    def move_to_front(self, node):
        self.line.take_out(node)
        self.line.put_in_front(node)

    def evict(self):
        last = self.line.tail.prev
        self.line.take_out(last)
        del self.board[last.key]                    # that's why a node knows its own key


if __name__ == "__main__":
    party = LRUCache(4)
    for number, trick in [(1, "cartwheel"), (3, "whistles"), (7, "handstand"), (5, "juggles")]:
        party.put(number, trick)
    print("in line ", list(party.line.keys()), " on the board", sorted(party.board))
    print("call 3  ", party.get(3), list(party.line.keys()))
    party.put(8, "yodels")
    print("8 joins ", list(party.line.keys()), " on the board", sorted(party.board))
    print("call 1  ", party.get(1, "not in the room"))
```

```text
$ python3 step3.py
in line  [5, 7, 3, 1]  on the board [1, 3, 5, 7]
call 3   whistles [3, 5, 7, 1]
8 joins  [8, 3, 5, 7]  on the board [3, 5, 7, 8]
call 1   not in the room
```

The four lines are the same as in step 1. That's no proof yet.

**Step 4: the proof.** All rows of up to 6 calls on 3 keys, one after the other, and then 100,000 random calls. This file is longer, so open [step4.py](build/step4.py) instead of typing it. Its heart are two functions. `same` compares the two caches, inside as well, and `play` gives both the same calls:

```python
def same(fast, slow):
    """Do board and line hold the same entries, in the same order from both ends, as the slow list says?"""
    want = [key for key, value in slow.line]
    line = list(itertools.islice(fast.line.keys(), len(want) + 1))      # islice: a circle must not hang the test
    back = list(itertools.islice(fast.line.keys("prev"), len(want) + 1))
    return (line == want and back == want[::-1] and set(fast.board) == set(want)
            and all(fast.board[key].key == key and fast.board[key].value == value for key, value in slow.line))


def play(make, places, calls, look="every"):
    """Gives the number of the first call after which something is wrong, or None. look: every, last or never."""
    fast, slow = make(places), SlowCache(places)
    try:
        for number, (what, key) in enumerate(calls, 1):
            if what == "get":
                if fast.get(key, MISS) is not slow.get(key, MISS):
                    return number
            else:
                value = None if number == 1 else number     # the first value is None: a cache may hold that too
                fast.put(key, value)
                slow.put(key, value)
            if (look == "every" or look == "last" and number == len(calls)) and not same(fast, slow):
                return number
    except (AttributeError, KeyError):              # the cache itself crashed
        return number
    return None
```

The rest makes the rows with `itertools.product`. It takes one to three seconds.

```text
$ python3 step4.py
 55,986 rows of up to 6 calls, 3 keys, 2 places: first wrong row None
  9,330 rows of up to 5 calls, 3 keys, 1 places: first wrong row None
  9,330 rows of up to 5 calls, 3 keys, 0 places: first wrong row None
 70,000 random calls, 9 keys, 4 places: first wrong call None
 20,000 random calls, 80 keys, 50 places: first wrong call None
 10,000 random calls, 400 keys, 100 places: first wrong call None
```

By hand: 6 different calls (`put` and `get` for 3 keys), so 6 + 6² + ... + 6⁶ = 55,986 rows.

**Step 5: the spoon, and several rooms.** `LockedCache` puts a lock around every call. `PartedCache` holds several of them and picks one by the key. `hash(key)` makes a whole number out of any key. The multiplication by a large odd number stirs it, so that neighbors such as 16, 32 and 48 land far apart. `>> 64` keeps only the upper part of the result: with 4 parts a number from 0 to 3.

```python
# Step 5: one caller at a time, and then several small caches with a lock each. Run: python3 step5.py
import threading
from step3 import LRUCache


class LockedCache:
    def __init__(self, places):
        self.lock, self.cache = threading.Lock(), LRUCache(places)

    def get(self, key, default=None):
        with self.lock:                             # reading needs it too: get writes six pointers
            return self.cache.get(key, default)

    def put(self, key, value):
        with self.lock:
            self.cache.put(key, value)


class PartedCache:
    def __init__(self, places, parts=4):
        if parts < 1 or places < parts:
            raise ValueError("every part needs at least one place")
        self.parts = [LockedCache(places // parts + (n < places % parts)) for n in range(parts)]

    def part(self, key):
        mixed = hash(key) * 0x9E3779B97F4A7C15 & 0xFFFFFFFFFFFFFFFF     # similar keys go to different parts
        return self.parts[mixed * len(self.parts) >> 64]

    def get(self, key, default=None):
        return self.part(key).get(key, default)

    def put(self, key, value):
        self.part(key).put(key, value)


def check(cache):
    ahead, back = list(cache.line.keys()), list(cache.line.keys("prev"))
    assert ahead == back[::-1] and set(ahead) == set(cache.board) and len(ahead) <= cache.places
    return len(ahead)


if __name__ == "__main__":
    for cache in (LockedCache(100), PartedCache(100, 4)):
        wrong = []

        def caller(first):
            for n in range(20_000):
                key = (first + n * n) % 300
                if cache.get(key, key * 2) != key * 2:
                    wrong.append(key)
                cache.put(key, key * 2)

        callers = [threading.Thread(target=caller, args=(n * 37,)) for n in range(8)]
        for thread in callers:
            thread.start()
        for thread in callers:
            thread.join()
        inside = [part.cache for part in getattr(cache, "parts", [cache])]
        print(f"{type(cache).__name__}: 320,000 calls from 8 threads, wrong answers {len(wrong)}, entries {[check(c) for c in inside]}")
```

```text
$ python3 step5.py
LockedCache: 320,000 calls from 8 threads, wrong answers 0, entries [100]
PartedCache: 320,000 calls from 8 threads, wrong answers 0, entries [25, 25, 25, 25]
```

100 entries in 4 parts of 25. In Python the parts bring no speed as long as only one thread at a time runs Python code. They're here to show how it's done.

**The same in Java.** [Lru.java](build/Lru.java) is step 3 in another language. Its core is this:

```java
    V get(K key) {                                  // null means a miss, so put refuses null as a value
        Node<K, V> node = board.get(key);
        if (node == null) return null;
        takeOut(node);
        putInFront(node);
        return node.value;
    }

    void put(K key, V value) {
        Objects.requireNonNull(value);
        Node<K, V> node = board.get(key);
        if (node != null) {
            takeOut(node);
        } else {
            node = new Node<>();
            node.key = key;
            board.put(key, node);
        }
        node.value = value;
        putInFront(node);
        if (board.size() > places) {
            Node<K, V> last = tail.prev;
            takeOut(last);
            board.remove(last.key);
        }
    }
```

It's started from one folder up, where `start.py` lies:

```text
$ python3 start.py build/Lru.java
mine, front first          [5, 7, 3, 1]   LinkedHashMap, oldest first [1, 3, 7, 5]
call 3: whistles           [3, 5, 7, 1]                                [1, 7, 5, 3]
8 joins                    [8, 3, 5, 7]                                [7, 5, 3, 8]
100,000 random calls: the same answers and the same order after each one
a loop over the keys of LinkedHashMap that calls get: ConcurrentModificationException
```

The last line is the surprise from [Ready-Made Caches](#us-10): each `get` changes the order through which the loop is walking.

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | Take the spoon away and look what's left of the line -->
**Without a lock.** [nolock.py](build/nolock.py) lets eight threads loose on the cache of step 3, ten times, and checks the line afterwards:

```text
$ python3 nolock.py
Python 3.9, no lock. A torn line in at least half of the 10 runs: yes
```

That's Python 3.9, where nine or all ten runs were torn each time (`python3 nolock.py count` prints the number). With Python 3.15 on the same computer it said "no" in each of seven tries: fewer than half of the runs were torn, and once not a single one. The program is equally wrong in both. **A test that ran well ten times says nothing about a missing lock.** That's why `orders.py` tries all orders and doesn't wait for a bad one.

**Mix two callers yourself.** Go one folder up. `A` is Cyprian's 3 and `B` is Gaspard's 7, and each letter is one of the six lines. Find an order that ends in a circle:

```text
$ python3 orders.py one BAAAAAABBBBB
...
from the front [7, 3, 5, 3, 5, 3, 5, 3, 5] False   from the end [1, 5, 3, 7] True
```

The numbers behind `from the front` are the dancers that a walk meets, and `False` means that it never arrived at the other end.

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Three extensions, from easy to hard, with answers that run -->
**1. On paper.** A cache with 2 places gets `put(1)`, `put(2)`, `get(1)`, `put(3)`, `get(2)`, `put(1)`, `put(4)`. Who's in it at the end, and which call was a miss?

<details><summary>Answer</summary>

After `put(1)`, `put(2)` the line is 2, 1. `get(1)` makes it 1, 2. `put(3)` pushes out 2: 3, 1. `get(2)` is the miss, and changes nothing. `put(1)` moves the 1: 1, 3. `put(4)` pushes out 3: **4, 1**. If you had 4, 3, you forgot that `put` on a known key is a use.

</details>

**2. Delete.** Add `delete(key)` that returns whether the key was there. Test it with all rows of up to 6 calls.

<details><summary>Answer</summary>

Off the board first, then out of the line. The two empty nodes make a special case for "the last one" unnecessary.

```python
class Deleting(LRUCache):
    def delete(self, key):
        node = self.board.pop(key, None)            # off the board first, then out of the line
        if node is None:
            return False
        self.line.take_out(node)
        return True
```

```text
$ python3 ex2.py
55,986 rows of put, get and delete: all right
```

The whole test is in [ex2.py](build/ex2.py).

</details>

**3. Bytes instead of places.** Give the cache a limit in bytes. What do you do with a value that's larger than the whole cache, and what if it's a new value for a known key?

<details><summary>Answer</summary>

The old value goes out first in any case. Then a giant is refused, and otherwise entries are evicted in a loop until the new one fits. `evict` has to take off the weight as well, or the loop never ends well.

```python
# Exercise 3: the limit counts bytes, not entries. Run: python3 ex3.py
from step3 import LRUCache


class WeighedCache(LRUCache):
    def __init__(self, limit, weigh=len):
        super().__init__(limit)                     # places now means bytes
        self.weigh, self.used = weigh, 0

    def put(self, key, value):
        weight = self.weigh(value)
        if key in self.board:                       # the old value goes in any case, or get would bring it back
            node = self.board.pop(key)
            self.line.take_out(node)
            self.used -= self.weigh(node.value)
        if weight > self.places:                    # too large even for an empty cache
            return False
        while self.used + weight > self.places:
            self.evict()
        self.places, places = float("inf"), self.places
        super().put(key, value)                     # the parent may not evict: it would count entries
        self.places = places
        self.used += weight
        return True

    def evict(self):
        self.used -= self.weigh(self.line.tail.prev.value)
        super().evict()
```

```text
$ python3 ex3.py
a 40, b 30, c 30       ['c', 'b', 'a'] 100 bytes
d 60 pushes out two    ['d', 'c'] 90 bytes
e 101 is refused       False ['d', 'c'] 90 bytes
d becomes too large    False ['c'] 30 bytes
```

The last line is the trap: `d` got a value that's too large. Keeping the old one would mean that `get("d")` returns something that isn't true any more.

</details>

The programs behind the tables of Level 2 and 3 are [orders.py](orders.py), [parts.py](parts.py), [leak.py](leak.py), [case.py](case.py), [hit.py](hit.py), [sizes.py](sizes.py) and [mistakes.py](build/mistakes.py). [start.py](start.py) starts those in other languages: [Threads.java](Threads.java), [Bytes.java](Bytes.java), [bytes.cpp](bytes.cpp) and [entry.c](entry.c).

# Reference
To look things up.

<a id="rf-34"></a>
## `RF-34` What People Get Wrong
<!-- Reference | Look it up | Ten sentences that sound right -->
| What people say | What's right |
|---|---|
| "A read doesn't change anything." | In this cache each hit writes six pointers. That's why it needs the lock. [TH-22](#th-22) |
| "Then I take a read-write lock." | All readers would need its writing side. [TH-22](#th-22) |
| "The entry moves to the front." | It stays where it is in memory. Only pointers change. [SM-15](#sm-15) |
| "The map finds the key, so the node needn't store it." | Eviction starts from the node and has to delete its key. [MA-09](#ma-09) |
| "The hit rate is at 99 %, the cache is fine." | Perhaps it has stopped evicting. Look at the size of the map. [TE-27](#te-27) |
| "Full? Then first throw one out." | Not before you know that the key is new, and never in a cache with 0 places. [MA-06](#ma-06) |
| "More parts are always faster." | Not for one popular key: everybody stands in front of the same part. [TH-23](#th-23) |
| "Splitting the cache costs hits." | 16 parts of 62 places cost nothing measurable here. One place per part does. [TH-23](#th-23) |
| "Python has a global lock, so I need none." | A thread can lose its turn between two of the six lines. [BY-32](#by-32) |
| "Redis and memcached are LRU caches." | Redis compares a few random keys, memcached has four lists. Both spare themselves the move at each hit. [TH-24](#th-24) |

<a id="rf-35"></a>
## `RF-35` Formulas & Glossary
<!-- Reference |  | The sums of this page, and its words after Level 1 -->
| Question | Formula | Here |
|---|---|---|
| Mean time of a read | *h* × hit + (1 − *h*) × miss | 0.95 × 0.2 µs + 0.05 × 1,500 µs = 75.2 µs |
| Questions to the database | (1 − *h*) × reads | from 95 to 90 % they double |
| Orders of two callers with *n* steps each | (2*n*)! / (*n*! × *n*!) | *n* = 6: 924 |
| Rows of up to *L* calls, *c* kinds of call | *c* + *c*² + ... + *c*^*L* | *c* = 6, *L* = 6: 55,986 |
| Bytes per entry | key + value + node + map entry + table / entries | Java: 24 + 1,040 + 32 + 32 + 8.2 = 1,136.2 |
| Places per part | entries / parts | 1,000 / 16 = 62 or 63 |

| Word | Meaning |
|---|---|
| **Access order** | order by last use, as opposed to insertion order |
| **Bump** | memcached's word for moving an entry to the front |
| **Core** | a part of the processor that computes on its own. Several can work at once |
| **Doubly linked list** | each node knows the one before and the one behind it |
| **Invariant** | a sentence that has to be true after each call: "both hold the same entries" |
| **Model test** | the same calls to a fast program and a simple one, and a comparison after each |
| **Orphan** | a node in the list that the map doesn't know |
| **Ring buffer** | a fixed row of places that's written from the start again when it's full |
| **Sentinel** | an empty node at the end of a list, so that every real node has two neighbors |
| **Shard, part** | one of several small caches, chosen by the key |
| **Thread** | one of several strands of a program that run at the same time and share its memory |
| **Weight, charge** | what an entry counts toward the limit, mostly its bytes |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | CPython 3.15.0, `Modules/_functoolsmodule.c`, `lru_list_elem` and `bounded_lru_cache` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Modules/_functoolsmodule.c) | `read` |
| <a id="r2"></a>2 | LevelDB 1.23, `util/cache.cc` [link](https://raw.githubusercontent.com/google/leveldb/1.23/util/cache.cc) | `read` |
| <a id="r3"></a>3 | Java SE 26, `java.util.LinkedHashMap` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/LinkedHashMap.html) | `read` |
| <a id="r4"></a>4 | Python 3.15 documentation, `functools` [link](https://docs.python.org/3/library/functools.html) | `read` |
| <a id="r5"></a>5 | Python 3.15 documentation, Programming FAQ, "How do I cache method calls?" [link](https://docs.python.org/3/faq/programming.html) | `read` |
| <a id="r6"></a>6 | Android 14, `android.util.LruCache` [link](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-14.0.0_r1/core/java/android/util/LruCache.java) | `read` |
| <a id="r7"></a>7 | OpenJDK, JEP 534: Compact Object Headers by Default, release 27 [link](https://openjdk.org/jeps/534) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `lib/list_debug.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/lib/list_debug.c) | `read` |
| <a id="r9"></a>9 | RocksDB Wiki, "Block Cache", opened on 31 December 2026 [link](https://github.com/facebook/rocksdb/wiki/Block-Cache) | `read` |
| <a id="r10"></a>10 | Ben Manes, "Design of a Modern Cache", High Scalability, 2016 [link](https://highscalability.com/design-of-a-modern-cache/) | `read` |
| <a id="r11"></a>11 | Dormando, "Replacing the cache replacement algorithm in memcached", 15 October 2018 [link](https://memcached.org/blog/modern-lru/) | `read` |
| <a id="r12"></a>12 | Caffeine Wiki, "Design", opened on 31 December 2026 [link](https://github.com/ben-manes/caffeine/wiki/Design) | `read` |
| <a id="r13"></a>13 | Caffeine 3.2.3, `BoundedBuffer.java` [link](https://raw.githubusercontent.com/ben-manes/caffeine/v3.2.3/caffeine/src/main/java/com/github/benmanes/caffeine/cache/BoundedBuffer.java) | `read` |
| <a id="r14"></a>14 | Python issue 35780, "Recheck logic in the C version of the lru_cache()", 19 January 2019 [link](https://bugs.python.org/issue35780) | `read` |
| <a id="r15"></a>15 | CPython 3.7.2, `Modules/_functoolsmodule.c`, `bounded_lru_cache_wrapper` [link](https://raw.githubusercontent.com/python/cpython/v3.7.2/Modules/_functoolsmodule.c) | `read` |
| <a id="r16"></a>16 | CPython 3.7.3, `Misc/NEWS.d/3.7.3rc1.rst` [link](https://raw.githubusercontent.com/python/cpython/v3.7.3/Misc/NEWS.d/3.7.3rc1.rst) | `read` |
