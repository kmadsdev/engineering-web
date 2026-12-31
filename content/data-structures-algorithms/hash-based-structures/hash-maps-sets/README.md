<!-- HP-04.15 | deep | L -->
# Hash Maps & Sets
`HP-04.15` [Data Structures & Algorithms](../../README.md) › Data Structures › Hash-Based Structures · about 79 minutes

A hash map finds one thing among a million without searching: it calculates from the name where the thing must be. Websites that remember who's logged in, databases and all common programming languages stand on it. After this page you can explain the trick at dinner, use the maps of your language without their traps, read the memory of a real one byte by byte, and build your own in 151 lines.

**Needs**: [Arrays & Dynamic Arrays](../../linear-structures/arrays-dynamic-arrays/README.md), [Hash Functions](../hash-functions/README.md). **Leads to**: [Collision Handling](../collision-handling/README.md), [Load Factor & Rehashing](../load-factor-rehashing/README.md), [Design a Concurrent HashMap](../../../low-level-design/concurrency-problems/design-a-concurrent-hashmap/README.md), [Hash Indexes](../../../data-storage/index-types/hash-indexes/README.md), [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Theatre Cloakroom</a></td><td>How to find one coat among 400 without looking for it</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Guests, One Hook</a></td><td>What to do when the place is taken, and why a leaving coat needs a red clip</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Hooks to Slots</a></td><td>The same cloakroom inside a computer, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Map Operations -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Map Operations</h3>
    <h8>Hang up, find, give back</h8></td>
    <td nowrap><code>MO-04</code></td><td><a href="#mo-04">Keys, Hashes & Slots</a></td><td>How a word or a number becomes a slot number</td></tr>
    <tr><td nowrap><code>MO-05</code></td><td><a href="#mo-05">Insert, Lookup & Delete</a></td><td>The three operations slot by slot, with a collision and a tombstone</td></tr>
    <tr><td nowrap><code>MO-06</code></td><td><a href="#mo-06">Load Factor & Growth</a></td><td>How full a table may get, and what it costs to make it larger</td></tr>
    <tr><td nowrap><code>MO-07</code></td><td><a href="#mo-07">Chaining & Open Addressing</a></td><td>Two answers to a collision, and which one your language chose</td></tr>
    <!-- Map Usage -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Map Usage</h3>
    <h8>Rules for the one who uses it</h8></td>
    <td nowrap><code>MU-08</code></td><td><a href="#mu-08">Hash & Equality Contract</a></td><td>What a key must promise, and how a key that changes gets lost</td></tr>
    <tr><td nowrap><code>MU-09</code></td><td><a href="#mu-09">Entry API</a></td><td>Read and change an entry with one search instead of two</td></tr>
    <tr><td nowrap><code>MU-10</code></td><td><a href="#mu-10">Iteration Order</a></td><td>Which order is promised, and why Go makes it random on purpose</td></tr>
    <tr><td nowrap><code>MU-11</code></td><td><a href="#mu-11">Hash Sets</a></td><td>Maps without values, and why some libraries still store a dummy</td></tr>
    <tr><td nowrap><code>MU-12</code></td><td><a href="#mu-12">Key Types</a></td><td>What a good key looks like, and when to store its hash</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 41 minutes</td></tr>
    <!-- Lookup Path -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lookup Path</h3>
    <h8>From a key to its value</h8></td>
    <td nowrap><code>LP-13</code></td><td><a href="#lp-13">Lookup Steps</a></td><td>Hash, group, tag, compare, in 5 steps with their cycles</td></tr>
    <tr><td nowrap><code>LP-14</code></td><td><a href="#lp-14">Cache Misses per Lookup</a></td><td>How many cache lines a hit and a miss touch, and when that hurts</td></tr>
    <tr><td nowrap><code>LP-15</code></td><td><a href="#lp-15">Table Size vs Lookup Time</a></td><td>The same steps at every size, and 11.5 times the time</td></tr>
    <!-- Swiss Tables -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Swiss Tables</h3>
    <h8>Sixteen hooks in one look</h8></td>
    <td nowrap><code>ST-16</code></td><td><a href="#st-16">SIMD Group Probing</a></td><td>16 tags in one compare, looked up by hand</td></tr>
    <tr><td nowrap><code>ST-17</code></td><td><a href="#st-17">Tag False Positives</a></td><td>How often a tag lies, and how many groups a lookup probes</td></tr>
    <tr><td nowrap><code>ST-18</code></td><td><a href="#st-18">Control Bytes</a></td><td>Empty, deleted or full in 8 bits, and whose encoding it is</td></tr>
    <tr><td nowrap><code>ST-19</code></td><td><a href="#st-19">Tombstones</a></td><td>When a delete may write "empty" and when it must leave a tombstone</td></tr>
    <tr><td nowrap><code>ST-20</code></td><td><a href="#st-20">Memory Layout</a></td><td>Offsets, alignment and the mirrored first group</td></tr>
    <!-- Maps by Language -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Maps by Language</h3>
    <h8>What an entry really is</h8></td>
    <td nowrap><code>LM-21</code></td><td><a href="#lm-21">Python Dict</a></td><td>Two arrays, small indexes plus dense entries, and order for free</td></tr>
    <tr><td nowrap><code>LM-22</code></td><td><a href="#lm-22">Java HashMap</a></td><td>Linked nodes, trees for bad buckets, and 88 bytes for 16</td></tr>
    <tr><td nowrap><code>LM-23</code></td><td><a href="#lm-23">Go Map</a></td><td>Swiss groups of 8 in many small tables that split, since 1.24</td></tr>
    <tr><td nowrap><code>LM-24</code></td><td><a href="#lm-24">F14 & Boost unordered_flat_map</a></td><td>14 or 15 tags per group, and overflow marks instead of tombstones</td></tr>
    <tr><td nowrap><code>LM-25</code></td><td><a href="#lm-25">std::unordered_map</a></td><td>Slow by contract: buckets and stable addresses are in the standard</td></tr>
    <!-- Limits & Scale -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Limits & Scale</h3>
    <h8>What it costs when it grows</h8></td>
    <td nowrap><code>LS-26</code></td><td><a href="#ls-26">Memory per Entry</a></td><td>16 bytes of data that cost 19 or 97, by size and by language</td></tr>
    <tr><td nowrap><code>LS-27</code></td><td><a href="#ls-27">Small Map Optimization</a></td><td>Up to which size a plain scan beats a table, and why it depends</td></tr>
    <tr><td nowrap><code>LS-28</code></td><td><a href="#ls-28">Perfect Hashing</a></td><td>No collisions and a few bits per key, if the keys never change</td></tr>
    <tr><td nowrap><code>LS-29</code></td><td><a href="#ls-29">Hash Join & Aggregation</a></td><td>Why database engines write their own tables</td></tr>
    <tr><td nowrap><code>LS-30</code></td><td><a href="#ls-30">Billion-Entry Tables</a></td><td>What changes at 34 GiB: growth, pages, and the TLB</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three failures and their causes</h8></td>
    <td nowrap><code>RC-31</code></td><td><a href="#rc-31">Hash Flooding in 2011</a></td><td>2 MB of form fields that kept a server busy for 44 minutes</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Endless Loop in Java HashMap</a></td><td>Two threads grow one map, and a lookup never ends</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Quadratic Copy in Rust</a></td><td>Copying one map into another took longer per entry, the more there were</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one slot to a dict</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">Hash Map in Five Steps</a></td><td>Slots, collisions, deletion, growth and a measurement, each step runs</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">Two Ways to Break It</a></td><td>Delete without a tombstone, and one hash for all keys</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Exercises</a></td><td>Five changes, from ten minutes to an afternoon, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 4 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-37</code></td><td><a href="#rf-37">Common Mistakes</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Formulas</a></td><td>Five formulas to size and judge a table</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Hash Map Implementations</a></td><td>Layout, limit, order, stable addresses and bytes per entry of 10 maps</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
The cloakroom of a theatre, on an evening with 400 guests. No computer needed.

<a id="id-01"></a>
## `ID-01` Theatre Cloakroom
<!-- The Idea | A scene | How to find one coat among 400 without looking for it -->
The play is over, and 400 people want their coats. There are no paper tickets in this theatre, because people lose them. A guest comes to the counter and says: "The long blue one, please." How does the attendant find it?

![A clothes rail in front of a red wall. A row of identical white hangers and not one coat](./figures/cloakroom.jpg)

*Figure 1: The hangers all look the same. Nothing about a hanger says whose coat it will carry, so the rule has to come from somewhere else. Here in a restaurant in Salzburg. Photo: Викидим, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Cloakroom.jpg). Cropped and scaled down.*

**Without a rule**, the attendant walks along the rail and looks at coat after coat. Sometimes it's the third one, sometimes the last one. On average it takes 200 looks for one coat. The guests at the end of the line miss their train.

**With a rule**, the attendant asks for something that every guest knows by heart: their phone number. The rail has 1,000 hooks, numbered from 000 to 999. The last three digits of the phone number are the hook. Ana's number ends in 2 483. The attendant pins a slip with her phone number to the collar and hangs the coat on hook 483. (The pictures show the last four digits of each slip.)

After the play Ana says her number again. The attendant walks straight to hook 483 and reads the slip. The same number: that's the coat. Another number: somebody else's coat. An empty hook: there's no coat of hers here.

![Two clothes rails. Above, the attendant walks past nine coats before the right one. Below, a guest says "2 483, please" and an arrow goes straight to hook 483](./figures/walk.svg)

*Figure 2: Above, the attendant searches. Below, they calculate where the coat must be and go there. The second way takes the same time for 40 coats and for 400.*

Look at what the rule does. Nobody writes a list, and nobody remembers anything. The attendant works out the place when the coat comes, and works out **the same place again** when the guest comes back. That's the whole trick. But what if two guests have the same three digits?

<a id="id-02"></a>
## `ID-02` Two Guests, One Hook
<!-- The Idea |  | What to do when the place is taken, and why a leaving coat needs a red clip -->
Cleo's phone number ends in 7 483. Her hook is also 483, and Ana's coat hangs there. The attendant doesn't panic: they take the next free hook, 484. Then comes Dan with 1 483. Hooks 483 and 484 are taken, so his coat goes on 485.

![Five pictures of hooks 480 to 487, a slip with a number on every coat. Ana hangs on 483. Cleo finds it taken and gets 484. Dan finds both taken and gets 485. Cleo leaves, hook 484 is empty, and the attendant stops there although Dan's coat hangs on 485. With a red clip on 484 the attendant goes on and finds it](./figures/hooks.svg)

*Figure 3: Three guests want hook 483. Follow the arrows: hanging up a coat and finding it again take the same way. An empty hook in the middle breaks that way, and a red clip keeps it whole.*

- **Finding a coat again.** Dan comes back and says 1 483. The attendant goes to 483 and reads the slip: 2 483, that's Ana's. Next hook: 7 483, Cleo's. Next hook: 1 483, yes. Three looks instead of one, and still far from 200.
- **When may the attendant stop looking?** At the first empty hook. If Dan's coat were here, it would hang on that hook, because it would have been the next free one. So an empty hook means: this coat isn't here.
- **The red clip.** Now Cleo goes home early, and hook 484 is empty. Dan asks for his coat. The attendant looks at 483, then at 484, sees an empty hook and says: "Sorry, your coat isn't here." But it hangs on 485! That's why the attendant puts a red clip on Cleo's hook: **was taken**. It means: go on, there may be more behind it. A new coat may use that hook again.
- **A full rail.** With 400 coats on 1,000 hooks, about 80 guests find their hook taken. Most coats are found at the first look, a few at the second or third. With 990 coats nearly every hook is taken, and the attendant walks a long way to the next free one. So before the rail gets that full, the theatre buys a longer one: 10,000 hooks and the last **four** digits. Then every coat has to move once, because every coat gets a new number. That's a bad quarter of an hour, and then everything is quick again.

![Above, a rail with hooks 480 to 487, where Cleo and Dan hang next to Ana's hook 483. Below, a rail with 10,000 hooks, where Dan hangs on 1 483, Ana on 2 483, Eva on 5 480, Cleo on 7 483 and Ben on 9 487](./figures/longer-rail.svg)

*Figure 4: Before the rail gets full, a longer one is bought. Every coat moves once, and with one more digit these three no longer want the same hook.*

You now know everything a hash map does. What's missing are the names that programmers use.

<a id="id-03"></a>
## `ID-03` From Hooks to Slots
<!-- The Idea |  | The same cloakroom inside a computer, its eight words, and where you used it today -->
A computer has the same problem all day. Your phone holds a thousand contacts, and you type one name. A website has a million visitors, and each click has to be matched with the right person. Nobody wants to look at a million things for one click. So programs use a cloakroom, and it's called a **hash map**.

| In the theatre | In the computer | In one sentence |
|---|---|---|
| The phone number that the guest says | **Key** | What you know and search with: a name, a number, a word. |
| The coat | **Value** | What you want to get back: a phone number, a shopping cart, a price. |
| The rail | **Table** | A row of numbered places in the computer's memory. |
| A hook | **Slot** | One place in the table. It holds one key with its value, as the hook holds the slip and the coat, or nothing. |
| Taking the last three digits | **Hash** | A calculation that makes a number out of a key, always the same number for the same key. |
| Ana and Cleo both want 483 | **Collision** | Two keys want the same slot. It's normal and happens all the time. |
| The red clip "was taken" | **Tombstone** | A mark in a slot whose key was deleted: go on searching. |
| The longer rail | **Growth** | A bigger table, into which every key moves once. |

If you only want to know whether somebody is on a list, you need the keys but no values. That's a **set**, such as the guest list at a door.

- **Where the picture stops being true.** A key is often a word, and words have no last three digits. So a computer first turns the word into a large number, and it does that so thoroughly that "Ana" and "Anna" land far apart. And a computer makes the longer rail many times while it works, without telling anybody. You'll see what that costs.
- **Where you've met it.** A website recognized you after you logged in: your browser sent it a long number, and the site looked up who that is. A spell checker can look up every word that you type in such a table.

**In one breath**: The hook is calculated from the guest's number, so nobody has to search. If it's taken, the coat goes on the next free hook, and whoever looks for it walks the same way, until a slip fits or a hook is empty. That's why a coat that leaves puts a red clip on its hook, or the search would end too early, and why a rail that gets too full is replaced by a longer one.

How does the computer do the three things of the attendant, hang up, find and give back, and what do you have to know when you use such a map in your own program?

# Level 2: How it works
The same cloakroom with 8 slots, as a program sees it. After that: how to use a map without its traps.

## Reference table
This is the **small table**. Every step of this level can be followed by hand in it. Level 3 has a large one. Behind the numbers of this page stands where they come from: **set** is chosen for the example, **calc** is computed here, **typ** is a typical value.

| Parameter | Value | Origin |
|---|---|---|
| Table | 8 slots, a slot holds a key and a value of 8 bytes each (a **byte** is 8 bits, enough for one letter) | set |
| Keys | the last four digits of a phone number: Ana 2483, Ben 9487, Cleo 7483, Dan 1483, Eva 5480, Finn 6486 | set |
| Limit | the table grows when more than 2/3 of its slots would be used | set |
| Computer for calculated times, **REF-M** | a server processor that makes 3.7 billion steps (**cycles**) per second. One look into its nearest memory takes 4 cycles, one into main memory 370 | set, typ |
| Computer for measured times, **LAB-MAC** | a laptop, Apple M1 Max, Python 3.14.7 | the computer used |

<a id="mo-04"></a>
## `MO-04` Keys, Hashes & Slots
<!-- Map Operations | Hang up, find, give back | How a word or a number becomes a slot number -->
The attendant used the last digits of a number. With only 10 hooks, one digit would do: 2483, 7483 and 1483 would all go to hook 3. A computer does the same, but it writes numbers with two digits instead of ten, 0 and 1. One such digit is called a **bit**, and 2483 is 100110110011. Three bits can say 8 different things, 000 to 111. So for a table with 8 slots the computer reads the last three bits.

![Above, the key 2483 with its hash 2483 written as 100110110011, the last three digits 011 which are 3, and a table with 8 slots where slot 3 holds Ana. Below, the keys "Ana" and "Anna" with their very different hashes, which lead to slots 7 and 4](./figures/parts.svg)

*Figure 5: From the key to the slot in three small calculations. No step looks at any other entry of the table. "Ana" and "Anna" differ by one letter, and their hashes have nothing in common.*

1. **Hash**: a function turns the key into a large number. For a small whole number Python takes the number itself. For a word it mixes all letters and a secret that changes at every start of the program.
2. **Slot number**: the last bits of that number. In code: `hash(key) % 8`. The sign `%` means: divide and keep only the remainder. For 2483 it's 3, since 2483 = 310 × 8 + 3. Real tables have 8, 16, 32 and so on slots, because then no division is needed. It's like dividing by 100 in decimal: the remainder of 2,483 is 83, you just read the last two digits. With 8 slots the computer just reads the last three bits, in one cycle.
3. **Compare**: the slot holds the full key, not only the value. The three bits say where to look. Only the full key says whether it's the right entry.

In a phone book the name is the key. Two runs of the same line:

```text
$ python3 -c 'for name in ("Ana", "Anna"): print(name, hash(name), hash(name) % 8)'
Ana -744132382083620753 7
Anna 8222769465070143228 4
$ python3 -c 'for name in ("Ana", "Anna"): print(name, hash(name), hash(name) % 8)'
Ana 4099705019941881340 4
Anna -7364455314754253461 3
```

- **The same word, two runs, two hashes.** Inside one run it's always the same, and that's all the table needs. So never write a `hash()` into a file or a database. Why there is a secret at all is a story of its own: [`RC-31`](#rc-31).
- **What makes a good hash** is a subject of its own: [Hash Functions](../hash-functions/README.md).

Sources: [[12]](#r12)[[50]](#r50)

<a id="mo-05"></a>
## `MO-05` Insert, Lookup & Delete
<!-- Map Operations |  | The three operations slot by slot, with a collision and a tombstone -->
All three operations are the walk of the attendant: start at the home slot and go on until the key or an empty slot appears. Here is the evening of Dan and Cleo in slow motion.

![Slow motion in 8 steps. Dan is inserted: slot 3 is taken by Ana, slot 4 by Cleo, slot 5 is empty and takes him. Cleo is deleted and slot 4 becomes a tombstone. Dan is looked up: slot 3 is Ana, slot 4 is the tombstone, slot 5 is Dan](./figures/small-table.svg)

*Figure 6: Insert, delete and lookup start at the same slot and take the same way. The tombstone in slot 4, the red clip of the theatre, keeps the way open.*

| Operation | Cycle on REF-M | Slot | What's there | Decision |
|---|---:|---:|---|---|
| Insert Dan, 1483 = ...011 | 6 | 3 | 2483, Ana | other key, go on |
| | 11 | 4 | 7483, Cleo | other key, go on |
| | 16 | 5 | empty | write 1483, Dan |
| Delete Cleo, 7483 = ...011 | 6 | 3 | 2483, Ana | other key, go on |
| | 11 | 4 | 7483, Cleo | found: write the tombstone |
| Look up Dan | 6 | 3 | 2483, Ana | other key, go on |
| | 11 | 4 | tombstone | go on |
| | 16 | 5 | 1483, Dan | equal: found |

**The times (calc)**: a **cycle** is one tick of the processor's clock, and REF-M makes 3.7 of them in a nanosecond, a billionth of a second. The table is small enough for the **L1 cache**, a tiny and very fast memory inside the processor for the things used last. So: 1 cycle for the last three bits, then for each slot 4 cycles to load it and 1 to compare. Three slots are 1 + 3 × 5 = 16 cycles = 4.3 ns. A real processor begins the next step before the last one is finished, so read this as an upper count. The arithmetic is in [arithmetic.py](arithmetic.py).

```mermaid
flowchart LR
    S["hash(key) % slots"] --> L{"What's in the slot?"}
    L -->|empty| N["not in the table"]
    L -->|the key| F["found"]
    L -->|tombstone| X["next slot"]
    L -->|other key| X
    X --> L
```

*Figure 7: The whole lookup is one question, asked again and again. Only "empty" and "the key" end it.*

- **An insert** asks the same question first, because the key could be there already. Then it replaces the value. Otherwise it takes the first tombstone it passed, or the empty slot at the end.
- **A table without any empty slot** would send a search for a missing key round and round. So every real table keeps some slots empty.

Sources: [[1]](#r1) for the cycles of the instructions. Run: [build/hashmap.py](build/hashmap.py) `step2` and `step3`

<a id="mo-06"></a>
## `MO-06` Load Factor & Growth
<!-- Map Operations |  | How full a table may get, and what it costs to make it larger -->
A rail with 990 coats on 1,000 hooks still works, but nobody finds a free hook nearby. The **load factor** says how full a table is: used slots divided by all slots. With it grow the runs of taken slots, and every search has to walk along them.

![Graph of looks per search against the load. For a missing key the curve goes from 1 to 2.5 at half full, 8.5 at three quarters and 200 at 95 percent. For a key that is there it stays at 10. Probing in groups of 16 stays below 2](./figures/probes.svg)

*Figure 8: Up to two thirds a search is cheap. At 95 % a search for a missing key looks at 200 slots. Curves: the formula of Donald Knuth for "take the next slot", if the keys are spread by chance. Large dots: counted by build/hashmap.py step5 with 65,536 slots. Green: groups of 16 slots, counted by bench.c, the method of Level 3.*

| Load | Key there, counted | Formula | Key not there, counted | Formula |
|---:|---:|---:|---:|---:|
| 0.25 | 1.17 | 1.17 | 1.39 | 1.39 |
| 0.5 | 1.50 | 1.50 | 2.51 | 2.50 |
| 0.75 | 2.52 | 2.50 | 8.49 | 8.50 |
| 0.875 | 4.54 | 4.50 | 31.22 | 32.50 |
| 0.95 | 10.84 | 10.50 | 198.53 | 200.50 |

**One row by hand**, load 0.75: one slot in four is free, 1 / (1 − 0.75) = 4. A key that's there: (1 + 4) / 2 = 2.5 looks. A key that isn't: (1 + 4²) / 2 = 8.5. The square is the reason why missing keys suffer first: they have to walk to the end of the run.

So a table grows **before** it's full. A Python dict does it at 2/3, Java's `HashMap` at 3/4. The newest kind, called Swiss table and used by Rust, Go and Google's C++ library, waits until 7/8. It keeps a short note about each slot and checks 8 or 16 notes at once: Level 3 shows how.

![The old table with 8 slots in the middle, the 16 new slots above and below. Ana goes up and stays in slot 3. Eva goes down to 8, Cleo to 11, Dan to 12 and Ben to 15. Cleo and Dan both want 11. Finn is new in slot 6](./figures/growth.svg)

*Figure 9: With one more binary digit Ana (3) and Cleo (11) no longer want the same slot. Cleo and Dan still do, so Dan goes to 12. Growth removes some collisions, not all.*

- **What growth costs**: one insert has to move all entries. But after a doubling there's room for as many new ones, so spread over all inserts it's about one or two extra moves for each. The single slow insert remains, and a game or a trading system feels it. The remedies are in [Load Factor & Rehashing](../load-factor-rehashing/README.md).
- **What you can do**: if you know that a million entries will come, say so at the start (`new HashMap<>(1_400_000)`, `reserve(1000000)` in C++). Then nothing moves.
- **Tombstones count as used.** A table with many deletes has to clean up now and then, even if it never gets more entries.

Sources: [[4]](#r4)[[12]](#r12)[[13]](#r13)[[51]](#r51). Run: [build/hashmap.py](build/hashmap.py) `step4` and `step5`

<a id="mo-07"></a>
## `MO-07` Chaining & Open Addressing
<!-- Map Operations |  | Two answers to a collision, and which one your language chose -->
There are two ways to deal with a taken hook. Take the next one, as the attendant does. Or hang a chain on the hook, and all coats with the same number go on that chain. In memory a chain is made of **pointers**: notes that say at which place the next thing lies.

![Left: chaining, where slot 3 points to Ana, who points to Cleo, who points to Dan. Right: open addressing, where Ana, Cleo and Dan sit in slots 3, 4 and 5 of one array](./figures/two-ways.svg)

*Figure 10: The same five guests. Left, slot 3 holds a list. Right, everybody has a slot of the table itself.*

| | Chaining | Open addressing |
|---|---|---|
| Used by | Java `HashMap`, C++ `std::unordered_map` | Python `dict`, Rust, Go, C++ libraries by Google, Meta and Boost |
| An entry | an object of its own, somewhere in memory | lies in the table |
| To reach the third key of a slot | follow three pointers, each to another place in memory | read three neighbors |
| Delete | take it out of the list, no tombstone | tombstone, or a trick that avoids it |
| A nearly full table | gets slowly worse | gets quickly worse, see Figure 8 |
| An entry's address | never changes, so others may point to it | changes when the table grows |

**Which one to take**: you rarely choose, the language did. Where you do choose, as in C++, take open addressing (libraries call it a **flat map**, because everything lies in one plain array), unless something holds pointers into the map while it grows. The reason is how memory works: a pointer to somewhere else can cost 100 ns, the neighbor is often already there. The variants of "next slot" are in [Collision Handling](../collision-handling/README.md).

Sources: [[3]](#r3)[[6]](#r6)[[12]](#r12)[[13]](#r13)[[24]](#r24)

<a id="mu-08"></a>
## `MU-08` Hash & Equality Contract
<!-- Map Usage | Rules for the one who uses it | What a key must promise, and how a key that changes gets lost -->
If a guest changes the phone number during the play, the attendant goes to the wrong hook, and the coat is lost although it's still there. A table finds a key only if equal keys have equal hashes, and if a key's hash never changes while it's inside. A key that can be changed after it was made is called **mutable**. Here a Java program puts the list [1, 2] into a set and then adds a 3 to the list:

```text
var key = new ArrayList<>(List.of(1, 2));  set.add(key);  key.add(3);      Mem.java on LAB-MAC

mutated key: contains=false size=1 remove=false first==key true
```

- The last value is the proof: the first element of the set **is** that object, and still `contains` says no. It can't be removed by key, so it leaks until the set is cleared.
- **The rule has one direction.** Equal keys must have equal hashes. Equal hashes don't have to mean equal keys, that's a normal collision.
- Java's documentation warns of mutable keys, but nothing checks it. Python refuses lists as keys. Rust's compiler refuses most programs that would change a key inside a map, and its documentation calls the rest a logic error. What happens then isn't specified, but it stays inside that map and is never "undefined behavior", in which other data of the program could be damaged too. The documentation lists panics (the program stops), wrong results, aborts, memory leaks and calls that never end.

Sources: [[13]](#r13)[[20]](#r20). Run: [Mem.java](Mem.java)

<a id="mu-09"></a>
## `MU-09` Entry API
<!-- Map Usage |  | Read and change an entry with one search instead of two -->
"Is there a coat on 483? No? Then hang this one there." If you ask first and write afterwards, the attendant walks twice. An entry API returns the place it found, so the second step starts there. Here a program collects the orders of each customer:

```python
if customer not in orders:                         # search 1
    orders[customer] = []                          # search 2, only for a new customer
orders[customer].append(order)                     # one more search

orders.setdefault(customer, []).append(order)      # the same with one search
```

```text
$ python3 entry.py                 searches, counted on Python 3.14.7
                                  new key  known key
if k not in d: ...; d[k].append(x)      3          2
d.setdefault(k, []).append(x)           1          1
d[k] = d.get(k, 0) + 1                  2          2
defaultdict(int): d[k] += 1             3          2
```

- **The last two lines are counters**, and neither gets by with one search: `d[k] += 1` reads and then writes, and each is a search of its own. A `defaultdict` is a dict that makes the first value by itself. That saves you typing, not searching. C++, Rust and Java can count with one: [`RF-39`](#rf-39).
- **What it saves**: the second search finds its place in the cache already. So it saves the cheap one, about 22 ns on LAB-MAC when each lookup waits for the last ([`LS-27`](#ls-27)), and one more hash of the key. For long strings that hash is the larger part. It pays most when the first value is expensive to make.
- **It doesn't make a shared map safe.** A program can have several workers at once, called threads. If two of them look for the same missing key and then both write, one write is lost: a race. That needs a map whose "look and write" can't be interrupted by another thread (it's **atomic**), see [Design a Concurrent HashMap](../../../low-level-design/concurrency-problems/design-a-concurrent-hashmap/README.md).

Run: [entry.py](entry.py), **calc**

<a id="mu-10"></a>
## `MU-10` Iteration Order
<!-- Map Usage |  | Which order is promised, and why Go makes it random on purpose -->
Walk along the rail and read out the names: they come in the order of their phone digits, which means in no order at all. A program that relies on an order the map never promised works until the next version.

| Map | Order | Kind of promise |
|---|---|---|
| Python `dict` | insertion. An update keeps the place, delete and insert goes to the end | documented |
| JavaScript `Map` | insertion | language standard |
| Java `HashMap` | none, and it can change over time | documented |
| Java `LinkedHashMap` | insertion | documented |
| C++ `std::unordered_map` | none, a rehash changes it | standard |
| Go `map` | none, the runtime starts each loop at a random place | explicitly randomized |
| Rust `HashMap` | none, and a random seed changes it from map to map | documented |

- **Why random is kind**: a test that depends on the order fails on the first day instead of after the next upgrade.
- **Where it bites**: whenever a map is written out as text and the text is compared or signed. Two equal maps can give two different texts. Sums of decimal fractions depend on the order too, because each step is rounded. Sort the keys first.

Sources: [[6]](#r6)[[11]](#r11)[[13]](#r13)[[20]](#r20)[[24]](#r24)[[25]](#r25)

<a id="mu-11"></a>
## `MU-11` Hash Sets
<!-- Map Usage |  | Maps without values, and why some libraries still store a dummy -->
A set is a guest list: it answers only "is this name on it?". Whether it also saves memory depends on whether the library removed the value or only hides it.

| Set | What's stored per key | Consequence |
|---|---|---|
| Rust `HashSet`, `absl::flat_hash_set` (Google's C++ library) | the key | 8-byte keys: 8 + 1 byte for the note = 9 bytes per slot, instead of 17 with an 8-byte value (**calc**) |
| Java `HashSet` | a full `HashMap` node (the object that holds one entry) whose value is one shared object, `PRESENT` | a set costs the same table and nodes as a map |
| Python `set` | key and hash, 16 bytes per slot, open addressing | 33.55 bytes per entry for 1,000,000 ints (measured), against 41.94 for a dict, both without the objects |

- **Set operations**: an intersection (the names that are on both lists) walks the smaller set and looks up each name in the larger one, so its cost follows the smaller side.
- **If "probably" is enough**, there's something smaller: a [Bloom filter](../../probabilistic-structures/bloom-filters/README.md), a row of bits that stores no keys. It answers "surely not" or "probably yes". With a wrong yes for 1 % of the missing keys it needs about 10 bits per key. The set of the first row needs 82 to 151: 9 bytes are 72 bits per slot, divided by a load between 87.5 % and 47.7 % (**calc**).

Sources: [[3]](#r3)[[14]](#r14)[[20]](#r20). Run: [mem.py](mem.py)

<a id="mu-12"></a>
## `MU-12` Key Types
<!-- Map Usage |  | What a good key looks like, and when to store its hash -->
A short number is a good key, a long text a more expensive one: the attendant has to read all of it, once to calculate and once to compare. Many tables avoid part of that by keeping the hash or a piece of it.

| Where the full hash is kept | Example | What it saves |
|---|---|---|
| In the key object | Java `String`, Python `str` | hashing the same string twice |
| In the entry | Java `Node.hash`, Python's 24-byte entry | hashing all keys again when the table grows, and most compares |
| Only 7 bits of it | Swiss tables | memory. Growing hashes every key again |

- **With a full 32-bit hash in the node**, a wrong key passes once in 2³² times. With only 7 bits of it once in 128 times, and then a long key costs a full compare.
- **Compare the length first**: strings of different length can't be equal, and the length lies next to the pointer.
- **Composite keys**: mix both parts. Just adding them makes (1, 2) and (2, 1) collide. Joining strings needs a separator or a length, or ("ab", "c") equals ("a", "bc").

Sources: [[10]](#r10)[[13]](#r13)[[27]](#r27)

You can use a map now. But the small table had 8 slots and everything lay close at hand. What happens with a million entries, when every look into memory costs as much as 370 simple steps?

# Level 3: Under the hood
One table with a million sessions, from the first nanosecond to the last byte. Then the maps of five languages, their limits, and three days on which they failed.

## Reference: the large table
| Parameter | Value | Origin |
|---|---|---|
| Entries | 1,000,000 sessions, key 8 bytes, value 8 bytes | set |
| Slots | 2²¹ = 2,097,152, because 2²⁰ × 7/8 = 917,504 is too few | calc |
| Load | 1,000,000 / 2,097,152 = 47.7 % | calc |
| Size | 2²¹ × (16 + 1) bytes = 34 MiB, of which 2 MiB are control bytes | calc |
| Encoding | the one of Rust's hashbrown: tag = top 7 bits of the hash | set |
| Hash | the finalizer of MurmurHash3: 3 shifts with xor, 2 multiplications | set |
| REF-M | one core of an EPYC 9354 (Zen 4), 3.7 GHz, 64-byte lines. L1 4 cycles, L2 (1 MiB) 14, L3 (32 MiB) 50, main memory (DRAM) 100 ns = 370 cycles | set, typ |
| LAB-MAC | Apple M1 Max, performance core, 128-byte lines, 128 KiB L1, 12 MiB L2, pages of 16 KiB, clang 21 `-O2`, Python 3.14.7, Java 26.0.1, Node 26.14.0 | the computer used |

The cycles of REF-M are arithmetic on manual values. The nanoseconds of LAB-MAC are measured. They never share a column.

**Words of this level.** **Group**: the 16 slots that one step checks together. **Tag**: 7 bits of the hash, kept in a byte next to the table. **Control byte**: that byte, which says empty, deleted, or full with this tag. **Limit**: the load at which the table grows. A table built this way is called a **Swiss table**.

- **Don't mix up tombstone and tag.** The tombstone is the red clip: a deleted slot. The tag is a small number made from the guest's number, written on a strip of paper above the rail.
- **Bytes are written in hexadecimal** from here on: two characters per byte, each from 0 to 9 or a to f. So `52` is 5 × 16 + 2 = 82, and `ff` is 255, all 8 bits set.

**From one walk to one look.** Here is the table of Figure 6 once more, after Cleo has left, now with a strip above it. Each full slot has its tag there, an empty one `ff`, and the tombstone `80`.

![Eight bytes above eight slots: 25 for Eva, ff, ff, 40 for Ana, 80 for the tombstone, 51 for Dan, ff, 4f for Ben. The eight bytes from slot 3 on are compared with 51, only slot 5 matches, and only slot 5 is opened](./figures/strip.svg)

*Figure 11: Dan's walk over three slots becomes one look at the strip. The slots stay those of Figure 6, the last three bits of the number. The tags are computed by arithmetic.py with the hash of Level 3.*

| Dan's lookup, 1483 | Slot by slot, Level 2 | With a strip |
|---|---|---|
| Start | slot 3, from the last three bits | slot 3, and the tag 51 |
| Slot 3, Ana | opened: other key, go on | `40` isn't `51`: not opened |
| Slot 4, tombstone | opened: go on | `80` isn't `51`: not opened |
| Slot 5, Dan | opened: equal, found | `51` = `51`: opened, equal, found |
| Looks | 3, one after the other | 1 at eight bytes of the strip, 1 at a slot |

A real Swiss table does this with 16 slots at once, and with a million guests instead of four.

**The example of this level.** The theatre has a website now, and 1,000,000 guests are logged in. Dan's session has the id `5b664c4985534a37`, which takes the place of his 1483. It's looked up ([`ST-16`](#st-16)), deleted ([`ST-19`](#st-19)) and looked up again. All bytes come from [group.c](group.c), which uses the table in [swiss.h](swiss.h) (66 lines).

<a id="lp-13"></a>
## `LP-13` Lookup Steps
<!-- Lookup Path | From a key to its value | Hash, group, tag, compare, in 5 steps with their cycles -->
The attendant calculates for a moment and then walks. A processor does the same: about 20 cycles of arithmetic and two loads from memory, and the loads decide the time.

| Step | What happens | Cycles on REF-M | Origin |
|---:|---|---:|---|
| 1 | Hash the key: 3 × (shift, xor) + 2 × multiply | 3 × 2 + 2 × 3 = 12 | calc from [[1]](#r1) |
| 2 | Low 21 bits give the start slot. Load 16 control bytes there. Meanwhile spread the tag over a vector register (6 cycles) | 1 + load | calc from [[1]](#r1) |
| 3 | Compare 16 tags, collect the 16 results as bits | 1 + 3 = 4 | [[1]](#r1) |
| 4 | Find the first set bit, add it to the start, load that slot | 2 + load | calc from [[1]](#r1) |
| 5 | Compare the full key. Equal: done. Otherwise the next bit, or the next group if this one has no empty slot | 1 | [[1]](#r1) |

| Where the two loads end (**calc**) | Cycles | Time on REF-M |
|---|---:|---:|
| Both in L1 | 20 + 6 + 4 = 30 | 8 ns |
| Both in L3 | 20 + 50 + 50 = 120 | 32 ns |
| Control bytes in L3, slot in DRAM: the reference table on a busy server | 20 + 50 + 370 = 440 | 119 ns |
| Both in DRAM | 20 + 370 + 370 = 760 | 205 ns |

- **The two loads can't overlap.** The address of the slot comes out of step 4, so it waits for the control bytes. Different lookups can overlap, which is why a batch is much faster than a chain ([`LS-27`](#ls-27)).
- **When the processor guesses wrong**: a wrong branch prediction costs 13 cycles on Zen 4 in the common case and 11 to 18 over all kinds, says AMD [[38]](#r38). Agner Fog measured 15 to 18 [[2]](#r2). REF-M computes with 13.

Sources: [[1]](#r1)[[2]](#r2). Arithmetic: [arithmetic.py](arithmetic.py)

<a id="lp-14"></a>
## `LP-14` Cache Misses per Lookup
<!-- Lookup Path |  | How many cache lines a hit and a miss touch, and when that hurts -->
Memory comes in packets of 64 or 128 bytes, the cache lines, and in a large table the time goes into fetching them. A hit in a Swiss table touches 2.23 lines of 64 bytes on average, a miss 1.23.

| Part of the lookup | 64-byte lines (**calc**) | 128-byte lines (**calc**) |
|---|---:|---:|
| Control bytes: 16 bytes from any start address | 1 + 15/64 = 1.23 | 1 + 15/128 = 1.12 |
| The slot: 16 bytes, aligned | 1 | 1 |
| **Hit in the first group** | **2.23** | **2.12** |
| **Miss in the first group, no false tag** | **1.23** | **1.12** |

- **In the running example** the control bytes start at slot 1,700,221. That's byte 61 of a 64-byte line, so the load crosses into the next one. With the slot the lookup touches 3 lines, one more than usual.
- **Why control bytes and slots lie apart**: 64 control bytes share a line, so all control bytes of a million entries are 2 MiB and stay in a cache while the slots don't. A miss ends there. On LAB-MAC a miss in the 34 MiB table takes 26 ns and a hit about 80 ([`LP-15`](#lp-15)).
- **When it hurts**: with small entries and mostly hits, the second line is the price. F14 puts 14 tags and their slots in one block, so a hit can end in the line of its tags ([`LM-24`](#lm-24)).

Lines and what sharing them costs: [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).

Sources: [[3]](#r3)[[7]](#r7). Runs: [bench.c](bench.c)

<a id="lp-15"></a>
## `LP-15` Table Size vs Lookup Time
<!-- Lookup Path |  | The same steps at every size, and 11.5 times the time -->
In a stadium the attendant needs as few looks as in a small theatre, but each one is a longer walk. A hash map is the same: a lookup among 47 million entries takes 259.5 ns and one among 2,867 takes 22.5, which is 11.5 times as long, with the same number of steps.

![Graph of nanoseconds per lookup against the number of entries. For a key that is there the line is flat at 22.5 until the table fills the L1 cache, rises slowly to 38 inside L2, and then climbs to 260. For a missing key it stays near 20 to 30 much longer and ends at 108](./figures/time-by-size.svg)

*Figure 12: The line bends near the sizes of the caches. The algorithm is the same everywhere. Measured on LAB-MAC by size.c, 70 % load, every lookup waits for the one before.*

| Where the table fits | Entries | Table | Key there | Key not there |
|---|---:|---:|---:|---:|
| L1, 128 KiB | 2,867 | 68 KiB | 22.5 ns | 20.1 ns |
| L2, 12 MiB | 367,001 | 8.5 MiB | 37.9 ns | 27.9 ns |
| Outside | 2,936,012 | 68 MiB | 114.0 ns | 31.3 ns |
| Far outside | 46,976,204 | 1,088 MiB | 259.5 ns | 108.0 ns |

- **What was expected**: a hit waits for two lines one after the other, a miss only for the strip of control bytes. So a miss should stay fast until the strip alone, 1/17 of the table, outgrows L2. That happens between 2²³ and 2²⁴ slots, and there the lower line begins to climb.
- **What this program can't separate**: pages. The largest table has 1,088 MiB / 16 KiB = 69,632 of them (**calc**), and beyond L2 a part of the time can be the translation of addresses ([`LS-30`](#ls-30)) instead of the cache miss itself.
- **How far to trust it**: a second run gave the same hits within 11 %. The misses in the two largest tables were up to 36 % slower.

**And the load?** For a hit it hardly matters in a Swiss table. A miss feels it, because it probes on until it sees an empty slot:

| Load | Hit, 2.1 MiB | Miss, 2.1 MiB | Hit, 34 MiB | Miss, 34 MiB | Hit, 544 MiB | Miss, 544 MiB |
|---:|---:|---:|---:|---:|---:|---:|
| 43.8 % | 31.6 | 19.2 | 74.9 | 26.4 | 242.9 | 66.8 |
| 47.7 % | 31.6 | 19.3 | 82.2 | 26.2 | 232.4 | 76.8 |
| 70 % | 31.8 | 21.6 | 78.5 | 28.6 | 234.1 | 72.7 |
| 87.5 % | 33.0 | 31.8 | 99.0 | 40.9 | 242.4 | 85.2 |

Nanoseconds per lookup on LAB-MAC, best of 200 batches of 10,000. Each value includes about 6 ns for making the key.

- **One column is unsteady.** The hits at 34 MiB lay between 75 and 127 ns over four runs on one day, without any order by load, while the columns inside L2 repeated within 1 ns. This table is too large for L2. What comes after it is shared with everything else that runs, and its 2,176 pages need address translations as well. Both are possible causes, and neither was tested alone.
- This is a small test program. Take the shape of the curve from it, and measure your own table before you size anything.

Sources: [[3]](#r3) for the limit of 7/8. Runs: [size.c](size.c) with [size.csv](size.csv), [bench.c](bench.c)

<a id="st-16"></a>
## `ST-16` SIMD Group Probing
<!-- Swiss Tables | Sixteen hooks in one look | 16 tags in one compare, looked up by hand -->
Imagine a strip of paper above the rail with one entry per hook: empty, or a small number made from the guest's number, the tag. One glance at the strip shows which of 16 coats are worth a closer look. A Swiss table has this strip: one byte per slot in a separate array, and one instruction compares 16 of them.

![Slow motion in 6 steps with a time bar drawn to scale, in which the wait for main memory fills five sixths: hash the key, load 16 control bytes from the L3 cache, compare all with tag 52 and get two matches, wait for the first slot from main memory, find another key there, find the right key in the next slot](./figures/swiss-lookup.svg)

*Figure 13: Of 121 ns, 100 ns are one wait for main memory. Comparing all 16 tags takes 4 cycles, 1 ns.*

| Step | Ends at cycle | Ends at | What happens (**calc** for REF-M, control bytes in L3, slot in main memory) |
|---:|---:|---:|---|
| 1 | 12 | 3.2 ns | Hash the key: tag 52, start slot 1,700,221 |
| 2 | 63 | 17.0 ns | 16 control bytes arrive |
| 3 | 67 | 18.1 ns | Compared with 52, two bits set |
| 4 | 439 | 118.6 ns | The first slot arrives |
| 5 | 440 | 118.9 ns | Another key: a false match |
| 6 | 448 | 121.1 ns | Next bit, slot +1 from the same line, equal |

If the processor guessed that the first match would be the right one, 13 more cycles pass: 124.6 ns. Now the same with its bytes:

```text
key 5b664c4985534a37    hash a5ddab4dd979f17d
                             ^^ top 7 bits: a5 >> 1 = 52 (165 >> 1 = 82) = tag        low 21 bits: 19f17d = slot 1700221

slot 1700221 +       0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
control bytes       52 52 5d ff ff 6a ff ff ff ff ff ff 73 ff ff ff     ff = empty
compare with 52     ff ff 00 00 00 00 00 00 00 00 00 00 00 00 00 00     pcmpeqb
one bit per byte     1  1  0  0  0  0  0  0  0  0  0  0  0  0  0  0     pmovmskb -> 0x0003

candidate 0: slot 1700221 holds 823ae43e25b63274 -> other key, go on    (same tag by chance)
candidate 1: slot 1700222 holds 5b664c4985534a37 -> equal, found
```

- Bit 0 of the mask is the first slot, so the mask reads from right to left.
- Four other keys sit in this group. Three of them (`5d`, `6a`, `73`) were never opened, one was opened for nothing.
- The core of the step, compiled for x86-64 with clang 21:

```text
f3 0f 6f 07        movdqu    (%rdi), %xmm0      load 16 control bytes
66 0f 74 c8        pcmpeqb   %xmm0, %xmm1       xmm1 = tag 16 times; equal bytes become ff
66 0f d7 c1        pmovmskb  %xmm1, %eax        top bit of each byte -> 16 bits
f3 0f bc c0        tzcntl    %eax, %eax         number of the first match
```

![The 16 control bytes with their real values above four slots of 16 bytes each. Slots +0 and +1 are marked because their tag is 52. A red mark after the third control byte shows where a line of 64 bytes ends](./figures/group-bytes.svg)

*Figure 14: The same group in memory. The strip and the slots lie in different places, so a lookup reads from both. Here a line of 64 bytes ends after three bytes of the strip, so the lookup needs two lines of strip and one of slots. Bytes printed by group.c.*

**On Arm**, hashbrown and Abseil load 8 control bytes into a vector of 64 bits and compare them with one exact instruction (`vceq_u8`), so a group has 8 slots. **Without any vector unit**, both fall back on a trick with a normal register that holds 8 control bytes. Three operations find the matching ones, and the price is a false match now and then. This is the example in the source of Abseil's `GroupPortableImpl`:

```text
control bytes  v = 1716151413121110        looking for tag 12, all bytes hexadecimal
x = v xor 1212121212121212 = 0504070601000302        a match becomes 00
(x - 0101010101010101) & ~x & 8080808080808080 = 0000000080800000
                                                         ^^ byte 3: 13, a false match
                                                           ^^ byte 2: 12, the real one
```

The false match is harmless: the subtraction borrows from the byte above a real match, and the key compare sorts it out. Tests for "empty" must be exact, and they are, because they look at fixed bit patterns.

The bytes of the example come from LAB-MAC, which has no `pmovmskb`: [swiss.h](swiss.h) uses Arm's vectors of 128 bits there, so its groups have 16 slots as on x86-64, and it gets the same answers. More: [SIMD Instructions](../../../hardware-silicon/cpu-execution/simd-instructions/README.md).

Sources: [[3]](#r3)[[5]](#r5)[[6]](#r6)[[8]](#r8). Runs: [group.c](group.c), [arithmetic.py](arithmetic.py)

<a id="st-17"></a>
## `ST-17` Tag False Positives
<!-- Swiss Tables |  | How often a tag lies, and how many groups a lookup probes -->
Two guests can have the same small number on the strip, and then the attendant walks to a coat for nothing. A tag has 7 bits, so a full slot with another key matches by chance once in 128 times. Even at the limit, a miss opens only 0.22 slots for nothing and a hit 0.02.

| Load | Groups per hit, counted | Groups per miss, calc | counted | False tags per hit, calc | counted | False tags per miss, calc | counted |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 43.8 % | 1.0001 | 1.0000 | 1.0011 | 0.0030 | 0.0030 | 0.0547 | 0.0545 |
| **47.7 %** | 1.0002 | 1.0000 | 1.0025 | 0.0036 | 0.0035 | 0.0596 | 0.0595 |
| 60 % | 1.0022 | 1.0003 | 1.0240 | 0.0059 | 0.0058 | 0.0750 | 0.0770 |
| 70 % | 1.0097 | 1.0033 | 1.1042 | 0.0091 | 0.0090 | 0.0878 | 0.0975 |
| 80 % | 1.0349 | 1.0290 | 1.3691 | 0.0156 | 0.0146 | 0.1029 | 0.1393 |
| 87.5 % | 1.0847 | 1.1339 | **1.9633** | 0.0273 | 0.0232 | 0.1240 | 0.2189 |

- **Miss, calc**: if slots were full independently, a group of 16 is full with probability load¹⁶. Groups = 1 / (1 − load¹⁶), false tags = groups × 16 × load / 128.
- **Hit, calc**: the key lies (1 / (1 − load) − 1) / 2 full slots after its start, the formula for linear probing. Each of them matches by chance with 1/128.
- **Where the simple model breaks.** At 87.5 % it promises 1.13 groups per miss and the program counts 1.96. Full slots aren't independent: an insert takes the first empty slot, so runs grow longer, and a longer run catches more inserts. The false tags per probed group still fit: 0.2189 / 1.9633 = 0.111 against 14/128 = 0.109.
- Only the loads from 43.8 % to 87.5 % occur in a table that doubles.
- **All of this needs keys that nobody picked on purpose.** The rule: if strangers choose the keys, the hash needs a secret and the input a limit ([`RC-31`](#rc-31)).

How runs grow and which probe order avoids it: [Collision Handling](../collision-handling/README.md).

Sources: [[3]](#r3). Counts: [bench.c](bench.c), 2²¹ slots, up to 1,000,000 hits and 1,000,000 misses per row. Arithmetic: [arithmetic.py](arithmetic.py)

<a id="st-18"></a>
## `ST-18` Control Bytes
<!-- Swiss Tables |  | Empty, deleted or full in 8 bits, and whose encoding it is -->
For each hook the strip says one of three things: free, red clip (deleted), or a coat with this tag. The top bit of the control byte separates the special values from the tags, and an empty byte ends the search: if the key existed, it would have been put there.

| | hashbrown (Rust) | Abseil (C++) | Go |
|---|---|---|---|
| Full | `0ttttttt` | `0ttttttt` | `0ttttttt` |
| Empty | `11111111` = ff | `10000000` = 80 | `10000000` = 80 |
| Deleted | `10000000` = 80 | `11111110` = fe | `11111110` = fe |
| End marker | none | `11111111` = ff | none |
| Tag | top 7 bits of the hash | top 7 bits | low 7 bits |
| Start position | low bits | low bits, mixed with a seed per table | from the upper 57 bits |

- **Don't mix them up.** The byte `80` means deleted in Rust and empty in C++ and Go. A memory dump read with the wrong table is wrong in exactly the interesting places.
- **"Not full" is one test**: the top bit. An insert that accepts empty or deleted slots needs only `pmovmskb`, without a compare.
- **Tag and position must come from different bits.** If the tag repeated position bits, keys in the same group would share it and the filter would filter nothing. Mixing is the job of [Hash Functions](../hash-functions/README.md), which also covers attacks with chosen keys.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[8]](#r8)[[9]](#r9)

<a id="st-19"></a>
## `ST-19` Tombstones
<!-- Swiss Tables |  | When a delete may write "empty" and when it must leave a tombstone -->
The red clip isn't always needed: if nobody ever had to walk past this hook, it can simply be free again. An empty byte ends a search. So a delete may write "empty" only if no search can ever have passed over this slot. Otherwise it writes "deleted", a tombstone, and searches go on.

**The rule** (hashbrown and Abseil): count the run of non-empty slots around the deleted one. If the run is shorter than 16, every 16-byte window over this slot contains an empty byte, so no search ever went past it.

```text
delete slot 1700222
  the 16 before it   ff ff 06 21 49 ff ff ff ff ff 60 79 19 ff ff 52      1 full directly before
  16 from the slot   52 5d ff ff 6a ff ff ff ff ff ff 73 ff ff ff ff      2 full, itself included
                     1 + 2 = 3, less than 16                          ->  write ff (empty)
look up again        52 ff 5d ff ff 6a ff ff ff ff ff ff 73 ff ff ff
                     mask 0x0001: slot 1700221, other key. Empty bytes in the group -> not found

delete a key in a long run of the same table
  the 16 before it   ff ff 1b 44 46 4f ff 41 2e ff 34 ff ff ff 4f 45      2 full directly before
  16 from the slot   72 51 34 07 18 29 13 4d 2d 71 3e 72 7d 62 ff 44      14 full, itself included
                     2 + 14 = 16: a window from 4f to 62 saw no empty ->  write 80 (tombstone)
```

| Load | 43.8 % | 47.7 % | 60 % | 70 % | 80 % | 87.5 % |
|---|---:|---:|---:|---:|---:|---:|
| Entries whose delete would leave a tombstone (counted, 2²¹ slots) | 1.2 % | 2.4 % | 12.4 % | 29.9 % | 53.8 % | 72.9 % |

- **What a tombstone costs**: it lengthens searches like a full slot, and it uses up room for growth. A table with constant size and steady inserts and deletes therefore still has to clean up from time to time.
- **When it cleans up**: hashbrown counts in `growth_left` how many empty slots may still be filled. A delete that writes "empty" gives one back, a tombstone gives nothing. At 0 it compares the entries with the capacity (7/8 of the slots). Up to half of it, it **rehashes in place**: tombstones become empty, every entry is placed again, and no memory is allocated. Above half, it takes a larger table. Abseil draws that border at 25/32.
- **So churn doesn't double a Swiss table that's half empty**, but it isn't free either: cleaning up hashes every key again, so one insert waits for work of the same order as a growth.
- **Go has a simpler rule**, because its groups don't overlap: empty if the slot's own group still has an empty slot, tombstone otherwise.
- **F14 and Boost need no tombstones** ([`LM-24`](#lm-24)).

More about cleaning up: [Load Factor & Rehashing](../load-factor-rehashing/README.md).

Sources: [[4]](#r4)[[6]](#r6)[[8]](#r8). Runs: [group.c](group.c), [bench.c](bench.c)

<a id="st-20"></a>
## `ST-20` Memory Layout
<!-- Swiss Tables |  | Offsets, alignment and the mirrored first group -->
What happens at the end of the rail? The attendant goes on at the beginning. A processor that loads 16 bytes at once can't jump in the middle of a load, so the first group is stored a second time behind the last slot.

```text
hashbrown, one allocation, reference table (calc)

  slot 2097151 ... slot 1 | slot 0 | ctrl 0  1  2 ... 2097151 | ctrl 0 ... 15 again
  <----- 33,554,432 bytes -------> ^ <---- 2,097,152 -------> <--- 16 --->
                                   |
                       the table's one pointer: control byte i at p + i, slot i at p - 16 (i + 1)

  a change of ctrl[3] is written twice: at p + 3 and at p + 2097155
```

- **One pointer serves both arrays**, because slots grow down from it and control bytes grow up.
- **Every write goes to two places without a branch**: index i and ((i − 16) mod slots) + 16. For i ≥ 16 both are the same byte.
- Abseil keeps the control bytes first and the slots behind them, and clones 15 bytes instead of 16.

Sources: [[3]](#r3)[[4]](#r4)

<a id="lm-21"></a>
## `LM-21` Python Dict
<!-- Maps by Language | What an entry really is | Two arrays, small indexes plus dense entries, and order for free -->
Python's cloakroom has a trick: on the hooks hang only small numbers, and the coats lie in the order in which they came. A free hook then costs one byte instead of a whole place for a coat. The hash table holds the numbers, and the entries lie densely behind it.

![The memory of a dict with five guests. The index has eight bytes: 04 02 ff 00 ff ff 03 01. Arrows lead from each used byte to one of five entries with hash, key pointer and value pointer](./figures/dict-memory.svg)

*Figure 15: Slot 3 says 00, and entry 0 is Ana. Deleting and growing move only small numbers around. All bytes read from a running CPython 3.14.7 by dictdump.py.*

```text
$ python3 dictdump.py
five guests: 5 entries, table of 160 bytes
  0  0100000000000000 0303000300000000 0000000000000000 0500000000000000
     references 1, 2^3 index slots, kind 0, usable 0, entries written 5
 32  04 02 ff 00 ff ff 03 01   index: [4, 2, -1, 0, -1, -1, 3, 1]
 40  entry 0: hash b3 09 00 00 00 00 00 00 = 2483  key -> 2483  value -> Ana
 64  entry 1: hash 0f 25 00 00 00 00 00 00 = 9487  key -> 9487  value -> Ben
 88  entry 2: hash 3b 1d 00 00 00 00 00 00 = 7483  key -> 7483  value -> Cleo
112  entry 3: hash cb 05 00 00 00 00 00 00 = 1483  key -> 1483  value -> Dan
136  entry 4: hash 68 15 00 00 00 00 00 00 = 5480  key -> 5480  value -> Eva
after del d[7483]: 4 entries, table of 160 bytes
...
 32  04 fe ff 00 ff ff 03 01   index: [4, -2, -1, 0, -1, -1, 3, 1]
...
 88  entry 2: hash 00 00 00 00 00 00 00 00 = 0     key -> -     value -> -
```

- **The first line**: `03` is the size, 2³ slots. The second `03` says that the index takes 2³ bytes. `usable 0` means that the sixth guest makes the table grow, exactly as in the small table. `ff` is −1, empty, and `fe` is −2, the tombstone.
- **Where are Cleo and Dan?** They also want slot 3, but Python doesn't take the next slot. It goes to 5 × slot + 1 plus the higher bits of the hash, 5 at a time. For Cleo: 7483 / 32 = 233, and 5 × 3 + 233 + 1 = 249, whose last three bits are 1. So Cleo is in slot 1 and Dan, by the same calculation, in slot 6. Python needs the higher bits because small numbers are their own hash.
- **The deleted entry stays as a hole** until the table is rebuilt. That's how the order survives.

| Dict of 1,000,000 entries, bytes per entry | int keys | str keys |
|---|---:|---:|
| One entry | hash 8 + key pointer 8 + value pointer 8 = 24 | key pointer 8 + value pointer 8 = 16 |
| Index: 2²¹ × 4 bytes | 8.39 | 8.39 |
| Entries: ⌊2²¹ × 2/3⌋ = 1,398,101 allocated | 33.55 | 22.37 |
| **Table, calc** | **41.94** | **30.76** |
| Table, `sys.getsizeof` | 41.94 | 30.76 |
| With key and value objects, measured | 105.9 | 111.8 |

- **Why string keys are cheaper**: a string object remembers its own hash, so the entry doesn't store it. One key of another type switches the whole dict to 24-byte entries.
- **The objects cost more than the table**: an int takes 32 bytes of memory, a string of 8 characters 49.
- **Index width follows the size**: 1 byte per slot up to 128 slots, 2 bytes up to 2¹⁵, 4 bytes up to 2³¹.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12). Runs: [dictdump.py](dictdump.py), [mem.py](mem.py), Python 3.14.7

<a id="lm-22"></a>
## `LM-22` Java HashMap
<!-- Maps by Language |  | Linked nodes, trees for bad buckets, and 88 bytes for 16 -->
Java took the chain: an array of references, and behind each one a linked list of nodes. Every entry is an object of its own, so 16 bytes of data in a `HashMap<Long,Long>` cost 88 bytes, and a hit follows three pointers.

```mermaid
flowchart LR
    T["table, slot 3<br/>reference, 4 bytes"] --> A["Node, 32 bytes<br/>hash, key, value, next"]
    A -->|key| K["Long 2483<br/>24 bytes"]
    A -->|value| V["Long 1<br/>24 bytes"]
    A -->|next| B["Node, 32 bytes<br/>hash, key, value, next"]
    B -->|key| K2["Long 7483<br/>24 bytes"]
    B -->|value| V2["Long 2<br/>24 bytes"]
```

*Figure 16: Two entries with the same slot are six objects. Each arrow can lead to another place in memory and cost a cache miss.*

| Per entry, 1,000,000 entries (**calc**) | Java 26 default, 12-byte header | `-XX:+UseCompactObjectHeaders`, 8-byte header |
|---|---:|---:|
| Node: header + hash 4 + key 4 + value 4 + next 4 | 28, rounded up to 32 | 24 |
| `Long` key and `Long` value | 24 + 24 | 16 + 16 |
| Table: 2²¹ references of 4 bytes | 8.4 | 8.4 |
| **Sum** | **88.4** | **64.4** |
| Measured with the Serial collector | 88.3 | 64.3 |
| Measured with G1, the default | 96.7 | 72.7 |

- **Where G1's 8.4 extra bytes come from.** The array needs 2²¹ × 4 + 16 = 8,388,624 bytes. The regions of G1 are 8,388,608 bytes on this computer, and an array that large gets whole regions. It misses one by 16 bytes and takes two. With 32 MiB regions the map measures 88.5.
- **Compact headers** are a product feature since Java 25, off by default in 26 and on by default in 27.
- **Trees**: a bucket with 8 nodes becomes a red-black tree if the table has at least 64 buckets, and turns back at 6. With a good hash, 8 nodes in one bucket have a probability of 0.00000006. The tree is a defense against bad hashes: 5,000 keys with the same hash took 163 ns per `get` when the keys were `Comparable` and 12,393 ns when they weren't.
- **The rule for threads**: a `HashMap` has one writer, or a lock. What happens otherwise: [`RC-32`](#rc-32).

Sources: [[13]](#r13)[[15]](#r15)[[16]](#r16)[[17]](#r17). Run: [Mem.java](Mem.java)

<a id="lm-23"></a>
## `LM-23` Go Map
<!-- Maps by Language |  | Swiss groups of 8 in many small tables that split, since 1.24 -->
Moving a whole cloakroom takes long, so Go has many small ones and a board at the entrance that says which one is yours. Go wants no insert to stop for a large copy. Since 1.24 a map is therefore not one Swiss table but many small ones with at most 1024 slots each. A full one splits into two and the others stay untouched. The upper bits of the hash choose the table. A table that hasn't split as often as the others owns several neighboring pointers of the directory, as C does here.

![Before: a directory with the pointers 00, 01, 10 and 11. 00 leads to table A, 01 to B, 10 and 11 both to C, which is full with 896 entries in 1,024 slots. After: 10 leads to C1 and 11 to C2, each with about 448 entries. A and B are not touched](./figures/go-split.svg)

*Figure 17: Only C was copied: 896 entries instead of the whole map.*

```text
hash  | upper bits: which table | the rest: which group | low 7 bits: tag |

directory (2^k pointers) -> table (at most 1024 slots) -> group: 8 + 8 × 16 = 136 bytes
```

| Fact | Value |
|---|---|
| Slots per group | 8 |
| Limit | 7/8, one empty slot per group on average |
| Largest copy during one insert | one table of 1024 slots |
| Map with at most 8 entries | one group, no directory, no table |
| Key or value above 128 bytes | stored behind a pointer |
| 1,000,000,000 entries | at least 10⁹ / 896 = 1,116,072 tables (**calc**) |

- The control bytes lie **next to** their 8 slots. With 8-byte keys and values a group is 136 bytes (**calc**), so it never fits in one line of 64 or 128 bytes.
- **Gain, by the Go team**: up to 60 % faster in microbenchmarks, about 1.5 % less CPU time in whole applications. Both numbers are honest: programs do more than look up keys.
- Up to 1.23 a map had buckets of 8 with overflow buckets behind them.

Sources: [[6]](#r6)[[8]](#r8)[[9]](#r9)[[18]](#r18)[[19]](#r19)

<a id="lm-24"></a>
## `LM-24` F14 & Boost unordered_flat_map
<!-- Maps by Language |  | 14 or 15 tags per group, and overflow marks instead of tombstones -->
What if each group of hooks had a small counter: "so many coats wanted to hang here and had to go further"? Then nobody needs a red clip on a free hook. F14 and Boost do that: they give up one or two tags of the 16 to remember whether an insert ever had to go past this group.

| | F14 (Meta) | Boost `unordered_flat_map` |
|---|---|---|
| Slots per group | 14, or 12 for 4-byte entries | 15 |
| What the last bytes hold | a **count** of entries that wanted this group and went further | an **overflow byte**: bit (hash mod 8) is set |
| A miss ends | when the count is 0 | when the bit of this hash is 0 |
| Delete | lowers the counts on the key's path | leaves the bit set |
| Tag | 8 bits without 0: 255 values | 8 bits without 0 and 1: 254 values, so about 1 false match in 254 per full slot |
| Limit | 12/14 = 85.7 % | 87.5 % |
| Layout with 16-byte entries | 16 + 15 × 16 = 256 bytes, exactly 4 lines of 64 (one place is padding) | 16 bytes of tags in one array, slots in another |

- F14's count stops at 254 and then never changes again. That's safe: a wrong "someone went further" only costs a probe.
- Boost's bits are only cleared by a rehash. The map lowers its limit a little with deletes from full groups, so that a rehash comes in time.

Sources: [[7]](#r7)[[21]](#r21)[[22]](#r22)[[23]](#r23)

<a id="lm-25"></a>
## `LM-25` std::unordered_map
<!-- Maps by Language |  | Slow by contract: buckets and stable addresses are in the standard -->
If guests were promised that their coat never moves, the theatre could never re-hang the coats. The C++ standard gives that promise: a rehash doesn't invalidate pointers or references to elements. So an element can never move, and every entry needs a node of its own.

| Bytes per entry, 1,000,000 entries of 8 + 8 bytes | libc++ on LAB-MAC |
|---|---:|
| Node: next 8 + hash 8 + key 8 + value 8 | 32 |
| Buckets: 1,646,237 × 8 bytes | 13.2 |
| **Sum, calc** | **45.2** |
| Measured | 45.2 |

- **The interface shows the buckets** (`bucket_count`, iteration inside one bucket), so chaining is built into the contract. No library can replace it by a Swiss table and still be `std::unordered_map`.
- **A hit follows two or three pointers**, each a possible cache miss: bucket, the node before it, node.
- **When it's the right one**: you hold pointers into the map while it grows. Otherwise use a flat map. `absl::node_hash_map` is in between: fast probing and stable addresses, for one more pointer.

Sources: [[3]](#r3)[[24]](#r24). Run: [mem.cpp](mem.cpp)

<a id="ls-26"></a>
## `LS-26` Memory per Entry
<!-- Limits & Scale | What it costs when it grows | 16 bytes of data that cost 19 or 97, by size and by language -->
Free hooks cost rent too. Teams plan memory as entries × 16 bytes and then need two to six times that. Two things add up: the free slots of the table and the objects of the language.

**The sawtooth**: a table doubles at its limit, so bytes per entry double at one single insert and then fall slowly.

![Graph of bytes per entry against the number of entries. The line falls from 38.9 to 19.4, jumps back to 38.9, and repeats that at every doubling](./figures/sawtooth.svg)

*Figure 18: 16 bytes of data never cost 16. Right after a doubling they cost 38.9. Computed: slots × 17 / entries, with growth at 7/8, as in arithmetic.py.*

One point by hand: 1,000,000 entries need 2²¹ slots, and 2,097,152 × 17 / 1,000,000 = 35.7 bytes.

| Entries (**calc**, 17 bytes per slot, limit 7/8) | Slots | Load | Bytes per entry |
|---:|---:|---:|---:|
| 900,000 | 2²⁰ | 85.8 % | 19.8 |
| 917,504 | 2²⁰ | 87.5 % | **19.4** |
| 917,505 | 2²¹ | 43.8 % | **38.9** |
| **1,000,000** | 2²¹ | 47.7 % | **35.7** |
| 1,835,008 | 2²¹ | 87.5 % | 19.4 |

| 1,000,000 entries on LAB-MAC | Bytes per entry, calc | Measured |
|---|---:|---:|
| Swiss table in C ([swiss.h](swiss.h)) | 35.7 | set by its two allocations |
| JavaScript `Map`, small integers | 28 × 2²⁰ / 10⁶ = 29.4 | 29.4 |
| `std::unordered_map<uint64_t, uint64_t>` | 45.2 | 45.2 |
| Java `HashMap<Long,Long>` | 88.4 | 88.3 Serial, 96.7 G1 |
| Python `dict`, int to int | 41.9 + 2 × 32 = 105.9 | 105.9 |

- **Small changes, big jumps**: a cache that grows from 917,504 to 917,505 entries takes 17 MiB more. During the copy the old and the new table exist together, 51 MiB for a moment.
- **Reserve** the size if you know it. That avoids the copies, but not the rounding to a power of two. The rule for copying one map into another: reserve first, or give each map a secret of its own ([`RC-33`](#rc-33)).
- JavaScript's value is low because small integers live in the entry itself. Other keys and values are objects on top.

Sources: [[10]](#r10)[[13]](#r13)[[32]](#r32). Runs: [Mem.java](Mem.java), [mem.py](mem.py), [mem.cpp](mem.cpp), [mem.js](mem.js)

<a id="ls-27"></a>
## `LS-27` Small Map Optimization
<!-- Limits & Scale |  | Up to which size a plain scan beats a table, and why it depends -->
With three coats on the rail nobody asks for a phone number. For a handful of keys, hashing costs more than looking at all of them. But there's no single limit: on LAB-MAC a scan of 8-byte keys wins up to about 56 keys if each lookup waits for the last, and loses from 2 keys on if they're independent.

| Keys | Chained: scan | Chained: table | Independent: scan | Independent: table |
|---:|---:|---:|---:|---:|
| 1 | 3.5 | 21.9 | 2.7 | 3.8 |
| 2 | 9.0 | 21.9 | 6.6 | 3.8 |
| 4 | 11.4 | 21.9 | 9.0 | 3.8 |
| 8 | 12.7 | 21.9 | 10.7 | 3.8 |
| 14 | 13.8 | 21.9 | 11.8 | 3.8 |
| 28 | 16.0 | 21.9 | 14.6 | 3.8 |
| 56 | 21.5 | 23.9 | 20.8 | 7.0 |
| 112 | 34.2 | 23.0 | 34.0 | 5.5 |

Nanoseconds per random hit, all data in L1, a simple loop without SIMD.

- **Why the two cases differ so much.** The table's steps depend on each other through data: 22 ns from key to value, but several lookups fit in the CPU at once. The scan ends with a branch. The CPU guesses it and goes on, so nothing waits when the guess is right, and everything is thrown away when it's wrong. With random keys it's often wrong.
- **Libraries use it**: a Go map with up to 8 entries is a single group without a directory, and Abseil keeps a single small element inside the map object.
- **With string keys** a scan pays a compare through a pointer per key, so the limit is lower.

Sources: [[3]](#r3)[[6]](#r6). Run: [small.c](small.c)

<a id="ls-28"></a>
## `LS-28` Perfect Hashing
<!-- Limits & Scale |  | No collisions and a few bits per key, if the keys never change -->
With a fixed list of season-ticket holders, the theatre could work out a rule under which no two guests ever share a hook. If all keys are known in advance, a function can be searched that gives each of n keys its own number from 0 to n − 1. It needs at least log₂ e = 1.44 bits per key, because it stores no keys.

| 1,000,000,000 keys of 8 bytes with 8-byte values | Memory (**calc**) |
|---|---:|
| Swiss table, 2³¹ slots | 34 GiB |
| Dense array of keys and values, plus a function with 2 bits per key | 16 GB + 0.25 GB |
| Dense array of values only, plus the function | 8 GB + 0.25 GB |

- **The catch**: a foreign key also gets a number. Without the stored key, or a fingerprint of it, you can't tell that it doesn't belong.
- **One new key** means building the function again.
- **Used for** fixed data: keyword tables of compilers, read-only index files, dictionaries of words or DNA pieces.
- Real functions trade space for time. PTHash was built for a fast lookup, while the smallest ones usually need 3 to 4 memory accesses.

Sources: [[28]](#r28). Arithmetic: [arithmetic.py](arithmetic.py)

<a id="ls-29"></a>
## `LS-29` Hash Join & Aggregation
<!-- Limits & Scale |  | Why database engines write their own tables -->
"Give me all orders with the name of the customer": a database puts the customers into a hash map and asks it once per order. That's a hash join, often with a billion questions in one query. Engines write their own tables because they know what a library can't: rows come in batches, no key is deleted, and memory has a limit.

| | PostgreSQL 17, hash join | PostgreSQL 17, `simplehash.h` | DuckDB |
|---|---|---|---|
| Used for | joins | aggregation, bitmap scans and others, generated per type by macros | joins, and a table with the same entries for aggregation |
| Collisions | chaining: an array of pointers, each row points to the next of its bucket | linear probing with robin hood: entries far from home take the place of those near it | linear probing. Rows with an equal key hang in a chain behind one entry |
| An entry | the row itself with its hash, in a block of memory | the row's data itself | 8 bytes: 48-bit pointer and 16 bits of the hash, the **salt** |
| False match | compares the stored hash first | compares stored hash or key | 1 in 65,536 per foreign entry (**calc**, 2¹⁶) |
| Limit | aims at 1 row per bucket | 90 % | joins in memory: 25 % to 50 % full |

- **Why PostgreSQL chains its joins**: if memory gets short, it doubles the number of batches and moves a part of the rows to disk. The bucket number of a row stays the same by design, so no row that stays has to change its chain.
- **The salt is a large tag**: it sits in the bits of a pointer that addresses don't use, so it costs no memory.
- **Memory**: PostgreSQL gives a hash table `work_mem` × `hash_mem_multiplier`, 2.0 by default. Beyond that it splits the data into batches on disk.
- The join itself, with its batches, belongs to [Join Algorithms](../../../data-storage/query-performance/join-algorithms/README.md).

Sources: [[33]](#r33)[[34]](#r34)[[35]](#r35)[[36]](#r36)

<a id="ls-30"></a>
## `LS-30` Billion-Entry Tables
<!-- Limits & Scale |  | What changes at 34 GiB: growth, pages, and the TLB -->
A cloakroom for a billion coats works by the same rule, but nobody can re-hang a billion coats during the break. The table is 34 GiB, one growth copies half of it, and almost every lookup also misses the TLB, the cache of address translations.

| 1,000,000,000 entries of 16 bytes (**calc**) | |
|---|---:|
| Slots, load | 2³¹, 46.6 % |
| Size | 2³¹ × 17 bytes = 34 GiB, 36.5 bytes per entry |
| Peak while it grows from 2³⁰ slots | 17 + 34 = 51 GiB |
| Pages of 4 KiB | 8,912,896 |
| Pages of 2 MiB | 17,408 |
| Pages of 1 GiB | 34 |

- **Shard it**: 1024 tables chosen by other hash bits than the tables use. Then one growth copies 34 MiB instead of 34 GiB, one lock covers a thousandth, and the peak is hardly above the size. Go does this inside every map ([`LM-23`](#lm-23)).
- **Huge pages** cut the page count by 512. How translation works: [Page Tables & the TLB](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md) and [Huge Pages](../../../operating-systems-virtualization/memory-management/huge-pages/README.md).
- **Batch it**: one lookup after the other does 4.3 million per second here (**calc**, 1 / 233 ns). If the lookups don't wait for each other, the processor works on many at once, and the same table does 49 million. That's the way out, not a better hash:

| Hits at 47.7 % load, LAB-MAC | Each waits for the last | Independent | Factor |
|---|---:|---:|---:|
| 34 MiB | 76.2 ns | 8.9 ns | 8.6 |
| 544 MiB | 232.6 ns | 20.3 ns | 11.5 |

- Beyond one computer the same idea is [Consistent Hashing](../../../distributed-systems/sharding-strategies/consistent-hashing/README.md). On disk it's a [hash index](../../../data-storage/index-types/hash-indexes/README.md).

Sources: arithmetic in [arithmetic.py](arithmetic.py), [[9]](#r9). Run: [batch.c](batch.c)

<a id="rc-31"></a>
## `RC-31` Hash Flooding in 2011
<!-- Real Cases | Three failures and their causes | 2 MB of form fields that kept a server busy for 44 minutes -->
Imagine 60,000 pranksters who all chose phone numbers that end in 483. The attendant would walk past every coat for each of them. On 28 December 2011 two researchers showed at the 28C3 congress in Berlin that one web request can do this to a server.

**What people saw.** One normal request with a form of 2 MB, and a core of a Tomcat 6.0.32 server was busy for about 44 minutes. An attacker with 6 kbit/s, a tenth of an old telephone modem, kept one core busy all the time.

```mermaid
sequenceDiagram
    autonumber
    participant A as Attacker
    participant T as Web server
    participant M as HashMap of form fields
    A->>T: POST, 2 MB of field names, all with one hash
    T->>M: put field 1
    M-->>T: 0 comparisons
    T->>M: put field 2
    M-->>T: 1 comparison
    T->>M: put field 58,823
    M-->>T: 58,822 comparisons
    Note over T,M: 1.7 billion comparisons<br/>before the program<br/>sees its first field
```

*Figure 19: The server puts every form field into a map before any code of the application runs. No login stops the request.*

**What happened inside.** Java's hash of a text multiplies by 31 and adds the next letter. So "Aa" is 65 × 31 + 97 = 2112, and "BB" is 66 × 31 + 66 = 2112. Texts made of such pairs all collide, and there are as many as you like:

```text
POST /login HTTP/1.1
Content-Type: application/x-www-form-urlencoded
Content-Length: 1999981

AaAaAaAaAaAaAaAaAaAaAaAaAaAaAaAa=&AaAaAaAaAaAaAaAaAaAaAaAaAaAaAaBB=&AaAaAaAaAaAaAaAaAaAaAaAaAaAaBBAa=& ...
```

- **The payload (calc)**: a name of 16 pairs has 32 letters and 2¹⁶ = 65,536 variants. With `=&` it takes 34 bytes, so 2 MB hold 58,823 of them (the last one needs no `&`). They fill one bucket, and each insert compares with all before it: 58,823 × 58,822 / 2 = 1,730,043,253 comparisons. Twice the bytes, four times the work.
- **The same names in Java 26 (measured on LAB-MAC)**: the old class `Hashtable` still has plain chains, `HashMap` has trees.

```text
$ java Flood.java
 14,706 names   Hashtable   0.37 s,  3.5 ns per comparison   HashMap 0.005 s
 29,412 names   Hashtable   1.52 s,  3.5 ns per comparison   HashMap 0.009 s
 58,823 names   Hashtable   6.37 s,  3.7 ns per comparison   HashMap 0.015 s
```

- **The 44 minutes are not explained by this.** They would be 2,640 s / 1.73 × 10⁹ = 1.5 µs for each comparison, 400 times ours. The advisory names neither the length of its keys nor the Java version, nor how often the server searched for each field.

| When | What |
|---|---|
| 2003 | Crosby and Wallach describe the attack and show it against Perl, a web proxy and a network monitor |
| 18 Oct or 1 Nov 2011 | The makers are told in confidence through oCERT. For Java and V8, oCERT gives the first date and the advisory of the two researchers the second |
| 29 Nov 2011 | Microsoft is told through CERT |
| 28 Dec 2011 | Talk and advisory oCERT-2011-003. Tomcat 6.0.35 and 7.0.23 limit the number of parameters |
| 2012 | Python 2.7.3 and 3.2.3 can mix a secret into the hash, but it's switched off (option `-R`). From 3.3 it's on |
| March 2014 | Python 3.4 changes to the hash SipHash. In Java 8, `HashMap` and `LinkedHashMap` turn long chains into trees. `Hashtable` and `WeakHashMap` stay as they were |
| July 2025 | It's back: Node.js 24.0.0 came with a new, faster text hash whose collisions can be calculated (CVE-2025-27209) |

**The cause** in one line: the hash was a public formula, and strangers chose the keys. **What was changed**: the servers were protected by a limit first. Tomcat reads at most 10,000 parameters per request by default, although the 2,097,152 bytes that it accepts would hold 61,680 such names (**calc**). Python mixes a secret into the hash of every text, since 3.3 a new one at each start, which you saw in [`MO-04`](#mo-04). Its first mixing function gave the secret away to a patient attacker, therefore SipHash. Java kept its public hash, because it's documented, and made the bad case cheaper: in a `HashMap` a bucket with 8 nodes becomes a tree. That helps only keys that can be sorted (`Comparable`), such as text.

**Lesson**: a fast average is a promise about friendly keys. As soon as strangers choose them, the hash needs a secret, and the input a limit.

Sources: [[13]](#r13)[[39]](#r39)[[40]](#r40)[[41]](#r41)[[42]](#r42)[[43]](#r43)[[44]](#r44)[[45]](#r45)[[50]](#r50). Runs: [Flood.java](Flood.java), [arithmetic.py](arithmetic.py)

<a id="rc-32"></a>
## `RC-32` Endless Loop in Java HashMap
<!-- Real Cases |  | Two threads grow one map, and a lookup never ends -->
Two attendants move the coats to a longer rail at the same time, without talking. One steps out in the middle and later goes on with what they remember. The result isn't just a lost coat: they tie two hooks together, and whoever searches there walks in a circle.

**What people saw.** Servers with Java up to version 7 suddenly had cores at 100 % that never came back. No exception, no deadlock in the thread dump, only threads that run inside `HashMap.get`.

![Four moments. One: thread 1 reads A and B and is paused. Two: thread 2 moves both, now B points to A. Three: thread 1 puts A, then B in front. Four: it follows B back to A and puts A in front again, so A points to B and B to A](./figures/ring.svg)

*Figure 20: The pointer that thread 2 has turned round leads thread 1 back to a node which it had already moved. From then on the bucket has no end.*

**What happened inside.** When the table grows, `transfer()` takes each node of a bucket and puts it at the **front** of its new bucket, which turns the order round. Here are both threads, replayed line by line:

```text
$ python3 ring.py
old bucket:              A -> B -> null
thread 1 reads       e = A, next = B   ... and is paused
thread 2 reads       e = A, next = B
thread 2 puts A first:  A -> null
thread 2 reads       e = B, next = null
thread 2 puts B first:  B -> A -> null
thread 1 puts A first:  A -> null
thread 1 reads       e = B, next = A
thread 1 puts B first:  B -> A -> null
thread 1 reads       e = A, next = null
thread 1 puts A first:  A -> B -> A -> B -> A -> B -> ...
get(C) after 1,000,000 steps: still searching
```

The decisive line is `thread 1 reads e = B, next = A`. In the old bucket nothing came after B. Thread 2 has changed that.

**What was changed.** Java 8 has no `transfer` any more, and its resize keeps the order of a bucket, so this ring can't form this way. But the class still isn't made for two writers, and its documentation says so. This is what two threads with 100,000 different keys each do to a `HashMap` of Java 26:

```text
$ java Race.java                    LAB-MAC, Java 26.0.1
HashMap            size() 124052, really there 111947
HashMap            size() 130706, really there 170270
HashMap            size() 159149, really there 177966
ConcurrentHashMap  size() 200000, really there 200000
```

Between 22,034 and 88,053 of 200,000 entries are gone without any error, and even `size()` is wrong: it's a counter that two threads increase without waiting for each other. Your numbers will differ on every run.

**Lesson**: one writer among several threads needs `ConcurrentHashMap` or a lock. A map that's built once and then only read needs no lock, but it has to be handed over safely, or a reader may see it half built: through a `final` or `volatile` field, `Thread.start`, or an executor. How to build a safe one: [Design a Concurrent HashMap](../../../low-level-design/concurrency-problems/design-a-concurrent-hashmap/README.md).

Sources: [[13]](#r13)[[29]](#r29)[[30]](#r30)[[31]](#r31). Runs: [ring.py](ring.py), [Race.java](Race.java)

<a id="rc-33"></a>
## `RC-33` Quadratic Copy in Rust
<!-- Real Cases |  | Copying one map into another took longer per entry, the more there were -->
The attendant moves all coats to a rail of half the length, in the order in which they hang. The first coats fill the new rail evenly, to 60 %. Then the numbers start again at the beginning, where more than half of the hooks are taken already, and coat after coat has to be carried further to the right. In 2016 Rust's `HashMap` did this, without any attacker.

**What people saw.** Somebody filled a set with a few million numbers in no time. Then they copied it with the most harmless loop there is, `for v in one { two.insert(v); }`, and that took very long.

![Graph of looks per copied entry. With the same secret it rises in a straight line to 2,728 at 78,656 entries. With an own secret for each map it stays at 10](./figures/reinsert.svg)

*Figure 21: With the same secret in both maps, each entry costs more the more there are, so the whole copy grows with the square. Counted by reinsert.c, a model with "next slot" and growth at 90 %.*

| Entries | Looks per entry, same secret | Own secret |
|---:|---:|---:|
| 9,832 | 310 | 10.0 |
| 19,664 | 673 | 9.5 |
| 39,328 | 1,414 | 9.4 |
| 78,656 | 2,728 | 10.3 |

**What happened inside.** Going through a map means walking along its table, so the entries come out sorted by slot. The new table is smaller and used **the same secret**, so it wants them in the same order.

**The last row by hand (calc)**: the old table has 2¹⁷ slots and is 60 % full. When the new one has 2¹⁶ slots, the first 39,328 entries fill it evenly to 60 %. It grows at 90 %, at 58,982. So 19,654 more come, and all of them want the first 32,757 slots, where only 40 % are free. The entry for place x has to go on to about 1.5 x. That's 8,189 slots on average, 1.6 × 10⁸ in all. The smaller tables before it cost a quarter, a sixteenth and so on, together a third more: 2.15 × 10⁸ / 78,656, about 2.7 thousand looks per entry. The program counts 2,728. This estimate leaves out the 10 normal looks and is rough about the smaller tables, so in the other rows it's up to 10 % off: 341, 682 and 1,364.

**What was changed.** The issue was opened on 14 September 2016. On 5 November a change of a few lines was merged: every new map gets a secret of its own, one higher than the last. The comment is still in Rust's source and names the issue. The reviewer didn't call it a solution: it works around the problem in the common case, but whoever brings another hash function still gets the slow copy.

**Lesson**: "random order" isn't random if two maps share the randomness. The same trap waits in every program that copies from one table to a smaller one with the same hash. Reserving the full size first avoids it.

Sources: [[46]](#r46)[[47]](#r47)[[48]](#r48)[[49]](#r49). Runs: [reinsert.c](reinsert.c), [arithmetic.py](arithmetic.py)

A bad hash, a missing tombstone, a table that grew too late: you have now seen each part fail. Do you trust yourself to put the parts together?

# Build your own
A hash map in Python, 151 lines with all its demonstrations. You need Python 3.9 or later and nothing else. Save [build/hashmap.py](build/hashmap.py), open a terminal in its folder, and run one step after the other.

<a id="by-34"></a>
## `BY-34` Hash Map in Five Steps
<!-- Build Your Own | From one slot to a dict | Slots, collisions, deletion, growth and a measurement, each step runs -->
Each step is a class that takes over everything from the one before and adds one idea. The picture that each step prints is the rail: a point is a free slot.

**To read the code**: a `class` bundles data with the functions that work on it, and `self` is the map itself. `class Rack2(Rack1)` means: everything from `Rack1`, plus what follows. A full slot holds a pair `[key, value]`.

**To type along**: step 1 is a whole program. Everything later goes above its last four lines, and after each step the file runs.

**Step 1: slots and a hash.** The class `Rack1` is the map, 10 lines for something that almost works. The rest prints and starts it.

```python
"""A hash map in five steps. One step: python3 hashmap.py step3    All steps and both failures: python3 hashmap.py"""
import random, sys, time
EMPTY, TOMBSTONE = None, "taken"                   # a slot holds EMPTY, TOMBSTONE or a pair [key, value]
GUESTS = [(2483, "Ana"), (9487, "Ben"), (7483, "Cleo"), (1483, "Dan"), (5480, "Eva"), (6486, "Finn")]

def show(text, rack):                              # prints the rail, a point is a free slot
    row = [s[1] if isinstance(s, list) else s or "." for s in rack.slots]
    print(f"{text:<12}| {' '.join(f'{name:<5}' for name in row).rstrip()}")

def fill(rack, guests):
    for number, name in guests:
        rack.put(number, name)
        show(f"put {number}", rack)
    return rack

class Rack1:                                       # step 1: fixed slots, no answer to a collision
    def __init__(self, slots=8):
        self.slots, self.looks = [EMPTY] * slots, 0
    def home(self, key):
        return hash(key) % len(self.slots)
    def put(self, key, value):
        self.slots[self.home(key)] = [key, value]
    def get(self, key):
        slot = self.slots[self.home(key)]
        return slot[1] if slot and slot[0] == key else None

def step1():
    rack = fill(Rack1(), GUESTS[:3])
    print("get 2483 ->", rack.get(2483), "  get 7483 ->", rack.get(7483))

if __name__ == "__main__":                         # keep this at the end of the file, it runs the parts by name
    for name in sys.argv[1:] or [n for n in list(globals()) if n.startswith(("step", "break"))]:
        print("---", name)
        globals()[name]()
```

```text
$ python3 hashmap.py step1
--- step1
put 2483    | .     .     .     Ana   .     .     .     .
put 9487    | .     .     .     Ana   .     .     .     Ben
put 7483    | .     .     .     Cleo  .     .     .     Ben
get 2483 -> None   get 7483 -> Cleo
```

Cleo's coat was hung over Ana's. The slot keeps the key, so at least `get` notices that it isn't Ana's, instead of giving her the wrong coat. `TOMBSTONE` waits for step 3.

**Step 2: the next free slot.** One new method, `find`, does the walk for both `put` and `get`. That's the most important decision of the program: both must walk the same way.

```python
class Rack2(Rack1):                                # step 2: taken? The next free slot, and look there too
    def find(self, key):
        """Returns (slot of the key or None, slot where it could go)."""
        at = self.home(key)
        for _ in range(len(self.slots)):
            self.looks += 1
            slot = self.slots[at]
            if slot is EMPTY:
                return None, at
            if slot[0] == key:
                return at, at
            at = (at + 1) % len(self.slots)        # after the last slot comes the first
        return None, None                          # everything is taken: step 4 prevents that
    def put(self, key, value):
        self.slots[self.find(key)[1]] = [key, value]
    def get(self, key):
        at = self.find(key)[0]
        return None if at is None else self.slots[at][1]

def step2():
    rack = fill(Rack2(), GUESTS[:4])
    for number, _ in GUESTS[:4]:
        rack.looks = 0
        print(f"get {number} -> {rack.get(number)}, slots looked at: {rack.looks}")
```

```text
$ python3 hashmap.py step2
--- step2
...
put 1483    | .     .     .     Ana   Cleo  Dan   .     Ben
get 2483 -> Ana, slots looked at: 1
get 9487 -> Ben, slots looked at: 1
get 7483 -> Cleo, slots looked at: 2
get 1483 -> Dan, slots looked at: 3
```

**Step 3: delete with a tombstone.** `delete` writes a value that's neither empty nor an entry, and the picture shows it as `taken`. So `find` has to learn two things, marked with "new": go on at a tombstone, and remember the first one as a free place.

```python
class Rack3(Rack2):                                # step 3: delete, and leave a tombstone behind
    leaves = TOMBSTONE
    def delete(self, key):
        at = self.find(key)[0]
        if at is not None:
            self.slots[at] = self.leaves
    def find(self, key):
        at, free = self.home(key), None            # new: free = the first tombstone on the way
        for _ in range(len(self.slots)):
            self.looks += 1
            slot = self.slots[at]
            if slot is EMPTY:
                return None, at if free is None else free
            if slot is TOMBSTONE:                  # new: remember it as a free place, and go on
                free = at if free is None else free
            elif slot[0] == key:
                return at, at
            at = (at + 1) % len(self.slots)
        return None, free

def step3(kind=Rack3):
    rack = fill(kind(), GUESTS[:4])
    rack.delete(7483)
    show("delete 7483", rack)
    rack.looks = 0
    print(f"get 1483 -> {rack.get(1483)}, slots looked at: {rack.looks}")
```

```text
$ python3 hashmap.py step3
--- step3
...
delete 7483 | .     .     .     Ana   taken Dan   .     Ben
get 1483 -> Dan, slots looked at: 3
```

**Step 4: grow in time.** The map counts used slots, tombstones included. If one more would go over two thirds, it takes a table of twice the size and puts everybody in again. The tombstones stay behind.

```python
class HashMap(Rack3):                              # step 4: grow before the slots run out
    limit = 2 / 3
    def __init__(self, slots=8):
        super().__init__(slots)
        self.used = 0                              # entries and tombstones: both make a search longer
    def put(self, key, value):
        at, free = self.find(key)
        if at is None and self.slots[free] is EMPTY:
            if self.used + 1 > self.limit * len(self.slots):
                self.grow()
                free = self.find(key)[1]
            self.used += 1
        self.slots[free] = [key, value]
    def grow(self):
        old = [slot for slot in self.slots if slot is not EMPTY and slot is not TOMBSTONE]
        self.slots, self.used = [EMPTY] * (len(self.slots) * 2), len(old)
        for key, value in old:
            self.slots[self.find(key)[1]] = [key, value]

def step4():
    rack = fill(HashMap(), GUESTS)
    print("slots:", len(rack.slots), "  everybody found:", all(rack.get(k) == v for k, v in GUESTS))
```

```text
$ python3 hashmap.py step4
--- step4
...
put 5480    | Eva   .     .     Ana   Cleo  Dan   .     Ben
put 6486    | .     .     .     Ana   .     .     Finn  .     Eva   .     .     Cleo  Dan   .     .     Ben
slots: 16   everybody found: True
```

That's Figure 9, made by your own program.

**Step 5: measure it.** The program fills a table with 65,536 slots to six loads, counts the looks, and compares with the formula (those are the dots in Figure 8). Then it races against Python's own dict.

```python
def step5(n=100_000):
    rng = random.Random(15)
    numbers = rng.sample(range(10**12), 2 * n)
    here, away = numbers[:n], numbers[n:]
    print("load   there: counted  formula   not there: counted  formula")
    for load in (0.25, 0.5, 0.667, 0.75, 0.875, 0.95):
        load = min(load, n / 2**16)                # a small n can't fill the table further
        rack = Rack2(2**16)
        inside = here[:int(load * 2**16)]
        for k in inside: rack.put(k, k)
        counted = []
        for asked in (rng.sample(inside, len(inside)), away):
            rack.looks = 0
            for k in asked[:30_000]: rack.get(k)
            counted.append(rack.looks / min(len(asked), 30_000))
        f = 1 / (1 - load)
        print(f"{load:.3f}  {counted[0]:14.2f} {(1 + f) / 2:8.2f}  {counted[1]:18.2f} {(1 + f * f) / 2:8.2f}")
    ours, real = HashMap(), {}
    for name, put, get in (("HashMap", ours.put, ours.get), ("dict", real.__setitem__, real.get)):
        t0 = time.perf_counter()
        for k in here: put(k, k)
        t1 = time.perf_counter()
        for k in here: get(k)
        t2 = time.perf_counter()
        print(f"{name:<8} {n} entries: put {(t1 - t0) / n * 1e9:5.0f} ns, get {(t2 - t1) / n * 1e9:5.0f} ns each")
```

```text
$ python3 hashmap.py step5                         LAB-MAC, Python 3.14.7
--- step5
load   there: counted  formula   not there: counted  formula
0.250            1.17     1.17                1.39     1.39
0.500            1.50     1.50                2.51     2.50
0.667            1.99     2.00                5.09     5.01
0.750            2.52     2.50                8.49     8.50
0.875            4.54     4.50               31.22    32.50
0.950           10.84    10.50              198.53   200.50
HashMap  100000 entries: put  1823 ns, get   433 ns each
dict     100000 entries: put    87 ns, get    38 ns each
```

A `get` of your map takes 10 to 30 times as long as one of the dict: here 11 times, and 26 times with Python 3.9.6 on the same computer (1,181 against 46 ns). Both do the same few steps. But yours runs as Python, where every line costs tens of nanoseconds, and the dict is compiled C.

Run: [build/hashmap.py](build/hashmap.py). The times are measured, everything else is the same on every computer.

<a id="by-35"></a>
## `BY-35` Two Ways to Break It
<!-- Build Your Own |  | Delete without a tombstone, and one hash for all keys -->
You understand a part best when you take it out. Both failures of Level 3 are one line away.

**Delete without a tombstone.** The class `NoTombstone` writes "empty" instead.

```python
class NoTombstone(Rack3):                          # break it 1: a delete that leaves nothing behind
    leaves = EMPTY

def break1():
    step3(NoTombstone)
```

```text
$ python3 hashmap.py break1
--- break1
...
delete 7483 | .     .     .     Ana   .     Dan   .     Ben
get 1483 -> None, slots looked at: 2
```

Dan stands in the printed row, and `get` says he isn't there. Nothing crashes. In a real program this is a customer whose order "disappeared", but only on days when somebody else with the same slot was deleted before.

**One hash for all.** `SameHash` is a number whose hash is always 3. That's what the attack of 2011 did with text.

```python
class SameHash(int):                               # break it 2: every key starts at the same slot
    def __hash__(self): return 3

def break2():
    for kind in (int, SameHash):
        for n in (500, 1000, 2000):
            rack = HashMap(4096)                   # large enough, so that nothing but the hash is to blame
            for k in range(n): rack.put(kind(k * 7919), k)
            print(f"{kind.__name__:<8} {n:>5} keys: {rack.looks:>9,} slots looked at")
```

```text
$ python3 hashmap.py break2
--- break2
int        500 keys:       500 slots looked at
int       1000 keys:     1,000 slots looked at
int       2000 keys:     2,000 slots looked at
SameHash   500 keys:   125,250 slots looked at
SameHash  1000 keys:   500,500 slots looked at
SameHash  2000 keys: 2,001,000 slots looked at
```

- **Read the last three lines**: twice the keys, four times the looks. The n-th key passes n − 1 others and then looks at one empty slot, so all together it's n (n + 1) / 2, and 2,000 × 2,001 / 2 = 2,001,000 (**calc**).
- **The first three lines are too good**: the keys are 0, 7,919, 15,838 and so on, in 4,096 slots. The first 4,096 multiples of an odd number all end in different 12 bits, so no two of these keys share a slot. Random keys would collide sometimes.
- **Why does it still give right answers?** A bad hash makes a map slow, never wrong. A missing tombstone makes it wrong and never slow. The second kind of failure is harder to find.

Run: [build/hashmap.py](build/hashmap.py) with `break1` and `break2`

<a id="by-36"></a>
## `BY-36` Exercises
<!-- Build Your Own |  | Five changes, from ten minutes to an afternoon, with answers -->
Change your copy of the program and predict the result before you run it.

1. **A set.** Make a class `HashSet` from `HashMap` with `add(key)` and `has(key)`.
2. **Count words.** Read a text file and count each word with your map. Every word needs a `get` and a `put`. How many searches is that, and how would you save some of them?
3. **Two thirds or 90 %?** Save this as `limit.py` next to `hashmap.py`. What gets worse with a limit of 0.9, what gets better?

   ```python
   from hashmap import *
   keys = random.Random(15).sample(range(10**12), 116_000)
   for limit in (2 / 3, 0.9):
       HashMap.limit = limit
       m = HashMap()
       for k in keys[:58_000]: m.put(k, k)
       print(f"limit {limit:.2f}: {len(m.slots):,} slots", end="")
       for title, asked in (("there", keys[:58_000]), ("not there", keys[58_000:])):
           m.looks = 0
           for k in asked: m.get(k)
           print(f", {title} {m.looks / 58_000:.2f} looks", end="")
       print()
   ```

4. **The tombstone that comes back.** Put a million keys in and delete each at once, so that the map never holds more than one. What happens to `len(slots)`? Repair it.
5. **Delete without tombstones, but right.** After a delete, move the following entries of the run back, if they may stand there. When may an entry move?

<details>
<summary>Answers</summary>

Each answer is a file next to `hashmap.py` that begins with `from hashmap import *`.

1. Like Java's `HashSet`, it's a map with a dummy value. `return self.get(key) is not None` works too, as long as the value is never `None`.

   ```python
   class HashSet(HashMap):
       def add(self, key): self.put(key, True)
       def has(self, key): return self.find(key)[0] is not None
   s = HashSet(); s.add(2483)
   print(s.has(2483), s.has(7483))
   ```

   It prints `True False`.
2. With `get` and `put` it's two searches per word. An entry API saves one for each word that's there already. A new word still needs two here, because `put` searches again. That's `merge` in Java and `entry` in Rust, which save both.

   ```python
   class Counter(HashMap):
       def add_to(self, key, n):
           at = self.find(key)[0]
           if at is None: self.put(key, n)
           else: self.slots[at][1] += n
   c = Counter()
   for word in "the cat and the dog and the bird".split(): c.add_to(word, 1)
   print(c.get("the"), c.get("and"), c.get("cat"))
   ```

   It prints `3 2 1`.
3. It prints:

   ```text
   limit 0.67: 131,072 slots, there 1.40 looks, not there 2.11 looks
   limit 0.90: 65,536 slots, there 4.77 looks, not there 36.79 looks
   ```

   With 0.9 the 58,000 keys stay in half the memory, at a load of 88.5 %. The price is 3.4 times the looks for a key that's there, and 17 times for a missing one. The formula of [`MO-06`](#mo-06) says 4.8 and 38.
4. Each key leaves a tombstone, tombstones count as used, and so the table doubles although it's nearly empty: to 524,288 slots. The repair is the rule of hashbrown in [`ST-19`](#st-19): if the real entries fill at most half of what's allowed, clean up at the same size.

   ```python
   class Tidy(HashMap):
       def grow(self):
           old = [slot for slot in self.slots if isinstance(slot, list)]
           size = len(self.slots)
           if len(old) + 1 > self.limit * size / 2: size *= 2     # really full: double. Otherwise only clean up
           self.slots, self.used = [EMPTY] * size, len(old)
           for key, value in old:
               self.slots[self.find(key)[1]] = [key, value]
   rng = random.Random(4)
   for kind in (HashMap, Tidy):
       m = kind()
       for _ in range(1_000_000):
           k = rng.randrange(10**12)
           m.put(k, k); m.delete(k)
       print(kind.__name__, len(m.slots), "slots")
   ```

   After 6 seconds it prints `HashMap 524288 slots` and `Tidy 8 slots`.
5. This is called backward shift. Walk on from the hole to the next empty slot. An entry may move into the hole if its home slot doesn't lie between the hole and its present place, counted in walking direction. After a move its old place is the new hole. Random puts and deletes against a dict are the only way to trust it.

   ```python
   class Shift(HashMap):
       def delete(self, key):
           hole = self.find(key)[0]
           if hole is None: return
           n, at = len(self.slots), hole
           while True:
               at = (at + 1) % n
               if self.slots[at] is EMPTY: break
               home = self.home(self.slots[at][0])
               if (at - home) % n >= (at - hole) % n:             # its home is at the hole or before it
                   self.slots[hole], hole = self.slots[at], at
           self.slots[hole] = EMPTY
           self.used -= 1
   rng, m, real = random.Random(5), Shift(), {}
   for _ in range(200_000):
       k = rng.randrange(300)
       if rng.random() < 0.5: m.put(k, k); real[k] = k
       else: m.delete(k); real.pop(k, None)
   print("same as a dict:", all(m.get(k) == real.get(k) for k in range(300)), "  used:", m.used, "=", len(real))
   ```

   It prints `same as a dict: True   used: 157 = 157`.

</details>

Formulas: Knuth's, as in [`RF-38`](#rf-38), all **calc**. The tables of Level 2 and 3 come from the page's other programs: `python3` with [arithmetic.py](arithmetic.py), [entry.py](entry.py), [ring.py](ring.py), [dictdump.py](dictdump.py) and [mem.py](mem.py), `cc -O2` with [group.c](group.c), [bench.c](bench.c), [size.c](size.c), [batch.c](batch.c), [small.c](small.c) and [reinsert.c](reinsert.c), `c++ -O2` with [mem.cpp](mem.cpp), `java` with [Mem.java](Mem.java), [Race.java](Race.java) and [Flood.java](Flood.java), `node` with [mem.js](mem.js). The first line of each file shows the whole command.

# Reference
What people get wrong, the formulas, ten maps side by side, words and sources.

<a id="rf-37"></a>
## `RF-37` Common Mistakes
<!-- Reference | To look things up | Eight sentences that sound right and aren't -->
| People say | What's true |
|---|---|
| "A lookup takes constant time" | The number of steps is constant on average, for friendly keys. The time grew from 22.5 to 260 ns on one computer when the table outgrew its caches, with the same steps ([`LP-15`](#lp-15)) |
| "A good hash avoids collisions" | It makes them as rare as chance allows. With 400 guests and 1,000 hooks, 80 find their hook taken, whatever the hash (**calc**: 0 + 1 + ... + 399, divided by 1,000) |
| "Equal hashes mean equal keys" | They mean "look closer". Only the key decides |
| "Deleting makes the table empty again" | It often leaves a tombstone, and the table doesn't get smaller by itself |
| "A set needs much less memory than a map" | In Java it's the same map with a dummy value ([`MU-11`](#mu-11)) |
| "Below 8 keys a list is faster" | On LAB-MAC it's 56 or 2, depending on whether the lookups wait for each other ([`LS-27`](#ls-27)) |
| "A map that only loses an entry now and then is fine for a cache" | In Java 7 it lost a core instead ([`RC-32`](#rc-32)) |
| "The order looked stable in all tests" | Then the tests were too small. The next growth or version changes it |

<a id="rf-38"></a>
## `RF-38` Formulas
<!-- Reference |  | Five formulas to size and judge a table -->
| What | Formula | Example (**calc**) |
|---|---|---|
| Load a | entries / slots | 1,000,000 / 2²¹ = 0.477 |
| Looks for a key that's there, next slot | (1 + 1 / (1 − a)) / 2 | a = 0.75: 2.5 |
| Looks for a missing key, next slot | (1 + 1 / (1 − a)²) / 2 | a = 0.75: 8.5 |
| Bytes per entry, Swiss table | (key + value + 1) / a | 17 / 0.477 = 35.7 |
| Comparisons if all n keys collide | n (n − 1) / 2 | n = 58,823: 1.73 × 10⁹ |

The second and third hold for random hashes and "take the next slot". Groups with tags do better ([`ST-17`](#st-17)).

Sources: [[51]](#r51). Arithmetic: [arithmetic.py](arithmetic.py)

<a id="rf-39"></a>
## `RF-39` Hash Map Implementations
<!-- Reference |  | Layout, limit, order, stable addresses and bytes per entry of 10 maps -->
Bytes per entry are **calc** for an 8-byte key and an 8-byte value: at the limit, and right after doubling. Objects behind pointers are not included.

| Map | Layout | Group | Limit | Bytes at the limit | After doubling | Addresses stable | Order |
|---|---|---:|---:|---:|---:|---|---|
| Rust `HashMap` (hashbrown) | flat | 16, Arm 8 | 7/8 | 19.4 | 38.9 | no | none |
| `absl::flat_hash_map` | flat | 16, Arm 8 | 7/8 | 19.4 | 38.9 | no | none |
| Go `map` since 1.24 | groups in tables of up to 1024 slots | 8 | 7/8 | 19.4 | 38.9 per table | no address allowed | random |
| `folly::F14ValueMap` | chunks of 256 bytes | 14 | 12/14 | 21.3 | 42.7 | no | none |
| `boost::unordered_flat_map` | flat | 15 | 7/8 | 19.5 | 39.0 | no | none |
| `std::unordered_map` (libc++) | node per entry | - | 1.0 | 32 + 8 = 40 | 32 + 16 = 48 | yes | none |
| Java `HashMap` | node per entry | - | 0.75 | 32 + 5.3 = 37.3 | 32 + 10.7 = 42.7 | references to objects | none |
| Python `dict` | index + dense entries | - | 2/3 | 24 + 6 = 30 | 48 + 12 = 60 | references to objects | insertion |
| JavaScript `Map` (V8) | dense entries with chains | - | 2 per bucket | 28 | 56 | references to objects | insertion |
| .NET `Dictionary` | dense entries with chains | - | 1.0 | 28 | 56 | no | none promised |

**Counting with one search** ([`MU-09`](#mu-09)). The number in brackets says how often the line searches for a known key and for a new one.

| | Ask, then write | One search |
|---|---|---|
| C++ | `if (auto it = m.find(id); it != m.end()) it->second++; else m.emplace(id, 1);` (1, 2) | `m[id]++;` (1, 1). A new counter starts at 0 by itself |
| C++, other first value | `if (!m.contains(id)) m.emplace(id, first); m[id]++;` (2, 3) | `m.try_emplace(id, first).first->second++;` (1, 1) |
| Rust | `if let Some(n) = m.get_mut(&id) { *n += 1 } else { m.insert(id, 1); }` (1, 2) | `*m.entry(id).or_insert(0) += 1;` (1, 1) |
| Java | `m.put(id, m.getOrDefault(id, 0) + 1);` (2, 2) | `m.merge(id, 1, Integer::sum);` (1, 1) |

- **The gain is largest when the first value is expensive**: Rust's `or_insert_with` makes it only if the key is new. C++'s `try_emplace` leaves its arguments alone if the key exists, while `emplace` may already have taken their contents over.
- **Java and Python need the objects on top**: + 48 bytes for two `Long`, + 64 for two ints.
- **Python**: 4-byte indexes, 24-byte entries: (4 + 24 × 2/3) / (2/3) = 30. **.NET**: hash 4 + next 4 + key 8 + value 8 + bucket 4 = 28.

Sources: [[3]](#r3)[[4]](#r4)[[7]](#r7)[[8]](#r8)[[10]](#r10)[[13]](#r13)[[21]](#r21)[[20]](#r20)[[22]](#r22)[[24]](#r24)[[26]](#r26)[[32]](#r32)[[37]](#r37)

<a id="rf-40"></a>
## `RF-40` Glossary
<!-- Reference |  | The words of this page in one line each -->
| Term | Meaning |
|---|---|
| **Bucket** | In a chained table: one place of the array with the list behind it. In Rust's source: a slot. |
| **Chaining** | Entries with the same place hang in a list behind it. |
| **Control byte** | One byte per slot that says empty, deleted, or full with a tag. |
| **Flat map** | The entries lie in the table itself, so they move when it grows. |
| **Group** | The 8 to 16 control bytes that are compared together. F14 says chunk. |
| **Limit** | The highest load before the table grows, also maximum load factor. |
| **Node map** | Each entry has its own allocation and never moves. |
| **Open addressing** | All entries lie in the array. If a place is taken, the search goes on by a rule. |
| **Probe** | One step of the search: here, one group. |
| **Salt** | 16 hash bits kept in the unused bits of a pointer (DuckDB). |
| **Tag** | 7 or 8 bits of the hash, compared before the key. Not the tombstone. |
| **Tombstone** | The mark of a deleted slot that a search must still pass. |

<a id="rf-41"></a>
## `RF-41` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Agner Fog, *Instruction tables*, part Zen 4: IMUL 3 cycles, PCMPEQB 1, PMOVMSKB 3, TZCNT 1, MOVD to vector 4, PSHUFB 2 [link](https://www.agner.org/optimize/instruction_tables.pdf) | `read` |
| <a id="r2"></a>2 | Agner Fog, *The microarchitecture of Intel, AMD, and VIA CPUs*, branch misprediction on Zen 4 [link](https://www.agner.org/optimize/microarchitecture.pdf) | `read` |
| <a id="r3"></a>3 | Abseil, `raw_hash_set.h`: design comment, load limit, cloned bytes, split of the hash [link](https://raw.githubusercontent.com/abseil/abseil-cpp/20260817.0/absl/container/internal/raw_hash_set.h) | `read` |
| <a id="r4"></a>4 | hashbrown, `raw.rs`: limit, layout, mirrored group, erase, rehash in place [link](https://raw.githubusercontent.com/rust-lang/hashbrown/v0.17.2/src/raw.rs) | `read` |
| <a id="r5"></a>5 | hashbrown, `control/tag.rs` [link](https://raw.githubusercontent.com/rust-lang/hashbrown/v0.17.2/src/control/tag.rs) `control/group/neon.rs` [link](https://raw.githubusercontent.com/rust-lang/hashbrown/v0.17.2/src/control/group/neon.rs) and `control/group/generic.rs` [link](https://raw.githubusercontent.com/rust-lang/hashbrown/v0.17.2/src/control/group/generic.rs) | `read` |
| <a id="r6"></a>6 | Abseil, `hashtable_control_bytes.h` [link](https://raw.githubusercontent.com/abseil/abseil-cpp/20260817.0/absl/container/internal/hashtable_control_bytes.h), `raw_hash_set.cc` (WasNeverFull, 25/32) [link](https://raw.githubusercontent.com/abseil/abseil-cpp/20260817.0/absl/container/internal/raw_hash_set.cc), and Go, `internal/runtime/maps/map.go` [link](https://raw.githubusercontent.com/golang/go/go1.24.0/src/internal/runtime/maps/map.go) | `read` |
| <a id="r7"></a>7 | Folly, `F14Table.h`: slots per chunk, padding, overflow count [link](https://raw.githubusercontent.com/facebook/folly/v2026.12.14.00/folly/container/detail/F14Table.h) | `read` |
| <a id="r8"></a>8 | Go, `internal/runtime/maps/group.go` [link](https://raw.githubusercontent.com/golang/go/go1.24.0/src/internal/runtime/maps/group.go) and `table.go` [link](https://raw.githubusercontent.com/golang/go/go1.24.0/src/internal/runtime/maps/table.go) | `read` |
| <a id="r9"></a>9 | Go blog, "Faster Go maps with Swiss Tables" [link](https://raw.githubusercontent.com/golang/website/b1d6741291d4867eb73bc1448a70fd80b95a4fef/_content/blog/swisstable.md) | `read` |
| <a id="r10"></a>10 | CPython 3.14, `pycore_dict.h`: entry structs, index widths [link](https://raw.githubusercontent.com/python/cpython/v3.14.7/Include/internal/pycore_dict.h) | `read` |
| <a id="r11"></a>11 | Python documentation, Built-in Types, dict [link](https://docs.python.org/3/library/stdtypes.html) | `read` |
| <a id="r12"></a>12 | CPython 3.14, `dictobject.c`: usable fraction, probing, layout comment [link](https://raw.githubusercontent.com/python/cpython/v3.14.7/Objects/dictobject.c) | `read` |
| <a id="r13"></a>13 | OpenJDK 26, `HashMap.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/HashMap.java), and the documentation of `HashMap` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/HashMap.html) and `Map` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Map.html) | `read` |
| <a id="r14"></a>14 | OpenJDK 26, `HashSet.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/HashSet.java) | `read` |
| <a id="r15"></a>15 | JEP 519: Compact Object Headers, Java 25 [link](https://openjdk.org/jeps/519) | `read` |
| <a id="r16"></a>16 | JEP 534: Compact Object Headers by Default, Java 27 [link](https://openjdk.org/jeps/534) | `read` |
| <a id="r17"></a>17 | OpenJDK, G1 collector: objects of half a region and more get whole regions | `lit` |
| <a id="r18"></a>18 | Go, `internal/abi/map.go`: 8 slots, 128 bytes inline [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/internal/abi/map.go) | `read` |
| <a id="r19"></a>19 | Go 1.23, `runtime/map.go`: buckets and overflow buckets [link](https://raw.githubusercontent.com/golang/go/go1.23.0/src/runtime/map.go) | `read` |
| <a id="r20"></a>20 | Rust documentation, `std::collections::HashMap` [link](https://doc.rust-lang.org/std/collections/struct.HashMap.html) | `read` |
| <a id="r21"></a>21 | Folly, `F14.md` [link](https://raw.githubusercontent.com/facebook/folly/v2026.12.14.00/folly/container/F14.md) | `read` |
| <a id="r22"></a>22 | Boost.Unordered, `foa/core.hpp`: 15 slots, overflow byte, tag values, limit [link](https://raw.githubusercontent.com/boostorg/unordered/boost-1.93.0/include/boost/unordered/detail/foa/core.hpp) | `read` |
| <a id="r23"></a>23 | Bronson, Shi, "Open-sourcing F14 for faster, more memory-efficient hash tables", Meta, 2019 [link](https://engineering.fb.com/2019/04/25/developer-tools/f14/) | `read` |
| <a id="r24"></a>24 | C++ working draft, [unord.req.general] [link](https://eel.is/c++draft/unord.req.general) | `read` |
| <a id="r25"></a>25 | ECMAScript language specification, Map objects: iteration in insertion order | `lit` |
| <a id="r26"></a>26 | C++ working draft, [unord.map.modifiers] [link](https://eel.is/c++draft/unord.map.modifiers) | `read` |
| <a id="r27"></a>27 | OpenJDK 26, `String.java`, field `hash` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/lang/String.java) | `read` |
| <a id="r28"></a>28 | Pibiri, Trani, "PTHash: Revisiting FCH Minimal Perfect Hashing", SIGIR 2021 [link](https://arxiv.org/abs/2104.10402) | `read` |
| <a id="r29"></a>29 | OpenJDK 7, `HashMap.java`, `transfer` [link](https://raw.githubusercontent.com/openjdk/jdk7u/jdk7u351-ga/jdk/src/share/classes/java/util/HashMap.java) | `read` |
| <a id="r30"></a>30 | OpenJDK 8, `HashMap.java`, `resize` [link](https://raw.githubusercontent.com/openjdk/jdk8u/jdk8u532-b00/jdk/src/share/classes/java/util/HashMap.java) | `read` |
| <a id="r31"></a>31 | Mailinator blog, "A Beautiful Race Condition", 2009 [link](https://mailinator.blogspot.com/2009/06/beautiful-race-condition.html) | `read` |
| <a id="r32"></a>32 | V8, `ordered-hash-table.h`, the copy in Node 26.14.0 [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/deps/v8/src/objects/ordered-hash-table.h) | `read` |
| <a id="r33"></a>33 | PostgreSQL 17, `simplehash.h` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/lib/simplehash.h), and the hash join in `nodeHash.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/executor/nodeHash.c) | `read` |
| <a id="r34"></a>34 | PostgreSQL 17 documentation, Resource Consumption [link](https://www.postgresql.org/docs/17/runtime-config-resource.html) | `read` |
| <a id="r35"></a>35 | DuckDB, `ht_entry.hpp`: pointer and salt [link](https://raw.githubusercontent.com/duckdb/duckdb/v2.0.1/src/include/duckdb/execution/ht_entry.hpp), and `join_hashtable.hpp`: probing, chains, load [link](https://raw.githubusercontent.com/duckdb/duckdb/v2.0.1/src/include/duckdb/execution/join_hashtable.hpp) | `read` |
| <a id="r36"></a>36 | DuckDB, "No Memory? No Problem. External Aggregation in DuckDB", 2024 [link](https://duckdb.org/2024/03/29/external-aggregation.html) | `read` |
| <a id="r37"></a>37 | .NET, `Dictionary.cs`, struct `Entry` [link](https://raw.githubusercontent.com/dotnet/runtime/v10.0.16/src/libraries/System.Private.CoreLib/src/System/Collections/Generic/Dictionary.cs) | `read` |
| <a id="r38"></a>38 | AMD, *Software Optimization Guide for the AMD Zen4 Microarchitecture*, 57647, revision 1.00, section 2.8 [link](https://kib.kiev.ua/x86docs/AMD/Optimization/57647_1.00_Software%20Optimization%20Guide%20for%20the%20AMD%20Zen4%20Microarchitecture.zip) | `read` |
| <a id="r39"></a>39 | oCERT-2011-003, "multiple implementations denial-of-service via hash algorithm collision" [link](http://ocert.org/advisories/ocert-2011-003.html) | `read` |
| <a id="r40"></a>40 | n.runs-SA-2011.004, "web programming languages and platforms - DoS through hash table", 28 December 2011 [link](https://seclists.org/fulldisclosure/2011/Dec/477) | `read` |
| <a id="r41"></a>41 | Crosby, Wallach, "Denial of Service via Algorithmic Complexity Attacks", USENIX Security 2003 [link](https://www.usenix.org/legacy/event/sec03/tech/full_papers/crosby/crosby_html/) | `read` |
| <a id="r42"></a>42 | PEP 456: Secure and interchangeable hash algorithm, Python 3.4 [link](https://peps.python.org/pep-0456/) | `read` |
| <a id="r43"></a>43 | JEP 180: Handle Frequent HashMap Collisions with Balanced Trees, Java 8 [link](https://openjdk.org/jeps/180) | `read` |
| <a id="r44"></a>44 | Apache Tomcat 7.0.109, The HTTP Connector, `maxParameterCount` [link](https://tomcat.apache.org/tomcat-7.0-doc/config/http.html) | `read` |
| <a id="r45"></a>45 | Node.js, July 15, 2025 Security Releases, HashDoS in V8 [link](https://nodejs.org/en/blog/vulnerability/july-2025-security-releases) | `read` |
| <a id="r46"></a>46 | Rust issue 36481, "Exposure of HashMap iteration order allows for O(n²) blowup", 2016 [link](https://github.com/rust-lang/rust/issues/36481) | `read` |
| <a id="r47"></a>47 | Rust pull request 37470, "Don't reuse RandomState seeds", merged 5 November 2016 [link](https://github.com/rust-lang/rust/pull/37470) | `read` |
| <a id="r48"></a>48 | Accidentally Quadratic, "Rust hash iteration+reinsertion", 2016 [link](https://accidentallyquadratic.tumblr.com/post/153545455987/rust-hash-iteration-reinsertion) | `read` |
| <a id="r49"></a>49 | Rust 1.100, `std/src/hash/random.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.100.0/library/std/src/hash/random.rs) | `read` |
| <a id="r50"></a>50 | Python documentation, Command line and environment, option `-R` [link](https://docs.python.org/3/using/cmdline.html), and What's New in Python 3.3 [link](https://docs.python.org/3/whatsnew/3.3.html) | `read` |
| <a id="r51"></a>51 | Knuth, *The Art of Computer Programming*, volume 3, section 6.4: linear probing | `lit` |
