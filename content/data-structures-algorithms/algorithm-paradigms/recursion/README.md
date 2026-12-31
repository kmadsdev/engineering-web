<!-- HP-04.40 | deep | M -->
# Recursion
`HP-04.40` [Data Structures & Algorithms](../../README.md) › Algorithms › Algorithm Paradigms · about 65 minutes

A recursive function answers a question by asking the same question about something smaller. File browsers, compilers, web pages and family trees are handled this way, because they're all things that contain smaller things of the same kind. After this page you can write such a function, say how deep and how often it will call itself, and stop a stranger from choosing that depth for you.

**Needs**: [Stacks](../../linear-structures/stacks/README.md), from Level 2 on. **Leads to**: [Divide & Conquer](../divide-conquer/README.md), [Dynamic Programming](../dynamic-programming/README.md), [Binary Trees & Traversals](../../trees/binary-trees-traversals/README.md), [Recurrences & the Master Theorem](../../asymptotic-analysis/recurrences-the-master-theorem/README.md), [Stack vs Heap](../../../operating-systems-virtualization/memory-management/stack-vs-heap/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Counting a Zoo by Telephone</a></td><td>How one question counts a whole zoo, though nobody knows the whole zoo</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Slips on the Desks</a></td><td>What everybody must remember while they wait, and how many wait at once</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Keeper Who Asked the Director</a></td><td>What happens when the question goes round in a circle, and what stops it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Slips to Calls</a></td><td>The same zoo inside a computer, its words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Writing Recursion -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Writing Recursion</h3>
    <h8>One function</h8></td>
    <td nowrap><code>WR-05</code></td><td><a href="#wr-05">Base Case & Recursive Step</a></td><td>How to write a function that calls itself, and three questions that show if it's right</td></tr>
    <tr><td nowrap><code>WR-06</code></td><td><a href="#wr-06">Call Stack</a></td><td>What the computer keeps for each open call, seen after every step</td></tr>
    <tr><td nowrap><code>WR-07</code></td><td><a href="#wr-07">Repeated Calls & Memoization</a></td><td>How 40 becomes 331 million calls, and how a notebook makes 79 of them</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>Recursion or a loop</h8></td>
    <td nowrap><code>CH-08</code></td><td><a href="#ch-08">Explicit Stack</a></td><td>How to turn recursion into a loop whose slips lie in a list of your own</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Cycle Detection</a></td><td>How to keep a folder that contains itself from being counted forever</td></tr>
    <tr><td nowrap><code>CH-10</code></td><td><a href="#ch-10">Recursion or Loop</a></td><td>When to call yourself, when to use a loop, and which question decides</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- The Frame -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Frame</h3>
    <h8>What one call leaves in memory</h8></td>
    <td nowrap><code>FR-11</code></td><td><a href="#fr-11">Stack Frame</a></td><td>Which bytes a waiting call keeps, read from a stopped program</td></tr>
    <tr><td nowrap><code>FR-12</code></td><td><a href="#fr-12">Calls in Slow Motion</a></td><td>Which frames are open at which microsecond while seven real folders are counted</td></tr>
    <tr><td nowrap><code>FR-13</code></td><td><a href="#fr-13">Cost of a Call</a></td><td>What a recursive call costs in nanoseconds, against a loop and against real work</td></tr>
    <!-- Depth Limits -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Depth Limits</h3>
    <h8>Where the pad ends</h8></td>
    <td nowrap><code>LM-14</code></td><td><a href="#lm-14">Maximum Recursion Depth</a></td><td>How deep a function can go: one division, then the measurement</td></tr>
    <tr><td nowrap><code>LM-15</code></td><td><a href="#lm-15">Guard Page & Stack Clash</a></td><td>How the computer notices that the stack is full, and when it doesn't</td></tr>
    <tr><td nowrap><code>LM-16</code></td><td><a href="#lm-16">Limits of Each Language</a></td><td>How deep C, Java, JavaScript, Python and SQL go here, and what they say at the end</td></tr>
    <tr><td nowrap><code>LM-17</code></td><td><a href="#lm-17">Nesting Limits</a></td><td>What to do when a stranger chooses the depth: limits of real parsers, and how to set yours</td></tr>
    <!-- Fewer Frames -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Fewer Frames</h3>
    <h8>Recursion without a growing stack</h8></td>
    <td nowrap><code>LF-18</code></td><td><a href="#lf-18">Tail Calls & Trampolines</a></td><td>Which compilers and languages turn a last call into a jump, and which never do</td></tr>
    <tr><td nowrap><code>LF-19</code></td><td><a href="#lf-19">Recursive Queries in SQL</a></td><td>How a database asks "and who works for them?" without a stack, and what ends the loop</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">bunny.net, June 2021</a></td><td>One damaged file, a stack overflow, and 750,000 websites affected</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Node.js, January 2026</a></td><td>The error that everybody caught, until a second function lay on top of the stack</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Milkie Way, March 2020</a></td><td>A function in the cloud that called itself, and a bill of 72,000 dollars in hours</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Type it, run it</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Folder Counter in Seven Steps</a></td><td>From 11 lines to a counter that a circle can't trap</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It & Measure It</a></td><td>Crash Python for real, and see which message you no longer get</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Four problems from easy to hard, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>For looking up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that you'll hear, and what's true</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Stack Size Limits</a></td><td>Default stacks, levels and the end, side by side</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>Every word of this page in one sentence</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A zoo, a telephone and one question. No computer needed.

<a id="id-01"></a>
## `ID-01` Counting a Zoo by Telephone
<!-- The Idea | A scene | How one question counts a whole zoo, though nobody knows the whole zoo -->
The mayor calls Nadia, the director of a small zoo: "How many animals do you have?" Nadia doesn't know. She doesn't put on her boots and start counting either. She knows three people who each look after a part of the zoo, and she asks each of them the same question: how many animals do **you** have?

![A keeper kneels in the grass beside a giant tortoise and scratches its stretched neck](./figures/keeper.jpg)

*Figure 1: Whoever stands next to the animals can count them. Everybody else has to ask. A keeper and a Galápagos tortoise in Auckland Zoo. Photo: Avenue, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Zookeeper_scratching_Galapagos_tortoise.jpg). Scaled down.*

Bruno looks after the birds. He doesn't count either. He calls his two keepers: Pia has the parrots, Otto has the owls. Rosa has the reptiles, and she calls Tim, who has the tortoises. Only Greta has no keepers. She feeds the goats herself, so she looks over the fence and counts.

![Nadia, the director, at the top. Lines lead down to Bruno with the birds, Rosa with the reptiles and Greta with the goats. Below Bruno stand Pia with the parrots and Otto with the owls, below Rosa stands Tim with the tortoises. Pia says 12, Otto 5, Tim 4 and Greta 9](./figures/zoo.svg)

*Figure 2: The question goes down along the lines, the numbers come back up. Only the four people without a line below them count animals. The others ask and add.*

There are just two rules, and everybody in the zoo follows the same two:

1. **If the animals stand in front of you, count them** and say the number.
2. **If you have people for that, ask each of them this same question**, add up what they say, and say the sum.

Pia says 12 and Otto says 5, so Bruno says 17. Tim says 4, so Rosa says 4. Greta says 9. Nadia adds 17 + 4 + 9 and tells the mayor: 30 animals.

Look at what nobody had to know. Nadia never heard the word "owl". Bruno doesn't know who asked Nadia. If Otto gets a helper tomorrow and asks him in turn, nobody else has to change anything. A zoo with 7 people and a zoo with 7,000 work by the same two rules.

<a id="id-02"></a>
## `ID-02` The Slips on the Desks
<!-- The Idea |  | What everybody must remember while they wait, and how many wait at once -->
In this zoo everybody uses the telephone, and each of them asks one person at a time. That means waiting. While Bruno talks to Pia, Nadia sits with the receiver at her ear. So that nobody loses the thread, everybody who's asked takes a slip of paper and writes down three things: **who asked me**, **the sum so far**, and **whom I still have to ask**.

![Four pictures. Nadia asks Bruno, and her slip says asked by the mayor, so far 0. Bruno asks Pia, and his slip says asked by Nadia, so far 0. Pia answers 12. Bruno answers 17, and on his slip the 12 is crossed out and replaced by 17](./figures/question.svg)

*Figure 3: The question for the birds, from Nadia down to Pia and back. In each picture you see one slip. The others lie on their desks and wait.*

When Pia has answered, she needs her slip no longer and throws it away. Bruno's slip stays until Otto has answered too. So the slip that was taken last is always the first one in the bin.

Now count two things that are easily confused:

- **How many people are asked?** Seven: Nadia, Bruno, Pia, Otto, Rosa, Tim, Greta. That's the **work**.
- **How many slips lie on desks at the same moment?** Never more than three: Nadia's, Bruno's, and Pia's or Otto's. Or Nadia's, Rosa's and Tim's. That's the **depth**: the number of levels from the top to the bottom.

If Bruno had 1,000 keepers, he'd ask 1,000 people, and still only three slips would lie on desks at once. But if Bruno asked a deputy, who asked a deputy, who asked a deputy, every one of them would wait with a slip in hand. Many keepers cost time. Many levels cost slips.

Asking the same person twice costs time too. Suppose Bruno and Rosa share a pond, and both have to ask its keeper how many turtles live there. That keeper goes out and counts twice. If this happens on every level, the number of questions can double each time: after 30 levels it's about a billion. The asking does end, but nobody can wait that long. A notebook next to the telephone helps: "pond: 6, asked at nine o'clock."

<a id="id-03"></a>
## `ID-03` The Keeper Who Asked the Director
<!-- The Idea |  | What happens when the question goes round in a circle, and what stops it -->
Tim is new. He counts his 4 tortoises, but then he isn't sure that this is all. Who would know? The director! So he calls Nadia and asks: "How many animals do we have, all in all?"

![Four pictures. Tim has counted 4 and asks Nadia. Nadia takes a second slip and asks Bruno again. Later Tim is asked again and asks Nadia again. In the last picture the pad of slips is empty](./figures/circle.svg)

*Figure 4: Nobody does anything wrong here, and still the zoo stops working. Each round needs three more slips, and no slip ever gets into the bin.*

For Nadia a question is a question. She takes a second slip and begins again: Bruno (17), then Rosa. Rosa asks Tim, and Tim asks Nadia. She takes a third slip. Rosa waits for Tim, Tim waits for Nadia, and Nadia waits for Rosa. In each round three more slips are taken, for Nadia, Rosa and Tim, and none of them can be thrown away. The end comes when the pad of paper is empty.

What was missing? Rule 2 works because every question is about something **smaller**: the zoo, then the birds, then the parrots. Tim asked about something larger, and with that the end was gone.

The cure is a list that travels along. Whoever asks also reads out the names of all who are waiting already. If you hear your own name, you say "nothing new from me, I'm counting already", and the circle ends.

![Three pictures. Rosa tells Tim that Nadia and she are waiting. Tim asks Nadia and reads out Nadia, Rosa, Tim. Nadia hears her own name and answers 0, I'm counting already](./figures/names.svg)

*Figure 5: With the names of those who wait, Nadia recognizes that the question has come back to her. Tim adds 0, answers 4, and the zoo has its 30 animals.*

<a id="id-04"></a>
## `ID-04` From Slips to Calls
<!-- The Idea |  | The same zoo inside a computer, its words, and where you used it today -->
A computer has this problem wherever something contains smaller things of its own kind. A folder contains files and other folders. How large is it? Ask each folder inside how large it is, and add. A small piece of a program that does one job is called a function, and a function that uses itself for the smaller parts is called recursive.

| In the zoo | In the computer | In one sentence |
|---|---|---|
| The question "how many do you have?" | **Function** | A named piece of a program that takes something and gives back an answer. |
| Asking somebody | **Call** | One use of a function. The asker waits until the answer is there. |
| Asking the same question one level lower | **Recursion** | A function calls itself for a smaller part of the problem. |
| Pia, who counts and asks nobody | **Base case** | The part that's small enough to answer at once. Without it there's no end. |
| A slip | **Frame** | What the computer writes down for one waiting call: who asked, the sum so far, what's still to do. |
| All the slips that lie on desks | **Stack** | The memory for all frames. The last one that came is the first one to go. |
| The pad is empty | **Stack overflow** | More frames than memory for them. The program is stopped. |
| The notebook next to the telephone | **Memoization** | Writing down answers, so that no question has to be worked out twice. |

- **Where the picture stops being true.** A real director would call all three heads at once and have the answer sooner. An ordinary program makes one call after the other, and that's what this page is about. Seven people have seven heads, but in the computer one single worker plays all the roles: it jumps from desk to desk, and the slips are the only thing that tells it where it was. And a zoo can buy another pad. For a program, the size of the pad is often fixed before it starts.
- **Where you've met it.** Your computer worked out how large a folder is, with everything inside it. A web page is boxes inside boxes inside boxes, and your browser went down into each of them to draw the page you're reading. A chess program asks "what would you answer to this move?", and then asks the same about the answer.

**In one breath**: To count something large, ask the same question about its parts, down to parts so small that you can simply count them, and add up the answers on the way back. Everybody who waits for an answer needs a slip, so many levels cost many slips, and many people cost time. And if a question ever comes back to somebody who's already waiting, it goes round and round until the slips run out.

What does such a slip look like for a program, and how do you write a function that surely comes to an end?

# Level 2: How it works
The zoo buys a computer. It has one photo of each animal, and the photos lie in folders that look like the zoo itself: `zoo` contains `birds`, `reptiles` and `goats`, `birds` contains `parrots` and `owls`, and `reptiles` contains `tortoises`. The question is now: how many photos are in `zoo`, with everything inside? One function answers it.

- A **function** has a name, takes something in brackets and gives an answer back. `count(birds)` means: use the function `count` for the folder `birds`.
- A **variable** is a name for a value that can change. `total` is the sum so far.
- **Memory** is the computer's workspace, a long row of numbered places. The number of a place is its **address**, and each place holds one **byte**. A KiB is 1,024 bytes, a MiB is 1,024 KiB.
- A **thread** is one worker in a program that does one thing after the other. Each thread has its own stack.

![A tree of folders. zoo has 30 photos in all, below it birds with 17, reptiles with 4 and goats with 9. Below birds are parrots with 12 and owls with 5, below reptiles tortoises with 4. The path from zoo over birds to parrots is marked](./figures/calltree.svg)

*Figure 6: Seven folders, so seven calls. The marked path is the largest number that's ever open at once: three. The numbers are the answers.*

This is how the answer comes about:

1. The program calls `count(zoo)`. The computer writes a frame for this call on the stack.
2. `zoo` contains folders, so `count(zoo)` calls `count(birds)`. The first call stops where it is, and a second frame is added.
3. `count(birds)` calls `count(parrots)`: the third frame.
4. `parrots` has no folder inside. The call counts 12 photos, returns 12, and its frame is given up.
5. `count(birds)` goes on exactly where it stopped, adds 12 to its `total`, and calls `count(owls)`.
6. So it goes on, until `count(zoo)` returns 30 and the stack is as empty as before.

## Reference zoo
| Parameter | Value | Origin |
|---|---|---|
| Folders | 7, on 3 levels | set, the people of the scene |
| Photos | 30 = 12 + 5 + 4 + 9 | set |
| Calls | 7, one per folder | counted by `step2.py` |
| Open at the same time | at most 3 | counted by `step2.py` |
| Stack of a program's first thread | 8 MiB = 8,388,608 bytes, the usual setting on Linux | typ |
| Frame of `count`, written in C | 32 bytes | read from the machine code, [FR-11](#fr-11) |
| **Levels until the stack is full** | 8,388,608 / 32 = 262,144 | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="wr-05"></a>
## `WR-05` Base Case & Recursive Step
<!-- Writing Recursion | One function | How to write a function that calls itself, and three questions that show if it's right -->
A recursive function consists of the two rules of the zoo. The **base case** answers without a call. The **recursive step** makes the problem smaller, calls the same function, and does something with the answers. Here's the whole program in Python. `ZOO` writes a folder as a list of names in curly brackets, and a keeper's folder simply as its number of photos. `isinstance(place, int)` asks: is `place` a whole number? If it is, a keeper is meant.

```python
# How many animals live in the zoo? The smallest version. python3 step1.py
ZOO = {"birds": {"parrots": 12, "owls": 5}, "reptiles": {"tortoises": 4}, "goats": 9}

def count(place):
    if isinstance(place, int):          # a keeper: counts, and asks nobody
        return place
    total = 0                           # a head: asks one after the other
    for part in place.values():
        total += count(part)            # the same question, one level lower
    return total

if __name__ == "__main__":
    print(count(ZOO), "animals")
```

```text
$ python3 step1.py
30 animals
```

How can a function be right if it relies on itself? The trick is **not** to follow all the calls in your head. Trust the inner call, as Nadia trusts Bruno, and ask three questions:

1. **Is there a case without a call?** Yes: a number is returned at once.
2. **Does every call get something smaller?** Yes: a part is always smaller than the whole that contains it.
3. **If the inner answers are right, is mine right too?** Yes: the photos in a folder are the photos in its parts, added up.

If all three are true, the function is right for every zoo, and you can see why from below. It's right for `parrots` and `owls`, because it counts them directly. `birds` consists only of parts for which it's right, and adds them, so it's right for `birds` too. Then the same is true for `zoo`, which consists of `birds`, `reptiles` and `goats`. There's no level at which this stops working. A proof that climbs like this, from the smallest case upward, is called **induction**.

| What's wrong | What you see |
|---|---|
| No base case, or one that's jumped over: `if n == 0` when `n` goes 5, 3, 1, −1 | Calls without end, then a stack overflow |
| The part isn't smaller: `count(place)` instead of `count(part)` | The same |
| The answer of the inner call isn't used: `count(part)` without `total +=` | No error. The answer is 0 |

**Mutual recursion** is the same with two functions that take turns. A program that reads text with brackets has a function for values and a function for lists: a list contains values, and a value can be a list. The three questions are asked for the whole circle, and the frames of **both** functions fill the stack. [Lexing & Parsing](../../../languages-compilers/compiler-front-end/lexing-parsing/README.md) builds such a program.

**calc**: 7 folders, 7 calls, 4 of them base cases.

<a id="wr-06"></a>
## `WR-06` Call Stack
<!-- Writing Recursion |  | What the computer keeps for each open call, seen after every step -->
Three calls of the same function are open, and each has its own `total`. How does the computer keep them apart? Each call has its own frame, so there are three variables with the name `total` in three places. `step2.py` is the same program with a window into the stack. (Python keeps its real frames for itself. The list `slips` is our copy.)

```text
$ python3 step2.py
who       does        slips on the desks, with the sum so far
zoo       asks        zoo 0
birds     asks        zoo 0 > birds 0
parrots   counts      zoo 0 > birds 0 > parrots 0
parrots   answers 12  zoo 0 > birds 0 > parrots 12
owls      counts      zoo 0 > birds 12 > owls 0
owls      answers 5   zoo 0 > birds 12 > owls 5
birds     answers 17  zoo 0 > birds 17
reptiles  asks        zoo 17 > reptiles 0
tortoises counts      zoo 17 > reptiles 0 > tortoises 0
tortoises answers 4   zoo 17 > reptiles 0 > tortoises 4
reptiles  answers 4   zoo 17 > reptiles 4
goats     counts      zoo 21 > goats 0
goats     answers 9   zoo 21 > goats 9
zoo       answers 30  zoo 30
7 calls, at most 3 slips at once
```

Read the fourth and the fifth line. `parrots` answers 12 and disappears from the row. In the next line its place is taken by `owls`, and the 12 stands in the frame of `birds`. A frame is born with the call and dies with the answer, always at the right end of the row. That's why the memory for it is a [stack](../../linear-structures/stacks/README.md), the structure in which the last one that came is the first to go.

The last line has the two numbers of the scene: 7 calls and 3 slips. They belong to two different bills.

| Bill | Is paid for | In the zoo | Grows with |
|---|---|---:|---|
| **Time** | every call | 7 | the number of folders |
| **Memory** of the stack | the calls that are open at once | 3 | the number of levels |

**calc**: a folder tree with 1,000,000 folders and 20 levels needs 1,000,000 calls but only 20 frames, which are 20 × 32 = 640 bytes in C.

<a id="wr-07"></a>
## `WR-07` Repeated Calls & Memoization
<!-- Writing Recursion |  | How 40 becomes 331 million calls, and how a notebook makes 79 of them -->
A deep recursion fills the stack. A wide one takes time, and that can get out of hand while the stack is nearly empty. The classic example is a row of numbers in which each is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8 and so on, the Fibonacci numbers. The rule is already recursive: `fib(n) = fib(n − 1) + fib(n − 2)`, with the base cases `fib(0) = 0` and `fib(1) = 1`.

![The tree of calls for fib(5). fib(5) calls fib(4) and fib(3), and so on down to fib(1) and fib(0). There are 15 boxes. fib(2) is marked three times](./figures/fib-tree.svg)

*Figure 7: Five levels, 15 calls, and only 6 different questions. fib(2) is worked out three times from the beginning, as if Bruno, Rosa and Greta all asked the same keeper.*

Every step to a larger `n` makes about 1.6 times as many calls. That sounds harmless and isn't. With a notebook each question is worked out once. The notebook is a **dictionary** called `known`, Python's table with two columns: look up the 5, find `fib(5)`.

```text
$ python3 step5.py
 n         fib(n)          calls  calls with a notebook
 5              5             15                      9
10             55            177                     19
20          6,765         21,891                     39
25         75,025        242,785                     49
40    102,334,155    331,160,281                     79
50 12,586,269,025 40,730,022,147                     99
```

![Two curves over n from 2 to 50. Without a notebook the number of calls rises in a straight line on an axis on which each step is ten times more, to 331 million at n = 40 and 40 billion at n = 50. With a notebook it stays below 100](./figures/fib-calls.svg)

*Figure 8: A straight line on this axis means: always the same factor. At n = 40 the notebook saves 331,160,202 of 331,160,281 calls. Computed by step5.py.*

**By hand** (**calc**): let C(n) be the calls. C(0) = C(1) = 1 and C(n) = 1 + C(n − 1) + C(n − 2). Add 1 on both sides, and C(n) + 1 follows the Fibonacci rule itself, starting with 2 and 2. So C(n) = 2 · fib(n + 1) − 1. For n = 5: 2 · 8 − 1 = 15, the boxes of the figure. The notebook has 2n − 1 calls: 9 for n = 5.

- **When it helps**: the same question comes up again, and the answer depends only on the question. In the zoo each folder is asked once, so a notebook would only cost memory.
- **What it doesn't help**: the depth. `fib_memo(5000, {})` has to go thousands of calls down before the first one can answer, and Python stops it at about 1,000 with a `RecursionError`, notebook or not ([LM-16](#lm-16)).
- Python can keep the notebook for you. If the line `@functools.lru_cache(maxsize=None)` stands directly above a function, every answer is stored, and a question that was asked before doesn't run the function again. In older versions that costs depth too: with Python 3.9.6 it already stopped at n = 499, because each level also goes through the notebook. Filling the notebook from the small end, without recursion, is [Dynamic Programming](../dynamic-programming/README.md).

<a id="ch-08"></a>
## `CH-08` Explicit Stack
<!-- Choosing | Recursion or a loop | How to turn recursion into a loop whose slips lie in a list of your own -->
If there can be many levels, don't let the computer keep the slips. Keep them yourself, in a list. A list grows as long as there's memory, and its limit is a line in your program and not a crash.

```python
def count_loop(place):
    todo, total, longest = [place], 0, 1
    while todo:
        longest = max(longest, len(todo))
        place = todo.pop()              # take the one that was put there last
        if isinstance(place, int):
            total += place
        else:
            todo.extend(place.values()) # ask them later
    return total, longest
```

The call became `extend`: put it on the list. The start of the function became `pop`: take the one that was put there last. The answer that went back up became one `total` to which everybody adds.

```text
$ python3 step4.py
                  recursive   loop: (animals, longest list)
the zoo           True        (30, 3)
100,000 levels    False       (1, 1)
100,000 keepers   True        (100000, 100000)
```

Three shapes, and each number in brackets is (animals, longest list):

- **The zoo** works both ways.
- **100,000 levels** with one part each: the recursion gives up, because Python allows about 1,000 open calls ([LM-16](#lm-16)). The loop never has more than **one** entry in its list. It takes a folder off before it puts the only part of it on.
- **100,000 keepers** under one head: now the recursion is the thrifty one, with 2 open calls, and the list has 100,000 entries. The recursion keeps those who **wait for an answer**. This list keeps those who **still have to be asked**.

So a list isn't always smaller. It lies where there's more room.

- **Work after the answers** is the hard part. Adding can happen in any order. If you want to print the total of each folder below its parts, a folder has to go on the list twice: once to be opened, and once with the mark "all parts are done". Exercise 3 builds it.
- **A list as a queue** (take the one that was put there **first**) goes through the zoo level by level. That's another order with another use: [Binary Trees & Traversals](../../trees/binary-trees-traversals/README.md).

**calc**: C and Rust are languages whose calls lie directly on the stack of the thread. 100,000 levels in C need 100,000 × 32 bytes = 3.2 MB. That fits in 8 MiB, but not in the 2 MiB that a thread of the language Rust gets [[4]](#r4).

<a id="ch-09"></a>
## `CH-09` Cycle Detection
<!-- Choosing |  | How to keep a folder that contains itself from being counted forever -->
Tim's call to the director exists on your disk. A **symbolic link** is an entry in a folder that points to another folder, and it may point upward. Then `tortoises` contains `all`, and `all` is the zoo. The second of the three questions is no longer true: the part isn't smaller.

`step6.py` builds the zoo as real folders and adds this link. `count` is the plain recursion. `count_safe` carries along the folders that are already waiting:

```python
def count_safe(folder, waiting=()):     # waiting: the folders whose calls are still open
    status = os.stat(folder)
    me = (status.st_dev, status.st_ino) # which disk, which folder on it: the same by every path
    if me in waiting:
        return 0                        # already being counted further up
    total = 0
    for entry in os.scandir(folder):
        total += count_safe(entry.path, waiting + (me,)) if entry.is_dir() else 1
    return total
```

```text
$ python3 step6.py
without a link: 30 photos
with the link zoo/reptiles/tortoises/all -> zoo
count: OSError Too many levels of symbolic links - the path has 33 times /all
count_safe: 30 photos
os.walk with followlinks=True: 991 photos
```

- **Without the list** the walk goes from the zoo into the zoo into the zoo. Here macOS ends it, because it follows at most 32 links on one way. On Linux it's 40 [[1]](#r1)[[2]](#r2).
- **The last line is the dangerous one.** Python's own `os.walk`, told to follow links, ignores the error and simply stops there. The zoo was counted 33 times, and the last link counted as one more file: 33 × 30 + 1 = 991 (**calc**). No crash, no message, a wrong number. The manual warns that `followlinks=True` can lead to endless recursion if a link points to a parent folder, and that errors are ignored unless you ask for them [[3]](#r3).
- **Why two numbers and not the name?** The link gives the zoo a second name: `zoo/reptiles/tortoises/all`. But the system also gives each folder a number on its disk, the **inode number**, as a town gives each house one entry in its register, however many roads lead there. The number of the disk and the inode number together mean one folder, on every way.

| What you carry along | It stops | It doesn't stop |
|---|---|---|
| The folders that are **waiting** now | circles | the same folder counted twice on two different ways |
| **All** folders seen so far | both | nothing here, but it needs memory for every folder instead of one path |
| Only a **number**: how deep am I? | circles, after that many levels | wrong answers: the zoo is counted many times until then |

Which one is right depends on the question. For "how much space does this take?" a folder counts once, however many ways lead to it.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)

<a id="ch-10"></a>
## `CH-10` Recursion or Loop
<!-- Choosing |  | When to call yourself, when to use a loop, and which question decides -->
Everything recursive can be written as a loop, and the other way round. So choose what's easier to read and can't be crashed.

| The problem | Take | Because |
|---|---|---|
| A thing with parts of its own kind: folders, web pages, formulas | recursion | The program looks like the thing |
| Halving: search in a sorted row, or sort by splitting exactly in the middle ([merge sort](../../sorting-selection/merge-sort/README.md)) | recursion | 1,000,000 entries are only 20 levels (2^20 = 1,048,576, **calc**) |
| Splitting where the data says ([quicksort](../../sorting-selection/quicksort-quickselect/README.md)) | recursion for the smaller part, a loop for the larger | An unlucky or a chosen order splits off one entry at a time: 1,000,000 levels. This way it's 20 at most |
| A row, one after the other | a loop | One level per entry: 1,000,000 entries are 1,000,000 levels |
| Trying out ways and going back | recursion | The frame remembers where you were: [Backtracking](../backtracking/README.md) |
| Somebody else chooses the depth: uploads, requests, documents | recursion **with a limit**, or a list of your own | Otherwise they choose when your program ends |

The deciding question is never "how large is the input?" but "**how many levels** can it have, and who decides that?" For a search tree that keeps itself balanced it's you, and a million entries make a few dozen levels at most. A simple search tree grows as its data arrives, and if that comes in sorted order, it's one chain with a million levels. For a file from the internet it's a stranger.

**"Recursion is slow"** is true only for tiny functions. A call costs a few steps of the processor, and [FR-13](#fr-13) measures it. If each call opens a real folder, the call itself doesn't matter.

What does a frame look like in memory, byte by byte, and what exactly happens at the last one that fits?

# Level 3: Under the hood
The same seven folders, now down to the bytes. Three words first. **Hex** is a way to write numbers with 16 digits, 0 to 9 and a to f, and `0x` stands in front: `0x30` is 3 × 16 + 0 = 48. A **register** is one of the few places inside the processor that hold a number while it's worked with. A **pointer** is a variable that holds the address of something.

| Parameter | Value | Origin |
|---|---|---|
| Machine of all measurements | Apple M1 Max, macOS 27.3 | set |
| Its compilers and languages | clang and GCC 16, Java 26, Node.js 26, CPython 3.14.7, SQLite as macOS ships it, PostgreSQL 17 | set |
| Stack of the first thread here | 8,176 KiB, a little less than Linux' usual 8 MiB | `ulimit -s` |
| Stack of the first thread in this CPython | 16 MiB | from its error message, [LM-16](#lm-16) |
| Frame of `count` in C | 48 bytes without optimization (`-O0`), 32 bytes with it (`-O2`) | [FR-11](#fr-11) |
| Memory for one `[` in CPython's reader of JSON | 144 bytes | measured, [LM-14](#lm-14) |

<a id="fr-11"></a>
## `FR-11` Stack Frame
<!-- The Frame | What one call leaves in memory | Which bytes a waiting call keeps, read from a stopped program -->
Bruno's slip holds three things: who asked, the sum so far, who's still to be asked. The frame of `count(birds)` holds the same three, and you can read them. `frame.c` is the zoo in C. Each folder is a record with a pointer to its first part (`child`) and to its neighbor (`next`):

```c
struct folder { const char *name; long photos; struct folder *child, *next; };

__attribute__((noinline)) long count(struct folder *f) {
    long total = f->photos;
    for (struct folder *c = f->child; c; c = c->next)
        total += count(c);
    return total;
}
```

`frame.py` starts it in a debugger, a tool that can stop a program at any line and look into its memory. It stops when `owls` has just been counted, and prints who waits for whom and the 18 words of 8 bytes at the end of the stack:

```text
$ python3 frame.py
frame #0: 0x0000000100000558 frame`count(f=0x0000000100008060) at frame.c:9:12
frame #1: 0x0000000100000538 frame`count(f=0x00000001000080a0) at frame.c:8:18
frame #2: 0x0000000100000538 frame`count(f=0x00000001000080c0) at frame.c:8:18
frame #3: 0x0000000100000580 frame`main at frame.c:16:41
0x16fdff630: 0x000000018b724000 0x0000000000000000
0x16fdff640: 0x0000000000000005 0x0000000100008060
0x16fdff650: 0x000000016fdff680 0x0000000100000538
0x16fdff660: 0x00000001ed85ae90 0x0000000100008060
0x16fdff670: 0x000000000000000c 0x00000001000080a0
0x16fdff680: 0x000000016fdff6b0 0x0000000100000538
0x16fdff690: 0x000000016fdff8e8 0x00000001000080a0
0x16fdff6a0: 0x0000000000000000 0x00000001000080c0
0x16fdff6b0: 0x000000016fdff6d0 0x0000000100000580
```

![Three frames above each other, count(zoo) at the highest address, count(birds) and count(owls) below it. Each has the fields c, total, f and the way back. In count(birds) the total is 12](./figures/frames.svg)

*Figure 9: The same bytes with names. The stack grows towards lower addresses, so the newest frame is the first one in the printout. Read by frame.py.*

Read it from below, from the oldest call to the newest. Each frame has six words, so 6 × 8 = 48 bytes:

| Word | `count(zoo)` at `0x16fdff690` | `count(birds)` at `0x16fdff660` | `count(owls)` at `0x16fdff630` | On the slip |
|---|---|---|---|---|
| unused | left over | left over | left over | |
| `c` | `0x1000080a0` = birds | `0x100008060` = owls | 0: no part | whom I'm asking now |
| `total` | 0 | `0xc` = 12 | 5 | the sum so far |
| `f` | `0x1000080c0` = zoo | `0x1000080a0` = birds | `0x100008060` = owls | which part is mine |
| older frame | `0x16fdff6d0` | `0x16fdff6b0` | `0x16fdff680` | |
| **return address** | `0x100000580`, in `main` | `0x100000538`, in `count` | `0x100000538`, in `count` | who asked me |

- **The 12 of the parrots** is in the frame of `birds`, exactly as in the output of `step2.py`. The frame of `parrots` is gone: `owls` lies in the same 48 bytes. Nothing was erased, only overwritten. That's why an unused place can hold an old value.
- **The return address** is the place in the program at which the caller goes on. Two frames have the same one, because both were called from the same line. What tells them apart is where they lie. The address stands there plainly, because nothing in this `arm64` program signs it. In a program built for `arm64e`, Apple's variant with pointer authentication, its upper bits would hold a signature.
- **The fifth word** points to the same word one frame up: `0x16fdff680`, then `0x16fdff6b0`, then `0x16fdff6d0`. A debugger follows this chain to print who called whom.
- **calc**: the frames begin at `...630`, `...660` and `...690`. The distance is `0x30` = 48 each time.

**With optimization it's 32 bytes.** The compiler keeps `total` and `c` in registers and stores only what the next call would destroy. The first instructions of `count` with `-O2`, for the two common processor families:

```text
arm64                                               x86-64
stp  x20, x19, [sp, #-0x20]!    make 32 bytes,      (callq has stored the return address)
                                save 2 registers    pushq %rbp    older frame
stp  x29, x30, [sp, #0x10]      older frame,        pushq %r14    register
                                return address      pushq %rbx    register
4 values x 8 bytes = 32                             4 values x 8 bytes = 32
```

One detail surprises everybody who reads such a stack for the first time. The two saved registers are those of the **caller**. The 12 of `birds` now lies in the frame of `owls`, which only promised to put it back before it returns. Which registers have to be saved by whom is fixed by the [calling convention](../../../languages-compilers/compiler-back-end/calling-conventions-abis/README.md).

- **A large local variable makes the frame large.** `char path[4096]` in a function that walks folders costs 4 KiB per level, and 8 MiB hold 2,048 levels instead of 262,144 (**calc**).

![Two old photos of a control desk with rows of switches, lamps and knobs. On its right side stands a clear plastic box with flat rolls of punched tape](./figures/x1-console.jpg)

*Figure 10: The desk of an Electrologica X1, shortly before it was scrapped. The plastic boxes hold programs on punched tape, two ALGOL 60 compilers among them. Photo: PeterFrankfurt at German Wikipedia, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:X1_250675.jpg).*

**Frames weren't always on a stack.** In early programs each function had its variables at one fixed place in memory. In 1960 Edsger Dijkstra described what that forbids: it's "impossible to call in a subroutine while one or more previous activations of the same subroutine have not yet come to an end". Bruno would have one slip for his whole life, and the second question would overwrite the first. His paper puts the variables of each call on a stack, and compares a call and its return with an opening and a closing bracket [[5]](#r5). Keep that picture for [LM-17](#lm-17): a text full of opening brackets is a stack full of frames.

Sources: [[5]](#r5)

<a id="fr-12"></a>
## `FR-12` Calls in Slow Motion
<!-- The Frame |  | Which frames are open at which microsecond while seven real folders are counted -->
The comic of Level 1 again, now with real folders on a disk and a clock. `times.py` counts the zoo 300 times and prints the fastest run, so all folders are already in memory.

![Slow motion in 12 steps. On the left the tree of folders, on the right the open calls with their sums. The pile grows to three, shrinks and grows again, and ends with zoo: 30](./figures/slow-motion.svg)

*Figure 11: Watch the right side. A box is added when a call starts and taken away when it answers, and the sum of the upper one only changes when an answer comes back. Times measured by times.py on an Apple M1 Max.*

| Step | Time (µs) | What happens | Open calls and their sums |
|---:|---:|---|---|
| 1 | 0.0 | `zoo` starts | zoo 0 |
| 2 | 24.0 | `zoo` found `birds` and asks | zoo 0, birds 0 |
| 3 | 47.2 | `birds` asks `parrots` | zoo 0, birds 0, parrots 0 |
| 4 | 78.0 | `parrots` answers 12 | zoo 0, birds 12 |
| 5 | 78.6 | `birds` asks `owls` | zoo 0, birds 12, owls 0 |
| 6 | 104.8 | `owls` answers 5 | zoo 0, birds 17 |
| 7 | 105.3 | `birds` answers 17 | zoo 17 |
| 8 | 105.8 | `zoo` asks `reptiles` | zoo 17, reptiles 0 |
| 9 | 128.4 | `reptiles` asks `tortoises` | zoo 17, reptiles 0, tortoises 0 |
| 10 | 154.3 | `tortoises` has answered 4, now `reptiles` does | zoo 21 |
| 11 | 154.8 | `zoo` asks `goats` | zoo 21, goats 0 |
| 12 | 183.3 | `goats` has answered 9, `zoo` answers 30 | none |

- **The time goes into the folders.** Between the start of a call and its next step lie 20 to 35 µs: the program asks the system for the folder's list. Between an answer and the next question lies about half a microsecond.
- **Between steps 4 and 5** the place of `parrots` is given to `owls`. In C the frame has the same address, as you saw in the bytes.

<a id="fr-13"></a>
## `FR-13` Cost of a Call
<!-- The Frame |  | What a recursive call costs in nanoseconds, against a loop and against real work -->
Is recursion slow? The second half of `times.py` counts the zoo in C, in memory and without any disk. First recursively, then with a list of its own as in [CH-08](#ch-08). Then it runs `fib(40)` without a notebook.

```text
$ python3 times.py
...
recursive                16.3 ns for the zoo,  2.3 ns per folder
stack of our own         14.8 ns for the zoo,  2.1 ns per folder
fib(40) = 102334155: 0.41 s for 331,160,281 calls of the source, 1.2 ns each
```

- **A nanosecond (ns)** is a billionth of a second. Call, return, saving four values and adding take 2.3 ns per folder here. The loop with its own list needs 2.1 ns, because it has to store and fetch the same pointers. Both together are smaller than any difference that you'd notice.
- **Against real work**: a real folder took about 183.3 / 7 = 26 µs. That's more than 10,000 times one call.
- **331 million calls** still take part of a second in C. `fib(50)` makes 40.7 billion, 123 times as many. It's the number of calls that hurts, not the call. (The compiler has put some of the calls into their callers, so the machine makes fewer than the source says.)
- **A return is a jump to an address that's read from memory.** The processor guesses it in advance with a small stack of its own. [Branch Prediction](../../../hardware-silicon/cpu-execution/branch-prediction/README.md) shows what happens if that one is too small.

**calc**: 331,160,281 calls × 1.2 ns ≈ 0.4 s, the measured time.

<a id="lm-14"></a>
## `LM-14` Maximum Recursion Depth
<!-- Depth Limits | Where the pad ends | How deep a function can go: one division, then the measurement -->
How many slips are on the pad? Divide the size of the stack by the size of a frame. Both can be known before the program runs. `depth.py` checks it: it builds zoos in which each keeper has exactly one keeper below, and searches the deepest one that survives, for five sizes of stack.

```text
$ python3 depth.py
stack of the thread       512 KiB     1024 KiB     2048 KiB     4096 KiB     8192 KiB   bytes per level
C -O2                      16,766       33,150       65,918      131,454      262,526         32
C -O0                      11,177       22,099       43,945       87,635      175,017         48
Java, interpreted           2,802        6,443       13,725       28,288       57,416        144
Java, compiled             12,614       28,998       61,766      127,302      258,374         32
Python json.loads           3,468        7,109       14,391       28,954       58,081        144
Python function               994          994          994          994          994          -
C -O2, main thread with 8,176 KiB: 261,537 of 261,632 predicted
```

![Levels reached against the size of the stack, both axes in doubling and tenfold steps. C with optimization and compiled Java lie on the computed line, C without optimization and JSON in Python below it. The row of Python's own functions is flat at just under 1,000](./figures/depth.svg)

*Figure 12: Twice the stack, twice the levels. Only Python's own functions don't care, because something else stops them. Interpreted Java and JSON in Python need the same 144 bytes, so their dots lie on top of each other. Measured by depth.py, the line is stack / 32 bytes.*

- **By hand** (**calc**): 8,192 KiB = 8,388,608 bytes, divided by 32 is 262,144 levels. Reached: 262,526. The thread got a little more memory than it asked for. In the first thread about a hundred frames are missing against the prediction, some 3 KB: the program's arguments, its environment and `main` lie there already. So this number moves a little with the folder and the user that you start it from.
- **The last column** is computed from the growth between the smallest and the largest stack. So whatever is there only once falls out of it. For C it finds exactly the 32 and 48 bytes that you read in the machine code.
- **The same C program without optimization** ends at two thirds of the depth. A test with the debug version can crash on data that the released one survives, never rely on the reverse.
- **Java has two values for one method.** First it interprets the program, with 144 bytes per level. A method that's called often is compiled while the program runs, and then a level takes 32 bytes. At every size Java's compiled code stays about 118 KiB short of the whole stack. Java keeps part of each stack free for its own use, and we didn't take this number apart.

| The same function in another place | Stack | Levels at 32 bytes (**calc**) |
|---|---:|---:|
| First thread on Linux, usual setting | 8 MiB | 262,144 |
| Thread in Rust [[4]](#r4) | 2 MiB | 65,536 |
| New thread on macOS | 512 KiB | 16,384 |
| Thread with musl, the C library of Alpine Linux [[6]](#r6) | 128 KiB | 4,096 |

**So a program can work on your computer and crash in a small container**, with the same data. The pad there is 64 times thinner.

Sources: [[4]](#r4)[[6]](#r6)

<a id="lm-15"></a>
## `LM-15` Guard Page & Stack Clash
<!-- Depth Limits |  | How the computer notices that the stack is full, and when it doesn't -->
Who notices that the pad is empty? In C nobody counts. Memory is given out in **pages** of 4 KiB, or 16 KiB on this Mac, and behind the end of the stack lies one that nobody may touch: the **guard page**. The first write into it stops the program. Linux and macOS call this signal `SIGSEGV`. On macOS it's `SIGBUS` if the stack belongs to any thread but the first (tried six times each on macOS 27.3). The program can't say anything more: no message, no line in its own log. Look outside of it. The shell says `segmentation fault`, Linux on x86-64 makes a note in the log of its kernel (`dmesg`), on arm64 only if somebody switched that on [[48]](#r48), and macOS usually saves a crash report in `~/Library/Logs/DiagnosticReports`. The one from macOS is worth opening. All 37 that the programs of this page left on LAB-MAC show the region **Stack Guard**, the function that repeats and its depth, and 17 of them say it in words: "Thread stack size exceeded due to excessive recursion". Linux says less: an address and the name of the program. There, thousands of equal frames in a debugger give it away.

![Two stacks that grow downward. On the left small frames reach the guard page and the program ends. On the right one frame of 64 KB reaches over the guard page into other data, which gets overwritten](./figures/guard.svg)

*Figure 13: The guard works only if somebody steps on it. A frame larger than the guard can step over it.*

In June 2017 the security company Qualys showed that the right side of the picture happens in real programs, and called it Stack Clash. One of its examples needs recursion. The program `sudo` searched the folder `/dev/shm` for its terminal, one call per subfolder, with a frame of 4 KB for the path. Everybody may create folders there, so a user decided how deep it went. That moved the stack close to its end, while the names of the folders filled the memory next to it. A single jump of 64 KB in another function then passed the guard, which was one page of 4 KB, and landed in that memory. On 32-bit Debian, Ubuntu and CentOS this made an ordinary user the administrator [[7]](#r7).

| Cure | What it does | What it doesn't do |
|---|---|---|
| Larger distance: Linux now keeps 256 pages free below the first stack [[8]](#r8), 256 × 4 KiB = 1 MiB (**calc**) | Most jumps land in it | A frame of more than 1 MiB still passes |
| The compiler touches each page of a large frame in order (`-fstack-clash-protection` in GCC [[47]](#r47)) | No jump can pass, even over one page | Only helps programs that were compiled with it, and not on every processor in full |
| No recursion over folders that a stranger can create | The stranger can't move the stack | Large frames elsewhere stay |

What the guard protects is the other data. It doesn't protect the program itself: that one is dead. [Stack vs Heap](../../../operating-systems-virtualization/memory-management/stack-vs-heap/README.md) goes further.

Sources: [[7]](#r7)[[8]](#r8)[[47]](#r47)[[48]](#r48)

<a id="lm-16"></a>
## `LM-16` Limits of Each Language
<!-- Depth Limits |  | How deep C, Java, JavaScript, Python and SQL go here, and what they say at the end -->
A dead program without a word is a bad answer. So most languages count or measure for themselves and stop earlier, with an error of their own. `stops.py` drives each one over the edge, in a process of its own that gets 20 seconds at most.

```text
$ python3 stops.py
deepest level that works            levels   one level more
C, clang -O2                       261,537   killed by SIGSEGV, prints nothing
Java 26, first run                  41,865   java.lang.StackOverflowError
JavaScript, Node.js 26              10,428   RangeError: Maximum call stack size exceeded
JavaScript, Node.js 26, JSON.parse         -   1,000,000 levels of JSON: no error
JavaScript, Safari                  53,232   RangeError: Maximum call stack size exceeded.
JavaScript, Safari, JSON.parse           -   1,000,000 levels of JSON: no error
Python, own functions                  995   RecursionError: maximum recursion depth exceeded
Python, json.loads                 116,235   RecursionError: Stack overflow (used 16352 kB) while decoding a JSON array from a unicode string
SQL, SQLite, 1+1+1+...                 999   Parse error near line 1: Expression tree is too large (maximum depth 1000)
SQL, SQLite, json()                    800   Error near line 1: malformed JSON
SQL, SQLite, with recursive              -   1,000,000 rounds: no error
...
```

These are the values of one run on one computer. SQLite's numbers are counters and never change, those of C and JavaScript move by some frames. Java's first run ended anywhere from 17,640 to 99,377 levels in six of our runs, depending on the moment at which its compiler steps in.

**Python has two pads.** A Python function that calls a Python function gets its frame in memory that Python manages itself. Since version 3.11 such a call takes no room on the thread's stack [[9]](#r9). There the limit is a plain counter, 1,000 by default, and you can change it with `sys.setrecursionlimit`. The reader for JSON is written in C and calls itself, so it uses the real stack:

| CPython | Python functions | Parts written in C |
|---|---|---|
| up to 3.11 | counter, 1,000 | the same counter |
| 3.12 and 3.13 | counter, 1,000. It "applies only to Python code" [[10]](#r10) | a second counter that's fixed when Python is built. In 3.13.9 a release build allows 10,000 on Linux and macOS, 3,000 on Windows (1,000 on Arm) and Android, 800 on s390x [[44]](#r44). Release 3.12.0 had 1,500 [[45]](#r45), and 3.12.12 has the 10,000 too [[51]](#r51) |
| 3.14 | counter, 1,000 | compares the end of the stack with the present address [[11]](#r11) |

**By hand** (**calc**): the message says 16,352 KiB. CPython stops two margins of 16 KiB before the end [[12]](#r12), so this stack has 16,352 + 32 = 16,384 KiB = 16 MiB. And 16,352 × 1,024 / 116,235 = 144 bytes per bracket. In a thread with 512 KiB the same call ended after 3,468 levels ([LM-14](#lm-14)). So "Python stops at 1,000" is true for your functions and false for `json.loads`, whose limit depends on the thread it runs in.

**Go moves to a bigger pad.** Each goroutine, Go's small thread, starts with a stack of 2 KiB. At the start of most functions the program compares its stack pointer with a limit. If there's no room, Go reserves twice as much, copies the frames, and corrects each pointer that points into the old stack [[13]](#r13). It's the trick of the [dynamic array](../../linear-structures/arrays-dynamic-arrays/README.md). The end comes at 1,000,000,000 bytes [[14]](#r14). 2 KiB doubled 18 times are 512 MiB, and the next doubling would be too much. So there's room for 536,870,912 / 32 = 16.8 million frames of 32 bytes (**calc**). After that the whole program ends, and Go's `recover` can't stop it.

- **Raising a limit** only moves the edge. With 1,000,000 as Python's limit, 100,000 levels work in 3.14 and kill 3.9: [BY-24](#by-24).
- **An error in the language isn't a safe place.** It can come at any line, also in the middle of a change to your data, and in [RC-21](#rc-21) it didn't come at all.

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[44]](#r44)[[45]](#r45)[[51]](#r51)

<a id="lm-17"></a>
## `LM-17` Nesting Limits
<!-- Depth Limits |  | What to do when a stranger chooses the depth: limits of real parsers, and how to set yours -->
In Tim's zoo nobody meant harm. On the internet somebody sends you a zoo with 100,000 levels on purpose. **JSON** is a common way to write data as text, with lists in square brackets that may contain lists. A program that reads it (a **parser**) usually calls itself at each opening bracket. The attack is a file that consists of nothing else:

```text
5b 5b 5b 5b 5b 5b 5b 5b ...        [[[[[[[[...        1 byte per level for the sender, 144 bytes of stack for CPython's parser
```

**calc**: a stack of 8 MiB is full after 8,388,608 / 144 = 58,254 brackets. That's a message of 58 KB, smaller than most photos. A thread with 512 KiB needs only 3,641. A limit on the **size** of a message doesn't help, only one on the depth:

| Parser | Deepest level | What happens then |
|---|---:|---|
| serde_json 1.0.145, Rust [[15]](#r15) | 127, the 128th is refused | error |
| Jackson 3.0, Java [[16]](#r16) | 500 | `StreamConstraintsException` |
| PHP 8.5, `json_decode` [[17]](#r17) | 512, can be changed per call | returns null and an error code |
| SQLite of macOS 27.3 | 800, measured | `malformed JSON` |
| Go 1.27, `encoding/json` [[18]](#r18) | 10,000 | error |
| PostgreSQL 17, `json` [[19]](#r19) | 21,788, measured. The limit is 2 MB of stack, `max_stack_depth` | `stack depth limit exceeded`, and the connection lives on |
| CPython 3.14, `json` | 3,468 or 116,235, measured | `RecursionError` |
| Node.js 26 and Safari, `JSON.parse` | none found up to 1,000,000 | |

The last row isn't good news. Whatever walks through the finished data next is probably recursive again: printing, comparing, copying.

**When nobody set a limit**: BIND answers a large part of the internet's questions for addresses. In September 2023 its makers announced CVE-2023-3341. A message to its control channel was read by functions that call themselves, and "recursion depth is only limited by the maximum accepted packet size". On systems with a small enough stack the server ended. No password was needed, because a message is read completely before anybody checks who sent it [[20]](#r20). Jackson had no limit either before version 2.15.0, and ended in a `StackOverflowError` (CVE-2025-52999) [[21]](#r21).

**How to set yours**:

1. Find the smallest stack on which the code ever runs, and the bytes per level.
2. Limit × bytes per level has to stay far below it. 1,000 levels × 144 bytes = 144,000 bytes (**calc**). That's 2 % of 8 MiB, 27 % of 512 KiB, and more than the 131,072 bytes of a musl thread.
3. Count on the way **in**. A check that walks through the finished data comes too late.
4. Refuse with an ordinary error. Real data is seldom deeper than some dozen levels (**typ**), but generated files can be.

**The same rule between services.** Service A can call B, and B calls A again: a recursion without a common stack, so no stack ever overflows. It only ends if the message carries its own depth. Amazon's Lambda does that: if a function is called approximately 16 times in the same chain of requests, the next call is stopped. It sees the chain only through some services. A loop that goes through the database DynamoDB isn't found [[22]](#r22).

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)

<a id="lf-18"></a>
## `LF-18` Tail Calls & Trampolines
<!-- Fewer Frames | Recursion without a growing stack | Which compilers and languages turn a last call into a jump, and which never do -->
Suppose Bruno had nothing to add. Nadia asks him, and he only passes the question on to Pia. Why should he wait? He could say "Pia, call Nadia directly" and throw away his slip. A call that's the very last act of a function is a **tail call**, and its frame can be given up before the call instead of after it.

`return count(part)` is one. `return 1 + count(part)` isn't, because the 1 is still to be added. For `tail.c`, clang writes this for arm64:

```text
return walk(n - 1, sum * 31 + n);

clang -O0      bl    walk             "branch with link": call, then come back here. One frame per level
               ldp   x29, x30, ...
               ret
clang -O2      sub   x0, x0, #1       the next n
               ...                    the next sum
               b.ne  back to the top  no call at all: a loop
```

The second part of `stops.py` makes 10,000,000 such calls in each language:

```text
$ python3 stops.py
...
10,000,000 calls, each the last act of the one before
C, clang -O0                    killed by SIGSEGV
C, clang -O2                    finished
C, GCC 16 -O0                   killed by SIGSEGV
C, GCC 16 -O2                   finished
Java 26                         java.lang.StackOverflowError
JavaScript, Node.js 26          RangeError: Maximum call stack size exceeded
JavaScript, Safari              finished
Python 3.14                     RecursionError: maximum recursion depth exceeded
```

| Language | Does a tail call cost a frame? | Who says so |
|---|---|---|
| Scheme | No. Every implementation "must be properly tail-recursive" | the standard [[23]](#r23) |
| Lua | No. "There is no limit on the number of nested tail calls" | the manual [[24]](#r24) |
| JavaScript | No in strict mode, says the standard since 2015 [[25]](#r25). Safari does it [[26]](#r26). V8, the engine of Chrome and Node.js, built it and didn't ship it [[27]](#r27) | measured above |
| C with GCC | Not with `-O2`, `-O3` or `-Os` (`-foptimize-sibling-calls`) | the manual [[28]](#r28). That's an optimization and no promise. Since GCC 15 the mark `musttail` makes it one [[49]](#r49) |
| C and C++ with clang | Not with `-O2`, as measured above. With `[[clang::musttail]]` it's a promise, even without optimization: what can't be done is an error | the manual [[29]](#r29) |
| Kotlin | Not in a function marked `tailrec` that calls itself last | the manual [[30]](#r30) |
| Scala | `@tailrec` makes it an error if the compiler can't turn the method into a loop | the manual [[31]](#r31) |
| Rust | Only with the keyword `become`, which is `exp` and "currently incomplete" | nightly documentation [[32]](#r32) |
| Java | Yes, in Java 26 | only measured, above |
| Python | Yes. "Currently not implemented in CPython" [[33]](#r33) | its inventor refused it in 2009: it's "incompatible with nice stack traces" [[34]](#r34) |

That's also the price. A frame that's gone is missing in the error message, and you no longer see who called whom.

- **Don't build safety on an optimization.** The C program above survives with `-O2` and dies with `-O0`. If the depth matters, write the loop or use the word that makes it a promise.
- **Something may still be left to do.** In C++ a local object that has to be cleaned up, in Go a `defer`: both run after the call, though the call is written last.
- CPython 3.14 has a "tail call interpreter". That's about C functions inside Python. Your Python functions keep their frames [[33]](#r33).

**A trampoline** does the same by hand, in any language. The function doesn't call, it **returns** the next call as a value, and a loop outside carries it out. Nobody is ever waiting, so the stack stays flat. `step7.py` counts the zoo like that:

```python
def walk(todo, total):                  # todo: (next place, the rest), like slips pinned to each other
    if todo is None:
        return total
    place, rest = todo
    if isinstance(place, int):
        return lambda: walk(rest, total + place)
    for part in place.values():
        rest = (part, rest)
    return lambda: walk(rest, total)    # not the call itself, only a note: "call this next"

def trampoline(step):
    jumps = 0
    while callable(step):
        step, jumps = step(), jumps + 1
    return step, jumps
```

```text
$ python3 step7.py
the zoo          (animals, steps): (30, 7)
100,000 levels   (animals, steps): (1, 100000)
```

The slips didn't disappear. They now travel along as an argument, pinned to each other, and each step makes a new small function. So a trampoline is slower than the list of [CH-08](#ch-08). It's worth it in languages in which everything is a function and nothing is a loop.

**calc**: the zoo needs 7 steps, one per folder, as many as it had calls.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)[[27]](#r27)[[28]](#r28)[[29]](#r29)[[30]](#r30)[[31]](#r31)[[32]](#r32)[[33]](#r33)[[34]](#r34)[[49]](#r49)

<a id="lf-19"></a>
## `LF-19` Recursive Queries in SQL
<!-- Fewer Frames |  | How a database asks "and who works for them?" without a stack, and what ends the loop -->
**SQL** is the language in which databases are asked, and a database keeps its data in tables. The zoo as a table has one row per person, with the number of the boss. Who works for Nadia, on all levels? In SQL that's a query that uses its own result, `with recursive`:

```sql
with recursive team as (
    select id, name, 1 as level from person where name = 'Nadia'            -- the start
  union all
    select p.id, p.name, t.level + 1 from person p join team t on p.boss = t.id   -- everybody whose boss was found last
)
select * from team;
```

In spite of its name this is a loop. The second part runs again and again on the rows that the last round found, and it ends when a round finds nothing. For the zoo:

| Round | Found | Rows in all |
|---:|---|---:|
| start | Nadia | 1 |
| 1 | Bruno, Rosa, Greta | 4 |
| 2 | Pia, Otto, Tim | 7 |
| 3 | nobody: the end | 7 |

It goes through the zoo level by level, and no call waits. SQLite made 1,000,000 rounds above without complaint. What a recursive query can't survive is Tim's question. If somebody enters Tim as Nadia's boss, round 3 finds Nadia again, and it never ends. `limits.sql` runs that in PostgreSQL 17, with a time limit:

```text
Tim is Nadia's boss, plain query, stopped after 500 ms:
ERROR:  canceling statement due to statement timeout

... cycle id set again using path select name, again, path from team;
 name  | again |       path
-------+-------+-------------------
 Nadia | f     | {(1)}
 Bruno | f     | {(1),(2)}
 Rosa  | f     | {(1),(3)}
 Greta | f     | {(1),(4)}
 Pia   | f     | {(1),(2),(5)}
 Otto  | f     | {(1),(2),(6)}
 Tim   | f     | {(1),(3),(7)}
 Nadia | t     | {(1),(3),(7),(1)}         1 is in the path already: marked, not followed
```

- **`cycle id set again using path`** carries the list of names that travels along: each row holds the way that led to it. The row that closes the circle is marked and not followed. It's a part of the SQL standard that PostgreSQL has had since version 14 [[35]](#r35)[[46]](#r46). Where a database doesn't have it, carry the path in a column of your own and test it.
- **`union` instead of `union all`** drops rows that were there before, and ends here too, with 7 rows. But as soon as `level` is one of the columns, every round looks new, and the loop runs on.
- **Set `statement_timeout`** for queries over data that others can edit. It's the pad with a fixed number of slips.

Sources: [[35]](#r35)[[46]](#r46)

<a id="rc-20"></a>
## `RC-20` bunny.net, June 2021
<!-- Real Cases | What really happened | One damaged file, a stack overflow, and 750,000 websites affected -->
**What people saw.** bunny.net delivers websites from servers all over the world. On June 22, 2021 it had a "2+ hour near system-wide outage". It lost over 60 % of its traffic, and over 750,000 websites were affected [[36]](#r36).

**What happened inside.** Its DNS servers, which tell a browser the address of a website, regularly loaded a file that helps them choose the best server. They read it with a library called BinaryPack. bunny.net had thought of a broken file: the servers were built to ignore any error and to work without the data.

| Time (UTC) | Event |
|---|---|
| 8:25 | An update meant to make the file smaller uploads a damaged one. BinaryPack ends "with a stack overflow exception, bypassing any exception handling and just exiting the process". Within minutes nearly 100 DNS servers are down |
| 8:35 | The servers restart, load the same file and die again. The update has been taken back, but the repaired file would have to come through bunny.net's own network, and that's down too |
| 8:45 | An update by hand switches the loading off. Now damaged databases of places send all visitors to Madrid, one of the smallest locations |
| 9:40 | They decide to send everybody to Frankfurt instead, the biggest region. The first traffic comes back |
| 10:15 to 10:45 | All files move to another company's storage. The first try carries a wrong database, the second one works |
| 11:00 | Stable, in recovery mode |

**The cause.** BinaryPack is a library for .NET [[37]](#r37). For .NET, Microsoft's manual says it plainly: you can't catch a `StackOverflowException` with a `try`/`catch` block, and the process is ended. It advises a counter or a condition that ends the recursion [[38]](#r38). So the rule "ignore every error" had a hole that nobody saw, because this error isn't handed to the program. How the damaged file made the stack overflow isn't public: bunny.net's report doesn't say it. Deep nesting is one possible way, a wrong size in the file that asks for a huge piece of the stack is another.

**What was changed.** The report announced that BinaryPack would be phased out, that the DNS servers would keep local copies of all backup data, and that the company's internal interfaces would move to an independent service. It names the price: while that service is down, they can't update, but when their own system is down, they can react. Updates already went to a few servers first, as a rule. This one caught them off guard, because the part that failed wasn't thought to be critical.

**What to take along**: a file from outside could fill the stack. If deep nesting was the way, a limit on the depth would have made it an ordinary error, one that the servers could ignore. Against every way helps a process of its own for reading the file: then only that one dies. And test your protection with the error that really comes: a file that's too deep, not only one that's too short.

In the zoo: one letter with a senseless question arrives, and the person who opens it doesn't answer "I don't understand" but faints. The substitute opens the same letter.

```mermaid
flowchart LR
    A["DNS server starts"] --> B["loads the file"]
    B --> C["stack overflow,<br/>process ends"]
    C --> D["automatic restart"]
    D --> A
    E["repaired file"] -. "needs a working<br/>DNS to arrive" .-> B
```

*Figure 14: Restarting is a cure for errors that pass by. Here it repeats the error, and the repair needs what is broken.*

Sources: [[36]](#r36)[[37]](#r37)[[38]](#r38)

<a id="rc-21"></a>
## `RC-21` Node.js, January 2026
<!-- Real Cases |  | The error that everybody caught, until a second function lay on top of the stack -->
**What people saw.** Programs for Node.js often go through JSON recursively and rely on the error at the end: `RangeError: Maximum call stack size exceeded`. They catch it, answer with an error and go on. The Node.js project reported in January 2026 that under one condition this fails. The whole server ends with exit code 7, and the `catch` never runs. Its example is a message with 50,000 opening brackets [[39]](#r39).

**What happened inside.** `async_hooks` is a part of Node.js with which a tool can follow a request through a program. If it's switched on, Node.js calls a function of the tool whenever the program creates certain objects, a promise for example. Some monitoring tools switch it on themselves, in every version. React, Next.js and other tools switched it on without knowing, through a part called `AsyncLocalStorage`, but only before Node.js 24. This function, the hook, uses the same stack:

```text
recursive()            your code
  new Promise()
    hook of the tool   errors in here are fatal: end the process
recursive()            your code
  new Promise()
    hook of the tool   <- the stack is full HERE, so your error counts as an error of the hook
```

**The cause** was the rule "an error in a hook ends the process", meant for errors of the hook itself. The overflow came from the user's recursion. It only happened to become visible while the hook was on top.

**What was changed.** Since the versions 20.20.0, 22.22.0, 24.13.0 and 25.3.0 of January 13, 2026, Node.js recognizes a stack overflow in this place and hands it back to the user's code. The project calls that a mitigation and not a solution: that a program survives a full stack at all is "an unspecified behavior", which nobody should rely on for safety. It advises limiting the depth. The report names no attack that really took place [[39]](#r39).

In the zoo: the pad runs out for everybody, whoever takes the last slip. This time it was the visitor who only wanted to take notes, and for visitors the rule said: close the zoo.

Sources: [[39]](#r39)

<a id="rc-22"></a>
## `RC-22` Milkie Way, March 2020
<!-- Real Cases |  | A function in the cloud that called itself, and a bill of 72,000 dollars in hours -->
**What people saw.** The founder of a small company and the team tested a program, with a budget set to $7. A few hours later the bill said about $5,000, twenty minutes after that $25,000, and at the end a little less than $72,000 [[40]](#r40).

**What happened inside.** The program read a web page, stored the result in a database, and sent each link that it found as a new request to **itself**. Many copies of it ran at the same time, each on its own machine. So there was no common stack that could overflow. It was Tim's circle with a new telephone line for every question.

**The cause** in the words of the report: "there was no break statement", and "if there's a back link to the previous page, the Cloud Run service will be stuck in infinite recursion". One page has many links, so the calls also multiplied. The platform was allowed to start up to 1,000 copies, the preset value [[41]](#r41).

**By hand** (**calc**): the report counts 116 billion reads of the database, at $0.06 for 100,000. 116,000,000,000 / 100,000 × 0.06 = $69,600, nearly the whole bill. One sentence doesn't fit: the reads are said to have taken "less than an hour", but the peak was "about one billion reads per minute", and at that rate 116 billion need at least 116 minutes.

**What would have helped**, compared by what it stops:

| Cure | Stops | Doesn't stop |
|---|---|---|
| A list of the pages seen so far | circles, and the same page twice | a web without end: every page has new links |
| A number in the request, one larger at each step, refused above 5, for example | everything after 5 steps | many calls within 5 steps |
| At most 2 copies instead of 1,000 | nothing, but it makes everything 500 times slower. The authors compute $144 instead of $72,000 | the loop itself |
| A budget with a warning | nothing. The $7 were one | |

In the end Google "let go of our bill as a one time gesture" [[41]](#r41).

In the zoo: every keeper who's asked hires a new keeper for each question. Nobody runs out of slips, because everybody brings their own pad. What runs out is the money.

Sources: [[40]](#r40)[[41]](#r41)

# Build your own
You've met the pieces in Level 2. Now build them in order, in Python 3.9 or later with nothing to install. All files lie in one folder, and each one imports the ones before it.

<a id="by-23"></a>
## `BY-23` Folder Counter in Seven Steps
<!-- Build Your Own | Type it, run it | From 11 lines to a counter that a circle can't trap -->
**Step 1, the two rules.** `step1.py` is the whole program of [WR-05](#wr-05). Type it from there, run it, and get `30 animals`.

**Step 2, look at the slips.** Python doesn't show its frames easily, so the function keeps a copy: a slip goes on the list when a call starts, and off when it answers. Its output is in [WR-06](#wr-06).

```python
# The same count, and after each event the slips of everybody who waits. python3 step2.py
from step1 import ZOO

slips = []                              # a copy for our eyes: Python keeps the real ones itself
calls = most = 0

def count(place, name):
    global calls, most
    slips.append([name, 0])             # [who is asked, sum so far]
    calls += 1
    most = max(most, len(slips))
    show("asks" if isinstance(place, dict) else "counts")
    if isinstance(place, int):
        slips[-1][1] = place
    else:
        for part, inner in place.items():
            answer = count(inner, part)
            slips[-1][1] += answer
    answer = slips[-1][1]
    show(f"answers {answer}")
    slips.pop()                         # the slip goes into the bin
    return answer

def show(what):
    print(f"{slips[-1][0]:<9} {what:<11}", " > ".join(f"{name} {total}" for name, total in slips))

if __name__ == "__main__":
    print("who       does        slips on the desks, with the sum so far")
    count(ZOO, "zoo")
    print(calls, "calls, at most", most, "slips at once")
    assert (calls, most) == (7, 3)
```

**Step 3, find your own limit.** `chain(5)` is a zoo in which each person has exactly one person below, five levels deep. The program halves the distance between a depth that works and one that doesn't, until they're neighbors.

```python
# How deep can it go? A chain in which each person asks only the next one. python3 step3.py
import sys
from step1 import count

def chain(levels):                      # chain(3) = {"next": {"next": 1}}: three calls deep
    place = 1
    for _ in range(levels - 1):
        place = {"next": place}
    return place

def works(place, answer):
    try:
        return count(place) == answer
    except RecursionError:
        return False

if __name__ == "__main__":
    low, high = 1, 5000                 # low works, high doesn't: halve the distance
    while high - low > 1:
        middle = (low + high) // 2
        low, high = (middle, high) if works(chain(middle), 1) else (low, middle)
    print("limit", sys.getrecursionlimit(), "- deepest chain that works:", low)
    try:
        count(chain(low + 1))
    except RecursionError as error:
        print("one more:", type(error).__name__ + ":", error)
```

```text
$ python3 step3.py
limit 1000 - deepest chain that works: 997
```

The limit is 1,000, but a few of them aren't ours: the main program and `works` are open calls too. Another version of Python can print a number that differs by one or two.

**Step 4, a list of your own.** The function `count_loop` is in [CH-08](#ch-08), with its output. Around it stand these lines:

```python
# The same count without recursion: the open work lies in a list of our own. python3 step4.py
from step1 import ZOO
from step3 import chain, works
```

```python
if __name__ == "__main__":
    deep, wide = chain(100_000), {number: 1 for number in range(100_000)}
    print("                  recursive   loop: (animals, longest list)")
    print("the zoo          ", f"{works(ZOO, 30)!s:11}", count_loop(ZOO))
    print("100,000 levels   ", f"{works(deep, 1)!s:11}", count_loop(deep))
    print("100,000 keepers  ", f"{works(wide, 100_000)!s:11}", count_loop(wide))
```

**Step 5, a notebook.** Two functions for the same row of numbers. Both also return how many calls they needed. The output is in [WR-07](#wr-07).

```python
# The same question again and again: count the calls of fib, and remember the answers. python3 step5.py
def fib(n):                             # returns (answer, calls)
    if n < 2:
        return n, 1
    a, calls_a = fib(n - 1)
    b, calls_b = fib(n - 2)
    return a + b, 1 + calls_a + calls_b

def fib_memo(n, known):                 # known: a notebook with the answers so far
    if n in known:
        return known[n], 1
    if n < 2:
        return n, 1
    a, calls_a = fib_memo(n - 1, known)
    b, calls_b = fib_memo(n - 2, known)
    known[n] = a + b
    return known[n], 1 + calls_a + calls_b

if __name__ == "__main__":
    F = [0, 1]
    while len(F) < 60:
        F.append(F[-1] + F[-2])
    print(" n         fib(n)          calls  calls with a notebook")
    for n in (5, 10, 20, 25, 40, 50):
        answer, few = fib_memo(n, {})
        calls = 2 * F[n + 1] - 1        # the formula, checked by counting where that's quick
        assert n > 25 or fib(n) == (answer, calls)
        assert few == 2 * n - 1
        print(f"{n:2} {answer:14,} {calls:14,} {few:22}")
```

**Step 6, real folders.** The same count for your disk, with the list of those who wait. `count_safe` is in [CH-09](#ch-09). Before it stands the plain `count`, after it the part that builds the zoo in a temporary folder and adds Tim's link:

```python
# Real folders, and a link that leads back up. python3 step6.py, or python3 step6.py FOLDER for one of yours
import os, sys, tempfile
from step1 import ZOO

def count(folder):
    total = 0
    for entry in os.scandir(folder):
        total += count(entry.path) if entry.is_dir() else 1
    return total
```

```python
def build(place, path):                 # the zoo as folders, one empty file per animal
    os.mkdir(path)
    if isinstance(place, int):
        for number in range(place):
            open(os.path.join(path, f"{number + 1}.jpg"), "w").close()
    else:
        for name, inner in place.items():
            build(inner, os.path.join(path, name))

if __name__ == "__main__":
    if sys.argv[1:]:
        sys.exit(print(count_safe(sys.argv[1]), "files"))
    with tempfile.TemporaryDirectory() as home:
        zoo = os.path.join(os.path.realpath(home), "zoo")
        build(ZOO, zoo)
        print("without a link:", count(zoo), "photos")
        os.symlink(zoo, os.path.join(zoo, "reptiles", "tortoises", "all"))
        print("with the link zoo/reptiles/tortoises/all -> zoo")
        try:
            print("count:", count(zoo))
        except (OSError, RecursionError) as error:
            path = getattr(error, "filename", "") or ""
            print("count:", type(error).__name__, getattr(error, "strerror", error), "- the path has", path.count("/all"), "times /all")
        print("count_safe:", count_safe(zoo), "photos")
        print("os.walk with followlinks=True:", sum(len(files) for _, _, files in os.walk(zoo, followlinks=True)), "photos")
```

Now try it on a folder of your own: `python3 step6.py ~/Documents` prints the number of files. It still stops with an error at a folder that you may not read, at a link that points to itself, and at a path that's too long for the system. A tool for others would catch `OSError` for each folder and **report** what it left out. Otherwise its number is wrong without a word, like that of `os.walk`.

**Step 7, no waiting at all.** The trampoline of [LF-18](#lf-18) is `step7.py`. These lines start it:

```python
# Every call is the last act of the one before, and a loop outside makes the calls: a trampoline. python3 step7.py
from step1 import ZOO
from step3 import chain
```

```python
if __name__ == "__main__":
    print("the zoo          (animals, steps):", trampoline(walk((ZOO, None), 0)))
    print("100,000 levels   (animals, steps):", trampoline(walk((chain(100_000), None), 0)))
```

**calc**: steps 3, 4 and 7 meet the same chain. The recursion ends just below 1,000 levels, the list and the trampoline do 100,000.

<a id="by-24"></a>
## `BY-24` Break It & Measure It
<!-- Build Your Own |  | Crash Python for real, and see which message you no longer get -->
Many answers on the internet say: if you get a `RecursionError`, raise the limit. Do it, but in a second program that may die:

```python
# Break it: raise Python's limit and ask for 100,000 levels, in a program of its own, because it may die. python3 deep.py
import subprocess, sys

TRY = """import sys; sys.setrecursionlimit(1_000_000)
from step1 import count
from step3 import chain
print(count(chain(100_000)), "animal, 100,000 levels deep")"""

if __name__ == "__main__":
    child = subprocess.run([sys.executable, "-c", TRY], capture_output=True, text=True, timeout=60)
    print("Python", sys.version.split()[0])
    print(child.stdout.strip() or "no answer and no error message:", end=" ")
    print("ended normally" if child.returncode == 0 else f"ended by signal {-child.returncode}")
```

```text
$ python3 deep.py
Python 3.9.6
no answer and no error message: ended by signal 11
```

That's Python 3.9.6, which macOS ships. The program was ended by the system from outside: signal 11 is `SIGSEGV`, what a program gets when it writes into the guard page of [LM-15](#lm-15). There's no `RecursionError`, no line number, nothing to catch. (On a Mac a window may tell you that Python quit unexpectedly. That's this crash, and you can close it.) With Python 3.14.7 the same file prints `1 animal, 100,000 levels deep` and ends normally, because since 3.11 the frames of Python functions no longer lie on the thread's stack ([LM-16](#lm-16)). The limit was never an annoyance. It was the only thing between the program and the guard page.

More to try:

- **Take away the base case** in `step1.py`: delete the two lines with `isinstance`. Now the parrots are asked for their parts, and Python answers `AttributeError: 'int' object has no attribute 'values'`. Luck: the wrong question fails at once instead of going on forever.
- **Measure.** `python3 depth.py` and `python3 stops.py` print the tables of Level 3 for your computer. They need a C compiler and Java, `stops.py` also Node.js, and they look for macOS paths. `times.py` prints the times of the slow motion, `frame.py` the bytes of the frames, and `limits.sql` runs with `psql`.

**calc**: 100,000 levels in 8,176 KiB would leave 8,372,224 / 100,000 = 83 bytes per level. Python 3.9 needs far more than that for a call.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Four problems from easy to hard, with complete answers -->
**1. How many levels?** Write `levels(place)`. A keeper is 1 level, the zoo has 3. What should an empty folder say?

<details><summary>Answer</summary>

One more than the deepest part. An empty folder has no parts, and `max` of nothing is an error, so it gets a default: 0, and the folder itself makes 1.

```python
from step1 import ZOO
from step3 import chain

def levels(place):
    if isinstance(place, int):
        return 1
    return 1 + max((levels(part) for part in place.values()), default=0)

print(levels(ZOO), levels(chain(50)), levels({}))
```

```text
3 50 1
```
</details>

**2. A limit.** Change `count` so that it refuses a zoo with more than 100 levels, with an ordinary `ValueError`. At which level is the error raised for `chain(101)`?

<details><summary>Answer</summary>

The level travels along as an argument, like the names in Level 1. `chain(100)` still works, and `chain(101)` is refused in the call at level 101, before it asks anybody.

```python
from step1 import ZOO
from step3 import chain

def count(place, level=1, most=100):
    if level > most:
        raise ValueError(f"more than {most} levels")
    if isinstance(place, int):
        return place
    return sum(count(part, level + 1, most) for part in place.values())

print(count(ZOO), count(chain(100)))
try:
    count(chain(101))
except ValueError as error:
    print("refused:", error)
```

```text
30 1
refused: more than 100 levels
```
</details>

**3. The parts first.** Print each folder with its total, and every folder **after** its parts, without recursion. It has to survive `chain(100_000)`. Hint: a folder goes on the list twice.

<details><summary>Answer</summary>

The third value on the list is the mark. `False` means "just arrived": put it back with `True`, and its parts on top of it. `True` means "all parts are done": their answers are the last ones in `answers`.

```python
from step1 import ZOO

def totals(name, place):
    todo, answers = [(name, place, False)], []
    while todo:
        name, place, parts_done = todo.pop()
        if isinstance(place, int):
            answers.append(place)
        elif not parts_done:
            todo.append((name, place, True))                    # come back when the parts are done
            todo.extend((n, p, False) for n, p in reversed(list(place.items())))
            continue
        else:
            answers.append(sum(answers.pop() for _ in place))   # one answer per part
        print(name, answers[-1])
    return answers[0]

totals("zoo", ZOO)
```

```text
parrots 12
owls 5
birds 17
tortoises 4
reptiles 4
goats 9
zoo 30
```

For 100,000 levels it works the same. It only prints a lot.
</details>

**4. A gate in front of a parser.** Write `nesting(text, most)`, which says if a JSON text stays within `most` levels, without calling itself. Watch out: a bracket inside a quoted text such as `"[[["` isn't a level, and `\"` inside a text doesn't end it.

<details><summary>Answer</summary>

One counter is enough, because the function only has to know **how many** brackets are open, and not which. It stops at the first one that's too much, so 100,000 brackets cost it 101 steps.

```python
def nesting(text, most):
    level, inside, skip = 0, False, False
    for sign in text:
        if skip:
            skip = False                                        # the sign after a backslash
        elif inside:
            skip, inside = sign == "\\", sign != '"'
        elif sign == '"':
            inside = True
        elif sign in "[{":
            level += 1
            if level > most:
                return False
        elif sign in "]}":
            level -= 1
    return True

print(nesting('[[1, 2]]', 2), nesting('[[[1]]]', 2), nesting('["[[[["]', 2), nesting(r'["\"[[[["]', 2), nesting("[" * 100_000, 100))
```

```text
True False True True False
```

It doesn't check if the text is valid JSON. That's the parser's job, and it's safe now.
</details>

# Reference
Everything that you may want to look up again: the wrong sentences, the sizes, the words and the sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | For looking up | Eight sentences that you'll hear, and what's true -->
| You'll hear | What's true |
|---|---|
| "Recursion is slow." | A call takes about 2 ns ([FR-13](#fr-13)). The same question asked 331 million times is slow |
| "Recursion needs much memory." | It needs one frame per open **level**. A million folders on 20 levels need 640 bytes in C |
| "A loop with my own list always needs less." | With 100,000 keepers under one head the list has 100,000 entries, and the recursion 2 frames ([CH-08](#ch-08)) |
| "Raise the limit, or the stack." | It moves the edge by a factor. A sender adds the same factor in bytes |
| "I'll catch the overflow." | C and Go end the program, .NET too. In Node.js it worked until something else lay on top |
| "Our data is never that deep." | Yours isn't. A stranger's message can be ([LM-17](#lm-17)) |
| "The compiler removes tail calls." | GCC and clang do with `-O2`, but they promise it only for a call marked `musttail`. Java, Python and Node.js don't |
| "A notebook cures deep recursion." | It cures repeated questions. The depth stays the same |

**calc**: 20 levels × 32 bytes = 640 bytes.

<a id="rf-27"></a>
## `RF-27` Stack Size Limits
<!-- Reference |  | Default stacks, levels and the end, side by side -->
| Where | Stack | Levels | At the end |
|---|---:|---:|---|
| Linux, first thread | usually 8 MiB, `ulimit -s` | 262,144 at 32 bytes (**calc**) | `SIGSEGV`, process ends |
| Linux, other threads with glibc [[42]](#r42) | `ulimit -s` too, 2 MiB on x86-64 if that's unlimited | as above | the same |
| musl thread [[6]](#r6) | 128 KiB | 4,096 at 32 bytes (**calc**) | the same |
| macOS, first and other threads | 8,176 and 512 KiB | 261,537 and 16,766, measured | `SIGSEGV`, on other threads `SIGBUS` |
| Rust thread [[4]](#r4) | 2 MiB | 65,536 at 32 bytes (**calc**) | process ends |
| Go 1.27 [[13]](#r13)[[14]](#r14) | 2 KiB, grows up to 1 GB | 16.8 million at 32 bytes (**calc**) | process ends |
| Java 26 on this Mac | 2 MiB, on Linux with x86-64 1 MiB [[50]](#r50) (`-Xss` changes it) | 13,725 interpreted, about 61,800 compiled, measured | `StackOverflowError` |
| Node.js 26 | 984 KiB (`node --v8-options`) | 10,428, measured | `RangeError` |
| CPython 3.14, own functions | not on the stack | 1,000, a counter | `RecursionError` |
| SQLite, formulas [[43]](#r43) | | 1,000, a counter | error, the query ends |
| PostgreSQL 17 [[19]](#r19) | 2 MB allowed | 21,788 levels of JSON, measured | error, the query ends |

**Three formulas**: levels = stack / frame. Calls of a tree = number of its nodes. For `fib(n)`: 2 · fib(n + 1) − 1 calls, with a notebook 2n − 1 (**calc**).

Sources: [[4]](#r4)[[6]](#r6)[[13]](#r13)[[14]](#r14)[[19]](#r19)[[42]](#r42)[[43]](#r43)[[50]](#r50)

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | Every word of this page in one sentence -->
| Word | In one sentence |
|---|---|
| **Base case** | The smallest question, which is answered without a call. |
| **Call stack** | The memory in which the frames of all open calls lie, the newest at the end. |
| **Cycle** | A way that leads back to where it began. |
| **Depth** | The number of calls that are open at the same time. |
| **Explicit stack** | A list in your own program that holds what's still to do. |
| **Frame** | What one open call keeps: return address, saved registers, its variables. |
| **Guard page** | Memory without access behind the end of a stack, so that running over it is noticed. |
| **Inode number** | The number of a file or folder on its disk, the same under every name. |
| **Memoization** | Keeping answers, so that the same question isn't worked out twice. |
| **Mutual recursion** | Two or more functions that call each other in turn. |
| **Parser** | A program part that reads a text and builds the data it describes. |
| **Return address** | The place at which the caller goes on. |
| **Stack overflow** | A call for which no room is left on the stack. |
| **Tail call** | A call that's the last act of its function. |
| **Trampoline** | A loop that carries out calls which functions return as values. |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Linux man-pages, `path_resolution(7)` [link](https://man7.org/linux/man-pages/man7/path_resolution.7.html) | `read` |
| <a id="r2"></a>2 | Apple, XNU, `sys/param.h`, `MAXSYMLINKS` [link](https://raw.githubusercontent.com/apple-oss-distributions/xnu/xnu-11417.101.15/bsd/sys/param.h) | `read` |
| <a id="r3"></a>3 | Python 3.14, `os.walk` [link](https://docs.python.org/3.14/library/os.html) | `read` |
| <a id="r4"></a>4 | Rust 1.100, `std::thread`, Stack size [link](https://doc.rust-lang.org/1.100.0/std/thread/index.html) | `read` |
| <a id="r5"></a>5 | E. W. Dijkstra, "Recursive Programming", Numerische Mathematik 2, 1960 [link](https://ir.cwi.nl/pub/9253/9253D.pdf) | `read` |
| <a id="r6"></a>6 | musl wiki, "Functional differences from glibc", Thread stack size [link](https://wiki.musl-libc.org/functional-differences-from-glibc.html) | `read` |
| <a id="r7"></a>7 | Qualys, "The Stack Clash", June 2017 [link](https://www.qualys.com/2017/06/19/stack-clash/stack-clash.txt) | `read` |
| <a id="r8"></a>8 | Linux kernel parameters, `stack_guard_gap` [link](https://docs.kernel.org/admin-guide/kernel-parameters.html) | `read` |
| <a id="r9"></a>9 | "What's New In Python 3.11", Faster CPython [link](https://docs.python.org/3.14/whatsnew/3.11.html) | `read` |
| <a id="r10"></a>10 | "What's New In Python 3.12", `sys` [link](https://docs.python.org/3.14/whatsnew/3.12.html) | `read` |
| <a id="r11"></a>11 | CPython 3.14.2, `ceval.c`, `_Py_CheckRecursiveCall` [link](https://raw.githubusercontent.com/python/cpython/v3.14.2/Python/ceval.c) | `read` |
| <a id="r12"></a>12 | CPython 3.14.2, `pycore_pythonrun.h`, `_PyOS_STACK_MARGIN` [link](https://raw.githubusercontent.com/python/cpython/v3.14.2/Include/internal/pycore_pythonrun.h) | `read` |
| <a id="r13"></a>13 | Go 1.27, `runtime/stack.go`, `newstack` and `copystack` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/stack.go) | `read` |
| <a id="r14"></a>14 | Go 1.27, `runtime/proc.go`, maximum stack size [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/runtime/proc.go) | `read` |
| <a id="r15"></a>15 | serde_json 1.0.145, `de.rs`, `remaining_depth` [link](https://raw.githubusercontent.com/serde-rs/json/v1.0.145/src/de.rs) | `read` |
| <a id="r16"></a>16 | Jackson core 3.0.3, `StreamReadConstraints.java` [link](https://raw.githubusercontent.com/FasterXML/jackson-core/jackson-core-3.0.3/src/main/java/tools/jackson/core/StreamReadConstraints.java) | `read` |
| <a id="r17"></a>17 | PHP 8.5.0, `php_json.h`, `PHP_JSON_PARSER_DEFAULT_DEPTH` [link](https://raw.githubusercontent.com/php/php-src/php-8.5.0/ext/json/php_json.h) | `read` |
| <a id="r18"></a>18 | Go 1.27, `encoding/json/scanner.go`, `maxNestingDepth` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/encoding/json/scanner.go) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17, Resource Consumption, `max_stack_depth` [link](https://www.postgresql.org/docs/17/runtime-config-resource.html) | `read` |
| <a id="r20"></a>20 | ISC, "CVE-2023-3341: A stack exhaustion flaw in control channel code may cause named to terminate unexpectedly", 20 September 2023 [link](https://kb.isc.org/docs/cve-2023-3341) | `read` |
| <a id="r21"></a>21 | GitHub Advisory GHSA-h46c-h94j-95f3, CVE-2025-52999 in jackson-core [link](https://github.com/advisories/GHSA-h46c-h94j-95f3) | `read` |
| <a id="r22"></a>22 | AWS Lambda, "Use Lambda recursive loop detection to prevent infinite loops" [link](https://docs.aws.amazon.com/lambda/latest/dg/invocation-recursion.html) | `read` |
| <a id="r23"></a>23 | Revised⁶ Report on the Algorithmic Language Scheme, 2007 [link](https://www.r6rs.org/final/r6rs.pdf) | `read` |
| <a id="r24"></a>24 | Lua 5.4 Reference Manual, Function Calls [link](https://www.lua.org/manual/5.4/manual.html) | `read` |
| <a id="r25"></a>25 | ECMAScript specification, 15.10 Tail Position Calls [link](https://tc39.es/ecma262/multipage/ecmascript-language-functions-and-classes.html) | `read` |
| <a id="r26"></a>26 | WebKit, "ECMAScript 6 Proper Tail Calls in WebKit" [link](https://webkit.org/blog/6240/ecmascript-6-proper-tail-calls-in-webkit/) | `read` |
| <a id="r27"></a>27 | V8, "ES2015, ES2016, and beyond" [link](https://v8.dev/blog/modern-javascript) | `read` |
| <a id="r28"></a>28 | GCC, Optimize Options, `-foptimize-sibling-calls` [link](https://gcc.gnu.org/onlinedocs/gcc/Optimize-Options.html) | `read` |
| <a id="r29"></a>29 | Clang, Attributes, `musttail` [link](https://clang.llvm.org/docs/AttributeReference.html) | `read` |
| <a id="r30"></a>30 | Kotlin documentation, Tail recursive functions [link](https://kotlinlang.org/docs/functions.html) | `read` |
| <a id="r31"></a>31 | Scala 3 API, `scala.annotation.tailrec` [link](https://www.scala-lang.org/api/current/scala/annotation/tailrec.html) | `read` |
| <a id="r32"></a>32 | Rust nightly, keyword `become` [link](https://doc.rust-lang.org/nightly/std/keyword.become.html) | `read` |
| <a id="r33"></a>33 | "What's New In Python 3.14", A new type of interpreter [link](https://docs.python.org/3.14/whatsnew/3.14.html) | `read` |
| <a id="r34"></a>34 | Guido van Rossum, "Tail Recursion Elimination", 2009 [link](https://neopythonic.blogspot.com/2009/04/tail-recursion-elimination.html) | `read` |
| <a id="r35"></a>35 | PostgreSQL 17, WITH Queries, Cycle Detection [link](https://www.postgresql.org/docs/17/queries-with.html) | `read` |
| <a id="r36"></a>36 | D. Grofelnik Pelzel, bunny.net, "The stack overflow of death", 23 June 2021 [link](https://bunny.net/blog/the-stack-overflow-of-death-dns-collapse/) | `read` |
| <a id="r37"></a>37 | BinaryPack, README [link](https://raw.githubusercontent.com/Sergio0694/BinaryPack/c1263bbf056f17ccc79d6f593314eed744e545da/README.md) | `read` |
| <a id="r38"></a>38 | Microsoft, .NET API, `StackOverflowException`, Remarks [link](https://learn.microsoft.com/en-us/dotnet/api/system.stackoverflowexception) | `read` |
| <a id="r39"></a>39 | Node.js, "Mitigating Denial-of-Service Vulnerability from Unrecoverable Stack Space Exhaustion", January 2026 [link](https://nodejs.org/en/blog/vulnerability/january-2026-dos-mitigation-async-hooks) | `read` |
| <a id="r40"></a>40 | S. Chauhan, Milkie Way, "We Burnt $72K testing Firebase + Cloud Run", Part 1, 8 December 2020 [link](https://blog.tomilkieway.com/72k-1/) | `read` |
| <a id="r41"></a>41 | The same, Part 2 [link](https://blog.tomilkieway.com/72k-2/) | `read` |
| <a id="r42"></a>42 | Linux man-pages, `pthread_create(3)` [link](https://man7.org/linux/man-pages/man3/pthread_create.3.html) | `read` |
| <a id="r43"></a>43 | SQLite, Implementation Limits [link](https://www.sqlite.org/limits.html) | `read` |
| <a id="r44"></a>44 | CPython 3.13.9, `pystate.h`, `Py_C_RECURSION_LIMIT` [link](https://raw.githubusercontent.com/python/cpython/v3.13.9/Include/cpython/pystate.h) | `read` |
| <a id="r45"></a>45 | CPython 3.12.0, `pystate.h`, `C_RECURSION_LIMIT` [link](https://raw.githubusercontent.com/python/cpython/v3.12.0/Include/cpython/pystate.h) | `read` |
| <a id="r46"></a>46 | PostgreSQL 14 release notes [link](https://www.postgresql.org/docs/release/14.0/) | `read` |
| <a id="r47"></a>47 | GCC, Instrumentation Options, `-fstack-clash-protection` [link](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) | `read` |
| <a id="r48"></a>48 | Linux kernel, `/proc/sys/debug`, `exception-trace` [link](https://docs.kernel.org/admin-guide/sysctl/debug.html) | `read` |
| <a id="r49"></a>49 | GCC 15 release notes, `musttail` [link](https://gcc.gnu.org/gcc-15/changes.html) | `read` |
| <a id="r50"></a>50 | Java 26, the `java` command, `-Xss` [link](https://docs.oracle.com/en/java/javase/26/docs/specs/man/java.html) | `read` |
| <a id="r51"></a>51 | CPython 3.12.12, `pystate.h`, `C_RECURSION_LIMIT` [link](https://raw.githubusercontent.com/python/cpython/v3.12.12/Include/cpython/pystate.h) | `read` |
