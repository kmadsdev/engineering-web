<!-- AD-08.51 | deep | M -->
# Quorums (R + W > N)
`AD-08.51` [Distributed Systems](../../README.md) › Replication › Replication Mechanics · about 65 minutes

A store keeps three copies of everything, and one of them is always just out of reach. This page shows why it's enough to write two and to ask two, how to size such a group, and how often it stops. It also shows the cases in which the counting is right and the answer is still wrong, among them the afternoon on which a bank couldn't find its own data. At the end you've built a small store of three copies, and broken it in the same way.

**Needs**: nothing for Level 1. For Level 2, [Availability Math](../../../reliability-performance/reliability-targets/availability-math/README.md) helps. **Leads to**: [Tunable Consistency](../tunable-consistency/README.md), [Read Repair & Anti-Entropy](../read-repair-anti-entropy/README.md), [Raft](../../consensus/raft/README.md), [Leaderless Replication (Dynamo-Style)](../../replication-topologies/leaderless-replication/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Three Notice Boards</a></td><td>How a correct note leaves somebody standing in the rain</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Any Two of Three</a></td><td>Why two boards are enough if everybody looks at two</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Things Two Boards Don't Promise</a></td><td>Changes on their way, changes that failed, and two people who write</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Two Empty Boards</a></td><td>How new boards make the rule give a wrong answer</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Boards to Servers</a></td><td>The same three copies in every large store of data</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 17 minutes</td></tr>
    <!-- Overlap -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Overlap</h3>
    <h8>When two groups must meet</h8></td>
    <td nowrap><code>OV-06</code></td><td><a href="#ov-06">R + W &gt; N</a></td><td>The proof in two sentences, and the case that nearly works</td></tr>
    <tr><td nowrap><code>OV-07</code></td><td><a href="#ov-07">W &gt; N / 2</a></td><td>The second condition, without which two writers never notice each other</td></tr>
    <tr><td nowrap><code>OV-08</code></td><td><a href="#ov-08">Version Numbers</a></td><td>Where the number comes from, and how a clock undoes the overlap</td></tr>
    <!-- Sizing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Sizing</h3>
    <h8>How many copies, and where</h8></td>
    <td nowrap><code>SZ-09</code></td><td><a href="#sz-09">Choosing R and W</a></td><td>What each split costs, and what it's good for</td></tr>
    <tr><td nowrap><code>SZ-10</code></td><td><a href="#sz-10">Availability & Odd Groups</a></td><td>How often 1 to 7 servers stop, and why the fourth is no help</td></tr>
    <tr><td nowrap><code>SZ-11</code></td><td><a href="#sz-11">Zone Placement</a></td><td>Why the third building matters more than the fourth and fifth server</td></tr>
    <tr><td nowrap><code>SZ-12</code></td><td><a href="#sz-12">Setting It Up</a></td><td>N, W and R in Cassandra, Riak, MongoDB, PostgreSQL and etcd</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- Messages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Messages</h3>
    <h8>Who says what, and when</h8></td>
    <td nowrap><code>MO-13</code></td><td><a href="#mo-13">Write, Read & Repair</a></td><td>The way of note 8 through three copies, step by step</td></tr>
    <tr><td nowrap><code>MO-14</code></td><td><a href="#mo-14">Tail Latency</a></td><td>Why the slowest 1 % of a group is an ordinary moment of a single disk</td></tr>
    <tr><td nowrap><code>MO-15</code></td><td><a href="#mo-15">A Real QUORUM Read</a></td><td>What Cassandra's own trace shows when one copy has been emptied</td></tr>
    <!-- Limits -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits</h3>
    <h8>What the overlap doesn't give</h8></td>
    <td nowrap><code>LI-16</code></td><td><a href="#li-16">Half-Done Writes</a></td><td>How a value that was reported as failed comes back</td></tr>
    <tr><td nowrap><code>LI-17</code></td><td><a href="#li-17">Consensus Quorums</a></td><td>Why finding the newest value isn't the same as deciding on one</td></tr>
    <tr><td nowrap><code>LI-18</code></td><td><a href="#li-18">Changing the Group</a></td><td>How two correct majorities miss each other while servers are added</td></tr>
    <!-- Variants -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Variants</h3>
    <h8>Other groups that always meet</h8></td>
    <td nowrap><code>VA-19</code></td><td><a href="#va-19">Weighted, Grid & Witness Quorums</a></td><td>Unequal votes, rows with columns, and voters without data</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Monzo, 2019</a></td><td>How six empty servers made a bank forget its own data</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Elasticsearch, 2012 to 2019</a></td><td>What happens if the shared server says yes to both sides</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Amazon Aurora, 2017</a></td><td>A design that works: six copies, and a building may burn</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A store with N, W and R</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Three Copies</a></td><td>Count the pairs, add time, add repair, then try to break it</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It</a></td><td>New, empty copies, as in Monzo's cluster</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Five tasks, from easy to hard, with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Glossary</a></td><td>The words of this page with an everyday image</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A swimming club and its three notice boards. No computer needed.

<a id="id-01"></a>
## `ID-01` Three Notice Boards
<!-- The Idea | A scene | How a correct note leaves somebody standing in the rain -->
The swimming club of a small town tells its members everything on three notice boards. One stands at the gate of the pool, one hangs in the hall of the school, and one hangs inside the bakery. All three say the same: training on Thursday at 17:00. Every note has a number in its corner, and this one is note 7.

![A wooden notice board with two glass doors on a lawn in a village. Behind the glass hang about a dozen sheets, and a yellow note is fixed to one of its posts](./figures/notice-board.jpg)
*Figure 1: The notice board of Great Finborough in England, in May 2016. The yellow note on the post says that the post office van won't come this week. Whoever doesn't walk past here doesn't know it. Photo: Geographer, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Great_Finborough_Village_Notice_Board_-_geograph.org.uk_-_4985509.jpg). Scaled down.*

On Tuesday the coach, Ferran, learns that from this week on the pool opens an hour later on Thursdays. He writes a new note, number 8: Thursday at 18:00. He cycles to the pool and hangs it over the old one, and then to the school. The bakery is closed on Tuesday afternoons. Ferran goes home. Two boards of three will do, he thinks.

![Four pictures. On Tuesday Ferran hangs note 8 with 18:00 at the pool. The bakery is closed, so note 7 with 17:00 stays there. On Wednesday Ulla reads note 7 in the bakery. On Thursday at 17:00 she stands at the locked pool, whose board shows note 8](./figures/ulla.svg)
*Figure 2: Every note was hung with care, and Ulla read hers correctly. She just looked at the one board that Ferran hadn't reached.*

On Wednesday morning Ulla buys rolls. She looks at the board next to the counter, reads 17:00, and on Thursday at five she stands in front of a locked pool with her daughter. On the gate hangs the right note.

Ferran could have waited until the bakery opened. But one closed door would then be enough to stop every change, and with three doors one of them is often closed. Is there a way to be right **without** reaching all three?

<a id="id-02"></a>
## `ID-02` Any Two of Three
<!-- The Idea |  | Why two boards are enough if everybody looks at two -->
Dev has a son in the club, and he has a rule of his own: he never goes by one board. He looks at two, and if they differ, he believes the higher number.

![Three pictures. On Wednesday at 17:30 Dev reads note 7 in the bakery. Ten minutes later he reads note 8 at the school and decides for six o'clock. On his way home he hangs a copy of note 8 in the bakery](./figures/dev.svg)
*Figure 3: The same Wednesday, a few hours after Ulla. Dev meets the same old note, and it doesn't fool him.*

Was he lucky? Try the other choices. There are only three ways to pick two boards out of three.

![Three pairs. Pool and school both show note 8. Pool and bakery show note 8 and note 7. School and bakery show note 8 and note 7. Each pair has at least one board with note 8](./figures/pairs.svg)
*Figure 4: Whichever two boards Dev picks, note 8 is on one of them.*

It has to be like that. Only one board has the old note, and Dev looks at two. **Two that were changed and two that are looked at make four, but there are only three boards. So at least one board is in both.** Neither Ferran nor Dev has to know which one it is, and they don't have to talk to each other.

It also works with one door closed. If Dev finds the bakery shut, he takes the pool and the school. If two are shut, he has only one board, and the honest answer is "I don't know yet".

On his way home Dev does one more thing. (Ferran's round was over, so it doesn't matter that Dev made up his mind first. A computer can't know that, and does these two steps the other way round.) He copies note 8 and hangs it in the bakery. From now on the third board is right as well, and nobody had to send Ferran again.

<a id="id-03"></a>
## `ID-03` Three Things Two Boards Don't Promise
<!-- The Idea |  | Changes on their way, changes that failed, and two people who write -->
The rule is about a change that's **finished**. Around that lie three traps.

![Four pictures. Ferran is on his way from the pool to the school, which still shows note 7. Ferran has a flat tire and gives up, but note 8 stays at the pool. Ferran, having read note 8, writes note 9: bring fins. Zita, having read note 8 as well, writes note 9: in lane 4](./figures/limits.svg)
*Figure 5: Three traps, the last one in two pictures. Nobody broke the rule of two.*

- **On his way.** Imagine that the bakery had been open on Tuesday. While Ferran cycles from the pool to the school, note 8 hangs on one board only. A parent who looks at school and bakery in this quarter of an hour reads 17:00 on both. Another one, at the pool, already knows better.
- **Given up.** Suppose he gets a flat tire after the first board, walks home and tells everybody that it didn't work out. Note 8 still hangs at the pool. Whoever looks there believes it, and if it's Dev, he even hangs up a second copy.
- **Two who write.** Zita is a coach as well. Both look at two boards and see that note 8 is the newest. Ferran writes "bring fins" on note 9, and Zita writes "in lane 4" on note 9. Now there are two notes with the same number, and nobody can say which is newer.

<a id="id-04"></a>
## `ID-04` Two Empty Boards
<!-- The Idea |  | How new boards make the rule give a wrong answer -->
Weeks later all three boards show note 8. On a Monday the town gives the club two new glass cases, one for the school and one for the bakery. The workmen screw them on and take the old boards away, and the notes go with them.

![Three pictures. On Monday the boards at the school and in the bakery are replaced, and the new ones are empty. On Wednesday Dev looks at both and finds nothing. On Thursday at 18:00 he stays at home, while note 8 hangs at the pool](./figures/empty.svg)
*Figure 6: Dev counted correctly. Two of the three boards have never held the note.*

Dev looks at two boards, as always. Both are empty. He doesn't think that a board is missing, he thinks that there's no training. The rule counts boards, and an empty board counts like any other.

The cure is an order of steps: **first copy the notes onto the new board, then let it count**. And one board after the other. The note has to come from the old board itself. If that's gone, look at both others and copy the higher number.

![Three pictures. A new case hangs next to the old board at the school, and Ferran copies note 8 into it. Then the old board goes. Only then comes the bakery's turn. Dev looks at both on Wednesday and reads note 8 twice](./figures/cases.svg)
*Figure 7: The same two cases, hung up in the right order. At no moment does an empty one count.*

<a id="id-05"></a>
## `ID-05` From Boards to Servers
<!-- The Idea |  | The same three copies in every large store of data -->
When you change your address in an app, it isn't written down once. A **server** is a computer that answers others over a network, and servers break. So the store behind the app keeps each entry on several of them, often on three. That's the three boards. One of them is always about to restart, or slow, or cut off: the closed bakery. The store calls a change done when two have it, and it asks two when somebody wants to read.

![Ferran's app writes and Dev's app reads through a server of the club, which counts the answers. Behind it stand three copies A, B and C of the entry. A and B hold note 8 with 18:00, C still holds note 7 with 17:00](./figures/system.svg)
*Figure 8: A is the board at the pool, B the one at the school, C the one in the bakery. The server in the middle does the walking and the counting.*

| Word | In the town | In plain words |
|---|---|---|
| **Copy** | one notice board | one of several servers that hold the same entry |
| **Version** | the number in the corner of the note | a number that tells which of two values is newer |
| **N** | three boards | how many copies there are |
| **W** | Ferran goes home after two | how many copies must have a change before it counts as done |
| **R** | Dev looks at two | how many copies are asked by a reader |
| **Quorum** | any two of the three | a group that's large enough to decide |
| **Read repair** | Dev hangs a copy in the bakery | whoever notices an old copy brings it up to date |

**Where the picture stops being true.** Ferran cycles from one board to the next. A server sends the change to all three at once and stops waiting at the second yes. Dev sees that the bakery is closed. A server only notices that no answer comes, and can't tell "closed" from "slow". And Ulla could have called Ferran: a program that reads has only the copies to go by.

**Where you've met it.** Many online shops, chat apps and banks keep their data in stores that count like this. And a club that may vote only if more than half of its members are in the room uses the same idea: two meetings of more than half always have at least one person in common, who remembers what was decided last time.

**In one breath**: if you have three copies, change two and ask two, then you always meet at least one copy with the newest value, because two and two are more than three. The number on it tells you that it's the newest. It only holds for changes that are finished, and only if every copy that counts has really been given the data.

How many copies should it be, how many should you wait for, and what does each choice cost?

# Level 2: How it works
The club has an app now, and so have a hundred thousand other clubs. The times of all trainings lie in a store with many servers. Each entry is kept on three of them. Ferran's note is the entry `training:thu`, and its value goes from `17:00` in version 7 to `18:00` in version 8.

These words come up from here on:

- To **write** is to change an entry, to **read** is to ask for it. A **request** is one of the two, sent over the network.
- A copy that answers "I have it" gives an **acknowledgment**, or just a yes.
- The **coordinator** is the server that takes the request, passes it to the copies and counts their answers. In Figure 8 it's the one in the middle. In many stores every server can play this part.
- A write is **stored safely** when it's on the disk and survives a power cut. That step is called a **flush**.
- A **key** is the name of an entry. A **cluster** is all servers of a store together.
- **ms** is a thousandth of a second. **p50** is the time that half of all requests stay under, **p99** the time that 99 of 100 stay under.
- In some stores one copy is the **leader**. All writes go through it, and the others, its **followers**, take over what it has.
- A **data center** is a building full of servers. A **zone** is one building, or a few, with its own power and network. Clouds offer several per city.

```mermaid
sequenceDiagram
    participant K as Coordinator
    participant A as Copy A
    participant B as Copy B
    participant C as Copy C
    K->>A: write 18:00, version 8
    K->>B: write 18:00, version 8
    K-xC: write 18:00, version 8
    A-->>K: yes
    B-->>K: yes
    Note over K: 2 yes = W<br/>tell Ferran: done
    Note over C: back again,<br/>still version 7
    K->>B: which version?
    K->>C: which version?
    B-->>K: 18:00, version 8
    C-->>K: 17:00, version 7
    Note over K: 2 answers = R<br/>8 beats 7
    K->>C: write 18:00, version 8
    C-->>K: yes
    Note over K: tell Dev: 18:00
```
*Figure 9: The write goes to all copies and waits for two. The read asks two, takes the higher version, and repairs the older copy before it answers.*

1. Ferran's app sends the new time to the coordinator.
2. The coordinator sends it to all three copies at once. C is down.
3. A and B store it safely and say yes. The second yes makes the write done.
4. Later Dev's app asks. The coordinator picks two copies, here B and C.
5. It compares the versions, sends version 8 to C, waits for C's yes, and returns `18:00`.

## Reference group
| Parameter | Value | Origin |
|---|---|---|
| Copies of an entry (N) | 3, on servers A, B and C, one in each of three zones | set |
| Yes needed for a write (W), answers needed for a read (R) | 2 and 2 | set, a common choice in Dynamo, the store that Amazon built for its shopping carts [[2]](#r2) |
| Server down | 1 % of the time, 87.7 hours a year, each one independent of the others | set, calc |
| Zone down | 0.1 % of the time, 8.8 hours a year, independent of the servers and of the other zones | set, calc |
| Way through the network | 0.3 ms in one direction, 0.6 ms there and back | set |
| Storing safely | 0.9 ms at p50, 12 ms at p99 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. A server that's down for 1 % of the time is a poor one. It's chosen so that the effects can be seen.

<a id="ov-06"></a>
## `OV-06` R + W > N
<!-- Overlap | When two groups must meet | The proof in two sentences, and the case that nearly works -->
Dev and Ferran always share a board, because two and two are more than three. For any numbers it reads: **if R + W is larger than N, every read meets every finished write on at least one copy**.

The proof is the question of when they can miss each other. Of N boards W have the new note, so N − W don't. A reader who misses it has looked at boards without it only, and there are just N − W of those. With three boards and two notes that's one board, too few for somebody who looks at two. So a miss needs R to be at most N − W, or in other words R + W to be at most N. If R + W is larger, it can't happen. The two groups share at least R + W − N copies.

![Three rows of boxes. With W = 2 and R = 2 of 3, the box in the middle is in both groups. With W = 3 and R = 2 of 5, the groups lie side by side and share none. With W = 3 and R = 3 of 5, the third box is in both](./figures/count.svg)
*Figure 10: The worst case is always this one: the write filled up from the left, the read from the right. They're pushed into each other when there isn't enough room.*

Gifford published the condition in 1979, with votes instead of copies [[1]](#r1).

- **R + W = N isn't enough.** With W = 3 and R = 2 of five copies, one pair of ten misses the write (Figure 10, second row). A test on a quiet cluster hardly ever shows it, because the other two copies usually get the write a moment later.
- **W counts yes, not messages.** The write goes to all N copies anyway. W only says when the writer stops waiting.
- **It says "at least one", not "most".** Of Dev's two answers, one may be old. Without a version he'd have to guess. A vote among the answers would be wrong too: with W = 3 and R = 3 of five copies, two of the three answers may be old.
- **It's a promise about finished writes only.** While a write is under way, one reader can get the new value and a later one the old value again. So the overlap alone isn't [linearizability](../../consistency-models/linearizability/README.md#rr-15), the promise that all copies look like a single one.

<a id="ov-07"></a>
## `OV-07` W > N / 2
<!-- Overlap |  | The second condition, without which two writers never notice each other -->
The first condition makes readers meet writers. Writers have to meet each other as well. Take W = 1 and R = 3: the sum is 4 and larger than 3, so readers are safe. But Ferran is done after A, and Zita after C.

![Two groups of three copies. With W = 1, A holds note 9 of Ferran, C holds note 9 of Zita, and B still has note 8. With W = 2, B hears of both notes 9](./figures/fork.svg)
*Figure 11: With W = 1 no copy has seen both notes. With W = 2 at least one has.*

The rule is **2 W > N**: more than half. The copy in the middle can then do something. It can refuse the second note 9, or keep both and tell the reader that there are two. What it does depends on the store. The overlap only makes sure that somebody **can** notice.

Aurora, a database of Amazon that comes back in [Level 3](#rc-22), names both conditions as its two rules [[14]](#r14).

<a id="ov-08"></a>
## `OV-08` Version Numbers
<!-- Overlap |  | Where the number comes from, and how a clock undoes the overlap -->
The overlap delivers an old and a new note, and only the number says which is which. So everything hangs on who hands out the numbers. There are three ways.

| Number comes from | How | What can go wrong |
|---|---|---|
| **One writer** | a leader counts 7, 8, 9 | somebody must decide who the leader is, see [Raft](../../consensus/raft/README.md) |
| **Asking first** | ask R copies for the highest number, add 1, put your name behind it | one more trip through the network, 0.6 ms. Two writers can both arrive at 9, then the name decides |
| **The clock** | the time of the machine that sends the write, in µs, a millionth of a second. If it sends none, the coordinator's | clocks differ |

**A clock can lose a finished write.** Two servers run the club's app. P's clock is 5 ms ahead, Q's is right. At 12:00:00.000 P sends a write and stamps it .005. At .003, three milliseconds later, Q sends another one and stamps it .003. Both get their two yes. But each copy keeps only the value with the higher stamp. When Q's write arrives, a copy that has P's says yes and changes nothing. From now on every read returns the **older** write. The later one was confirmed, and nobody will see it again. Every step followed R + W > N.

Cassandra, a widely used store of this kind, orders its writes by such time stamps [[5]](#r5). Its Java driver, the part that a program uses to talk to it, stamps each write on the program's own machine by default [[16]](#r16). So it isn't enough to keep the clocks of the store right. If two stamps are equal, a deletion wins over a write, and between two writes the larger value wins [[15]](#r15). How far clocks drift apart is in [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md).

Dates on Ferran's notes would have the same weakness, which is why he numbers them.

<a id="sz-09"></a>
## `SZ-09` Choosing R and W
<!-- Sizing | How many copies, and where | What each split costs, and what it's good for -->
R and W share one budget. Each copy that the writer doesn't wait for, the reader has to ask.

```text
$ python3 quorums.py choices
 N  W  R  W+R>N  2W>N  reads that miss   writes stop  reads stop   write p99
 3  1  1  no     no       2 of 3            1.0e-06     1.0e-06      2.2 ms
 3  2  1  no     yes      1 of 3            3.0e-04     1.0e-06      5.1 ms
 3  2  2  yes    yes      0 of 3            3.0e-04     3.0e-04      5.1 ms
 3  3  1  yes    yes      0 of 3            3.0e-02     1.0e-06     18.4 ms
 3  1  3  yes    no       0 of 1            1.0e-06     3.0e-02      2.2 ms
 5  3  3  yes    yes      0 of 10           9.9e-06     9.9e-06      3.6 ms
 5  4  2  yes    yes      0 of 10           9.8e-04     5.0e-08      7.0 ms
 5  2  3  no     no       1 of 10           5.0e-08     9.9e-06      2.1 ms
 6  4  3  yes    yes      0 of 20           2.0e-05     1.5e-07      4.2 ms
```

`2W>N` is the condition for writers. "Reads that miss" counts the groups of R copies that don't touch the write. The two "stop" columns say how often too few copies are up, as a share of time: `3.0e-04` is 3 in 10,000. The last column is the time to store safely that 99 of 100 writes stay under, without the network. Where it comes from is in [Tail Latency](#mo-14). All of this counts single servers only. Failures of whole zones come in [Zone Placement](#sz-11).

**One row by hand**, N = 3 and W = 2: a write stops when two or three servers are down. Two are down in three ways (A and B, A and C, or B and C), each with 0.01 · 0.01 · 0.99, and all three with 0.01³. That's 0.000297 + 0.000001 = 2.98 × 10⁻⁴, which is 157 minutes a year (**calc**), and 189 with the zones.

| Choice | Good for | Why not |
|---|---|---|
| **2 and 2 of 3** | nearly everything, the usual start | each read asks two servers |
| **3 and 1 of 3** | entries that hardly ever change and are read everywhere | one server down stops all writes: 260 hours a year |
| **1 and 1, or 2 and 1 of 3** | view counters, suggestions, anything where old does no harm | readers can meet the old copy, as Ulla did |
| **1 and 3 of 3** | almost never | two writers don't notice each other, and one server down stops all reads |
| **3 and 3 of 5** | data that must survive two failures at once | five copies to pay for |

How old an answer can be if you give up the overlap is a question of its own. It's worked out in [Eventual Consistency](../../base/eventual-consistency/README.md).

<a id="sz-10"></a>
## `SZ-10` Availability & Odd Groups
<!-- Sizing |  | How often 1 to 7 servers stop, and why the fourth is no help -->
The town could hang up a fourth board. Would the club be safer? More than half of four is three, so Ferran would have to reach three boards. Two closed doors still stop him, as with three boards, and now there are four doors that can be closed.

```text
$ python3 quorums.py down
wait for   survives   stops at 1 % each   minutes a year
1 of 1         0          1.00e-02         5259.60
2 of 2         0          1.99e-02        10466.60
2 of 3         1          2.98e-04          156.74
3 of 4         1          5.92e-04          311.38
3 of 5         2          9.85e-06            5.18
4 of 6         2          1.96e-05           10.28
4 of 7         3          3.42e-07            0.18
```

"Survives" is the number of servers that may be down while the group goes on. The fourth server doubles the time that the group stands still. etcd, a small store that many clusters keep their settings in, recommends odd numbers for this reason [[6]](#r6). Even numbers make sense for a short time, while a server is being exchanged, or if R and W differ, as with 4 and 3 of 6.

The next picture shows the same for servers that are better or worse than ours. Its axes grow in steps of ten: each line further up means ten times as often.

![A graph. The time that a group stops against the time that one server is down. At 1 percent a single server stops 1 percent of the time, 2 of 3 stop 0.03 percent, 3 of 5 stop 0.001 percent, 4 of 7 stop 0.00003 percent. All curves meet at 50 percent](./figures/down.svg)
*Figure 12: Each pair of further servers makes the group far safer, as long as each single one is mostly up. At 50 % all groups are equally bad. Computed by quorums.py for servers that fail independently, without zones.*

**Don't believe the last row.** 0.18 minutes a year is eleven seconds. It would be true if servers failed independently. But a building can lose its power. Spread over our three zones, 3, 5 and 7 servers stop for 189, 38 and 23 minutes a year ([next topic](#sz-11)). A faulty new version of the program, or an expired certificate (the digital ID card with an end date that servers show each other), hits all seven together, wherever they stand. Suppose something like that stops everything for 30 minutes every two years. That adds 15 minutes a year (**calc**): 204 for three servers, 53 for five, 38 for seven. Going from three to five saves 151 minutes, from five to seven only 15. Getting rid of the shared cause would save just as much, and needs no servers.

<a id="sz-11"></a>
## `SZ-11` Zone Placement
<!-- Sizing |  | Why the third building matters more than the fourth and fifth server -->
If the school and the bakery were in the same building, one power cut would close two boards. Servers in one zone fail together, so no zone may hold a majority.

![Two groups of five servers. In the first, three stand in zone 1 and two in zone 2. When zone 1 fails, two are left and the group stops. In the second they stand 2, 2 and 1. When zone 1 fails, three are left and it works](./figures/zones.svg)
*Figure 13: With two zones one of them always holds the majority of an odd group.*

| Servers per zone | After the largest zone fails | Stops (**calc**) | Minutes a year |
|---|---|---:|---:|
| 5 | none left | 1.01 × 10⁻³ | 531 |
| 3 + 2 | 2 left, stops | 1.04 × 10⁻³ | 547 |
| 2 + 2 + 1 | 3 left, works, but no further one may fail | 7.3 × 10⁻⁵ | 38 |
| 3 + 2 + 2 | 4 left, works, but no further one may fail | 4.5 × 10⁻⁵ | 23 |
| 1 + 1 + 1 + 1 + 1 | 4 left, one more may fail | 1.3 × 10⁻⁵ | 6.9 |
| 1 + 1 + 1, our group | 2 left, works, but no further one may fail | 3.6 × 10⁻⁴ | 189 |

**The last row by hand**: a server can be reached if it and its zone are up, 0.99 · 0.999 = 0.98901. So it's missing 1.099 % of the time instead of 1 %. Two or three of three are missing for 3 · 0.01099² · 0.98901 + 0.01099³ = 3.6 × 10⁻⁴ of the time, which is 189 minutes a year (**calc**).

Two zones are no better than one. Losing the large one stops the group as before, and if the small one is lost, all three others have to be up. The jump comes with the third zone: 547 to 38 minutes, a factor of 14. The program behind the table tries all combinations of zones and servers. It's the answer to [Exercise 4](#by-25).

<a id="sz-12"></a>
## `SZ-12` Setting It Up
<!-- Sizing |  | N, W and R in Cassandra, Riak, MongoDB, PostgreSQL and etcd -->
The three numbers have different names in each system, and they're often set in different places, by different people. In Cassandra N belongs to the group of tables and is set once. W and R belong to each request.

```sql
CREATE KEYSPACE club WITH replication = {'class': 'NetworkTopologyStrategy', 'datacenter1': 3};
CREATE TABLE club.training (day text PRIMARY KEY, starts text);
CONSISTENCY QUORUM;
INSERT INTO club.training (day, starts) VALUES ('thu', '18:00');
SELECT starts FROM club.training WHERE day = 'thu';
```

A keyspace is a group of tables with common settings. The first line creates one and sets N = 3 for the data center `datacenter1`. The name has to be the one that `nodetool status` prints, and `datacenter1` is what a fresh installation calls itself [[31]](#r31). The third is typed into `cqlsh`, the window in which people talk to Cassandra by hand. It sets the **consistency level**, which is Cassandra's word for W and R: how many copies must answer. `ONE` is one, `QUORUM` is more than half, `ALL` is all of them. It applies to every request that follows, so here W = 2 for the write and R = 2 for the read.

These lines follow the manual and haven't been run for this page. They need a cluster of at least three servers. On a single one, `QUORUM` can't find two copies, and the `INSERT` ends with an error.

Other stores say it differently. You only need the row of the one that you use:

| System | N | W | R |
|---|---|---|---|
| **Cassandra** 5.0 | the replication factor | level of the write: `ONE`, `QUORUM`, `ALL` and others [[5]](#r5) | level of the read. A program sets both: the Java driver 4.17 starts with `LOCAL_ONE` [[16]](#r16) |
| **Riak KV** | `n_val`, 3 by default | `w`, a majority by default | `r`, a majority by default. By default stand-ins count too: `pr` and `pw` are 0 [[17]](#r17) |
| **MongoDB** | the voting members with data | `w: "majority"`, the usual default [[18]](#r18) | one server, the primary. By default it may return a value that isn't on a majority yet and is taken back later [[28]](#r28) |
| **PostgreSQL** 17 | the leader and its followers | the leader and, with `ANY 1 (f1, f2)`, one of two followers [[19]](#r19) | the leader. When it dies, both followers have to be compared. One alone may lack a commit, since 1 + 1 isn't more than 2 |
| **etcd** 3.6 | the members | a majority, can't be changed [[6]](#r6) | any member, after the leader has asked a majority. With `serializable` one member answers alone, and may be behind |

- **Set both sides.** A write with `ONE` and a read with `QUORUM` make 1 + 2 = 3, and that isn't more than 3. No system warns you.
- **A majority of one city isn't a majority of all.** Large clusters keep three copies in each of several cities. The level `LOCAL_QUORUM` counts only the copies in the city where the request arrives, so a reader in another city may miss the write.
- **A yes can come before the flush.** On this page a copy says yes when the value is stored safely. Cassandra's default is another one, `commitlog_sync: periodic`. A copy says yes as soon as it has the write in memory, and brings everything new to the disk every 10 s [[25]](#r25). If two of the three lose power together, they can come back without a write that was confirmed. The modes `batch` and `group` wait for the flush.
- **A leader may no longer be one.** It can have been replaced without knowing it, and then its answer is old. That's why etcd's leader asks a majority first. MongoDB does it only with the read concern `linearizable`, see [Read Settings in Real Systems](../../consistency-models/linearizability/README.md#us-11).
- **Stand-ins break the overlap.** If a copy is down, Riak and Dynamo let a neighbor take the write in its place. Then two servers have said yes, and perhaps only one of them is among the three that a reader asks. This is called a sloppy quorum, see [Hinted Handoff & Sloppy Quorums](../hinted-handoff-sloppy-quorums/README.md). Cassandra keeps the write for the missing copy too, as a note (a hint) on the coordinator. But only the level `ANY` is content with such a note. For `ONE`, `QUORUM` and `ALL` it isn't a yes [[5]](#r5).

Which level fits which request is the subject of [Tunable Consistency](../tunable-consistency/README.md).

What do the copies say to each other during those two milliseconds, and what happens when a write gets only one yes?

# Level 3: Under the hood
The same three copies, now with a clock next to them, with the bytes of a real answer, and with the days on which it went wrong.

**Further words.** A **digest** is a short fingerprint of a value: two copies with the same digest have the same value. A **ballot** or **term** is a number for a time in office, and a server that has seen a higher one refuses orders from a lower one. A **lognormal** curve is a bell curve over the logarithm: many values near the middle, and a few that are many times larger. A **split brain** is a cluster with two leaders that don't know of each other, see [Split Brain](../../failure-models/split-brain/README.md).

<a id="mo-13"></a>
## `MO-13` Write, Read & Repair
<!-- Messages | Who says what, and when | The way of note 8 through three copies, step by step -->
This is Ferran's Tuesday and Dev's Wednesday, with the walks replaced by messages. The coordinators are left out: Ferran and Dev do the counting themselves.

![Eleven steps. Ferran's note 8 goes to A, B and C. C is closed. A and B store it by 1.2 ms, and at 1.5 ms the write is done. A minute later C is open with note 7. Dev asks B and C, gets 8 and 7 after 0.6 ms, sends note 8 to C, and is done after 2.1 ms](./figures/slowmo.svg)
*Figure 14: The write is done with one copy missing, and the reader pays for the repair. The times come from step3.py.*

| ms | In the town | What happens | A | B | C |
|---:|---|---|---|---|---|
| **write** 0.0 | Ferran sets off | note 8 goes to all three at once | 7 | 7 | closed |
| 0.3 | the bakery is shut | it arrives at A and B. Nobody answers at C | 7 | 7 | closed |
| 1.2 | note 8 hangs at pool and school | both have stored it safely | **8** | **8** | closed |
| 1.5 | he goes home | the second yes is there: done | 8 | 8 | closed |
| a minute later | the bakery opens | C is back and has no idea that it missed something | 8 | 8 | 7 |
| **read** 0.0 | Dev sets off | he asks B and C | 8 | 8 | 7 |
| 0.3 | | both look up what they have | 8 | 8 | 7 |
| 0.6 | bakery 7, school 8 | the answers are there, 8 is higher | 8 | 8 | 7 |
| 0.9 | he copies the note | note 8 arrives at C | 8 | 8 | 7 |
| 1.8 | it hangs in the bakery | C has stored it | 8 | 8 | **8** |
| 2.1 | he knows: 18:00 | C's yes is there, the read is done | 8 | 8 | 8 |

**What it costs** (**calc**): 0.3 + 0.9 + 0.3 = 1.5 ms for the write, 0.3 + 0.3 = 0.6 ms for a read of equal copies, and 0.6 + 0.3 + 0.9 + 0.3 = 2.1 ms for a read that repairs. The next reader needs 0.6 ms again.

**Why does Dev wait for the repair?** He could tell his son at 0.6 ms and repair afterwards. After a finished write that would be fine, because two copies have it anyway. But a reader can't know whether the write is finished. If he saw it on the only copy that has it, the next reader could get the older value. That story, message by message, is in [Quorum Read During a Write](../../consistency-models/linearizability/README.md#rr-15), and the proof that waiting cures it in [ABD: Read, Repair, Answer](../../consistency-models/linearizability/README.md#rr-16).

**What if nobody reads?** Then C stays old. Stores have two more ways to bring it up to date: the coordinator remembers what C missed and sends it later, and a comparison of all copies finds the rest. In Cassandra the operator has to schedule that one. Both are in [Read Repair & Anti-Entropy](../read-repair-anti-entropy/README.md).

**A deletion is a note, too.** "There's no training on Thursday" has to hang on the boards like any other news, or an old note would win again. Cassandra calls it a tombstone and keeps it for 10 days by default. If C misses the deletion and isn't compared within that time, A and B throw the tombstone away. C's old value is then the only one left, and it comes back, also at level `QUORUM` [[26]](#r26). The manual advises to compare every server at least once every 7 days [[27]](#r27).

<a id="mo-14"></a>
## `MO-14` Tail Latency
<!-- Messages |  | Why the slowest 1 % of a group is an ordinary moment of a single disk -->
Ferran needs two boards of three. If one road is blocked, he takes the other two, and hardly loses time. He's late only if **two** roads are bad on the same day. A write that waits for 2 of 3 disks has the same advantage.

Let x be the share of moments in which a single disk needs longer than t. The group needs longer than t if at least two disks do:

```text
2 of 3:  3x²(1 − x) + x³                      = 0.01   →  x = 0.059   →  p94.1 of one disk
3 of 5:  10x³(1 − x)² + 5x⁴(1 − x) + x⁵       = 0.01   →  x = 0.106   →  p89.4 of one disk
```

The group's slowest 1 % is what one disk does in the slowest 5.9 % of its time. To get milliseconds you need the shape of the disk's times. Here it's a lognormal curve through the two points of the reference table, 0.9 ms at p50 and 12 ms at p99.

```text
$ python3 quorums.py tail
sent to  wait for   p99 of the group = one disk's    p50       p99    simulated p99
      1         1   p99.0                          0.90 ms   12.0 ms      11.9 ms
      2         2   p99.5                          1.65 ms   15.8 ms      15.7 ms
      3         3   p99.7                          2.24 ms   18.4 ms      18.6 ms
      3         2   p94.1                          0.90 ms    5.1 ms       5.1 ms
      5         3   p89.4                          0.90 ms    3.6 ms       3.6 ms
      5         2   p77.8                          0.52 ms    2.1 ms       2.1 ms
```

![A graph. How many writes take longer than a given time, for 2 of 2, 1 of 1, 2 of 3 and 3 of 5 disks. The curves cross the line of 1 in 100 at 15.8, 12.0, 5.1 and 3.6 ms](./figures/tail.svg)
*Figure 15: Where a curve crosses the dashed line is its p99. Two copies that both have to answer are worse than one disk, and with a third copy the time falls to a third. Computed by quorums.py.*

- **It's the spare that helps, not the quorum.** 2 of 2 has a p99 of 15.8 ms and 2 of 3 one of 5.1. The slowest answer is thrown away.
- **When a server fails, the spare is gone.** With C down, a write to our group waits for 2 of 2. Nothing stops, no error appears, and the p99 triples. Size the time limits of your programs for that day.
- **Reads often have no spare either.** Cassandra generally asks only as many copies as the level needs, and one more only if they're late [[5]](#r5). Sending a second question after a short wait is the subject of [Hedged Requests](../../../reliability-performance/resilience-patterns/hedged-requests/README.md).
- **It assumes that disks are slow independently.** If all three flush to the same storage box, they're slow together, and the p99 is back at 12 ms.

The network comes on top, 0.6 ms per round trip. Why a chain of many such waits gets slower and slower is in [Tail Latency](../../../reliability-performance/performance-laws/tail-latency/README.md).

<a id="mo-15"></a>
## `MO-15` A Real QUORUM Read
<!-- Messages |  | What Cassandra's own trace shows when one copy has been emptied -->
In April 2024 an engineer did on purpose what the workmen did with the glass cases. On a cluster of two servers with N = 2 they stored one row, stopped one server, deleted the table's files on it, and started it again. Then they turned on tracing, with which Cassandra 4.0.12 writes down each step of a request, and asked the emptied server [[7]](#r7).

At level `ONE` the answer was this, after 6.9 ms:

```text
cqlsh> select * from test.blah where id = 1;

 id | foo
----+-----

(0 rows)
```

No error and no warning: "there's no such row". Then the same question at level `QUORUM`, which for N = 2 means both copies. The coordinator is the emptied server itself, ending in `.193`. The other one ends in `.91`. This is a selection of the lines, with the columns cut down to the step, the server, and the microseconds that the server had been busy with the request:

```text
cqlsh> consistency quorum;
Consistency level set to QUORUM.
cqlsh> select * from test.blah where id = 1;

 id | foo
----+------
  1 | data

 activity                                                          | source | source_elapsed
 reading digest from /172.31.29.91:7000                            |   .193 |   1757
 Sending READ_REQ message to /172.31.29.91:7000 ...                |   .193 |   2711
 Read 0 live rows and 0 tombstone cells                            |   .193 |   6933
 Read 1 live rows and 0 tombstone cells                            |    .91 |   4286
 READ_RSP message received from /172.31.29.91:7000                 |   .193 |  16152
 Digest mismatch: Mismatch for key DecoratedKey(..., 00000001)     |   .193 |  16942
 Enqueuing full data read to Full(/172.31.29.91:7000, ...)         |   .193 |  18086
 READ_RSP message received from /172.31.29.91:7000                 |   .193 |  23924
 Sending read-repair-mutation to Full(/172.31.47.193:7000, ...)    |   .193 |  49289
 READ_REPAIR_REQ message received from /172.31.47.193:7000         |   .193 |  61552
 Appending to commitlog                                            |   .193 |  61869
 READ_REPAIR_RSP message received from /172.31.47.193:7000         |   .193 |  65300
 Request complete                                                  |   .193 |  67888
```

| Lines | In the town | What it shows |
|---|---|---|
| `reading digest` | Dev reads one note and asks a friend at the other board: "does yours look the same?" | One copy sends the data, the other only a digest. That saves network when they agree. If they don't, a digest can't say which one is newer |
| `Read 0 live rows`, `Read 1 live rows` | nothing in the bakery, note 8 at the school | The empty copy answers as quickly and politely as the full one |
| `Digest mismatch` | "No, mine looks different" | Now the coordinator asks for the whole data and compares the time stamps |
| `read-repair-mutation` | he copies the note | The missing row goes to the copy that lacks it, here to the coordinator itself |
| `READ_REPAIR_RSP`, then `Request complete` | first it hangs, then he goes home | The answer leaves only after the repair is stored |

The 67.9 ms aren't a speed to plan with. The server had just been started, and tracing costs time itself. What counts is the order: **ask, compare, repair, answer**.

Since version 4.0 each table can choose whether a read also repairs, and the default is that it does. A table with `read_repair = 'NONE'` still returns the newest value, but leaves the old copy as it is, and a later read may then get an older value than the one before [[8]](#r8).

<a id="li-16"></a>
## `LI-16` Half-Done Writes
<!-- Limits | What the overlap doesn't give | How a value that was reported as failed comes back -->
Ferran got one board of two and gave up. In a store the same thing is a write with one yes when two were needed. The app shows an error. But A has stored the value, and nobody takes it back. **The error means "unknown", not "no".** Even without a reader the value can spread, because the coordinator may keep a [note for the copies that didn't answer](../hinted-handoff-sloppy-quorums/README.md) and deliver it later.

```mermaid
flowchart TB
    S["18:00 is on A only,<br/>reported as failed.<br/>Reading B and C: 17:00"]
    S --> R["somebody reads<br/>A and B, and repairs"]
    S --> W["the writer<br/>tries again"]
    S --> H["the store itself<br/>catches up C or B"]
    S --> D["the disk of A dies<br/>before any of this"]
    R --> Y["18:00 is on two copies:<br/>every later read finds it"]
    W --> Y
    H --> Y
    D --> G["18:00 never happened"]
```
*Figure 16: A write that was reported as failed can still come true, and nobody has to do anything for it. Once it's on two copies, every later read returns it or something newer.*

Cassandra's error says exactly this. Here is the whole message (the envelope):

```text
$ python3 wire.py
0000  85 00 00 07 00 00 00 00 48 00 00 11 00 00 30 4f  ........H.....0O
0010  70 65 72 61 74 69 6f 6e 20 74 69 6d 65 64 20 6f  peration timed o
0020  75 74 20 2d 20 72 65 63 65 69 76 65 64 20 6f 6e  ut - received on
0030  6c 79 20 31 20 72 65 73 70 6f 6e 73 65 73 2e 00  ly 1 responses..
0040  04 00 00 00 01 00 00 00 02 00 06 53 49 4d 50 4c  ...........SIMPL
0050  45                                               E
bytes 63 to 72: level 4, received 1, needed 2
```

| Bytes | Hex | Meaning |
|---|---|---|
| 0 | `85` | an answer, in version 5 of the protocol |
| 1 to 8 | `00 00 07 00 00 00 00 48` | no flags, question number 7, kind 0 = error, 72 bytes follow |
| 9 to 12 | `00 00 11 00` | code 0x1100, write timeout |
| 13 to 62 | `00 30 4f 70 …` | 48 characters for people |
| 63 to 64 | `00 04` | the level: `QUORUM` |
| 65 to 68 | `00 00 00 01` | **one** yes received |
| 69 to 72 | `00 00 00 02` | **two** were needed |
| 73 to 80 | `00 06 53 49 …` | the word `SIMPLE`: one ordinary write |

Built from the specification [[9]](#r9) and the text in the source code [[10]](#r10), not captured. On the network, version 5 puts it into a frame: 6 bytes in front with the length and a checksum, and 4 bytes of checksum behind.

"Received 1" is the note at the pool. Even "received 0" wouldn't be a no: the yes may be what got lost. A different error, `Unavailable`, is a real refusal. There the coordinator knew beforehand that too few copies were up, and [CAP Theorem](../../fundamental-limits/cap-theorem/README.md#cu-15) sets the two errors side by side.

- **There's no way to take it back.** A message "delete it again" can get lost just like the first one, and the server that would send it may be the one that crashed.
- **Try again, with the same version.** Repeating "18:00, version 8" does no harm, however often it arrives. Repeating "one hour later" does. In Cassandra "the same version" means the same time stamp. A program that simply runs the statement again gets a fresh one, and could overwrite something newer that came in between. Set it once, with `USING TIMESTAMP`, and use it for every try. The property that a repetition does no harm is called [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).
- **Tell people the truth.** "We couldn't save it" is a promise that the value won't appear. "We don't know yet, please check" isn't.

[Exercise 2](#by-25) plays the flat tire.

<a id="li-17"></a>
## `LI-17` Consensus Quorums
<!-- Limits |  | Why finding the newest value isn't the same as deciding on one -->
Ferran and Zita each looked at two boards, and each wrote on two. Both did everything right, and one of the two notes is lost. Overlap lets a reader **find** a value. It doesn't stop a second writer from replacing it, because looking and writing are two steps, and somebody else fits in between. [CAP Theorem](../../fundamental-limits/cap-theorem/README.md) shows where that hurts: two offices that sell the last seat.

Consensus methods such as [Paxos](../../consensus/paxos-multi-paxos/README.md) and [Raft](../../consensus/raft/README.md) use the same majorities, and give the shared copy a memory. It makes a **promise**: "I've voted for period 9, so I take no more orders from period 8."

| | Overlap only | Overlap and promise |
|---|---|---|
| The shared copy | keeps the higher version | refuses everybody older |
| Two writers at once | both hear "done", one value disappears | at most one is chosen, the other one learns it |
| "Add a line to the note" | can lose a line | one entry after the other, in an order that all agree on |
| Needs an election or time limits to go on | no | yes |

In Cassandra a write with `IF`, such as `UPDATE ... SET starts = '18:00' WHERE day = 'thu' IF starts = '17:00'`, runs through Paxos [[30]](#r30). A plain one doesn't, at no level. Which level the reads then need is in [Read Settings in Real Systems](../../consistency-models/linearizability/README.md#us-11).

**Not every pair of quorums has to meet.** In Paxos only the group that elects and the group that stores must overlap. Howard, Malkhi and Spiegelman showed that in 2016 [[11]](#r11). With five servers you could store on 2 and elect with 4, since 2 + 4 > 5. The wait for the disks then falls from 3.6 to 2.1 ms at p99 (table in [Tail Latency](#mo-14)). In return, with two servers down no new leader can be elected. Raft in its usual form keeps majorities for both.

<a id="li-18"></a>
## `LI-18` Changing the Group
<!-- Limits |  | How two correct majorities miss each other while servers are added -->
The proof holds for **one** list of copies. While the list changes, some servers count with the old one and some with the new.

![Two rows. In the first, A and B are written and C, D and E are asked: nobody is in both. In the second, with four servers, A and B are written and B, C and D are asked, so B is in both](./figures/change.svg)
*Figure 17: From three to five in one step, two majorities can miss each other. From three to four they can't. D and E are the added servers.*

| Change | Written on | Read from | Do they meet? |
|---|---|---|---|
| 3 to 5 at once | 2 of A, B, C | 3 of A to E | no: A, B and C, D, E |
| 3 to 4 | 2 of A, B, C | 3 of A to D | always: only one of the four isn't asked |
| 4 to 5, before old entries were copied | 2 of A, B, C, long ago | 3 of A to E | no: A, B and C, D, E |
| 4 to 5, after they were copied to all four | all of A to D | 3 of A to E | always |
| two of three replaced by empty servers | 2 of A, B, C | X and Y | no, see [Monzo](#rc-20) |

So there are two rules. **Add or remove one server at a time**, because then the old and the new majority always share one. A swap in a single step is two changes: if A and B were written and X takes the place of A, a reader of X and C meets neither. And **copy before you count**: a server that joined empty isn't a third copy, it's a hole that answers.

**Copy from whom?** From the server that leaves. If it's dead, one of the others isn't enough, because that one may be the old one. Ask a quorum of the remaining ones and take the highest version. [Break It](#by-24) shows both. Cassandra's manual demands a repair after a dead server was replaced, if it had been down for longer than hints are collected, 3 hours by default [[32]](#r32)[[25]](#r25).

**How a store does it.** A new Cassandra server is **pending** at first. It already gets every new write, and copies the old data meanwhile, but answers no reads. For each pending server that would own the key, the coordinator waits for one yes more than usual [[29]](#r29). Only when the copying is finished does the new server take the place of an old one. This is what Monzo's setting switched off.

In Cassandra the second rule is a command. After raising the replication factor, the manual asks for a full repair (`nodetool repair -full`). Until it's done, it warns, some programs may be told that data doesn't exist [[15]](#r15). The level `QUORUM` protects you in this time only if the count works out: entries on 2 copies and 3 of 5 asked don't meet, entries on 2 copies and 3 of 4 asked do. The table is counted out, and nobody has tried the order on a real cluster for this page.

Raft needs one more rule, about terms, before a change of its list is safe. It's in [Raft](../../consensus/raft/README.md#op-23).

<a id="va-19"></a>
## `VA-19` Weighted, Grid & Witness Quorums
<!-- Variants | Other groups that always meet | Unequal votes, rows with columns, and voters without data -->
"More than half" is the simplest rule under which two groups always meet. It isn't the only one. Any rule will do under which each reading group touches each writing group.

![Two grids of nine servers. The read asks A, E and F, one of each column. The write goes to B, E and H, a full column, and to D and I. E is in both](./figures/grid.svg)
*Figure 18: A full column crosses every row of picks that takes one of each column.*

```text
$ python3 quorums.py shapes
shape                    asked to read / write   reads stop   writes stop
votes 2+1+1, r=2, w=3            1 / 2              2.0e-04       1.0e-02
majority of 3                    2 / 2              3.0e-04       3.0e-04
grid of 3 x 3                    3 / 5              3.0e-06       2.9e-05
majority of 9                    5 / 5              1.2e-08       1.2e-08
```

- **Weighted votes** give a strong or near server more to say. With votes 2, 1 and 1, the strong one alone answers reads. A read stops only if the strong one is down and one of the others as well, 0.01 · (1 − 0.99²) = 2.0 × 10⁻⁴. In return, without the strong one no write works. The example is from Gifford's paper [[1]](#r1).
- **Grid** (Cheung and others, 1990 [[12]](#r12)): with 100 servers a read asks 10 and a write 10 + 9 = 19, where a majority would be 51. That spreads the load. It doesn't make the group safer: with nine servers the grid stops far more often than five of nine.
- **Witness**: a server that votes and doesn't serve the data. It makes a third place cheap. Spanner, Google's database, uses witnesses across regions [[13]](#r13). MongoDB calls its voter without data an arbiter, and since version 5.3 it refuses a second one by default: with several, a majority of votes no longer means a majority of copies [[20]](#r20).

<a id="rc-20"></a>
## `RC-20` Monzo, 2019
<!-- Real Cases | What happened to others | How six empty servers made a bank forget its own data -->
**What people saw.** On July 29, 2019, some customers of the British bank Monzo couldn't log in, pay or withdraw money, or see their correct balance. Everything here is from the bank's own report [[3]](#r3).

**What happened inside.** Monzo kept its data in one Cassandra cluster of 21 servers, with three copies of everything, and used a quorum for all reads and writes. To prepare for growth, the team added six servers.

| Time (BST) | What happened |
|---|---|
| 13:10 | Six servers join. The numbers of the database look normal |
| 13:14 | An alarm: a small share of card payments fails |
| 13:24 | The team considers the new servers as the cause, and discounts it: no more errors than before |
| 13:48 | The service for settings answers "not found" for a key that must exist |
| 14:13 | An answer is traced to one of the new servers |
| 14:18 | They begin to remove the new servers, 8 to 10 minutes each |
| 15:08 | The last one is out. For most customers the app works again |
| 15:08 to 23:00 | The data written in between is repaired from stored events and by comparisons. At 23:00 the bank confirms that everybody can use their account again |

**The cause was one setting.** The team believed that with `auto_bootstrap: false` new servers would join and wait until told to copy their share. In fact they took over their share at once, without the data, and answered questions about it. The default, `true`, copies first and leaves the reading to the old servers until that's done. It had been switched off the year before, so that a failed server could be restored from a backup.

**Why the quorum didn't help.** How many keys got how many empty owners? If any three of the 27 servers are equally likely to own a key, it's a matter of counting (**calc**, not from the report):

![Four groups of three servers. 45.5 percent of the keys have three full copies, 43.1 percent have one empty one, 10.8 percent have two empty ones, 0.7 percent have three](./figures/monzo.svg)
*Figure 19: One empty copy does no harm. With two, one pair of three knows nothing, and calls it "not found". Computed by monzo.py.*

```text
$ python3 monzo.py
empty servers    keys with 0, 1, 2, 3 empty owners      2 or 3    a read of 2 finds only empty ones
1 formula       86.4%     13.6%      0.0%      0.0%         0.0%         0.0%
1 ring          86.5%     13.6%      0.0%      0.0%         0.0%         0.0%
2 formula       75.1%     23.7%      1.2%      0.0%         1.2%         0.4%
2 ring          75.1%     23.8%      1.1%      0.0%         1.1%         0.4%
6 formula       45.5%     43.1%     10.8%      0.7%        11.5%         4.3%
6 ring          45.3%     43.2%     10.8%      0.7%        11.5%         4.3%
```

By hand, for two empty owners: 15 pairs of new servers times 21 old ones, out of 2,925 groups of three, is 315 / 2,925 = 10.8 %. With the 20 groups of three new ones it's 11.5 %. If a read picks two owners at random, 4.3 % of the reads meet only empty ones. The row "ring" checks the count on a model of Cassandra's way to place keys.

**Why the test didn't show it.** Monzo had tried the change before, with **one** new server. Look at the first two rows: 13.6 % of the keys got an empty owner, and not a single one got two. The report explains it the same way: with one new server, the other two still agree.

**What was changed.** The setting was corrected, and the steps for such work were written down. The report also announces more: alarms for a jump in "row not found", and several small clusters instead of one large one.

**Which rule would have prevented it**: copy before you count, and one at a time. And measure "not found". To the database, every one of these requests was a success.

Two of the three boards were new, and nobody had copied the notes onto them.

<a id="rc-21"></a>
## `RC-21` Elasticsearch, 2012 to 2019
<!-- Real Cases |  | What happens if the shared server says yes to both sides -->
**What people saw.** Elasticsearch is a store for searching texts. One of its servers, the master, decides who keeps what. In December 2012 a user showed how to get two masters in a cluster of three [[21]](#r21). Others reported the same from real clusters, one of them up to three or four times a week [[4]](#r4).

**What happened inside.** The operator types the size of the majority into a setting, `minimum_master_nodes`. For three servers that's 2. The user cut only the line between servers 2 and 3. Server 1 could still talk to both.

![Three servers in a row. Node 1 in the middle follows node 2 and node 3. Both call themselves master, and each sees node 1](./figures/split.svg)
*Figure 20: 2 + 2 is more than 3, and the two groups do overlap, in node 1. It just said yes twice. After the description in the report.*

Server 2 was the master and stayed it, because it still saw server 1. Server 3 had lost its master, held an election, and won, because it saw server 1 too. Each counted two of three. **The overlap was there, and it didn't help, because the shared server remembered no promise.** In Raft each vote belongs to a numbered term. Server 1 could give its vote to server 3 only for a newer term, and from then on it would refuse the orders of server 2. So only one of them could get anything confirmed.

**What it cost.** In June 2014 Kyle Kingsbury tested version 1.1.0 with such cuts, five servers and the setting at 3. In a run that he calls typical, 645 of 1,961 writes had been confirmed and were gone at the end [[4]](#r4).

**What was changed.** Version 1.4 repaired this case [[22]](#r22). In April 2015 Kingsbury wrote under the report that partial cuts could still lead to two masters and lost data [[21]](#r21). Version 7.0 of 2019 replaced the whole part. The setting is gone, since the system couldn't notice a wrong value, and people easily forgot to adjust it when they added servers. Now the cluster keeps the list of voters by itself [[23]](#r23).

**Which rule would have prevented it**: a majority that elects needs voters who remember. Zita and Ferran both asked the school's caretaker whether they're in charge, and he nodded twice.

<a id="rc-22"></a>
## `RC-22` Amazon Aurora, 2017
<!-- Real Cases |  | A design that works: six copies, and a building may burn -->
**The problem.** Aurora is a database whose storage runs on many servers in three zones. Its engineers wrote in 2017 that 2 of 3 isn't enough for them [[14]](#r14). In a large fleet, some disk or server is always broken. If a zone then fails as well, some groups have lost two copies, and the one that's left can't tell whether it's up to date.

![Aerial photo of a flat landscape near a town with roads and dozens of long, low buildings with white roofs](./figures/ashburn.jpg)
*Figure 21: Data centers in Ashburn, Virginia. A zone consists of one or more buildings like these. Photo: Theodore Christopher, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Data_centers_in_Ashburn.jpg). Scaled down.*

**The decision.** Six copies, two in each zone, W = 4 and R = 3. Both conditions hold: 4 + 3 > 6, and 4 is more than half of 6.

![Two groups of six copies in three zones. After zone 3 fails, four copies are left, and writes and reads go on. After one more fails, three are left, and only reads work](./figures/aurora.svg)
*Figure 22: Losing a zone stops nothing. Losing a zone and one more copy stops the writes, but the data can still be read, and new copies can be made from it.*

**What holds it up is the speed of the repair.** The data is cut into pieces of 10 GB, and each piece has its own group of six. Over a link of 10 gigabits a second a lost copy is replaced in about 10 seconds: 80 gigabits by 10 is 8 s, and a little on top. To lose even the three that are needed for reading, and with them the means to make new copies, two copies of the same piece in the other zones have to fail within the same 10 seconds while a zone is down.

**And then they avoid the reading quorum.** A read that asks three copies costs three times the work. Aurora has only one server at a time that writes, and that one keeps a list of which copy has what. So it asks a single copy that it knows to be up to date [[24]](#r24). The three of six are needed when that list is lost, for example after a crash.

Ferran keeps a sheet of paper at home on which he ticks off the boards. As long as he has it, he can send you to the right one.

# Build your own
Three notice boards in about 110 lines of Python, without installing anything. Save the files as `step1.py`, `step2.py` and so on in one folder, because the later ones use the earlier ones. Then open a terminal in that folder and type the line behind the `$`, for example `python3 step1.py`.

<a id="by-23"></a>
## `BY-23` Three Copies
<!-- Build Your Own | A store with N, W and R | Count the pairs, add time, add repair, then try to break it -->
**Step 1: count.** Which readers miss the note? The program tries all ways to write on some boards and look at some others.

```python
# Step 1: Ferran changes some of three boards, a parent looks at some. Who misses the new note?
from itertools import combinations

BOARDS = ["pool", "school", "bakery"]

def missed(boards, written, looked):
    """All pairs (boards with the new note, boards the parent looks at) without a common board."""
    return [(w, r) for w in combinations(boards, written) for r in combinations(boards, looked)
            if not set(w) & set(r)]

if __name__ == "__main__":
    print("written  looked at  they miss each other in")
    for w, r in [(2, 1), (2, 2), (1, 2), (1, 3), (3, 1)]:
        bad = missed(BOARDS, w, r)
        every = len(list(combinations(BOARDS, w))) * len(list(combinations(BOARDS, r)))
        example = f"   new: {' + '.join(bad[0][0])}, seen: {' + '.join(bad[0][1])}" if bad else ""
        print(f"{w:7} {r:10}  {len(bad)} of {every} cases{example}")
        assert bool(bad) == (w + r <= len(BOARDS))      # the rule: they always meet if w + r > n
```

```text
$ python3 step1.py
written  looked at  they miss each other in
      2          1  3 of 9 cases   new: pool + school, seen: bakery
      2          2  0 of 9 cases
      1          2  3 of 9 cases   new: pool, seen: school + bakery
      1          3  0 of 3 cases
      3          1  0 of 3 cases
```

The `assert` in the last line is the rule of this page. It holds for all five rows. In the first row you find Ulla: written at the pool and the school, looked at in the bakery.

**Step 2: time.** The boards become servers. A copy keeps each note together with the moment from which it's safe.

```python
# Step 2: the boards are three servers now. All times in ms. A server that's closed doesn't answer.
WAY, STORE = 0.3, 0.9                       # one way through the network, and to store something safely

class Copy:
    def __init__(self, name, number=7, words="17:00", closed=(0, 0)):
        self.name, self.closed = name, closed
        self.notes = [(-1, number, words)]                       # (stored at, number, words)

    def is_open(self, t):
        return not self.closed[0] <= t < self.closed[1]

    def put(self, t, number, words):
        """Store a note that arrives at t. Returns when it's safe, or None if nobody is there."""
        if not self.is_open(t):
            return None
        self.notes.append((t + STORE, number, words))
        return t + STORE

    def see(self, t):
        """The note with the highest number that is stored at t."""
        return max((n, w) for stored, n, w in self.notes if stored <= t) if self.is_open(t) else None

def write(copies, t, number, words, need):
    """Send to all copies at once. Done with the yes number `need`, None if there are too few."""
    stored = [c.put(t + WAY, number, words) for c in copies]
    yes = sorted(s + WAY for s in stored if s is not None)
    return yes[need - 1] if len(yes) >= need else None

def ask(copies, t):
    """Ask these copies. Returns the time of the last answer and all answers."""
    return t + 2 * WAY, [(c, c.see(t + WAY)) for c in copies]

def three():
    return Copy("A"), Copy("B"), Copy("C", closed=(0, 60_000))   # C, the bakery, is closed for a minute

if __name__ == "__main__":
    a, b, c = three()
    print(f"Ferran's note 8 is done at {write([a, b, c], 0, 8, '18:00', need=2):.1f} ms")
    for who, asked in [("Ulla", [c]), ("Dev", [b, c])]:
        t, answers = ask(asked, 60_000)                          # a minute later, C is open again
        print(f"{who:5} asks {' + '.join(x.name for x in asked):6}", *(f"{x.name} has {n}: {w}." for x, (n, w) in answers),
              f"Believes {max(answer for _, answer in answers)[1]}")
```

```text
$ python3 step2.py
Ferran's note 8 is done at 1.5 ms
Ulla  asks C      C has 7: 17:00. Believes 17:00
Dev   asks B + C  B has 8: 18:00. C has 7: 17:00. Believes 18:00
```

What's new: `write` returns the time of the yes number `need`, and `None` if there are too few. That isn't a failure of the write. It means that nobody knows.

**Step 3: repair.** Dev's walk back to the bakery is four lines.

```python
# Step 3: whoever sees an old note and a new one hangs up a copy of the new one before going on.
from step2 import WAY, ask, three, write

def read(copies, t):
    """Ask, take the highest number, repair the copies that are behind. Returns (done, note, repaired)."""
    t, answers = ask(copies, t)
    newest = max(note for _, note in answers)
    behind = [c for c, note in answers if note != newest]
    done = write(behind, t, *newest, need=len(behind)) if behind else t
    return done, newest, [c.name for c in behind]

if __name__ == "__main__":
    a, b, c = three()
    write([a, b, c], 0, 8, "18:00", need=2)
    start = 60_000                                               # C is back, with note 7
    for who, asked in [("Dev", [b, c]), ("Ulla", [c]), ("Dev again", [b, c])]:
        done, (number, words), repaired = read(asked, start)
        print(f"{who:9} asks {' + '.join(x.name for x in asked):5}  note {number}: {words}, after {done - start:.1f} ms",
              f" repaired: {', '.join(repaired) or 'nothing'}")
        start += 1000
    assert a.see(start) == b.see(start) == c.see(start) == (8, "18:00")
```

```text
$ python3 step3.py
Dev       asks B + C  note 8: 18:00, after 2.1 ms  repaired: C
Ulla      asks C      note 8: 18:00, after 0.6 ms  repaired: nothing
Dev again asks B + C  note 8: 18:00, after 0.6 ms  repaired: nothing
```

These are the 2.1 ms of the slow motion. After that even Ulla, who still asks only one copy, gets the right time. She was lucky that Dev came by first.

**Step 4: try to break the rule.** Now each message takes a random time, and one copy in ten is closed. The read starts in the very moment in which the write is done.

```python
# Step 4: try to break the rule. 20,000 writes with random delays and random closed servers for each W and R.
import random
from step2 import Copy, STORE

def story(rnd, w, r):
    """One write, then one read that starts right after it. True: old note, False: new one, None: no answer."""
    way = lambda: rnd.expovariate(1 / 0.3)                       # mean 0.3 ms, now and then far more
    copies = [Copy(name) for name in "ABC"]
    stored = {}
    for c in copies:
        if rnd.random() < 0.9:                                   # one copy in ten is closed for the write
            stored[c.name] = c.put(way(), 8, "18:00")
    yes = sorted(s + way() for s in stored.values())
    if len(yes) < w:
        return None                                              # too few yes: Ferran promises nothing
    done = yes[w - 1]
    awake = [c for c in copies if rnd.random() < 0.9]            # and one in ten is closed for the read
    if len(awake) < r:
        return None
    return max(c.see(done + way()) for c in rnd.sample(awake, r)) != (8, "18:00")

if __name__ == "__main__":
    print(" W  R  W+R>3   no answer   old note although the write was done")
    for w, r in [(1, 1), (2, 1), (1, 2), (2, 2), (3, 1), (1, 3)]:
        rnd = random.Random(1)
        results = [story(rnd, w, r) for _ in range(20_000)]
        old = results.count(True) / (len(results) - results.count(None))
        print(f"{w:2} {r:2}  {'yes' if w + r > 3 else 'no':5} {results.count(None) / len(results):10.1%} {old:12.1%}")
        assert (old == 0) == (w + r > 3)
```

```text
$ python3 step4.py
 W  R  W+R>3   no answer   old note although the write was done
 1  1  no          0.2%        25.8%
 2  1  no          2.8%        13.4%
 1  2  no          2.8%         5.0%
 2  2  yes         5.6%         0.0%
 3  1  yes        27.4%         0.0%
 1  3  yes        27.5%         0.0%
```

- **The three rows with "yes" have no old answer in 20,000 tries each.** That's no proof, the proof is in [R + W > N](#ov-06). But a mistake in the program would show here.
- **The price stands in the column before it.** 3 and 1 can't answer in more than a quarter of the cases: a write to all three works with 0.9³ = 72.9 %.
- **2 and 1 is what Ulla did.** About one answer in seven or eight is old, when the reader comes right after the writer.

<a id="by-24"></a>
## `BY-24` Break It
<!-- Build Your Own |  | New, empty copies, as in Monzo's cluster -->
Now the glass cases. A new copy starts with version 0 and nothing in it, and it answers like any other.

```python
# Break it: new glass cases. A new copy is empty, answers at once, and counts like any other.
from itertools import combinations
from step2 import Copy

def new(name):
    return Copy(name, 0, "nothing here")

def show(title, copies):
    print(title)
    for pair in combinations(copies, 2):
        number, words = max(c.see(0) for c in pair)
        verdict = "" if number == 8 else "   <-- wrong"
        print("   ", " + ".join(f"{c.name}({c.see(0)[0] or '-'})" for c in pair), "->", words + verdict)

A, B, C = Copy("A", 8, "18:00"), Copy("B", 8, "18:00"), Copy("C", 8, "18:00")
C_old = Copy("C", 7, "17:00")
show("Two of three replaced by empty ones", [A, new("X"), new("Y")])
show("One replaced, the note was on all three", [A, new("X"), C])
show("One replaced, the note was on A and B only", [A, new("X"), C_old])
show("The same, but X was filled from C", [A, Copy("X", *C_old.see(0)), C_old])
show("The same, but X got the higher of A and C", [A, Copy("X", *max(A.see(0), C_old.see(0))), C_old])
```

```text
$ python3 break1.py
Two of three replaced by empty ones
    A(8) + X(-) -> 18:00
    A(8) + Y(-) -> 18:00
    X(-) + Y(-) -> nothing here   <-- wrong
One replaced, the note was on all three
    A(8) + X(-) -> 18:00
    A(8) + C(8) -> 18:00
    X(-) + C(8) -> 18:00
One replaced, the note was on A and B only
    A(8) + X(-) -> 18:00
    A(8) + C(7) -> 18:00
    X(-) + C(7) -> 17:00   <-- wrong
The same, but X was filled from C
    A(8) + X(7) -> 18:00
    A(8) + C(7) -> 18:00
    X(7) + C(7) -> 17:00   <-- wrong
The same, but X got the higher of A and C
    A(8) + X(8) -> 18:00
    A(8) + C(7) -> 18:00
    X(8) + C(7) -> 18:00
```

The first block is Dev's Wednesday. It's also the afternoon of the bank [Monzo](#rc-20), whose six new servers were empty. The second is the bank's test before it: one new server, and nothing to see. The third is the trap behind it. **One at a time isn't enough if the note hung on two boards only.** One of the two is replaced, the third one never had it, and the pair of both gives the old time. The fourth shows that copying alone isn't enough either: whoever fills X from C fills it with the old note. In the last one X got the higher of both, and every pair is right.

If all copies are equal, which is what a repair achieves, you can replace one. Fill it before you replace the next. Otherwise two are empty, and you're back in the first block, however many days lie between.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Five tasks, from easy to hard, with answers -->
**1.** There are five boards, and Ferran writes on two. How many does a parent have to look at? Think first, then change step 1.

<details><summary>Answer</summary>

Four, because 2 + 4 > 5. With three there are 10 of 100 cases in which they miss each other.

```python
# Exercise 1: five boards. Ferran writes on two. How many must a parent look at?
from step1 import missed

FIVE = ["pool", "school", "bakery", "library", "gym"]
for looked in range(1, 6):
    print(f"written 2, looked at {looked}: {len(missed(FIVE, 2, looked)):2} cases without a common board")
```

```text
$ python3 ex1.py
written 2, looked at 1: 30 cases without a common board
written 2, looked at 2: 30 cases without a common board
written 2, looked at 3: 10 cases without a common board
written 2, looked at 4:  0 cases without a common board
written 2, looked at 5:  0 cases without a common board
```

</details>

**2.** Ferran only gets to the pool (A). Then he has a flat tire, and tells everybody that the change didn't work. Later three parents look, one after the other: the first at school and bakery (B, C), the second at pool and school (A, B), the third at school and bakery again. Each of them hangs up copies as Dev does. What do they read?

<details><summary>Answer</summary>

```python
# Exercise 2: Ferran's bicycle breaks down after the first board. He tells everybody that it didn't work.
from step2 import Copy, write
from step3 import read

a, b, c = Copy("A"), Copy("B", closed=(0, 60_000)), Copy("C", closed=(0, 60_000))
done = write([a, b, c], 0, 8, "18:00", need=2)
print("write:", "done" if done else "not enough answers, reported as failed")
t = 60_000
for asked in [(b, c), (a, b), (b, c)]:
    _, (number, words), repaired = read(asked, t)
    print(f"{asked[0].name} + {asked[1].name}: note {number}, {words}. repaired: {', '.join(repaired) or 'nothing'}")
    t += 1000
```

```text
$ python3 ex2.py
write: not enough answers, reported as failed
B + C: note 7, 17:00. repaired: nothing
A + B: note 8, 18:00. repaired: B
B + C: note 8, 18:00. repaired: C
```

The first and the third ask the same two boards and get different answers, although nobody wrote anything in between. The second parent finished Ferran's write for him.

</details>

**3.** Ferran and Zita both read note 8 and add a line. Both write with W = 2, and both writes are done. What does the board say?

<details><summary>Answer</summary>

```python
# Exercise 3: two coaches. Each looks at two boards, adds something to the note, and writes on two.
from step2 import Copy, write
from step3 import read

def plan(names):
    a, b, c = Copy("A", 8, "18:00"), Copy("B", 8, "18:00"), Copy("C", 8, "18:00")
    _, (number, words), _ = read([a, b], 0)                      # Ferran looks
    _, (number2, words2), _ = read([b, c], 0)                    # Zita looks, before he has written
    done = [write([a, b, c], 1, number + 1, words + names[0], need=2),
            write([a, b, c], 1, number2 + 1, words2 + names[1], need=2)]
    return done, {read(pair, 100)[1] for pair in [(a, b), (a, c), (b, c)]}

done, seen = plan([" bring fins", " in lane 4"])
print("both writes done:", all(done), "  every reader sees:", seen)
```

```text
$ python3 ex3.py
both writes done: True   every reader sees: {(9, '18:00 in lane 4')}
```

All readers agree, and Ferran's fins are gone. The numbers are equal, so `max` compares the texts, and "in" comes after "bring". Cassandra decides a tie in the same manner, by the larger value. No R and no W helps here, not even 3 and 3: both had looked before either of them wrote. It takes a leader or a write with a condition, see [Consensus Quorums](#li-17).

</details>

**4.** Five servers, each down 1 % of the time, in zones that are each down 0.1 % of the time. Compare 3 + 2 with 2 + 2 + 1.

<details><summary>Answer</summary>

```python
# Exercise 4: is "at least three of five" better in two buildings or in three? Try all 2^k combinations.
from itertools import product

def stops(zones, node=0.01, zone=0.001):
    """Probability that no majority is left. zones = number of voters in each building."""
    voters = [z for z, count in enumerate(zones) for _ in range(count)]
    total = 0.0
    for z_up in product([True, False], repeat=len(zones)):
        for v_up in product([True, False], repeat=len(voters)):
            alive = sum(up and z_up[z] for up, z in zip(v_up, voters))
            if alive <= len(voters) // 2:
                p = 1.0
                for up in z_up:
                    p *= 1 - zone if up else zone
                for up in v_up:
                    p *= 1 - node if up else node
                total += p
    return total

if __name__ == "__main__":
    for zones in [(3,), (1, 1, 1), (5,), (3, 2), (2, 2, 1), (3, 2, 2), (1, 1, 1, 1, 1)]:
        p = stops(zones)
        print(f"{' + '.join(map(str, zones)):18} stops {p:.2e} of the time = {p * 525_960:5.1f} minutes a year")
```

```text
$ python3 ex4.py
3                  stops 1.30e-03 of the time = 682.5 minutes a year
1 + 1 + 1          stops 3.60e-04 of the time = 189.2 minutes a year
5                  stops 1.01e-03 of the time = 531.1 minutes a year
3 + 2              stops 1.04e-03 of the time = 546.7 minutes a year
2 + 2 + 1          stops 7.27e-05 of the time =  38.2 minutes a year
3 + 2 + 2          stops 4.46e-05 of the time =  23.5 minutes a year
1 + 1 + 1 + 1 + 1  stops 1.31e-05 of the time =   6.9 minutes a year
```

By hand for "5": the zone is down with 0.001, and otherwise three or more servers with 0.00000985, together 1.01 × 10⁻³. The zone decides everything. With 3 + 2 it's the large zone with 0.001, plus the small one with 0.001 · (1 − 0.99³) = 0.00003, plus the servers alone: 1.04 × 10⁻³.

</details>

**5.** You have six copies, two in each of three zones. Writes shall go on when a zone fails, and reads even if a zone and one more copy fail. Which W and R are possible?

<details><summary>Answer</summary>

After a zone four copies are left, so W is at most 4. After a zone and one more three are left, so R is at most 3. And the sum has to be more than 6.

```python
# Exercise 5: six copies, two in each of three zones. Writes must survive a zone, reads a zone and one more.
N = 6
for w in range(1, N + 1):
    for r in range(1, N + 1):
        meets = r + w > N and 2 * w > N
        survives = N - 2 >= w and N - 3 >= r
        if meets and survives:
            print(f"W = {w}, R = {r}")
```

```text
$ python3 ex5.py
W = 4, R = 3
```

There's only this one, and it's Aurora's.

</details>

The page's other programs print its tables: `quorums.py` with `choices`, `down`, `tail` or `shapes` behind it, `monzo.py` and `wire.py`.

# Reference
To look something up: common mistakes, the words, and where every number comes from.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference |  | Eight sentences that sound right -->
| What people say | What's true |
|---|---|
| "With `QUORUM` I always read the newest value" | You read the highest version among the answers. That's the newest finished write if both sides use a quorum, no copy has lost data, and the versions follow the order of the writes. With stamps from clocks they may not. A write under way, or one that failed halfway, may show or not |
| "The majority of the answers is right" | One new answer among two old ones is right. The version decides, not the number of votes |
| "The write failed, so the old value stands" | It may be on one copy, and the next read can spread it |
| "R + W > N is all I need" | Two writers also need 2 W > N, and a read followed by a write needs consensus |
| "Four servers are safer than three" | Both survive one failure, and four have more that can fail |
| "A copy that doesn't have the data says so" | It says "not found", and that counts as an answer |
| "The slowest server sets the pace" | Only if there's no spare. 2 of 3 throws the slowest answer away |
| "Seven servers in one building are safer than three in three" | One power cut stops seven. The zone's 0.1 % is more than the servers' part |

<a id="rf-27"></a>
## `RF-27` Glossary
<!-- Reference |  | The words of this page with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Acknowledgment | a copy's "I have it, safely" | the note hangs, pinned at four corners |
| Coordinator | the server that asks the copies and counts | the friend who does the walking for you |
| Digest | a short fingerprint of a value | "does your note look like mine?" |
| Majority | more than half | two of three boards |
| N, W, R | copies, yes needed for a write, answers needed for a read | boards, boards changed, boards looked at |
| Promise | a voter's word to refuse everybody older | "I've already voted for Zita" |
| Quorum | a group that's large enough to decide | enough members in the room for a vote |
| Read repair | the reader brings an old copy up to date | Dev hangs a copy in the bakery |
| Sloppy quorum | a quorum that counts stand-ins | the note hangs at the hairdresser's, because the bakery was shut |
| Split brain | two leaders at once | two coaches, two timetables |
| Tail latency | the time of the slowest few requests | the day on which two roads are blocked |
| Witness | votes, but doesn't serve the data | a notary who signs and doesn't own the house |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Gifford, "Weighted Voting for Replicated Data", *SOSP* 1979 [link](https://pages.cs.wisc.edu/~remzi/Classes/739/Spring2004/Papers/p150-gifford.pdf) | `read` |
| <a id="r2"></a>2 | DeCandia et al., "Dynamo: Amazon's Highly Available Key-value Store", *SOSP* 2007 [link](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) | `read` |
| <a id="r3"></a>3 | Monzo, "We had issues with Monzo on 29th July. Here's what happened, and what we did to fix it", 2019 [link](https://monzo.com/blog/2019/09/08/why-monzo-wasnt-working-on-july-29th) | `read` |
| <a id="r4"></a>4 | Kingsbury, "Jepsen: Elasticsearch", June 2014, version 1.1.0 [link](https://aphyr.com/posts/317-jepsen-elasticsearch) | `read` |
| <a id="r5"></a>5 | Apache Cassandra 5.0 documentation, "Dynamo" [link](https://cassandra.apache.org/doc/5.0/cassandra/architecture/dynamo.html) | `read` |
| <a id="r6"></a>6 | etcd 3.6 documentation, "Frequently Asked Questions" [link](https://etcd.io/docs/v3.6/faq/) | `read` |
| <a id="r7"></a>7 | rustyrazorblade, trace of a read repair with Cassandra 4.0.12, April 2024 [link](https://gist.github.com/rustyrazorblade/2afb78bb092f0202dd8e2413fbb44e47) | `read` |
| <a id="r8"></a>8 | Apache Cassandra 5.0 documentation, "Read repair" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/read_repair.html) | `read` |
| <a id="r9"></a>9 | Apache Cassandra 5.0.6, `native_protocol_v5.spec` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/doc/native_protocol_v5.spec) | `read` |
| <a id="r10"></a>10 | Apache Cassandra 5.0.6, `RequestTimeoutException.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/exceptions/RequestTimeoutException.java) | `read` |
| <a id="r11"></a>11 | Howard, Malkhi, Spiegelman, "Flexible Paxos: Quorum intersection revisited", 2016 [link](https://arxiv.org/abs/1608.06696) | `read` |
| <a id="r12"></a>12 | Cheung, Ammar, Ahamad, "The Grid Protocol: A High Performance Scheme for Maintaining Replicated Data", *ICDE* 1990 [link](https://doi.org/10.1109/icde.1990.113497) | `lit` |
| <a id="r13"></a>13 | Google Cloud, "Spanner: Replication" [link](https://cloud.google.com/spanner/docs/replication) | `read` |
| <a id="r14"></a>14 | Verbitski et al., "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases", *SIGMOD* 2017 [link](https://pages.cs.wisc.edu/~yxy/cs764-f20/papers/aurora-sigmod-17.pdf) | `read` |
| <a id="r15"></a>15 | Apache Cassandra 5.0 documentation, "Frequently Asked Questions" [link](https://cassandra.apache.org/doc/5.0/cassandra/overview/faq/index.html) | `read` |
| <a id="r16"></a>16 | DataStax Java Driver 4.17, "Reference configuration" [link](https://docs.datastax.com/en/developer/java-driver/4.17/manual/core/configuration/reference/index.html) | `read` |
| <a id="r17"></a>17 | Riak KV documentation, "Replication Properties" [link](https://docs.riak.com/riak/kv/latest/developing/app-guide/replication-properties/index.html) | `read` |
| <a id="r18"></a>18 | MongoDB documentation, "Write Concern" [link](https://www.mongodb.com/docs/manual/reference/write-concern/) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17 documentation, "Replication", `synchronous_standby_names` [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r20"></a>20 | MongoDB documentation, "Replica Set Arbiter" [link](https://www.mongodb.com/docs/manual/core/replica-set-arbiter/) | `read` |
| <a id="r21"></a>21 | Elasticsearch issue 2488, "minimum_master_nodes does not prevent split-brain if splits are intersecting", 2012 to 2015 [link](https://github.com/elastic/elasticsearch/issues/2488) | `read` |
| <a id="r22"></a>22 | Elastic, "Elasticsearch Resiliency Status" [link](https://www.elastic.co/guide/en/elasticsearch/resiliency/current/index.html) | `read` |
| <a id="r23"></a>23 | Elastic, "A New Era for Cluster Coordination in Elasticsearch", 2019 [link](https://www.elastic.co/blog/a-new-era-for-cluster-coordination-in-elasticsearch) | `read` |
| <a id="r24"></a>24 | Verbitski et al., "Amazon Aurora: On Avoiding Distributed Consensus for I/Os, Commits, and Membership Changes", *SIGMOD* 2018 [link](https://pages.cs.wisc.edu/~yxy/cs764-f20/papers/aurora-sigmod-18.pdf) | `read` |
| <a id="r25"></a>25 | Apache Cassandra 5.0.6, `cassandra.yaml` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/conf/cassandra.yaml) | `read` |
| <a id="r26"></a>26 | Apache Cassandra 5.0 documentation, "Tombstones" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/compaction/tombstones.html) | `read` |
| <a id="r27"></a>27 | Apache Cassandra 5.0 documentation, "Repair" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/repair.html) | `read` |
| <a id="r28"></a>28 | MongoDB documentation, "Read Concern local" [link](https://www.mongodb.com/docs/manual/reference/read-concern-local/) | `read` |
| <a id="r29"></a>29 | Apache Cassandra 5.0.6, `ConsistencyLevel.java`, `blockForWrite` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/db/ConsistencyLevel.java) | `read` |
| <a id="r30"></a>30 | Apache Cassandra 5.0 documentation, "Data Manipulation" [link](https://cassandra.apache.org/doc/5.0/cassandra/developing/cql/dml.html) | `read` |
| <a id="r31"></a>31 | Apache Cassandra 5.0.6, `SimpleSnitch.java`, the default in `cassandra.yaml` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/locator/SimpleSnitch.java) | `read` |
| <a id="r32"></a>32 | Apache Cassandra 5.0 documentation, "Adding, replacing, moving and removing nodes" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/topo_changes.html) | `read` |
