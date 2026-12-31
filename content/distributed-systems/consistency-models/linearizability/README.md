<!-- AD-08.19 | deep | L -->
# Linearizability
`AD-08.19` [Distributed Systems](../../README.md) › Replica Consistency › Consistency Models · about 81 minutes

A website keeps its data on several computers at once. Linearizability is the promise that nobody can tell: it looks as if there were only one copy, and every change happened at a single instant. This page shows what the promise says exactly, how to test a system for it with a pencil and with a program, how databases keep it, and what it costs. After it you can say which reads of a system need it, switch it on in etcd, Consul or MongoDB, and prove from a log that somebody broke it.

**Needs**: [Compare-and-Swap (CAS)](../../../low-level-design/synchronization-primitives/compare-and-swap/README.md). **Leads to**: [Sequential Consistency](../sequential-consistency/README.md), [Raft](../../consensus/raft/README.md), [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [Jepsen Tests](../../proving-a-design/jepsen-tests/README.md), [Isolation Levels](../../../data-storage/isolation-locking/isolation-levels/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Three Signs</a></td><td>How two honest signs send somebody onto a closed slope</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Single Sign</a></td><td>What exactly went wrong, and what was still all right</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Keeping the Promise</a></td><td>Three ways to make three signs look like one, and a trap</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Signs to Servers</a></td><td>What the signs, the calls and the promise are in a computer system</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Histories -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Histories</h3>
    <h8>From the call to the answer</h8></td>
    <td nowrap><code>HI-05</code></td><td><a href="#hi-05">Operation Intervals</a></td><td>Why an operation is a bar and not a point</td></tr>
    <tr><td nowrap><code>HI-06</code></td><td><a href="#hi-06">Linearization Points</a></td><td>How three people's operations get one common order</td></tr>
    <tr><td nowrap><code>HI-07</code></td><td><a href="#hi-07">Checking with a Pencil</a></td><td>A procedure that finds the dots, or proves that there are none</td></tr>
    <tr><td nowrap><code>HI-08</code></td><td><a href="#hi-08">Operations Without an Answer</a></td><td>Why a timeout stays open in the history forever</td></tr>
    <!-- Usage -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Usage</h3>
    <h8>What to call, and when</h8></td>
    <td nowrap><code>US-09</code></td><td><a href="#us-09">Compare-and-Set</a></td><td>Why reads and writes alone can't give a thing to only one person</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">Which Reads Need It</a></td><td>Where a stale answer does harm, and where nobody would notice</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Read Settings in Real Systems</a></td><td>How to ask for it, and what you get if you don't ask</td></tr>
    <tr><td nowrap><code>US-12</code></td><td><a href="#us-12">Waiting Time & Lost Answers</a></td><td>What the promise costs in milliseconds, near and far, and in a cut</td></tr>
    <!-- Related Models -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Related Models</h3>
    <h8>Neighbors with similar names</h8></td>
    <td nowrap><code>RM-13</code></td><td><a href="#rm-13">Linearizability vs Serializability</a></td><td>One object and real time, or many objects and any order</td></tr>
    <tr><td nowrap><code>RM-14</code></td><td><a href="#rm-14">Weaker Consistency Models</a></td><td>What each weaker promise gives up, tested on the same afternoon</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Replicated Registers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Replicated Registers</h3>
    <h8>Three copies, no leader</h8></td>
    <td nowrap><code>RR-15</code></td><td><a href="#rr-15">Quorum Read During a Write</a></td><td>How two correct quorum reads return the new value and then the old one</td></tr>
    <tr><td nowrap><code>RR-16</code></td><td><a href="#rr-16">ABD: Read, Repair, Answer</a></td><td>How a reader that writes back closes the gap, and what it still can't do</td></tr>
    <tr><td nowrap><code>RR-17</code></td><td><a href="#rr-17">Anomaly Rate & Latency</a></td><td>How often it goes wrong per million pairs, and what the repair costs</td></tr>
    <!-- Leader Reads -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Leader Reads</h3>
    <h8>Who's still in office?</h8></td>
    <td nowrap><code>LR-18</code></td><td><a href="#lr-18">Log Reads, ReadIndex & Leases</a></td><td>Three proofs that a leader may answer, and the first step that is easily forgotten</td></tr>
    <tr><td nowrap><code>LR-19</code></td><td><a href="#lr-19">Stale Leader Reads</a></td><td>How long a replaced leader keeps answering, and why a timeout doesn't cure it</td></tr>
    <tr><td nowrap><code>LR-20</code></td><td><a href="#lr-20">Commit Wait</a></td><td>How good clocks let any copy answer, and why the writer waits</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>What no design can avoid</h8></td>
    <td nowrap><code>LI-21</code></td><td><a href="#li-21">Latency Lower Bound</a></td><td>Why reads and writes can't both be fast across an ocean</td></tr>
    <tr><td nowrap><code>LI-22</code></td><td><a href="#li-22">Unavailability Under Partition</a></td><td>Which side of a cut has to fall silent, and for how long</td></tr>
    <tr><td nowrap><code>LI-23</code></td><td><a href="#li-23">Locality</a></td><td>Why two linearizable entries make a linearizable pair, and what that is good for</td></tr>
    <!-- Payloads -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Payloads</h3>
    <h8>What goes over the wire and into the log</h8></td>
    <td nowrap><code>PL-24</code></td><td><a href="#pl-24">History Record Format</a></td><td>How a test writes down who asked when</td></tr>
    <tr><td nowrap><code>PL-25</code></td><td><a href="#pl-25">etcd Range Request</a></td><td>The two bytes that turn a safe read into one that may be old</td></tr>
    <!-- Checking -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Checking</h3>
    <h8>From the pencil to a program</h8></td>
    <td nowrap><code>CH-26</code></td><td><a href="#ch-26">Wing-Gong Search</a></td><td>How a program tries all orders without trying nonsense</td></tr>
    <tr><td nowrap><code>CH-27</code></td><td><a href="#ch-27">Checking Cost</a></td><td>Why ten clients are easy, twenty are hard, and timeouts are poison</td></tr>
    <!-- Operations -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Operations</h3></td>
    <td nowrap><code>OP-28</code></td><td><a href="#op-28">Finding a Stale Read</a></td><td>A complaint that can't be reproduced, and the number that solves it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Who broke the promise</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">etcd and Consul Stale Reads, 2014</a></td><td>Two stores answered "consistent" reads from a leader that nobody had asked</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">MongoDB Stale Reads, 2015</a></td><td>The strongest settings of a database, and a value from before the write</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Facebook Consistency Study, 2015</a></td><td>How often real readers noticed that there is more than one copy</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 14 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one story to a store that keeps its word</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">Smallest Checker</a></td><td>Can one single sign explain an afternoon?</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Search with a Memory</a></td><td>Longer histories, open operations, and the smallest contradiction</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Three Copies That Fail</a></td><td>A store without a leader, caught by the checker</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">The Repair</a></td><td>Four lines that make the contradiction impossible</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Break It: a Leader Without a Question</a></td><td>Compare-and-set, and the leader in the valley</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Exercises</a></td><td>Five tasks, from the pencil to a weaker promise</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-38</code></td><td><a href="#rf-38">What People Get Wrong</a></td><td>Eleven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-39</code></td><td><a href="#rf-39">Formulas & Constants</a></td><td>The sums of this page in one place</td></tr>
    <tr><td nowrap><code>RF-40</code></td><td><a href="#rf-40">Glossary</a></td><td>Terms, each with an image</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A winter afternoon at a ski slope. No computer needed.

<a id="id-01"></a>
## `ID-01` Three Signs
<!-- The Idea | A scene | How two honest signs send somebody onto a closed slope -->
Three lifts lead up to the same slope. At the bottom of each one hangs a sign: OPEN or CLOSED. Whoever wants to ride up looks at the sign.

![A snowy mountainside under a blue sky. The small chairs of a lift hang in a line across the snow](./figures/ski-lift.jpg)
*Figure 1: One mountain, and the people at the bottom can't see what the snow is like at the top. They trust a sign. Photo: Liridon, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:New_ski_lift,_Kodra_e_Diellit,_North_Macedonia.jpg). Scaled down.*

Reto looks after the slope. At two in the afternoon he sees fresh cracks in the snow and closes it. He phones the three stations, one after the other, and at each station somebody turns the sign.

Carla looks up at lift 1 at four past two and reads CLOSED. At ten past two she phones her friend Yann: "They've closed it!" A minute later Yann looks up at lift 3. That sign still says OPEN. He trusts it and rides up.

![Four pictures. Reto closes the slope by phone, and sign 1 changes. Carla reads CLOSED at lift 1. She phones Yann. Yann, at lift 3, reads OPEN and rides up](./figures/comic.svg)
*Figure 2: Nobody lied and nobody was careless. Yann still rides up to a closed slope.*

Look at the same quarter of an hour once more, sign by sign.

![Three bars from 14:00 to 14:23. Sign 1 changes at 14:03, sign 2 at 14:16, sign 3 at 14:20. Carla looks at sign 1 at 14:04 and sees closed. Yann looks at sign 3 at 14:11 and sees open](./figures/signs.svg)
*Figure 3: The news travels to the signs in 20 minutes, and from Carla to Yann in one. Her call is faster than Reto's round.*

Yann hears "closed" and then reads "open". What should he think? Perhaps that Carla is wrong. Or that they have opened it again. The signs behave as if time ran backward: first the new word, then the old one.

<a id="id-02"></a>
## `ID-02` One Single Sign
<!-- The Idea |  | What exactly went wrong, and what was still all right -->
Nobody can turn three signs in the same instant, and nobody asks for that. While Reto is still phoning, "open" and "closed" can both be fine answers.

Suppose Yann had looked up at one minute past two, before Carla did. He reads OPEN. Three minutes later Carla reads CLOSED. Nothing is wrong with that. If there were only one sign, and Reto had turned it at three past two, both would have seen exactly the same.

![Reto's closing lasts from minute 0 to 20. Yann looks after 1 minute and sees open. Carla looks after 4 minutes and sees closed. Three numbered dots mark one instant in each bar: Yann, Reto, Carla](./figures/allowed.svg)
*Figure 4: Each bar is something that takes time. Each dot is the one instant at which it counts. If such dots can be found, one single sign could have done it.*

In the real story no such dots exist. Carla read CLOSED, so the single sign must have been turned before she looked away. Yann looked up later and read OPEN, so it can't have been turned yet. Both can't be true.

So that's the promise people want: **it looks as if there were only one sign.** Every look counts for one instant between looking up and looking away. Reto's closing counts for one instant between his first call and his last "done". And all these instants stand in one row, the same for everybody. In one sentence for the way home:

> Once somebody has read the new word, nobody who looks up later reads the old one.

<a id="id-03"></a>
## `ID-03` Keeping the Promise
<!-- The Idea |  | Three ways to make three signs look like one, and a trap -->
The three signs stay. What changes is what people do before they believe one.

![Three pictures. Yann phones Reto, who says: closed since two. Carla hears closed, change 2, from lift 1 and open, change 1, from lift 2, and has lift 2 changed. Two stations promise Reto to obey nobody else before half past two](./figures/cures.svg)
*Figure 5: Three ways to look at three signs and see one.*

- **A. Ask Reto himself.** He knows what he decided last. But now everybody asks one person, and if his line is dead, nobody gets an answer.
- **B. Ask two of the three stations.** For this Reto numbers his changes, and each sign shows the number too: "OPEN, change 1", then "CLOSED, change 2". If two stations disagree, the higher number is the newer word. Then make sure that two stations show it before you go on. After Carla has done that, Yann can ask any two stations: at least one of them already has the news. That's because two and two are more than three.
- **C. A promise with an end.** Two stations promise Reto: "Until half past two we take orders from nobody but you." Whoever wants to close or open the slope needs two of the three stations, and only one is still free to obey somebody else. So until half past two nobody but Reto can change the word, and he can answer every question at once, without calling anybody. At half past two he has to stop, or ask for a new promise, and his watch must not be slower than theirs. The price comes when he falls silent: until half past two nobody can take his place.

Way A has a trap. A week later Reto is down in the valley, and his radio is dead.

![Three pictures. Reto stands in the valley with a dead radio. Selma, his deputy, closes the slope. Yann meets Reto and hears: open, as far as I know](./figures/valley.svg)
*Figure 6: Reto was in charge, and nobody could tell him that he no longer is.*

Selma did the right thing, and Reto said what he knew. The mistake is to believe somebody who was in charge without asking whether they still are. Before Reto answers, he has to reach a station that confirms it. If he reaches nobody, the right answer is: "I can't tell you." That's hard to say, and it's the only safe answer.

![Two pictures. Reto phones station 2 before he answers and hears that Selma is in charge and the slope is closed. In the second one nobody answers, and he tells Yann: I can't tell you](./figures/asks.svg)
*Figure 7: The cure is one question more. If it gets no answer, neither does Yann.*

<a id="id-04"></a>
## `ID-04` From Signs to Servers
<!-- The Idea |  | What the signs, the calls and the promise are in a computer system -->
The ski area gets an app. "Slope 7: open" now stands in a computer that answers requests from phones. Such a computer is called a **server**. One server can break, so three of them store the same entry. Those are the three signs, and the app has inherited the problem of the slope.

![Phones on the left, three servers on the right. Reto's phone has reached server 1, which says closed. Servers 2 and 3 still say open. Carla's phone asks server 1, Yann's phone asks server 3](./figures/system.svg)
*Figure 8: One change is on its way, and two people with the same app ask two different servers.*

| Word | On the slope | In plain words |
|---|---|---|
| **Copy** | one of the three signs | the same entry, stored on another computer |
| **Write** | Reto's round of calls | a change, from the request until it's confirmed |
| **Read** | a look at a sign | a question, from asking until the answer is there |
| **Stale** | OPEN on lift 3 at 14:11 | an answer that was right a moment ago |
| **Version** | change 1, change 2 | a number that goes up with each change, so that everybody can tell which value is newer |
| **Leader** | Reto, later Selma | the one computer that decides what the newest value is |
| **Lease** | "until half past two we obey only you" | a promise with an end |
| **Linearizable** | as if there were one sign | each action seems to happen at one instant, and everybody sees the same order |

**Where the picture stops being true.** A minute on the slope is a ten-thousandth of a second between computers, so Reto's 20 minutes are over in two thousandths of a second. Carla can see her sign directly, while a phone always has to ask, and the answer is already on its way when things change. And a station that's told to turn its sign will do it once. A server can crash in the middle, or get the same order twice.

**Where you've met it.** You pay a bill, the app says "paid", you open the list of payments, and yours is missing. You reload, and there it is. You reload again, and it's gone. Each page came from another copy. No money was lost, and nobody who looks into it an hour later will find anything wrong. Facebook measured how often its readers got an answer that a single copy couldn't have given: at least [4 to 7 times in a million reads](#rc-31), depending on the kind of entry.

**In one breath**: data lies on several computers, and a change reaches them one after the other. Linearizable means that you can't notice it: every read and every change seems to happen at one instant between asking and getting the answer, and once somebody has seen the new value, nobody who asks later gets the old one. A system with three computers keeps that promise by asking two of them before it answers, and by making sure that two have the news before it passes it on. If it can't reach two, it has to say "I don't know".

How do you check such a promise if you only have a list of who asked when, and what they were told? You can do it with a pencil.

# Level 2: How it works
The ski area grows into a chain with 400 slopes, and 100,000 phones ask for the state of a slope every ten seconds. That's 10,000 reads a second.

The words of this level. A **register** is one entry that can be read and written, here `slope:7`. An **operation** is one read or write, with a start and an end. Two operations **overlap** if neither was finished before the other began. A **cache** is a store of copies close to the user, which may be a little old. A **history** is the list of all operations with their times and results. A **replica** is one of the copies. A **majority** is more than half of them, two of three. A **round trip** is a message and its answer. **Latency** is the time that somebody waits. A **partition** is a cut in the network: all servers run, but some can't reach the others.

```mermaid
sequenceDiagram
    autonumber
    participant R as Reto's phone
    participant L as Server 1<br/>(leader)
    participant F as Servers 2 and 3
    participant Y as Yann's phone
    R->>L: write closed
    L->>F: store closed, version 2
    F-->>L: server 2 has it
    L-->>R: done
    Y->>L: read slope 7
    L->>F: am I still the leader?
    F-->>L: server 3: yes
    L-->>Y: closed, version 2
```
*Figure 9: The usual way with a leader. A write counts when two of three have it, and a read asks whether the leader is still in office.*

1. **Reto's phone** sends the change to the leader. His operation begins here.
2. **The leader** sends it to the others, with the next version number.
3. **One of them** confirms. With the leader itself that makes two of three.
4. **"Done"** goes back to Reto. His operation ends here.
5. **Yann's phone** asks the leader.
6. **The leader** asks another server whether it's still in office.
7. **"Yes"**: with the leader itself that's two of three again.
8. **Now** Yann gets his answer.

Without steps 6 and 7 this would be Reto in the valley. The other way, without any leader, is way B of Level 1. Both come back in Level 3 with their messages and times.

## Reference app
| Parameter | Value | On the slope | Origin |
|---|---|---|---|
| Copies | 3, on servers 1, 2 and 3, each in another building of one city | three signs | set |
| One way between two servers, or between a phone's entry point and a server | 0.3 ms, so 0.6 ms for a round trip | | set |
| Scale | 1 minute of Level 1 = 0.1 ms | 14:11 is 1.1 ms | set |
| Reto's write reaches the copies after | 0.3, 1.6 and 2.0 ms, because two messages are held up | 14:03, 14:16, 14:20 | set |
| Writing safely to a disk (a flush) | 0.9 ms | | set |
| Majority | 2 of 3 | two stations | calc |
| Reads | 100,000 phones / 10 s = 10,000/s | | set, calc |
| Changes of a busy entry, such as the number of people at a lift | 10 per second | | set |
| Far copies | Virginia, Frankfurt, São Paulo: 90, 115 and 200 ms for a round trip | | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Times leave out the phone's own mobile network, and waiting for a processor.

<a id="hi-05"></a>
## `HI-05` Operation Intervals
<!-- Histories | From the call to the answer | Why an operation is a bar and not a point -->
Reto can say when he began to phone and when the last station said "done". He can't say when the slope "was closed", because each sign has a minute of its own. A program is in the same position. It knows two times of an operation, the **call** and the **return**, and what happened in between is hidden in the network.

So an operation is drawn as a bar. That gives exactly two relations between two bars, and the whole definition uses nothing else:

- **A before B**: A's return came before B's call. Everybody has to respect that order, because somebody could have told B's client about A. Carla did.
- **A overlaps B**: neither was finished when the other began. Then the system may choose the order.

| In the story | Relation | Because |
|---|---|---|
| Carla's look (4 to 5) and Yann's (11 to 12) | Carla before Yann | 5 is earlier than 11 |
| Reto's closing (0 to 20) and Carla's look | overlap | Carla began before Reto was done, and he before she was |
| Reto's closing and Yann's look | overlap | the same |

Whose clock measures the bars? In a test, one computer runs all clients, or their clocks are known to be close to each other. If two clocks can be 35 ms apart, 35 ms are added at both ends of each bar. The bars grow, more of them overlap, and the check finds less, but what it finds is real. Facebook did [exactly that](#rc-31).

<a id="hi-06"></a>
## `HI-06` Linearization Points
<!-- Histories |  | How three people's operations get one common order -->
Put one dot into every bar. The dot is the instant at which the operation "really happened", and it's called the **linearization point**. Now read the dots from left to right as if there were one single register. If each read returns what the last write before it wrote, the history is **linearizable**. Herlihy and Wing, who defined it in 1990, say it like this: each operation "takes effect instantaneously at some point between its invocation and its response" [[1]](#r1).

![Six operations as bars, with dots numbered 1 to 6: Carla reads open, Reto writes closed, Yann reads closed twice, Selma writes open, Carla reads open](./figures/six.svg)
*Figure 10: Six operations of four people. The dots are in one order, and each read shows what the last write before it left behind.*

Three things surprise people here:

- **Overlapping reads may differ.** Carla reads open from 9 to 11, Yann reads closed from 10 to 14, and Selma's write is under way. Dot 4 comes before dot 5, dot 6 after it. Nobody has to wait for anybody.
- **The dot of the write can lie far from its end.** Selma's write counts at 10.4 and returns at 12.
- **You only have to show that dots exist.** Nobody claims that the system did it at these instants. One possible explanation is enough.

A list of bars is judged as a whole. No single read is "wrong": in the story of Level 1 Yann's answer is impossible only because Carla had hers before.

<a id="hi-07"></a>
## `HI-07` Checking with a Pencil
<!-- Histories |  | A procedure that finds the dots, or proves that there are none -->
Is a history linearizable? Take a pencil and work from left to right.

1. **Draw the bars**, with what was written or read.
2. **Find the first end** among the bars that have no dot yet. Only bars that began before this end can be next. All others came later, so they have to wait.
3. **Choose one of them** that fits the register as it stands. A write always fits. A read fits only if it returned the current value.
4. **Give it the next dot**, and go back to step 2.
5. **Stuck?** Take back the last choice and try another. If all choices are used up, the history is not linearizable.

Try it with the story of Level 1. The register starts as open, times are minutes after two.

| Step | Bars left | First end | May be next | Fits? |
|---:|---|---:|---|---|
| 1 | Reto 0 to 20 writes closed, Carla 4 to 5 reads closed, Yann 11 to 12 reads open | 5 (Carla) | Reto, Carla | Carla doesn't, the register says open. So Reto |
| 2 | Carla, Yann | 5 (Carla) | Carla | closed: fits |
| 3 | Yann | 12 (Yann) | Yann | open: doesn't fit |

There was only one choice in step 1, so nothing can be taken back. **No order fits.** That's a proof, and it needed no knowledge about signs, servers or networks. Only the times and the answers.

A second look at step 1 shows what makes the check hard. With ten overlapping writes there would be ten choices, then nine, then eight. [Checking Cost](#ch-27) counts them.

<a id="hi-08"></a>
## `HI-08` Operations Without an Answer
<!-- Histories |  | Why a timeout stays open in the history forever -->
Reto's phone sends "closed" and gets no answer. Did it happen? Nobody knows: the request may have been lost, or only the answer. It may even arrive ten minutes later.

So the bar has no end. It overlaps with everything that comes after it, and the write **may** get a dot anywhere behind its call, **or none at all**.

![Reto's write has no end and its bar runs on dashed. Carla reads open at 5, Yann reads closed at 30, so the write happened between them. Carla's second read, open at 40, is red](./figures/pending.svg)
*Figure 11: Yann's read proves that the lost write happened after all. From then on it can't be undone.*

As long as everybody reads open, the write needs no dot: it's lost, or still on its way. When Yann reads closed at 30, it must have got its dot before his read was over. Carla's open at 40 is then impossible.

Two rules for programs follow from this:

- **A timeout is not a "no".** If the client simply writes again, the second write is a new operation. That's harmless for "closed" and harmful for "add 100 euros". The cure is a number on the request that stays the same when it's repeated, so that the server does the work only once: an [idempotency key](../../../apis-backend/correctness-patterns/idempotency/README.md).
- **A test must record the timeout as open**, not as failed. An operation counts as failed only if the server said that it surely did nothing.

<a id="us-09"></a>
## `US-09` Compare-and-Set
<!-- Usage | What to call, and when | Why reads and writes alone can't give a thing to only one person -->
The training slope can be used by one team at a time. A list says "free", or a name. Livia and Marek, two coaches, both want it.

![Three pictures. Livia and Marek both read free on a list. Both write their names. With a single vest on a hook only Livia has it, and Marek finds the hook empty](./figures/vest.svg)
*Figure 12: The list is perfectly up to date, and two teams meet on one slope. The vest needs no list.*

The list is linearizable. Each read was right at its instant. But between Livia's look and her writing there's a gap, and Marek stands in it. What's needed is one operation that looks and changes in a single instant:

```text
compare_and_set("training", old = "free", new = "Livia")   ->  true
compare_and_set("training", old = "free", new = "Marek")   ->  false, the value is "Livia"
```

It gets one dot like every other operation, and nothing fits in between. Locks, unique user names and "sell the last seat" are all made of it. etcd offers it as a transaction with a condition, other stores as a conditional write. The same idea inside one processor is [Compare-and-Swap](../../../low-level-design/synchronization-primitives/compare-and-swap/README.md).

It isn't only convenient. However cleverly Livia and Marek look and write, one of them may fall asleep between two steps, and the other can't tell. Herlihy proved in 1991 that reads and writes alone can't pick one winner of two, if each has to finish without waiting for the other. Compare-and-swap can pick one of any number [[2]](#r2). In his words, the first have the **consensus number** 1 and the second an infinite one. That's why way B of Level 1, asking two of three, is enough for a sign and never enough for a vest. The [program](#by-36) shows both coaches winning.

<a id="us-10"></a>
## `US-10` Which Reads Need It
<!-- Usage |  | Where a stale answer does harm, and where nobody would notice -->
Most reads of the ski app don't need the promise. If a phone shows 212 people at lift 1 instead of 215, nobody gets hurt. Ask one question: **what does somebody do because of this answer, and can it be taken back?**

| Read | If it's stale | Take |
|---|---|---|
| May I ride up? (safety, access rights) | somebody is on a closed slope | linearizable |
| Who holds the lock, who is the leader? | two of them work at once | linearizable. And since the answer can grow old while you use it, each holder also gets a rising number, and the storage refuses smaller ones: a [fencing token](../../coordination-services/distributed-locks-fencing-tokens/README.md) |
| Is this user name free? | two people get it | compare-and-set. A read alone never decides it |
| Did my payment arrive? | the customer pays again | for the payer it's enough that they always see their own changes ([read your writes](../read-your-writes/README.md)). If they tell somebody else, linearizable |
| Account balance before a payout | too much money goes out | a check inside the transaction. No read before it is enough |
| People at the lift, likes, weather | a number is a little old | any copy |
| News feed, product pages | a post comes later | any copy, often from a cache |

- **Linearizable reads don't replace compare-and-set.** The answer is right at its dot. One millisecond later it can be history.
- **People carry messages.** If two users can talk to each other, by phone or in the next seat, they compare what they see. That's when "the newest value a moment later" stops being good enough.
- **A cache in front ends the promise**, however careful the database behind it is.

<a id="us-11"></a>
## `US-11` Read Settings in Real Systems
<!-- Usage |  | How to ask for it, and what you get if you don't ask -->
Whether a read is linearizable is usually decided by one word in the request, and the default differs from system to system. Look it up before you rely on it. The names in the table are databases. etcd, Consul and ZooKeeper hold small, important data such as locks, the others hold the data of whole companies. Read the row of the one you use.

| System | What you get by default | How to ask for the newest value |
|---|---|---|
| etcd 3.7 | linearizable reads [[3]](#r3)[[4]](#r4) | default. `--consistency=s` or `serializable: true` switches it **off** |
| Consul, HTTP | mode `default`: the leader answers without asking. Stale in a rare window after a change of leader [[5]](#r5) | `?consistent` |
| Consul, DNS | mode `stale`: any server, without an upper limit for the age [[5]](#r5) | ask through HTTP with `?consistent` |
| ZooKeeper 3.9 | the server you're connected to, may be behind another client's view [[6]](#r6) | `sync()` before the read, says the manual |
| MongoDB | read concern `local`: may be stale, and may even be rolled back [[7]](#r7) | read concern `linearizable`, on the primary, for a filter that identifies one document, with `maxTimeMS` [[8]](#r8) |
| DynamoDB | eventually consistent, at half the price [[9]](#r9) | `ConsistentRead: true`. Not for global secondary indexes |
| Cassandra 5.0 | depends on the consistency level | write with lightweight transactions (`IF ...`) [[10]](#r10) and read at level `SERIAL` [[36]](#r36)[[37]](#r37). `QUORUM` alone isn't linearizable, see [ABD](#rr-16) |
| Amazon S3 | a read that starts after a successful PUT returns it [[11]](#r11) | default |
| Spanner | strong reads, on any replica [[12]](#r12) | default |

- **Words in the table.** The *primary* is MongoDB's leader, and its *read concern* says how well confirmed the data must be. *Rolled back* means that a change is taken back. Cassandra's *consistency level* is the number of copies that must answer: `QUORUM` is a majority, and `SERIAL` asks about as many, and if it finds a conditional write under way, it completes that one first.
- **The word "serializable" in etcd is a trap.** There it means "may be old". In a database textbook it's the highest isolation level. [Linearizability vs Serializability](#rm-13) sorts that out.
- **A setting for reads needs the matching one for writes.** MongoDB's linearizable reads count on writes with `w: "majority"`.
- **Set a time limit.** During a partition a linearizable read has to wait or fail. MongoDB's manual advises to always set `maxTimeMS` with it, because otherwise it can block without end [[8]](#r8).

<a id="us-12"></a>
## `US-12` Waiting Time & Lost Answers
<!-- Usage |  | What the promise costs in milliseconds, near and far, and in a cut -->
Carla needed one more call before she could speak. Every method pays in this currency: messages to other servers before the answer. Inside one city that's under a millisecond. Across an ocean it's what the user feels.

| Read (**calc** by `costs.py`) | In one city | Leader and user in Virginia | Leader in Virginia, user in Frankfurt |
|---|---:|---:|---:|
| Any copy, may be stale | 0 ms | 0 ms | 0 ms |
| Leader, with a lease | 0 ms | 0 ms | 90 ms |
| Leader asks first | 0.6 ms | 90 ms | 180 ms |
| No leader, two of three agree | 0.6 ms | 90 ms | 90 ms |
| No leader, with a repair | 2.1 ms | 180.9 ms | 180.9 ms |

One row by hand: a user in Frankfurt asks the leader in Virginia (90 ms there and back). Before it answers, the leader asks the nearest other copy, which is in Frankfurt again (90 ms). 90 + 90 = 180 ms. The clock starts at the server in the user's own city. It holds one of the three copies, so asking that copy costs nothing here.

The second price is paid in a cut. Reto in the valley must say "I can't tell you", and a server that can't reach a majority must do the same. Three copies survive the loss of one. If the network splits them into two and one, the two go on, and the one refuses, for as long as the cut lasts. Nobody can do better: during a cut a system either refuses some requests or risks old answers. That's the [CAP theorem](../../fundamental-limits/cap-theorem/README.md).

So there are two honest choices for a phone behind the cut: no answer, or an old answer with its age next to it ("212 people, as of 13:55"). For the sign at a slope only the first is safe: "I can't tell you", and the lift stops. The second is good enough for the number of people at a lift.

<a id="rm-13"></a>
## `RM-13` Linearizability vs Serializability
<!-- Related Models | Neighbors with similar names | One object and real time, or many objects and any order -->
Two words that sound alike, from two different worlds. Linearizability is about **one entry** and **real time**: did the look come after the turning of the sign? Serializability is about **transactions over many entries**: does the result look as if they had run one after the other? In which order, it doesn't say.

| | Linearizable | Serializable | Strict serializable |
|---|---|---|---|
| Unit | one operation on one object | a transaction over many objects | a transaction over many objects |
| One common order | yes | yes | yes |
| The order respects real time | yes | **not required** | yes |
| Allows | half of a transfer to be seen, if debit and credit are two operations | yesterday's state for a transaction that starts today | neither |
| Example | one key in etcd, one object in S3 | the highest level of [isolation](../../../data-storage/isolation-locking/isolation-levels/README.md), which says how much transactions may see of each other | Spanner, which calls it external consistency [[12]](#r12) |

A serializable database may answer a read-only transaction from this morning's state. The order "your read, then all writes of the day" is a correct serial order. It's just not what happened. The other way round, linearizable entries don't protect a transfer: Ana's account and Bruno's account are each right at every instant, and between the two operations 100 euros are nowhere.

Jepsen, a project that tests databases by cutting their networks and checking the histories, found with etcd 3.4.3 that its key-value operations "appear to be strict serializable" [[13]](#r13). CockroachDB is serializable and allows no stale reads, but its developers describe a case, the causal reverse, in which it's not strict [[14]](#r14).

<a id="rm-14"></a>
## `RM-14` Weaker Consistency Models
<!-- Related Models |  | What each weaker promise gives up, tested on the same afternoon -->
Below linearizability there's a staircase. Each step down forgets one more thing that people on the slope would take for granted, and gets cheaper for it.

```mermaid
flowchart TB
    A["Strict serializable<br/>transactions, real time"] --> B["Linearizable<br/>one object, real time"]
    A --> S["Serializable<br/>transactions, any order"]
    B --> C["Sequential<br/>one order, everybody's own steps in it"]
    C --> D["Causal<br/>cause before effect"]
    D --> E["Eventual<br/>some day all copies agree"]
```
*Figure 13: An arrow means: whoever keeps the upper promise keeps the lower one too, here for one object. The last step holds for systems that also bring all copies together in the end, and those in use do.*

| Model | Carla reads closed, phones Yann, he reads open | Carla reads closed, then she herself reads open |
|---|---|---|
| Linearizable | forbidden | forbidden |
| [Sequential](../sequential-consistency/README.md) | **allowed** | forbidden |
| [Causal](../causal-consistency/README.md) | **allowed**, as long as the call isn't part of the system | forbidden |
| [Eventual](../../base/eventual-consistency/README.md) | allowed | allowed |

The middle column is the point of the whole page. Sequential consistency only wants one common order in which everybody's own steps stay in place. "Yann reads open, Reto closes, Carla reads closed" is such an order. The clock on the wall says something else, but the model doesn't look at the clock. Causal consistency would forbid it if Carla had sent her message **through the app**, because then the system knows that Yann's read depends on hers. A phone call it can't see. [Exercise 5](#by-37) runs both columns for the sequential model.

So linearizability is what you need when **messages travel outside the system**. They nearly always do.

You can now judge a history with a pencil and find the right setting. But why isn't it enough to ask two of three? And how does a leader prove to itself that it's still one? For that we follow the messages.

# Level 3: Under the hood
From here on the text is for people who run such systems or want to build one. It follows Reto's change message by message, then the leader who has been replaced, then the program that finds the mistake.

**Further words.** A **quorum** is a group large enough to decide, here two of three. **ABD** is the method "ask two, repair, then answer", named after Attiya, Bar-Noy and Dolev. A **term** is the number of a leader's time in office. A **no-op** is an entry without content. **p50** and **p99** are the times that half, or 99 of 100, requests stay below.

| Value for this level | Set to |
|---|---|
| Message in the measurement | 0.3 ms plus a wait in line, 0.1 ms on average, exponentially distributed |
| Lost messages | 1 in 100, sent again after 5 ms |
| Changes of the measured entry | 10 per second, so one every 100 ms |
| Leader's heartbeat, and the patience of the others | 50 ms, and 150 to 300 ms, as in [Raft](../../consensus/raft/README.md) |
| Uncertainty of a clock in the example for commit wait | 2 ms in each direction |

<a id="rr-15"></a>
## `RR-15` Quorum Read During a Write
<!-- Replicated Registers | Three copies, no leader | How two correct quorum reads return the new value and then the old one -->
Way B of Level 1, but without the repair: ask two of three, take the newer word, go on. It sounds safe. Reads and writes always share a copy, because 2 + 2 is more than 3. Yet the overlap only helps against writes that are **finished**, and Reto's isn't.

![Eleven steps. Reto's change reaches copy 1 at 0.3 ms. Carla asks copies 1 and 2 and gets closed at 1.0 ms. Yann asks copies 2 and 3 and gets open at 1.7 ms. Copies 2 and 3 follow at 1.6 and 2.0 ms](./figures/slowmo.svg)
*Figure 14: The afternoon of Level 1 with a minute shrunk to 0.1 ms. Yann asks after Carla has her answer, and still gets the older one.*

| ms | On the slope | What happens | Copy 1 | Copy 2 | Copy 3 |
|---:|---|---|---|---|---|
| 0.0 | 14:00 | Reto sends "closed, version 2" to all three | open 1 | open 1 | open 1 |
| 0.3 | 14:03 | copy 1 stores it. The other two messages are held up | **closed 2** | open 1 | open 1 |
| 0.4 | 14:04 | Carla asks | closed 2 | open 1 | open 1 |
| 0.7 | | her questions arrive at copies 1 and 2 | closed 2 | open 1 | open 1 |
| 1.0 | 14:10 | her two answers: closed 2, open 1. She takes the newer: **closed** | closed 2 | open 1 | open 1 |
| 1.1 | 14:11 | Yann knows it from her, and asks | closed 2 | open 1 | open 1 |
| 1.4 | | his questions arrive at copies 2 and 3 | closed 2 | open 1 | open 1 |
| 1.6 | 14:16 | Reto's message reaches copy 2 | closed 2 | **closed 2** | open 1 |
| 1.7 | | Yann's two answers agree: **open** | closed 2 | closed 2 | open 1 |
| 1.9 | | Reto has two confirmations: his write is done | closed 2 | closed 2 | open 1 |
| 2.0 | 14:20 | copy 3 stores it | closed 2 | closed 2 | **closed 2** |

Everybody followed the rule W + R > N, and the history is the one from the pencil check: no order fits. The formula promises only this: a read that **begins after a write has returned** sees that write or a newer one. For the time during the write it says nothing. Two reads in that time can disagree in the wrong direction. The base facts about overlap are in [Quorums](../../replication-mechanics/quorums/README.md).

A crash makes it worse. If Reto's phone dies at 0.4 ms and copies 2 and 3 never get his message, the state "one copy has it" lasts. Then the answer depends on which two copies a reader meets, for hours.

Every line of the table comes out of [step 3](#by-34) of the program.

<a id="rr-16"></a>
## `RR-16` ABD: Read, Repair, Answer
<!-- Replicated Registers |  | How a reader that writes back closes the gap, and what it still can't do -->
Carla held the proof in her hand: two copies disagreed. If she tells anybody "closed" before two copies show it, she may be the only witness. So she first makes it true. That's the read of Attiya, Bar-Noy and Dolev: ask a majority, take the newest, "announce" it to a majority, and only then return [[15]](#r15).

![Message lanes. Carla asks copies 1 and 2 at 0.4 ms and gets closed, version 2, and open, version 1. She has copies 2 and 3 store version 2. Copy 2 confirms at 1.6 ms, and only then is her read done. Yann asks copies 2 and 3 from 1.7 ms, and both tell him closed](./figures/writeback.svg)
*Figure 15: Carla hears two different answers and passes on the newer one before she speaks. Her read takes 0.6 ms longer, and Yann's comes out right. His own second round is left out: it changes nothing any more. Late messages of Reto aren't drawn either.*

**Why it always works.** When Carla's read returns, two copies have version 2 or newer. Yann starts later and asks two copies. Two and two are more than three, so one of them is a copy that has it. He takes the newest he sees, which is version 2 or newer. The versions that readers return can only go up, no matter which messages are slow.

- **The price**: a second round trip, 0.6 ms, plus a flush of 0.9 ms if a copy has to survive a crash with what it confirmed. It must: a copy that says "stored" and forgets it breaks the proof.
- **The saving**: if both answers show the same version, two copies already have it, and the second round can be left out. So the extra cost is due only when a read meets a change under way. [Exercise 3](#by-37) tests it.
- **Several writers**: the second writer must not reuse a version number. It asks a majority for the newest one first, adds 1, and puts its own name behind it, so that two writers with the same number are still in a fixed order. A write then costs two round trips as well.

**Where you find it.** Cassandra does the same with its blocking read repair, on by default: the reader waits until the repair is done, and the manual promises that of two quorum reads in a row the second doesn't get something older [[16]](#r16). That isn't yet linearizable, because Cassandra orders versions by clock time and not by asking a majority. A write from a server whose [clock is behind](../../time-order/clock-skew-ntp/README.md) can finish later and still lose to an older one.

**What it can't do.** ABD gives reads and writes. It can't give compare-and-set, for the reason in [Compare-and-Set](#us-09): between "ask two" and "store on two" somebody else fits in. For that the copies have to agree on one order of all changes, which is called consensus. Raft and Paxos do that. In return ABD needs no leader and no election, and never stands still while two of three answer.

<a id="rr-17"></a>
## `RR-17` Anomaly Rate & Latency
<!-- Replicated Registers |  | How often it goes wrong per million pairs, and what the repair costs -->
A mistake that needs two held-up messages must be rare. How rare? The program sets it up as on the slope: one reader gets an answer, tells a second one, and that one asks. Then it adds up for how many milliseconds per change such a pair goes wrong.

```text
$ python3 violations.py
no message lost, ask one copy: 0.20 per million, by hand 0.21

pairs that go wrong, per million
gap in ms    ask one copy    ask two of three
     0           270.8              2.72
     1           206.2              2.06
     2           141.7              1.41
     3            77.3              0.75
     4            14.2              0.11
     5             0.0              0.00
     6             0.0              0.00
     8             0.0              0.00
    10             0.0              0.00

with the second round: 0 of 300,000 pairs, although 30 of 100 changes were lost at first

time of a read in ms       half take less   99 of 100   999 of 1,000
one copy                           0.77         5.76         6.06
two of three                       0.77         1.10         5.62
two of three, two rounds           1.56         2.01         6.53
```

![Two falling lines on a log axis. Asking one copy: 271 wrong pairs per million if the second reader asks at once, 14 after 4 ms. Asking two of three: 2.7 and 0.1](./figures/violations.svg)
*Figure 16: Asking two of three makes it a hundred times rarer. Only the second round makes it impossible. Computed by violations.py.*

One point by hand, for one copy and no gap. Copy B misses the change when A has it: 0.01 · 0.99 = 0.0099 of all changes. B is then behind for 5 ms, less the 0.8 ms that the news takes from A to the first reader and from the second reader to B: 4.2 ms. One change every 100 ms, and in 2 of 3 pairs the readers meet different copies:

```text
0.0099 · 4.2 ms / 100 ms · 2/3 = 277 per million      (program: 270.8)
```

- **Slow messages make the mistake, not normal ones.** Without any loss it's 0.20 per million. With one message in 100 lost it's a thousand times more. So a test on a healthy network finds nothing.
- **It depends on how fast the news travels.** If the second reader asks 4 ms later, most of the wrong pairs are gone. Two services that call each other are faster than that. Two people never are, unless a copy is behind for seconds.
- **In this model nothing is ever later than one repeat**, so the lines end at 5 ms. A real network has no such end: a copy that restarts can be behind for minutes.
- **Asking more than one is also faster for the unlucky.** One copy takes 5.76 ms for 99 of 100 reads, the first two of three only 1.10 ms, because one lost message no longer stops anybody. In exchange every read costs three requests instead of one. The last row is the full repair in every read: about twice the time of one round, even if nothing is being changed.

<a id="lr-18"></a>
## `LR-18` Log Reads, ReadIndex & Leases
<!-- Leader Reads | Who's still in office? | Three proofs that a leader may answer, and the first step that is easily forgotten -->
Way A: everybody asks Reto. The leader has every confirmed change, so the only question is whether it's still the leader. There are three ways to prove it.

| Read | What it waits for | In one city | Trusts |
|---|---|---:|---|
| Log read | the read becomes an entry in the log like a write | 0.6 + 0.9 = 1.5 ms | nothing extra |
| ReadIndex | one heartbeat round to a majority, shared by all waiting reads, and until the noted entry is applied | 0.6 ms | nothing extra |
| Lease | nothing, as long as a majority's promise holds to elect nobody else | 0 ms | that clocks run at nearly the same speed |

How each one works inside, step by step, is in [Raft](../../consensus/raft/README.md#op-25), and the safe length of a lease in [Leases](../../coordination-services/leases/README.md). Three things matter for linearizability:

- **The dot lies where the proof lies.** With ReadIndex the leader notes the newest confirmed entry, asks a majority whether it still leads, **waits until it has applied everything up to that entry**, and then answers. Without the wait a write could be confirmed and reported as done while the leader's own data still shows the old value. If a majority still accepts it, it was the leader when the question went out. That's an instant between the call and the return of the read, and exactly that is asked for.
- **A new leader has to confirm an entry of its own first**, usually a no-op. Before that it doesn't know which of its entries are confirmed. Development builds of Redis-Raft forgot it, and Jepsen saw a read miss a write that had been finished 3.25 seconds earlier, without any fault in the network [[33]](#r33).
- **A follower can answer too**, if it asks the leader for that number and waits until it has applied everything up to it. It takes the work of sending the data off the leader, not the question.

What does it cost in practice? etcd's own measurement, with three servers in Google's cloud and etcd 3.2: one client waited 0.7 ms for a linearizable read and 0.3 ms for a "serializable" one. With 1,000 clients it was 141,578 against 185,758 reads per second [[31]](#r31). So under load the promise cost a quarter of the reads, not half, because many reads share one round.

<a id="lr-19"></a>
## `LR-19` Stale Leader Reads
<!-- Leader Reads |  | How long a replaced leader keeps answering, and why a timeout doesn't cure it -->
Reto in the valley, with real times. Server 1 leads term 4 and is cut off from the others, but Yann's phone can still reach it.

```mermaid
sequenceDiagram
    participant Y as Yann
    participant A as Server 1<br/>leads term 4
    participant B as Server 2
    participant C as Server 3
    participant S as Selma
    Note over A,B: 0 ms: the network is cut,<br/>server 1 is alone
    C->>B: 160 ms: vote for me, term 5
    B-->>C: yes, 2 of 3
    S->>C: 170 ms: set open to closed
    C->>B: store it
    B-->>C: stored
    C-->>S: 171.5 ms: done
    Y->>A: 180 ms: slope 7?
    A-->>Y: open (from memory)
```
*Figure 17: Two leaders at once, in different terms. That's allowed. What's not allowed is to answer without a proof.*

Nothing is broken here. Two leaders can exist at the same time as long as only one of them can confirm a **write**, and server 1 can't: it reaches nobody. A read from memory doesn't need anybody, so nothing stops it. That's why this mistake is typical for systems whose writes are perfectly safe.

How long does it last? The others wait at least 150 ms after the last heartbeat before they elect somebody. Server 1 notices nothing by itself. If it counts who still answers and gives up after its own patience of up to 300 ms, stale answers are possible from about 150 to 300 ms after the last heartbeat. Making its patience shorter than that of the others closes the gap on paper, and that's a lease. But then it has to be computed as one: with a limit for clock errors, and with voters that keep their promise not to elect anybody earlier.

And a pause breaks even that. The program looks at the clock ("the lease holds for 40 ms"), is stopped for 2 seconds by a garbage collector or by its host, wakes up and sends the answer. Nobody checks again. ReadIndex has no such gap: a pause makes its answer late, but the instant at which it was right still lies inside the bar.

<a id="lr-20"></a>
## `LR-20` Commit Wait
<!-- Leader Reads |  | How good clocks let any copy answer, and why the writer waits -->
There's a fourth way that Level 1 didn't have. What if everybody had a watch and knew how wrong it can be? Then Reto could write a time on his change, and each sign could tell on its own whether it's up to date.

![A small glass capsule is held between two fingers. Behind it stands a metal block with screws, a fitting and a thin tube](./figures/atomic-clock.jpg)
*Figure 18: A capsule with cesium, the heart of an atomic clock of the American bureau of standards. Google's data centers get their time from such clocks and from GPS receivers. Photo: National Institute of Standards and Technology, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Atomic_Clock041.jpg). Scaled down.*

Spanner's clocks don't return a time but an interval in which the true time lies. In the paper of 2012 the error was 1 to 7 ms in each direction, most of the time 4 [[18]](#r18). A change gets the latest time of that interval as its stamp. Then the server **waits until that time is surely over** before anybody may see the change.

![Server 1 reads its clock at true time 12 and learns: between 10 and 14. It stamps the change with 14 and waits 4 ms. At 16 the clock says between 14 and 18, so 14 is surely over. After that Yann reads at server 3](./figures/commitwait.svg)
*Figure 19: The writer waits twice the error of its clock, here 4 ms. After that no reader in the world can get an earlier time than 14.*

When Selma hears "done", 14 lies in the past on every clock. Yann starts after that, so his read gets a time above 14. Any copy can serve him, as long as it knows that it has everything up to that time. If it doesn't, it waits.

- **The price** is on the write: at least twice the clock error, so 8 ms at an error of 4. It usually runs in parallel to the messages to the other copies and then costs little [[12]](#r12).
- **What it trusts**: that the interval is honest. A clock outside its own interval breaks the promise without a sound. [Bounded Clock Uncertainty](../../time-order/bounded-clock-uncertainty/README.md) owns the details.

<a id="li-21"></a>
## `LI-21` Latency Lower Bound
<!-- Limits | What no design can avoid | Why reads and writes can't both be fast across an ocean -->
Is there a clever method that makes both the closing and the look instant, although the stations lie far apart? No, and the reason fits into one picture.

![A write in Virginia lasts 20 ms. A read in Frankfurt begins right after it and lasts 15 ms. News of the write needs 45 ms to Frankfurt and arrives 10 ms after the read has ended](./figures/bound.svg)
*Figure 20: The read has to return the new value, and nothing on earth could have told it.*

A write in Virginia takes w milliseconds. The instant it's done, somebody in Frankfurt starts a read that takes r. The read must return the new value, so news of the write must have come from Virginia to Frankfurt in w + r. The fastest way takes d = 90 / 2 = 45 ms. Therefore:

```text
w + r >= d          20 + 15 = 35 ms < 45 ms: such a system can't be linearizable
```

You can choose who waits. A leader in Virginia with a lease gives its neighbors reads in 0 ms, and the writers and Frankfurt pay. Nobody can have both small. With 0.3 ms inside a city nobody notices, across the ocean it decides the design.

There's a finer result by Attiya and Welch. Let the delay of a message be uncertain by u, and let clocks not be perfectly in step. Then a linearizable read takes at least u/4 and a write at least u/2 in the worst case, while sequential consistency allows one of the two to take no time at all [[17]](#r17). If the way takes 40 to 45 ms, u is 5, which makes 1.25 and 2.5 ms (**calc**). So real time itself has a price, apart from the common order.

<a id="li-22"></a>
## `LI-22` Unavailability Under Partition
<!-- Limits |  | Which side of a cut has to fall silent, and for how long -->
Server 3 is cut off, with users on its side. It has a copy and could answer. It must not, because on the other side the sign may just have been turned.

| Who asks where | Write | Linearizable read | Read from any copy |
|---|---|---|---|
| Side with 2 of 3 | works, after a new election if the leader was on the other side | works | works |
| Side with 1 of 3 | no answer | no answer | works, stale |
| One server in each of three parts | no answer anywhere | no answer anywhere | works, stale |

- **"No answer" is a decision of the program**, not an accident. The server must return an error that the client can tell from "not found". A client that reads "no answer" as "no lock there" causes the accident that all of this was meant to prevent.
- **Only the leader with a valid lease** may go on answering on the small side, until the lease runs out. How long that is, is a setting.
- **It's a property of the model, not of a product.** Linearizability can't be totally available. Sequential consistency can't either [[38]](#r38). Causal consistency can, if each client stays with its server [[39]](#r39). The proof and the ways out are in [CAP Theorem](../../fundamental-limits/cap-theorem/README.md).

<a id="li-23"></a>
## `LI-23` Locality
<!-- Limits |  | Why two linearizable entries make a linearizable pair, and what that is good for -->
Slope 7 and slope 8 each have their own three signs. If each slope looks like one sign, does the ski area as a whole? Yes. Herlihy and Wing call it **locality**: a system is linearizable if each single object is [[1]](#r1). The dots of all entries lie on the same time axis, so they can simply be put into one row.

It sounds natural until you see a model without it. With sequential consistency each entry can be fine alone and the pair impossible:

| | First | Then |
|---|---|---|
| Carla | closes slope 7 | reads slope 8: open |
| Selma | closes slope 8 | reads slope 7: open |

Slope 7 alone: Selma read before Carla closed. Allowed, since nobody looks at the clock. Slope 8 alone: Carla read before Selma closed. Together: Carla's close comes before her read, that before Selma's close, that before Selma's read, and that before Carla's close. A circle. No common order exists.

- **It lets you build with parts.** Each entry can lie on another group of servers, without a word between the groups. 
- **It lets you test in parts.** A checker takes each key's history by itself.
- **It isn't a transaction.** "Close 7 and 8 together" is two operations with two dots, and somebody can look in between. For that you need strict serializability.

<a id="pl-24"></a>
## `PL-24` History Record Format
<!-- Payloads | What goes over the wire and into the log | How a test writes down who asked when -->
A history is a text file with two lines per operation. This is the end of a real one. Jepsen recorded it with etcd in June 2014 [[19]](#r19):

```text
:nemesis :info :start "Cut off {:n5 #{:n4 :n1}, :n2 #{:n4 :n1}, ...}"
2 :invoke :cas [1 4]
4 :invoke :read 1
4 :ok :read 1
2 :ok :cas [1 4]
0 :invoke :read 1
```

| Part | Meaning |
|---|---|
| `2`, `4`, `0` | the client. Each has at most one operation open |
| `:invoke`, `:ok` | call and return. The position in the file is the time |
| `:fail` | it surely did not happen. The operation is left out |
| `:info` | unknown, for example after a timeout. The bar stays open for ever |
| `:cas [1 4]` | compare-and-set from 1 to 4 |
| `:nemesis` | the part of the test that does damage. Here it cuts n1 and n4 off from the others |

The checker of [step 2](#by-33) reads the whole file:

```text
$ python3 etcd2014.py
63 lines, 25 finished operations, the network is cut at line 58
without the last read: an order fits
with it:               NO ORDER FITS (80 states)
  line 54 to 55: client 3 read 1
  line 56 to 57: client 1 read 1
  line 60 to 61: client 4 read 1
  line 59 to 62: client 2 cas ('1', '4')
  line 63 to 64: client 0 read 1
```

Client 2 changed 1 to 4 and was told that it worked. After that client 0 read 1. The post shows only the call of that last read, with the value it was going to return. The program gives it an end one line later. The record without it is fine, so this one answer breaks the promise.

<a id="pl-25"></a>
## `PL-25` etcd Range Request
<!-- Payloads |  | The two bytes that turn a safe read into one that may be old -->
What does "may be stale" look like on the wire? etcd's clients speak gRPC, and a read is a `RangeRequest`. Field 1 is the key, field 7 is `serializable` [[30]](#r30). `wire.py` builds both forms:

```text
$ python3 wire.py
the newest value:   00 00 00 00 09 0a 07 73 6c 6f 70 65 3a 37
any copy will do:   00 00 00 00 0b 0a 07 73 6c 6f 70 65 3a 37 38 01
as text:            .......slope:78.
```

![Sixteen bytes in one row: a zero for not compressed, the length 11 in four bytes, 0a for field 1, 07 for its length, slope:7, 38 for field 7, 01 for on](./figures/request.svg)
*Figure 21: The last two bytes, 38 and 01, give up the promise. If they're missing, etcd asks a majority.*

- `00` means not compressed, `00 00 00 0b` is the length: 11 bytes follow.
- `0a` = 1 · 8 + 2: field 1, a value with a length. `07` is that length, then the key.
- `38` = 7 · 8 + 0: field 7, a small number. `01`: yes.

A field that isn't sent has its default. In etcd that's "linearizable", so whoever forgets the setting is safe. In DynamoDB it's the other way round.

Every answer has a header. etcd isn't installed on this computer, so here are the header fields of an answer printed in its manual [[4]](#r4):

```json
{"cluster_id":17186838941855831277,"member_id":4845372305070271874,"revision":3,"raft_term":2}
```

`member_id` is the server that answered, `revision` the state of the whole store that it had, and `raft_term` the term it was in [[34]](#r34). Write all three into your log. They decide whether the next topic takes an hour or a week.

<a id="ch-26"></a>
## `CH-26` Wing-Gong Search
<!-- Checking | From the pencil to a program | How a program tries all orders without trying nonsense -->
The pencil check as a program is a search in a tree. At each node stands the value of the register and what's left. Below it hangs one branch for each operation that may be next. Wing and Gong described it in 1993 [[25]](#r25).

![A tree. At the top: sign open, left R, C and Y. Reto first leads on to Carla, who fits, and then to Yann, who doesn't. The branches with Carla or Yann first end at once](./figures/search.svg)
*Figure 22: The search for the afternoon of Level 1. It ends in red after three nodes, and no other branch is open.*

Two rules keep the tree small:

1. **Only operations that began before the first end** of all that are left may come next. That's step 2 of the pencil check, and it makes sure that the real time is respected.
2. **Never look at the same situation twice.** If Reto and Selma both write, "Reto, Selma" and "Selma, Reto" differ. But two reads of the same value lead to the same place in either order. A situation is the set of operations that are left, together with the value. Wing and Gong's first version didn't remember that. Lowe added the memory later [[26]](#r26).

This is that memory in Porcupine, a checker in Go that is used for real databases [[29]](#r29), shortened by the checks for cancellation:

```go
ok, newState := model.StepContext(ctx, state, entry.value, matching.value)
if ok {
    linearized.set(uint(entry.id))                       // one bit per operation
    key := cacheKey(model, linearized, newState)
    bucket := cache[key]
    if !cacheContains(model, bucket, linearized, newState) {
        cache[key] = append(bucket, cacheEntry{linearized.clone(), newState})
        calls = append(calls, callsEntry{entry, state})  // to come back later
        state = newState
        lift(entry)                                      // take it out of the list
        entry = headEntry.next
    } else {
        linearized.clear(uint(entry.id))                 // been here: next candidate
        entry = entry.next
    }
}
```

`linearized` is the set, one bit for each operation, and `newState` the value of the register. [Step 2](#by-33) of the program on this page does the same in Python.

<a id="ch-27"></a>
## `CH-27` Checking Cost
<!-- Checking |  | Why ten clients are easy, twenty are hard, and timeouts are poison -->
How long does the search take? The worst case is a history that's wrong, because then every branch has to be tried. Here k clients write different values at the same time, and afterwards somebody reads the very first value.

```text
$ python3 checker_cost.py
clients   every order one by one           with a memory of what was seen
           states          ms              states          ms
    2              5        0.01             5        0.01
    3             16        0.02            13        0.02
    4             65        0.09            33        0.06
    5            326        0.45            81        0.18
    6          1,957        2.74           193        0.49
    7         13,700       19.55           449        1.35
    8        109,601      156.08         1,025        3.81
   10        9,864,101 (not run)         5,121       24.46
   12    1,302,061,345 (not run)        24,577      151.00
   14   236,975,164,805 (not run)       114,689      892.43

longer histories, always 4 clients at the same time
   125 operations:    501 states      5.37 ms
   250 operations:  1,001 states     19.88 ms
   500 operations:  2,001 states     81.31 ms
 1,000 operations:  4,001 states    312.84 ms
```

![Two rising lines on a log axis from 2 to 12 clients. Trying every order reaches 1.3 billion states, with a memory it's 24,577](./figures/checker.svg)
*Figure 23: States to look at. Without a memory they grow like a factorial, with one like a power of two. The points beyond 8 on the upper line are computed, not run. From checker_cost.py.*

By hand for k = 3. Without a memory: 1 start, 3 first choices, 3 · 2 second, 3 · 2 · 1 third: 1 + 3 + 6 + 6 = 16. With one, a situation is a set of finished writes and which of them was last: 3 sets of one with 1 choice, 3 sets of two with 2, one set of three with 3: 3 + 6 + 3 = 12, plus the start = 13. In general k · 2^(k-1) + 1.

- **Overlap costs, length hardly does.** The last table has always 4 clients. Eight times as many operations are eight times as many states. The time grows faster here only because this small program copies the list of what's left at every step. Porcupine uses bits and a linked list instead.
- **In general the problem is NP-complete** [[27]](#r27): nobody knows a method that is fast for every history. For a register whose written values are all different there are fast special methods, because each read then shows which write it saw [[35]](#r35).
- **Timeouts are poison.** An operation without an answer overlaps with everything that follows. Each open write doubles the number of sets, and [Exercise 2](#by-37) counts 53,249 states for a history with two finished operations and 12 open ones. So tests are cut into short pieces. A **read** without an answer can simply be left out, since it changed nothing.
- **Split by key.** Thanks to [locality](#li-23), a history over 100 keys is 100 small ones. Horn and Kroening extended the idea, and Porcupine is built on it. Its README claims 1,000 to 10,000 times the speed of Jepsen's older checker Knossos on Jepsen's test data [[28]](#r28).

And what a green result means: **this** history has an order. It says nothing about the next one, nor about the network fault that nobody tried.

<a id="op-28"></a>
## `OP-28` Finding a Stale Read
<!-- Operations |  | A complaint that can't be reproduced, and the number that solves it -->
"Has my payment arrived?" A customer looks at the app and sees it, reloads, and it's gone. Support looks an hour later: the payment is there, all servers are healthy, no error in any log. The ticket is closed. A week later the next one comes.

Nothing in such a log is wrong by itself. Each answer was correct for the copy that gave it. What's missing is the **version** next to each answer:

```text
from 14:11:02.310 to 02.318  GET /payments/7001  member=1  revision=88213  "paid"
from 14:11:04.120 to 04.127  GET /payments/7001  member=3  revision=88190  "not found"
```

(Both lines are made up for this page.) The second request began after the first had returned, and its revision is smaller. That's the proof, and one query over the log finds all such pairs. Without the two numbers you only see two pages that differ.

1. **Log the server, the revision, and both times**, start and end, of every answer that a decision rests on.
2. **Search for steps backward**: the same entry, a request that started after another one had **returned**, and a smaller revision. If the two overlap, either order is allowed. With two clocks involved, add their error.
3. **Look at the lag of each copy.** A stale read is nearly always a copy that is behind, or a leader that was replaced.
4. **Repair the few reads that matter**, not all of them.

There's a cure between "any copy" and "linearizable": **pass the version on.** Carla says to Yann: "They've closed it, that's version 2." Yann's request carries "at least version 2", and a copy that isn't there yet waits or refuses. The answer never goes back behind what the asker already knows, and mostly it costs nothing. Google's permission system Zanzibar works like that: each content version keeps a token, the **zookie**, and a later check must be at least as fresh [[32]](#r32).

Its condition is that the token travels with **every** message. Between two services that's a header field. Over the phone it's impossible: nobody says "version 88213" to a friend. For such messages only a linearizable read helps. [Exercise 4](#by-37) shows both.

<a id="rc-29"></a>
## `RC-29` etcd and Consul Stale Reads, 2014
<!-- Real Cases | Who broke the promise | Two stores answered "consistent" reads from a leader that nobody had asked -->
**What was seen.** etcd offered reads with `consistent=true`, which made sure that the current leader answered. On 9 June 2014 Kyle Kingsbury published a test of it with his tool Jepsen. The very first run reported a violation. He was so surprised that he spent another week checking his tools and wrote his own client [[19]](#r19). In etcd's issue tracker he noted that he could trigger it in roughly 20 seconds, with five operations per second [[20]](#r20). The version was etcd 0.4.1 [[13]](#r13).

![Three rows. Client 2 changes 1 to 4 between lines 59 and 62. Client 4 reads 1 meanwhile. Client 0 reads 1 after both are done, in red](./figures/etcd.svg)
*Figure 24: The last lines of the published record. The read of client 4 is fine, because it overlaps with the change. The one of client 0 isn't.*

**What happened inside.** The network was cut into two and three servers. The report explains the record like this: a newly elected leader accepted the change from 1 to 4, and the old leader on the other side of the cut knew nothing of it. In the words of the report, such reads "simply return the local state if the current node considers itself a leader".

**The cause.** Raft allows two leaders in different terms. Only a majority can confirm a write, so writes were safe. The reads didn't go through that rule.

**The same in Consul.** Its team had run the etcd test against its own system and announced that no consistency issues had been introduced. According to the report the test had in fact found the same mistake, and the team had answered it by shortening a timeout, `LeaderLeaseTimeout`, from 1 second to 300 milliseconds. Kingsbury's objection is the one from [Stale Leader Reads](#lr-19): a pause can be longer than any timeout.

**What was changed.** After writing with both teams, Kingsbury reported an "emerging consensus" to offer three kinds of reads: any server, the leader without asking, the leader after a round to the others. For Consul he believed that it was already done. etcd first got an optional `quorum` flag, and with version 3 of its interface linearizable reads became the default [[13]](#r13). Consul kept the middle kind as the default for HTTP, and its manual names the window openly [[5]](#r5).

On the slope: Reto stood in the valley, somebody asked him "are you the boss?", he said yes, and they took that for the state of the slope.

<a id="rc-30"></a>
## `RC-30` MongoDB Stale Reads, 2015
<!-- Real Cases |  | The strongest settings of a database, and a value from before the write -->
**What was seen.** MongoDB's manual said that reading from the primary, its word for leader, reflects the latest version of a document. In April 2015 the same author tested version 2.6.7 with five servers and the strongest settings there were: writes confirmed by a majority, reads from the primary. Shortly after a cut that separated servers n1 and n3 from the other three, reads returned values that had already been replaced [[21]](#r21).

![Two groups. On the left, cut off, the old primary with value 0 and one copy. On the right, with three of five servers, the new primary with value 1 and two copies](./figures/mongo.svg)
*Figure 25: The new primary has a majority. The old one takes a few seconds to notice that it no longer has one. The picture follows the explanation in the report.*

**What happened inside.** Two mistakes with one root:

- **Stale read.** The majority side had written 1. The old primary still answered 0.
- **Dirty read.** The old primary also accepted a write, changed its own value **before** any other server had confirmed it, and showed it to readers. Once the cut was healed, that value was rolled back. Somebody had read a value that officially never existed.

**The cause** is the one of etcd: a server that believes to be the primary answers from memory. The ticket, SERVER-17975, says that MongoDB "might make the same mistake" [[22]](#r22).

**What was changed.** Showing only confirmed data removes the dirty read. It doesn't remove the stale one, because 0 had been confirmed once. MongoDB brought the read concern `majority` in version 3.2 for the first, and `linearizable` in 3.4 for the second [[23]](#r23). That one confirms with other members that the server is still able to confirm majority writes. The default is still `local` today, so the promise has to be asked for [[7]](#r7).

In 2015 writes confirmed by a majority had appeared to be safe. The follow-up test of 2017 found that the older replication protocol, v0, could lose even those, and that the newer one, v1, had bugs. Versions 3.2.12 and 3.4.0 repaired v1 and passed the extended tests, and the report advises 3.4.1, which has further repairs. v0 stayed as it was [[23]](#r23). A test shows mistakes, never their absence.

On the slope: Reto didn't only say "open, as far as I know". He also turned the sign in the valley himself and turned it back when Selma called.

<a id="rc-31"></a>
## `RC-31` Facebook Consistency Study, 2015
<!-- Real Cases |  | How often real readers noticed that there is more than one copy -->
**The question.** Facebook's social graph lies in TAO, a database with two layers of caches in several regions. Within one cluster of caches it promises read-after-write and one order for each object, across the whole system only that all copies agree in the end. In 2015 researchers at Facebook and the University of Southern California asked what users would gain from linearizability [[24]](#r24).

**How they measured.** They picked one object in a million, logged all requests to it for 12 days in August, more than 2.7 billion, and ran checkers over the log. The clocks of the web servers differed by up to 35 ms in 99.9 % of cases. So they started each operation 35 ms earlier and ended it 35 ms later. That hides some violations, and those that remain are real. The result is a lower bound.

![Bars. Of a million reads of vertices 3.87 weren't linearizable. 3.63 returned an old value after a finished write, 1.66 of them within one region, 0.55 within one cluster. 0.24 disagreed about the order](./figures/facebook.svg)
*Figure 26: Four in a million, and nearly all of them are plain stale reads. The farther reader and writer are apart, the more there are. Computed from table 3 of the paper.*

```text
vertices   3,628 of 937 million reads   = 3.87 per million   (the paper prints 0.00039 %)
edges     12,731 of 1,818 million reads = 7.00 per million   (0.00070 %)
```

**What was inside.** The copies in other places follow with a delay. The number of stale reads rises from 519 within a cluster to 1,558 within a region and 3,399 worldwide. Those 519 break even the promise for one cluster, and the paper thinks that failed cache machines are the likely reason. Of the vertices 75.8 % were never written during the 12 days, and those can't show any violation at all.

**What follows from it.** The paper itself uses the numbers to judge what stronger consistency would bring, and mentions a small part that already is linearizable, for example for passwords. That's the decision of [Which Reads Need It](#us-10), with a measurement behind it.

**What it doesn't say.** It counts reads, not harm. It holds for this system and its share of writes. The rate is low mainly because there are few writes: with vertices one request in 939 / 2.1 = 447 is a write. And rare per read isn't rare per day. At the 10,000 reads a second of the ski app a rate of 4 in a million would be 10,000 · 86,400 · 4 / 1,000,000 = 3,456 reads a day (**calc**). The ski app's own rate can be quite different.

On the slope: somebody stood at every millionth lift for twelve days and wrote down each look. About four looks in a million didn't fit one single sign, and nearly all of these saw the old word after the new one was out.

# Build your own
You'll build the pencil check as a program, then three signs that fail it, then two repairs. Everything runs with Python 3.9 or later and nothing else, in a folder of its own. Times are simulated, so each run prints the same.

<a id="by-32"></a>
## `BY-32` Smallest Checker
<!-- Build Your Own | From one story to a store that keeps its word | Can one single sign explain an afternoon? -->
Put all operations into every possible order. An order is good if it respects the real time and every read sees the last write. Save this as `step1.py`.

```python
# Step 1: can this afternoon have happened with one single sign? Try every order.
from itertools import permutations

#        who      from  to   what     value        minutes after 14:00
STORY = [("Reto",   0, 20, "write", "closed"),
         ("Carla",  4,  5, "read",  "closed"),
         ("Yann",  11, 12, "read",  "open")]
EARLY = [("Reto",   0, 20, "write", "closed"),
         ("Yann",   1,  2, "read",  "open"),
         ("Carla",  4,  5, "read",  "closed")]


def one_sign(order, sign="open"):
    """Does every look see what the last change before it wrote?"""
    for who, start, end, what, value in order:
        if what == "write":
            sign = value
        elif value != sign:
            return False
    return True


def real_time(order):
    """Whoever was finished before somebody else began stands before them."""
    return all(later[2] >= earlier[1]
               for i, earlier in enumerate(order) for later in order[i + 1:])


def check(history):
    for order in permutations(history):
        if real_time(order) and one_sign(order):
            return " -> ".join(op[0] for op in order)
    return "NO ORDER FITS"


if __name__ == "__main__":
    print("Yann looks after Carla's call: ", check(STORY))
    print("Yann looks before Reto is done:", check(EARLY))
```

```text
$ python3 step1.py
Yann looks after Carla's call:  NO ORDER FITS
Yann looks before Reto is done: Yann -> Reto -> Carla
```

What's new: the whole definition is in two functions, `one_sign` and `real_time`. With three operations there are 6 orders to try. With 20 there would be 2,432,902,008,176,640,000, so it needs a better way to search.

<a id="by-33"></a>
## `BY-33` Search with a Memory
<!-- Build Your Own |  | Longer histories, open operations, and the smallest contradiction -->
`step2.py` goes from left to right, as with the pencil, and remembers where it has been. It also knows compare-and-set, and operations that never got an answer.

```python
# Step 2: the same question for longer histories, without trying the same thing twice.
from collections import namedtuple

Op = namedtuple("Op", "who start end what value")    # value of a cas: (old, new)
NEVER = float("inf")                                 # end of an operation that got no answer


def step(sign, op):
    """What one single sign shows after op, or None if op can't happen now."""
    if op.what == "write":
        return op.value
    if op.what == "read":
        return sign if op.value == sign else None
    old, new = op.value                              # cas: compare and set
    return new if sign == old else None


def check(history, sign="open", memory=True):
    """Returns (an order or None, the longest order that worked, states looked at)."""
    ops = sorted(history, key=lambda op: op.start)
    seen, looked, longest = set(), 0, []
    stack = [(sign, frozenset(range(len(ops))), [])]
    while stack:
        sign, left, order = stack.pop()
        if memory:
            if (sign, left) in seen:
                continue
            seen.add((sign, left))
        looked += 1
        if len(order) > len(longest):
            longest = order
        if all(ops[i].end == NEVER for i in left):   # only unanswered ones are left
            return order, order, looked
        first_end = min(ops[i].end for i in left)
        for i in sorted(left, reverse=True):
            if ops[i].start <= first_end:            # nobody in `left` was finished before it
                after = step(sign, ops[i])
                if after is not None:
                    stack.append((after, left - {i}, order + [ops[i]]))
    return None, longest, looked


def smallest(history, sign="open"):
    """Leave out what isn't needed for the contradiction."""
    history = list(history)
    for op in list(history):
        rest = [o for o in history if o != op]
        written = {sign} | {o.value for o in rest if o.what == "write"} \
                        | {o.value[1] for o in rest if o.what == "cas"}
        read = {o.value for o in rest if o.what == "read"} \
             | {o.value[0] for o in rest if o.what == "cas"}
        if read <= written and check(rest, sign)[0] is None:
            history = rest
    return history


def show(history):
    for op in sorted(history, key=lambda op: op.start):
        end = "  ..." if op.end == NEVER else f"{op.end:5.1f}"
        value = "%s -> %s" % op.value if op.what == "cas" else op.value
        print(f"  {op.who:6}{op.start:5.1f} to {end}  {op.what:6}{value}")


SIX = [Op("Reto", 0, 6, "write", "closed"), Op("Carla", 1, 3, "read", "open"),
       Op("Yann", 2, 8, "read", "closed"),  Op("Selma", 7, 12, "write", "open"),
       Op("Carla", 9, 11, "read", "open"),  Op("Yann", 10, 14, "read", "closed")]
LOST = [Op("Reto", 0, NEVER, "write", "closed"), Op("Carla", 5, 6, "read", "open"),
        Op("Yann", 30, 31, "read", "closed")]

if __name__ == "__main__":
    for name, history in (("Six operations", SIX), ("Reto never got an answer", LOST),
                          ("The same, and Carla looks again", LOST + [Op("Carla", 40, 41, "read", "open")])):
        order, longest, looked = check(history)
        print(f"{name}: {looked} states")
        show(history)
        print("  one order that fits:" if order else "  NO ORDER FITS. This far it went:",
              " -> ".join(f"{op.who} {op.what}s {op.value}" for op in order or longest))
```

```text
$ python3 step2.py
Six operations: 11 states
  Reto    0.0 to   6.0  write closed
  Carla   1.0 to   3.0  read  open
  Yann    2.0 to   8.0  read  closed
  Selma   7.0 to  12.0  write open
  Carla   9.0 to  11.0  read  open
  Yann   10.0 to  14.0  read  closed
  one order that fits: Carla reads open -> Reto writes closed -> Yann reads closed -> Yann reads closed -> Selma writes open -> Carla reads open
Reto never got an answer: 5 states
  Reto    0.0 to   ...  write closed
  Carla   5.0 to   6.0  read  open
  Yann   30.0 to  31.0  read  closed
  one order that fits: Carla reads open -> Reto writes closed -> Yann reads closed
The same, and Carla looks again: 5 states
  Reto    0.0 to   ...  write closed
  Carla   5.0 to   6.0  read  open
  Yann   30.0 to  31.0  read  closed
  Carla  40.0 to  41.0  read  open
  NO ORDER FITS. This far it went: Carla reads open -> Reto writes closed -> Yann reads closed
```

What's new: 11 states for six operations, where all orders would be 720. The lost write of Reto is placed only because Yann's read needs it. `smallest` takes operations out of a bad history as long as it stays bad. It never removes a write whose value somebody still reads, because then the contradiction would be one that it made itself.

<a id="by-34"></a>
## `BY-34` Three Copies That Fail
<!-- Build Your Own |  | A store without a leader, caught by the checker -->
Now the signs. A client is a Python generator, a function that can stop in the middle and go on later. At each `yield` it hands over a message for all three copies and sleeps. When two answers are there, `client.send(answers)` wakes it up, and `(yield message)` has them as its value. `yield from` lets it run through another generator on the way. The `queue` holds everything that is still going to happen, sorted by time. `step3.py` first plays the story of Level 1 with fixed delays, then 2,000 afternoons in which one message in ten is held up for 5 ms.

```python
# Step 3: three copies, and nobody in charge. Change two of three, ask two of three.
import heapq
import random
import sys
from step2 import Op, check, show, smallest


class Signs:
    """Three copies and a network. A client is a generator that yields a message for all three."""
    def __init__(self, delay):
        self.copies = [(1, "", "open") for _ in range(3)]    # version, who wrote it, value
        self.delay, self.now, self.queue, self.n = delay, 0.0, [], 0
        self.history, self.log = [], []

    def at(self, time, todo):
        self.n += 1
        heapq.heappush(self.queue, (time, self.n, todo))

    def note(self, text):
        self.log.append(f"{self.now:5.1f} ms  {text}")

    def start(self, time, who, client, then=None):
        self.at(time, lambda: self.go(who, client, None, then))

    def go(self, who, client, answers, then):
        try:
            message = client.send(answers)
        except StopIteration:
            return then and then(self.now)
        got = []

        def arrive(i):
            if message[0] == "store" and message[1] > self.copies[i]:   # only something newer
                self.copies[i] = message[1]
                self.note(f"copy {i + 1} now shows {message[1][2]}, version {message[1][0]} (from {who})")
            answer = self.copies[i]
            self.at(self.now + self.delay(who, i, True), lambda: receive(answer))

        def receive(answer):
            got.append(answer)
            if len(got) == 2:                                # two of three are enough
                self.go(who, client, got, then)

        for i in range(3):
            self.at(self.now + self.delay(who, i, False), lambda i=i: arrive(i))

    def write(self, who, value):
        start = self.now
        self.note(f"{who} wants {value}")
        newest = max((yield ("ask",)))                       # which version is the newest?
        yield ("store", (newest[0] + 1, who, value))
        self.done(who, start, "write", value)

    def read(self, who):
        start = self.now
        newest = max((yield ("ask",)))
        yield from self.before_answer(who, newest)
        self.done(who, start, "read", newest[2])

    def before_answer(self, who, newest):                    # step 4 puts something here
        yield from ()

    def done(self, who, start, what, value):
        self.history.append(Op(who, round(start, 1), round(self.now, 1), what, value))
        self.note(f"{who}'s {what} is done: {value}")

    def run(self):
        while self.queue:
            self.now, _, todo = heapq.heappop(self.queue)
            todo()
        return self.history


#              copy: 1    2    3      milliseconds, one way
DISTANCE = {"Reto":  [0.3, 0.3, 0.3],
            "Carla": [0.3, 0.3, 0.5],
            "Yann":  [0.5, 0.3, 0.3]}
SLOW = {("Reto", 1): 1.6, ("Reto", 2): 2.0}                  # two of his messages are held up


def story(kind):
    """Reto alone changes the sign, so he knows the next version and needn't ask for it."""
    signs = kind(lambda who, i, back: DISTANCE[who][i] if back else SLOW.get((who, i), DISTANCE[who][i]))

    def close():
        signs.note("Reto wants closed")
        yield ("store", (2, "Reto", "closed"))
        signs.done("Reto", 0.0, "write", "closed")

    call = lambda now: signs.start(now + 0.1, "Yann", signs.read("Yann"))   # her call takes 0.1 ms
    signs.start(0.0, "Reto", close())
    signs.start(0.4, "Carla", signs.read("Carla"), then=call)
    signs.run()
    return signs


def afternoon(kind, seed):
    """Reto and Selma change the sign, Carla and Yann look four times each. Delays by lot."""
    lot = random.Random(seed)
    signs = kind(lambda who, i, back: 0.3 + lot.expovariate(1 / 0.1) + (5 if lot.random() < 0.1 else 0))

    def day(who, values):                                    # one thing after the other
        def next_one(now):
            if values:
                value = values.pop(0)
                client = signs.write(who, value) if value else signs.read(who)
                signs.start(now + lot.uniform(0, 3), who, client, next_one)
        next_one(0.0)
    day("Reto", ["closed", "icy"])
    day("Selma", ["groomed", "windy"])
    day("Carla", [None] * 4)
    day("Yann", [None] * 4)
    return signs.run()


def many(kind, runs=2000):
    bad = [seed for seed in range(runs) if check(afternoon(kind, seed))[0] is None]
    print(f"{runs:,} afternoons: {len(bad)} that one single sign can't explain")
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["many"]:
        bad = many(Signs)
        seed = min(bad, key=lambda seed: len(smallest(afternoon(Signs, seed))))
        print(f"The shortest contradiction is in afternoon {seed}:")
        show(smallest(afternoon(Signs, seed)))
    else:
        signs = story(Signs)
        print("\n".join(signs.log))
        print("One order that fits." if check(signs.history)[0] else "NO ORDER FITS.")
```

```text
$ python3 step3.py
  0.0 ms  Reto wants closed
  0.3 ms  copy 1 now shows closed, version 2 (from Reto)
  1.0 ms  Carla's read is done: closed
  1.6 ms  copy 2 now shows closed, version 2 (from Reto)
  1.7 ms  Yann's read is done: open
  1.9 ms  Reto's write is done: closed
  2.0 ms  copy 3 now shows closed, version 2 (from Reto)
NO ORDER FITS.
```

```text
$ python3 step3.py many
2,000 afternoons: 39 that one single sign can't explain
The shortest contradiction is in afternoon 187:
  Reto    1.1 to   2.6  write closed
  Selma   1.4 to   8.1  write groomed
  Yann    5.6 to   6.4  read  groomed
  Yann    6.7 to   7.7  read  closed
```

What's new: these are the times of the slow motion in [Quorum Read During a Write](#rr-15). And in the 2,000 random afternoons with 12 operations each the checker finds the same thing by itself: a write under way, a read that sees it, and a later read that doesn't. In the shortest case it's Yann both times. Nobody told the checker what to look for.

<a id="by-35"></a>
## `BY-35` The Repair
<!-- Build Your Own |  | Four lines that make the contradiction impossible -->
`step4.py` puts the second round where step 3 had left a gap.

```python
# Step 4: the repair. Before a reader answers, two copies have to show what it says.
import sys
from step2 import check
from step3 import Signs, many, story


class Careful(Signs):
    def before_answer(self, who, newest):
        yield ("store", newest)


if __name__ == "__main__":
    if sys.argv[1:] == ["many"]:
        assert many(Careful) == []
    else:
        signs = story(Careful)
        print("\n".join(signs.log))
        print("One order that fits." if check(signs.history)[0] else "NO ORDER FITS.")
```

```text
$ python3 step4.py
  0.0 ms  Reto wants closed
  0.3 ms  copy 1 now shows closed, version 2 (from Reto)
  1.3 ms  copy 2 now shows closed, version 2 (from Carla)
  1.5 ms  copy 3 now shows closed, version 2 (from Carla)
  1.6 ms  Carla's read is done: closed
  1.9 ms  Reto's write is done: closed
  2.9 ms  Yann's read is done: closed
One order that fits.
```

```text
$ python3 step4.py many
2,000 afternoons: 0 that one single sign can't explain
```

What's new: copy 2 gets the news at 1.3 ms from Carla, not at 1.6 from Reto. Yann's answer comes at 2.9 ms instead of 1.7, and it's the right one. The delays of the 2,000 afternoons come from the same kind of lot, and not one is left. The proof is in [ABD](#rr-16), the program only failed to refute it.

<a id="by-36"></a>
## `BY-36` Break It: a Leader Without a Question
<!-- Build Your Own |  | Compare-and-set, and the leader in the valley -->
Reads and writes can't hand out a vest. For that somebody has to be in charge. `step5.py` has a leader with a term, and you break it by letting it answer from memory. A real one keeps a list of all changes, the log, and its servers vote for a new leader when the old one falls silent ([Raft](../../consensus/raft/README.md)). Here one value and a simple vote are enough.

```python
# Step 5: a leader. It can compare and set, and it can be yesterday's leader without knowing it.
from step2 import Op, check
from step4 import Careful


class Server:
    def __init__(self):
        self.term, self.version, self.value, self.leads = 4, 1, "open", False


class Cluster:
    """Three servers, numbers 0 to 2. No clock: whoever can be reached answers at once."""
    def __init__(self, leader=0):
        self.servers, self.alone = [Server() for _ in range(3)], None     # alone: is cut off
        self.servers[leader].leads = True

    def reach(self, a):
        return [s for b, s in enumerate(self.servers) if b == a or self.alone not in (a, b)]

    def elect(self, n):
        me, group = self.servers[n], self.reach(n)
        term = max(s.term for s in group) + 1
        votes = [s for s in group if s.version <= me.version]    # nobody votes for older data
        if len(votes) >= 2:
            for s in group:
                s.term, s.leads = term, s is me

    def confirm(self, n):
        """Do two of three still accept server n as their leader?"""
        me, group = self.servers[n], self.reach(n)
        if any(s.term > me.term for s in group):
            me.leads = False                                     # it learns that its time is over
        return me.leads and len(group) >= 2

    def cas(self, n, old, new):
        me = self.servers[n]
        if not self.confirm(n):
            return None                                          # no answer
        if me.value != old:
            return False
        for s in self.reach(n):
            s.term, s.version, s.value = me.term, me.version + 1, new
        return True

    def read(self, n, ask_first):
        if ask_first and not self.confirm(n):
            return None
        return self.servers[n].value


def valley(ask_first):
    c = Cluster(leader=0)
    c.alone = 0                                                  # 0 ms: server 1 is cut off
    c.elect(2)                                                   # 160 ms: server 3 leads term 5
    history = []
    if c.cas(2, "open", "closed"):
        history.append(Op("Selma", 170, 171.5, "cas", ("open", "closed")))
    answer = c.read(0, ask_first)                                # Yann asks server 1
    if answer:
        history.append(Op("Yann", 180, 180.6, "read", answer))
    print(f"  Yann hears: {answer or 'no answer'}.", "One order fits." if check(history)[0] else "NO ORDER FITS.")
    c.alone = None                                               # the cut is over
    assert c.read(0, ask_first=True) is None and c.read(2, ask_first=True) == "closed"


def vest_on_copies():
    """Look, and if the vest is free, write your name. Built from the reads and writes of step 4."""
    signs = Careful(lambda who, i, back: 0.3)
    signs.copies = [(1, "", "free")] * 3

    def take(who):
        newest = max((yield ("ask",)))
        yield ("store", newest)
        if newest[2] == "free":
            yield ("store", (newest[0] + 1, who, who))
            signs.done(who, 0.0, "cas", ("free", who))
    signs.start(0.0, "Livia", take("Livia"))
    signs.start(0.1, "Marek", take("Marek"))
    return signs.run()


if __name__ == "__main__":
    print("The leader answers from memory:")
    valley(ask_first=False)
    print("The leader asks first whether it still leads:")
    valley(ask_first=True)
    print("One vest, taken with a look and then a write:")
    history = vest_on_copies()
    print("  it belongs to", " and ".join(op.who for op in history) + ".",
          "One order fits." if check(history, "free")[0] else "NO ORDER FITS.")
    c = Cluster()
    c.cas(0, "open", "free")
    print("One vest, taken with compare-and-set:")
    print("  Livia:", c.cas(0, "free", "Livia"), " Marek:", c.cas(0, "free", "Marek"))
```

```text
$ python3 step5.py
The leader answers from memory:
  Yann hears: open. NO ORDER FITS.
The leader asks first whether it still leads:
  Yann hears: no answer. One order fits.
One vest, taken with a look and then a write:
  it belongs to Livia and Marek. NO ORDER FITS.
One vest, taken with compare-and-set:
  Livia: True  Marek: False
```

What's new: `confirm` is the whole difference between the first two runs. It asks who still accepts this leader. The third run shows the limit of step 4: both coaches read "free" from two copies, both write, and the checker finds that no order allows two winners. With compare-and-set Marek gets a clear "no".

<a id="by-37"></a>
## `BY-37` Exercises
<!-- Build Your Own |  | Five tasks, from the pencil to a weaker promise -->
**1. With a pencil.** The register starts as open. Which of these four histories can one single sign explain?

| | Reto | Selma | Carla | Yann |
|---|---|---|---|---|
| A | writes closed, 0 to 10 | | reads closed, 2 to 4 | reads open, 3 to 5 |
| B | writes closed, 0 to 10 | | reads closed, 2 to 4 | reads open, 11 to 12 |
| C | writes closed, 0 to 5 | writes open, 1 to 6 | reads closed, 7 to 8 | reads closed, 9 to 10 |
| D | writes closed, 0 to 5 | writes open, 1 to 6 | reads closed, 7 to 8 | reads open, 9 to 10 |

<details><summary>Answer</summary>

A and C. In A the two looks overlap, so Yann may come first. In C the two writes overlap, so Selma's may count first, although she finished last. In D Carla's closed and Yann's open come after both writes: whichever counted last, one of them is wrong.

```python
# Exercise 1: four histories for a pencil. Which ones can one single sign explain?
from step2 import Op, check, show

W, R = "write", "read"
A = [Op("Reto", 0, 10, W, "closed"), Op("Carla", 2, 4, R, "closed"), Op("Yann", 3, 5, R, "open")]
B = [Op("Reto", 0, 10, W, "closed"), Op("Carla", 2, 4, R, "closed"), Op("Yann", 11, 12, R, "open")]
C = [Op("Reto", 0, 5, W, "closed"), Op("Selma", 1, 6, W, "open"),
     Op("Carla", 7, 8, R, "closed"), Op("Yann", 9, 10, R, "closed")]
D = [Op("Reto", 0, 5, W, "closed"), Op("Selma", 1, 6, W, "open"),
     Op("Carla", 7, 8, R, "closed"), Op("Yann", 9, 10, R, "open")]

for name, history in zip("ABCD", (A, B, C, D)):
    order = check(history)[0]
    print(name + ":", " -> ".join(op.who for op in order) if order else "no order fits")
```

```text
$ python3 ex1.py
A: Yann -> Reto -> Carla
B: no order fits
C: Selma -> Reto -> Carla -> Yann
D: no order fits
```

</details>

**2. Timeouts.** A test has 0, 2, 4, 8 or 12 writes that never got an answer, then one write and one impossible read. How many states does the checker look at? Find the formula.

<details><summary>Answer</summary>

(n + 1) · 2^n + 1. Before Reto's write counts, the state is a set of open writes and which was last: n · 2^(n-1) + 1. After it, there's a set of open writes again, and the last one is Reto's or one of the set: 2^n + n · 2^(n-1). The sum is n · 2^n + 2^n + 1. Each further timeout more than doubles the work.

```python
# Exercise 2: what do operations without an answer cost the checker?
from step2 import NEVER, Op, check

for lost in (0, 2, 4, 8, 12):
    history = [Op(f"P{i}", i, NEVER, "write", f"v{i}") for i in range(lost)]
    history += [Op("Reto", 20, 21, "write", "closed"), Op("Carla", 22, 23, "read", "groomed")]
    order, _, looked = check(history)
    assert order is None and looked == (lost + 1) * 2 ** lost + 1
    print(f"{lost:2} without an answer: {looked:7,} states")
```

```text
$ python3 ex2.py
 0 without an answer:       2 states
 2 without an answer:      13 states
 4 without an answer:      81 states
 8 without an answer:   2,305 states
12 without an answer:  53,249 states
```

</details>

**3. Save the second round.** If both answers show the same version, does a reader still have to write it back? Change step 4 and test it.

<details><summary>Answer</summary>

No. Two equal answers are the proof that two copies have it. In these afternoons, with four people and many held-up messages, about one read in seven still needed the second round. In a store where most entries rest, hardly any does. For writes nothing is saved: the round in which they ask for the newest version is needed for the number.

```python
# Exercise 3: leave out the second round if both answers show the same version.
from step2 import check
from step3 import afternoon
from step4 import Careful

rounds = {"second round": 0, "none needed": 0}


class Thrifty(Careful):
    def go(self, who, client, answers, then):
        self.same = answers is not None and len(set(answers)) == 1
        super().go(who, client, answers, then)

    def before_answer(self, who, newest):
        rounds["none needed" if self.same else "second round"] += 1
        if not self.same:
            yield ("store", newest)


bad = sum(check(afternoon(Thrifty, seed))[0] is None for seed in range(2000))
assert bad == 0
print(f"2,000 afternoons, {bad} contradictions.", rounds)
```

```text
$ python3 ex3.py
2,000 afternoons, 0 contradictions. {'second round': 2422, 'none needed': 13578}
```

</details>

**4. Pass the number on.** Use step 3 without the repair, but let Carla tell Yann the version she saw. He asks again until he sees at least that one. When does this fail?

<details><summary>Answer</summary>

Yann waits 0.6 ms longer and reads closed. It fails for everybody who hears the news without the number. It also hangs if the only copy with version 2 dies: then Yann asks for ever, so a real client needs a time limit.

```python
# Exercise 4: Carla tells Yann the version number too, and he asks until he sees at least that one.
from step2 import check
from step3 import DISTANCE, SLOW, Signs


def read(signs, who, at_least, seen):
    start = signs.now
    newest = max((yield ("ask",)))
    while newest[0] < at_least:
        newest = max((yield ("ask",)))
    seen.append(newest[0])
    signs.done(who, start, "read", newest[2])


def story(token):
    signs = Signs(lambda who, i, back: DISTANCE[who][i] if back else SLOW.get((who, i), DISTANCE[who][i]))
    seen = []

    def close():
        yield ("store", (2, "Reto", "closed"))
        signs.done("Reto", 0.0, "write", "closed")
    call = lambda now: signs.start(now + 0.1, "Yann", read(signs, "Yann", seen[0] if token else 0, seen))
    signs.start(0.0, "Reto", close())
    signs.start(0.4, "Carla", read(signs, "Carla", 0, seen), then=call)
    return signs.run()


for token in (False, True):
    history = story(token)
    yann = [op for op in history if op.who == "Yann"][0]
    print("with the number:   " if token else "without the number:", f"Yann reads {yann.value} at {yann.end} ms.",
          "One order fits." if check(history)[0] else "NO ORDER FITS.")
```

```text
$ python3 ex4.py
without the number: Yann reads open at 1.7 ms. NO ORDER FITS.
with the number:    Yann reads closed at 2.3 ms. One order fits.
```

</details>

**5. A weaker promise.** Change step 1 so that it checks sequential consistency: everybody's own operations stay in order, but the clock doesn't count. Does the story of Level 1 pass?

<details><summary>Answer</summary>

Yes. "Yann, Reto, Carla" keeps everybody's own order. Only the clock says that Yann looked last. If Carla herself looks again and reads open, even the weaker promise is broken.

```python
# Exercise 5: a weaker promise. Everybody's own order counts, the clock on the wall doesn't.
from step1 import EARLY, STORY, one_sign
from itertools import permutations


def own_order(order):
    return all(later[0] != earlier[0] or later[1] >= earlier[2]
               for i, earlier in enumerate(order) for later in order[i + 1:])


def sequential(history):
    return any(own_order(order) and one_sign(order) for order in permutations(history))


TWICE = STORY + [("Carla", 13, 14, "read", "open")]
print("Carla sees closed, then Yann sees open: ", sequential(STORY))
print("Carla sees closed, then she sees open:  ", sequential(TWICE))
```

```text
$ python3 ex5.py
Carla sees closed, then Yann sees open:  True
Carla sees closed, then she sees open:   False
```

</details>

The other programs of the page print its tables: `violations.py` (wrong pairs per million), `checker_cost.py` (work of the checker), `costs.py` (waiting times near and far), `wire.py` (bytes of an etcd read) and `build/etcd2014.py` (the record of 2014, which it reads from `etcd2014.txt`).

```text
$ python3 costs.py
milliseconds                      one city  Virginia  Frankfurt  São Paulo
any copy                               0.0       0.0        0.0        0.0
leader, from memory or lease           0.0       0.0       90.0      115.0
leader asks first (ReadIndex)          0.6      90.0      180.0      205.0
read as a log entry                    1.5      90.9      180.9      205.9
no leader, versions agree              0.6      90.0       90.0      115.0
no leader, write back                  2.1     180.9      180.9      230.9
write through the leader               1.5      90.9      180.9      205.9
write without a leader                 2.1     180.9      180.9      230.9
```

# Reference
For looking up: the common errors, the sums, the words and where everything comes from.

<a id="rf-38"></a>
## `RF-38` What People Get Wrong
<!-- Reference | To look things up | Eleven sentences that sound right -->
| People say | In fact |
|---|---|
| "W + R > N makes it linearizable." | It covers finished writes. During a write two reads can go backward in time, until readers [write back](#rr-16) |
| "We read from the leader, so it's the newest value." | It may have been replaced without knowing it. It has to ask, or to hold a lease |
| "Raft is linearizable." | Its log is. Reads that don't go through the log or a ReadIndex round aren't covered |
| "Linearizable means that all copies change at the same time." | They don't, and nobody asks for it. It only has to look so from outside |
| "Two readers got different values at the same time, so it's broken." | If the two reads overlap each other and a write, it's allowed |
| "Serializable is stronger, so it includes linearizable." | It says nothing about real time. Strict serializable is both |
| "In etcd, serializable is the strong setting." | It's the weak one: any server, may be old |
| "A linearizable read protects my update." | It was right at one instant before you got it. Use compare-and-set |
| "It timed out, so it didn't happen." | It may have happened, or still happen |
| "The test was green, so the database is linearizable." | One history was. Another fault may show another one |
| "It's too slow for us." | In one city it's one round trip, under a millisecond. Across an ocean it's 90 ms and more |

<a id="rf-39"></a>
## `RF-39` Formulas & Constants
<!-- Reference |  | The sums of this page in one place -->
| What | Formula | Example |
|---|---|---|
| Two majorities share a copy | 2 · (floor(n/2) + 1) > n | 2 + 2 > 3 |
| Read and write across a distance | w + r >= d, one way | 45 ms between Virginia and Frankfurt |
| Attiya and Welch | read >= u/4, write >= u/2 | u = 5 ms: 1.25 and 2.5 ms |
| Commit wait | at least 2 · clock error | 2 · 2 = 4 ms |
| Wrong pairs, one copy, no gap | p · (1 - p) · (delay of a repeat - way of the news) / time between changes · 2/3 | 277 per million |
| States with a memory, k writes at once | k · 2^(k-1) + 1 | k = 10: 5,121 |
| States without | sum of k! / (k - j)! for j = 0 to k | k = 10: 9,864,101 |
| States with n open writes | (n + 1) · 2^n + 1 | n = 12: 53,249 |
| Clock error in a history | start - e, end + e | Facebook: e = 35 ms |

<a id="rf-40"></a>
## `RF-40` Glossary
<!-- Reference |  | Terms, each with an image -->
| Term | Meaning | Image |
|---|---|---|
| ABD | read a majority, write the newest back, then answer | Carla has the second sign turned before she speaks |
| Call, return | start and end of an operation | looking up, looking away |
| Commit wait | the writer waits until its time stamp is over everywhere | "done" only when every watch is past two |
| Compare-and-set | look and change in one instant | taking the vest from the hook |
| Dirty read | a value that was never confirmed | a sign turned by somebody who isn't in charge |
| Fault, partition | a cut in the network | the radio is dead |
| History | all operations with times and results | a list of who looked when and saw what |
| Lease | a majority's promise, with an end, to elect nobody else | until half past two we obey only you |
| Linearization point | the instant at which an operation counts | the dot in the bar |
| Locality | entries that are right alone are right together | two slopes, each with its own signs |
| Pending operation | no answer, may still happen | the call was cut off in the middle |
| Quorum | a group that's large enough to decide | two of three stations |
| ReadIndex | the leader asks a majority before it answers | Reto phones a station first |
| Sequential consistency | one order, but not by the clock | everybody's own steps are right |
| Stale read | an answer that a finished write has replaced | OPEN at 14:11 |
| Term | number of a leader's time in office | Reto was 4, Selma is 5 |
| Version | a number that goes up with each change | change 1, change 2 |

<a id="rf-41"></a>
## `RF-41` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Herlihy, Wing, "Linearizability: A Correctness Condition for Concurrent Objects", ACM TOPLAS, 1990 [link](https://cs.brown.edu/~mph/HerlihyW90/p463-herlihy.pdf) | `read` |
| <a id="r2"></a>2 | Herlihy, "Wait-Free Synchronization", ACM TOPLAS, 1991 [link](https://cs.brown.edu/~mph/Herlihy91/p124-herlihy.pdf) | `read` |
| <a id="r3"></a>3 | etcd 3.7, "etcd API guarantees" [link](https://etcd.io/docs/v3.7/learning/api_guarantees/) | `read` |
| <a id="r4"></a>4 | etcd 3.7.0, etcdctl README [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/etcdctl/README.md) | `read` |
| <a id="r5"></a>5 | HashiCorp, Consul HTTP API, "Consistency Modes" [link](https://developer.hashicorp.com/consul/api-docs/features/consistency) | `read` |
| <a id="r6"></a>6 | Apache ZooKeeper 3.9.3, Programmer's Guide, "Consistency Guarantees" [link](https://zookeeper.apache.org/doc/r3.9.3/zookeeperProgrammers.html) | `read` |
| <a id="r7"></a>7 | MongoDB manual, "Read Concern" [link](https://www.mongodb.com/docs/manual/reference/read-concern/) | `read` |
| <a id="r8"></a>8 | MongoDB manual, "Read Concern linearizable" [link](https://www.mongodb.com/docs/manual/reference/read-concern-linearizable/) | `read` |
| <a id="r9"></a>9 | AWS, DynamoDB Developer Guide, "Read consistency" [link](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/HowItWorks.ReadConsistency.html) | `read` |
| <a id="r10"></a>10 | Apache Cassandra 5.0, "Guarantees" [link](https://cassandra.apache.org/doc/5.0/cassandra/architecture/guarantees.html) | `read` |
| <a id="r11"></a>11 | AWS, S3 User Guide, "Amazon S3 data consistency model" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Welcome.html) | `read` |
| <a id="r12"></a>12 | Google Cloud, Spanner, "TrueTime and external consistency" [link](https://docs.cloud.google.com/spanner/docs/true-time-external-consistency) | `read` |
| <a id="r13"></a>13 | Kingsbury, "Jepsen: etcd 3.4.3", 30 January 2020 [link](https://jepsen.io/analyses/etcd-3.4.3) | `read` |
| <a id="r14"></a>14 | Cockroach Labs, "CockroachDB's consistency model" [link](https://www.cockroachlabs.com/blog/consistency-model/) | `read` |
| <a id="r15"></a>15 | Attiya, Bar-Noy, Dolev, "Sharing Memory Robustly in Message-Passing Systems", MIT TM-423, 1990 [link](https://groups.csail.mit.edu/tds/papers/Attiya/TM-423.pdf) | `read` |
| <a id="r16"></a>16 | Apache Cassandra 5.0, "Read repair" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/read_repair.html) | `read` |
| <a id="r17"></a>17 | Attiya, Welch, "Sequential Consistency versus Linearizability", ACM TOCS, 1994 [link](https://courses.csail.mit.edu/6.852/01/papers/p91-attiya.pdf) | `read` |
| <a id="r18"></a>18 | Corbett et al., "Spanner: Google's Globally-Distributed Database", OSDI 2012 [link](https://research.google.com/archive/spanner-osdi2012.pdf) | `read` |
| <a id="r19"></a>19 | Kingsbury, "Jepsen: etcd and Consul", 9 June 2014 [link](https://aphyr.com/posts/316-jepsen-etcd-and-consul) | `read` |
| <a id="r20"></a>20 | etcd, issue 741 [link](https://github.com/etcd-io/etcd/issues/741) | `read` |
| <a id="r21"></a>21 | Kingsbury, "Jepsen: MongoDB stale reads", 20 April 2015 [link](https://aphyr.com/posts/322-jepsen-mongodb-stale-reads) | `read` |
| <a id="r22"></a>22 | MongoDB, SERVER-17975, "Stale reads with WriteConcern Majority and ReadPreference Primary" [link](https://jira.mongodb.org/browse/SERVER-17975) | `read` |
| <a id="r23"></a>23 | Kingsbury, "Jepsen: MongoDB 3.4.0-rc3", 7 February 2017 [link](https://jepsen.io/analyses/mongodb-3-4-0-rc3) | `read` |
| <a id="r24"></a>24 | Lu et al., "Existential Consistency: Measuring and Understanding Consistency at Facebook", SOSP 2015 [link](https://www.cs.princeton.edu/~wlloyd/papers/existential-sosp15.pdf) | `read` |
| <a id="r25"></a>25 | Wing, Gong, "Testing and Verifying Concurrent Objects", Journal of Parallel and Distributed Computing, 1993 [link](https://doi.org/10.1006/jpdc.1993.1015) | `lit` |
| <a id="r26"></a>26 | Lowe, "Testing for Linearizability", Concurrency and Computation, 2017 [link](https://www.cs.ox.ac.uk/people/gavin.lowe/LinearizabiltyTesting/paper.pdf) | `read` |
| <a id="r27"></a>27 | Horn, Kroening, "Faster Linearizability Checking via P-Compositionality", 2015 [link](https://arxiv.org/pdf/1504.00204) | `read` |
| <a id="r28"></a>28 | Athalye, Porcupine, README [link](https://raw.githubusercontent.com/anishathalye/porcupine/97cd067defd99df172053ba7f4ca5bbae57fe446/README.md) | `read` |
| <a id="r29"></a>29 | Athalye, Porcupine, checker.go [link](https://raw.githubusercontent.com/anishathalye/porcupine/97cd067defd99df172053ba7f4ca5bbae57fe446/checker.go) | `read` |
| <a id="r30"></a>30 | etcd 3.7.0, rpc.proto [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/api/etcdserverpb/rpc.proto) | `read` |
| <a id="r31"></a>31 | etcd 3.7, "Performance" [link](https://etcd.io/docs/v3.7/op-guide/performance/) | `read` |
| <a id="r32"></a>32 | Pang et al., "Zanzibar: Google's Consistent, Global Authorization System", USENIX ATC 2019 [link](https://www.usenix.org/system/files/atc19-pang.pdf) | `read` |
| <a id="r33"></a>33 | Kingsbury, "Jepsen: Redis-Raft 1b3fbf6", 2020 [link](https://jepsen.io/analyses/redis-raft-1b3fbf6) | `read` |
| <a id="r34"></a>34 | etcd 3.7, "etcd API", response header [link](https://etcd.io/docs/v3.7/learning/api/) | `read` |
| <a id="r35"></a>35 | Gibbons, Korach, "Testing Shared Memories", SIAM Journal on Computing, 1997 [link](https://doi.org/10.1137/s0097539794279614) | `lit` |
| <a id="r36"></a>36 | Apache Cassandra 5.0, "cqlsh", consistency levels [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/tools/cqlsh.html) | `read` |
| <a id="r37"></a>37 | DataStax, manual for Apache Cassandra 3.0, "How is the consistency level configured?" [link](https://docs.datastax.com/en/cassandra-oss/3.0/cassandra/dml/dmlConfigConsistency.html) | `read` |
| <a id="r38"></a>38 | Jepsen, "Sequential Consistency" [link](https://jepsen.io/consistency/models/sequential) | `read` |
| <a id="r39"></a>39 | Jepsen, "Causal Consistency" [link](https://jepsen.io/consistency/models/causal) | `read` |
