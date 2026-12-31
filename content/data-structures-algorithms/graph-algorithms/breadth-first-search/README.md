<!-- HP-04.47 | deep | M -->
# Breadth-First Search (BFS)
`HP-04.47` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms · about 58 minutes

Breadth-first search goes through a net of people, places or pages in rings: first everybody who is one step away, then everybody who is two steps away. So it finds the way with the fewest steps, and it visits nobody twice. Social networks, route finders, web crawlers and the Linux kernel use it. After this page you can explain at dinner why the first call is always the quickest, write the search without its classic mistake, and make it several times faster.

**Needs**: [Graph Representations](../../graphs/graph-representations/README.md), [Big O, Omega & Theta](../../asymptotic-analysis/big-o-omega-theta/README.md). **Leads to**: [Shortest Paths (Dijkstra, Bellman-Ford, A*)](../shortest-paths/README.md), [Depth-First Search (DFS)](../depth-first-search/README.md), [Grid Traversal](../../coding-patterns/grid-traversal/README.md), [Maximum Flow](../maximum-flow/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">School Is Closed</a></td><td>How one person tells a whole town, and why the first call is the quickest</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Fenna's Four Slips</a></td><td>What happens if you cross yourself out too late, and the one habit that prevents it</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Sibel Asks Instead</a></td><td>Why the last families should call, and not be called</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Phones to Vertices</a></td><td>The same morning inside a computer, its eight words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Level Order -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Level Order</h3>
    <h8>Ring by ring</h8></td>
    <td nowrap><code>LO-05</code></td><td><a href="#lo-05">Queue, Marks & Rings</a></td><td>The whole algorithm in ten lines, and why the queue can't be a pile</td></tr>
    <tr><td nowrap><code>LO-06</code></td><td><a href="#lo-06">Parents & Paths</a></td><td>One name per person is enough to rebuild the whole way</td></tr>
    <tr><td nowrap><code>LO-07</code></td><td><a href="#lo-07">Shortest Path Proof</a></td><td>Why the queue never holds more than two rings, and what follows from it</td></tr>
    <!-- Using the Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Using the Search</h3>
    <h8>What else is a net</h8></td>
    <td nowrap><code>UB-08</code></td><td><a href="#ub-08">State-Space Search</a></td><td>Yards, words and locked doors, where nobody has written down the edges</td></tr>
    <tr><td nowrap><code>UB-09</code></td><td><a href="#ub-09">Several Starts & Two Sides</a></td><td>Two schools at once, and a snowball fight without friends on the other side</td></tr>
    <tr><td nowrap><code>UB-10</code></td><td><a href="#ub-10">Costs & Choosing a Search</a></td><td>What the search costs, and four questions for which another one is better</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 24 minutes</td></tr>
    <!-- Ring by Ring -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Ring by Ring</h3>
    <h8>What lies in memory at each moment</h8></td>
    <td nowrap><code>RR-11</code></td><td><a href="#rr-11">One Search in Slow Motion</a></td><td>Thirty checks from Adebayo to Jurek, with the queue, the marks and the clock</td></tr>
    <tr><td nowrap><code>RR-12</code></td><td><a href="#rr-12">Late Marking</a></td><td>The right answer from a queue many times too long, and the exact number of slips</td></tr>
    <tr><td nowrap><code>RR-13</code></td><td><a href="#rr-13">Ring Arrays & Visited Bits</a></td><td>The two lists of a ring and the marks, byte by byte</td></tr>
    <!-- Traversal Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Traversal Cost</h3>
    <h8>What a million people cost</h8></td>
    <td nowrap><code>TC-14</code></td><td><a href="#tc-14">Time per Check</a></td><td>Sixteen million checks, and most of the time goes into getting from one list to the next</td></tr>
    <!-- Skipping Work -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Skipping Work</h3>
    <h8>Three ways to leave out most calls</h8></td>
    <td nowrap><code>BO-15</code></td><td><a href="#bo-15">Direction-Optimizing BFS</a></td><td>Sibel's rule with a million people, and the ring in which to turn round</td></tr>
    <tr><td nowrap><code>BO-16</code></td><td><a href="#bo-16">Bidirectional Search</a></td><td>Two small circles instead of a large one, and why whole rings must take turns</td></tr>
    <tr><td nowrap><code>BO-17</code></td><td><a href="#bo-17">Sharing One Search</a></td><td>Sixty-four searches in a word, eight cores on a ring, and many servers behind one barrier</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three searches that met their limits</h8></td>
    <td nowrap><code>RC-18</code></td><td><a href="#rc-18">Linux and the Queue of 4,096 Places</a></td><td>How one new question turned one slip per person into one per friendship</td></tr>
    <tr><td nowrap><code>RC-19</code></td><td><a href="#rc-19">Facebook Counts 4.57 Steps</a></td><td>The largest question about rings, and why nobody answered it with this search</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">A Web Without an End</a></td><td>What happens to a crawler that takes every page in the order in which it was found</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one queue to two searches</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">Five Steps</a></td><td>Queue, parents, rings, asking, and both ends</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>Move the mark by a few lines and watch the pile grow while the answer stays right</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four tasks from easy to hard, with answers that have run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>Eight sentences that sound right and aren't</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>Ten words that Level 1 doesn't explain, each in one sentence</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A town in deep snow, at six in the morning. No computer needed.

<a id="id-01"></a>
## `ID-01` School Is Closed
<!-- The Idea | A scene | How one person tells a whole town, and why the first call is the quickest -->
It has snowed all night, and at six in the morning Ms. Adebayo, the head of the school, decides: no school today. She can't call 400 families before breakfast. So she calls the four on her own list. Each of them calls everybody on their list, and so on.

![A snow-covered country road in black and white. A dark school bus comes towards the camera between a wire fence and bare trees, and a row of telephone poles runs along the road](./figures/school-bus-1938.jpg)

*Figure 1: A school bus on a snowy road in the winter of 1938. The wires on the poles beside it are how news like this gets ahead of the bus. Photo: Don O'Brien, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:School_Bus_on_Snow-covered_Road_%281938%29_%283231355849%29.jpg).*

The sheet on everybody's fridge has three rules:

1. A round takes five minutes. Whoever hears the news in one round makes their calls in the next.
2. Call everybody on your list. Don't think about who may know it already.
3. Write down who told you first.

Here is one corner of the town with ten families. A line between two names means that they have each other's number.

![Ten families in five columns. Adebayo at the left has calls to Bela, Cem, Dara and Emil in the second column, 6:00 to 6:05. Bela calls Fenna, Emil calls Gitta, 6:05 to 6:10. Fenna calls Hugo, Gitta calls Sibel, 6:10 to 6:15. Hugo calls Jurek, 6:15 to 6:20. Thin lines join others who also know each other](./figures/rings.svg)

*Figure 2: The news moves in rings. A thick arrow is the first call that somebody gets, a thin line a friendship whose calls bring no news.*

- **Between 6:00 and 6:05** Bela, Cem, Dara and Emil hear it. They are **ring 1**, one call away from the school.
- **Between 6:05 and 6:10** those four make their calls. Fenna and Gitta hear it. That's ring 2.
- **Between 6:10 and 6:15** it's Hugo and Sibel, ring 3, and **by 6:20** Jurek, ring 4. Now everybody knows.

**Why can nobody be quicker?** Jurek hears it in round 4. Could a cleverer chain have reached him in round 3? Then one of his friends would have known it by the end of round 2. But his friends are Hugo and Sibel, and neither did. If there were a shorter way, the phone would have rung earlier. So the number of the ring is the smallest number of calls between the school and you.

**How did the news get to Jurek?** In the evening he wants to know. His note says "Hugo". Hugo's says "Fenna", hers "Bela", and Bela's says "Adebayo". Nobody has written down the whole chain. Each one knows only the one before, and the chain comes out backwards.

And the whole town? A computer played it with 400 families and about ten names on each list: everybody knew after four rounds, at 6:20. It took 3,940 calls, and only 399 of them told somebody something new.

<a id="id-02"></a>
## `ID-02` Fenna's Four Slips
<!-- The Idea |  | What happens if you cross yourself out too late, and the one habit that prevents it -->
Fenna is on the lists of Bela, Cem, Dara and Emil, so between 6:05 and 6:10 her phone rings four times. For each call she writes a slip, "call my friends", and puts it on the pile. She'll cross herself out at 6:10, when her round begins, she thinks. That's too late.

![Four pictures. At 6:05 Bela calls and Fenna writes one slip. At 6:06 Cem calls with the same news and there are two slips. At 6:09, after Dara and Emil, there are four. At 6:10 she works through the pile and Hugo gets the same call four times](./figures/late.svg)

*Figure 3: One piece of news, four slips. Each slip looks like work that has to be done.*

If she works through all four slips, she calls Hugo four times. Hugo works like Fenna and crosses himself out when his round begins, so he has four slips now, and Jurek gets four calls from him and one from Sibel. That's five slips for the last family in a corner of ten. Each ring multiplies the pile of the one before it.

Every family still hears the news at the right time. That's what makes this mistake so hard to notice: the answer is right, and only the pile grows.

![Three pictures. At 6:05 Bela calls, Fenna crosses out her name and writes one slip. At 6:06 Cem calls and she says "I know, thanks" and writes nothing. At 6:10 there is one slip and she calls each friend once](./figures/early.svg)

*Figure 4: The cure is a pencil stroke at the first ring of the phone. The other three calls still come, but they leave nothing behind.*

The habit is: **cross yourself out in the moment in which you put the slip on the pile**, not when you take it off.

<a id="id-03"></a>
## `ID-03` Sibel Asks Instead
<!-- The Idea |  | Why the last families should call, and not be called -->
Count the calls of our corner: 4 in the first round, then 11, 9, 4, and 2 when even Jurek has gone through his list. That's 30 calls for nine families that needed one each. The more people know, the more calls go to somebody who yawns: "I've heard."

Sibel has an idea, and the sheet on the fridge gets a fourth rule. Everybody sees the snow from the window. So: **if nobody has called you by 6:10, call the friends on your list yourself, one after the other, until one of them knows.** And from 6:10 on, those who know don't call any more.

![Two pictures of the round from 6:10. Above, Fenna and Gitta tell all their friends: nine calls, two of them to somebody who doesn't know. Below, Hugo, Jurek and Sibel ask: Hugo reaches Fenna at once, Sibel reaches Gitta at once, Jurek asks Hugo and Sibel in vain. Four calls](./figures/ask.svg)

*Figure 5: The same round twice. Those who know would need nine calls, and those who don't need four.*

At 6:10 three families know nothing. Hugo asks Fenna: yes. Sibel asks Gitta: yes. Jurek asks Hugo and Sibel, who have no idea yet, and tries again in the next round, when Hugo says yes at once. That's 4 + 1 calls instead of 9 + 4 + 2, and everybody still hears it in the same round as before.

Two things make it work. **One yes is enough**, so most of the asking ends early. And it only pays **when most people know already**: at 6:00, when only Ms. Adebayo knows, nine families would phone around and make 19 calls for the same four yeses that her own 4 calls bring. So first those who know tell, and later those who don't ask.

<a id="id-04"></a>
## `ID-04` From Phones to Vertices
<!-- The Idea |  | The same morning inside a computer, its eight words, and where you met it today -->
A computer has this problem with everything that hangs together: people and their friends, stations and tracks, web pages and links. It asks "what can I reach from here, and in how few steps?", and it does what the town does.

![Above, the phone list of Bela with Adebayo, Cem and Fenna. In the middle, a line of waiting people: Cem, Dara, Emil, Fenna. Below, a row of ten boxes, one per family, with a check mark in the first six](./figures/state.svg)

*Figure 6: What the computer keeps, shown in the moment after Bela's calls: the lists, a line of those who still have to call, and one check mark per family.*

| In the town | In the computer | In one sentence |
|---|---|---|
| A family | **Vertex** | One thing in the net: a person, a crossing, a web page |
| "We have each other's number" | **Edge** | A connection between two of them. Whoever is at the other end is a **neighbor** |
| The pile of slips | **Queue** | A waiting line: new ones join at the end, and the next one is taken from the front |
| A round | **Ring**, also called level | All who are equally many steps away from the start |
| The crossed-out name | **Mark**, "visited" | A note that this one is already taken care of |
| "Who told you?" | **Parent** | The one from whom the search first arrived |
| The chain Jurek, Hugo, Fenna, Bela, Adebayo | **Shortest path** | A way with as few steps as possible |
| Sibel's rule | **Bottom-up** step | Those who aren't reached look for somebody who is |

- **Where the picture stops being true.** In the town, many people call at the same time. A simple program does one call after the other, and the waiting line keeps the rings from getting mixed. Nobody's phone rings either: the program looks at the check mark of the friend, and that's the whole call. And all calls take equally long here. If some ways are longer than others, the first call needn't be the quickest any more, and [another method](../shortest-paths/README.md) is needed.
- **Where you've met it.** A network such as LinkedIn that writes "2nd" next to a name has counted rings. A puzzle that shows the solution with the fewest moves, or an app that finds the connection with the fewest changes, asks the same question.

**In one breath**: The news spreads in rings, so whoever hears it first hears it over the shortest chain. Everybody crosses themselves out at the first call and notes who it was, so nobody is told twice in earnest, and the chain can be read backwards. When most people know, it's quicker if the others ask.

How does a program keep the rings apart although it can only do one thing at a time?

# Level 2: How it works
The same ten families as a program, and then a town of 20,000. The words of this level:

- A **queue** is a line of waiting things: what joined first leaves first. Python has one ready, `deque`: `append` puts something at the end, `popleft` takes it from the front, and both take the same short time however long the line is.
- A **list** holds things in order. A **dictionary** finds a value by its name, here `ring["Fenna"]`, without searching ([Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md)).
- **n** is the number of vertices, **m** the number of entries on all lists together. A friendship stands on two lists, so it counts twice in m.
- To **check** a neighbor is to look at their mark once. It's the computer's call.
- **O(n + m)** means that the work grows in step with n and m together ([Big O](../../asymptotic-analysis/big-o-omega-theta/README.md)).

At the start, one person has a mark and stands alone in the queue. Then the search goes round and round through four steps:

1. Take the person at the front of the queue.
2. Go through their list, friend by friend.
3. If the friend has no mark: mark them, note the ring and the parent, and put them at the end of the queue. If they have one: do nothing.
4. When the queue is empty, everybody who can be reached has been reached.

## Reference net
| Parameter | Value | Origin |
|---|---|---|
| The corner | 10 families, 15 friendships, so n = 10 and m = 30 | set |
| Its lists | Adebayo: Bela, Cem, Dara, Emil. Bela: Adebayo, Cem, Fenna. Cem: Adebayo, Bela, Fenna. Dara: Adebayo, Fenna. Emil: Adebayo, Fenna, Gitta. Fenna: Bela, Cem, Dara, Emil, Gitta, Hugo. Gitta: Emil, Fenna, Sibel. Hugo: Fenna, Jurek. Jurek: Hugo, Sibel. Sibel: Gitta, Jurek | set |
| The town | 20,000 people with about 16 friends each, chosen at random | set |
| Rings of the corner | 1, 4, 2, 2 and 1 people | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="lo-05"></a>
## `LO-05` Queue, Marks & Rings
<!-- Level Order | Ring by ring | The whole algorithm in ten lines, and why the queue can't be a pile -->
A computer calls one friend at a time, so it needs a memory for "who still has to call". If that memory is a waiting line, everybody of ring 1 is through before the first one of ring 2 has their turn.

```python
def search(graph, start):
    ring = {start: 0}                    # who has heard it, and in which ring
    queue = deque([start])               # who still has to call
    while queue:
        person = queue.popleft()         # the one who has waited longest
        for friend in graph[person]:
            if friend not in ring:       # the first call for this friend
                ring[friend] = ring[person] + 1
                queue.append(friend)     # marked and queued in the same moment
    return ring
```

- **One dictionary does two jobs.** `ring` holds the number of the ring, and whoever is in it has a mark.
- **Marked and queued in the same moment.** Between the check `friend not in ring` and the mark, nothing else happens. So nobody can get into the queue twice.
- **Take from the front, not from the end.** With a pile, where the newest slip is on top, the program runs after the last friend, then after that one's last friend, and so on. It still reaches everybody, but its ring numbers are wrong. Walking deep instead of wide is a method of its own, [Depth-First Search](../depth-first-search/README.md), and good for other questions.
- **Use a `deque`, not a plain list.** A list can give away its first element too, with `list.pop(0)`. But then it moves all the others up by one place, every time. That's the hidden loop from [Big O](../../asymptotic-analysis/big-o-omega-theta/README.md): with a long queue it costs more than the search.

```text
$ python3 step1.py
0 Adebayo
1 Bela
1 Cem
1 Dara
1 Emil
2 Fenna
2 Gitta
3 Hugo
3 Sibel
4 Jurek
```

The line of Jurek says 4: four calls from the school. A person that isn't in the output can't be reached at all.

<a id="lo-06"></a>
## `LO-06` Parents & Paths
<!-- Level Order |  | One name per person is enough to rebuild the whole way -->
Jurek asked who told him, and the one before, and the one before that. A program does it the same way: next to each mark it writes one name.

```python
"""Step 2: everybody writes down who told them, and the chain is read backwards."""
import sys
from collections import deque
from step1 import graph


def search(graph, start, goal=None):
    parent = {start: None}               # the mark is now a name: who told me
    queue = deque([start])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in parent:
                parent[friend] = person
                if friend == goal:       # nobody can reach the goal earlier
                    return parent
                queue.append(friend)
    return parent


def way(parent, goal):
    if goal not in parent:
        return None                      # the news never got there
    chain = []
    while goal is not None:
        chain.append(goal)
        goal = parent[goal]
    return chain[::-1]
```

```text
$ python3 step2.py
Adebayo -> Bela -> Fenna -> Hugo -> Jurek (4 calls)
```

`from step1 import graph` fetches the phone lists from the file of the first step, so both files lie in one folder.

- **One name per person, not one way.** Storing the whole way at each vertex would cost as many names as the way has steps. The parents of all n vertices together are n names, and hold a shortest way to everybody.
![The ten families as a tree. Adebayo on top, below Bela, Cem, Dara and Emil, then Fenna under Bela and Gitta under Emil, then Hugo and Sibel, then Jurek under Hugo. The way from Jurek up to Adebayo is thick](./figures/tree.svg)

*Figure 7: What the parents hold after a whole search: nine arrows, each from a family to the one that called first. Jurek's way back is the thick one.*

- **The parents form a tree**, a net without circles in which everybody but the start has exactly one above them ([Binary Trees](../../trees/binary-trees-traversals/README.md)). So walking from parent to parent always ends at the start. There are often several shortest ways. Jurek has five of them, and which one the parents hold depends only on the order of the lists.
- **Stopping early is safe**, as soon as the goal gets its mark. It can't get a better one later, and [`LO-07`](#lo-07) shows why.
- **No way** is an answer too. Then the goal has no parent, and the function returns `None`.

<a id="lo-07"></a>
## `LO-07` Shortest Path Proof
<!-- Level Order |  | Why the queue never holds more than two rings, and what follows from it -->
"If there were a shorter way, the phone would have rung earlier" is nearly a proof. What's missing is that the program, with its one call at a time, really goes ring by ring.

**The queue never holds more than two rings, and the smaller one stands in front.** At the start it holds only ring 0. From then on, whoever is taken out has the smallest ring number k, and everybody who joins gets k + 1 and goes to the end. So behind the people of ring k there are only people of ring k + 1. When the last of ring k has gone, only k + 1 is left, and the same begins again.

![Four rows of boxes, the queue at four moments: A0. Then B1, C1, D1, E1. Then C1, D1, E1, F2. Then F2, G2. Ring 1 and ring 2 have different colors and ring 1 always stands in front](./figures/queue-strip.svg)

*Figure 8: The queue of the ten families at four moments, first letter and ring. In the third row two rings stand in it, never three.*

**Now the shortest way.** Take a friend whose shortest way has d steps.

We go ring by ring, like dominoes: ring 0 is right, and if the program is right for one ring, it's right for the next.

- The program can't write a number smaller than d, because each number is the length of a way that really exists.
- It can't write a larger one either. Take the last person before the friend on that shortest way. They are d − 1 steps away. The program is right about that ring, so they're in ring d − 1, and everybody of ring d − 1 is taken out before anybody of ring d. When it's their turn, the friend either has a number already, d or less, or gets d now.

So the number is exactly d. The only thing the proof uses about the net is that **each step counts the same**. With streets of different lengths it falls apart, and [`UB-10`](#ub-10) shows how.

**A proof on paper can still be typed in wrong.** So a test compares the programs of this page with one that has no queue at all and tries every possible way, for every net with up to 5 people, and every one with up to 4 in which calls go only one way:

```text
$ python3 checks.py
undirected, 1 to 5 vertices: 1,099 graphs, 5,405 starts, all distances right
  ring number overwritten: 3,196 starts wrong; asking somebody who has only just heard it: 3,006 wrong
directed, 1 to 4 vertices: 4,165 graphs, 16,585 starts, all distances right
...
```

The second line counts two mistakes that are easy to make. The first writes the ring number at **every** call, also to somebody who already waits in the queue. The other belongs to Sibel's rule, and [`BO-15`](#bo-15) explains it.

<a id="ub-08"></a>
## `UB-08` State-Space Search
<!-- Using the Search | What else is a net | Yards, words and locked doors, where nobody has written down the edges -->
The search never looks at the net as a whole. It only asks one question: who are your neighbors? Whatever can answer that is a net, even if nobody ever stored an edge.

**A yard after a night of snow.** Each free place is a vertex, and its neighbors are the free places above, below, left and right. `J` is Jurek, `S` the school, and `#` a drift that nobody gets over.

![A yard of 5 by 8 places, black ones are blocked. Each free place shows its number of steps from Jurek at the top left. A line runs along the shortest way of 15 steps to the school at the bottom right](./figures/yard.svg)

*Figure 9: The number in each place is its ring. The way is read backwards from the school: always to a place with a number smaller by one. Computed by uses.py.*

**A word game.** From COLD to WARM, change one letter at a time, and each step must be a word. The vertices are words. Who's a neighbor? Comparing each word with every other one takes far too long for a dictionary. Instead, every word goes into one bucket per letter, with that letter left out: `cord` into `_ord`, `c_rd`, `co_d` and `cor_`. All words in one bucket are neighbors.

```text
$ python3 uses.py words
cold -> cord -> word -> ward -> warm
bucket c_rd: cord card
```

**A door with a key.** You stand at `@` in a corridor `a.@.A$`. The key `a` lies at the left end, and the door `A` is on the way to the goal `$`. A search over places alone fails: it has to pass `@` twice, once without and once with the key, and the second time there's already a mark. So a vertex isn't a place here but **a place and what you carry**.

```text
$ python3 uses.py keys
7 steps, 9 states seen
the way: 0,2 0,1 0,0+a 0,1+a 0,2+a 0,3+a 0,4+a 0,5+a
```

Each step is a place in row and column, and `+a` means "with the key". The start appears twice on the way, as `0,2` and as `0,2+a`: two vertices.

**What it costs.** The number of states multiplies: 1,000 places with 10 different keys are 1,000 × 2¹⁰ = 1,024,000 states, because each key is either there or not, and so doubles the number. So put into the state everything that changes what you can do next, and nothing else.

<a id="ub-09"></a>
## `UB-09` Several Starts & Two Sides
<!-- Using the Search |  | Two schools at once, and a snowball fight without friends on the other side -->
Two small changes answer two new questions, for the price of one search.

**Which school is nearer?** Bela's and Sibel's houses are schools now, and each family goes to the nearer one. Don't start one search per school. Put **both** into the queue at the start, each with its own name, and let everybody inherit the name from the one who calls first:

```text
$ python3 uses.py schools
Bela: Adebayo Bela Cem Dara Emil Fenna Hugo
Sibel: Gitta Jurek Sibel
```

It's as if one more vertex, "all schools", stood in front of both and made the first two calls. With a thousand schools it's still one search. Jurek is one call from Sibel and three from Bela. At a tie the one whose call comes first wins, so the order of the queue decides.

**Two teams for a snowball fight, and no two friends in one team?** Give the even rings to one team and the odd rings to the other. A friend is always in the same ring, the one before or the one after. So the split works unless two friends stand in the **same** ring:

```text
$ python3 uses.py sides
impossible: Bela and Cem are friends, both in ring 1
```

Then it's impossible, and not only with this split. Adebayo, Bela and Cem all know each other. If Adebayo is red, Bela has to be blue, Cem red, and then Adebayo and Cem are friends in one team. It's the same on every circle with an odd number of people, and two friends in one ring always close such a circle: both have equally long ways back to the person where these ways part. A net that can be split is called **bipartite**. If the net has several parts that aren't connected, start one search in each part.

<a id="ub-10"></a>
## `UB-10` Costs & Choosing a Search
<!-- Using the Search |  | What the search costs, and four questions for which another one is better -->
Edward F. Moore described this search in 1959, for ways through a maze [[13]](#r13). Everybody is taken from the queue at most once, and then their list is read once. So one search costs one step per person and one per list entry: **O(n + m)**, with n + m = 40 for the corner.

- **It depends on the layout.** With lists it's n + m. The other common layout is a [matrix](../../graphs/graph-representations/README.md), a table with one row and one column per person and a yes or no in each place. There every row has to be read from end to end, also all the noes, so it's n² looks.
- **Memory**: the marks, the parents and the queue, together O(n). The queue can get long. In the town of 20,000 the largest ring alone has 15,057 people:

```text
$ python3 step3.py
ring  people    calls  first calls
   0       1       11      100.0 %
   1      11      199       94.5 %
   2     188    3,200       87.0 %
   3   2,783   47,041       32.0 %
   4  15,057  242,883        0.8 %
   5   1,960   26,484        0.0 %
20,000 of 20,000 people, 319,818 calls
```

- **Read the last column.** At first nearly every call brings news. In ring 4 it's fewer than one in a hundred, and that ring makes three quarters of all calls. That's what Sibel's rule attacks.
- **Six rings for 20,000 people**, counting the start as one. If everybody has 16 friends and few of them know each other, each ring is about 16 times as large as the one before, until the town is used up.

```mermaid
flowchart TB
    A{"What do you<br/>want to know?"}
    A -->|"fewest steps,<br/>all steps equal"| B["Breadth-first search"]
    A -->|"shortest way, steps<br/>of different length"| C["Dijkstra, see<br/>Shortest Paths"]
    A -->|"can I get there at all,<br/>is there a circle, in<br/>which order?"| D["Depth-first search"]
    A -->|"one start, one goal,<br/>a very large net"| E["Breadth-first search<br/>from both ends"]
```

*Figure 10: Four questions, four searches. The first one to ask is whether every step counts the same.*

| Instead of BFS | When | Why |
|---|---|---|
| [Dijkstra](../shortest-paths/README.md) | streets have lengths, calls have prices | Dijkstra's method always goes on from the place with the smallest sum so far. The fewest steps needn't be the shortest way. In the [house of twelve keys](../../graphs/graph-representations/README.md) the direct key from flat 0 to flat 4 costs 7 minutes, and the way over 1 and 3 only 4 |
| A queue with two ends | steps cost 0 or 1 | Free steps join at the front, the others at the end, so the smaller numbers stay in front. Exercise 3 builds it |
| [Depth-first search](../depth-first-search/README.md) | the ring doesn't matter: finding circles, an order, or whether two things hang together | It remembers one way from the start instead of a whole ring. On a long chain that's more memory, in a tree with many branches far less |
| Both ends | one goal in a large net | [`BO-16`](#bo-16): a few thousand checks instead of a million |

You can use the search now. In the town of 20,000 it made 319,818 calls to tell 19,999 people. What happens in memory with a million people, and how do real systems get around most of these calls?

# Level 3: Under the hood
One search in slow motion, then the same thing with a million people: what it costs, what a late mark costs, and three ways to skip most of the work.

## Reference: the large towns
| Parameter | Value | Origin |
|---|---|---|
| Even town | 1,000,000 people, 8,000,000 friendships between random pairs, so m = 16,000,000 | set |
| Town with famous people | the same size, but built like the test nets of the Graph 500 list: a few people have tens of thousands of friends, and nearly half have none | set |
| Layout | [offsets and targets](../../graphs/graph-representations/README.md), ids of 4 bytes: 68 MB for each town | calc |
| In the slow motion | 8 ns to take a person out and find their list, 1 ns per check. In the large town a check takes longer, because the program jumps through memory ([`TC-14`](#tc-14)) | set |
| LAB-MAC, for measured times | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. L2 cache of 12 MiB, clang 21 `-O2` | the computer used |

**Words of this level.** A **cache** is a small, quick memory beside the processor that keeps what was read last. **Main memory** is large and far away. A **core** is one calculating unit of the processor. **ns** is a billionth of a second. A **bit** is 0 or 1, and 8 of them are a byte. A **frontier** is what papers call the ring whose turn it is. **Top-down** is telling, **bottom-up** is asking.

<a id="rr-11"></a>
## `RR-11` One Search in Slow Motion
<!-- Ring by Ring | What lies in memory at each moment | Thirty checks from Adebayo to Jurek, with the queue, the marks and the clock -->
This is the morning of Level 1 once more, with nanoseconds instead of minutes. A program can't let four people call at the same time. Watch how the queue makes up for it.

![Animation of the ten families. One after the other is taken from the queue, arrows of first calls appear, the queue below fills and empties, and the marks turn from 0 to 1](./figures/slow-motion.svg)

*Figure 11: The whole search in eleven moments. The queue never shows more than two ring numbers, and the smaller one is always in front. Times from slow.py.*

```text
$ python3 slow.py
 time  out      checks  new in the queue        queue afterwards (ring)     marks   0123456789
  0 ns  -             0  Adebayo                 A0                                  1000000000
 12 ns  Adebayo       4  Bela Cem Dara Emil      B1 C1 D1 E1                         1111100000
 23 ns  Bela          3  Fenna                   C1 D1 E1 F2                         1111110000
 34 ns  Cem           3  -                       D1 E1 F2                            1111110000
 44 ns  Dara          2  -                       E1 F2                               1111110000
 55 ns  Emil          3  Gitta                   F2 G2                               1111111000
 69 ns  Fenna         6  Hugo                    G2 H3                               1111111100
 80 ns  Gitta         3  Sibel                   H3 S3                               1111111101
 90 ns  Hugo          2  Jurek                   S3 J4                               1111111111
100 ns  Sibel         2  -                       J4                                  1111111111
110 ns  Jurek         2  -                       empty                               1111111111
30 checks, 9 of them found somebody new. Shortest ways to Fenna: 4, to Jurek: 5
```

- **Follow Fenna.** At 23 ns Bela checks her, she gets a mark and joins the queue as `F2`. At 34, 44 and 55 ns Cem, Dara and Emil check her too: the mark is there, nothing happens. That's the pencil stroke of Level 1.
- **Two rings at most.** At 23 ns the queue is `C1 D1 E1 F2`, and never is a larger number in front of a smaller one. The program checks that at every step.
- **Everybody is known at 90 ns, and the program works on until 110.** It can't know that nobody is missing. Sibel and Jurek still have to go through their lists.
- **The sum**: 10 × 8 ns + 30 × 1 ns = 110 ns.

<a id="rr-12"></a>
## `RR-12` Late Marking
<!-- Ring by Ring |  | The right answer from a queue many times too long, and the exact number of slips -->
Fenna's late pencil stroke is the most common mistake in this algorithm, because no test of the answer finds it. The mark moves by a few lines, from the moment of joining the queue to the moment of leaving it.

| | Early: marked when queued | Late: marked when taken out | Late and blind |
|---|---|---|---|
| A second slip of the same person | never written | written, thrown away when its turn comes | written and worked through |
| Slips in all | one per person: n | one per friendship, plus one for the start | at least one per shortest way |
| Ring numbers | right | right, if the number travels on the slip | right |

```text
$ python3 break.py
slips in the queue    people    early     late  late and blind
ten families              10       10       16              33
yard, 5 x 5               25       25       41             251
yard, 10 x 10            100      100      181         184,755
town of 20,000         20000    20000   159910       not tried
```

- **Why one slip per friendship?** Of two friends, one is taken out first. At that moment the other has no mark yet, so a slip is written. When the other one's turn comes, the first has a mark: no slip. The corner has 15 friendships, and 15 + 1 = 16. Only friendships that the search can reach count. One that stands twice on the lists brings two slips, and somebody who stands on their own list brings none for it.
- **Why at least one per shortest way?** If each slip is worked through, Fenna's four become four for Hugo, and so on. In a yard of 10 × 10 it's exactly one, and can be counted by hand: 18 steps lead to the far corner, half of them to the right, which makes 48,620 ways, and the ways to all places together are 184,755. With 16 × 16 places it would be 601 million.
- **Why 33 and not 20?** The corner has only 20 shortest ways, counted in Exercise 1. In the scene a whole ring crosses itself out at the same moment, so it would write 20 slips. The program takes one after the other: Bela's turn comes before Cem's, so Cem has no mark yet and gets one more slip from his own ring. In a yard no two neighbors share a ring.
- **In the even town** the late version writes 7,999,992 slips instead of 1,000,000, and up to 6,174,879 of them wait at the same time. (The rule says 8,000,001. But 9 of the random pairs joined a person to themselves.) The search takes 154.4 ms instead of 95.7 (measured, [`TC-14`](#tc-14)). The factor in slips is half the average number of friends, so it grows with the net and not with the bug.
- **The version with a wrong answer.** If the late program writes `ring[friend] = ...` at each call, a person of ring 1 who still waits gets a 2 from another one of ring 1: Bela calls Cem. Over all nets with up to 5 people, that gives wrong numbers for 3,196 of 5,405 starts.
- **When late marks are right.** If steps have different lengths, a later way can be the better one, so a place is only finished when it's taken out. [Dijkstra](../shortest-paths/README.md) works like that, and has to live with old slips.

<a id="rr-13"></a>
## `RR-13` Ring Arrays & Visited Bits
<!-- Ring by Ring |  | The two lists of a ring and the marks, byte by byte -->
A real program throws the queue away. All it needs is one list for the ring whose turn it is, one for the next, and a mark per vertex. Here they are for the corner, with the families numbered 0 to 9 in the order Adebayo, Bela, Cem, Dara, Emil, Fenna, Gitta, Hugo, Jurek, Sibel:

```text
$ python3 payload.py
ring 0: Adebayo
  ring   00000000
  marks  01 00   00000000 00000001
ring 1: Bela Cem Dara Emil
  ring   01000000 02000000 03000000 04000000
  marks  1f 00   00000000 00011111
ring 2: Fenna Gitta
  ring   05000000 06000000
  marks  7f 00   00000000 01111111
ring 3: Hugo Sibel
  ring   07000000 09000000
  marks  ff 02   00000010 11111111
ring 4: Jurek
  ring   08000000
  marks  ff 03   00000011 11111111
...
```

- **A ring** is a row of numbers of 4 bytes, written here in hexadecimal, two characters per byte. The lowest byte comes first, so `05000000` is 5, Fenna.
- **The marks** are ten bits in two bytes. On the right they're written as bits, person 0 at the far right. After ring 2 they are `7f 00`: the lowest seven bits are 1, families 0 to 6. That's the moment at 6:10 in which three don't know it yet.
- **Finding the bit of person 9**: 9 divided by 8 is 1, remainder 1, so it's bit 1 of byte 1. After ring 3, `ff 02` has it set: Sibel knows, and Jurek, bit 0 of the same byte, doesn't.

For a million people the difference matters:

| Marks for 1,000,000 people, in Python | Memory |
|---|---:|
| one bit each | 125 kB |
| a `bytearray`, one byte each | 1 MB |
| a list of ring numbers | 8,000,056 bytes |
| a `set` of numbers | 65,521,240 bytes |

- **A set takes 524.2 bits per person**, together with the numbers in it, where one would do (Python 3.15, other versions differ a little). It's still the right choice when the vertices are words or web addresses, or when the search reaches only a small part of a huge net: a set grows with what was visited, an array with what exists.
- **An array has to be cleared before the next search.** If a search visits 100 of a million people, clearing a million marks can cost more than the search. Then write the number of the search as the mark instead of 1, and raise it by one each time. Or walk over the list of those who were visited, and clear only them.

<a id="tc-14"></a>
## `TC-14` Time per Check
<!-- Traversal Cost | What a million people cost | Sixteen million checks, and most of the time goes into getting from one list to the next -->
A check is one look at one mark, a calculation of a cycle or two. But the search jumps to another person's list each time, and to another mark for each friend. So it mostly waits for memory.

![Graph of the time per check against the number of people. From 10,000 to 4 million people it climbs from about 2 to 9 ns. Below it, almost flat from 1.3 to 1.7 ns, runs the same town with its lists read in order. One dot at a million people, 0.7 ns, shows a town where all friends live next door](./figures/per-check.svg)

*Figure 12: The upper curve is the search. The lower one makes the same checks at the same random marks, but reads the lists from the first to the last, without a jump. Marks of one byte. Measured on LAB-MAC by speed.py. The horizontal axis grows by factors.*

```text
$ python3 speed.py marks
   people  friends are   1 bit  1 byte  4 bytes   1 byte, lists in order
    10000  anywhere      1.96    1.72     1.70                    1.31
   100000  anywhere      2.26    2.02     2.15                    1.37
  1000000  anywhere      5.58    5.02     5.12                    1.55
  4000000  anywhere      9.24    8.92     9.41                    1.68
  1000000  next door     0.77    0.70     0.70                    0.56
all in ns per check
```

- **What the jumps cost.** The last column is a control run. It checks the same friends at the same random places, but takes the people in the order of their numbers, so their lists follow each other in memory. At a million people that's 1.55 ns per check instead of 5.02. Each person has 16 checks, so getting to a list that lies anywhere costs more than 50 ns.
- **Friends next door**: here the search meets neighbors one after the other, and marks and lists both lie side by side: 0.70 ns. [Graph Representations](../../graphs/graph-representations/README.md) shows how new numbers for the vertices make use of that.
- **Bits, bytes or numbers: a tie.** A bitmap saves memory, but here no time, because most of the time isn't spent on the marks.
- **One row by hand**: 16,000,000 checks × 5.58 ns are 89 ms. The next table times the same search in another run: 95.7 ms.

```text
$ python3 speed.py rings
town      always tell   rule s = 1   rule s = 14   marked late   64 searches together
even         95.7 ms      25.5 ms      29.8 ms     154.4 ms      99.0 ms  = 1.5 ms each
famous       43.8 ms      20.2 ms      25.1 ms      95.4 ms      80.6 ms  = 1.3 ms each
```

The next three topics explain its columns.

<a id="bo-15"></a>
## `BO-15` Direction-Optimizing BFS
<!-- Skipping Work | Three ways to leave out most calls | Sibel's rule with a million people, and the ring in which to turn round -->
In a large net two or three rings hold nearly everybody, and their calls go to people who know already. Scott Beamer, Krste Asanović and David Patterson turned those rings round in 2012: the vertices that aren't reached look for a neighbor in the current ring, and stop at the first one [[1]](#r1).

![Graph of the calls per ring in millions. Telling has a high peak of 9.9 million in ring 5 and 4.9 million in ring 6. With Sibel's rule the curve follows it to ring 4 and then drops to half a million and zero](./figures/calls-per-ring.svg)

*Figure 13: Up to ring 4 both are the same. From ring 5 on, those who don't know ask. Even town, counted by count.py.*

```text
$ python3 count.py rings
even town: 1,000,000 people, 16,000,000 calls on their lists, longest list 37, empty lists 0
ring   people  if they tell   with the rule
   0        1            16         16 tell
   1       16           283        283 tell
   2      267          4479       4479 tell
   3     4207         71867      71867 tell
   4    65243       1105461    1105461 tell
   5   602188       9935850     506939 ask
   6   328068       4881992         10 ask
   7       10            52          0 ask
 all  1000000      16000000    1689055, 10.6 % of the calls
ask when calls of the ring x s > calls of the rest:  s = 1: 10.6 %  s = 2: 10.6 %  s = 4: 10.6 %  s = 14: 61.2 %  s = 50: 61.2 %
s = 14 asks in the rings 4 5 6 7
...
```

- **When to turn round?** Telling costs exactly the lists of the ring. Asking costs at most the lists of those who don't know yet. If the first number is larger than the second, asking can't lose any checks. That's the simple rule `s = 1`, and what `step4.py` does.
- **Real programs turn earlier**, because asking usually ends long before it reaches its limit. The paper multiplies the ring's side by a factor, here `s`, and chose 14 after trials on its own nets and computers [[1]](#r1). In the even town that's one ring too early: 61.2 % of all calls instead of 10.6 %. In the famous town both make 5.5 %. The paper also turns back to telling when the ring shrinks below 1/24 of all vertices. The programs here simply decide anew in each ring.
- **In time**: 25.5 ms instead of 95.7 for the even town, 20.2 instead of 43.8 for the famous one. The gain is smaller than in calls: 10.6 % of the calls take more than a quarter of the time. The count of calls leaves something out: each asking round also walks past all million marks to find those who don't know. With `s = 14` the famous town asks once more, in ring 6, and walks past a million marks for a ring of 148 people. Turning back to telling is meant for such rings. What it would save can't be read from these times: 25.1 ms with `s = 14` and 20.2 with `s = 1` are too close together. The paper measured 3.3 to 7.8 times on synthetic nets and 2.4 to 4.6 times on real social networks, on servers with several processors [[1]](#r1).
- **Ask who knew it when the round began.** Jurek may not count a yes from Sibel, who has heard it a moment ago in the same round: he'd get ring 3 instead of 4. The test of [`LO-07`](#lo-07) finds this mistake in 3,006 of 5,405 starts.
- **Where it loses.** Along a road or in a yard, each ring is small beside what's still unreached, until the very end. In a yard of 100 × 100 places the rule asks only in the last 3 of 199 rounds. It makes 39,589 calls instead of 39,600, and walks past all 10,000 marks in each of those rounds. And in a net whose edges have a direction, asking needs the lists turned round: not "whom do I call?" but "who calls me?". That's a second copy of the net, and Exercise 2 shows what happens without it.

<a id="bo-16"></a>
## `BO-16` Bidirectional Search
<!-- Skipping Work |  | Two small circles instead of a large one, and why whole rings must take turns -->
If Ms. Adebayo only wants to reach Jurek, most of the calls are for nothing. But Jurek can start too. Both spread their rings, and when they touch, the way is found.

![One large circle around the start, five rings wide, reaches the goal at its edge. Below, a circle of three rings around the start and one of two rings around the goal touch](./figures/both-ends.svg)

*Figure 14: A goal five steps away. One search has to fill the large circle, two searches only need three rings and two. In a town where each ring is about 16 times the one before, that's nearly everything. Counts from count.py.*

```text
$ python3 count.py meet
one search against two that meet, even town, mean of 200 pairs
  people   one side  both ends  times fewer  steps
    1000       1018         73           14   2.80
   10000      11221        255           44   3.65
  100000     104481        633          165   4.39
 1000000    1062895       2869          370   5.29
```

- **By hand**, for a goal five steps away and 16 friends each: the search from one side finds it during the calls of ring 4, and those are 16⁵, about a million. From both ends, each side makes 16 + 256 calls. Then one of them starts a third ring with 16³ = 4,096 calls and meets the other about half way through: 2 × 272 + 2,048 = 2,592. The measured mean over goals of all distances is 2,869.
- **The cheaper side goes next**: the one whose ring has fewer calls ahead. If one end is a famous person, the other end does most of the work.
- **Whole rings, or a wrong answer.** If the two sides take turns person by person, the first touch isn't always the shortest way. Of 14,663 random pairs, 472 came out too long. With whole rings the first touch is right: the finished circles reach a and b steps far and have nobody in common, so the way has at least a + b + 1 steps, and the first touch has at most that many. NetworkX, the graph library for Python, works this way in version 3.7 [[2]](#r2).
- **It needs both directions**: in a net with one-way edges the search from the goal must walk backwards.
- **LinkedIn goes one step further.** In 2013 its graph service had to give the exact distance up to three, for each name on a result page. It kept the list of everybody two steps away from a member ready, and compared it with the other member's friends: two rings against one. About 80 % of the calls for distances were answered from that store. Choosing cleverly which servers build such a list cut the time in which 99 of 100 of these requests are done by 25 % [[3]](#r3).

<a id="bo-17"></a>
## `BO-17` Sharing One Search
<!-- Skipping Work |  | Sixty-four searches in a word, eight cores on a ring, and many servers behind one barrier -->
Many searches at once have much in common, and one large search can be split. Both get faster by changing who does which part of a ring.

**64 searches in one pass.** Give each person a number of 64 bits: bit 5 says that the news of search 5 has arrived. One step passes on all 64 at once, `next[friend] |= here[person]`. In the even town that takes 51,987,807 checks instead of 1,024,000,000, and 1.5 ms per search, against 25.5 for one that runs alone with Sibel's rule. It works because all 64 searches fill the same large rings at the same time. It costs three numbers of 8 bytes per person, 24 MB for a million. The authors of the idea measured more than ten times the speed of other programs when many searches run [[4]](#r4).

**Several cores share a ring.** Each takes a part of it. If two of them find the same friend at the same time, both may see "no mark" and both put him into the next ring. The number of his ring is right either way, but he's there twice. An instruction that compares and writes in one piece lets only one of them win. When asking, each core writes only the marks of its own people, so this race can't happen [[1]](#r1).

**Many servers** hold a part of the net each. At the end of every ring they exchange their finds and wait for the slowest one, because ring 4 may not begin before ring 3 is complete. That wait is a **barrier**, and one server that holds a very famous person makes all others wait.

![A bright hall with a long row of blue computer cabinets, their open sides full of dark electronics and cables, behind a white chain](./figures/fugaku.jpg)

*Figure 15: Fugaku in Kobe, Japan, one of the computers on the Graph 500 list, whose task is this page's algorithm. Photo: Barsaka2, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:RIKEN_R-CCS_Fugaku.jpg). Scaled down.*

The **Graph 500** list ranks computers by breadth-first search instead of by arithmetic. In November 2026 Fugaku was fourth with a net of 2⁴³ vertices, on 152,064 machines, at 204,068 billion edges per second [[5]](#r5). The rules set 16 edges per vertex [[6]](#r6), so one search over 8.8 trillion vertices and 141 trillion edges takes 0.7 seconds. (An edge skipped by asking counts as searched there.)

<a id="rc-18"></a>
## `RC-18` Linux and the Queue of 4,096 Places
<!-- Real Cases | Three searches that met their limits | How one new question turned one slip per person into one per friendship -->
**What people saw.** Linux has a checker, lockdep, that looks for possible [deadlocks](../../../low-level-design/concurrency-challenges/deadlock/README.md). A **lock** lets only one part of a program at a time touch something. A **deadlock** is a circle: each one waits for a lock that the next one holds. When lockdep sees lock B taken while A is held, it notes an edge from A to B, and searches breadth-first whether a way leads back from B to A. It takes this search on purpose, "in order to find the shortest (circular) path" [[7]](#r7): a short circle is easier to read. In September 2020 a tester at Red Hat reported a warning from a version in development: the queue was full [[8]](#r8).

**What happened inside.** The queue is a fixed array, because a checker inside the kernel can't simply ask for more memory. It had 4,096 places. Until then the search visited each **vertex** once. Then lockdep learned to find deadlocks with locks that several readers may hold together. For those, whether a way counts depends on the kind of each step, so now every **edge** had to be visited once. With that the longest possible queue grew from the number of vertices to the number of edges. The commit says it in those words: from O(V) to O(E) [[8]](#r8).

**The cause** wasn't a wrong line. The search answered a larger question, and the size of the queue had been chosen for the smaller one.

![A list of four neighbors, B, C, D and E. Before, all four stand in the queue. After, only B stands there, and an arrow leads from B to C, from C to D and from D to E](./figures/one-place.svg)

*Figure 16: The neighbors already hang together in a list. If the first one is in the queue, the others can be found from there.*

**What was changed.** Boqun Feng's repair puts only the first neighbor of each list into the queue. When it has been handled, the program walks on to the next one in the list, and only at the end of the list takes something from the queue again. In a test configuration the longest queue fell from 201 places to 61 [[8]](#r8). Since 2021 the size can be set when the kernel is built, for test machines that collect very many locks. The standard value is still 2¹² = 4,096 in Linux 7.4 [[9]](#r9)[[10]](#r10).

**In the language of the scene**: Emil doesn't write a slip for every friend. He writes one, "the friends on my list", and moves his finger down.

**The lesson**: before you give a queue a fixed size, ask what is put into it once: each vertex or each edge. The difference is the factor of [`RR-12`](#rr-12).

<a id="rc-19"></a>
## `RC-19` Facebook Counts 4.57 Steps
<!-- Real Cases |  | The largest question about rings, and why nobody answered it with this search -->
**What people saw.** In February 2016 Facebook published how far apart its 1.59 billion active people were: an average distance of 4.57 steps, so 3.57 people in between. In 2011 it had been 3.74 in between, with 721 million people [[11]](#r11). Both numbers go around, and they mean the same: Jurek is 4 calls from the school, with 3 people in between.

**What happened inside.** The exact answer needs one search per person, 1.59 billion of them, over "hundreds of billions" of friendships. Take only 100 billion. Each stands on two lists, so that's 200 billion checks per search, at the 5 ns of [`TC-14`](#tc-14):

- one search: 2 × 10¹¹ × 5 ns = 1,000 s
- all of them: 1.59 × 10⁹ × 1,000 s = 1.6 × 10¹² s, about 50,000 years on one core, and that's a low estimate

**What they did instead** was to give up the exact marks. Nobody needs to know **who** is within three steps, only **how many**. So everybody gets a card with numbered places [[11]](#r11):

1. Each person draws a random number and counts the zeros at the end of its binary form. Half of all numbers have none, a quarter has one, and one in about a thousand has ten. The person ticks the place with that number on their own card.
2. In each round, everybody copies all ticks from their friends' cards. In bits, that's one OR per friend.
3. After three rounds a card holds the ticks of everybody within three steps. If its first ten places are ticked, it has seen about a thousand people. One card is a rough guess, so each person has several, and takes the mean.

One round is one pass over all friendships, for all starts together. In the town of 20,000, with 64 cards per person:

```text
$ python3 cards.py
calls  people within reach of person 0  estimate from the cards
    0                                  1                        2
    1                                 12                       12
    2                                200                      184
    3                              2,983                    2,825
    4                             18,040                   16,691
    5                             20,000                   20,727
```

From ring 1 on the estimate is off by 8 % at most. The start alone counts as 2: for very few people the cards are no good.

**In the language of the scene**: nobody asks each family for its own chain. Everybody passes on a small card, and the card shows roughly how many families it has seen.

**The lesson**: it's the trick of 64 searches in one word ([`BO-17`](#bo-17)), with a card of fixed size instead of one bit per start. If an average is the question, an estimate can replace a billion searches. [Bloom Filters](../../probabilistic-structures/bloom-filters/README.md) save memory in a similar way.

<a id="rc-20"></a>
## `RC-20` A Web Without an End
<!-- Real Cases |  | What happens to a crawler that takes every page in the order in which it was found -->
**What people saw.** IRLbot was a web crawler at Texas A&M University: a program that fetches pages, collects their links, and fetches those. In 2008 its builders reported 6.3 billion pages in 41 days, with a single server. In early experiments they had used plain breadth-first order. It got stuck: after 3 to 4 rings some site with very many links began to dominate the queue [[12]](#r12).

**What happened inside.** The proof of [`LO-07`](#lo-07) is still true, but this net never ends. A script can make a new page for every click, each with new links to itself. The paper names spam that wants to push other pages up, but also harmless calendars and test pages. Take a site that shows 10 new links to itself on each page, and an honest one that brings 2 new pages per page (both numbers are set for this example):

| Rings after the first page | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Waiting pages of the endless site | 10 | 100 | 1,000 | 10,000 |
| Waiting pages of the honest site | 2 | 4 | 8 | 16 |

After four rings one such site outweighs 625 honest ones. Marks don't help, because every one of those pages really is new.

**The cause**: breadth-first search gives every link the same right to a place in the queue. The number of slips is decided by the one who writes them.

**What was changed.** Simply limiting the pages per site wasn't enough for the authors, because some honest sites have millions of pages. So each domain gets a **budget** that depends on how many **other** domains link to it, and pages over budget wait [[12]](#r12).

**In the language of the scene**: a prankster invents ten new families a minute and has them all called. Who gets called first now depends on how many people know them.

**The lesson**: on a net that you don't own, a queue needs a limit per owner. The same goes for a net that is made while you walk through it, such as the states of [`UB-08`](#ub-08).

# Build your own
Five steps, from the phone list to two searches that meet. Python 3.9 or later is enough. Put all files into one folder, because each step takes over functions from the ones before it (`from step1 import graph`).

<a id="by-21"></a>
## `BY-21` Five Steps
<!-- Build Your Own | From one queue to two searches | Queue, parents, rings, asking, and both ends -->
**Step 1: a queue and marks.** This is the whole program of [`LO-05`](#lo-05), with its phone lists.

```python
"""Step 1: the news goes round by phone. A queue, and one mark per person."""
from collections import deque

LISTS = """Adebayo: Bela Cem Dara Emil
Bela: Adebayo Cem Fenna
Cem: Adebayo Bela Fenna
Dara: Adebayo Fenna
Emil: Adebayo Fenna Gitta
Fenna: Bela Cem Dara Emil Gitta Hugo
Gitta: Emil Fenna Sibel
Hugo: Fenna Jurek
Jurek: Hugo Sibel
Sibel: Gitta Jurek"""
graph = {}
for line in LISTS.splitlines():
    name, friends = line.split(": ")
    graph[name] = friends.split()


def search(graph, start):
    ring = {start: 0}                    # who has heard it, and in which ring
    queue = deque([start])               # who still has to call
    while queue:
        person = queue.popleft()         # the one who has waited longest
        for friend in graph[person]:
            if friend not in ring:       # the first call for this friend
                ring[friend] = ring[person] + 1
                queue.append(friend)     # marked and queued in the same moment
    return ring


if __name__ == "__main__":
    for person, number in search(graph, "Adebayo").items():
        print(number, person)
```

Run it with `python3 step1.py`. The output stands in [`LO-05`](#lo-05).

**Step 2: who told me?** The mark becomes a name. [`LO-06`](#lo-06) shows its two functions, `search` and `way`. Below them stands the part that reads a name from the command line, and all together is [step2.py](build/step2.py):

```python
if __name__ == "__main__":
    goal = sys.argv[1] if len(sys.argv) > 1 else "Jurek"
    if goal not in graph:
        sys.exit(f"{goal} isn't in this net. Try one of: {', '.join(graph)}")
    found = way(search(graph, "Adebayo", goal), goal)
    print(" -> ".join(found), f"({len(found) - 1} calls)")
```

```text
$ python3 step2.py Sibel
Adebayo -> Emil -> Gitta -> Sibel (3 calls)
```

**Step 3: a larger town.** Names become numbers, and the queue becomes two lists, the ring and the following one.

```python
"""Step 3: a larger town, numbers instead of names, one list per ring."""
import random
import sys


def make_town(people, friends, seed=1):
    """Random friendships, about `friends` for each person."""
    rng, lists = random.Random(seed), [set() for _ in range(people)]
    for _ in range(people * friends // 2):
        a, b = rng.randrange(people), rng.randrange(people)
        if a != b:
            lists[a].add(b)
            lists[b].add(a)
    return [sorted(one) for one in lists]


def search(town, start):
    ring_of = [-1] * len(town)           # -1: hasn't heard it
    ring_of[start] = 0
    ring, report = [start], []
    while ring:
        following, calls = [], 0
        for person in ring:
            for friend in town[person]:
                calls += 1
                if ring_of[friend] < 0:
                    ring_of[friend] = ring_of[person] + 1
                    following.append(friend)
        report.append((len(ring), calls))
        ring = following                 # the next ring takes over
    return ring_of, report


if __name__ == "__main__":
    words = sys.argv[1:] or ["20000", "16"]
    if len(words) != 2 or not all(w.isascii() and w.isdigit() and 1 <= int(w) <= most for w, most in zip(words, (100_000, 100))):
        sys.exit("usage: python3 step3.py PEOPLE FRIENDS, up to 100000 people with up to 100 friends")
    town = make_town(*map(int, words))
    ring_of, report = search(town, 0)
    print("ring  people    calls  first calls")
    for number, (people, calls) in enumerate(report):
        new = report[number + 1][0] if number + 1 < len(report) else 0
        print(f"{number:4} {people:7,} {calls:8,}  {100 * new / max(calls, 1):9.1f} %")
    print(f"{sum(p for p, _ in report):,} of {len(town):,} people, {sum(c for _, c in report):,} calls")
```

It takes the number of people and of friends. Without them it prints the table of [`UB-10`](#ub-10):

```text
$ python3 step3.py 400 10
ring  people    calls  first calls
   0       1        5      100.0 %
   1       5       68       89.7 %
   2      61      660       37.9 %
   3     250    2,495        3.3 %
   4      83      712        0.0 %
400 of 400 people, 3,940 calls
```

**Step 4: Sibel's rule.** New are `open_calls`, the entries on the lists of those who don't know it yet, and the branch that asks.

```python
"""Step 4: when most people know it, those who don't ask."""
from step1 import graph
from step3 import make_town


def search(town, start):
    ring_of = [-1] * len(town)
    ring_of[start] = 0
    ring, number, report = [start], 0, []
    open_calls = sum(map(len, town)) - len(town[start])    # on the lists of those who don't know
    while ring:
        ring_calls = sum(len(town[person]) for person in ring)
        following, calls = [], 0
        ask = ring_calls > open_calls    # telling would take more calls than asking ever can
        if ask:
            for person in range(len(town)):
                if ring_of[person] < 0:
                    for friend in town[person]:
                        calls += 1
                        if ring_of[friend] == number:      # knew it when the round began
                            ring_of[person] = number + 1
                            following.append(person)
                            break                          # one yes is enough
        else:
            for person in ring:
                for friend in town[person]:
                    calls += 1
                    if ring_of[friend] < 0:
                        ring_of[friend] = number + 1
                        following.append(friend)
        report.append((len(ring), "ask" if ask else "tell", calls, ring_calls))
        open_calls -= sum(len(town[person]) for person in following)
        ring, number = following, number + 1
    return ring_of, report


def show(title, town):
    print(title)
    _, report = search(town, 0)
    for number, (people, how, calls, told) in enumerate(report):
        print(f"  ring {number}: {people:6,} people {how:>4} {calls:8,} calls (telling: {told:7,})")
    print(f"  in all {sum(r[2] for r in report):,} calls instead of {sum(r[3] for r in report):,}")


if __name__ == "__main__":
    names = list(graph)
    show("ten families", [[names.index(f) for f in graph[n]] for n in names])
    show("20,000 people", make_town(20_000, 16))
```

```text
$ python3 step4.py
ten families
  ring 0:      1 people tell        4 calls (telling:       4)
  ring 1:      4 people tell       11 calls (telling:      11)
  ring 2:      2 people  ask        4 calls (telling:       9)
  ring 3:      2 people  ask        1 calls (telling:       4)
  ring 4:      1 people  ask        0 calls (telling:       2)
  in all 20 calls instead of 30
20,000 people
  ring 0:      1 people tell       11 calls (telling:      11)
  ring 1:     11 people tell      199 calls (telling:     199)
  ring 2:    188 people tell    3,200 calls (telling:   3,200)
  ring 3:  2,783 people tell   47,041 calls (telling:  47,041)
  ring 4: 15,057 people  ask    2,197 calls (telling: 242,883)
  ring 5:  1,960 people  ask        0 calls (telling:  26,484)
  in all 52,648 calls instead of 319,818
```

In the corner it turns round after ring 1, at 6:10, just as the sheet on the fridge says. In the town it leaves out five of six calls.

**Step 5: from both ends.** Side 0 is the start, side 1 the goal. Each has its own dictionary of parents and its own ring, and the side whose ring has fewer calls ahead goes next (`mine` is its dictionary, `other` the one of the other side). The loop over `ring[side]` always goes through the whole ring. The only thing that ends it early is a friend who already has a parent on the other side: there the two searches touch.

```python
"""Step 5: two searches that meet, one from each end."""
from step1 import graph
from step2 import way
from step3 import make_town


def meet(town, start, goal):
    """The shortest way from start to goal, and the calls that it took."""
    if start == goal:
        return [start], 0
    parent = [{start: None}, {goal: None}]                 # one book of names per side
    ring, calls = [[start], [goal]], 0
    while ring[0] and ring[1]:
        size = [sum(len(town[p]) for p in one) for one in ring]
        side = 0 if size[0] <= size[1] else 1              # the cheaper ring goes next, and goes whole
        mine, other, following = parent[side], parent[1 - side], []
        for person in ring[side]:
            for friend in town[person]:
                calls += 1
                if friend in other:                        # the two searches touch
                    left, right = (person, friend) if side == 0 else (friend, person)
                    return way(parent[0], left) + way(parent[1], right)[::-1], calls
                if friend not in mine:
                    mine[friend] = person
                    following.append(friend)
        ring[side] = following
    return None, calls


if __name__ == "__main__":
    print(" -> ".join(meet(graph, "Adebayo", "Jurek")[0]))
    town = make_town(20_000, 16)
    for goal in (7, 77, 777):
        found, calls = meet(town, 0, goal)
        print(f"0 to {goal}: {found}, {calls} calls")
```

```text
$ python3 step5.py
Adebayo -> Bela -> Fenna -> Hugo -> Jurek
0 to 7: [0, 16874, 15656, 9196, 7], 415 calls
0 to 77: [0, 9171, 2424, 77], 92 calls
0 to 777: [0, 16066, 9212, 5603, 777], 283 calls
```

A few hundred calls, in a town where a whole search takes 319,818.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | Move the mark by a few lines and watch the pile grow while the answer stays right -->
Now make Fenna's mistake. The only difference from step 1 is where the mark stands. The number of the ring travels with the slip, so the queue holds pairs of a person and a number. Otherwise the answer would be wrong too:

```python
"""Fenna's mistake: marked when their turn comes, not when they're queued."""
from collections import deque
from step1 import graph


def late(graph, start):
    ring, queue, queued = {}, deque([(start, 0)]), 1
    while queue:
        person, number = queue.popleft()
        if person in ring:               # an old slip: throw it away
            continue
        ring[person] = number            # marked only now
        for friend in graph[person]:
            if friend not in ring:
                queue.append((friend, number + 1))
                queued += 1
    return ring, queued


if __name__ == "__main__":
    ring, queued = late(graph, "Adebayo")
    print(f"{len(ring)} families, {queued} slips, Jurek in ring {ring['Jurek']}")
```

```text
$ python3 late.py
10 families, 16 slips, Jurek in ring 4
```

[break.py](build/break.py) compares it with the early version on larger nets, and prints the table of [`RR-12`](#rr-12). Its last line is the one to remember: 20,000 people, 159,910 slips, and all distances right. **How would you notice?** Not by looking at results. Count what goes into the queue, and compare it with the number of vertices. One `assert queued <= len(graph)` in a test finds it on the smallest net with a circle.

The other programs of this page print their tables too: `slow.py`, `payload.py`, `uses.py`, `cards.py`, `checks.py`, and `count.py` and `speed.py`, which first need a C compiler, the tool that turns the `.c` files into programs (on a Mac it comes with `xcode-select --install`).

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that have run -->
**1.** Jurek has five shortest ways to the school. Change step 1 so that it counts them for everybody.

<details><summary>Answer</summary>

A call to somebody in the next ring brings a further way, even if it isn't the first one. The number of ways is the sum over all who call from the ring before. When a person's own turn comes, their sum is complete, because the whole ring before them is through.

```python
"""Exercise 1: how many shortest ways lead to each person?"""
from collections import deque
from step1 import graph


def count_ways(graph, start):
    ring, ways, queue = {start: 0}, {start: 1}, deque([start])
    while queue:
        person = queue.popleft()
        for friend in graph[person]:
            if friend not in ring:
                ring[friend] = ring[person] + 1
                ways[friend] = 0
                queue.append(friend)
            if ring[friend] == ring[person] + 1:         # also the second, third ... call counts
                ways[friend] += ways[person]
    return ways


if __name__ == "__main__":
    print(count_ways(graph, "Adebayo"))
```

```text
$ python3 ex1.py
{'Adebayo': 1, 'Bela': 1, 'Cem': 1, 'Dara': 1, 'Emil': 1, 'Fenna': 4, 'Gitta': 1, 'Hugo': 4, 'Sibel': 1, 'Jurek': 5}
```

</details>

**2.** Ada has Ben's number, Ben has Cleo's and Dan has Ada's, and nobody has it the other way round. Ada spreads some news. What does Sibel's rule do if everybody asks the people on their own list, and how do you repair it?

<details><summary>Answer</summary>

Dan asks Ada and learns something that nobody would have told him, and Ben never gets it, because he only has Cleo's number. Asking has to go against the direction of the calls, so everybody needs the list of those who would call **them**.

```python
"""Exercise 2: numbers that only one side has. Telling reads who I call, asking reads who calls me."""
from step1 import search


def turn_round(calls):
    callers = {person: [] for person in calls}
    for person, friends in calls.items():
        for friend in friends:
            callers[friend].append(person)
    return callers


def ask(lists, start):
    ring, number, new = {start: 0}, 0, [start]
    while new:
        new = [p for p in lists if p not in ring and any(ring.get(f) == number for f in lists[p])]
        number += 1
        ring.update((p, number) for p in new)
    return ring


calls = {"Ada": ["Ben"], "Ben": ["Cleo"], "Cleo": [], "Dan": ["Ada"]}      # Dan has Ada's number, nobody has Dan's
print("telling           ", search(calls, "Ada"))
print("asking, same lists", ask(calls, "Ada"))
print("asking, turned    ", ask(turn_round(calls), "Ada"))
assert ask(turn_round(calls), "Ada") == search(calls, "Ada")
```

```text
$ python3 ex2.py
telling            {'Ada': 0, 'Ben': 1, 'Cleo': 2}
asking, same lists {'Ada': 0, 'Dan': 1}
asking, turned     {'Ada': 0, 'Ben': 1, 'Cleo': 2}
```

</details>

**3.** Some steps cost nothing, such as a call within the same house. All others cost 1. Find the smallest cost to every place with nothing more than a queue.

<details><summary>Answer</summary>

Two rings at most stand in the queue, and the smaller one in front. A free step leads to somebody in the **same** ring, so that person belongs to the front. A place can now be improved after it was marked: the shop is found for 1, and then for 0 over the cellar.

```python
"""Exercise 3: some steps are free. Free ones go to the front of the queue, the others to its end."""
from collections import deque


def search(roads, start):
    cost, queue = {start: 0}, deque([start])
    while queue:
        place = queue.popleft()
        for other, price in roads[place]:                # price is 0 or 1
            if other not in cost or cost[place] + price < cost[other]:
                cost[other] = cost[place] + price
                (queue.append if price else queue.appendleft)(other)
    return cost


roads = {"home": [("shop", 1), ("stairs", 0)], "stairs": [("cellar", 0)], "cellar": [("shop", 0), ("street", 1)],
         "shop": [("street", 1)], "street": []}
print(search(roads, "home"))
assert search(roads, "home") == {"home": 0, "stairs": 0, "cellar": 0, "shop": 0, "street": 1}
```

```text
$ python3 ex3.py
{'home': 0, 'shop': 0, 'stairs': 0, 'cellar': 0, 'street': 1}
```

</details>

**4.** How many calls apart are two families of the corner on average? Compute it for all starts in a single pass, as in [`BO-17`](#bo-17).

<details><summary>Answer</summary>

Every family starts its own piece of news, and a number holds one bit for each of them. Three signs work on all bits at once: `1 << i` is the number in which only bit i is 1, `a | b` has every bit that a or b has, and `a & ~b` keeps the bits of a that b doesn't have, here the news that's new. A new bit at a person means: this news has needed as many rings as we're counting. So the new bits of a ring are the pairs that far apart.

```python
"""Exercise 4: ten searches in one pass. Bit i of a number says: the news of person i has arrived here."""
from step1 import graph, search


def all_at_once(graph):
    names = list(graph)
    known = {name: 1 << i for i, name in enumerate(names)}
    fresh, total, pairs, ring, checks = dict(known), 0, 0, 0, 0
    while any(fresh.values()):
        ring += 1
        arrived = dict.fromkeys(names, 0)
        for person in names:
            if fresh[person]:
                for friend in graph[person]:
                    checks += 1
                    arrived[friend] |= fresh[person]     # up to ten pieces of news in one step
        for name in names:
            fresh[name] = arrived[name] & ~known[name]
            known[name] |= fresh[name]
            pairs += bin(fresh[name]).count("1")
            total += ring * bin(fresh[name]).count("1")
    return total, pairs, checks


total, pairs, checks = all_at_once(graph)
print(f"{pairs} pairs, {total / pairs:.2f} calls apart on average, {checks} checks instead of {10 * 30}")
assert total == sum(sum(search(graph, person).values()) for person in graph)
```

```text
$ python3 ex4.py
90 pairs, 1.91 calls apart on average, 117 checks instead of 300
```

</details>

# Reference
What people get wrong, words and sources.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | To look things up | Eight sentences that sound right and aren't -->
| People say | What's true |
|---|---|
| "It doesn't matter where I set the mark" | The answer stays right, and the queue grows from one entry per vertex to one per edge ([`RR-12`](#rr-12)) |
| "BFS finds the shortest way" | The one with the fewest steps. If steps have different lengths, that's another way ([`UB-10`](#ub-10)) |
| "The queue holds one ring" | Up to two, the smaller number in front ([`LO-07`](#lo-07)) |
| "From both ends, I can stop at the first touch" | If whole rings take turns. One person at a time gave a way that was too long in 472 of 14,663 random pairs ([`BO-16`](#bo-16)) |
| "A bitmap makes it faster" | It saves memory. In the measurement of this page it was a tie with bytes ([`TC-14`](#tc-14)) |
| "The search has to look at every edge" | When asking, one yes is enough. 10.6 % of the checks were left in the even town ([`BO-15`](#bo-15)) |
| "With marks it always ends" | Only if the net does ([`RC-20`](#rc-20)) |
| "3.57 steps between any two people" | An average, estimated, among people active on Facebook in 2016, and it counts the people in between. The steps are 4.57 ([`RC-19`](#rc-19)) |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | Ten words that Level 1 doesn't explain, each in one sentence -->
The eight words of the town stand in [`ID-04`](#id-04).

| Word | Meaning |
|---|---|
| Barrier | a point where all workers wait until the last one has arrived |
| Bidirectional search | one search from the start and one from the goal, until they touch |
| Bipartite | can be split into two sides so that every edge leads to the other side |
| Direction-optimizing | telling in small rings, asking in large ones |
| Frontier | the ring whose turn it is |
| Multi-source | several starts in one queue, or many searches in one pass: both are called so |
| n, m | the number of vertices, and of entries on all lists |
| State space | a net whose vertices are situations and whose edges are moves |
| Top-down, bottom-up | those who are reached look at their neighbors, or those who aren't |
| Visited bitmap | one bit per vertex: reached or not |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Beamer, Asanović, Patterson, "Direction-Optimizing Breadth-First Search", SC 2012 [link](http://www.scottbeamer.net/pubs/beamer-sc2012.pdf) | `read` |
| <a id="r2"></a>2 | NetworkX 3.7, `_bidirectional_pred_succ` in unweighted.py [link](https://raw.githubusercontent.com/networkx/networkx/networkx-3.7/networkx/algorithms/shortest_paths/unweighted.py) | `read` |
| <a id="r3"></a>3 | Wang, Conrad, Shah (LinkedIn), "Using Set Cover to Optimize a Large-Scale Low Latency Distributed Graph", HotCloud 2013 [link](https://www.usenix.org/system/files/conference/hotcloud13/hotcloud13-wang.pdf) | `read` |
| <a id="r4"></a>4 | Then and others, "The More the Merrier: Efficient Multi-Source Graph Traversal", PVLDB 8(4), 2014 [link](http://www.vldb.org/pvldb/vol8/p449-then.pdf) | `read` |
| <a id="r5"></a>5 | Graph 500, top ten of the BFS list of November 2026 [link](https://graph500.org/) | `read` |
| <a id="r6"></a>6 | Graph 500, Benchmark Specification [link](https://graph500.org/?page_id=12) | `read` |
| <a id="r7"></a>7 | Linux 7.4, kernel/locking/lockdep.c, `struct circular_queue` and `__bfs` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/kernel/locking/lockdep.c) | `read` |
| <a id="r8"></a>8 | Boqun Feng, "lockdep: Optimize the memory usage of circular queue", Linux commit 6d1823ccc480, September 2020 [link](https://api.github.com/repos/torvalds/linux/commits/6d1823ccc480866e571ab1206665d693aeb600cf) | `read` |
| <a id="r9"></a>9 | Tetsuo Handa, "lockdep: Allow tuning tracing capacity constants", Linux commit 5dc33592e955, April 2021 [link](https://api.github.com/repos/torvalds/linux/commits/5dc33592e95534dc8455ce3e9baaaf3dae0fff82) | `read` |
| <a id="r10"></a>10 | Linux 7.4, lib/Kconfig.debug, `LOCKDEP_CIRCULAR_QUEUE_BITS` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/lib/Kconfig.debug) | `read` |
| <a id="r11"></a>11 | Edunov, Bhagat, Burke, Diuk, Filiz, "Three and a half degrees of separation", Facebook Research, February 2016 [link](https://research.facebook.com/blog/2016/2/three-and-a-half-degrees-of-separation/) | `read` |
| <a id="r12"></a>12 | Lee, Leonard, Wang, Loguinov, "IRLbot: Scaling to 6 Billion Pages and Beyond", WWW 2008 [link](http://irl.cs.tamu.edu/people/hsin-tsang/papers/www2008.pdf) | `read` |
| <a id="r13"></a>13 | Moore, "The Shortest Path Through a Maze", Proceedings of an International Symposium on the Theory of Switching, 1959: one of the first descriptions of this search | `lit` |
