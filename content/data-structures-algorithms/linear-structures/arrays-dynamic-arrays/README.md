<!-- HP-04.09 | deep | M -->
# Arrays & Dynamic Arrays
`HP-04.09` [Data Structures & Algorithms](../../README.md) › Data Structures › Linear Structures · about 62 minutes

An array is a row of equal places in memory, so the place of each element can be calculated instead of searched. The lists of Python, Java, JavaScript, Go, Rust and C++ are all arrays that move to a larger block when they're full. After this page you can explain at dinner why that works, use such lists without their traps, predict what growing costs, and build one yourself out of raw bytes.

**Needs**: nothing but variables, functions and loops. **Leads to**: [Strings](../strings/README.md), [Binary Search](../../algorithm-paradigms/binary-search/README.md), [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md), [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Row of Chairs</a></td><td>How to find one singer without walking along the row</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Seventeenth Singer</a></td><td>Why the choir moves to a room twice as large, and not to one with one chair more</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Ben's Note</a></td><td>What a move does to somebody who wrote down the old place</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">A Chair in the Middle</a></td><td>Why the end of the row is cheap and the middle isn't</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Chairs to Memory</a></td><td>The same choir inside a computer, its words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- Using It -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>Read and write</h8></td>
    <td nowrap><code>US-06</code></td><td><a href="#us-06">Index & Address</a></td><td>What a[12] does, and what happens outside the borders</td></tr>
    <tr><td nowrap><code>US-07</code></td><td><a href="#us-07">Append & Reserve</a></td><td>What an append costs on average, and how to avoid the moves altogether</td></tr>
    <tr><td nowrap><code>US-08</code></td><td><a href="#us-08">Insert & Remove</a></td><td>What it costs at the end, at the front and in the middle</td></tr>
    <tr><td nowrap><code>US-09</code></td><td><a href="#us-09">Changing While Looping</a></td><td>Why a loop that removes elements skips some of them</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">Choosing a Container</a></td><td>When an array is the right place, and when it isn't</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One move, step by step</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">The 17th Append</a></td><td>New block, copy, free, and the note that nobody corrected</td></tr>
    <!-- Memory & Bytes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Memory & Bytes</h3>
    <h8>What really lies there</h8></td>
    <td nowrap><code>MB-12</code></td><td><a href="#mb-12">Vector & List in Memory</a></td><td>The 24 bytes of a vector, and a Python list whose places hold only addresses</td></tr>
    <!-- Growth -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Growth</h3>
    <h8>How much larger the next room is</h8></td>
    <td nowrap><code>GR-13</code></td><td><a href="#gr-13">Growth Factor</a></td><td>Copies against empty places, for any factor</td></tr>
    <tr><td nowrap><code>GR-14</code></td><td><a href="#gr-14">Growth Rules by Language</a></td><td>What seven libraries really do, from their source code and counted here</td></tr>
    <tr><td nowrap><code>GR-15</code></td><td><a href="#gr-15">Realloc & Old Blocks</a></td><td>How to grow without copying, and whether 1.5 really fits into the old rooms</td></tr>
    <tr><td nowrap><code>GR-16</code></td><td><a href="#gr-16">Append Latency</a></td><td>How long the one slow append takes, and who has to wait for it</td></tr>
    <!-- Machine Code -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Machine Code</h3>
    <h8>One address, one comparison</h8></td>
    <td nowrap><code>MC-17</code></td><td><a href="#mc-17">Address, Read & Bounds Check</a></td><td>How an index becomes an instruction, what the read costs, and what the check</td></tr>
    <tr><td nowrap><code>MC-18</code></td><td><a href="#mc-18">Memmove vs Linked List</a></td><td>Whether Sofia is faster in a linked list, and from which size on</td></tr>
    <tr><td nowrap><code>MC-19</code></td><td><a href="#mc-19">Slices & Views</a></td><td>Two names for the same places, and when they suddenly part</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>The border that wasn't there</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudbleed</a></td><td>Cloudflare 2017: a pointer that stepped over the end of a buffer</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Stagefright</a></td><td>Android 2015: a growing array whose new size was too large for its own type</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From bytes to a list</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Dynamic Array in Three Steps</a></td><td>Index, append, insert and remove, each on its own</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It & Test It</a></td><td>Ben's note in your own array, and a test over all short rows</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Three tasks from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Numbers, words and sources</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes & Formulas</a></td><td>What people get wrong about arrays, and the sums of this page</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page, each in one sentence</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A choir in a music school, on two Monday evenings. No computer needed.

<a id="id-01"></a>
## `ID-01` One Row of Chairs
<!-- The Idea | A scene | How to find one singer without walking along the row -->
Ruth conducts a choir of sixteen, and she wants all of them in one row, because she likes to see every mouth. The music school has rooms made for that: one row of chairs along the wall, joined at the armrests and screwed to the floor. The choir sits in the Blue Room, which has 16 chairs.

![A row of folding seats in an auditorium, seen from the front. The seats share their armrests and are screwed to the floor](./figures/seats.jpg)

*Figure 1: Seats that share their armrests, in an auditorium of George Washington University. Each is as wide as its neighbor, and nobody can push one more in between. Photo: Ser Amantio di Nicolao, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Seats,_Lisner_Auditorium.jpg). Scaled down.*

Every chair is 50 centimeters wide, and the row begins right at the door. Ruth numbers the chairs in an odd way. The number of a chair says **how many chairs stand before it**. So the first one is chair 0, the next one is chair 1, and Ana sits on chair 12.

Now Ruth wants to hand something to the singer on chair 12. She doesn't count chairs and doesn't ask for names. She calculates: 12 chairs of 50 centimeters are 6 meters. She walks 6 meters from the door, and there's Ana.

![A row of 16 chairs seen from above, with a door at the left end. Ana sits on chair 12, and a line from the door to her chair says 12 times 50 cm is 6 m](./figures/row.svg)

*Figure 2: One multiplication replaces the search. It works because all chairs have the same width and there's no gap between them.*

For chair 3 the calculation is just as short, and it would be for chair 3,000. Two conditions carry all of this: **equal width** and **no gaps**. And they're the reason for the trouble that comes on the second Monday.

<a id="id-02"></a>
## `ID-02` The Seventeenth Singer
<!-- The Idea |  | Why the choir moves to a room twice as large, and not to one with one chair more -->
On the second Monday Quinn wants to join. She's number 17, and the Blue Room has 16 chairs. No chair can be added, because behind the last one there's a wall, and behind the wall are other people. So everybody gets up and moves to the Green Room, which has 32 chairs. All keep their numbers: Ana sits on chair 12 again. Then Quinn takes chair 16.

Sixteen people had to move so that one could sit down. That sounds like a bad deal. But Ruth remembers how the choir began, with one singer in a tiny room with one chair. Whenever the room was full, they took one with twice as many:

| Who arrives | The full room | The new room | Who has to move | Moves so far |
|---|---:|---:|---:|---:|
| singer 2 | 1 chair | 2 chairs | 1 | 1 |
| singer 3 | 2 chairs | 4 chairs | 2 | 3 |
| singer 5 | 4 chairs | 8 chairs | 4 | 7 |
| singer 9 | 8 chairs | 16 chairs | 8 | 15 |
| singer 17, Quinn | 16 chairs | 32 chairs | 16 | 31 |

So 8 singers cost 1 + 2 + 4 = 7 moves in all, and 17 singers cost 31. That's less than two per singer. The big moves are bad evenings, but they get rarer as the choir gets bigger.

Tom keeps the choir's money, and he finds this wasteful. After Quinn has sat down, 15 chairs in the Green Room stay empty, and the choir pays for them. His plan: always take a room with **exactly one more chair**. Then nothing stays empty. But then the choir moves for every single newcomer: 1 + 2 + 3 + ... + 16 = 136 moves for 17 singers, instead of 31. For 100 singers it's 4,950 moves instead of 127.

![Two staircases of rooms for 17 singers. Doubling needs six rooms of 1, 2, 4, 8, 16 and 32 chairs and 31 moves. One more chair each time needs 17 rooms and 136 moves](./figures/rooms.svg)

*Figure 3: Each bar is a room. The blue or green part shows who had to walk there, and pink is the newcomer. Doubling leaves chairs empty and saves the walking. One more chair each time leaves nothing empty, and everybody walks all the time.*

Doubling pays with empty chairs, and Tom's plan pays with walking. For a choir that keeps growing, the empty chairs are the better price.

<a id="id-03"></a>
## `ID-03` Ben's Note
<!-- The Idea |  | What a move does to somebody who wrote down the old place -->
Ben is Ana's brother. On the first Monday he brings her a sandwich, and to find her faster next time he writes a note: **"Blue Room, 6 meters from the door."** It's a good note. It leads him to the right chair without asking anybody.

On the second Monday Quinn arrives, and the choir moves to the Green Room. The school gives the empty Blue Room to a chess club of sixteen, at once. Nobody tells Ben, because nobody knows that there's a note.

![Four pictures. Ben writes Blue Room, 6 meters. The choir moves to the Green Room because Quinn came. The chess club takes the Blue Room. Ben walks 6 meters and gives the sandwich to a chess player](./figures/note.svg)

*Figure 4: Ben does everything right, and the sandwich goes to a stranger. The note didn't change. What it leads to did.*

Look at how quiet this failure is. The Blue Room still exists, there's still a chair after 6 meters, and somebody sits on it. In an empty room Ben would have noticed at once. Here he hands over the sandwich with his eyes on his phone, and Ana goes hungry in another room.

And with 15 singers in the Blue Room it wouldn't have happened at all. Then Quinn would have taken the last free chair, and Ben's note would have stayed right. The note only breaks on the day of a move.

**The cure** is a better note: **"Ruth's choir, chair 12."** At the entrance of the school there's a board that says where each group sits today. Ben looks at the board first, walks to the door of that room, and then goes 6 meters.

![Two pictures. The board at the entrance says Ruth's choir, Green Room. Ben has a note with Ruth's choir, chair 12, walks to the Green Room and finds Ana after 6 meters](./figures/board.svg)

*Figure 5: The new note names the group and the chair, and the board knows the room. That's one more look for Ben, and it survives every move.*

<a id="id-04"></a>
## `ID-04` A Chair in the Middle
<!-- The Idea |  | Why the end of the row is cheap and the middle isn't -->
The choir now has 17 singers on the chairs 0 to 16. The next newcomer is Sofia. She has a very high voice, and the high voices sit near the door. She belongs on chair 3.

There's no gap at chair 3, and there must never be one. So the singers on the chairs 3 to 16 get up, 14 people, and each moves one chair away from the door. The one on chair 16 goes first, to chair 17. Then the one on chair 15, and so on. If the one on chair 3 went first, they'd land on somebody's lap. In the end chair 3 is free, and Sofia sits down.

![Four rows of chairs. Sofia wants chair 3, and arrows show 14 singers moving one chair to the right. Then she sits on chair 3 and Ana on 13. When Sofia leaves, either 14 singers move back, or the last singer alone comes to chair 3](./figures/middle.svg)

*Figure 6: In the middle of the row, everybody behind the place has to move. If the order doesn't matter, one move is enough. (The empty chairs 18 to 31 of the Green Room aren't drawn.)*

When Sofia leaves again, there are two ways:

- **Close the gap in order**: the 14 singers on the chairs 4 to 17 each move one chair back.
- **Fill the gap with the last one**: the singer on chair 17 comes to chair 3. That's a single move, but now a deep voice sits among the high ones. If the order matters, this way is out.

At the end of the row nobody has to move, neither for a newcomer nor when somebody leaves, as long as there's a free chair. And there's one more victim of Sofia's arrival: Ana sat on chair 12 and now sits on 13. Even Ben's better note is wrong this time. A number survives the move to another room, but it doesn't survive somebody who squeezes in before it.

<a id="id-05"></a>
## `ID-05` From Chairs to Memory
<!-- The Idea |  | The same choir inside a computer, its words, and where you met it today -->
The memory of a computer is one very long row of tiny places, and each has a number. A program that needs room for many things of the same kind asks for a stretch of that row. It puts the things side by side, and from then on it calculates like Ruth. Such a stretch is an **array**.

| At the music school | In the computer | In one sentence |
|---|---|---|
| The row of chairs | **Array** | Things of equal size, side by side, without a gap. |
| A singer | **Element** | One of the things in the array: a number, a color, a price. |
| The number of a chair | **Index** | How many elements stand before this one, so the first has index 0. |
| "Blue Room, 6 meters from the door" | **Address** | The exact place in memory. |
| Ben's first note | **Pointer** | An address that somebody has written down. |
| The board at the entrance, with "chair 12" | **Name and index** | The name of the array knows where the block is today, and from there the index is counted. |
| How many people sit there | **Length** | The number of elements in use. |
| How many chairs the room has | **Capacity** | The number of places that the block of memory has. |
| Quinn takes the next chair | **Append** | Put an element behind the last one. |
| The move to the Green Room | **Growing** | Get a larger block and copy everything into it. |

An array that grows by itself is called a **dynamic array**. In most programming languages it's simply "the list".

- **Where the picture stops being true.** Singers leave their chairs when they move. A computer copies, as if each singer had a double: for a short while every number is in both rooms. The old room often isn't cleared, either. Then the doubles sit there until the next user of the room puts something else on their chairs. Ben would look up sooner or later and see a stranger. A program never looks at faces, it takes what's there. And Ruth walks longer to chair 12 than to chair 0. A computer doesn't walk, it does the same calculation for each. (How fast it then gets the element is another question, and Level 3 measures it.)
- **Where you've met it.** A photo on your phone is a long row of colors, dot after dot. A song is a long row of numbers. And when you scroll through a chat, the messages that are loaded lie in an array that grows while you scroll.

**In one breath**: In a row of equal places without gaps, the place of each element is one multiplication, so nobody has to search. When the row is full, everybody moves to one that's twice as long, and because that happens more and more rarely, it costs less than two moves for each element. But whoever wrote down an old place now has a note that leads to strangers.

What does a program do when it appends the 17th element, and what do you have to know when you use such a list every day?

# Level 2: How it works
The same choir as a program. Each singer is one whole number, their member number: the first singer has 100, Ana on chair 12 has 112, and Quinn has 116. A few words come first:

- **Byte**: the smallest piece of memory that has an address of its own. A whole number usually takes 8 bytes. That's the width of a chair here.
- **Block**: a stretch of memory that belongs to one user, like the Blue Room.
- **Library**: the ready-made part of a programming language. The dynamic array comes from there.
- **Allocator**: the part of a program's library that hands out blocks and takes them back. It's the office of the music school. To **allocate** is to ask for a block, to **free** is to give it back.
- **O(1)**, **O(n)** and **O(log n)**: work that stays the same however long the array is, work that grows along with it, and work that grows by one step when the array doubles. [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md) explains all three.

![The name choir leads to three fields: address, length 17, capacity 32. The address leads to a block with 32 places of 8 bytes. 17 hold the numbers 100 to 116, 15 are free](./figures/parts.svg)

*Figure 7: A dynamic array has two parts. The small one is the board at the entrance: it knows where the block is, how much of it is in use and how large it is. The large one holds the elements.*

The way of one append:

1. Compare length and capacity. If they differ, there's a free place: write the new element there, add 1 to the length, done.
2. If they're equal, ask the allocator for a larger block, here one with twice as many places.
3. Write the new element into the new block, behind the places of the old ones. Level 3 shows why it goes first.
4. Copy all old elements into the new block.
5. Note the new address and the new capacity, and add 1 to the length.
6. Free the old block.

## Reference array
| Parameter | Value | Origin |
|---|---|---|
| The choir | 17 numbers, 100 to 116, each 8 bytes wide | set |
| Ana | index 12, value 112 | set |
| Growth | twice the capacity: 1, 2, 4, 8, 16, 32 | set |
| Old block, the Blue Room | 16 places = 128 bytes | calc |
| New block, the Green Room | 32 places = 256 bytes, 136 of them in use | calc |
| Distance from the start to Ana | 12 × 8 = 96 bytes, the 6 meters of the scene | calc |
| A large array | 1,000,000 numbers = 8 MB | calc |

**set** is a value chosen for this page, **calc** is computed here, and **typ** is a usual order of magnitude.

<a id="us-06"></a>
## `US-06` Index & Address
<!-- Using It | Read and write | What a[12] does, and what happens outside the borders -->
`choir[12]` means: go to the start of the block, add 12 times the size of an element, and read what's there. That's all, so the work is the same for each index: O(1). To write works the same way. How long the memory takes to answer does depend on what was read before: [Address, Read & Bounds Check](#mc-17) has the times.

```text
address of choir[i]  =  start + 8 × i
start of the block   =  1000
choir[0]             =  1000 + 8 × 0   =  1000
choir[12]            =  1000 + 8 × 12  =  1096
choir[16]            =  1000 + 8 × 16  =  1128
choir[17]            =  1000 + 8 × 17  =  1136      nobody sits there
```

That's also why nearly all languages count from 0: the index is a distance, and the first element has none. With a first index of 1, the formula would need a "minus 1" each time.

The formula doesn't know where the array ends. `choir[17]` has an address like any other. What happens then depends on the language:

| Language | `choir[17]` with 17 elements | `choir[-1]` |
|---|---|---|
| Python | `IndexError` | the last element |
| Java | `IndexOutOfBoundsException` | the same exception |
| Go | the program panics, which usually ends it | a fixed −1 doesn't compile, a variable with −1 panics |
| Rust | the same | doesn't compile: an index is a number without a sign (`usize`) |
| JavaScript | `undefined`, no error | `undefined` too, `choir.at(-1)` gives the last |
| C, C++ with `[]` | [undefined behavior](../../../languages-compilers/compiler-optimization/undefined-behavior/README.md), which means that anything may happen. Often it reads whatever lies there | the same |

The last row is the dangerous one. There's no error, and the program goes on with bytes that belong to somebody else. In 2017 a slip of this kind sent private data of strangers to visitors of websites: [Cloudbleed](#rc-20).

- **The last element** has the index length − 1. Writing `<= length` in a loop is one round too many. It's the most common mistake with arrays.
- **An empty array** has no last element. Every "first", "last" or "largest" needs an answer for that case.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18)[[28]](#r28)

<a id="us-07"></a>
## `US-07` Append & Reserve
<!-- Using It |  | What an append costs on average, and how to avoid the moves altogether -->
Most appends write 8 bytes and are done. A few find the block full and copy everything. Over all appends the copies add up to less than two per element with doubling, so an append costs O(1) **on average over the whole row**. The name for that is **amortized**. It's a promise about the sum of many appends, never about a single one, and [Amortized Analysis](../../asymptotic-analysis/amortized-analysis/README.md) is about ways to prove it.

If you know how many elements will come, you can **reserve**: ask for a block of that size before the first append. Then there's one block from the start, and nobody moves. You only need the row of your own language:

| Language | Append | Block for 17 elements from the start | Give back unused places |
|---|---|---|---|
| Python | `choir.append(x)` | not offered by `list`; `[0] * 17` makes 17 elements at once | shrinks by itself once less than half is in use, small lists since 3.15 not |
| Java | `choir.add(x)` | `new ArrayList<>(17)` | `choir.trimToSize()` |
| Go | `choir = append(choir, x)` | `make([]int64, 0, 17)` | `slices.Clip` lowers the capacity but keeps the block. Copying the elements frees it |
| Rust | `choir.push(x)` | `Vec::with_capacity(17)` | `choir.shrink_to_fit()` |
| C++ | `choir.push_back(x)` | `choir.reserve(17)` | `choir.shrink_to_fit()`, a request that the library may refuse |

With doubling, that saves 5 moves of the block and 31 copies for the choir. For a million elements it saves 20 moves and about a million copies.

- **Never reserve one more in a loop.** `v.reserve(v.size() + 1)` before each `push_back` is Tom's plan. The library of GCC, the usual C++ compiler on Linux, takes the number exactly as given, so every append copies everything: 136 copies for 17 elements, and 1,000,000 × 999,999 / 2 = 500 billion for a million. Reserve once, before the loop. In Rust, `reserve` still doubles at least, so it's safe there, and only `reserve_exact` takes exactly what you say.
- **Emptying isn't giving back.** `clear()` in Java, Rust and C++ sets the length to 0 and keeps the block. One request with a million elements leaves 8 MB behind in a buffer that's used again and again. Python's `clear()` does free the block.
- **When a guess is too high**, places stay unused, and nothing else happens. When it's too low, the array simply grows as always.

Sources: [[1]](#r1)[[7]](#r7)[[8]](#r8)[[15]](#r15)[[18]](#r18)

<a id="us-08"></a>
## `US-08` Insert & Remove
<!-- Using It |  | What it costs at the end, at the front and in the middle -->
At index `i` of an array with `n` elements, `n − i` elements stand from there to the end. An insertion moves all of them by one place, and a removal moves `n − i − 1`. For Sofia that's 17 − 3 = 14 moves, and when she leaves it's 18 − 3 − 1 = 14 again.

| Operation on n elements | Elements that move | For n = 1,000,000 |
|---|---:|---:|
| append, with a free place | 0 | 0 |
| remove the last one | 0 | 0 |
| insert at the front | n | 1,000,000 |
| insert at a random place, on average | n / 2 | 500,000 |
| remove at the front | n − 1 | 999,999 |
| remove at `i` and fill the gap with the last one | 1 | 1 |

The last row has the name **swap-remove**. Rust has `swap_remove` for it. In Python it's two lines, `a[i] = a[-1]` and then `a.pop()`, and in JavaScript the first one is `a[i] = a[a.length - 1]`. It changes the order, so a sorted array isn't sorted any more.

- **Many removals belong in one pass.** Who removes elements one by one moves the rest again and again. Exercise 2 removes 50 of 100 numbers: one by one that's 2,450 moves, in a single pass it's 49.
- **A queue doesn't belong in a plain list.** Taking elements off the front with `pop(0)` moves all others each time. Python has `collections.deque` for it, Java `ArrayDeque`. Both work at either end without moving the rest.
- **A text editor keeps its free places at the cursor**, not at the end. This is called a **gap buffer**: typing moves nothing, and only a jump of the cursor carries letters over the gap.
- **Moving is fast, though.** It's one straight copy of neighboring bytes, which is what computers do best. [Memmove vs Linked List](#mc-18) measures it.

<a id="us-09"></a>
## `US-09` Changing While Looping
<!-- Using It |  | Why a loop that removes elements skips some of them -->
A loop over a list remembers only the index at which it is. When the loop removes an element, all later ones slide one place to the left, and the next step goes over the head of one of them. Here all negative balances should go:

```text
$ python3 loops.py
removed inside the loop:          [-3, 8, 4]
a new list with those that stay:  [8, 4]
from the last to the first:       [8, 4]
...
```

**By hand, the first line.** The list is −5, −3, 8, −1, 4. The loop is at index 0, finds −5 and removes it. Now −3 lies at index 0. But the loop goes on to index 1, finds 8, then −1 at index 2, and removes that too. Now the 4 slides to index 2, the list has only 3 elements left, and the loop ends. Nobody ever looked at −3, and there's no error message.

- **The simplest cure is a new list** with the elements that stay. That's one pass and one line. If others hold the same list, write the result into it: `balances[:] = ...`.
- **From the last to the first** works too, because only elements that were already seen slide. It's still one move of the rest for each removal.
- **Java warns.** Its loop uses an **[iterator](../../../low-level-design/behavioral-patterns/iterator/README.md)**, a small object that remembers the index and also counts changes. If somebody else removed an element, the next step ends with the error `ConcurrentModificationException`. But one case is silent: remove the last element but one, and the loop ends without an error and never looks at the last one. The iterator only asks whether its index equals the length, and now it does. `removeIf` does the job in one pass.
- **Appending inside the loop** is worse in Python: the loop also visits the new elements, and if each one appends another, it never ends.

Sources: [[7]](#r7)[[17]](#r17)

<a id="us-10"></a>
## `US-10` Choosing a Container
<!-- Using It |  | When an array is the right place, and when it isn't -->
Take a dynamic array unless you have a reason not to. The reasons are always about one operation that you need often and that an array is bad at:

```mermaid
flowchart TB
    A["What do you do most often?"] --> B["go through all,<br/>or use the index"]
    A --> C["add and remove<br/>at both ends"]
    A --> D["find by name<br/>or number"]
    A --> E["always take<br/>the smallest"]
    A --> F["insert next to an element<br/>that you already hold"]
    B --> B1["dynamic array"]
    C --> C1["deque"]
    D --> D1["hash map, or a sorted array<br/>if it rarely changes"]
    E --> E1["heap<br/>(which lies in an array)"]
    F --> F1["linked list"]
```

*Figure 8: One question decides. Without a clear answer it's the box on the left.*

| Operation, n elements | Dynamic array | Sorted array | Linked list | Hash map |
|---|---|---|---|---|
| read by index | O(1) | O(1) | O(n), it walks from element to element | not offered |
| find a value | O(n) | O(log n), with [Binary Search](../../algorithm-paradigms/binary-search/README.md) | O(n) | O(1) on average |
| append | O(1) amortized | O(n), all larger elements move up | O(1) | O(1) amortized, on average |
| insert at a place that you hold already | O(n) | not offered, the order decides | O(1) | not offered |
| memory besides the data | unused places | unused places | one or two addresses per element | unused places, and a few bytes per entry |

A **[linked list](../linked-lists/README.md)** stores each element somewhere, together with the address of the next one. It's a treasure hunt: Ana knows only where the next singer sits. Nobody has to move when a new one joins, but whoever looks for singer 12 has to ask 12 others first.

- **Small arrays win where the table says otherwise.** For up to 32 keys, going through an array was as fast as or faster than all other ways in the measurement of [Binary Search](../../algorithm-paradigms/binary-search/README.md). Big O only speaks about large n.
- **If nobody may notice a pause**, a dynamic array has one problem left: the single append that copies everything. [Append Latency](#gr-16) measures how long it takes, and what helps.

You can now use arrays well. But what does the 17th append look like from inside, why do some languages double and others not, and how fast is all that copying really?

# Level 3: Under the hood
The same choir with real addresses and nanoseconds. New words: a **line** is the piece in which memory travels to the processor. The **caches** L1 and L2 are small, fast memories on the chip that keep the lines used last. A **page** is the piece in which the operating system hands out memory, and a **page fault** is the short stop when a program touches a page for the first time.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| The Mac of the measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | measured |
| Its memory | lines of 128 bytes, pages of 16 KiB, L1 128 KB and L2 12 MB for the fast cores | read with `sysctl` |
| One line | 16 numbers of 8 bytes, on a server with lines of 64 bytes 8 | calc |
| Blue block | address `0x8000000078`, 128 bytes | set by `native.cpp` |
| Green block | address `0x80000000f8`, 256 bytes | set by `native.cpp` |
| A busy array | 10,000 events per second, a move of 6 ms | set |

Addresses are written in **hexadecimal**, the number system with 16 digits: after 9 come a to f, `0x` stands in front, and `0x60` is 6 × 16 = 96.

<a id="sm-11"></a>
## `SM-11` The 17th Append
<!-- Slow Motion | One move, step by step | New block, copy, free, and the note that nobody corrected -->
Quinn arrives, this time in a program. It's C++, because there you can see the addresses. A pointer called `note` was taken before the move, just like Ben's.

![Animation in seven steps. The full blue block, a new green block is allocated, 116 is written to place 16, the 16 old numbers are copied, the three fields are changed, the blue block is freed and goes to the chess club, and the note reads 912](./figures/append17.svg)

*Figure 9: The 17th append in slow motion. The orange note doesn't move at any step, and that's the whole problem. Times from `bench.py`, order of the steps from the source of LLVM's library.*

| Step | What happens | Time | On the second Monday |
|---:|---|---:|---|
| 1 | Length 16, capacity 16. `note` holds `0x80000000d8`, which is `0x8000000078` + 96, and there lies 112 | | Ana on chair 12, Ben with his note |
| 2 | The allocator hands out 256 bytes at `0x80000000f8` | about 9 ns | The office gives them the Green Room |
| 3 | 116 is written to place 16 of the new block | 1 cycle | Quinn's chair |
| 4 | 16 numbers = 128 bytes are copied | 3 ns | Sixteen people walk over |
| 5 | The three fields get the new address, length 17, capacity 32 | a few cycles | The board at the entrance |
| 6 | The old block is freed | about 12 ns | The Blue Room is empty |
| 7 | Another vector asks for 128 bytes and gets the old block. `note` now reads 912 | later | The chess club, and the sandwich |

The whole append took 30 ns, and a normal one takes 0.41 ns. For such a small block the allocator is the expensive part, and the copy costs almost nothing.

```text
$ python3 native.py move
...
  allocate 128 bytes at 0x8000000078
  free      64 bytes at 0x8000000038
note: singer on seat 12 is at 0x80000000d8, value 112
append 17
  allocate 256 bytes at 0x80000000f8
  free     128 bytes at 0x8000000078
array: seat 12 is at 0x8000000158, value 112
another vector asks for 16 seats
  allocate 128 bytes at 0x8000000078
note: 0x80000000d8 holds 912
```

**Why is step 3 before step 4?** Because of `v.push_back(v[0])`, where the new element comes from the old block. Step 4 moves the old elements out, and a text that has been moved can be empty afterwards. So the new one is built while `v[0]` is still whole. For plain numbers it would be enough to read it before step 6. If you write a dynamic array yourself, that's an easy bug to build in.

**Why 912, and no crash?** To the processor the address is as good as before: the memory still belongs to the program. Only the allocator knows that it changed hands. The program above has an allocator of its own that gives a freed block to the next one who asks for the same size. That makes the run repeatable, and real allocators often do the same.

A tool can watch the notes. **AddressSanitizer** is a switch of the compilers clang and GCC (`-fsanitize=address`). It surrounds each memory access with a check and keeps freed blocks out of use for a while. The same mistake with the normal allocator, and the lines of the report that matter:

```text
$ python3 native.py stale
ERROR: AddressSanitizer: heap-use-after-free on address 0x... at pc 0x... bp 0x... sp 0x...
READ of size 8 at 0x... thread T0
0x... is located 96 bytes inside of 128-byte region [0x...,0x...)
freed by thread T0 here:
previously allocated by thread T0 here:
```

Read the third line again: **96 bytes inside of a 128-byte region**. That's chair 12 in a room with 16 chairs. Such reports look frightening, and they tell you the index. Run your tests with this switch. Without it, the same program prints 0 instead of 112 and ends without any error. The 0 is there because the allocator of this Mac wipes small blocks when they're freed. One that doesn't wipe leaves the 112 in place, and then even a test that compares the number passes.

What happens to an old reference depends on the language:

| Language | After the append that moved the block |
|---|---|
| C++ | All references, pointers and iterators into it are invalid. Using one is undefined behavior |
| Rust | Doesn't compile (error E0502): `push` needs the vector for itself, while the reference still borrows it |
| Go | The old slice keeps the old block alive. From now on there are two copies that drift apart, see [Slices & Views](#mc-19) |
| Java, Python, JavaScript | You can't hold the address of a place, only of an object. The object doesn't move for the list, so the reference stays good |

- **Keep an index, not an address**, if the array may grow. It's the better note of Level 1, with the same limit: an insertion before it makes it wrong.
- **Or keep the elements where they are**: an array of blocks of a fixed size, which never move. C++ has `std::deque`, and exercise 3 builds one.

Sources: [[2]](#r2)[[15]](#r15)[[27]](#r27)

<a id="mb-12"></a>
## `MB-12` Vector & List in Memory
<!-- Memory & Bytes | What really lies there | The 24 bytes of a vector, and a Python list whose places hold only addresses -->
The choir is two things in memory: a small head, and the block. In C++ the head is 24 bytes. Here are all of them, as they lie there:

```text
$ python3 native.py bytes
sizeof(vector) = 24, length 17, capacity 32
vector    f8 00 00 00 80 00 00 00 | 80 01 00 00 80 00 00 00 | f8 01 00 00 80 00 00 00
seat 12   70 00 00 00 00 00 00 00
seat 16   74 00 00 00 00 00 00 00
```

The bytes of a number stand in reverse order, the smallest first (**little-endian**), so `f8 00 00 00 80 00 00 00` is `0x80000000f8`. The three fields are three addresses: where the block **begins**, where the used part **ends**, and where the block **ends**.

- Length = (`0x8000000180` − `0x80000000f8`) / 8 = 136 / 8 = 17.
- Capacity = (`0x80000001f8` − `0x80000000f8`) / 8 = 256 / 8 = 32.

GCC's library stores the same three addresses. Rust and Go store one address and two numbers instead, which is the same information in the same 24 bytes.

A Python list has such a head too, and its block looks the same from afar. But what lies in it isn't the numbers:

```text
$ python3 pylist.py
offset 16  length     11 00 00 00 00 00 00 00  = 17
offset 24  pointer    (another address in each run)
offset 32  capacity   18 00 00 00 00 00 00 00  = 24
in the seats: the address of 100, then +32 +64 +96 +128 ...
seat 12 leads to an object of 28 bytes, the last four: 70 00 00 00 = 112
list of 1,000,000 numbers:    40.4 MB
array of 1,000,000 numbers:    8.2 MB
```

![Above, a C++ vector whose 32 places hold the numbers themselves. Below, a Python list whose 24 places hold addresses, and each address leads to an object of 32 bytes that contains the number](./figures/boxed.svg)

*Figure 10: In the vector the singers sit on the chairs. In the list each chair holds a slip that says where the singer really is.*

That's why one Python list can hold a number, a text and another list next to each other: the slips all have the same width. A value stored behind an address like this is called **boxed**. It has a price in memory and one in time:

- **Memory.** A million numbers need 8 MB. As a Python list they need about 40 MB: a slip of 8 bytes and an object of 32 for each. `ArrayList<Integer>` in Java boxes as well, usually with 4 bytes for the slip and 16 for the object: 20 MB (**calc**).
- **Time.** Each access is two steps, and the second can lead anywhere. In C++, so that only the layout differs:

```text
$ python3 bench.py sums
sum of 1,000,000 values of 8 bytes, ns per value
  values side by side                0.14
  pointers, objects in order         0.63
  pointers, objects scattered        2.40
...
```

Side by side, 16 of them arrive with each line, and the processor adds several at once. With addresses it has to follow each one. If the objects lie scattered, nearly every step needs another line, and it's 0.14 against 2.40 ns per number.

- **For many numbers in Python**, take NumPy or the module `array`. They store the values themselves, and the last line of the output shows what that saves.
- **In Java**, `int[]` holds the values, `ArrayList<Integer>` holds addresses.
- **One array per column** instead of one array of records goes a step further: who adds up prices then reads only prices. [Apache Arrow](../../../data-engineering/serialization-formats/apache-arrow/README.md) fixes such a layout byte by byte.

Sources: [[1]](#r1)[[2]](#r2)[[4]](#r4)[[5]](#r5)[[8]](#r8)

<a id="gr-13"></a>
## `GR-13` Growth Factor
<!-- Growth | How much larger the next room is | Copies against empty places, for any factor -->
The factor decides two things at once: how often elements are copied, and how many places stay empty. Tom's plan is one end of the scale. Here are four rules, with the copies per element after n appends:

```text
$ python3 growth.py table
 elements      one more      ten more     times 1.5       times 2   (copies per element)
        8          3.50          0.00          2.00          0.88
       17          8.00          0.59          2.24          1.82
      100         49.50          4.50          2.84          1.27
    1,000        499.50         49.50          2.14          1.02
   10,000      4,999.50        499.50          2.43          1.64
```

![Copies per element against the number of elements, both axes in powers of ten. One more place and ten more places rise without end. The factors 1.5 and 2 stay between 1 and 3](./figures/copies.svg)

*Figure 11: Adding a fixed number of places only delays the trouble. Every factor above 1 ends it. Computed by `growth.py`.*

**By hand, 17 elements.** One more each time: 1 + 2 + ... + 16 = 136 copies, 136 / 17 = 8.00 per element. Doubling: 1 + 2 + 4 + 8 + 16 = 31 copies, 31 / 17 = 1.82. "Ten more" looks best for small arrays, because it begins with ten places. At 10,000 elements it's 300 times worse than doubling.

**Why a factor helps**: with the factor f, a block of c places that has just been left cost c copies. The move before it cost c / f, the one before that c / f², and so on. The sum of that row is at most c × f / (f − 1). For f = 2 that's 2c, for f = 1.5 it's 3c. It never depends on how many moves there were.

The same formula shows the other side. The table has the worst moment (right after a move) and the average over all sizes. That average counts each doubling of the size alike: 1,000 to 2,000 weighs as much as 1 to 2 million. (If each single length counts alike, factor 2 gives 25 % unused and 1.39 copies, factor 1.5 gives 17 % and 2.43.)

```text
$ python3 growth.py factors
factor | copies per element: worst, average | unused: worst, average | old blocks big enough at
1.125  |                     9.00     8.49 |           11%       6% | growth 3
1.25   |                     5.00     4.48 |           20%      10% | growth 3
1.5    |                     3.00     2.47 |           33%      18% | growth 5
1.6    |                     2.67     2.13 |           38%      20% | growth 8
1.7    |                     2.43     1.88 |           41%      22% | never
2.0    |                     2.00     1.44 |           50%      28% | never
```

![A curve that falls from the upper left to the lower right. Factor 1.125: 8.49 copies per element and 6 percent unused. Factor 1.5: 2.47 copies and 18 percent. Factor 2: 1.44 copies and 28 percent](./figures/tradeoff.svg)

*Figure 12: A small factor copies more, a large one leaves more places empty. There's no best factor, only a choice. Averages with equal weight for each doubling of the size, computed by `growth.py`.*

- **During the move both blocks exist.** An array with c elements that doubles needs memory for 3c at that moment. One that fits into memory can still fail to grow.
- **Growing and shrinking need different borders.** If the block were halved as soon as it's half empty, one append and one removal at the border would move everything each time. So shrink late. CPython waits until less than half is in use, then leaves a little room, and version 3.15 doesn't shrink small lists at all.

<a id="gr-14"></a>
## `GR-14` Growth Rules by Language
<!-- Growth |  | What seven libraries really do, from their source code and counted here -->
Each language made its own choice, and it's one line in each library:

| Library | New capacity, when all c places are taken | First block |
|---|---|---:|
| C++, GCC 16.1 and LLVM 22 | 2c | 1 |
| C++, Microsoft (Visual Studio 2022, 17.14) | c + c / 2, but at least one more | 1 |
| Rust 1.101 | 2c, at least 4 (8 for single bytes, 1 for elements above 1 KiB) | 4 |
| Go 1.27 | 2c below 256, then c + (c + 768) / 4. Both rounded up to the next size that the allocator offers | 1 |
| Java 26, `ArrayList` | c + c / 2 | 10 |
| JavaScript, V8 14.6 in Node 26 | n + n / 2 + 16, with n = c + 1 | 17 |
| Python 3.15 | n + n / 8 + 6, with n = c + 1, rounded down to a multiple of 4 | 4 |

All divisions drop the remainder. For elements of 8 bytes that gives:

```text
$ python3 growth.py
                                      17 elements  copied |  1,000,000: blocks  copied each  unused
C++, libstdc++ and libc++           1 2 4 8 16 32      31 |                 21         1.05      5%
Rust Vec                                4 8 16 32      28 |                 19         1.05      5%
Go slice                            1 2 4 8 16 32      31 |                 38         4.15      5%
C++, Microsoft                  1 2 3 4 6 9 13 19      38 |                 35         2.10      5%
Java ArrayList                           10 15 22      25 |                 30         2.43     18%
JavaScript, V8                                 17       0 |                 26         2.61     23%
CPython list                            4 8 16 24      28 |                 86         8.45      5%
```

**Java by hand**: the first append gets 10 places. The 11th finds them full: 10 + 5 = 15 places, 10 copied. The 16th: 15 + 7 = 22 places, 15 copied. The 17th has room. That's 10 + 15 = 25 copies.

Four of the seven run on this computer, so the rules from the source code can be held against the real thing:

```text
$ python3 growth.py count
CPython list               Python 3.15.3       1,000,000 appends: all 86 capacities as the rule says, 4 8 16 24 32 40 52 ...
Java ArrayList             Java 26             1,000,000 appends: all 30 capacities as the rule says, 10 15 22 33 49 73 109 ...
C++, libstdc++ and libc++  libc++ of clang 21  1,000,000 appends: all 21 capacities as the rule says, 1 2 4 8 16 32 64 ...
JavaScript, V8             Node 26                   200 appends: all  5 capacities as the rule says, 17 43 82 140 227 ...
```

- **The copies are an upper limit for Python and Rust.** Both ask with `realloc`, which can sometimes make a block longer where it is, and then nothing is copied. Python's factor of about 1.125 relies on that. A comment in its source says that the row of appends should stay linear even when `realloc` performs poorly.
- **1.05 copies is luck.** A million lies just below 2²⁰ = 1,048,576, so for the rules that double, the last block was nearly full. After one more move, at 1,048,577 elements, it's 2.00.
- **Never build on an exact capacity.** Go rounds to the sizes of its allocator, so there it depends on the width of the elements. Since Go 1.26 the compiler can also put a small first block somewhere else, on the stack. The language definitions don't promise any factor.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[8]](#r8)[[9]](#r9)[[29]](#r29)

<a id="gr-15"></a>
## `GR-15` Realloc & Old Blocks
<!-- Growth |  | How to grow without copying, and whether 1.5 really fits into the old rooms -->
Could the choir move into the rooms that it left behind? With doubling never, and that's a famous argument for a smaller factor. Facebook's library Folly explains its 1.5 with it.

```text
factor 2     1   2   4   8 | next 16      left behind: 1 + 2 + 4 = 7                    never fits
factor 1.5   1   1.5   2.25   3.38   5.06 | next 7.59
                                          left behind: 1 + 1.5 + 2.25 + 3.38 = 8.13     fits
```

The last room can't be counted, because everybody is still in it during the move. With that, the limit is the golden ratio, 1.618. The table in [Growth Factor](#gr-13) has it in its last column: 1.6 fits at the eighth growth, 1.7 never.

But the argument needs an allocator that joins free neighbors, as glibc on Linux does for small and middle blocks, and nobody else may have taken them. With fixed sizes, as Go has them up to 32 KiB, a freed place for 64 bytes goes to the next one who needs 64 bytes. And large blocks, in glibc from 128 KiB on (a limit that adapts itself up to 32 MiB), go straight back to the operating system, with any factor.

For large blocks there's something better: leave the bytes where they are and give them a longer row of addresses. A program's addresses are only entries in a [page table](../../../operating-systems-virtualization/memory-management/page-tables-the-tlb/README.md). On Linux, `mremap` changes these entries, and `realloc` calls it for large blocks. It's as if the school hung the sign "Green Room" on the old door and opened the wall behind the last chair.

On this Mac, `realloc` took 0.23 ms to turn 64 MB into 128 MB, and copying the 64 MB takes 1.48 ms. The bytes can't have been copied in that time.

- **Who can use it**: Python and Rust grow through `realloc`. A `std::vector` can't. Its allocator only knows "give" and "take back", and an element in C++ may hold a pointer to itself, so its own code has to move it.

Sources: [[4]](#r4)[[8]](#r8)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="gr-16"></a>
## `GR-16` Append Latency
<!-- Growth |  | How long the one slow append takes, and who has to wait for it -->
"O(1) amortized" speaks about the whole row. The visitor who arrives at the moment of the move waits for all of it. This is one `push_back` on a full `std::vector`, for each size at which it doubles:

```text
$ python3 bench.py grow
append with room                     0.41 ns
malloc(256)                          9.04 ns
free                                12.33 ns

append number      copied  only the copy    used memory     new memory  page faults
           17       128 B           3 ns          30 ns              -            -
           33       256 B           6 ns          45 ns              -            -
           65       512 B           9 ns          70 ns              -            -
          129      1024 B          16 ns         107 ns              -            -
          257      2048 B          33 ns         167 ns              -            -
          513      4096 B          67 ns         259 ns              -            -
         1025      8192 B         125 ns         476 ns              -            -
         2049     16384 B         230 ns         629 ns              -            -
         4097     32768 B         494 ns        1271 ns              -            -
         8193     65536 B        1196 ns        3214 ns              -            -
        16385    131072 B        1911 ns        3090 ns              -            -
        32769    262144 B        4764 ns        5892 ns              -            -
        65537    524288 B       10194 ns       11875 ns              -            -
       131073   1048576 B       20486 ns       25097 ns              -            -
       262145   2097152 B       47083 ns       53333 ns      234417 ns          130
       524289   4194304 B      104125 ns      131542 ns      414709 ns          258
      1048577   8388608 B      230500 ns      267333 ns      766708 ns          514
      2097153  16777216 B      430250 ns      509083 ns     1503250 ns         1026
      4194305  33554432 B      734209 ns      796167 ns     3026542 ns         2050
      8388609  67108864 B     1480333 ns     1485083 ns     5941666 ns         4098

last row: realloc instead 0.23 ms, copy 1.48 ms, new memory 5.94 ms
one page fault 1.09 us, slowest append = 15 million normal ones
```

![The time of a growing append against its number, both axes in powers of ten. A flat line at 0.41 ns for appends with room. The dots rise from about 30 ns at the 17th append to several milliseconds at the eight-millionth](./figures/spikes.svg)

*Figure 13: Each dot is one append that finds the block full. The flat line is an append with room, in memory that's already in use. Both axes in powers of ten. Measured by `bench.py grow`.*

- **Only the copy**: the time of a plain `memcpy` of the same bytes into memory that's already in use.
- **Used memory**: the append, when the new block is memory that the program had before.
- **New memory**: the append, when the new block comes fresh from the operating system. This is the usual case for an array that's larger than ever before.

In the last row the copy alone takes 1.48 ms, and the append into new memory 5.94 ms. The rest are page faults: 64 MB are 4,096 pages of 16 KiB, and each costs about 1.09 µs. So the slowest append of all takes as long as 15 million normal ones.

**The small spikes.** After a move into new memory, the second half of the block is untouched. So one append in 2,048 (16 KiB / 8 bytes) meets a page fault too. That's 1.09 µs for one of them, or about half a nanosecond for each on average, as much as the append itself.

**Who notices?** Let a server collect 10,000 events per second in one array behind a lock, and let one move take 6 ms. In that time 60 more events arrive and wait. That's 61 slow ones among the 600,000 of this minute, 0.01 %. No average shows it, and no p99.9 either (the time that 99.9 % stay below). Only the maximum does.

What helps, by how much it saves:

| Cure | What's left of the pause | What it costs |
|---|---|---|
| Reserve at the start | nothing, as long as the guess holds | memory from the first second, and a guess. New pages still cost their faults, one at a time |
| Blocks of a fixed size and an array of their addresses | with 4,096 numbers per block, 8 million elements move only 2,048 addresses | two steps for each access |
| `realloc` instead of a copy | here 0.23 ms | only for elements that can be moved as plain bytes |
| Move a few elements with each append | no long pause at all | two blocks at the same time, and each access must know in which one to look |

Hash tables have the same problem, and worse, because every key needs a new place: [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md).

<a id="mc-17"></a>
## `MC-17` Address, Read & Bounds Check
<!-- Machine Code | One address, one comparison | How an index becomes an instruction, what the read costs, and what the check -->
The multiplication of Ruth is so common that processors do it inside the instruction that reads memory:

```text
long get(long *a, long i) { return a[i]; }            clang -O2, only the lines that calculate and read
  arm64     ldr  x0, [x0, x1, lsl #3]                 start + i × 8, and read: one instruction
  x86-64    movq (%rdi,%rsi,8), %rax                  the same

struct item { long id, price, count; };  a[i].price   24 bytes wide, no power of two
  arm64     mov w8, #24;  madd x8, x1, x8, x0;  ldr x0, [x8, #8]
  x86-64    leaq (%rsi,%rsi,2), %rax;  movq 8(%rdi,%rax,8), %rax
```

An address wasn't always an abstract number. In the core memories of the 1960s and 1970s you could put your finger on it:

![Hundreds of tiny rings in straight rows and columns, with wires threaded through each of them](./figures/cores.jpg)

*Figure 14: Core memory of an HP 9101A extended memory unit from the 1970s, much enlarged. Each ring holds one bit. One wire for the row and one for the column meet in it, and a ring is chosen by a current in both. Look at the straight rows: two numbers are enough to find any ring. Photo: Mister rf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:HP_9101A_extended_memory_unit.-_magnetic_core_memory_module_-_macro_detail.jpg). Scaled down.*

**The same instruction, different times.** O(1) promises the same calculation. It says nothing about how far away the element is. Here each read says where the next one goes, so the processor has to wait for it:

```text
$ python3 reads.py
    elements       size     in order       random   (ns per read)
        1000   0.008 MB          1.6          1.6
      100000     0.8 MB          1.6          6.6
     1000000       8 MB          1.7         14.5
    30000000     240 MB          1.7        123.9
matrix of 4,096 x 4,096: by rows, by columns   0.14         4.45   (ns per number)
```

A small array lies in L1, and the order doesn't matter. In 240 MB it does: in order, one line brings 16 elements, and the processor sees the pattern and fetches the next lines before they're needed. At random, nearly every read needs a line that's in no cache: 123.9 ns instead of 1.7. If the reads don't depend on each other, the processor overlaps them, and the gap is smaller.

**A table is a row of rows.** C stores a matrix one row after the other, so `m[r][c]` with 4,096 columns lies at start + 8 × (4,096 × r + c). One column further is 8 bytes, one row further is 32 KiB. The last line of the output adds up the same 16.8 million numbers in both orders. Row by row uses all 16 numbers of a line, column by column takes one and goes on to the next line: 4.45 against 0.14 ns per number. Fortran, MATLAB and Julia store column by column, so there the other loop is the good one.

**The border.** The formula knows none, so a safe language compares first. It's a single comparison for both ends. The index is read as a number without a sign, and then −1 is a huge one:

```text
cmp   x1, x2                  the index against the length
b.hs  error                   as large or larger: out
ldr   x0, [x0, x1, lsl #3]
```

What does that cost? `bench.py` adds up 1,000 numbers that lie in L1, in three ways:

```text
$ python3 bench.py sums
...
sum of 1,000 values, ns per value
  no check, two values at once       0.09
  no check, one value at a time      0.42
  a check before each value          0.42
```

The comparison itself is free here: the processor guesses its result, always right in a correct program, and does it beside the addition. But a loop that could stop at any element is hard to turn into one that adds several at once, and that's the real price. Compilers win it back when they can prove once, before the loop, that all indices are inside.

So "bounds checks are too slow" is rarely an argument. Google turned them on for the C++ library in its servers and reported an average cost of 0.3 %.

Sources: [[14]](#r14)[[30]](#r30)

<a id="mc-18"></a>
## `MC-18` Memmove vs Linked List
<!-- Machine Code |  | Whether Sofia is faster in a linked list, and from which size on -->
Sofia makes 14 people move. In a linked list nobody would, so for "many insertions in the middle" textbooks recommend the list. Measured: one insertion in the middle, together with a removal that keeps the size.

```text
$ python3 bench.py middle
elements   array  list, walk  list, scattered, walk  list, place known   (ns)
      16      12          18                     18                 15
      64       9          29                     28                 15
     128      15          56                     56                 15
     256      22         131                    130                 15
     512      38         295                    288                 15
    1024      77         616                    610                 15
    4096     308        2617                   3488                 12
   16384    1242       14575                  53183                 21
   65536    6592       55888                 238175                 25
```

![Time of one insertion in the middle against the size, both axes in powers of ten. The two lists that walk lie above the array everywhere. The list with a known place is nearly flat at 12 to 25 ns, and the array crosses it between 64 and 256 elements](./figures/insert.svg)

*Figure 15: Finding the place is what costs time in a list. Only somebody who already holds the place gets the flat line. Measured by `bench.py middle`.*

- **If the list has to walk to the place, the array wins at every size here.** Both are O(n), and the elements have 8 bytes. But the array moves its bytes in one stream (`memmove` in C), and the list can only ask one element for the address of the next. At 65,536 scattered elements the array takes 6,592 ns, and the list 238,175.
- **By hand, 1,024 elements**: the array moves 512 × 8 = 4,096 bytes in 77 ns. The list makes 512 steps of 3 cycles each, the time of a read from L1: 512 × 3 × 0.41 ns = 630 ns. It measured 616.
- **Large elements move the border.** One step in the scattered list of 65,536 took about 7 ns. In that time `memmove` carried about 290 bytes. With elements above that size, walking gets cheaper than moving (**calc**).
- **If you already hold the place, it turns.** The list needs about 15 ns at nearly every size, and that's mostly the allocator: with a slower setting of it (`MallocNanoZone=0` on macOS) the same program took 24. The array is clearly faster up to 64 elements and clearly slower from 256 on. At 128 it's a tie.

So the list has its cases: a cache that throws out the entry used longest ago finds the element through a hash map and then moves it, without a walk.

**`memmove` or `memcpy`?** Source and target overlap when a row moves by one place. `memmove` is made for that and copies in the right direction, like the singer on chair 16 who goes first. `memcpy` promises nothing for overlapping bytes. [Break It](#by-23) shows the wrong direction.

<a id="mc-19"></a>
## `MC-19` Slices & Views
<!-- Machine Code |  | Two names for the same places, and when they suddenly part -->
A **slice** or **view** is a second head for the same block: its own start and its own length, but no copy of the elements. Python's `list[2:5]` copies. `memoryview`, NumPy arrays and Go's slices share. The first rule is that a change through one is seen through the other. The second one is about growing, and there Go has a trap:

```text
base := make([]int64, 3, 4)          length 3, capacity 4
a := append(base, 100)               there's room: 100 goes to place 3 of the shared block
b := append(base, 200)               base still has length 3: 200 goes to place 3 as well
a[3]                                 200
```

![One block with four places. The heads base, a and b all point to it. The appends of a and b both wrote to place 3, and only 200 is left](./figures/slices.svg)

*Figure 16: Two singers were sent to the same free chair, because `base` never heard that it was taken.*

The language definition says it plainly: if the capacity is large enough, `append` uses the same block again. With `make([]int64, 3, 3)` both appends would copy, and `a[3]` would be 100. So the program is right or wrong depending on one free place. (The program follows from the definition of Go 1.27. It didn't run here.)

- **The cure in Go** is a slice whose capacity ends at its length: `append(base[:3:3], 100)` has to copy.
- **A small view keeps the large block alive.** Ten bytes out of a file of 100 MB hold all of it, until they're copied out.
- **Python refuses the dangerous case.** A `bytearray` doesn't change its size while a view of it exists:

```text
$ python3 loops.py
...
written through the view:         Choir
append while the view lives:      Existing exports of data: object cannot be re-sized
append after view.release():      Choir!
```

Sources: [[16]](#r16)

<a id="rc-20"></a>
## `RC-20` Cloudbleed
<!-- Real Cases | The border that wasn't there | Cloudflare 2017: a pointer that stepped over the end of a buffer -->
**What people saw.** On February 18, 2017, Tavis Ormandy of Google reported web pages with foreign text in them, delivered by Cloudflare. The company's servers stand between visitors and millions of websites, and change pages on the way, for example to hide email addresses from robots. The foreign text was memory of these servers: cookies, tokens for logging in, pieces of other people's requests. Search engines had stored some of it.

**What happened inside.** The page lay in an array of bytes, called a buffer. A program generated by the tool Ragel walked through it with the pointer `p`, and `pe` stood for the end. The generated code asked:

```c
if ( ++p == pe )
    goto _test_eof;
```

If a page ended in the middle of a tag, such as `<script type=`, an error branch forgot to step back by one. Then `p` was already at `pe`, and `++p` made it `pe` + 1. The question "equal?" was answered with no, and the program kept reading, into memory that belonged to others.

![A buffer that ends with script type=. The pointer p stands on the end mark, steps to the place behind it, and the comparison p equals pe is never true again](./figures/cloudbleed.svg)

*Figure 17: Asking for "equal" only catches somebody who stands exactly on the line. Drawn after the code in Cloudflare's report.*

**The cause.** The missing step back (`fhold` in Ragel's language) was a mistake in Cloudflare's own rules, and the report says so: it wasn't Ragel's fault. It had been there for years without harm, because of the way the buffers were used. A second, new parser changed that way a little. The report adds that a check with `>=` instead of `==` would have caught the jump.

| Time (UTC) | February 18, 2017 |
|---|---|
| 00:11 | Ormandy asks on Twitter for a contact at Cloudflare |
| 00:32 | Cloudflare gets the details |
| 01:19 | The hiding of email addresses is switched off worldwide, 47 minutes later. The report calls it the primary cause. Since February 13 it had used the new parser |
| 04:24 | The second feature is switched off, the rewriting of links to HTTPS |
| 07:22 | A switch for the third one is delivered worldwide |

The corrected parser followed on February 20, and one day later all three features were on again.

**How much.** In the worst days, February 13 to 18, about 1 in 3,300,000 requests may have leaked. In March the company counted again: the fault had been triggered 1,242,071 times since September 22, 2016. With the search engines it found 770 addresses with leaked memory, on 161 domains, and had them deleted there.

About half of the 1.24 million, 605,037, came before February 13.

**What would have prevented it.** `>=` would have stopped this jump. But it only helps if every way through the program passes that line before it reads. A check at the access itself, like `place` in [step 2](#by-22), can't be left out by mistake.

In the language of the scene: somebody was told to stop at the last chair, started one chair behind it, and walked on through the rooms of the others.

Sources: [[19]](#r19)[[20]](#r20)

<a id="rc-21"></a>
## `RC-21` Stagefright
<!-- Real Cases |  | Android 2015: a growing array whose new size was too large for its own type -->
**What people saw.** In 2015 Joshua Drake found a group of faults in the library with which Android opens videos, `libstagefright`. Google rated the worst ones critical: a prepared video could run foreign code on a phone. It could come by email, on a web page, or in a multimedia message.

**What happened inside.** One of the faults is a dynamic array by hand. A video can contain subtitles in several pieces. For each new piece the program made a larger block, copied the old text and read the new piece in behind it (Android 5.1, shortened):

```cpp
uint8_t *buffer = new (std::nothrow) uint8_t[size + chunk_size];
if (size > 0) memcpy(buffer, data, size);
mDataSource->readAt(*offset, buffer + size, chunk_size);
```

`chunk_size` comes out of the file, so an attacker chooses it. On phones with 32 bits, a size has room for at most 4,294,967,295 = `0xffffffff`. With `size` = 1 and `chunk_size` = `0xffffffff` the sum is `0x100000000`. That's one hex digit more than 32 bits can hold. The leading 1 falls away, and what's left is 0. The program asks for a block of 0 bytes, and then reads into it whatever the file has.

**The repair that wasn't one.** Drake had sent patches along, and Google took them. The one for this place asked first:

```cpp
if (SIZE_MAX - chunk_size <= size) return ERROR_MALFORMED;
```

That looks right. But `chunk_size` has 64 bits, because a video may be that large. For `chunk_size` = `0x1ffffffff` the subtraction goes below zero, and in numbers without a sign that's a huge one. The question is answered with "no problem". Jordan Gruskovnjak of Exodus Intelligence built such a video, and it crashed a Nexus 5 with the repaired system. His company told Google on August 7, 2015, and published it on August 13. The second patch, written on August 7, asks `chunk_size > SIZE_MAX` first. It came with the update of September.

Both checks, played with the same widths:

```text
$ python3 native.py cut
size 1 + chunk 0x64        -> block of 101 bytes, first patch: passed  strict check: passed
size 1 + chunk 0xffffffff  -> block of   0 bytes, first patch: refused strict check: refused
size 1 + chunk 0x1ffffffff -> block of   0 bytes, first patch: passed  strict check: refused
```

![Three sums, written with hex digits in a box with room for eight. 1 plus 100 fits. For 1 plus ffffffff and 1 plus 1ffffffff a ninth digit stands outside the box, and the eight digits inside are all 0](./figures/cut.svg)

*Figure 18: The size of the new block is itself a number with a limit. What sticks out is cut off without a word.*

**The rule.** Whoever grows an array by hand calculates a size, and that sum can overflow. Check **before** you add, in the type of the larger number, and test with values above the limit. Better still, let a library do it: growing `std::vector`, `Vec` or `ArrayList` beyond their limit ends in an error, not in a block that's too small.

Libraries aren't immune, either. Rust's `VecDeque`, a dynamic array that's open at both ends, mixed up two capacities in `reserve` that differ by one. In a rare case it took itself for grown when it wasn't, and the next `push` wrote behind the block. That was in the releases from 1.3 until it was repaired in 1.22, about two years later. A user with a crash in ordinary code found it.

In the language of the scene: the office reads only the last two digits of the number of guests, gives a hundred people a room for zero, and they all sit down anyway.

Sources: [[21]](#r21)[[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)

# Build your own
A dynamic array out of raw bytes, in Python, without using a list for the elements. It's slow, and it shows everything. Put all files into one folder and name them `step1.py`, `step2.py` and so on, because each one uses those before it. Python 3.9 or newer is enough.

<a id="by-22"></a>
## `BY-22` A Dynamic Array in Three Steps
<!-- Build Your Own | From bytes to a list | Index, append, insert and remove, each on its own -->
**Step 1: a building and one multiplication.** `memory` is the whole memory of our small computer, and an address is a place in it. A `bytearray` is a row of single bytes, each a number from 0 to 255. `struct` turns a number into 8 bytes and back.

```python
import struct

SIZE = 8                                     # bytes per element, the width of a chair
memory = bytearray(4096)                     # the whole building: addresses 0 to 4095

def store(address, value):
    struct.pack_into("<q", memory, address, value)

def load(address):
    return struct.unpack_from("<q", memory, address)[0]

if __name__ == "__main__":
    door = 256
    for seat in range(16):
        store(door + SIZE * seat, 100 + seat)
    print("seat 12 lies at", door, "+ 8 x 12 =", door + SIZE * 12)
    print("its bytes:", memory[352:360].hex(" "), "=", load(352))
    print("seat 16 would be", load(door + SIZE * 16), "and nobody complains")
```

```text
$ python3 step1.py
seat 12 lies at 256 + 8 x 12 = 352
its bytes: 70 00 00 00 00 00 00 00 = 112
seat 16 would be 0 and nobody complains
```

The eight bytes are the same as in the C++ program: `70` is 7 × 16 = 112, Ana. And the last line is the danger from [Cloudbleed](#rc-20): the formula goes past the end without a word.

**Step 2: an office, a border and growth.** `allocate` and `release` are the allocator, and a freed block goes to the next one who asks for the same size. `place` is the bounds check: it refuses every index outside the array. `grow` is the move.

```python
from step1 import SIZE, load, memory, store

free_blocks = {}                             # size in places: addresses of blocks that were given back
next_free = 256

def allocate(places):
    global next_free
    if free_blocks.get(places):
        return free_blocks[places].pop()
    if next_free + SIZE * places > len(memory):
        raise MemoryError("the building is full")
    address, next_free = next_free, next_free + SIZE * places
    return address

def release(address, places):
    free_blocks.setdefault(places, []).append(address)

class Array:
    def __init__(self):
        self.block, self.length, self.capacity = 0, 0, 0
        self.copied = 0                      # only for our curiosity

    def place(self, seat):
        if not 0 <= seat < self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        return self.block + SIZE * seat

    def get(self, seat):
        return load(self.place(seat))

    def set(self, seat, value):
        store(self.place(seat), value)

    def grow(self, capacity):
        new = allocate(capacity)
        for seat in range(self.length):
            store(new + SIZE * seat, load(self.block + SIZE * seat))
        self.copied += self.length
        if self.capacity:
            release(self.block, self.capacity)
        self.block, self.capacity = new, capacity

    def append(self, value):
        if self.length == self.capacity:
            self.grow(max(1, 2 * self.capacity))
        store(self.block + SIZE * self.length, value)
        self.length += 1

if __name__ == "__main__":
    choir = Array()
    for number in range(17):
        before = choir.capacity
        choir.append(100 + number)
        if choir.capacity != before:
            print(f"append {number + 1:2}: {choir.capacity:2} places at address {choir.block}, {choir.copied:2} copied so far")
    print("seat 12:", choir.get(12))
    try:
        choir.get(17)
    except IndexError as error:
        print("refused:", error)
```

```text
$ python3 step2.py
append  1:  1 places at address 256,  0 copied so far
append  2:  2 places at address 264,  1 copied so far
append  3:  4 places at address 280,  3 copied so far
append  5:  8 places at address 312,  7 copied so far
append  9: 16 places at address 376, 15 copied so far
append 17: 32 places at address 504, 31 copied so far
seat 12: 112
refused: seat 17 of 17
```

31 copies for 17 elements, as in the table of Level 1. Look at the order in `append`: first the value is written, then the length goes up. If the value doesn't fit into 8 bytes, `store` complains, and all elements are as they were before. The building is small on purpose: 4,096 bytes are full at the 129th append, and then `allocate` ends with a `MemoryError`.

**Step 3: the middle.** `insert` makes room at the end first, and then carries the elements over, beginning with the last.

```python
import step2
from step1 import SIZE, load, store

class Array(step2.Array):
    def insert(self, seat, value):
        if not 0 <= seat <= self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        self.append(value)                   # makes room, with a new block if necessary
        for right in range(self.length - 1, seat, -1):
            self.set(right, self.get(right - 1))
        self.set(seat, value)

    def remove(self, seat):
        value = self.get(seat)
        for left in range(seat, self.length - 1):
            self.set(left, self.get(left + 1))
        self.length -= 1
        return value

    def swap_remove(self, seat):
        value = self.get(seat)
        self.set(seat, self.get(self.length - 1))
        self.length -= 1
        return value

    def values(self):
        return [self.get(seat) for seat in range(self.length)]

if __name__ == "__main__":
    choir = Array()
    for number in range(6):
        choir.append(100 + number)
    choir.insert(3, 7)
    print("insert(3, 7)   ", choir.values())
    print("remove(3)      ", choir.remove(3), choir.values())
    print("swap_remove(1) ", choir.swap_remove(1), choir.values())
```

```text
$ python3 step3.py
insert(3, 7)    [100, 101, 102, 7, 103, 104, 105]
remove(3)       7 [100, 101, 102, 103, 104, 105]
swap_remove(1)  101 [100, 105, 102, 103, 104]
```

<a id="by-23"></a>
## `BY-23` Break It & Test It
<!-- Build Your Own |  | Ben's note in your own array, and a test over all short rows -->
**Break it 1: the note.** Keep an address over a move:

```python
from step1 import SIZE, load, store
from step3 import Array

choir = Array()
for number in range(16):
    choir.append(100 + number)
note = choir.block + SIZE * 12               # an address, taken before the move
print("the note leads to", note, "and there is", load(note))

choir.append(116)                            # the 17th: everybody moves
chess = Array()
for number in range(16):
    chess.append(900 + number)
print("the choir sits at", choir.block, "- the note still leads to", note)
print("there is now", load(note))
store(note, 0)                               # Ben hands over the sandwich
print("chess, seat 12:", chess.get(12), "  choir, seat 12:", choir.get(12))
```

```text
$ python3 note.py
the note leads to 472 and there is 112
the choir sits at 504 - the note still leads to 472
there is now 912
chess, seat 12: 0   choir, seat 12: 112
```

Read the last line twice. Ben's program changed the value of a chess player, and the choir knows nothing about it. In a large program these two have nothing to do with each other, and the person who looks for the bug begins in the chess club.

**Break it 2: the wrong direction.** Start the shifting in `insert` from the left ([wrong_way.py](./build/wrong_way.py) also prints both rows):

```python
class FromTheLeft(Array):
    def insert(self, seat, value):
        self.append(value)
        for right in range(seat + 1, self.length):       # from the left: wrong
            self.set(right, self.get(right - 1))
        self.set(seat, value)
```

```text
$ python3 wrong_way.py
Array        [100, 101, 102, 7, 103, 104, 105]
FromTheLeft  [100, 101, 102, 7, 103, 103, 103]
```

103 lands on the chair of 104 before 104 has left. Then this 103 is copied on, to the end of the row.

**Test it.** Python's own list knows the right answers. So play the same operations on both and compare. Nearly all mistakes in such code sit at the borders: the empty array, the first place, the last one, the one behind it, the moment of growing. All of them appear in short rows of operations, and there are few enough of those to try **every one**: eight operations, in rows of 1 to 6, are 8 + 64 + 512 + 4,096 + 32,768 + 262,144 = 299,592. After them come 1,000 long random games. This is the part with the short rows. It needs the functions above it in the file, so don't type it, take the whole [compare.py](./build/compare.py):

```python
SEATS = {"first": lambda n: 0, "middle": lambda n: n // 2, "last": lambda n: n - 1, "behind": lambda n: n}
MOVES = [("append", "first"), ("insert", "first"), ("insert", "middle"), ("insert", "behind"),
         ("remove", "first"), ("remove", "last"), ("get", "last"), ("get", "behind")]

rows = refused = 0
for length in range(1, 7):                               # short rows first
    for row in itertools.product(MOVES, repeat=length):
        rows += 1
        ours, real = fresh()
        for step, (what, where) in enumerate(row):
            seat = SEATS[where]
            no = play(ours, real, what, seat(len(real)), step)
        refused += bool(no)
        if ours.values() != real:
            print(" - ".join(" ".join(move) for move in row))
            print(f"ours {ours.values()}, Python's list {real}")
            sys.exit(0 if sys.argv[1:] else 1)           # with "wrong" we wanted to see this
        same(ours, real)

assert rows == 8 + 8**2 + 8**3 + 8**4 + 8**5 + 8**6
print(f"{rows:,} rows of 1 to 6 operations agree with Python's list, {refused:,} of them end with a refusal")
```

```text
$ python3 compare.py
299,592 rows of 1 to 6 operations agree with Python's list, 58,992 of them end with a refusal
1,000 random games of 100 operations agree, the longest array had 64 elements
values that don't fit are refused, and the array stays as it was
```

It takes 3 to 7 seconds. A test that can't fail proves nothing, so here it is with the wrong direction from above:

```text
$ python3 compare.py wrong
append first - append first - insert first
ours [2, 0, 0], Python's list [2, 0, 1]
```

Two appends and an insertion at the front, that's the shortest row that shows this bug.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Three tasks from easy to hard, with answers that ran -->
**1. The record across the border.** Records of 24 bytes lie side by side, beginning at address 0, and a line of memory has 64 bytes. How many records lie in two lines, so that reading them needs both? Calculate by hand for the first eight, then let a program count.

<details><summary>Answer</summary>

Eight records are 192 bytes, which is exactly 3 lines, and then the pattern repeats. The borders inside are at 64 and 128. Record 2 (48 to 71) and record 5 (120 to 143) lie across them: 2 of 8, a quarter.

```text
$ python3 answer1.py
...
25% of a million records lie across a border
```

The program is [answer1.py](./build/answer1.py).

</details>

**2. All odd numbers go.** Remove all odd numbers from an array with 0 to 99, without a second array. First one by one with `remove`, then in one pass. Count the moves of both.

<details><summary>Answer</summary>

One pass needs two indices: `seat` looks at every element, `keep` is the next place for one that stays. One by one, the first removal moves 98 elements, the second 96, and so on down to 0. That's 2 × (0 + 1 + ... + 49) = 2,450. In one pass, 50 numbers stay, and only the 0 already lies right: 49.

This is the one pass. To run it, take the whole [answer2.py](./build/answer2.py), which also has the other way:

```python
def in_one_pass(row, unwanted):
    moves, keep = 0, 0
    for seat in range(row.length):
        value = row.get(seat)
        if not unwanted(value):
            if keep != seat:
                row.set(keep, value)
                moves += 1
            keep += 1
    row.length = keep
    return moves
```

```text
$ python3 answer2.py
one_by_one   2,450 moves
in_one_pass     49 moves
```

</details>

**3. An array in which nobody ever moves.** Ben wants to keep his first note. Build an array out of rooms with 8 places. When all are full, one more room is added, and an ordinary array keeps the addresses of the rooms.

<details><summary>Answer</summary>

Index 12 is room 12 // 8 = 1, chair 12 % 8 = 4. The elements never move, only the short list of rooms grows. Here is the class, and [answer3.py](./build/answer3.py) also has the test:

```python
from step1 import SIZE, load, store
from step2 import Array, allocate

ROOM = 8                                     # places per room, never more

class Rooms:
    def __init__(self):
        self.doors, self.length = Array(), 0         # an array with the address of each room

    def address(self, seat):
        if not 0 <= seat < self.length:
            raise IndexError(f"seat {seat} of {self.length}")
        return self.doors.get(seat // ROOM) + SIZE * (seat % ROOM)

    def append(self, value):
        if self.length == ROOM * self.doors.length:
            self.doors.append(allocate(ROOM))        # one more room, nobody moves
        store(self.doors.get(self.length // ROOM) + SIZE * (self.length % ROOM), value)
        self.length += 1
```

```text
$ python3 answer3.py
seat 12 then and now: 360 360 - value 112
copied elements: 0, copied addresses of rooms: 15
```

100 elements need 13 rooms, and the array of 13 addresses copied 1 + 2 + 4 + 8 = 15 of them while it grew. The price is a second read for each access. `std::deque` in C++ works along these lines.

</details>

The other programs lie next to this page: `growth.py` (with `count`, `factors` or `table`), `native.py` (with `move`, `bytes`, `stale`, `unwatched` or `cut`), `bench.py` (with `grow`, `middle` or `sums`), `reads.py`, `pylist.py` and `loops.py`. `native.py`, `bench.py` and `reads.py` need a C++ compiler. `native.py stale` ends with a crash on purpose.

# Reference
To look things up: what people often get wrong, the formulas, the words, and where the facts come from.

<a id="rf-25"></a>
## `RF-25` Common Mistakes & Formulas
<!-- Reference | Numbers, words and sources | What people get wrong about arrays, and the sums of this page -->
| People say | What's true |
|---|---|
| "An append takes constant time." | On average over all of them. The one at 8,388,609 elements took 5.94 ms here |
| "Many insertions in the middle need a linked list." | Only if you already hold the place, and from a few hundred elements on. If the list has to walk there, the array was faster at every size |
| "A factor of 1.5 is better because it uses the old blocks again." | Only with an allocator that joins free neighbors. What's always true: it leaves fewer places empty, 18 % against 28 % in the average of Figure 12 |
| "Bounds checks make a language slow." | The comparison was free here. What costs time is a loop that can't add several numbers at once any more |
| "`clear()` gives the memory back." | In C++, Rust and Java it keeps the block. In Python it frees it |
| "An index is a safe note." | Safe against moves, not against an insertion or removal before it |
| "It worked in the test." | With a free place nothing moves, and an old pointer stays right. Test with a full block, and with AddressSanitizer |

| What | Formula | Example |
|---|---|---|
| Address of element i | start + size × i | 1000 + 8 × 12 = 1096 |
| Elements that an insertion at i moves | n − i | 17 − 3 = 14 |
| All copies with the factor f, up to a move of c elements | less than c × f / (f − 1) | c = 16, f = 2: 31, less than 32 |
| All copies with one more place each time | n × (n − 1) / 2 | 17 × 16 / 2 = 136 |
| Unused right after a move | 1 − 1 / f | f = 2: 50 % |
| Unused, average with equal weight for each doubling | 1 − (1 − 1 / f) / ln f | f = 2: 28 % |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page, each in one sentence -->
- **Allocator**: hands out blocks of memory and takes them back.
- **Amortized**: averaged over a whole row of operations, with the rare expensive ones counted in.
- **Boxed**: stored as the address of an object, instead of the value itself.
- **Capacity**: the places that a block has. **Length**: the places in use.
- **Dangling pointer**: an address whose block has been freed.
- **Growth factor**: new capacity divided by old capacity.
- **Invalidation**: a pointer or iterator loses its meaning, because the elements have moved.
- **Line**: the piece in which memory travels to the processor, 64 or 128 bytes.
- **Page fault**: the stop when a program touches a page of memory for the first time.
- **Slice, view**: a second start and length for the same block.
- **Swap-remove**: fill the gap with the last element.

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | GCC 16.1, libstdc++, `stl_vector.h`, `_M_check_len` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-16.1.0/libstdc%2B%2B-v3/include/bits/stl_vector.h) | `read` |
| <a id="r2"></a>2 | LLVM 22.1.6, libc++, `__vector/vector.h`, `__recommend` and `__emplace_back_slow_path` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-22.1.6/libcxx/include/__vector/vector.h) | `read` |
| <a id="r3"></a>3 | Microsoft STL, Visual Studio 2022 17.14, `vector`, `_Calculate_growth` [link](https://raw.githubusercontent.com/microsoft/STL/vs-2022-17.14/stl/inc/vector) | `read` |
| <a id="r4"></a>4 | Rust 1.101.0, `raw_vec/mod.rs`, `min_non_zero_cap` and `grow_amortized` [link](https://raw.githubusercontent.com/rust-lang/rust/1.101.0/library/alloc/src/raw_vec/mod.rs) | `read` |
| <a id="r5"></a>5 | Go 1.27, `runtime/slice.go`, `nextslicecap` and `growslice` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/slice.go) | `read` |
| <a id="r6"></a>6 | Go 1.27, `sizeclasses.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/internal/runtime/gc/sizeclasses.go) | `read` |
| <a id="r7"></a>7 | OpenJDK 26, `ArrayList.java`, `grow` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26%2B35/src/java.base/share/classes/java/util/ArrayList.java) | `read` |
| <a id="r8"></a>8 | CPython 3.15.3, `listobject.c`, `list_resize` [link](https://raw.githubusercontent.com/python/cpython/v3.15.3/Objects/listobject.c) | `read` |
| <a id="r9"></a>9 | Node.js 26.14.0, V8, `js-objects.h`, `NewElementsCapacity` [link](https://raw.githubusercontent.com/nodejs/node/v26.14.0/deps/v8/src/objects/js-objects.h) | `read` |
| <a id="r10"></a>10 | Folly, `FBVector.md`, v2026.01.05.00 [link](https://raw.githubusercontent.com/facebook/folly/v2026.01.05.00/folly/docs/FBVector.md) | `read` |
| <a id="r11"></a>11 | Linux man-pages, `mremap(2)` [link](https://man7.org/linux/man-pages/man2/mremap.2.html) | `read` |
| <a id="r12"></a>12 | Linux man-pages, `mallopt(3)`, `M_MMAP_THRESHOLD` [link](https://man7.org/linux/man-pages/man3/mallopt.3.html) | `read` |
| <a id="r13"></a>13 | glibc 2.42, `malloc.c`, `__libc_realloc` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/malloc/malloc.c) | `read` |
| <a id="r14"></a>14 | Carruth, "Story-time: C++, bounds checking, performance, and compilers", November 2024, on Google's result [link](https://chandlerc.blog/posts/2024/11/story-time-bounds-checking/) | `read` |
| <a id="r15"></a>15 | C++ working draft, [vector.capacity] [link](https://eel.is/c++draft/vector.capacity) | `read` |
| <a id="r16"></a>16 | Go 1.27 language specification, "Appending to and copying slices" [link](https://raw.githubusercontent.com/golang/go/go1.27.0/doc/go_spec.html) | `read` |
| <a id="r17"></a>17 | Java SE 26, `ArrayList` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/ArrayList.html) | `read` |
| <a id="r18"></a>18 | Rust 1.100, `Vec` [link](https://doc.rust-lang.org/1.100.0/std/vec/struct.Vec.html) | `read` |
| <a id="r19"></a>19 | Graham-Cumming, "Incident report on memory leak caused by Cloudflare parser bug", Cloudflare, February 23, 2017 [link](https://blog.cloudflare.com/incident-report-on-memory-leak-caused-by-cloudflare-parser-bug/) | `read` |
| <a id="r20"></a>20 | "Quantifying the Impact of Cloudbleed", Cloudflare, March 1, 2017 [link](https://blog.cloudflare.com/quantifying-the-impact-of-cloudbleed/) | `read` |
| <a id="r21"></a>21 | Gruskovnjak, Portnoy, "Stagefright: Mission Accomplished?", Exodus Intelligence, August 13, 2015 [link](https://blog.exodusintel.com/2015/08/13/stagefright-mission-accomplished/) | `read` |
| <a id="r22"></a>22 | Android 5.1.0, `MPEG4Extractor.cpp` [link](https://android.googlesource.com/platform/frameworks/av/+/android-5.1.0_r1/media/libstagefright/MPEG4Extractor.cpp) | `read` |
| <a id="r23"></a>23 | Android, commit 6fe85f7, "MPEG4Extractor.cpp: handle chunk_size > SIZE_MAX", August 7, 2015 [link](https://android.googlesource.com/platform/frameworks/av/+/6fe85f7e15203e48df2cc3e8e1c4bc6ad49dc968%5E%21/) | `read` |
| <a id="r24"></a>24 | Android security bulletins of August 2015 [link](https://source.android.com/docs/security/bulletin/2015-08-01) and September 2015 [link](https://source.android.com/docs/security/bulletin/2015-09-01) | `read` |
| <a id="r25"></a>25 | Rust issue 44800, "seg fault pushing on either side of a VecDeque", 2017 [link](https://github.com/rust-lang/rust/issues/44800) | `read` |
| <a id="r26"></a>26 | NVD, CVE-2018-1000657 [link](https://nvd.nist.gov/vuln/detail/CVE-2018-1000657) | `read` |
| <a id="r27"></a>27 | Rust error index, E0502 [link](https://doc.rust-lang.org/error_codes/E0502.html) | `read` |
| <a id="r28"></a>28 | The Rust Reference, "Array and slice indexing expressions" [link](https://doc.rust-lang.org/reference/expressions/array-expr.html) | `read` |
| <a id="r29"></a>29 | Go 1.26 release notes, Compiler [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/go1.26.md) | `read` |
| <a id="r30"></a>30 | Forrester, "Multicoordinate digital information storage device", US patent 2,736,880, 1956 [link](https://patents.google.com/patent/US2736880A/en) | `read` |
