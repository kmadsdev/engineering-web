<!-- HP-04.50 | deep | L -->
# Shortest Paths (Dijkstra, Bellman-Ford, A*)
`HP-04.50` [Data Structures & Algorithms](../../README.md) › Algorithms › Graph Algorithms · about 78 minutes

A shortest path is the cheapest way from one place to another when every road has its own cost: minutes, kilometers, battery, money. Map services, delivery fleets, games and the routers of the internet compute such ways all day. After this page you can explain at dinner why a circled number never changes, write the three classic searches and test them, and say how a map service answers for a whole continent in a tenth of a millisecond.

**Needs**: [Breadth-First Search](../breadth-first-search/README.md), [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md), [Graph Representations](../../graphs/graph-representations/README.md). **Leads to**: [Interior Routing (OSPF)](../../../networking/routing/interior-routing/README.md), [Minimum Spanning Trees](../minimum-spanning-trees/README.md), [Maximum Flow](../maximum-flow/README.md), [Design Maps & Navigation](../../../system-design/hard-system-problems/design-maps-navigation/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Map under Glass</a></td><td>How one simple rule finds the fastest way without trying all of them</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Circle Is Final</a></td><td>Why the smallest number can't get better, and why a number without a circle still can</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Road That Gives Something Back</a></td><td>When a circled number can be wrong after all</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Looking East</a></td><td>A guess that never says too much, and why the far clinic needs no village streets</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Pencil to Program</a></td><td>The same table inside a computer, its nine words, and where you met it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 25 minutes</td></tr>
    <!-- Relaxation -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Relaxation</h3>
    <h8>One question</h8></td>
    <td nowrap><code>RL-06</code></td><td><a href="#rl-06">Relaxation</a></td><td>Where counting steps goes wrong, and the comparison that all three algorithms share</td></tr>
    <!-- Dijkstra's Algorithm -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Dijkstra's Algorithm</h3>
    <h8>Smallest first</h8></td>
    <td nowrap><code>DJ-07</code></td><td><a href="#dj-07">Dijkstra's Algorithm</a></td><td>The whole search in 17 lines, and what each circle costs</td></tr>
    <tr><td nowrap><code>DJ-08</code></td><td><a href="#dj-08">The Proof</a></td><td>Why a circle is final, and the one line that needs roads above zero</td></tr>
    <tr><td nowrap><code>DJ-09</code></td><td><a href="#dj-09">Old Slips & the Way Back</a></td><td>Why nobody corrects the pile, and how one name per place holds all ways</td></tr>
    <!-- Negative Weights -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Negative Weights</h3>
    <h8>Roads that give back</h8></td>
    <td nowrap><code>NE-10</code></td><td><a href="#ne-10">Negative Weights</a></td><td>The smallest map on which Dijkstra is wrong, and what a repair costs</td></tr>
    <tr><td nowrap><code>NE-11</code></td><td><a href="#ne-11">Bellman-Ford</a></td><td>Asking all roads, n - 1 rounds at most, and what each round is sure of</td></tr>
    <tr><td nowrap><code>NE-12</code></td><td><a href="#ne-12">Negative Cycles & Currencies</a></td><td>How a change in round n proves an endless loop, and how to find it</td></tr>
    <!-- Goal-Directed Search -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Goal-Directed Search</h3>
    <h8>A guess for the rest</h8></td>
    <td nowrap><code>GD-13</code></td><td><a href="#gd-13">A* Search</a></td><td>One more number per slip, and the search leans toward the goal</td></tr>
    <tr><td nowrap><code>GD-14</code></td><td><a href="#gd-14">Admissible & Consistent Guesses</a></td><td>What the guess may do wrong, with a count of the wrong answers</td></tr>
    <tr><td nowrap><code>GD-15</code></td><td><a href="#gd-15">Search from Both Ends</a></td><td>Two small disks instead of a large one, and the moment in which it may stop</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>Which search when</h8></td>
    <td nowrap><code>CH-16</code></td><td><a href="#ch-16">Choosing an Algorithm</a></td><td>Costs, conditions and the case in which each one loses</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- Step by Step -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Step by Step</h3>
    <h8>What lies in the heap at each moment</h8></td>
    <td nowrap><code>SM-17</code></td><td><a href="#sm-17">Two Searches in Slow Motion</a></td><td>Eight circles from the Station to the Hospital, with every crossed-out number</td></tr>
    <!-- Memory & Queue -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Memory & Queue</h3>
    <h8>What a search reads and writes</h8></td>
    <td nowrap><code>BU-18</code></td><td><a href="#bu-18">Roads & Slips as Bytes</a></td><td>Three arrays for the map, and one number per slip that sorts itself</td></tr>
    <tr><td nowrap><code>BU-19</code></td><td><a href="#bu-19">Counting Old Slips</a></td><td>How much the simple pile wastes, and on which nets it hurts</td></tr>
    <tr><td nowrap><code>BU-20</code></td><td><a href="#bu-20">Time per Crossing</a></td><td>What the order costs, measured against a search that needs none</td></tr>
    <tr><td nowrap><code>BU-21</code></td><td><a href="#bu-21">Buckets & the Sorting Barrier</a></td><td>How to do without a heap, and what the new algorithm of 2025 changes</td></tr>
    <!-- Route Planning -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Route Planning</h3>
    <h8>Work done the night before</h8></td>
    <td nowrap><code>RP-22</code></td><td><a href="#rp-22">Landmarks</a></td><td>One map, five searches, and a guess that comes from stored numbers</td></tr>
    <tr><td nowrap><code>RP-23</code></td><td><a href="#rp-23">Contraction Hierarchies</a></td><td>Shortcuts that never existed, a search that only climbs, and what it does for a continent</td></tr>
    <tr><td nowrap><code>RP-24</code></td><td><a href="#rp-24">Traffic</a></td><td>What happens to all this preparation when a jam changes the minutes</td></tr>
    <tr><td nowrap><code>RP-25</code></td><td><a href="#rp-25">Turns & Departure Times</a></td><td>When a place isn't one vertex any more, and when leaving later means arriving earlier</td></tr>
    <!-- Limits & Networks -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Limits & Networks</h3>
    <h8>Where numbers end</h8></td>
    <td nowrap><code>LI-26</code></td><td><a href="#li-26">Infinity & Rounding</a></td><td>How the longest road in the world becomes the shortest</td></tr>
    <tr><td nowrap><code>LI-27</code></td><td><a href="#li-27">Routers</a></td><td>The same two algorithms between machines that can't see the whole map</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>The shortest way into history</h8></td>
    <td nowrap><code>RC-28</code></td><td><a href="#rc-28">Twenty Minutes in a Café, 1956</a></td><td>How Dijkstra found it, and what his paper doesn't contain</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">The ARPANET Changes Its Algorithm, 1979</a></td><td>Ten years of rumors between routers, and the day everybody got the map</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Uber Leaves Its Shortcuts, 2015</a></td><td>An excellent preparation that came twelve hours too late for the traffic</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 10 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one question to a small town</h8></td>
    <td nowrap><code>BY-31</code></td><td><a href="#by-31">Five Steps</a></td><td>All roads, Dijkstra, A*, Bellman-Ford and both ends</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>Stopping too early, a road below zero, and an infinity with an end</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>Roadworks, two stations, a forbidden turn and a tall truck</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Quick answers</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">Common Mistakes</a></td><td>What people get wrong about shortest paths</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Glossary</a></td><td>The words that the table of Level 1 doesn't have</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small ambulance station with a road map under glass. No computer needed.

<a id="id-01"></a>
## `ID-01` The Map under Glass
<!-- The Idea | A scene | How one simple rule finds the fastest way without trying all of them -->
Ginevra sits at a table with a road map under a glass plate, and writes on the glass with a grease pencil. Outside, Otso waits in the car with a patient. Which way to the hospital is the fastest today?

![A small brick building with a stepped front, a roller door, a white door and a cross on the wall, on a lawn under a blue sky](./figures/ambulance-station.jpg)

*Figure 1: The former ambulance station of Peak Hill. One car, one door, and somebody inside who has to know the roads. Photo: D0a5l0e6, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Former_Ambulance_Station_Peak_Hill_2.jpg). Scaled down.*

The map has eight places. At each road she has written this morning's minutes.

![Eight places joined by ten roads with their minutes. From the Station: Mill 4, Church 9, Quarry 5. Mill to Church 3, Mill to Market 10, Church to Market 5, Church to Bridge 8, Market to Hospital 6, Bridge to Hospital 2, Quarry to Farm 4](./figures/map.svg)

*Figure 2: The question. Nobody can see at a glance which way from the Station to the Hospital is the fastest.*

She could write down every possible way and add up its minutes. With a whole country that would never end. So she writes a 0 at the Station and circles it. From there the Mill is 4 minutes away, the Quarry 5 and the Church 9. She writes these numbers at the places, without circles. Then it's always the same:

1. **Take the smallest number that has no circle yet, and circle it.**
2. **Look from there along each road: is it faster through here?** If so, cross out the old number and write the new one.

The smallest is the Mill's 4. From the Mill it's 3 minutes to the Church: 4 + 3 = 7. There stood a 9. She crosses it out and writes 7.

![The same map with all numbers in circles: Station 0, Mill 4, Quarry 5, Church 7 beside a crossed-out 9, Farm 9, Market 12 beside a crossed-out 14, Bridge 15, Hospital 17 beside a crossed-out 18. The way Station, Mill, Church, Bridge, Hospital is thick](./figures/done.svg)

*Figure 3: The answer. The fastest way has four roads, although there are ways with three.*

The eighth circle is the Hospital's: 17 minutes. She also notes at each place from where its number came: at the Hospital the Bridge, at the Bridge the Church, at the Church the Mill, at the Mill the Station. Read backwards, that's the way. "Mill, Church, Bridge," she calls out of the window, and Otso drives.

<a id="id-02"></a>
## `ID-02` The Circle Is Final
<!-- The Idea |  | Why the smallest number can't get better, and why a number without a circle still can -->
Why may she circle the smallest number at once? Couldn't a better way to the Mill turn up later?

It would have to come through some other place on her map. But all the others without a circle have larger numbers than 4 already, and from there the way would go on and cost even more. **No road gives minutes back.** So nothing can come in below the smallest.

A number *without* a circle is only the best way so far. Otso learns that on a busy day:

![Three pictures. Otso hears that the Hospital has the number 18 and wants to leave. Ginevra says that the Bridge with 15 comes first. From the Bridge the Hospital gets 15 plus 2, 17, and she tells him to go](./figures/early.svg)

*Figure 4: The first number at the goal isn't the answer. The first circle is.*

The 18 came over the Market, and there is such a way. But the Bridge still had a 15, so something better could come from there. And it did. If Otso had left at the 18, he'd have lost a minute, and nobody would have noticed.

<a id="id-03"></a>
## `ID-03` A Road That Gives Something Back
<!-- The Idea |  | When a circled number can be wrong after all -->
In spring the station gets an electric ambulance. Now the numbers on the map aren't minutes any more. They say **how many percent of the battery a road uses**, and she looks for the way that uses the least. Every road takes time, so a road of minus four minutes can't exist. But on a long way down the motor charges the battery. From the Pass down to the Lake 4 percent come back, so she writes -4 on this road.

![Three pictures. Ginevra has 3 for the Lake and 5 for the Pass and circles the 3. Otso says that the car charges on the way down, 4 come back. Over the Pass the Lake costs 5 minus 4, which is 1, but it was circled at 3](./figures/battery.svg)

*Figure 5: The rule "the smallest is final" breaks with the first road that gives something back.*

Two roads leave the Station here, one to the Lake for 3 and one up to the Pass for 5. The Lake was circled at 3, and the way over the Pass costs only 5 - 4 = 1.

What helps is patience: **don't circle anything. Ask every road the question "is it cheaper through here?", then ask all of them again, until a whole round changes nothing.**

![The battery map three times. Round 1: Lake 3 and Pass 5. Round 2: from the Pass the Lake gets 1 instead of 3, and the Village behind it 5. Round 3: the Village gets 3 instead of 5](./figures/rounds.svg)

*Figure 6: The patient way. Orange roads have just improved something. Round 4 changes nothing, so it's done.*

That's right with such roads too. In one case it never ends: if somebody could drive a loop and come home with more battery than before, each further round would be "cheaper". No mountain allows that. Whoever comes home has climbed as much as they rolled down, and the climb always takes more than the way down gives back. But with money, as you'll see, such loops do exist, and people look for them.

<a id="id-04"></a>
## `ID-04` Looking East
<!-- The Idea |  | A guess that never says too much, and why the far clinic needs no village streets -->
Back to minutes. Ginevra also circled the Quarry and the Farm. They lie in the west, the Hospital in the east. Her circles grow in all directions, like a ring on water.

So she helps herself with a guess. For every place she measures with a ruler how far the Hospital is as the crow flies. No road around here allows more than one kilometer a minute, so 10 kilometers are at least 10 minutes. She adds this guess to the number and always takes the place with the smallest **sum**.

![Above, eight circled places without a guess. Below, five circles with the guess: Station 0 plus 12, Mill 4 plus 10, Church 7 plus 7, Bridge 15 plus 1, Hospital 17. The Market with 12 plus 6 is 18 and the Quarry with 5 plus 16 is 21, both without a circle](./figures/guess.svg)

*Figure 7: The same answer with five circles instead of eight. The Quarry's sum is 21, more than the 17 of the whole trip, so its turn never comes.*

The guess has to follow one rule: **it may say too little, but never too much.** One day somebody reports a traffic jam at the Bridge that doesn't exist, and Ginevra writes a 5 there instead of the 1. Now the Bridge has 15 + 5 = 20, and the Market's 12 + 6 = 18 comes first. Over the Market the Hospital gets its circle at 18, and the way with 17 is never seen.

And then there's the clinic for burns, 300 kilometers away. Ginevra doesn't look at each village street on the way. She goes through the town to the main road, along it, and only at the end back into small streets.

![A net of small streets on the left with the start, one on the right with the goal, and a thick main road above that joins them. The way goes up to it, along it and down again. A village in the middle isn't touched](./figures/far.svg)

*Figure 8: Long trips use the same few main roads. Whoever knows them beforehand has next to nothing to search.*

A map service can do the same without trusting experience. It works out beforehand which roads are the important ones, so carefully that the answer is still the fastest way on its map.

<a id="id-05"></a>
## `ID-05` From Pencil to Program
<!-- The Idea |  | The same table inside a computer, its nine words, and where you met it today -->
A computer does what Ginevra does, with the same two rules.

| On the glass plate | In the computer | In one sentence |
|---|---|---|
| A place on the map | **Vertex** | One thing in the net: a crossing, a town, a router |
| A road | **Edge** | A connection between two of them |
| The minutes on it | **Weight**, or cost | What it takes to use this connection |
| The number in pencil | **Label** | The best cost known so far from the start to this place |
| "Is it faster through here?" and crossing out | **Relaxation** | The one question that all searches of this page ask |
| "The smallest without a circle" | **Priority queue** | A pile that always hands out the smallest number first |
| The circle | **Settled** | This label is final |
| The guess with the ruler | **Heuristic** | A quick estimate of the rest of the way |
| The way read backwards | **Shortest path** | The sequence of roads with the smallest sum |

- **Where the picture stops being true.** Ginevra sees the whole map at once, but a program only sees the roads of one place at a time. Real minutes change while the car is on the road. Turning costs nothing on her map, and in a town a left turn can cost more than the street.
- **Where you've met it.** The blue line in a map app is such a way. So is the walk of a figure in a computer game around a house. In many companies, the machines that pass your data on (routers) use Ginevra's rule too.

**In one breath**: As long as no road gives anything back, always go on from the place with the smallest number, because no other way can still undercut it. From there ask at each road whether it's faster through here, and stop when the goal has its circle. A guess that never says too much saves most of the circles, and knowing the main roads beforehand saves nearly all of them.

What does a program need so that "the smallest without a circle" is quick, even with a million places?

# Level 2: How it works
The same eight places as a program, and thousands of random towns that test it. The words of this level:

- A **dictionary** finds a value by its name, here `minutes["Church"]`, without searching ([Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md)).
- A **heap** is a pile that gives out its smallest entry quickly. Python has one ready: `heappush` puts something in, `heappop` takes the smallest out ([Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md)).
- A **slip** is an entry in this pile: a number and the place it belongs to.
- **n** is the number of places, **m** the number of roads, counted once per direction. **O(m log n)** says how the work grows with them ([Big O](../../asymptotic-analysis/big-o-omega-theta/README.md)).
- A **loop** is a way that ends where it began, also called a cycle. It has nothing to do with the circle around a number.
- **Infinity** stands at a place that has no number yet.

One search goes like this:

1. The start gets the number 0, and a slip with it goes on the pile.
2. Take the slip with the smallest number. If its place has a circle already, throw the slip away.
3. Circle the place. If it's the goal: done.
4. Ask at each of its roads: is my number plus this road less than the number at the other end? If yes, write the new number, note where it came from, and put a slip on the pile.
5. Go on with 2 until the pile is empty.

![The parts of the program just after the Mill got its circle. The Mill's roads to Station, Church and Market. The pile with 5 Quarry, 7 Church, an old 9 Church and 14 Market. A table with minutes, origin and circle for each place, in which Church 7 and Market 14 have just been written](./figures/parts.svg)

*Figure 9: All that the program keeps, in the moment after the Mill's circle. The pile is drawn in order here. How it really lies in memory is shown in [`SM-17`](#sm-17).*

## Reference map
| Parameter | Value | Origin |
|---|---|---|
| Ginevra's map | 8 places, 10 roads that can be driven both ways: n = 8, m = 20 | set |
| Its minutes | Station-Mill 4, Station-Church 9, Mill-Church 3, Station-Quarry 5, Quarry-Farm 4, Church-Market 5, Mill-Market 10, Market-Hospital 6, Church-Bridge 8, Bridge-Hospital 2 | set |
| Its answers | Station 0, Mill 4, Quarry 5, Church 7, Farm 9, Market 12, Bridge 15, Hospital 17 | calc |
| Guess for the rest | Kilometers as the crow flies, rounded down, at 1 km per minute: Station 12, Mill 10, Church 7, Quarry 16, Farm 17, Market 6, Bridge 1, Hospital 0 | calc |
| Battery map | One-way: Station to Lake 3, Station to Pass 5, Pass to Lake -4, Lake to Village 2 | set |
| The street maps | A chessboard of streets with 10 to 30 seconds per block. Every fifth line is a main road with 5 to 7 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="rl-06"></a>
## `RL-06` Relaxation
<!-- Relaxation | One question | Where counting steps goes wrong, and the comparison that all three algorithms share -->
[Breadth-First Search](../breadth-first-search/README.md) finds the way with the fewest roads. It works with a waiting line: first everybody who is one road away, then everybody who is two roads away. On Ginevra's map it reaches the Hospital after three roads, Station, Mill, Market, Hospital, and that takes 4 + 10 + 6 = 20 minutes. The best way has four roads and takes 17. **As soon as one road is longer than another, "reached first" and "reached fastest" are two different things.**

One could cut each road into pieces of one minute. Then all steps are equal, and the waiting line is right again. But a road of 300 minutes becomes 300 pieces, and nearly all of them are just road without a crossing. Dijkstra's algorithm gives the same answer without looking at the empty minutes.

What all the searches on this page do instead is one comparison:

```python
if minutes[u] + cost < minutes[v]:     # faster through here?
    minutes[v] = minutes[u] + cost
```

It's called **relaxing** the road from `u` to `v`, and it can't do any harm: a number is always the length of a way that really exists. Asked often enough, on any roads in any order, it leads to the right numbers. The order only decides how often you have to ask. The first program of [`BY-31`](#by-31) asks all roads, round after round, until nothing changes. With the list of roads from the first to the last it needs 40 questions, with the same list from the last to the first 100. Both times the answers are right. Read backwards, the list asks about Bridge to Hospital first, when the Bridge has no number yet, and a new number moves only one or two roads per round. So the whole art lies in asking each road at the right moment: after the number at its beginning is final. Dijkstra's order does that, and needs each road at most once per direction, 20 questions.

<a id="dj-07"></a>
## `DJ-07` Dijkstra's Algorithm
<!-- Dijkstra's Algorithm | Smallest first | The whole search in 17 lines, and what each circle costs -->
Ginevra's rule as a program. `slips` is the pile, `circled` the set of final places (a set holds each thing at most once and finds it quickly), and `graph[u]` lists the roads out of `u`.

```python
def dijkstra(graph, start, goal=None):
    minutes, came_from = {start: 0}, {}
    circled, slips = set(), [(0, start)]
    while slips:
        now, u = heappop(slips)            # the smallest number of all
        if u in circled:
            continue                       # an old slip: u got a better number since
        circled.add(u)
        if u == goal:
            break                          # circled, so final
        for v, cost in graph.get(u, ()):
            if cost < 0:
                raise ValueError(f"{u} to {v} costs {cost}: Dijkstra can't use that")
            if now + cost < minutes.get(v, INF):
                minutes[v], came_from[v] = now + cost, u
                heappush(slips, (now + cost, v))
    return minutes, came_from, circled
```

- **Without a goal it finds all of them.** The search to one place finds the way to every nearer place too. If `goal` is `None`, the pile runs empty, and there's a number for everything that can be reached.
- **Stop at the circle, not at the number.** The `break` stands behind `circled.add(u)`. If it stood further down, where the goal gets its first number, the answer would be 18 ([`BY-32`](#by-32) tries it).
- **What it costs.** Each place is circled once, and each road is asked once per direction. Each question can bring one slip, and putting a slip in or taking it out of a pile of k slips takes about log k steps: 10 for a thousand slips, 20 for a million. In all that's O((n + m) log n). On a road map, where a crossing has only a handful of roads, that's O(n log n).
- **A place that isn't in `minutes` can't be reached.** That's an answer too, and `way` returns `None` for it.

The algorithm carries the name of Edsger Dijkstra, who found it in 1956 at a café table ([`RC-28`](#rc-28)).

<a id="dj-08"></a>
## `DJ-08` The Proof
<!-- Dijkstra's Algorithm |  | Why a circle is final, and the one line that needs roads above zero -->
"Nothing can come in below the smallest" is nearly a proof. Here it is in full, because each of its lines returns later on this page when something breaks.

Suppose the search circles a wrong number at some time. Let `u` be the **first** place to which that happens, and d its number. Then all earlier circles are right, and there's a better way to `u`, shorter than d.

![An area of circled places with the start and x inside. A way leads from the start to x, leaves the area to y, and goes on to u, which is about to be circled](./figures/proof.svg)

*Figure 10: The supposed better way has to leave the circled area somewhere. There it already has a smaller number than u.*

1. This way begins at the start, which has a circle, and ends at `u`, which has none. So somewhere it leaves the circled places for the first time, over a road from `x` (circled) to `y` (not circled).
2. `x` was circled earlier, so its number is right. When it got its circle, the road to `y` was asked. So the number of `y` is at most as large as the better way up to `y`.
3. The rest of the way, from `y` to `u`, costs **zero or more**. So the number of `y` is at most the length of the whole better way, and that's less than d.
4. But then `y` had a smaller number than `u`, and the pile would have given out `y` first. (If `y` is `u` itself, its number would be less than d, which can't be either.) So no circle is ever wrong.

Line 3 is the only one that needs the minutes to be zero or more, and zero is fine. A program tested the whole claim, too: it goes through all small one-way maps, and compares Dijkstra's algorithm and the patient one of [`NE-11`](#ne-11), Bellman-Ford, with a third program that simply tries all ways. They agree on all 15,625 maps with three places and lengths from 0 to 3, and on all 531,441 with four places and lengths 0 and 1, with their loops, dead ends and places that can't be reached.

<a id="dj-09"></a>
## `DJ-09` Old Slips & the Way Back
<!-- Dijkstra's Algorithm |  | Why nobody corrects the pile, and how one name per place holds all ways -->
When the Church gets its 7, the slip with the 9 still lies in the pile. A heap can only give out its smallest entry quickly. Finding a certain slip somewhere in the middle would mean looking at all of them.

- **So the old slip stays where it is.** The new one with the 7 comes out first, because it's smaller. When the 9 appears later, the Church has its circle, and `if u in circled: continue` throws it away.
- **The price is a longer pile.** Each road is asked once per direction, and each question writes at most one slip, so there are never more than m + 1. On a street map about one slip in eight is an old one, as [`BU-19`](#bu-19) counts.
- **The other way** is a table that says where in the heap each place stands. Then its slip can be changed in place, and there's never more than one per place. [Heaps & Priority Queues](../../trees/heaps-priority-queues/README.md#ce-23) builds such a heap. It saves memory on dense nets. On road maps most programs are content with old slips.

**The way back** needs one name per place, `came_from`. It's overwritten together with the number, so it always belongs to the best way so far. All these names together form a tree: from the start, the root, the ways branch out and never meet again, as the orange roads in the slow motion of [`SM-17`](#sm-17) show. One search holds the fastest ways to all circled places, and that costs n names, not n lists of roads.

If two ways are equally fast, the first one found stays, because the comparison is `<` and not `<=`. Which one that is depends on the order of the roads in the lists. Whoever compares two programs should compare the minutes, not the ways.

<a id="ne-10"></a>
## `NE-10` Negative Weights
<!-- Negative Weights | Roads that give back | The smallest map on which Dijkstra is wrong, and what a repair costs -->
A road that gives something back has a negative weight: battery on a way down, a payment, a discount for taking two flights together. Line 3 of the proof fails, and with it the circle.

A program searched all maps with two and three places and lengths from -2 to 2:

```text
$ python3 checks.py negative
46,692 maps of 2 and 3 places with lengths from -2 to 2
a paying loop that can be reached from the start in 31,866: Bellman-Ford reports each one, and no other
the other 14,826: Bellman-Ford is always right, circling early is wrong on 514
no paying loop anywhere in 14,466: with lifted roads Dijkstra is right on all of them
smallest of them: 3 roads 0 to 1: 0, 0 to 2: 0, 2 to 1: -1
  circling early says 0 for place 1, right is -1
```

"Circling early" is Dijkstra's algorithm that never opens a circled place again. For it three places and three roads are enough, just like Station, Pass and Lake. Fewer can't be: with two roads there's only one way to each place. **The answer is wrong, and there's no error.** That's why `step2.py` refuses a negative road as soon as it sees one. Libraries, the ready-made collections of such programs, differ here. So it's worth reading the manual of yours:

| Library | What it does with a negative road |
|---|---|
| Boost Graph 1.90 (C++) | throws `negative_edge` when the search looks at such a road |
| NetworkX 3.7 (Python) | stops with "Contradictory paths found: negative weights?", but only when a finished place would get a better number |
| A short program without such a check, as in [`BY-32`](#by-32) | nothing. The number is wrong |

Sources: [[1]](#r1)[[2]](#r2)

**Can't one simply allow a circled place to be opened again?** Yes: instead of keeping a set of circles, the program only asks whether a slip is older than the number. The check above ran this forgiving version too, and it was right on every map without a paying loop. But it has two weak points.

- **It may not stop at the goal.** Only the empty pile ends it. If it stopped when the Lake comes out of the pile, it would say 3 as well.
- **It can become terribly slow**, because one late improvement makes it do everything behind it again. On a map built for this purpose (`checks.py explode`), with 33 places, it takes 196,606 places out of the pile instead of 33. Two more places double the work.

For negative roads there's a better method, and it comes next.

<a id="ne-11"></a>
## `NE-11` Bellman-Ford
<!-- Negative Weights |  | Asking all roads, n - 1 rounds at most, and what each round is sure of -->
Ginevra's patient method: circle nothing, ask all roads, round after round. The only question is when to stop.

**After round k, every place has a number at least as good as the best way with k roads.** After the first round that's true for all ways with one road. If it's true for k roads, the next round appends one more road to each of these ways. And a best way never visits a place twice, unless a loop pays, so it has at most n - 1 roads. After n - 1 rounds everything is final.

On the battery map, with its roads asked in the order Lake-Village, Pass-Lake, Station-Lake, Station-Pass, each round moves things by one road only:

| Round | Lake | Pass | Village | What happened |
|---:|---:|---:|---:|---|
| 0 | - | - | - | Only the Station has a number, 0 |
| 1 | 3 | 5 | - | The two roads from the Station |
| 2 | **1** | 5 | 5 | Village through Lake: 3 + 2. Then Lake over the Pass: 5 - 4 |
| 3 | 1 | 5 | **3** | Village through the better Lake: 1 + 2 |
| 4 | 1 | 5 | 3 | Nothing changes: done |

With four places n - 1 = 3 rounds are enough, and here all three are needed. In the order of `step4.py` one round does it, and the second one confirms it.

- **What it costs.** Up to n rounds with m questions: O(n × m). For the road map of Western Europe, with 18.0 million places and 42.5 million roads, that could be 7.7 × 10^14 questions, where Dijkstra asks 42.5 million. In practice a round without a change ends it much sooner, but a road map with minutes doesn't need it at all.
- **Where it's at home.** Small nets with negative costs, and nets in which nobody sees the whole map: each place needs only its own number and those of its neighbors ([`LI-27`](#li-27)).
- **A frequent improvement** keeps a waiting line of the places whose number has changed, and asks only their roads. The worst case stays the same.
- **Without loops there's something better.** If all roads are one-way and no loop exists, as in a plan where each job waits for earlier ones, the places can be put in an order in which every road leads forward. Then one pass in this order is enough, also with negative roads. Such a net is called a DAG: [Directed Acyclic Graphs](../../graphs/directed-acyclic-graphs/README.md).

**Lifting all roads** makes Dijkstra possible again. Give each place a height h, and count `cost + h[u] - h[v]` for a road from `u` to `v`. Along a way, all heights in between cancel out. So every way from S to Z changes by the same amount, h[S] - h[Z], and the best one stays the best.

On the battery map -4 for the Lake, -2 for the Village and 0 for the other two will do. Pass-Lake becomes -4 + 0 + 4 = 0, Station-Lake 3 + 0 + 4 = 7, and Station-Pass stays 5. No road is below zero any more, so Dijkstra may be used. It finds 5 + 0 = 5 over the Pass, less than 7, and 5 - 4 = 1 is the true number of the Lake.

Where do such heights come from? They're the numbers of one Bellman-Ford search in which every place starts with 0. That's **Johnson's algorithm**: one slow search, and then a quick one for every start. It works on every net without a paying loop, and the line with the lifted roads in [`NE-10`](#ne-10) tested that. Adding the same 10 to every road doesn't work, because ways with many roads would pay it more often.

The names are those of Richard Bellman ("On a routing problem", 1958) and Lester Ford ("Network Flow Theory", 1956). Sources: [[2]](#r2)[[3]](#r3)[[19]](#r19)[[20]](#r20)

<a id="ne-12"></a>
## `NE-12` Negative Cycles & Currencies
<!-- Negative Weights |  | How a change in round n proves an endless loop, and how to find it -->
If a loop has a negative sum, there is no cheapest way: one more round is always cheaper. That's not a weakness of the algorithm but a property of the question. A good program says so instead of answering.

**A change in round n is the proof of a paying loop that can be reached from the start.** Every way without a repeated place was final after n - 1 rounds. If a number still gets better, its way must visit a place twice, and the loop between the two visits pays. To find it, the program walks back along `came_from`, n steps. If the walk came to an end, that would be a way without a repeated place, and such ways were final a round ago. So it never ends, and after n steps among n places it's certainly inside the loop. Then it goes once around. No change says nothing about loops elsewhere. Whoever wants to search the whole net gives every place the number 0 at the beginning, as if a free road led to each.

People have looked for such loops for a long time, in the exchange of money. One dollar brings 0.90 euros, one euro 0.85 pounds, one pound 1.32 dollars:

![A triangle of dollar, euro and pound. 1,000 dollars become 900 euros, these 765 pounds, and these 1,009.80 dollars](./figures/money.svg)

*Figure 11: A loop that pays. 0.90 × 0.85 × 1.32 = 1.0098. The rates are invented.*

Rates are multiplied, but the lengths of roads are added. What's needed is a translation from times to plus, and that's the **logarithm**. In its simplest form it counts zeros: log 100 = 2 and log 1,000 = 3. Multiply the two and you get 100,000, with 2 + 3 = 5 zeros. So log(a × b) = log a + log b, also for numbers between them. The logarithm of 1 is 0, and that of a number above 1 is positive. With a minus sign in front, the weight -log(rate), a loop that multiplies your money by more than 1 becomes a loop with a sum below 0. `python3 step4.py money` finds this one and counts it out, up to 1009.80 dollars.

The gain here is 0.98 %, before fees. If each exchange costs 0.4 %, the product becomes 1.0098 × 0.996³ = 0.9977, and the loop loses money. So the fee has to be in the rate before the search starts. And there's a trap of its own: a computer rounds logarithms. A loop of rates that fit perfectly can come out as -0.0000000000000001 instead of 0, and the program would report a profit. So `step4.py` only counts a number as better if it's smaller by more than 0.000000000001.

<a id="gd-13"></a>
## `GD-13` A* Search
<!-- Goal-Directed Search | A guess for the rest | One more number per slip, and the search leans toward the goal -->
Ginevra's guess needs one change in the program: a slip is no longer sorted by its number, but by **number + guess**. The number says what the way so far has cost, the guess how much must still come at the least. The sum is the shortest length that a way through this place could have.

| Search | Sorted by | Circled on Ginevra's map |
|---|---|---|
| Dijkstra | number | Station, Mill, Quarry, Church, Farm, Market, Bridge, Hospital |
| A* (say "A star") | number + guess | Station, Mill, Church, Bridge, Hospital |

- **Why it saves work.** Only places whose sum is below the length of the best way have to be circled. The Quarry has 5 + 16 = 21, and 21 is more than 17. With the guess 0 for all places, A* is exactly Dijkstra's algorithm.
- **It isn't quicker in the worst case.** If the guess is weak, or if a river without a bridge lies between start and goal, it searches nearly as much as Dijkstra, and computes a guess for each place on top.
- **It answers for one goal.** The guess points at one place. For "the way to all 50 customers" Dijkstra without a goal is the right tool.
- **For a map of squares**, as in many games: with steps to four sides the guess is columns + rows, times the cheapest step. With diagonal steps this would say too much, because one diagonal step saves two straight ones.

<a id="gd-14"></a>
## `GD-14` Admissible & Consistent Guesses
<!-- Goal-Directed Search |  | What the guess may do wrong, with a count of the wrong answers -->
A guess that never says too much, and says 0 at the goal itself, is called **admissible**. There's a second, stricter word that programs often need without mentioning it. A guess is **consistent** if along each road it falls by at most the length of this road. The straight line has this property by itself: driving 3 kilometers brings you at most 3 kilometers closer.

Why the second word matters: with a consistent guess, a place that gets its circle is final, as with Dijkstra. With one that's only admissible, a good place can be held back by a high guess while its neighbor is circled too early. Four places are enough: S-X costs 1, X-C 1, S-C 3 and C-G 3, all one-way. The guess is 4 at X, which is exactly true, and 0 elsewhere. C comes out first, with 3 + 0 against 1 + 4 for X. If its circle is final, the goal G gets 6. The best way, over X, takes 5.

So C has to be opened again. `step3.py` does that, because it asks "is this slip older than the number?" and not "has this place a circle?". It needs only an admissible guess. A program with a set of circles needs a consistent one.

20,000 random towns, four kinds of guess, both versions of the program:

```text
$ python3 checks.py guess
20,000 random towns, wrong answers of A*
the guess                         step 3   circled is final
straight line, rounded down            0                  0
never too much, but jumping            0                 88
straight line times 1.5              639                650
straight line times 3              1,783              1,791
```

- **The straight line** is right in both.
- **A jumping guess**, somewhere at random between 0 and the true rest, is admissible. The version from step 3 is always right, the one with final circles is wrong 88 times. Being right has its price: the lifted roads below can be negative here, and then opening places again can become as slow as in [`NE-10`](#ne-10).
- **A guess that says too much** is wrong in both, and more often the more it exaggerates. Games do this on purpose: with 1.5 times the straight line the search usually looks at fewer places, and the way is at most 1.5 times as long as the best one. That's a decision, not an error, as long as somebody has decided it.

**What the guess really does** is to lift the roads, as in [`NE-11`](#ne-11), with minus the guess as height. A* is Dijkstra's algorithm on roads of length `cost - guess(u) + guess(v)`: a road toward the goal becomes shorter, one away from it longer. Church to Bridge becomes 8 - 7 + 1 = 2, and Station to Quarry 5 - 12 + 16 = 9. "Consistent" means that none of them falls below zero, and that's exactly what line 3 of the proof needs. The program checks that for the straight line on all 20,000 towns.

**Three ways in which a good guess goes bad**: the units differ (guess in kilometers, roads in minutes), the top speed is out of date (one new road with 130 km/h, and the guess still divides by 100), or a ferry, tunnel or portal leads faster through the map than the assumed top speed.

<a id="gd-15"></a>
## `GD-15` Search from Both Ends
<!-- Goal-Directed Search |  | Two small disks instead of a large one, and the moment in which it may stop -->
One searches from the Station, another one from the Hospital, and they meet in the middle. A disk with half the radius has a quarter of the area, and two of them are half of it. So on a map this saves about half the circles.

If all steps are equal, that's [Breadth-First Search](../breadth-first-search/README.md) from both ends. With roads of different lengths the obvious rule, to stop at the first place with circles from both ends, is wrong:

![S over X to H with two roads of 5. S over A and B to H with three roads of 3. X is reached from both ends, but the lower way is shorter](./figures/ends.svg)

*Figure 12: Both searches circle X at 5, and nothing else has circles from both ends. But the best way doesn't go through X.*

From S, A has the number 3 and X the number 5. From H, it's B with 3 and X with 5. Both searches circle X, which gives 10. The way over A and B takes 9, and the road that joins the two halves, from A to B, lies *between* the two disks. No place on it has two circles.

**The right rule**: keep the best way seen so far, over any road that joins the two halves. Stop when the smallest slip here plus the smallest slip there is at least as long. Any way that isn't found yet would need at least that much.

```text
$ python3 checks.py ends
20,000 random towns, wrong answers when the search stops ...
  at the first place with two numbers                  3,316
  at the first place with two circles                  3,590
  when the two smallest slips add up to the best way       0
  the same rule, both sides with half a guess              0
  the same rule, one-way streets, roads turned around      0
  the same rule, one-way streets, forgotten to turn    6,331
S-X-H costs 10, S-A-B-H costs 9. Two circles say 10 and the right rule says 9
```

The first two rules fail in about every sixth town. They pass every small test in which the best way happens to go through the first meeting point, and that's how they get into programs. Two more things to know:

- **One-way streets.** The search from the goal has to drive them backwards. So it needs a second list per place, with the roads that lead *in* (the reverse graph). The function `both_ends` of [`BY-31`](#by-31) takes it as `into`.
- **Both ends with a guess** need one trick: both sides must see the same lifted roads. Take half the difference, (guess to the goal - guess from the start) / 2, as the guess of the search from the start, and minus the same number as the guess of the other one.

<a id="ch-16"></a>
## `CH-16` Choosing an Algorithm
<!-- Choosing | Which search when | Costs, conditions and the case in which each one loses -->
The first question is always about the weights, the second one about how many questions will come.

```mermaid
flowchart TD
    A{"Do all steps<br/>cost the same?"} -->|yes| B["Breadth-first<br/>search"]
    A -->|no| C{"Is there a<br/>negative weight?"}
    C -->|yes| D{"Are there<br/>loops?"}
    D -->|no| E["One pass in<br/>order (DAG)"]
    D -->|yes| F["Bellman-Ford"]
    C -->|no| G{"One goal, and<br/>a good guess?"}
    G -->|yes| H["A*"]
    G -->|no| I["Dijkstra"]
    H --> J{"Millions of questions<br/>on one map?"}
    I --> J
    J -->|yes| K["Prepare the map:<br/>hierarchy or cells"]
```

*Figure 13: Five questions lead to a method. The last one matters most: whoever is asked a million times a day should do the work beforehand.*

| Method | Cost of one search | Needs | Where it loses |
|---|---|---|---|
| [Breadth-first search](../breadth-first-search/README.md) | O(n + m) | all steps equal | one road that's longer |
| [One pass over a DAG](../../graphs/directed-acyclic-graphs/README.md) | O(n + m) | no loops at all | any two-way road |
| Dijkstra | O((n + m) log n) | no weight below 0 | negative weights: silent wrong answers |
| Dijkstra with boxes instead of a heap ([`BU-21`](#bu-21)) | O(m + longest distance) | small whole numbers as weights | distances in the billions |
| A* | as Dijkstra, usually far less | one goal, and a guess that never says too much | a weak guess |
| Bellman-Ford | O(n × m) | no paying loop, and it reports one | large maps |
| Floyd-Warshall | O(n³), for all pairs at once | n² numbers of memory | n above a few thousand |
| A prepared map: contraction hierarchies ([`RP-23`](#rp-23)) | a few hundred circles | minutes to hours of preparation | weights that change all the time |

**All pairs at once.** A table of the ways from everywhere to everywhere comes out of three loops. For each place `x` ask about each pair: is it faster through `x`?

```python
for x in places:                       # the place in the middle comes first
    for a in places:
        for b in places:
            far[a, b] = min(far[a, b], far[a, x] + far[x, b])
```

That's the **Floyd-Warshall** algorithm. The order isn't a matter of taste. After the first k rounds of the outer loop, the table holds the best ways that use only the first k places in between. With the middle place in the innermost loop each pair would be finished before its parts are ready. [all_pairs.py](all_pairs.py) tried that on 1,000 random maps, and 929 tables were wrong. [[21]](#r21)

For 1,000 places that's a billion questions and a table of 4 MB with numbers of 4 bytes. For 18 million places the table alone would have more than a million GB, as [`RP-23`](#rp-23) computes.

How does a pile of slips look in memory, what does one circle cost in nanoseconds, and how can a search across a continent take a tenth of a millisecond?

# Level 3: Under the hood
From the bytes of one slip to the road map of a continent, with everything that breaks on the way.

## Reference: maps and machine
| Parameter | Value | Origin |
|---|---|---|
| Street maps for counting | 100 × 100 crossings, 19,800 roads both ways, 200 questions between random places | set |
| Street maps for measuring | 10,000 to 4,000,000 crossings, always searched as a whole, from the center | set |
| Layout | offsets, targets and costs of 4 bytes each, slips of 8 bytes | set |
| The continent | Road map of Western Europe, 18.0 million crossings, 42.5 million one-way roads, weights are travel times. The test map of nearly all research on this subject [[3]](#r3) | source |
| Its times | one core of an Intel X5680 with 3.33 GHz [[3]](#r3) | source |
| LAB-MAC, for measured times | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. clang 21 `-O2`, one core | the computer used |

**Words of this level.** To **settle** a place is to give it its circle. **ns**, **µs** and **ms** are billionths, millionths and thousandths of a second. A **core** is one calculating unit of a processor. **GiB** is 1,073,741,824 bytes.

<a id="sm-17"></a>
## `SM-17` Two Searches in Slow Motion
<!-- Step by Step | What lies in the heap at each moment | Eight circles from the Station to the Hospital, with every crossed-out number -->
The numbers are also a clock. If cars left the Station in all directions at minute 0, the first one would reach the Church at minute 7, and at minute 7 the search circles the Church. Dijkstra's algorithm plays this moment by moment, and jumps over the minutes in which nobody arrives.

![Animation on Ginevra's map. One place after the other gets its circle: Station 0, Mill 4, Quarry 5, Church 7, Farm 9, Market 12, Bridge 15, Hospital 17. The roads that are being asked light up, old numbers are crossed out, and below the cells of the heap change](./figures/slow-motion.svg)

*Figure 14: One step per circle. Blue roads are being asked, orange ones have given a circled place its number.*

The same steps as a table. The heap is printed as it lies in memory: cell 0 is always the smallest, the others are only roughly in order. K stands for the Market, because M is the Mill.

```text
$ python3 slow.py
circled      written or crossed out                heap, as it lies in memory
Station 0    Mill 4, Church 9, Quarry 5            4M 9C 5Q
Mill 4       Church 9 to 7, Market 14              5Q 9C 7C 14K
Quarry 5     Farm 9                                7C 9C 14K 9F
Church 7     Market 14 to 12, Bridge 15            9C 9F 14K 12K 15B
Farm 9       -                                     12K 15B 14K   (before: old slip 9C)
Market 12    Hospital 18                           14K 15B 18H
Bridge 15    Hospital 18 to 17                     17H 18H   (before: old slip 14K)
Hospital 17  -                                     18H
11 slips written, 2 thrown away as old, 1 left in the heap
```

- **Minute 4**: the Church gets a second slip. From now on 9C is an old one, and it lies *before* 7C in memory. That doesn't matter, since only cell 0 is ever taken.
- **Minute 7**: five slips, but only three of their places still lack a circle: two for the Market, one each for the Farm and the Bridge. The fifth is the old one of the Church.
- **Before minute 9 and before minute 15** an old slip comes to the top and is thrown away.
- **The sum**: 8 places that got a first number, plus 3 numbers that were crossed out, make 11 slips. 8 became circles, 2 were thrown away, and the 18H is still there at the end.

With the guess, the first figure in the heap is number + guess:

```text
$ python3 slow.py guess
circled      written or crossed out                heap, as it lies in memory
Station 0    Mill 4, Church 9, Quarry 5            14M 16C 21Q
Mill 4       Church 9 to 7, Market 14              14C 20K 16C 21Q
Church 7     Market 14 to 12, Bridge 15            16C 16B 21Q 20K 18K
Bridge 15    Hospital 17                           17H 18K 21Q 20K   (before: old slip 9C)
Hospital 17  -                                     18K 20K 21Q
9 slips written, 1 thrown away as old, 3 left in the heap
```

14 comes twice, for the Mill with 4 + 10 and for the Church with 7 + 7: both lie on a way that could take 14 minutes at best. The sum never falls along the search: 12, 14, 14, 16, 17. That's what a consistent guess looks like from inside. The Quarry's 21Q is still in the heap at the end, and the Farm was never even written.

<a id="bu-18"></a>
## `BU-18` Roads & Slips as Bytes
<!-- Memory & Queue | What a search reads and writes | Three arrays for the map, and one number per slip that sorts itself -->
In memory Ginevra's map is three rows of numbers. They're the compressed rows of [Graph Representations](../../graphs/graph-representations/README.md), with a second array for the minutes. The numbers of the places are 0 Station, 1 Mill, 2 Church, 3 Quarry, 4 Farm, 5 Market, 6 Bridge, 7 Hospital:

![Three arrays. The offsets 6 and 10 of Church and Quarry point into the array of targets, where cells 6 to 9 hold 0, 1, 5 and 6. The same cells of the array of minutes hold 9, 3, 5 and 8](./figures/arrays.svg)

*Figure 15: The roads of place 2, the Church, begin at cell 6 and end before cell 10. Target and minutes lie at the same position of two arrays. In all 49 numbers of 4 bytes, 196 bytes. Printed by payload.py.*

**A slip is one number of 8 bytes.** The minutes stand in the upper 4 bytes and the place in the lower 4: 7 × 2³² + 2 = 30,064,771,074. So one comparison of two whole numbers compares the minutes first, and the place only if they're equal. In the memory of an ordinary computer the low byte comes first: `02 00 00 00 07 00 00 00`. So the place `02` stands before the minutes `07`. Python's slips are pairs, objects of their own with 56 bytes each and a pointer of 8 in the heap.

**The bill for a continent**: 18,000,001 offsets and two arrays of 42.5 million entries, 4 bytes each, are 72 + 340 = 412 MB, or 0.38 GiB. The table in [`RP-23`](#rp-23) gives 0.4 GiB for the plain map. The numbers of a search and its `came_from` add 144 MB, and those are needed per search that runs at the same time.

<a id="bu-19"></a>
## `BU-19` Counting Old Slips
<!-- Memory & Queue |  | How much the simple pile wastes, and on which nets it hurts -->
How often is a number crossed out before it gets its circle? On a street map rarely: a crossing has at most four neighbors, and the first of them that's settled is often the right one. On a net in which each place has 64 roads, many of them make an offer.

![Bars that rise with the number of roads per crossing: 6 % old slips with 2 roads, 16 % with 3, 25 % with 4, 45 % with 8, 59 % with 16, 67 % with 32 and 73 % with 64](./figures/slips.svg)

*Figure 16: The share of old slips grows with the number of roads, but more and more slowly. Random nets of 20,000 places with random lengths, computed by count.py.*

- **From 8 roads on, each doubling adds about two thirds of a slip per place.** That's slow growth like a logarithm's. With 64 roads the upper bound would be 64 slips per place. It's really 3.74.
- **On the street map** it's 13 %. A heap that corrects its entries would save these 13 %, and would have to keep a table of positions for it.
- **Memory for the worst case** is another matter. A program that sets the heap aside once and for all needs room for m + 1 slips, not for n.

<a id="bu-20"></a>
## `BU-20` Time per Crossing
<!-- Memory & Queue |  | What the order costs, measured against a search that needs none -->
Here's what a crossing costs when the whole map is searched, with four ways to pick the next one.

![Three curves over the number of crossings from 10,000 to 4 million. The heap rises from about 50 to over 90 ns per crossing, the 32 buckets from about 22 to 37, the plain queue from about 5 to 14](./figures/speed.svg)

*Figure 17: The upper two curves give the same answers. The lowest one is breadth-first search, which treats all roads as equal and therefore answers another question. Measured on LAB-MAC by speed.py. The horizontal axis grows by factors.*

```text
$ python3 speed.py
10000 crossings, 39600 road entries, 1.15 slips per crossing
  queue, all roads equal        0.1 ms     5.2 ns per crossing
  32 buckets                    0.2 ms    22.5 ns per crossing
  heap, 4 children              0.5 ms    49.8 ns per crossing
  heap, 2 children              0.5 ms    48.8 ns per crossing
99856 crossings, 398160 road entries, 1.15 slips per crossing
  queue, all roads equal        0.6 ms     6.1 ns per crossing
  32 buckets                    2.5 ms    25.3 ns per crossing
  heap, 4 children              5.7 ms    57.0 ns per crossing
  heap, 2 children              5.8 ms    58.6 ns per crossing
1000000 crossings, 3996000 road entries, 1.15 slips per crossing
  queue, all roads equal       10.8 ms    10.8 ns per crossing
  32 buckets                   32.9 ms    32.9 ns per crossing
  heap, 4 children             74.2 ms    74.2 ns per crossing
  heap, 2 children             77.3 ms    77.3 ns per crossing
4000000 crossings, 15992000 road entries, 1.15 slips per crossing
  queue, all roads equal       56.0 ms    14.0 ns per crossing
  32 buckets                  151.4 ms    37.8 ns per crossing
  heap, 4 children            370.7 ms    92.7 ns per crossing
  heap, 2 children            368.8 ms    92.2 ns per crossing
```

- **By hand**: 1,000,000 crossings × 77.3 ns are 77.3 ms for all ways from the center of a town with a million crossings.
- **The order costs more than the map.** The buckets read the same roads and write the same numbers as the heap, and need less than half the time. So more than half of the heap's time goes into keeping slips sorted.
- **Two or four children per slip** in the heap: a tie on this computer.
- **This map is kind.** Its crossings are numbered row by row, so neighbors often lie close together in memory. On the continent, the older server of the reference table needs 2,195 ms for 9.33 million settled crossings, 235 ns for each. [[3]](#r3)

<a id="bu-21"></a>
## `BU-21` Buckets & the Sorting Barrier
<!-- Memory & Queue |  | How to do without a heap, and what the new algorithm of 2025 changes -->
A heap can sort anything. But minutes or seconds are small whole numbers, and those can be sorted by dropping them into boxes: box 7 holds all places with the number 7. The search goes through the boxes in order, and putting something in or taking it out is a single step. This is **Dial's algorithm**, of 1969. [[4]](#r4)

- **Few boxes are enough.** If no road costs more than 30, all slips lie at most 30 ahead of the current number. 32 boxes in a ring serve for a map of any size: box 31 is followed by box 0 again. `speed.c` does it in 20 lines.
- **Its limit** is the empty boxes. With weights in milliseconds instead of seconds the ring needs 30,001 of them, and the search walks through each empty one. Levels of coarse and fine boxes help then.
- **Many cores.** With wide boxes, all places of one box can be worked through at the same time, at the price that some are done twice. This is called delta-stepping. [[22]](#r22)

**Does it have to be sorted at all?** Dijkstra's algorithm hands out the places in the order of their numbers, so it sorts them, and sorting by comparisons can't be done in less than about n log n steps ([Big O](../../asymptotic-analysis/big-o-omega-theta/README.md)). For decades that was taken for a barrier on nets with few roads. In 2025 Duan and four colleagues showed a method for one-way nets that finds all numbers without their order, in O(m × log^(2/3) n). `exp` It holds for weights of any size from 0 up that may only be added and compared. It's a great result about what is possible, and not a faster program: others built it and tested it on random nets, grids and US road maps with up to 10 million places, and Dijkstra's algorithm was 3 to 4 times faster in all cases. They estimate that their safest version would need far more than 10^67 places to win. [[5]](#r5)[[6]](#r6)

<a id="rp-22"></a>
## `RP-22` Landmarks
<!-- Route Planning | Work done the night before | One map, five searches, and a guess that comes from stored numbers -->
How many crossings does a question touch? Five searches got the same 200 questions about the same map, and always gave the same answers:

```text
$ python3 count.py
10,000 crossings, 19,800 roads, 13,676 shortcuts for the hierarchy
Dijkstra                   5,025 circled     1.0 times fewer
from both ends             3,226 circled     1.6 times fewer
A*, columns + rows         1,401 circled     3.6 times fewer
A*, 4 landmarks              453 circled    11.1 times fewer
contraction hierarchy        131 circled    38.5 times fewer
```

![One question on the same map five times. Dijkstra fills most of the map with 6,377 circles. From both ends two smaller areas have 3,303. A* with a guess from columns and rows fills the rectangle between start and goal with 1,111. With landmarks a narrow band of 379 is left. The hierarchy has 137 scattered dots](./figures/spaces.svg)

*Figure 18: Blue is what the search has circled for one of these questions. Computed by the programs of this page.*

The plain guess of A* here is columns + rows, 5 seconds for each block ("blocks" in the figure). Its weak point: it assumes main roads everywhere, and a street takes 10 to 30. So it promises far too little. **Landmarks** give a better guess, and they need no geography at all.

Choose a few places at the edge of the map and work out once, the night before, how far everything is from them. If the lighthouse is 40 minutes from you and 100 minutes from your goal, then at least 60 minutes are left for you. If it were less, the way from the lighthouse to you and on to the goal would undercut the 100. Each landmark gives such a bound, and the search takes the largest. It never says too much, and it's consistent, because it's made of true distances.

- **What it costs**: one number per place and landmark. For the continent, 4 landmarks are 18.0 million × 4 × 4 bytes = 288 MB. With one-way roads, distances to and from the landmark differ, and it's twice that.
- **What it brings here**: 453 circles instead of 5,025, about 11 times fewer.
- **Where it loses**: if no landmark lies behind the goal, the bounds are weak. And if a road becomes *faster* than on the night before, the stored numbers can say too much. Traffic jams are harmless, because they only make roads slower. So the numbers are computed for empty roads.

Sources: [[7]](#r7)

<a id="rp-23"></a>
## `RP-23` Contraction Hierarchies
<!-- Route Planning |  | Shortcuts that never existed, a search that only climbs, and what it does for a continent -->
Ginevra knows the main roads from experience. A computer finds out which crossings are important by **removing the unimportant ones**, one after the other, and leaving a note wherever one was needed.

![Left, crossing u lies between a and b with roads of 3 and 4. It is removed, and a shortcut of 7 joins a and b. Right, there is another way from a to b with 2 and 4, so u can go without a shortcut](./figures/shortcut.svg)

*Figure 19: The two cases when a crossing is removed. The shortcut is a promise: "the best way from a to b through u takes 7".*

**The night before.** Take the crossing whose removal needs the fewest new roads, compared with those that go away. For each pair of its neighbors, ask with a small search whether there's another way that's at least as short. If not, add a shortcut. Then take the next crossing, until none is left. The order of removal is the **importance**. Dead ends and village streets go early. What's left at the end are the crossings that many long ways need.

**The question.** One search starts at the start, another one at the goal, and **both only use roads that lead to a more important crossing**. The first climbs from the street to the main road, the second does the same from the other side, and the best place that both have reached gives the answer.

```python
def query(up, start, goal):
    """Both ends search upward only. The answer is the best place that both have reached."""
    number, circled, best = ({start: 0}, {goal: 0}), (set(), set()), INF
    for side, slips in ((0, [(0, start)]), (1, [(0, goal)])):
        while slips and slips[0][0] < best:
            now, u = heappop(slips)
            if u in circled[side]: continue
            circled[side].add(u)
            best = min(best, now + number[1 - side].get(u, INF))
            for v, cost in up[u].items():
                if now + cost < number[side].get(v, INF):
                    number[side][v] = now + cost
                    heappush(slips, (now + cost, v))
    return best, circled
```

**Why is climbing enough?** Take a best way that somewhere goes down and up again: a, u, b, with u less important than both. When u was removed, a and b were still there. So either a shortcut from a to b was added, or there was another way that's no longer. Replace the dip by it, and repeat until there's no dip left. What remains goes up and then down, and the two searches find exactly that.

**The rule for stopping is a third one.** A single touch isn't enough, and the sum of both smallest slips isn't right either, because the two searches don't cover all roads. Each side goes on until its own smallest slip is at least as long as the best way found. On a map of 900 crossings [hierarchy.py](hierarchy.py) compared 2,000 answers with Dijkstra's. All are the same, with 42 circles on average instead of 443.

Now the continent. All times for one question between two random places, on one core:

| Method | Preparation | Memory | Settled | Time |
|---|---:|---:|---:|---:|
| Dijkstra | none | 0.4 GiB | 9,326,696 | 2,195 ms |
| Dijkstra from both ends | none | 0.4 GiB | 4,914,804 | 1,206 ms |
| Cells (CRP) | 1 h | 0.9 GiB | 2,766 | 1.65 ms |
| **Contraction hierarchy** | 5 min | 0.4 GiB | 280 | 0.11 ms |
| Hub labels | 37 min | 18.8 GiB | none | 0.56 µs |
| A table of all pairs | 145.5 h | 1,208,359 GiB | none | 0.06 µs |

Sources: [[3]](#r3)[[8]](#r8)

- **280 instead of 9.3 million**: 33,000 times fewer places, and about 20,000 times less time.
- **The bottom row by hand**: 18.0 million × 18.0 million × 4 bytes = 1.3 × 10^15 bytes, about 1.2 million GiB. The fastest answer is also the one that nobody can store.
- **Hub labels** go one step further than the hierarchy. The night before, each place writes down a short list of important places and its distance to them. A question is then only a comparison of two sorted lists. The price is about 1.1 KB for each crossing (18.8 GiB / 18.0 million).
- **0.11 ms is for the length alone.** To print the streets, each shortcut has to be unfolded into the two roads that it stands for, again and again. With that it's 0.21 ms.
- **It lives from the shape of road maps**, in which few roads carry most long trips. In a net without such roads, a random one for example, the shortcuts multiply.

<a id="rp-24"></a>
## `RP-24` Traffic
<!-- Route Planning |  | What happens to all this preparation when a jam changes the minutes -->
A shortcut says "7 minutes, through u". If there's a jam at u, that's false, and so are all the shortcuts built on it. The best preparation is worth nothing if the minutes change faster than it can be repeated.

**The cure is to prepare in two parts.** Roads change rarely, minutes change all the time.

1. **What depends on the roads only** is done once: cut the map into cells with as few roads as possible between them, and those into smaller cells, on several levels.
2. **What depends on the minutes** is done again and again: for each cell, the best ways between the roads at its border. The cells are independent, so all cores work at the same time, and after a jam only the cells around it are due.

A question then drives through the small cells near start and goal, and jumps across all others from border to border. This is **customizable route planning** (CRP). On the continent the first part takes 12 minutes and the second one **0.37 seconds**, both on 12 cores. The price is a slower question, 1.65 ms instead of 0.11. [[3]](#r3)

The open-source program OSRM offers both. It recommends the method with cells (it calls it MLD) by default, and the hierarchy for very large tables of distances. Its manual gives the loop for traffic: write a file with new speeds, run `osrm-customize`, load the result. [[9]](#r9)[[10]](#r10)

**Which one loses when?** If minutes change once a night, the hierarchy is 15 times faster per question. If they change every minute, a preparation of 5 minutes is never finished in time. And neither helps if each car needs its own weights that nobody knows beforehand: then the second part has to be cheap enough to be run per customer.

<a id="rp-25"></a>
## `RP-25` Turns & Departure Times
<!-- Route Planning |  | When a place isn't one vertex any more, and when leaving later means arriving earlier -->
![A highway interchange with several levels of ramps, seen from above, in front of a city](./figures/interchange.jpg)

*Figure 20: An interchange in Dallas, seen from Reunion Tower. On a simple map this is one point where everything meets. In truth it matters from where you come and where you want to go. Photo: Michael Barera, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:View_of_interchange_from_Reunion_Tower_August_2015_02.jpg). Scaled down.*

**Turns.** Suppose that at the Church nobody who comes from the Mill may turn into the Bridge road. Then the best number of the Church, 7, is worthless for a trip to the Bridge. The worse one, 9 over the straight road, is the one to use. A single number per place can't express that. The proof's silent assumption was that how you got somewhere doesn't matter for how you go on.

The cure is to make the state larger: a vertex is no longer "at the Church" but "at the Church, coming from the Mill". Roads become vertices, and allowed turns become edges, with their own cost. The search itself doesn't change by a line. [Exercise 3](#by-33) does it, and 8 places become 21 vertices. On the continent, the hierarchy's preparation with such vertices takes 23 minutes instead of 2, on 12 cores, and 3.14 GiB instead of 0.60, when each U-turn costs 100 seconds. [[3]](#r3)

**Departure times.** In the rush hour a road has other minutes than at night. Then the weight is a function: "if you arrive at the Mill at 8:10, you need 9 minutes". Dijkstra's algorithm still works, if you ask the function with the number of the place, **as long as nobody arrives earlier by leaving later**. With cars on one road that's plausible. With a ferry it isn't: whoever comes at 8:00 and is put on the slow boat arrives after the one who takes the fast one at 8:10. If waiting is allowed, put it into the function: "the best arrival if you're here at 8:00, waiting included". Then the condition holds again. The search from the goal's end becomes difficult, because nobody knows the time of arrival yet. [[3]](#r3)

<a id="li-26"></a>
## `LI-26` Infinity & Rounding
<!-- Limits & Networks | Where numbers end | How the longest road in the world becomes the shortest -->
A place without a number has the number infinity. Python has a real one: `float("inf") + 5` is still infinity. In a table of 4-byte whole numbers there's none, so programs take the largest number there is. This is the fault that takes hours to find:

```text
$ python3 break.py infinity
{'Station': 0, 'Mill': 4, 'Harbor': 2147483647, 'Lighthouse': -2147483644}
```

Nobody can reach the Harbor. But a program that goes through all roads, like Bellman-Ford, also asks the one from the Harbor to the Lighthouse: is infinity + 5 less than infinity? In 4 bytes 2,147,483,647 + 5 runs over the edge and becomes -2,147,483,644. That's less, so the Lighthouse is now "minus two billion minutes" away, the shortest road in the world. From there the nonsense spreads to every place behind it.

The language decides. **Java** wraps around exactly like this. In **C** and C++ a signed overflow is undefined: it often looks the same, but the compiler may do anything ([Integer Overflow](../../../languages-compilers/data-representation/integer-overflow/README.md)). **Python**'s own whole numbers grow and never wrap, so `break.py` cuts them to 4 bytes on purpose.

**Three cures**:

- **Ask first**: skip a road if its beginning has no number yet. Dijkstra's algorithm does that by itself, because only places with a number get a slip.
- **An addition that knows infinity.** The Boost library has one, `closed_plus`: if one of the two is infinity, so is the sum. It protects against infinity plus something, not against two large ordinary numbers. [[11]](#r11)
- **A smaller infinity**, half of the largest number. Then infinity plus any weight up to the same size still fits. That's right only as long as no true distance comes near it, and **only without negative roads**: infinity - 4 is less than infinity, so a place behind a negative road would count as reached. With negative roads, ask first.

**Rounded numbers** have a quieter fault. With decimal fractions, 0.1 + 0.2 + 0.3 and 0.3 + 0.2 + 0.1 differ in the last digit, so the same way in two directions can have two lengths ([Floating Point](../../../languages-compilers/data-representation/floating-point/README.md)). Programs that compare lengths with `==`, or wait until "nothing changes any more" with loops of sum 0, trip over that. So it's safer to store whole tenths of a second or whole meters.

<a id="li-27"></a>
## `LI-27` Routers
<!-- Limits & Networks |  | The same two algorithms between machines that can't see the whole map -->
Between the machines of a network, both algorithms run every day, and one of them has a famous weakness.

**Distance vector: Bellman-Ford as a rumor.** Each router knows only its neighbors. It tells them its table, "I'm 2 steps away from network N", and each takes the smallest offer plus one. Good news travels quickly. Here's bad news. Three routers stand in a row, A - B - C, and N lies behind C. The cable from C to N breaks. But B still says "I'm 2 away from N". It means the way *through C*, and doesn't say so. C believes it and writes 3. B hears that and writes 4, then C writes 5, and so on:

![Two stairs that climb in turns, router A and router B, from 3 and 2 up to 16 within seven minutes](./figures/rumor.svg)

*Figure 21: Counting to infinity. Each one trusts a number that goes back to itself. Computed by rumor.py.*

Only when the numbers arrive at 16, after 14 rounds, do they give up. Until then packets for N run back and forth between them. That's why the protocol RIP defines infinity as **16**: a small one ends the counting early, and in return no network may be wider than 15 steps. RIP sends its tables every 30 seconds. It has two remedies that this small program leaves out. A router tells the neighbor from whom it has a route that it's unreachable, and changes are sent at once. The first one ends each loop between two routers, but not one among three. [[12]](#r12)

**Link state: Dijkstra with the whole map.** Each router tells *everybody* only what it knows itself: "my cable to C works and costs 1". So all have the same map, and each works out its own ways with Dijkstra's algorithm. If the cable breaks, the map changes, and nobody can believe in a way that leads through themselves. `python3 rumor.py whole` plays the same accident: all three routers say "no way" at once.

The protocol OSPF ([Interior Routing](../../../networking/routing/interior-routing/README.md)) works like this, and its standard names Dijkstra's algorithm for it. [[13]](#r13) The price is that each router stores the whole map. For a moment, until the news has reached everybody, two routers can still have different maps.

<a id="rc-28"></a>
## `RC-28` Twenty Minutes in a Café, 1956
<!-- Real Cases | The shortest way into history | How Dijkstra found it, and what his paper doesn't contain -->
**What was needed.** In 1956 the Mathematical Center in Amsterdam wanted to show its new computer, the ARMAC, to an audience that didn't know computers. Dijkstra looked for a problem that everybody understands, and whose answer too. He took the shortest way between two cities, on a simplified road map of the Netherlands with 64 cities. 64, because then 6 bits are enough for the number of a city.

**What happened.** "One morning I was shopping in Amsterdam with my young fiancée, and tired, we sat down on the café terrace to drink a cup of coffee", he told an interviewer in 2001. There he worked it out, in about twenty minutes and without pencil and paper. He said that this was one reason why the result is so simple.

**What came later.** It wasn't printed until 1959, "three years late". A way from A to B, so people thought at that time, that's a finite number of possibilities, so there's a shortest one, and what's the fuss about? The article has three pages and holds two algorithms. The other one joins all points with as little wire as possible, for the back of the computer ([Minimum Spanning Trees](../minimum-spanning-trees/README.md)).

**What the paper doesn't contain** is the heap. It says only that the place with the smallest distance is taken, and not how it's found. With a simple search through all candidates that's O(n²), for 64 cities a trifle. What it stresses is memory: at any time only the data of fewer than n roads has to be stored, where Ford's older method needs all of them. So it corrects its candidates and keeps no old slips. In place of circles and pencil it has three sets, A, B and C:

![Ginevra's map at minute 7. Station, Mill, Quarry and Church have circles and belong to set A. Farm 9, Market 12 and Bridge 15 have numbers without a circle: set B. The Hospital has no number: set C](./figures/sets.svg)

*Figure 22: The three sets of the paper on Ginevra's map, just after the Church got its circle. The next place always comes out of B.*

In the language of the station: the rule came first, and the pile that hands out the smallest slip was added by others.

Sources: [[14]](#r14)[[15]](#r15)

<a id="rc-29"></a>
## `RC-29` The ARPANET Changes Its Algorithm, 1979
<!-- Real Cases |  | Ten years of rumors between routers, and the day everybody got the map -->
**What people saw.** In the ARPANET, the forerunner of the internet, packets sometimes ran in loops, and such a loop could last for several seconds. And the network was too slow in adapting to congestion and to important changes in its cables, but could react too quickly to small ones.

**What happened inside.** The first algorithm, of 1969, was a distributed Bellman-Ford. Each node had a table with its estimated delay to all others, and sent it to its neighbors every 128 milliseconds. As the length of a line it took the number of packets that waited for it at that moment, plus a constant.

**The cause** was twofold. The tables were made from other tables, so a wrong belief could wander around, as in [`LI-27`](#li-27). And the length was a snapshot: a queue that's long now says little about the delay of the next packet.

**What was changed.** Each node now measures the real delay of its lines, averaged over 10 seconds, and sends this one fact to all nodes. Each one has the whole map and computes its ways alone, with an algorithm "based on one attributed to Dijkstra". Since May 1979 the network has run on it. The authors measured less than 2 % of the lines and less than 2 % of the processors for all this. Most nodes learned of a change within 100 milliseconds. Loops still occurred, but only for the few packets that were on their way during a change.

![Left, three nodes hand tables to their neighbors, and C believes B, whose way leads through C. Right, each node has the whole map and computes its ways alone](./figures/arpanet.svg)

*Figure 23: What was changed, drawn for three nodes. The example on the left is that of [`LI-27`](#li-27), not one from the paper.*

**What it didn't solve.** A better algorithm doesn't make better weights. A later report by other authors says that the measured delay worked well with light to moderate traffic, but made the ways swing back and forth under heavy load. In July 1987 the network got a new formula for the weights. Dijkstra's algorithm stayed.

In the language of the station: before, each station asked its neighbor "how long do you need to the hospital?". Afterwards each one told all others the minutes of its own roads, and everybody had the whole map under glass.

Sources: [[16]](#r16)[[17]](#r17)

<a id="rc-30"></a>
## `RC-30` Uber Leaves Its Shortcuts, 2015
<!-- Real Cases |  | An excellent preparation that came twelve hours too late for the traffic -->
**What was needed.** Uber shows how many minutes a car needs to get to you, and computes this before each ride is assigned. The answer has to come within 100 milliseconds for 99 of 100 questions. At first it used OSRM with contraction hierarchies, and that answered within a few milliseconds.

**What didn't work.** The minutes. Preparing the roads of the whole world took about 12 hours. So the shortcuts could never contain the traffic of the moment.

**What they tried**, in their own order:

| Attempt | Result |
|---|---|
| Keep the order of the crossings, renew only the shortcuts with changed minutes | 10 minutes for the world when 10 % of the roads change. Still too late |
| Cut the world into regions | A region with many requests couldn't borrow servers from the others. Not built |
| A* without preparation | Good for the short ways from driver to rider, too slow for long ones. For those they went back to the shortcuts without traffic |

**What was changed.** Their own engine, Gurafu, divides the map into layers of small cells that hardly depend on each other. After a change only a small part is prepared again, and the cells at the same time. It went live worldwide in April 2015. The post says that the system answers hundreds of thousands of such questions per second, each in less than 10 milliseconds. It doesn't say how long the new preparation takes after a change.

![An axis on which each mark is ten times the one before. 0.1 seconds is the limit for an answer, 10 minutes the time to renew the shortcuts when 10 % of the roads change, 12 hours the preparation of the world](./figures/uber.svg)

*Figure 24: The answer was quick, its preparation was not. Between the first and the last point lies a factor of 432,000. Times from the post.*

It's the idea of [`RP-24`](#rp-24): separate what changes rarely from what changes all the time. In the language of the station: the glass plate with the main roads was perfect, only the minutes on it were from yesterday.

Sources: [[18]](#r18)

# Build your own
Five small programs, from asking every road to a town with 300 crossings. They run with Python 3.9 or later and need nothing else. Put them into one folder, each one uses those before it.

<a id="by-31"></a>
## `BY-31` Five Steps
<!-- Build Your Own | From one question to a small town | All roads, Dijkstra, A*, Bellman-Ford and both ends -->
**Step 1: ask all roads.** The map as a list, and one question in a loop. This is already a correct program, only a slow one.

```python
"""Step 1: ask every road the same question, again and again, until no number changes."""
import sys

INF = float("inf")
ROADS = [("Station", "Mill", 4), ("Station", "Church", 9), ("Mill", "Church", 3),
         ("Station", "Quarry", 5), ("Quarry", "Farm", 4), ("Church", "Market", 5),
         ("Mill", "Market", 10), ("Market", "Hospital", 6),
         ("Church", "Bridge", 8), ("Bridge", "Hospital", 2)]


def ask_all(roads, start):
    minutes = {place: INF for a, b, _ in roads for place in (a, b)}
    minutes[start], rounds, changed = 0, 0, True
    while changed:
        rounds, changed = rounds + 1, False
        for a, b, cost in roads:
            for u, v in ((a, b), (b, a)):              # every road goes both ways
                if minutes[u] + cost < minutes[v]:     # faster through here?
                    minutes[v], changed = minutes[u] + cost, True
    return minutes, rounds


if __name__ == "__main__":
    roads = ROADS[::-1] if sys.argv[1:] == ["backwards"] else ROADS
    minutes, rounds = ask_all(roads, "Station")
    print(minutes)
    print(f"{rounds} rounds, {rounds * 2 * len(roads)} questions")
```

```text
$ python3 step1.py
{'Station': 0, 'Mill': 4, 'Church': 7, 'Quarry': 5, 'Farm': 9, 'Market': 12, 'Hospital': 17, 'Bridge': 15}
2 rounds, 40 questions
```

`python3 step1.py backwards` reads the list from its end and needs 5 rounds ([`RL-06`](#rl-06)).

**Step 2: smallest first.** New are the lists per place, the pile, the circles and the way back.

```python
"""Step 2: Dijkstra. Always go on from the smallest number that has no circle yet."""
from heapq import heappop, heappush
from step1 import INF, ROADS


def both_ways(roads):
    graph = {}
    for a, b, cost in roads:
        graph.setdefault(a, []).append((b, cost))
        graph.setdefault(b, []).append((a, cost))
    return graph


def dijkstra(graph, start, goal=None):
    minutes, came_from = {start: 0}, {}
    circled, slips = set(), [(0, start)]
    while slips:
        now, u = heappop(slips)            # the smallest number of all
        if u in circled:
            continue                       # an old slip: u got a better number since
        circled.add(u)
        if u == goal:
            break                          # circled, so final
        for v, cost in graph.get(u, ()):
            if cost < 0:
                raise ValueError(f"{u} to {v} costs {cost}: Dijkstra can't use that")
            if now + cost < minutes.get(v, INF):
                minutes[v], came_from[v] = now + cost, u
                heappush(slips, (now + cost, v))
    return minutes, came_from, circled


def way(came_from, start, goal):
    places = [goal]
    while places[-1] != start:
        if places[-1] not in came_from:
            return None                    # nobody ever got there
        places.append(came_from[places[-1]])
    return places[::-1]


if __name__ == "__main__":
    town = both_ways(ROADS)
    minutes, came_from, circled = dijkstra(town, "Station", "Hospital")
    print(minutes["Hospital"], "minutes:", " - ".join(way(came_from, "Station", "Hospital")))
    print("circled:", len(circled), "of", len(town))
```

```text
$ python3 step2.py
17 minutes: Station - Mill - Church - Bridge - Hospital
circled: 8 of 8
```

**Step 3: the guess.** Two things change. The slips carry number + guess in front, and an old slip is recognized by its number, so that a place may be opened again ([`GD-14`](#gd-14)). A `lambda` is a small function without a name: `lambda place: 0` takes a place and gives back 0.

```python
"""Step 3: A*. The same search, but every slip also carries a guess for the rest of the way."""
from heapq import heappop, heappush
from math import dist
from step1 import INF, ROADS
from step2 import both_ways, way

KM = {"Station": (0, 0), "Mill": (2, 2), "Church": (4.2, 0), "Quarry": (-4, -1.5), "Farm": (-5, 1.8),
      "Market": (7.2, 3.6), "Bridge": (10.4, -1), "Hospital": (12, 0)}


def crow(place):
    """Straight to the hospital at 1 km a minute, the most that any road allows. Rounded down."""
    return int(dist(KM[place], KM["Hospital"]) + 1e-9)


def a_star(graph, start, goal, guess):
    minutes, came_from, looked_from = {start: 0}, {}, []
    slips = [(guess(start), 0, start)]
    while slips:
        _, now, u = heappop(slips)         # the smallest sum of number and guess
        if now > minutes[u]:
            continue                       # an old slip
        looked_from.append(u)
        if u == goal:
            break
        for v, cost in graph.get(u, ()):
            if now + cost < minutes.get(v, INF):
                minutes[v], came_from[v] = now + cost, u
                heappush(slips, (now + cost + guess(v), now + cost, v))
    return minutes, came_from, looked_from


if __name__ == "__main__":
    town = both_ways(ROADS)
    rumor = lambda place: 5 if place == "Bridge" else crow(place)
    for name, guess in (("no guess", lambda place: 0), ("as the crow flies", crow), ("a rumor about the bridge", rumor)):
        minutes, came_from, looked_from = a_star(town, "Station", "Hospital", guess)
        print(f"{name}: {minutes['Hospital']} minutes, from {len(looked_from)} places:", ", ".join(looked_from))
```

```text
$ python3 step3.py
no guess: 17 minutes, from 8 places: Station, Mill, Quarry, Church, Farm, Market, Bridge, Hospital
as the crow flies: 17 minutes, from 5 places: Station, Mill, Church, Bridge, Hospital
a rumor about the bridge: 18 minutes, from 5 places: Station, Mill, Church, Market, Hospital
```

The last line is the rumor of the traffic jam: 18 instead of 17.

**Step 4: roads that give back.** No pile and no circles, but a limit of n rounds, and a search for the loop if the limit is reached.

```python
"""Step 4: Bellman-Ford. Roads may give something back, and a loop that pays forever is reported."""
import sys
from math import log
from step1 import INF


def bellman_ford(roads, start):
    """One-way roads (from, to, cost). Returns numbers, came_from, and a paying loop or None."""
    cost_to = {place: INF for a, b, _ in roads for place in (a, b)}
    cost_to[start], came_from = 0, {}
    for _ in range(len(cost_to)):                    # one round more than any honest way has roads
        changed = None
        for u, v, cost in roads:
            if cost_to[u] + cost < cost_to[v] - 1e-12:      # 1e-12: rounding isn't a profit
                cost_to[v], came_from[v], changed = cost_to[u] + cost, u, v
        if changed is None:
            return cost_to, came_from, None
    for _ in cost_to:                                # still changing: walk back into the loop ...
        changed = came_from[changed]
    loop = [changed]
    while len(loop) == 1 or loop[-1] != changed:     # ... and once around it
        loop.append(came_from[loop[-1]])
    return cost_to, came_from, loop[::-1]


BATTERY = [("Station", "Lake", 3), ("Station", "Pass", 5), ("Pass", "Lake", -4), ("Lake", "Village", 2)]
RATES = {("dollar", "euro"): 0.90, ("euro", "dollar"): 1.10, ("euro", "pound"): 0.85, ("pound", "euro"): 1.16,
         ("pound", "dollar"): 1.32, ("dollar", "pound"): 0.75}

if __name__ == "__main__":
    if sys.argv[1:] == ["money"]:
        roads = [(a, b, -log(rate)) for (a, b), rate in RATES.items()]
        _, _, loop = bellman_ford(roads, "dollar")
        money = 1000.0
        for a, b in zip(loop, loop[1:]):
            money *= RATES[a, b]
            print(f"{a} to {b} at {RATES[a, b]:.2f}: {money:8.2f}")
    else:
        cost_to, came_from, loop = bellman_ford(BATTERY, "Station")
        print(cost_to, "loop:", loop)
        print(bellman_ford(BATTERY + [("Village", "Pass", 1)], "Station")[2])
```

```text
$ python3 step4.py
{'Station': 0, 'Lake': 1, 'Pass': 5, 'Village': 3} loop: None
['Village', 'Pass', 'Lake', 'Village']
```

The Lake costs 1, as it should. The second line adds a road from the Village back up to the Pass for 1. Then Pass, Lake, Village, Pass costs -4 + 2 + 1 = -1. No real mountain has such a loop, but a typing error in the map does. The program names the loop instead of a number.

**Step 5: a town.** `make_map` builds streets and main roads, `both_ends` runs two searches with the right rule for stopping. Give it `into`, the same roads turned around, if there are one-way streets. Without it the answers are wrong there.

```python
"""Step 5: a map with 300 crossings, searched from the start, from both ends, and with a guess."""
import random
from heapq import heappop, heappush
from step1 import INF
from step2 import dijkstra, way
from step3 import a_star


def make_map(wide, high, seed=50, main=5):
    """Seconds per block: 10 to 30 on a street, 5 to 7 on every main-th line, which is a main road."""
    rng, graph = random.Random(seed), {(x, y): [] for y in range(high) for x in range(wide)}
    for x, y in graph:
        for v, line in (((x + 1, y), y), ((x, y + 1), x)):
            if v in graph:
                cost = 5 + int(rng.random() * 3) if line % main == 2 else 10 + int(rng.random() * 21)
                graph[x, y].append((v, cost))
                graph[v].append(((x, y), cost))
    return graph


def both_ends(graph, start, goal, into=None):
    """into: the same roads turned around. Needed as soon as there are one-way streets."""
    roads = graph, into or graph                     # the search from the goal drives backwards
    if start == goal:
        return 0, [start], [{start}, set()]
    number, back = ({start: 0}, {goal: 0}), ({}, {})
    circled, slips = (set(), set()), ([(0, start)], [(0, goal)])
    best, middle = INF, None
    while slips[0] and slips[1] and slips[0][0][0] + slips[1][0][0] < best:      # the rule for stopping
        side = 0 if slips[0][0][0] <= slips[1][0][0] else 1
        now, u = heappop(slips[side])
        if u in circled[side]:
            continue
        circled[side].add(u)
        for v, cost in roads[side][u]:
            if now + cost < number[side].get(v, INF):
                number[side][v], back[side][v] = now + cost, u
                heappush(slips[side], (now + cost, v))
                if now + cost + number[1 - side].get(v, INF) < best:
                    best, middle = now + cost + number[1 - side][v], v
    if middle is None:
        return INF, None, circled
    return best, way(back[0], start, middle) + way(back[1], goal, middle)[-2::-1], circled


def draw(wide, high, start, goal, circled, path):
    sign = lambda p: "S" if p == start else "H" if p == goal else "#" if p in path else "o" if p in circled else "."
    return ["".join(sign((x, y)) for x in range(wide)) for y in range(high)]


if __name__ == "__main__":
    wide, high, start, goal = 20, 15, (6, 8), (16, 5)
    town = make_map(wide, high)
    blocks = lambda p: 5 * (abs(p[0] - goal[0]) + abs(p[1] - goal[1]))
    seconds, came_from, circled = dijkstra(town, start, goal)
    a = seconds[goal], way(came_from, start, goal), circled
    total, path, (east, west) = both_ends(town, start, goal)
    b = total, path, east | west
    seconds, came_from, looked_from = a_star(town, start, goal, blocks)
    c = seconds[goal], way(came_from, start, goal), set(looked_from)
    print(f"{'Dijkstra':24}{'from both ends':24}{'A*':24}".rstrip())
    for row in zip(*(draw(wide, high, start, goal, seen, path) for _, path, seen in (a, b, c))):
        print("    ".join(row))
    print("".join(f"{f'{total} s, {len(seen)} circled':24}" for total, _, seen in (a, b, c)).rstrip())
```

```text
$ python3 step5.py
Dijkstra                from both ends          A*
.ooooooooooooo......    ....................    ....................
oooooooooooooooo.o..    .......o.........o..    ....................
ooooooooooooooooooo.    ......ooo.......ooo.    .......ooooooooo....
ooooooooooooooo..o..    .......o......ooooo.    .......o....o.......
oooooooooooooooo.o..    ......oo.....oooooo.    ......ooo..ooo...o..
ooooooooooooooo#Ho..    ..o..ooo.....oo#Hoo.    .....oooo.ooooo#Ho..
ooooooooooooooo#ooo.    ..ooooooo.o.o.o#ooo.    ...oooooooooooo#oo..
oooooo##########oooo    oooooo##########oooo    ...ooo##########ooo.
ooooooSoooooooooooo.    ..ooooSoooo.o....o..    .....oSooooooooooo..
oooooooooooooooo.o..    ..o..oooo........o..    ......oo....o.......
oooooooooooooooooo..    ......oo............    .......o....o.......
ooooooooooooooo..o..    ......oo............    ....................
oooooooooooooooooo..    .......o............    ....................
ooooooooooooooo.....    ....................    ....................
.ooooooooooooo......    ....................    ....................
112 s, 255 circled      112 s, 88 circled       112 s, 79 circled
```

`S` is the start, `H` the goal, `o` a circle, `#` the way. All three find 112 seconds. Dijkstra circles 255 of the 300 crossings, also the whole west, both ends 88 together, and A* 79. The way leaves the direct line and takes the main road, that's the row with ten `#`.

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | Stopping too early, a road below zero, and an infinity with an end -->
Three mistakes from this page, built into one program: [break.py](build/break.py). Its search is Dijkstra's without two of its rules.

**Stop at the first number of the goal** instead of at its circle:

```text
$ python3 break.py first
Hospital: 18 minutes
```

One minute too many, and no error.

**Take a road below zero.** This is Ginevra's battery map:

```text
$ python3 break.py negative
{'Station': 0, 'Lake': 3, 'Pass': 5, 'Village': 5}
```

Right would be Lake 1 and Village 3. The Village is wrong too, although no negative road leads to it: the mistake travels on. `step2.py` refuses the same map: "Pass to Lake costs -4: Dijkstra can't use that".

**Infinity in 4 bytes** stands in [`LI-26`](#li-26): `python3 break.py infinity`.

**Find such mistakes yourself.** All three pass a test with one or two maps drawn by hand. What finds them is a second program that's slow and stupid, and thousands of small random maps. [checks.py](checks.py) does that with five commands, and starting it without one lists them.

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | Roadworks, two stations, a forbidden turn and a tall truck -->
**1.** Roadworks: from the Church to the Bridge it takes 10 minutes today instead of 8. Which way does Otso take, and how long does he need? First with a pencil, then with the program.

<details>
<summary>Answer</summary>

Over the Bridge it would be 4 + 3 + 10 + 2 = 19. Over the Market it's 4 + 3 + 5 + 6 = 18.

```python
"""Roadworks: Church to Bridge takes 10 minutes today."""
from step1 import ROADS
from step2 import both_ways, dijkstra, way

roads = [(a, b, 10 if (a, b) == ("Church", "Bridge") else cost) for a, b, cost in ROADS]
minutes, came_from, _ = dijkstra(both_ways(roads), "Station")
print(minutes["Hospital"], way(came_from, "Station", "Hospital"))
```

```text
$ python3 ex1.py
18 ['Station', 'Mill', 'Church', 'Market', 'Hospital']
```

</details>

**2.** A second ambulance stands at the Bridge. For each place: which of the two is there first? Use one search, not two.

<details>
<summary>Answer</summary>

Both starts go on the pile with the number 0. Each place also remembers whose number reached it. The work is the same as for one start, however many stations there are. This is the core of [ex2.py](build/ex2.py):

```python
def nearest(graph, starts):
    minutes, sent_by = {s: 0 for s in starts}, {s: s for s in starts}
    slips = sorted((0, s) for s in starts)
    while slips:
        now, u = heappop(slips)
        if now > minutes[u]:
            continue
        for v, cost in graph[u]:
            if now + cost < minutes.get(v, INF):
                minutes[v], sent_by[v] = now + cost, sent_by[u]
                heappush(slips, (now + cost, v))
    return {v: (sent_by[v], minutes[v]) for v in minutes}

```

```text
$ python3 ex2.py
Station Station 0
Bridge Bridge 0
Church Station 7
Hospital Bridge 2
Mill Station 4
Quarry Station 5
Market Bridge 8
Farm Station 9
```

The Church is 7 minutes from the Station and 8 from the Bridge.

</details>

**3.** Nobody who comes from the Mill may turn into the Bridge road at the Church. What's the fastest way to the Bridge now? Why does a search with one number per place fail?

<details>
<summary>Answer</summary>

The Church is reached first over the Mill, at 7, and gets its circle. But from there the turn is forbidden. The way that works comes over the straight road at 9, and an ordinary search has thrown its slip away. It would offer the way around over the Hospital, 18 + 2 = 20. So a vertex has to be "here, coming from there":

```python
"""A turn that isn't allowed: whoever comes from the Mill may not turn into the Bridge road at the Church."""
from step1 import ROADS
from step2 import both_ways, dijkstra

BANNED = {("Mill", "Church", "Bridge")}
town = both_ways(ROADS)

# A vertex is now "at this place, coming from there".
turns = {("Station", None): [((v, "Station"), cost) for v, cost in town["Station"]]}
for before in town:
    for here, _ in town[before]:
        turns[here, before] = [((v, here), cost) for v, cost in town[here] if (before, here, v) not in BANNED]

minutes, _, _ = dijkstra(turns, ("Station", None))
best = {}
for (place, _), now in minutes.items():
    best[place] = min(now, best.get(place, now))
print("Bridge:", best["Bridge"], " Church:", best["Church"], " Hospital:", best["Hospital"])
print(len(town), "places became", len(turns), "vertices")
```

```text
$ python3 ex3.py
Bridge: 17  Church: 7  Hospital: 18
8 places became 21 vertices
```

9 + 8 = 17 for the Bridge. The Hospital now takes 18, over the Market. The 21 vertices are the 20 directions of the roads and the start.

</details>

**4.** A tall truck wants to go to the Hospital. On each road hangs a lowest bridge or cable. Which way lets the tallest truck through?

<details>
<summary>Answer</summary>

Only the question changes. A way is as high as its lowest place, so the new label is `min(height so far, this road)`, and the *largest* one is taken first. The proof still works: going on can't make a way higher, just as minutes can't make it shorter. This is the core of [ex4.py](build/ex4.py), which also holds the heights:

```python
def tallest(graph, start, goal):
    height, came_from, slips = {start: 99}, {}, [(-99, start)]      # heapq gives the smallest, so minus
    while slips:
        now, u = heappop(slips)
        if -now < height[u]:
            continue
        if u == goal:
            return height[u], way(came_from, start, goal)
        for v, limit in graph[u]:
            through = min(-now, limit)                  # a way is as high as its lowest place
            if through > height.get(v, 0):
                height[v], came_from[v] = through, u
                heappush(slips, (-through, v))


```

```text
$ python3 ex4.py
3.8 ['Station', 'Mill', 'Church', 'Market', 'Hospital']
```

3.80 meters, and the lowest place is the very first road.

</details>

The page's other programs are [slow.py](slow.py), [payload.py](payload.py), [checks.py](checks.py), [count.py](count.py), [hierarchy.py](hierarchy.py), [all_pairs.py](all_pairs.py), [rumor.py](rumor.py) and [speed.py](speed.py), which compiles [speed.c](speed.c) and needs a C compiler.

# Reference
To look something up.

<a id="rf-34"></a>
## `RF-34` Common Mistakes
<!-- Reference | Quick answers | What people get wrong about shortest paths -->
| What people say | What's true |
|---|---|
| "The first way found to the goal is the shortest" | Only when the goal gets its circle. On Ginevra's map the first one takes 18, the best one 17 |
| "Dijkstra throws an error on negative weights" | Only if somebody built the check in. Without it the number is wrong, and nobody says a word |
| "Then I add 10 to all weights, and nothing is negative any more" | That punishes ways with many roads, 10 for each. Station-Lake becomes 13 and Station-Pass-Lake 5 - 4 + 20 = 21, and the wrong one wins again. What works is lifting each road by its own amount ([`NE-11`](#ne-11)) |
| "Negative weights always need Bellman-Ford" | A net without loops needs only one pass in the right order |
| "A* is an approximation" | With a guess that never says too much it's exact. With one that does, it isn't |
| "The search from both ends stops when they meet" | That was wrong in about every sixth random town |
| "Map services run Dijkstra on the whole map" | A continent would take seconds per question. They prepare the map and then look at a few hundred or thousand places |
| "The algorithm of 2025 makes Dijkstra obsolete" | It grows more slowly, but in a test with up to 10 million places it was 3 to 4 times slower |
| "Infinity is just a very large number" | Infinity + 5 in 4 bytes is a very small one |

<a id="rf-35"></a>
## `RF-35` Glossary
<!-- Reference |  | The words that the table of Level 1 doesn't have -->
| Word | Meaning |
|---|---|
| Admissible | a guess that never says more than the true rest of the way, and 0 at the goal |
| ALT | A* with landmarks and the triangle inequality |
| Arbitrage | making money by exchanging it in a loop |
| Bidirectional | searching from the start and from the goal at the same time |
| Consistent | a guess that falls by at most the length of a road along that road |
| Contraction | removing a place and keeping its best ways as shortcuts |
| Customization | the short part of the preparation that depends on the minutes only |
| Johnson's algorithm | one Bellman-Ford search for the heights, then Dijkstra on lifted roads |
| Lazy deletion | leaving old slips in the heap and skipping them later |
| Negative cycle | a loop whose weights add up to less than zero |
| Shortest-path tree | the best ways to all places, one `came_from` for each |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Boost Graph 1.90, dijkstra_shortest_paths.hpp, `negative_edge` [link](https://raw.githubusercontent.com/boostorg/graph/boost-1.90.0/include/boost/graph/dijkstra_shortest_paths.hpp) | `read` |
| <a id="r2"></a>2 | NetworkX 3.7, `_dijkstra_multisource` and `johnson` in weighted.py [link](https://raw.githubusercontent.com/networkx/networkx/networkx-3.7/networkx/algorithms/shortest_paths/weighted.py) | `read` |
| <a id="r3"></a>3 | Bast, Delling, Goldberg, Müller-Hannemann, Pajor, Sanders, Wagner, Werneck, "Route Planning in Transportation Networks", 2015, tables 1 and 2 [link](https://arxiv.org/pdf/1504.05140) | `read` |
| <a id="r4"></a>4 | Dial, "Algorithm 360: Shortest-path forest with topological ordering", Communications of the ACM 12, 1969 | `lit` |
| <a id="r5"></a>5 | Duan, Mao, Mao, Shu, Yin, "Breaking the Sorting Barrier for Directed Single-Source Shortest Paths", 2025 [link](https://arxiv.org/abs/2504.17033) | `read` `exp` |
| <a id="r6"></a>6 | "Implementation and Experimental Analysis of the Duan et al. (2025) Algorithm for Single-Source Shortest Paths", version 3 [link](https://arxiv.org/pdf/2511.03007v3) | `read` `exp` |
| <a id="r7"></a>7 | Goldberg, Harrelson, "Computing the Shortest Path: A* Search Meets Graph Theory", MSR-TR-2004-24, abstract [link](https://www.microsoft.com/en-us/research/publication/computing-the-shortest-path-a-search-meets-graph-theory/) | `seen` |
| <a id="r8"></a>8 | Geisberger, Sanders, Schultes, Delling, "Contraction Hierarchies: Faster and Simpler Hierarchical Routing in Road Networks", 2008 [link](https://turing.iem.thm.de/routeplanning/hwy/contract.pdf) | `read` |
| <a id="r9"></a>9 | OSRM, README, the two pipelines [link](https://raw.githubusercontent.com/Project-OSRM/osrm-backend/00e5b5505c10e133626b3acb6d3c4ac1ea590977/README.md) | `read` |
| <a id="r10"></a>10 | OSRM wiki, "Traffic", read in December 2026 [link](https://github.com/Project-OSRM/osrm-backend/wiki/Traffic) | `read` |
| <a id="r11"></a>11 | Boost Graph 1.90, relax.hpp, `closed_plus` [link](https://raw.githubusercontent.com/boostorg/graph/boost-1.90.0/include/boost/graph/relax.hpp) | `read` |
| <a id="r12"></a>12 | Malkin, "RIP Version 2", RFC 2453, 1998, section 3.4 [link](https://www.rfc-editor.org/rfc/rfc2453.txt) | `read` |
| <a id="r13"></a>13 | Moy, "OSPF Version 2", RFC 2328, 1998, section 16.1 [link](https://www.rfc-editor.org/rfc/rfc2328.txt) | `read` |
| <a id="r14"></a>14 | Oral history interview with Edsger W. Dijkstra by Philip Frana, August 2, 2001, Charles Babbage Institute, OH 330 [link](https://conservancy.umn.edu/bitstream/11299/107247/1/oh330ewd.pdf) | `read` |
| <a id="r15"></a>15 | Dijkstra, "A Note on Two Problems in Connexion with Graphs", Numerische Mathematik 1, 1959, pages 269 to 271 [link](https://ir.cwi.nl/pub/9256/9256D.pdf) | `read` |
| <a id="r16"></a>16 | McQuillan, Richer, Rosen, "The New Routing Algorithm for the ARPANET", IEEE Transactions on Communications 28(5), May 1980 [link](https://www.cs.yale.edu/homes/lans/readings/routing/mcquillan-darpa_routing-1980.pdf) | `read` |
| <a id="r17"></a>17 | Khanna, Zinky, "The Revised ARPANET Routing Metric", SIGCOMM 1989 [link](https://www.cs.princeton.edu/~jrex/teaching/spring2005/reading/khanna89.pdf) | `read` |
| <a id="r18"></a>18 | Nguyen, "ETA Phone Home: How Uber Engineers an Efficient Route", Uber Engineering, November 3, 2015 [link](https://www.uber.com/blog/engineering-routing-engine) | `read` |
| <a id="r19"></a>19 | Bellman, "On a routing problem", Quarterly of Applied Mathematics 16, 1958, the journal's page [link](https://www.ams.org/journals/qam/1958-16-01/S0033-569X-1958-0102435-2/) | `seen` |
| <a id="r20"></a>20 | Ford, "Network Flow Theory", RAND P-923, 1956, the publisher's page [link](https://www.rand.org/pubs/papers/P923.html) | `seen` |
| <a id="r21"></a>21 | Boost Graph 1.90, documentation of `floyd_warshall_all_pairs_shortest_paths`, O(V³) [link](https://raw.githubusercontent.com/boostorg/graph/boost-1.90.0/doc/floyd_warshall_shortest.html) | `read` |
| <a id="r22"></a>22 | Boost Parallel Graph 1.90, delta_stepping_shortest_paths.hpp, after Meyer and Sanders 2003 [link](https://raw.githubusercontent.com/boostorg/graph_parallel/boost-1.90.0/include/boost/graph/distributed/delta_stepping_shortest_paths.hpp) | `read` |
