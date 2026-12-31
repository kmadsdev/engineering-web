<!-- HP-05.51 | deep | M -->
# Iterator
`HP-05.51` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns · about 53 minutes

An iterator walks through a collection and remembers where it is, so that you can ask it for the next thing, and the next. Every loop over a list, every search result that loads piece by piece and every export of a large table has one. After this page you can explain at dinner why a teacher counts 29 children on a bus with 28, choose between four ways to walk through something that changes meanwhile, open a paused walk and read its place, and build walks over lists and trees yourself.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Composite](../../structural-patterns/composite/README.md), [Visitor](../visitor/README.md), [Pagination](../../../apis-backend/contract-design/pagination/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Counting a School Bus</a></td><td>Why a careful teacher counts 29 children, then 27, and there are 28</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Ways to Count Right</a></td><td>What a teacher can do about children who move, and what each way costs</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Iterator</a></td><td>The same walk inside a computer, its eight words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 12 minutes</td></tr>
    <!-- Iterator Protocol -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Iterator Protocol</h3>
    <h8>Who asks whom</h8></td>
    <td nowrap><code>IP-04</code></td><td><a href="#ip-04">For Loops & next</a></td><td>What a for loop really does, in five languages</td></tr>
    <tr><td nowrap><code>IP-05</code></td><td><a href="#ip-05">Iterable vs Iterator</a></td><td>Why the second loop over the same thing sometimes finds nothing</td></tr>
    <tr><td nowrap><code>IP-06</code></td><td><a href="#ip-06">Generators</a></td><td>How a function can pause in the middle and hand out one value at a time</td></tr>
    <tr><td nowrap><code>IP-07</code></td><td><a href="#ip-07">Lazy Pipelines</a></td><td>How to find three names without touching the other 1,497</td></tr>
    <tr><td nowrap><code>IP-08</code></td><td><a href="#ip-08">Internal vs External Iteration</a></td><td>Who sets the pace: you, or the collection</td></tr>
    <!-- Changing Collections -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Changing Collections</h3>
    <h8>What may happen meanwhile</h8></td>
    <td nowrap><code>CH-09</code></td><td><a href="#ch-09">Deleting While Iterating</a></td><td>Why Mona stays on the list although everybody with M should go</td></tr>
    <tr><td nowrap><code>CH-10</code></td><td><a href="#ch-10">Fail-Fast, Snapshot & Weakly Consistent</a></td><td>Which of Benedikta's four ways fits, and when each one loses</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 23 minutes</td></tr>
    <!-- Place of a Walk -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Place of a Walk</h3>
    <h8>What it's made of</h8></td>
    <td nowrap><code>PL-11</code></td><td><a href="#pl-11">Place as a Border</a></td><td>How one departure and one arrival leave the total right and two names wrong</td></tr>
    <tr><td nowrap><code>PL-12</code></td><td><a href="#pl-12">list_iterator</a></td><td>The 48 bytes of a list walk, and what other walks add to them</td></tr>
    <tr><td nowrap><code>PL-13</code></td><td><a href="#pl-13">Generator Frame</a></td><td>What's inside a function that sleeps between two values</td></tr>
    <tr><td nowrap><code>PL-14</code></td><td><a href="#pl-14">Tree Iterators</a></td><td>Why a place in a tree is a whole stack of nodes</td></tr>
    <!-- Language Rules -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Language Rules</h3>
    <h8>One task, 14 loops</h8></td>
    <td nowrap><code>LR-15</code></td><td><a href="#lr-15">Same Loop in Three Languages</a></td><td>What Python, Java and JavaScript do when a loop deletes from what it walks through</td></tr>
    <!-- Cost of a Walk -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Cost of a Walk</h3>
    <h8>Time, memory, open things</h8></td>
    <td nowrap><code>CO-16</code></td><td><a href="#co-16">Cost per Generator</a></td><td>What six generators in a row cost, and when bundles help</td></tr>
    <tr><td nowrap><code>CO-17</code></td><td><a href="#co-17">Unclosed Iterators</a></td><td>What stays open when a loop leaves in the middle</td></tr>
    <tr><td nowrap><code>CO-18</code></td><td><a href="#co-18">Export by Position and by Key</a></td><td>An export with the right number of rows, one missing and one doubled</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Where it went wrong</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Halloween Problem, 1976</a></td><td>A statement that should give ten percent once, and gave it again and again</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Meteor Galaxy on MongoDB, 2016</a></td><td>Containers that disappeared from a query for a moment, though they were running</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Kafka Streams: 20 GB From One Lambda, 2023</a></td><td>Four servers with the same data, and one needs five times the disk</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>About 40 minutes</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Four Walks in Four Steps</a></td><td>From one number to a walk that no change can confuse</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It & Exercises</a></td><td>Two ways to fool the best walk, and three tools that you can use tomorrow</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Formulas & Glossary</a></td><td>The sums of this page in one place, and its words</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A school trip, a bus and a teacher who counts. No computer needed.

<a id="id-01"></a>
## `ID-01` Counting a School Bus
<!-- The Idea | A scene | Why a careful teacher counts 29 children, then 27, and there are 28 -->
Before the bus leaves, Benedikta has to know that everybody is on it. The class has 28 children, the bus has 40 seats. She walks along the aisle from the front to the back, one child per second, and counts.

![The inside of an empty city bus, seen from the back. A narrow aisle runs forward between rows of blue seats](./figures/bus-interior.jpg)

*Figure 1: One aisle, and seats on both sides whose backs hide whoever sits low. Whoever counts here has to walk. Photo: Grendelkhan, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:VTA_bus_9901_interior_looking_forward.jpg). Scaled down.*

She gets 29. She starts again from the front and gets 27. Everybody was on the bus the whole time, and she didn't miscount.

![Four pictures. Benedikta has counted seats 1 to 16. Valentin moves from seat 5 to seat 33 and is counted again, which makes 29. In the second count Mirja moves from seat 26 to seat 5 and isn't counted, which makes 27](./figures/counts.svg)

*Figure 2: Two children change seats, one in each count. Neither of them does anything wrong, and neither does Benedikta.*

What went wrong shows when you look at the bus from above. While she helps with a belt in row 4, she divides the bus into two parts: the seats that are **done** and the seats that are **still to come**. Children may move around within one part as much as they like, and nothing happens. But whoever crosses from one part into the other breaks the count.

The first count: 16 children on seats 1 to 16, then 12 on seats 17 to 28, and Valentin once more on seat 33. That's 29. The second count: Valentin is still on 33, so seat 5 is empty and the first 16 seats give only 15. When Mirja has slipped to seat 5, there are 11 left on seats 17 to 28, and Valentin on 33. That's 27.

![The bus from above, twice. A blue line behind row 4 separates the counted seats from the others. Valentin crosses it from the counted side to the other and is counted twice. Mirja crosses it the other way and is never counted](./figures/border.svg)

*Figure 3: The place where Benedikta stands is a border. Valentin crosses it from "done" to "still to come" and is counted twice. Mirja crosses it the other way and is never counted.*

The worst case isn't 29 or 27. If Valentin and Mirja had both moved during the same count, she would have got 28. The right number, with one child counted twice and one never seen.

<a id="id-02"></a>
## `ID-02` Four Ways to Count Right
<!-- The Idea |  | What a teacher can do about children who move, and what each way costs -->
Benedikta has four possibilities, and each one has a price.

![Four pictures of Benedikta: everybody has to sit still, the driver sends her back to the start, she counts on a photo, she calls the names of a class list](./figures/four-ways.svg)

*Figure 4: The first way stops the children, the second repeats the count, the third counts a copy. The fourth keeps a place that doesn't depend on the seats.*

- **Nobody moves.** The count is exact. But for 28 seconds the whole class has to wait for one person, and with a longer bus they'd wait longer.
- **Start over.** Radek, the driver, watches in his mirror. As soon as somebody stands up, he calls, and Benedikta begins again at 1. That's fine with a calm class. If somebody stands up every ten seconds on average, she needs about 16 tries.
- **A photo.** Everybody raises a hand, she takes one picture from the front and counts on it in peace. The number is exact, for the moment of the photo. Whoever gets off a second later is still on it.
- **By name.** She takes the class list and calls: Ada, Anouk, Basti ... Each child answers from wherever they sit, and her finger lies on the last name that she called. Valentin may run through the whole bus. His name comes once, because **it doesn't change when he changes seats**.

The fourth way isn't magic either. If Abel joins the class when she has already reached M, she won't call him, because his place in the alphabet is behind her. Her promise is a smaller one: everybody who was on the list the whole time is called exactly once.

<a id="id-03"></a>
## `ID-03` Iterator
<!-- The Idea |  | The same walk inside a computer, its eight words, and where you met it today -->
A program does the same thing all day long: it goes through a list of names, orders or photos, one after the other. A small helper does the walking. It knows the list, and it remembers a place in it. The rest of the program only says "next, please", gets one thing, works with it, and asks again.

![A loop asks the iterator for the next name. The iterator holds only the place 2 and reads the third name of a list of five](./figures/computer.svg)

*Figure 5: The helper in the middle owns almost nothing, only a place. Computers count from 0, so place 2 holds the third name.*

Everything else on this page follows from one question: **what is that place made of?** A seat number, a name and a whole photo are three different answers, and each one survives other changes.

| On the bus | In the computer | In one sentence |
|---|---|---|
| The class | **Collection** | Many things of the same kind, kept together. |
| One child | **Element** | One of these things. |
| Benedikta's walk | **Iterator** | The helper that hands out one element after the other. |
| Where she stands | **Place** | What the walk remembers. It divides "done" from "still to come". |
| "And the next?" | **next** | The only question that anybody has to ask the iterator. |
| "Somebody's up! Again." | **Fail-fast** | The walk notices a change and gives up at once, instead of going on wrongly. |
| The photo | **Snapshot** | The state of one moment. Later changes aren't in it. |
| The name under her finger | **Key** | A value that belongs to the element and stays the same wherever it goes. |

One thing is different in a computer. On a bus, a seat stays empty when a child leaves it. A list closes the gap: everybody behind her moves up by one place. The walk doesn't notice. It only remembers "two are done", and now Mirja is one of the first two.

![Two rows of names. In the first, Ada and Liv are done and Mirja is next. In the second Ada has left, everybody has moved up by one, and Mirja stands on the done side of the border](./figures/slide.svg)

*Figure 6: Mirja didn't move. The list moved her, across the border, and nobody will ever call her.*

- **Where the picture stops being true.** On the bus somebody has to run past Benedikta to break her count. In a list it's enough that somebody in front leaves, as Ada did. And on a bus with 28 children somebody notices a wrong count. In a list with a million entries nobody misses three.
- **Where you've met it.** Your music app goes through a playlist while you delete songs from it. Your mail program loads 50 messages, and the next 50 when you scroll down. If a message then appears twice, a new one had come in at the top. If one is missing, a message further up had been deleted, or the missing one itself jumped to the top because somebody answered it. Each time the place was a number.

**In one breath**: An iterator walks through a collection and remembers a place. That place divides what's done from what's still to come, and if something crosses it meanwhile, it comes twice or never. So stop the changes, start over, walk through a photo, or remember a name instead of a seat.

How does a program ask for "the next one", and what may you do to a list while somebody walks through it?

# Level 2: How it works
The trip goes well, and the travel company grows. A hundred classes book now, each with the same 28 first names, and a program goes through all of them: for name badges, for the insurance, for the bill.

Some words first. A **loop** repeats a piece of program for each element. A **function** is a piece of program with a name. It gets values and **returns** a result. A **list** keeps its elements in numbered places, starting at 0. A **dict** (in other languages a map) finds a value by its **key**, such as a name. An **exception** is an error that a program throws and somebody else may catch. A **database** keeps **tables** of **rows**, and a program asks it questions in the language SQL.

One question for the next name goes through three parts:

1. The loop asks the collection once: "give me a walk." The collection makes an iterator with its place at the start.
2. The loop asks the iterator: "next?" The iterator takes the element at its place, moves the place on and hands the element over.
3. The loop does its work with this element, and asks again.
4. When nothing is left, the iterator says so. In Python that's an exception with the name `StopIteration`, and the loop ends quietly.

## Reference trip
| Parameter | Value | Origin |
|---|---|---|
| Names in one class | 28, all different, sorted | set |
| Seats on the bus | 40, children on seats 1 to 28 | set |
| Speed of the walk | 1 child per second, so 28 s | set |
| Classes | 100, numbered 1 to 100 | set |
| Bookings | 28 x 100 = 2,800, sorted by name, then class | calc |
| Rows per page of an export | 500, so 5 full pages and one of 300 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ip-04"></a>
## `IP-04` For Loops & next
<!-- Iterator Protocol | Who asks whom | What a for loop really does, in five languages -->
A `for` loop doesn't know what a list is. It knows two questions, and whatever answers them can be walked through: a list, a file, a table on another continent.

```mermaid
sequenceDiagram
    participant L as for name in bus
    participant C as bus<br/>(the list)
    participant W as walk<br/>(the iterator)
    L->>C: iter(bus)
    C-->>L: a new walk, place 0
    L->>W: next(walk)
    W-->>L: "Ada"
    Note over L: body of the loop
    L->>W: next(walk)
    W-->>L: "Liv"
    L->>W: next(walk)
    W-->>L: StopIteration
    Note over L: the loop is over
```

*Figure 7: A list of two names. The loop asks three times, because only the third answer says that nothing is left.*

These two questions together, "give me a walk" and "next?", with a clear sign for the end, are the **iterator protocol**. "Design Patterns", a well-known book of 1994, describes the idea under the name Iterator and asks for the same: reach the elements one after the other, without knowing how they're stored [[1]](#r1). Languages differ in how the end is told:

| Language | Ask | "Nothing left" |
|---|---|---|
| Python | `next(walk)` | exception `StopIteration` |
| Java | `hasNext()`, then `next()` | `hasNext()` returns `false` |
| JavaScript | `walk.next()` | an object with `done: true` |
| Rust | `walk.next()` | the value `None` instead of `Some(element)` |
| Go | the walk calls you, see [IP-08](#ip-08) | the function returns |

Java asks two questions where the others ask one. Between the two answers something can change. That's one reason why its lists can end a walk too early without a word, which [Observer](../observer/README.md) shows step by step.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="ip-05"></a>
## `IP-05` Iterable vs Iterator
<!-- Iterator Protocol |  | Why the second loop over the same thing sometimes finds nothing -->
The class is one thing, a walk through it is another. Two teachers can count the same class at the same time, each with their own finger.

- An **iterable** can be walked through: a list, a dict, a file on disk. Each time you ask, it gives you a **new** walk that starts at the beginning.
- An **iterator** is one such walk. It goes forward only, and it's used up at the end.

[Step 1](#by-22) of the program below shows both, with a class called `Walk` whose whole memory is one number:

```text
$ python3 step1.py
Ada Liv Ada | places: 2 1
the rest of the first walk: ['Mirja', 'Valentin']
once more: []
...
```

The first line has two walks over one list, at places 2 and 1. The last line is the trap. The walk was at its end, so it hands out nothing, and **an empty result isn't an error**. Python's manual insists on it: once a walk has said `StopIteration`, it has to say so forever [[2]](#r2). So a function that gets a walk and goes through it twice, once to count and once to add up, silently adds up nothing. Give it the list, or make a list first.

Sources: [[2]](#r2)

<a id="ip-06"></a>
## `IP-06` Generators
<!-- Iterator Protocol |  | How a function can pause in the middle and hand out one value at a time -->
Writing a class for each walk is tedious, because you have to remember by hand where you were. A **generator** lets the language remember it. It's a function with the word `yield` in it. `yield` hands out one value and puts the whole function to sleep, at that line, with all its variables. The next question wakes it up there.

```python
def by_position(names):
    place = 0
    while place < len(names):
        yield names[place]
        place += 1
```

These five lines do the same as the whole class in step 1. Two things surprise people:

- **Calling it runs nothing.** `by_position(bus)` only makes a sleeping walk. Its first line runs at the first `next`. A check at the top of a generator ("is this list sorted?") therefore complains late, or never.
- **It's used up after one walk**, like every iterator.

The idea came to Python in 2001, with the remark that a program could otherwise only put the whole result into a large list, or keep track of its state by hand [[4]](#r4). What a sleeping function consists of is opened up in [PL-13](#pl-13).

Sources: [[4]](#r4)

<a id="ip-07"></a>
## `IP-07` Lazy Pipelines
<!-- Iterator Protocol |  | How to find three names without touching the other 1,497 -->
The company wants the first three bookings of a name with L. One way makes a list of all bookings, then a list of those with L, then takes three. The other way connects walks: the last one asks the one before it, which asks the one before that. An element moves only when somebody at the end wants it. That's called **lazy**.

In Python, square brackets around a loop build a whole list at once: `[b for b in ... if ...]` keeps each b that passes the test. The same in round brackets is a lazy walk. `islice(walk, 3)` stops after three.

```python
whole = [b for b in list(bookings()) if b.startswith("L")][:3]
lazy = list(islice((b for b in bookings() if b.startswith("L")), 3))
```

```text
$ python3 lazy.py
whole lists: ['Liv 1', 'Liv 2', 'Liv 3'] touched: 2800
one by one:  ['Liv 1', 'Liv 2', 'Liv 3'] touched: 1303
```

The bookings are sorted. Before Liv come 13 names with 100 classes each, so the lazy way touches 13 x 100 + 3 = 1,303. After the third Liv nobody asks any more, and 1,497 bookings are never made. Whether that saves much depends on where the wanted ones lie: for names with Z the saving would be next to nothing.

- **What lazy also gives you**: rows without an end, such as all measurements that a sensor will ever send, and a memory that holds one element instead of 2,800.
- **What it costs**: errors come late, at the element that causes them. And if the source changes or is closed between two questions, the walk notices it only then.

The program is [`lazy.py`](./lazy.py).

<a id="ip-08"></a>
## `IP-08` Internal vs External Iteration
<!-- Iterator Protocol |  | Who sets the pace: you, or the collection -->
So far you ask for the next element. It can also be the other way round: you hand over a function, and the collection calls it for each element.

| | You pull (external) | The collection pushes (internal) |
|---|---|---|
| Looks like | `for name in bus: ...` | `bus.forEach(name => ...)` |
| Who keeps the place | an object between you and the list | the collection, in its own variables |
| Stop in the middle | just don't ask again | only if there's a way to say so |
| Two walks side by side | easy: ask one, then the other | hard: each one wants to run to its end |
| Clean up afterwards | easily forgotten, see [CO-17](#co-17) | simple: the collection knows when it's done |

Pushing is easier to write for a tree (elements that hang below other elements, like folders in folders), pulling is easier to use. Merging two sorted lists needs pulling, because you look at both next elements before you decide ([exercise 2](#by-23)). JavaScript's `forEach` has no way to stop, except to throw an error.

Go, a language by Google, has built a bridge since version 1.23. Its `for` loop accepts a function that pushes. The body of your loop becomes a function `yield`, and when you `break`, `yield` returns `false`, so that the walk can stop and clean up. For the cases that need pulling, `iter.Pull` turns such a walk into two functions, `next` and `stop` [[5]](#r5). (Go isn't installed here, this rests on its documentation.)

Sources: [[1]](#r1)[[5]](#r5)

<a id="ch-09"></a>
## `CH-09` Deleting While Iterating
<!-- Changing Collections | What may happen meanwhile | Why Mona stays on the list although everybody with M should go -->
Three children have canceled: Mia, Mona and Milo. A loop goes through the list and deletes everybody whose name starts with M. Afterwards Mona is still there.

![Four rows of a list. Mia is deleted at place 1, Mona slides from place 2 to place 1, the walk goes on at place 2 and never looks at Mona](./figures/delete.svg)

*Figure 8: Mona crosses the border when Mia's place closes. Of two neighbors that should both go, the second one stays. This list isn't sorted, only Mia and Mona happen to stand side by side.*

No error, no warning, and with a test list in which no two M's are neighbors, the program looks right. In a list where everybody should go, every second one stays. Four ways that work:

| Cure | How it looks in Python | Loses when |
|---|---|---|
| Build a new list | `names = [n for n in names if n[0] != "M"]` | others still hold the old list, and don't get the change |
| Walk over a copy | `for n in list(names): ... names.remove(n)` | the list is long: each `remove` searches from the front |
| Walk from the back | `for i in reversed(range(len(names))): ... del names[i]` | somebody else adds or deletes at the same time |
| Ask the collection | Python's list has no such method. Java: `names.removeIf(test)` deletes everybody who passes the test, in one go | the test has to see the deletions already made. `ArrayList` tests everybody first and deletes afterwards |

Going backwards works for a nice reason: whatever slides is already done. Nothing crosses the border. What other languages and collections do with the same loop is run in [LR-15](#lr-15).

<a id="ch-10"></a>
## `CH-10` Fail-Fast, Snapshot & Weakly Consistent
<!-- Changing Collections |  | Which of Benedikta's four ways fits, and when each one loses -->
Real libraries offer exactly the four ways from the bus. They only have longer names. The third column names where engineers meet them, and you can skip it if you don't know the language.

| On the bus | Its name | You find it in | What it promises | What it costs |
|---|---|---|---|---|
| Nobody moves | **lock** | Java's `synchronized (names)` around the loop and around **every** change | exact, if everybody uses the same lock. Whoever doesn't walks straight in | everybody who wants to change something waits for the whole walk |
| Start over | **fail-fast** | Java's `ArrayList`, Python's `dict` | an error instead of a wrong result, usually | the work so far, again and again |
| Photo | **snapshot** | Java's `CopyOnWriteArrayList`, a database that shows all questions of one group (a transaction) the same moment. PostgreSQL does it from the setting `REPEATABLE READ` on | exact for one moment | a copy, or old versions that have to be kept |
| By name | **weakly consistent** | Java's `ConcurrentHashMap` (a dict for many users at once), a key in SQL | whoever stayed comes exactly once, new ones perhaps | a key that's unique and never changes |

How to choose:

- **The walk is short and changes are rare**: fail-fast. If it fails, start over.
- **The walk is short and somebody has to wait anyway**: lock.
- **The numbers have to fit together**, as in a bill or a balance: snapshot. A sum over a weakly consistent walk can hold a state that never existed.
- **The walk takes minutes or hours**: by key, or a snapshot if the store can keep one that long.

"Start over" has a limit. A longer walk is disturbed more often, and it also loses more each time, so the tries don't add up, they multiply. If the walk gets longer by one gap between two changes, it needs 2.7 times as many tries. The table plays this with changes at random moments:

```text
$ python3 start_again.py
one walk   a change every   tries by formula   simulated   time until done
    28 s          100 s                1.3         1.3            32 s
    28 s           28 s                2.7         2.8            48 s
    28 s           10 s               16.4        16.7           154 s
    28 s            5 s              270.4       267.2          1347 s
```

By hand: in the second row the walk is as long as one gap, so 2.7 tries. With two gaps it would be 2.7 x 2.7 = 7.4, with three 7.4 x 2.7 = 20. The third row has 28 / 10 = 2.8 gaps and lies between them, at 16.4. If all 2,800 bookings were read at the same speed, it would be 280 gaps, and the walk would never finish. (The formula for any length is in [RF-25](#rf-25).) **Fail-fast finds mistakes in short walks. It isn't a method for long ones.** And one more condition: starting over is only right if you can throw away what you've already done. Whoever sends a mail per name sends the first ones again.

Java's own manual is just as strict. It says that the detection works on a "best-effort basis" (it tries, and promises nothing), and that a program may not rely on the exception, only use it to find bugs [[6]](#r6).

What exactly crosses the border when a list changes, and how often does it go wrong?

Sources: [[6]](#r6)[[7]](#r7)[[8]](#r8)[[24]](#r24)

# Level 3: Under the hood
The place itself: how it's stored, what it costs, what it keeps alive, and three systems in which it went wrong.

## Reference machine
| | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Python | 3.15.3 for the programs next to this page. The steps in `build/` also run with 3.9 | installed |
| Java, Node | 26, and 26.14.0 | installed |
| Bundle in the measurement | 1,000 numbers | set |
| Page of the SQLite log | 4,096 bytes and 24 bytes of header | [[9]](#r9), read from the running database |

<a id="pl-11"></a>
## `PL-11` Place as a Border
<!-- Place of a Walk | What it's made of | How one departure and one arrival leave the total right and two names wrong -->
Valentin and Mirja once more, this time in a list. Nobody walks around in a list. It's enough that Ada, at the very front, cancels: then everybody slides up by one, and Mirja crosses the border without having moved. When Abel books, everybody slides back, and Valentin crosses it the other way.

![Animation in eight steps. A walk takes Ada and Liv. Ada leaves, everybody slides up, and the walk takes Valentin instead of Mirja. Abel joins at the front, everybody slides back, and the walk takes Valentin again](./figures/slow.svg)

*Figure 9: The walk keeps the number 2 while the names slide past below it. At the end it has taken six names from a list of six, so every check of the total says "right".*

```text
$ python3 slow.py
0.0 s  start           place 0   [Ada] Liv Mirja Valentin Wanda Zeno
1.0 s  takes Ada       place 1   Ada [Liv] Mirja Valentin Wanda Zeno
2.0 s  takes Liv       place 2   Ada Liv [Mirja] Valentin Wanda Zeno
2.5 s  Ada leaves      place 2   Liv Mirja [Valentin] Wanda Zeno
3.0 s  takes Valentin  place 3   Liv Mirja Valentin [Wanda] Zeno
3.5 s  Abel joins      place 3   Abel Liv Mirja [Valentin] Wanda Zeno
4.0 s  takes Valentin  place 4   Abel Liv Mirja Valentin [Wanda] Zeno
5.0 s  takes Wanda     place 5   Abel Liv Mirja Valentin Wanda [Zeno]
6.0 s  takes Zeno      place 6   Abel Liv Mirja Valentin Wanda Zeno
taken: Ada Liv Valentin Valentin Wanda Zeno
```

The name in brackets is the one that would come next. Between 2.0 and 2.5 s it changes from Mirja to Valentin although nobody touched the walk. **The place was a number, and the number stayed correct. Its meaning changed.**

Is that rare? [Step 3](#by-22) plays every possible case for lists of 0 to 6 names: one name is added or removed, at every place, after every number of steps. That's 252 changes for each walk.

```text
$ python3 step3.py
...
              missing  twice  again  refused  new, unseen  gone, seen
by_position        35     56      0        0           56          56
nobody_moves        0      0      0      203          112          91
start_over          0      0    203        0            0           0
photo               0      0      0        0          140         112
by_name             0      0      0        0           56          56
```

- **missing**: was on the list the whole time, and never came. **twice**: came two times.
- **By position** loses somebody after 35 of 112 departures and repeats somebody after 56 of 140 arrivals. By hand for a list of n names: if k are done and at least one is left, each of the k places in front makes one departure that hurts, so 0 + 1 + ... + (n-1) = n(n-1)/2 in all. For n from 0 to 6 that's 0 + 0 + 1 + 3 + 6 + 10 + 15 = 35.
- **The four ways** never lose or repeat anybody. They pay elsewhere. The first refuses 203 changes, so whoever wanted them has to try again after the walk. The second starts 203 walks again, the photo misses all 140 new names. By name misses only the 56 that come in behind the finger.
- **Why 203 and not 252**: 49 changes come before the first `next`. Both ways are generators, and a generator that hasn't been asked yet hasn't closed or noted anything. Java's lists note their counter when the walk is made.

A walk by **seat number** is no better than one by position, by the way. A number on a seat is a value, but it belongs to the seat. `bus.py all` plays 10,752 moves on a small bus: in 1,792, a child is counted twice, in as many never. By hand: with 7 seats, s of them done, there are s x (7 - s) ways from the done part into the other, 0 + 6 + 10 + 12 + 12 + 10 + 6 + 0 = 56 in all. The other five seats are free or taken, 2^5 = 32 ways, and 56 x 32 = 1,792. By name it's wrong in none.

<a id="pl-12"></a>
## `PL-12` list_iterator
<!-- Place of a Walk |  | The 48 bytes of a list walk, and what other walks add to them -->
How much does a program need to remember a place in a list of a million? As much as for a list of four. Python lets you look inside:

```text
$ python3 inside.py
Python 3.15.3
list iterator: iter (['Ada', 'Mirja', 'Liv', 'Milo'],) 2
   left to come: 2   bytes: 48
   place set to 0, next: Ada
   bytes for a list of a million: 48
dict iterator: left to come: 2   bytes: 72
...
```

`__reduce__` is the method with which Python packs an object for storage, and it gives away everything: "call `iter` on this list, then go to 2." The 48 bytes are 48 = 16 of the garbage collector's header + 16 of the object's own + 8 for the address of the list + 8 for the index. `__length_hint__` guesses how many are left, list length minus place, and is out of date as soon as the list changes.

![Two thick books lie on top of each other. From the lower, older one hangs a yellow ribbon that is sewn into it. In the upper, green one a slip of paper sticks out between the pages](./figures/bookmarks.jpg)

*Figure 10: Two kinds of place. The ribbon belongs to the book, so the book has one. Slips of paper belong to the readers, and there may be a hundred. An iterator is a slip, that's why two walks don't disturb each other. Photo: PJeganathan, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Ribbon_bookmark_and_a_paper_bookmark_%2859430%29.jpg). Scaled down.*

`listiter_next` in CPython reads the element at the index, or, if the index lies behind the end, sets it to -1. That's the "used up forever" from [IP-05](#ip-05): the walk stays finished even if the list grows later [[10]](#r10). Other walks are the same idea with one or two more numbers:

| Walk | What it remembers | What a change does to it |
|---|---|---|
| Python `list` | list, index | slides, silently |
| Python `dict`, 72 bytes | dict, index, **size at the start**, how many are left, a reusable pair | error if `next` finds another size [[11]](#r11). One out and one in stays unnoticed |
| Java `ArrayList` | `cursor`, `lastRet`, `expectedModCount` | error if `next()` finds another counter [[7]](#r7) |
| Java `CopyOnWriteArrayList` | an array that never changes, index | nothing: writers make a new array [[8]](#r8) |
| C++ `vector` | one address, 8 bytes | the address may point into freed memory, see [Arrays](../../../data-structures-algorithms/linear-structures/arrays-dynamic-arrays/README.md) |
| Key in SQL | the last value itself | nothing, as long as the value is unique and stays |

Python's `dict` compares sizes, Java's list counts changes. The difference shows when one entry goes and another comes: the size is the same again, the counter is two higher. [LR-15](#lr-15) tries it.

Sources: [[7]](#r7)[[8]](#r8)[[10]](#r10)[[11]](#r11)

<a id="pl-13"></a>
## `PL-13` Generator Frame
<!-- Place of a Walk |  | What's inside a function that sleeps between two values -->
A sleeping generator is a function that didn't return. Its place is the line where it stopped, together with everything it needs to go on. This one looks for names with M and counts them:

```python
def walk_names(names, letter):
    found = 0
    for name in names:
        if name.startswith(letter):
            found += 1
            yield name
    print("   (end of the list,", found, "found)")
```

```text
$ python3 inside.py
...
dict iterator: left to come: 2   bytes: 72
generator:  240 bytes
   not started: line 0, instruction 2, {'letter': 'M'}
   paused at Mirja: line 5, instruction 96, {'letter': 'M', 'found': 1, 'name': 'Mirja'}
   paused at Milo: line 5, instruction 96, {'letter': 'M', 'found': 2, 'name': 'Milo'}
   (end of the list, 2 found)
   next: StopIteration
   finished: no frame left
```

- **line 5** counts from the `def`, so it's the `yield`. The instruction is the position in the compiled code, in bytes. The two pauses stand at the same one. Only the variables differ.
- **found and name** don't exist before the first `next`. Nothing has run yet.
- **No frame left**: at the end, Python throws the frame away with all its variables, and only the empty shell answers `StopIteration`.
- **The walk of the inner `for`** isn't among the variables, because it has no name. It lies on the frame's stack. Up to Python 3.14 it's a list iterator like the one in [PL-12](#pl-12). Python 3.15 saves itself the object and puts the list and the index there directly [[27]](#r27). In both cases the place is a number, so a generator is no protection against changes: this one slides just as silently.

![A paused generator keeps the line where it goes on, its variables found and name, and a hidden list walk at place 2 of a list of four](./figures/frame.svg)

*Figure 11: The generator after its first value. Whatever its variables point at stays in memory for as long as it sleeps, here the whole list.*

The 240 bytes contain the frame. Python 3.9 says 112 for the same generator, because there the frame is an object of its own that isn't counted.

Sources: [[27]](#r27)

<a id="pl-14"></a>
## `PL-14` Tree Iterators
<!-- Place of a Walk |  | Why a place in a tree is a whole stack of nodes -->
In a list, one number leads to the next element. In a tree it doesn't. After Ada comes the node above her, then something from its right side, then a node further up. So the place consists of **all nodes that are still waiting**.

![A tree with Valentin at the top, Liv and Zeno below, Ada and Mirja below Liv. After Ada has been taken, a stack holds Liv, which is next, and Valentin](./figures/tree.svg)

*Figure 12: After Ada, Liv is next and Valentin is waiting. The stack never holds more nodes than the tree has levels.*

```text
$ python3 step4.py
start      waiting: ['Valentin', 'Liv', 'Ada']
Ada        waiting: ['Valentin', 'Liv']
Liv        waiting: ['Valentin', 'Mirja']
Mirja      waiting: ['Valentin']
Valentin   waiting: ['Zeno']
Zeno       waiting: []
626 trees with 0 to 7 nodes: same order both ways
```

The last element of each row comes next. The rule has two lines: go left as far as possible and put each node on the stack. Take one from the stack, hand it out, and do the same with its right side. The generator in the same file says it in three lines and leaves the stack to the language. Both give the same order for all 626 trees with 0 to 7 nodes.

They don't cost the same. With `yield from`, each level of the tree has its own sleeping generator, and each name climbs up through all of them. In a full tree of 1,023 nodes a name passes 9 of them on average (1 x 1 + 2 x 2 + 4 x 3 + ... + 512 x 10 = 9,217, divided by 1,023). In a tree that's one long chain of 1,000 it's about 500, and Python stops with `RecursionError` near that size. Your own stack hands every name straight to the loop. More about both in [Depth-First Search](../../../data-structures-algorithms/graph-algorithms/depth-first-search/README.md) and [Recursion](../../../data-structures-algorithms/algorithm-paradigms/recursion/README.md).

<a id="lr-15"></a>
## `LR-15` Same Loop in Three Languages
<!-- Language Rules | One task, 14 loops | What Python, Java and JavaScript do when a loop deletes from what it walks through -->
Everybody with M has to go: Mia, Mona and Milo. Right is `Ada Nuri Olga`. `rules.py` runs this task in 14 kinds of loops and prints who's left. The fifth line is another test: at Ada, the loop takes Olga out and puts Zeno in.

```text
$ python3 rules.py
== Python 3.15.3
list, for with remove                  Ada Mona Nuri Olga
list, for over a copy                  Ada Nuri Olga
list, from the back by index           Ada Nuri Olga
dict, for with pop                     Ada Milo Mona Nuri Olga  RuntimeError: dictionary changed size during iteration
dict, at Ada: Olga out, Zeno in        Ada Mia Milo Mona Nuri Zeno
== Java 26
ArrayList, for with remove             Ada Milo Mona Nuri Olga  ConcurrentModificationException
ArrayList, the iterator's own remove   Ada Nuri Olga
ArrayList, removeIf                    Ada Nuri Olga
HashSet, for with remove               Ada Mia Milo Nuri Olga  ConcurrentModificationException
ConcurrentHashMap, for with remove     Ada Nuri Olga
CopyOnWriteArrayList, for with remove  Ada Nuri Olga
== Node v26.14.0
Array, for...of with splice            Ada Mona Nuri Olga
Array, forEach with splice             Ada Mona Nuri Olga
Array, filter into a new one           Ada Nuri Olga
Map, for...of with delete              Ada Nuri Olga
```

1. **Silent and wrong**: Python's `list` and JavaScript's `Array`. Mona stays, as in [CH-09](#ch-09).
2. **Loud**: `dict`, `ArrayList` and `HashSet`. One name is gone when the error comes, so the collection is half changed. Whoever catches the error and goes on has a third state that nobody planned.
3. **Right without any trick**: JavaScript's `Map`, `ConcurrentHashMap` and `CopyOnWriteArrayList`. The language standard promises for `Map` that an entry which is deleted before its turn isn't visited, and that a new one is [[12]](#r12). So a loop that adds an entry for each one it visits never ends.
4. **One out and one in** shows how far a check of the size carries: Python's `dict` walks on without an error, and Zeno comes, too. For a loop that relied on being warned, that's a hole. Java's lists have another one: if the last but one is deleted, `hasNext()` ends the walk before `next()` can compare anything ([Observer](../observer/README.md#cl-12)).

The names of `ArrayList` and `HashSet` are printed sorted, and which name a `HashSet` loses first depends on its inner order ([Hash Maps](../../../data-structures-algorithms/hash-based-structures/hash-maps-sets/README.md)). In a hand-written loop over these two, delete only with the walk's own `remove`: it moves its place and its counter along.

Sources: [[7]](#r7)[[12]](#r12)

<a id="co-16"></a>
## `CO-16` Cost per Generator
<!-- Cost of a Walk | Time, memory, open things | What six generators in a row cost, and when bundles help -->
Pipelines are pleasant to write, so they grow. What does each further step cost for a million numbers? Each generator here adds 1. In the bundled versions 1,000 numbers move at once.

![Time per number against the number of generators. One by one is the steepest line, bundles with a loop in Python are less steep, bundles with one call stay almost flat](./figures/layers.svg)

*Figure 13: A bundle alone saves about a third. It becomes cheap when the work on a whole bundle is one call into compiled code. Measured by layers.py.*

```text
$ python3 layers.py
Python 3.15.3, nanoseconds per number, best of 7 rounds
generators in a row          pass on            add 1   add 1, bundles  add 1, one call
                  0              3.1              3.1              3.4              3.4
                  1             23.1             28.0             17.8              3.9
                  3             50.5             73.4             47.6              4.9
                  6             90.5            140.1             91.3              6.4
each further one                13.5             22.4             14.7              0.5
```

- **pass on** is the control: generators that only take a number and hand it on. That costs about 13.5 ns, more than half of the 22.4 ns of a generator that also adds 1.
- **Bundles** save the going to sleep and waking up for each number. The loop over the bundle is still a loop in Python, and each step builds a new list. That leaves 14.7 ns.
- **One call** changes a bundle of bytes with a table (`bytes.translate`). Now nothing in Python happens per number, and a step costs 0.5 ns.

Analytical databases have drawn the same conclusion: DuckDB passes bundles of 2,048 rows from one operator to the next [[13]](#r13). The price of a bundle is that the first result has to wait for it, and that "only the first three" touches 1,000. For a step that asks a network or a disk, none of these nanoseconds matter.

Sources: [[13]](#r13)

<a id="co-17"></a>
## `CO-17` Unclosed Iterators
<!-- Cost of a Walk |  | What stays open when a loop leaves in the middle -->
Benedikta gets off in the middle of her count, and Radek still won't let anybody stand up, because nobody told him that it's over. A walk over a list leaves nothing behind. A walk over a file, a connection or a database does: whoever produces the elements holds something open until the walk is finished **or closed**.

`open_walk.py` reads one name from a table in SQLite and stops. Meanwhile another connection makes 6,000 small changes. The database runs in the mode with a log (`PRAGMA journal_mode = WAL`, which has to be switched on). SQLite writes changes into the log first, and starts it again from the front once they have been copied into the database file. As long as somebody still reads an old state, it can't [[9]](#r9):

```text
$ python3 open_walk.py
6,000 small changes beside one walk
walk closed              log:   4.1 MB   after close() and a checkpoint: 0.0 MB
walk left at child 0     log:  24.7 MB   after close() and a checkpoint: 0.0 MB
```

The walk held a single name, and the log grew by one page for each change: 6,000 x 4,120 bytes = 24.7 MB. Without the walk it starts again after about 1,000 pages, 4.1 MB. After `close()` nothing holds the log any more, and the next copying round can empty it. `close()` alone doesn't shrink the file, the program asks for that with `wal_checkpoint(TRUNCATE)`. Without the log mode, SQLite's default, the open walk would stop the writer instead: "database is locked".

The cure stands in the generator itself. `close()` throws the exception `GeneratorExit` at the `yield` where it sleeps, so a `finally` around it runs [[14]](#r14):

```python
def names(db):
    cursor = db.execute("SELECT name FROM booking ORDER BY id")
    try:
        for (name,) in cursor:
            yield name
    finally:
        cursor.close()
```

- **Who calls `close()`?** In Python, the memory management does when nobody holds the generator any more. In CPython, the usual Python, that's immediately, unless a variable, a list or an error message still points at it (tried with 3.9 and 3.15). PyPy, another Python, cleans up some time later [[25]](#r25). Whoever wants to be sure writes `with contextlib.closing(walk):`.
- **JavaScript** calls the walk's `return()` when a `for...of` ends with `break` or an error [[26]](#r26). Whoever calls `next()` by hand has to do it by hand.
- **Go**: call `stop` after `iter.Pull` [[5]](#r5). **Java**: `Iterator` has no `close`, so libraries add one, and `try (...)` calls it. [RC-21](#rc-21) shows what happens if nobody does.
- **When it loses**: `finally` doesn't run if the process is killed. Databases therefore also need a time limit for walks that nobody continues.

Sources: [[5]](#r5)[[9]](#r9)[[14]](#r14)[[25]](#r25)[[26]](#r26)

<a id="co-18"></a>
## `CO-18` Export by Position and by Key
<!-- Cost of a Walk |  | An export with the right number of rows, one missing and one doubled -->
The insurance wants all 2,800 bookings. The program asks for 500 at a time, so between two pages its walk is nothing but a value in a variable, and the customers go on booking. Ada of class 17 cancels after page 1. Abel of class 101 books after page 2. Zeno of class 3 cancels after page 3.

```text
$ python3 export.py
by_offset
   page 1: 500 rows, Ada 1 to Cosmin 100
   page 2: 500 rows, Dunja 2 to Ilja 1
   page 3: 500 rows, Ilja 1 to Mirja 100
   page 4: 500 rows, Nuri 1 to Rosa 100
   page 5: 500 rows, Selma 1 to Wanda 100
   page 6: 299 rows, Xaver 1 to Zeno 100
   file: 2,799 rows, table at the end: 2,799
   missing: Dunja 1   twice: Ilja 1   left, but in the file: Ada 17
by_key
   page 1: 500 rows, Ada 1 to Cosmin 100
   page 2: 500 rows, Dunja 1 to Hedda 100
   page 3: 500 rows, Ilja 1 to Mirja 100
   page 4: 500 rows, Nuri 1 to Rosa 100
   page 5: 500 rows, Selma 1 to Wanda 100
   page 6: 299 rows, Xaver 1 to Zeno 100
   file: 2,799 rows, table at the end: 2,799
   missing: none   twice: none   left, but in the file: Ada 17
one_photo
   file: 2,800 rows, table at the end: 2,799
   missing: none   twice: none   left, but in the file: Ada 17, Zeno 3
```

- **`by_offset`** asks for "500 rows from number 500 on". Ada's departure pushed Dunja 1 across the border from row 501 to 500, and Abel's arrival pushed Ilja 1 back from 1,000 to 1,001. The same holds for every order: a row that goes away in front of the place hides one, a row that comes in front of it doubles one, and behind the place neither does harm. **The file has as many rows as the table, and it's wrong in two places.** Counting rows doesn't find that. Comparing the keys does.
- **`by_key`** remembers the last row and asks for what comes after it: `WHERE (name, class) > ('Cosmin', 100) ORDER BY name, class LIMIT 500`. It's Benedikta's finger on the name. Everybody who stayed is there once. Ada is in the file because she left after her page. That's the promise of a weakly consistent walk, no more.
- **`one_photo`** does the same within one transaction, so the database shows it the state of the first question. Zeno is still there: exact for one moment, and already old. For that, SQLite has to keep the log, as in [CO-17](#co-17). In PostgreSQL a plain transaction isn't enough: only from `REPEATABLE READ` on do all its questions see the same moment [[24]](#r24).

A walk by key also survives a crash. Its place is a small value that can be stored, unlike a generator or a cursor in PostgreSQL, which by default ends with its transaction [[15]](#r15). [Exercise 3](#by-23) shows why the place has to be saved together with the rows. And if one connection changes a table while its own `SELECT` is still walking through it, SQLite calls the result undefined [[16]](#r16).

How the same problem looks between a browser and a server, what a deep `OFFSET` costs and what belongs into a cursor token: [Pagination](../../../apis-backend/contract-design/pagination/README.md).

Sources: [[15]](#r15)[[16]](#r16)[[24]](#r24)

<a id="rc-19"></a>
## `RC-19` Halloween Problem, 1976
<!-- Real Cases | Where it went wrong | A statement that should give ten percent once, and gave it again and again -->
**What people saw.** At IBM a team was building System R, one of the first databases with SQL. As Don Chamberlin told it in 1995, somebody submitted a statement that should give ten percent more to every employee who earned less than 25,000 dollars. It ran without an error. Afterwards, he said, all employees in the database earned 25,000 dollars [[17]](#r17).

**What happened inside.** Pat Selinger remembered that the part of the database that picks the fastest way had chosen the index on the salary for the first time. An index is a sorted list of keys that says where each row lies ([B-Tree Indexes](../../../data-storage/index-types/b-tree-indexes/README.md)). The walk went up along the salaries. A raise moved an employee further up, to the part that was still to come, and there the walk met them again.

![Ann's salary rises in eight steps from 12,000 to 25,720 dollars and stops only above the limit of 25,000](./figures/halloween.svg)

*Figure 14: One statement, eight raises. Ann runs ahead of the walk until the limit stops her. Computed by halloween.py with invented salaries.*

```text
$ python3 halloween.py
raise while walking:
   Ann  12,000 -> 25,720   raises: 8
   Bob  17,500 -> 25,621   raises: 4
   Cid  20,000 -> 26,620   raises: 3
   Dee  24,000 -> 26,400   raises: 1
   Eva  26,000 -> 26,000   raises: 0
...
```

**The cause.** The place was a key, and the statement changed exactly this key. It's Valentin, who runs to the back each time he's been counted. The two don't agree on everything: Selinger remembered a query that didn't stop, Chamberlin one that ended when all had reached the limit. She asked "was it 1976?", he said "1976 or 1977". She and a colleague found the cause and brought it to a meeting that happened to be on Halloween, and that gave it its name.

**The cure**, in the terms of this page: finish the walk before you change anything. With "find all first, then raise", the program gives each of the four below the limit exactly one raise. (While walking, they end a little above 25,000, because the last raise starts below it.) The report doesn't say how the team solved it at the time.

**On the bus**: a class list helps only if nobody gets a new name while it's being read.

Sources: [[17]](#r17)

<a id="rc-20"></a>
## `RC-20` Meteor Galaxy on MongoDB, 2016
<!-- Real Cases |  | Containers that disappeared from a query for a moment, though they were running -->
**What people saw.** Meteor ran a hosting service named Galaxy, and one of its programs asked the database again and again for all running containers, meaning those with the state `healthy` or `unhealthy`. A few times a day a container was in the answer, missing from the next one and back in the third. David Glasser first suspected the program that writes the states. The database's own record of all changes showed only reasonable ones: the container had flipped between healthy and unhealthy, and so it had matched the question the whole time [[18]](#r18).

**What happened inside.** The database walked through an index sorted by state and then by the container's ID: first everything healthy, then everything unhealthy. While the walk was in the healthy part, a container changed from unhealthy to healthy. Its entry moved from the part to come into the part that was done.

![An index before and after a change. The walk stands at healthy XYZ. The entry of container ABC moves from the unhealthy part, which is still to come, to the front of the healthy part, which is done](./figures/meteor.svg)

*Figure 15: The walk stands at XYZ, in both rows. ABC jumps over it to the front and is never seen. The names ABC and XYZ are those of the report, the other two are added.*

**The cause.** The same as at IBM in the other direction: the index was sorted by a value that changes. This is Mirja.

**What was changed.** They added a second field, `up`, that's true for both states, with an index of its own, and asked for `up`. A flip between healthy and unhealthy no longer moves anything in this index. Then they checked every query of their system that used an index, and found no second one in their service.

**The rule behind it.** Walk along something that doesn't change. Glasser names queries on fields that are never modified after the insert, and even there he only says that the problem "mostly" doesn't affect them. MongoDB offers snapshots for `find` outside of transactions since version 5.0, if you ask for them, and a walk that takes too long may be ended [[19]](#r19).

**On the bus**: Benedikta counted by seats, and Mirja changed her seat.

Sources: [[18]](#r18)[[19]](#r19)

<a id="rc-21"></a>
## `RC-21` Kafka Streams: 20 GB From One Lambda, 2023
<!-- Real Cases |  | Four servers with the same data, and one needs five times the disk -->
**What people saw.** This case rests on two posts that a user wrote in Confluent's forum in September 2023. The company isn't named, and nobody else has confirmed the numbers. The service had four pods (copies of the program). Each kept the same table on its own disk, in the storage library RocksDB. All started with a few MB. After some hours one of them could have 20 GB and another only 4, with the same number of keys. A restart brought the usage down to nearly zero, and it grew again [[20]](#r20).

**What happened inside.** RocksDB never changes a file. It writes new ones, merges them and deletes the old ones as soon as nobody needs them. An open iterator needs them: it reads a snapshot, so all files of the moment at which it was made have to stay [[21]](#r21).

**The cause**, as the same user found it three days later. One line of the service, in Java (shortened there, tidied here):

```java
globalStore.all().forEachRemaining(e -> { ... });
```

`all()` opens an iterator and returns it. The line uses it to the end, but nobody keeps it, so nobody can close it. That it had reached its end didn't help. After the team closed the iterator, the old files disappeared too.

**What was changed elsewhere.** Kafka 3.8.0, of July 2024, got numbers that show the leak: `num-open-iterators`, and the moment at which the oldest open one was made. If the first keeps growing and the second stands still, somebody forgets to close [[22]](#r22)[[23]](#r23).

**The rule behind it.** If a walk holds something open, it's opened in the one construct that also closes it: `try (var walk = globalStore.all()) { ... }`.

**On the bus**: Radek keeps every photo as long as somebody might still be counting on it. One teacher after the other goes home without telling him.

Sources: [[20]](#r20)[[21]](#r21)[[22]](#r22)[[23]](#r23)

# Build your own
A walk by hand, four walks that survive changes, a test that tries every change, and a tree. Python 3.9 or newer, nothing to install.

<a id="by-22"></a>
## `BY-22` Four Walks in Four Steps
<!-- Build Your Own | About 40 minutes | From one number to a walk that no change can confuse -->
**Step 1: a place, kept for later.** Type this into `step1.py`. The class answers the two questions of a `for` loop.

```python
# Step 1: a place in something, kept for later.
# Run: python3 step1.py

class Walk:
    """Walks over a list. All it owns is one number."""

    def __init__(self, names):
        self.names = names
        self.place = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.place >= len(self.names):
            self.names = ()             # the end is for good, even if the list grows later
            raise StopIteration
        name = self.names[self.place]
        self.place += 1
        return name


if __name__ == "__main__":
    bus = ["Ada", "Liv", "Mirja", "Valentin"]
    first, second = Walk(bus), Walk(bus)
    print(next(first), next(first), next(second), "| places:", first.place, second.place)
    print("the rest of the first walk:", [name for name in first])
    print("once more:", [name for name in first])

    walk = Walk(bus)
    print(next(walk), next(walk), end=" ")
    bus.remove("Ada")
    print("| Ada leaves |", *walk)
```

```text
$ python3 step1.py
Ada Liv Ada | places: 2 1
the rest of the first walk: ['Mirja', 'Valentin']
once more: []
Ada Liv | Ada leaves | Valentin
```

What's new: the last line. Ada leaves behind the walk's back, and Mirja is never seen. The line `self.names = ()` keeps the promise from [IP-05](#ip-05): without it, a finished walk would wake up again when the list grows.

**Step 2: Benedikta's four ways.** `step2.py` has a register that counts its changes and can be closed for them, and four walks over it.

```python
# Step 2: four walks that survive a change, each in its own way.
# Run: python3 step2.py
from bisect import bisect_right, insort

from step1 import Walk


class Changed(Exception):
    pass


class Register:
    """Names in the order of the alphabet. It counts its changes and can be closed for them."""

    def __init__(self, names):
        self.names = sorted(names)
        self.changes = 0
        self.walkers = 0

    def _touch(self):
        if self.walkers:
            raise PermissionError("nobody moves while somebody counts")
        self.changes += 1

    def add(self, name):
        self._touch()
        insort(self.names, name)

    def remove(self, name):
        self._touch()
        self.names.remove(name)


def nobody_moves(register):
    register.walkers += 1
    try:
        yield from Walk(register.names)
    finally:
        register.walkers -= 1


def start_over(register):
    expected = register.changes
    for name in Walk(register.names):
        yield name
        if register.changes != expected:
            raise Changed("the register has changed, count again")


def photo(register):
    return Walk(list(register.names))


def by_name(register):
    names, place = register.names, 0
    while place < len(names):
        last = names[place]
        yield last
        place = bisect_right(names, last)


WAYS = [nobody_moves, start_over, photo, by_name]

if __name__ == "__main__":
    for way in WAYS:
        register = Register(["Ada", "Liv", "Mirja", "Valentin"])
        walk = way(register)
        print(f"{way.__name__:13}", next(walk), next(walk), "| Ada leaves |", end=" ")
        try:
            register.remove("Ada")
            print(*walk)
        except (Changed, PermissionError) as error:
            print(type(error).__name__ + ":", error)
```

```text
$ python3 step2.py
nobody_moves  Ada Liv | Ada leaves | PermissionError: nobody moves while somebody counts
start_over    Ada Liv | Ada leaves | Changed: the register has changed, count again
photo         Ada Liv | Ada leaves | Mirja Valentin
by_name       Ada Liv | Ada leaves | Mirja Valentin
```

What's new: `by_name` keeps no index between two questions. It looks up the last name each time, with a binary search ([Binary Search](../../../data-structures-algorithms/algorithm-paradigms/binary-search/README.md)), so for 2,800 names that's at most 12 looks per step. The register's `finally` is as important as its lock: without it, a walk that breaks off would close the register forever.

**Step 3: try everything.** Four examples prove nothing. `step3.py` makes every case and counts. This is its core, the list of cases. Take the whole [`step3.py`](./build/step3.py) from the folder to run it:

```python
def cases():
    """(names, moment, kind, name): after `moment` names, `name` is added or removed."""
    for n in range(7):
        names = [chr(ord("b") + 2 * i) for i in range(n)]           # b d f ..., with room between them
        for moment in range(n + 1):
            for i in range(n + 1):
                yield names, moment, "add", chr(ord("a") + 2 * i)
            for name in names:
                yield names, moment, "remove", name
```

It tries one change per walk, and an `assert` stops it if a name comes out of order or was never on the list. What it can't see: a walk that compares only the size, as Python's `dict` does, passes all 252, because one change always alters the size. Its table stands in [PL-11](#pl-11). The two sums that are computed by hand there are checked by the program too.

**Step 4: a tree.** [`step4.py`](./build/step4.py) walks through a tree in both ways. The two walks, without the lines that try them on all trees:

```python
class TreeWalk:
    """Left side, the node itself, right side. A node is (left, name, right) or None."""

    def __init__(self, tree):
        self.waiting = []
        self._down(tree)

    def _down(self, node):
        while node:
            self.waiting.append(node)
            node = node[0]

    def __iter__(self):
        return self

    def __next__(self):
        if not self.waiting:
            raise StopIteration
        _, name, right = self.waiting.pop()
        self._down(right)
        return name


def tree_walk(node):
    if node:
        yield from tree_walk(node[0])
        yield node[1]
        yield from tree_walk(node[2])
```

Its output stands in [PL-14](#pl-14).

Other programs of this page: [`bus.py`](./bus.py) (the scene, and `bus.py all`), [`slow.py`](./slow.py), [`start_again.py`](./start_again.py), [`inside.py`](./inside.py), [`rules.py`](./rules.py) with [`Rules.java`](./Rules.java) and [`rules.js`](./rules.js), [`layers.py`](./layers.py), [`open_walk.py`](./open_walk.py), [`export.py`](./export.py), [`halloween.py`](./halloween.py).

<a id="by-23"></a>
## `BY-23` Break It & Exercises
<!-- Build Your Own |  | Two ways to fool the best walk, and three tools that you can use tomorrow -->
**Break it.** `by_name` passed all 252 cases. Two things that weren't among them fool it:

```python
# Break it: a place made of a name is only as good as the name.
# Run: python3 break_it.py
from step2 import Register, by_name

register = Register(["Ada", "Ada", "Liv", "Zeno"])
print("two children called Ada:   ", *by_name(register))

register = Register(["Ada", "Liv", "Zeno"])
walk = by_name(register)
seen = [next(walk)]
register.remove("Ada")          # the same child, under a corrected name
register.add("Wilma")
print("Ada's name becomes Wilma:  ", *seen, *walk)
```

```text
$ python3 break_it.py
two children called Ada:    Ada Liv Zeno
Ada's name becomes Wilma:   Ada Liv Wilma Zeno
```

There were two children called Ada, and one was never called: "everything behind Ada" jumps over the second. And a child whose name is corrected during the walk comes twice. So a key has to be **unique** and must **not change** during the walk. With two Adas, take a pair, such as (name, class number), as `export.py` does.

**Exercise 1 (easy).** Write `Peek`, a walk that has a `look()`: it shows the next element without taking it. It should also work if an element is `None`.

<details><summary>Answer</summary>

One element is fetched early and kept. An object that nobody else has marks "nothing kept", because `None` could be a real element.

```python
class Peek:
    NOTHING = object()                  # no name of a child can be equal to it

    def __init__(self, source):
        self.walk = iter(source)
        self.kept = self.NOTHING

    def __iter__(self):
        return self

    def __next__(self):
        if self.kept is self.NOTHING:
            return next(self.walk)
        element, self.kept = self.kept, self.NOTHING
        return element

    def look(self, default=None):
        if self.kept is self.NOTHING:
            self.kept = next(self.walk, self.NOTHING)
        return default if self.kept is self.NOTHING else self.kept
```

The file [`ex1.py`](./build/ex1.py) tries it with a `None` in the middle:

```text
$ python3 ex1.py
Ada Ada Ada None Liv Liv nobody
```

</details>

**Exercise 2 (medium).** Merge two sorted walks into one sorted walk, without making a list of either. Test it with an empty one, and with two that never end.

<details><summary>Answer</summary>

Look at both, take the smaller one. If both are equal, the left one goes first. That needs pulling: a collection that pushes would run to its end before the other one gets a word in.

```python

from ex1 import Peek


def merged(left, right):
    left, right, end = Peek(left), Peek(right), object()
    while (a := left.look(end)) is not end and (b := right.look(end)) is not end:
        yield next(right) if b < a else next(left)
    yield from left
    yield from right
```

The rest of [`ex2.py`](./build/ex2.py) runs the three cases:

```text
$ python3 ex2.py
Ada Liv Mirja Mirja Zeno
Liv |
0 0 3 5 6 9 10 12 15
```

</details>

**Exercise 3 (hard).** An export writes rows in pages and then notes the last key as a bookmark. It can crash at any step, and then starts again behind the bookmark. How do you get a file with every row exactly once? Try a crash at every single step.

<details><summary>Answer</summary>

Rows and bookmark go into the same transaction. The core, the whole program is in [`ex3.py`](./build/ex3.py):

```python
def export(db, crash_at, together, page=5):
    """Goes on behind the bookmark. Line `crash_at` of all writing steps is never reached."""
    steps = 0

    def step(*sql):
        nonlocal steps
        steps += 1
        if steps == crash_at:
            raise Crash
        return db.execute(*sql)

    while True:
        last = db.execute("SELECT name, number FROM bookmark").fetchone()
        rows = db.execute("SELECT name, number FROM booking WHERE (name, number) > (?, ?) "
                          "ORDER BY name, number LIMIT ?", (*last, page)).fetchall()
        if not rows:
            return steps
        if together:
            step("BEGIN")
        for row in rows:
            step("INSERT INTO file VALUES (?, ?)", row)
        step("UPDATE bookmark SET name = ?, number = ?", rows[-1])
        if together:
            step("COMMIT")
```

```text
$ python3 ex3.py
bookmark after the rows: 3 of 15 crashes leave a correct file
bookmark with the rows: 21 of 21 crashes leave a correct file
```

With the bookmark noted afterwards, only a crash before the first row of a page is harmless: 3 pages, so 3 of 15 steps. All others write some rows twice. This works because file and bookmark lie in one database. If the rows go to another company, no transaction covers both, and the receiver has to recognize a repeated row by its key.

</details>

# Reference
What to look up when somebody claims the opposite, and where it all comes from.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "The number of rows matches, so the export is complete." | One missing and one doubled row give the right number, see [CO-18](#co-18). Compare the keys. |
| "I'd notice if I changed a list while walking through it." | Python's `list` and JavaScript's `Array` say nothing. Java's `ArrayList` usually throws, and its manual tells you not to rely on it. |
| "`ConcurrentModificationException` means that two threads are involved." | One thread is enough: a loop that deletes from its own list. |
| "Remember a value instead of a position, then you're safe." | Only if the value is unique and doesn't change during the walk. A salary and a state weren't, see [RC-19](#rc-19) and [RC-20](#rc-20). |
| "A generator protects me, it has its own state." | It has its own place, and walks over the same list as everybody else. |
| "Generators are faster than lists." | They save memory and work that nobody wants. For a walk to the end, each generator in a row adds its handover to every element. |
| "Bundles make it fast." | In Python alone they saved about a third. Large gains need work that takes a whole bundle in one call. |
| "The walk reached its end, so it's closed." | Not in every library. RocksDB's iterators hold their files until somebody calls `close()`. |

<a id="rf-25"></a>
## `RF-25` Formulas & Glossary
<!-- Reference |  | The sums of this page in one place, and its words -->
| Question | Formula | Example |
|---|---|---|
| Bad departures for a walk by position, n names | n(n-1)/2 of n(n+1) | n = 6: 15 of 42 |
| Bad arrivals | n(n+1)/2 of (n+1)² | n = 6: 21 of 49 |
| Tries until a walk of w seconds gets through, a change every g seconds on average (e = 2.718) | e^(w/g) | 28 s, 10 s: 16.4 |
| Time until then | g x (e^(w/g) - 1) | 10 s x 15.4 = 154 s |
| Looks per step of a walk by key, n sorted keys | log2 n, rounded up | 2,800: 12 |
| Growth of the log behind an open walk in SQLite's log mode | changes x (page + 24 bytes) | 6,000 x 4,120 = 24.7 MB |

| Word | In plain words |
|---|---|
| **Cursor** | In databases, the walk itself. In web interfaces, a small text that says where to go on. |
| **Fail-fast** | Notices a change and throws an error, on a best effort. |
| **Frame** | The variables of a running or sleeping function, and the line at which it stands. |
| **Generator** | A function with `yield`. It sleeps between two values. |
| **Iterable, iterator** | What can be walked through, and one walk through it. |
| **Key** | A value that identifies an element. As a place it has to be unique and must not change. |
| **Lazy** | Computed only when somebody asks. |
| **Snapshot** | The state of one moment, kept although the original changes. |
| **Weakly consistent** | Whoever stays comes exactly once. Whoever comes or goes meanwhile may appear or not. |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Gamma, Helm, Johnson, Vlissides, "Design Patterns", 1994, chapter "Iterator", with the terms external and internal iterator | `lit` |
| <a id="r2"></a>2 | Python 3.15 documentation, "Built-in Types", iterator types [link](https://docs.python.org/3.15/library/stdtypes.html) | `read` |
| <a id="r3"></a>3 | Rust standard library, trait `Iterator` [link](https://doc.rust-lang.org/std/iter/trait.Iterator.html) | `read` |
| <a id="r4"></a>4 | Schemenauer, Peters, Hetland, PEP 255, "Simple Generators", 2001 [link](https://peps.python.org/pep-0255/) | `read` |
| <a id="r5"></a>5 | Go blog, "Range Over Function Types", 2024, file at a fixed commit [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/blog/range-functions.md) | `read` |
| <a id="r6"></a>6 | Java SE 26, `ConcurrentModificationException` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/ConcurrentModificationException.html) | `read` |
| <a id="r7"></a>7 | OpenJDK 26, `ArrayList.java`, class `Itr` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/ArrayList.java) | `read` |
| <a id="r8"></a>8 | Java SE 26, package `java.util.concurrent` (weakly consistent) [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/package-summary.html) and `CopyOnWriteArrayList` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/CopyOnWriteArrayList.html) | `read` |
| <a id="r9"></a>9 | SQLite, "Write-Ahead Logging" [link](https://www.sqlite.org/wal.html) | `read` |
| <a id="r10"></a>10 | CPython 3.15.0, `listobject.c`, `listiter_next` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/listobject.c) | `read` |
| <a id="r11"></a>11 | CPython 3.15.0, `dictobject.c`, "dictionary changed size during iteration" [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Objects/dictobject.c) | `read` |
| <a id="r12"></a>12 | ECMAScript 2026, `Map.prototype.forEach` [link](https://tc39.es/ecma262/2026/multipage/keyed-collections.html) | `read` |
| <a id="r13"></a>13 | DuckDB documentation, "Execution Format" [link](https://duckdb.org/docs/stable/internals/vector.html) | `read` |
| <a id="r14"></a>14 | van Rossum, Eby, PEP 342, "Coroutines via Enhanced Generators", 2005 [link](https://peps.python.org/pep-0342/) | `read` |
| <a id="r15"></a>15 | PostgreSQL 17, `DECLARE` [link](https://www.postgresql.org/docs/17/sql-declare.html) | `read` |
| <a id="r16"></a>16 | SQLite, "Isolation In SQLite" [link](https://www.sqlite.org/isolation.html) | `read` |
| <a id="r17"></a>17 | McJones (editor), "The 1995 SQL Reunion: People, Projects, and Politics", section System R [link](http://www.mcjones.org/System_R/SQL_Reunion_95/sqlr95-System.html) | `read` |
| <a id="r18"></a>18 | Glasser, "MongoDB queries don't always return all matching documents!", Meteor Blog, June 7, 2016, read in an archived copy [link](https://blog.meteor.com/mongodb-queries-dont-always-return-all-matching-documents-654b6594a827) | `read` |
| <a id="r19"></a>19 | MongoDB manual, "Read Concern snapshot" [link](https://www.mongodb.com/docs/manual/reference/read-concern-snapshot/) | `read` |
| <a id="r20"></a>20 | Confluent forum, "Global state store having uneven disk usage across pods", September 2023 [link](https://forum.confluent.io/t/global-state-store-having-uneven-disk-usage-across-pods/8721) | `read` |
| <a id="r21"></a>21 | RocksDB wiki, "Delete Stale Files" [link](https://github.com/facebook/rocksdb/wiki/Delete-Stale-Files) | `read` |
| <a id="r22"></a>22 | Telford, KIP-989, "Improved StateStore Iterator metrics for detecting leaks" [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-989%3A+Improved+StateStore+Iterator+metrics+for+detecting+leaks) | `read` |
| <a id="r23"></a>23 | Apache Kafka, KAFKA-15541, fixed in 3.8.0 [link](https://issues.apache.org/jira/browse/KAFKA-15541) | `read` |
| <a id="r24"></a>24 | PostgreSQL 17, "Transaction Isolation" [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r25"></a>25 | PyPy documentation, "Differences between PyPy and CPython", garbage collection [link](https://doc.pypy.org/en/latest/cpython_differences.html) | `read` |
| <a id="r26"></a>26 | MDN, "for...of", early exit and `return()` [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Statements/for...of) | `read` |
| <a id="r27"></a>27 | CPython 3.15.0, `bytecodes.c`, `_PyForIter_VirtualIteratorNext`, which 3.14.0 doesn't have [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Python/bytecodes.c) | `read` |
