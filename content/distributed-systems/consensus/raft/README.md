<!-- AD-08.33 | deep | L -->
# Raft
`AD-08.33` [Distributed Systems](../../README.md) › Coordination › Consensus · about 92 minutes

Raft lets several computers keep the same list, line by line, even when some of them crash or can't reach each other. It sits under the systems that thousands of other programs depend on, and when it stops, they stop. After this page you can follow one entry through a crash, say what each server must write down before it answers, set the timeouts of a real cluster, and build a small Raft yourself.

**Needs**: [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md), [Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md). **Leads to**: [State Machine Replication](../state-machine-replication/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../../coordination-services/coordination-stores/README.md), [Broker Metadata Quorum (KRaft)](../../log-internals/broker-metadata-quorum/README.md), [TLA+ & Model Checking](../../proving-a-design/tla-plus-model-checking/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Five Cash Books</a></td><td>Why one careful treasurer isn't enough</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Three of Five</a></td><td>Why three books are enough to never lose a line</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Silent Treasurer</a></td><td>What happens to a line when the leader falls silent in the middle of it</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Cash Books to Servers</a></td><td>Which part of a computer system is the book, the call and the vote</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Parts -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Parts</h3>
    <h8>Who does what</h8></td>
    <td nowrap><code>PT-05</code></td><td><a href="#pt-05">Leader, Follower & Candidate</a></td><td>The three roles of a server, and what moves it from one to the next</td></tr>
    <tr><td nowrap><code>PT-06</code></td><td><a href="#pt-06">Replicated Log</a></td><td>What an entry is, when it's committed, and when it's carried out</td></tr>
    <!-- The Normal Way -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Normal Way</h3></td>
    <td nowrap><code>FL-07</code></td><td><a href="#fl-07">Entry Commit Timeline</a></td><td>From the command's arrival to the answer, with every wait</td></tr>
    <tr><td nowrap><code>FL-08</code></td><td><a href="#fl-08">Leader Election</a></td><td>How five servers find a new leader, and the two rules that keep it honest</td></tr>
    <!-- In Use -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>In Use</h3>
    <h8>Choose and run it</h8></td>
    <td nowrap><code>US-09</code></td><td><a href="#us-09">Cluster Size & Cost</a></td><td>Why it's three or five servers, never four, and what each one costs</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">etcd Settings & Commands</a></td><td>How you start, ask and watch a real Raft cluster</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Raft & Its Alternatives</a></td><td>When Raft is the right tool, and when something simpler or faster will do</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 51 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One event, ten moments</h8></td>
    <td nowrap><code>SL-12</code></td><td><a href="#sl-12">Leader Cut Off Mid-Entry</a></td><td>What each of the five logs contains while the leader disappears and comes back</td></tr>
    <tr><td nowrap><code>SL-13</code></td><td><a href="#sl-13">Leader Crash During Commit</a></td><td>Which copies of entry 81 survive, for each instant</td></tr>
    <!-- Messages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Messages</h3>
    <h8>What they really say</h8></td>
    <td nowrap><code>ME-14</code></td><td><a href="#me-14">RequestVote & Up-to-Date Check</a></td><td>The fields of a vote, its bytes, and the two lines of code that protect every commit</td></tr>
    <tr><td nowrap><code>ME-15</code></td><td><a href="#me-15">AppendEntries & Log Matching</a></td><td>How one message carries data, heartbeat, consistency check and commit</td></tr>
    <tr><td nowrap><code>ME-16</code></td><td><a href="#me-16">Conflict Backtracking</a></td><td>How the point where two logs part is found in one round trip</td></tr>
    <!-- Durable State -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Durable State</h3>
    <h8>What a server must remember</h8></td>
    <td nowrap><code>DS-17</code></td><td><a href="#ds-17">Persistent State & Flush Order</a></td><td>Which three fields survive a crash, and which message has to wait for which flush</td></tr>
    <tr><td nowrap><code>DS-18</code></td><td><a href="#ds-18">Double Vote After Lost fsync</a></td><td>How one skipped flush elects two leaders in one term</td></tr>
    <!-- Leader Election -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Leader Election</h3>
    <h8>Silence, and who breaks it</h8></td>
    <td nowrap><code>LE-19</code></td><td><a href="#le-19">Randomized Election Timeouts</a></td><td>How often 5 servers split the vote, simulated and by formula</td></tr>
    <tr><td nowrap><code>LE-20</code></td><td><a href="#le-20">PreVote & CheckQuorum</a></td><td>How a server that was cut off is kept from ending a healthy term</td></tr>
    <!-- Safety Proof -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Safety Proof</h3>
    <h8>What makes a commit final</h8></td>
    <td nowrap><code>SP-21</code></td><td><a href="#sp-21">Commit Rule for Older Terms (Figure 8)</a></td><td>Why a majority of copies isn't yet a commit</td></tr>
    <tr><td nowrap><code>SP-22</code></td><td><a href="#sp-22">Leader Completeness</a></td><td>The proof that every new leader has every committed entry</td></tr>
    <!-- Operations -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Operations</h3>
    <h8>What the paper leaves to you</h8></td>
    <td nowrap><code>OP-23</code></td><td><a href="#op-23">Membership Changes & Learners</a></td><td>How to replace a server without two majorities, and why an empty voter is a danger</td></tr>
    <tr><td nowrap><code>OP-24</code></td><td><a href="#op-24">Snapshots</a></td><td>When to cut the log, and how to send 8 GB without chasing your own tail</td></tr>
    <tr><td nowrap><code>OP-25</code></td><td><a href="#op-25">Linearizable Reads (ReadIndex, Leases)</a></td><td>What a correct read costs, and what each method trusts</td></tr>
    <tr><td nowrap><code>OP-26</code></td><td><a href="#op-26">Leadership Transfer</a></td><td>How a planned restart avoids about 153 ms without a leader</td></tr>
    <tr><td nowrap><code>OP-27</code></td><td><a href="#op-27">Corrupt Log Entries</a></td><td>Why truncating a corrupt log can erase a committed write</td></tr>
    <!-- Performance -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Performance</h3>
    <h8>Where the milliseconds go</h8></td>
    <td nowrap><code>PE-28</code></td><td><a href="#pe-28">Write Latency & Parallel Leader Flush</a></td><td>Latency of one write as a sum, and why the leader needn't wait for its own disk</td></tr>
    <tr><td nowrap><code>PE-29</code></td><td><a href="#pe-29">Batching & Pipelining</a></td><td>How 667 writes/s become tens of thousands on the same disks</td></tr>
    <tr><td nowrap><code>PE-30</code></td><td><a href="#pe-30">Multi-Raft</a></td><td>How one server takes part in 10,000 groups</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3>
    <h8>The protocol in real systems</h8></td>
    <td nowrap><code>PR-31</code></td><td><a href="#pr-31">etcd, TiKV, CockroachDB & Kafka</a></td><td>What each one changed, with its defaults</td></tr>
    <tr><td nowrap><code>PR-32</code></td><td><a href="#pr-32">Leader Flapping</a></td><td>How slow disks cost leaders their job, and which timeout loses the least time</td></tr>
    <tr><td nowrap><code>PR-33</code></td><td><a href="#pr-33">Raft vs Multi-Paxos</a></td><td>What a log without gaps makes easy, and what it costs</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke in the world</h8></td>
    <td nowrap><code>RC-34</code></td><td><a href="#rc-34">Cloudflare etcd Outage, 2020</a></td><td>How a half-dead switch kept elections running while no server had failed</td></tr>
    <tr><td nowrap><code>RC-35</code></td><td><a href="#rc-35">Roblox Outage, 2021</a></td><td>How leaders that were slow, and not dead, kept a game platform closed for three days</td></tr>
    <tr><td nowrap><code>RC-36</code></td><td><a href="#rc-36">Single-Server Membership Bug, 2015</a></td><td>How a simpler way to change members could erase a committed entry</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 14 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-37</code></td><td><a href="#by-37">Votes & Elections</a></td><td>From one voting rule to five servers that find a leader on their own</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Replication & a Cut-Off Leader</a></td><td>Add the log and the commit rule, then live through Vera's afternoon</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Break It</a></td><td>Switch off one rule, lose Ana's money, and let random cuts find the mistake</td></tr>
    <tr><td nowrap><code>BY-40</code></td><td><a href="#by-40">Exercises</a></td><td>Four tasks from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-41</code></td><td><a href="#rf-41">What People Get Wrong</a></td><td>Nine sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Formulas & Constants</a></td><td>Quorums, timeouts and throughput with worked numbers</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Glossary</a></td><td>Terms with their place in the club</td></tr>
    <tr><td nowrap><code>RF-44</code></td><td><a href="#rf-44">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A savings club with five treasurers. No computer needed.

<a id="id-01"></a>
## `ID-01` Five Cash Books
<!-- The Idea | A scene | Why one careful treasurer isn't enough -->
A savings club keeps its money in a cash book. Each line has a number, and says who paid in or took out how much. Whoever knows all the lines, in the right order, knows how much each member has.

![An open account book of 1828: handwritten lines with a date, a text and an amount in columns](./figures/ledger.jpg)
*Figure 1: A German account book of 1828. The next line goes below the last one, and nothing is squeezed in between. Photo: RaphaelQS, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Ledger.png). Scaled down.*

One book in one house can burn. So the club has five treasurers in five towns, and each keeps a complete book: Vera, Hugo, Mina, Karl and Rosa. They never meet. They only have the telephone, and the telephone fails now and then.

Five books bring a new problem. If everybody wrote down what they hear, in the order in which they hear it, the five books would soon differ. So **one of them leads**. At the moment that's Vera. Members call her, she gives each payment the next line number, and she dictates it to the other four.

![Vera stands above, says "Line 81: Ana takes out 100", and has the line in her book. Four telephone lines lead to Hugo, Mina, Karl and Rosa, whose books end at line 80](./figures/towns.svg)
*Figure 2: One person decides the order, and five people write it down. Line 81 is on its way.*

When may Vera tell Ana "yes, your 100 are booked"? Not as soon as it's in her own book, because Vera's house can burn as well. And not only when all five have it, because then a single dead telephone would stop the whole club. The club's rule is **three of five**.

<a id="id-02"></a>
## `ID-02` Three of Five
<!-- The Idea |  | Why three books are enough to never lose a line -->
Take any three of the five treasurers. Then take any three again. At least one person is in both groups, because there are only five of them and 3 + 3 is 6.

![Vera, Hugo and Mina stand in a green frame and have line 81. Mina, Karl and Rosa stand in an orange frame and vote. Mina is in both frames](./figures/overlap.svg)
*Figure 3: Whoever asks three treasurers for their votes reaches at least one who has line 81. Here it's Mina.*

The whole method rests on this overlap. Three write down each line, and three must agree before somebody new may lead. So somebody who votes always knows the last line that was confirmed. Three rules turn that into safety:

- **Every leader gets a period with a number of its own.** Vera leads period 7. The next leader will have a higher number, and each line is marked with the period in which it was first dictated.
- **One vote per person and period.** So there can never be two leaders in the same period, because that would take six votes.
- **Nobody votes for a person whose book is older than their own.** Older means that its last line comes from an earlier period, or from the same period but further up. That's how Mina protects line 81: she'd refuse Karl and Rosa, whose books end at 80.

And how do they notice that the leader is gone? Vera calls everybody at least once an hour, even if there's nothing to write. Each of the others has patience for three to six hours. How long exactly, they draw by lot after every call. So they usually don't lose patience at the same moment.

<a id="id-03"></a>
## `ID-03` Silent Treasurer
<!-- The Idea |  | What happens to a line when the leader falls silent in the middle of it -->
It's noon, and Ana wants to take out 100. Vera writes line 81, dictates it to Hugo and to Mina, and then her telephone line goes dead. She couldn't reach Karl and Rosa. She doesn't even know whether Hugo and Mina finished writing. Ana gets no answer.

![Four pictures. Vera dictates line 81 to Hugo and Mina and is cut off. Karl asks for votes, and Hugo refuses because his book is newer. Mina asks and gets the votes of Hugo, Karl and Rosa. Mina dictates line 81 and an empty line 82 to Karl and Rosa](./figures/comic.svg)
*Figure 4: Line 81 survives, because the only people who can win the vote are those who have it.*

1. **Noon.** Three books have line 81: Vera's, Hugo's and Mina's. Nobody knows that yet.
2. **A quarter past three.** Karl's patience ends first. He wants to lead period 8 and asks for votes. Rosa says yes, because her book also ends at line 80. Hugo and Mina say no, because theirs go to 81. Karl has his own vote and Rosa's. Two of five are too few.
3. **Ten to four.** Now Mina's patience ends. She asks for period 9. Nobody has a newer book, so Hugo, Karl and Rosa say yes. With her own that makes four votes.
4. **A few minutes later.** Mina gives Karl and Rosa the missing line 81. She also dictates an empty line 82 with her own period on it. Once she knows that three books have her empty line, everything above it counts too. If Ana calls again, she hears yes.

And Vera? She sits at a dead telephone and still takes herself for the leader.

![Three pictures. At two o'clock Paul stands at Vera's door, she writes line 82 for him and can't reach anybody. At seven Hugo tells her that it's period 9. She crosses out line 82 and writes down Mina's empty line](./figures/vera.svg)
*Figure 5: Nobody has to look for the old leader. The first answer she gets tells her that her time is over, and her line for Paul, which never had three books, goes.*

At two o'clock Paul comes to her door for 50. She writes it down as her own line 82, but she can't reach anybody, so she can't tell him yes. At seven her telephone works again. She calls round as the leader of period 7, and Hugo tells her: "We're in period 9, Mina leads." Vera crosses out her line 82 and writes down Mina's.

So a line that was confirmed never disappears. A line that nobody confirmed can go either way: Ana's survived, Paul's didn't. That's hard on Paul, but nobody promised him anything.

<a id="id-04"></a>
## `ID-04` From Cash Books to Servers
<!-- The Idea |  | Which part of a computer system is the book, the call and the vote -->
A payment company has the same problem. If the only computer with the account balances dies, the balances are gone. So it runs the same program on five computers, which are called **servers**, and all five keep the same list. The method by which they agree on the next line is called Raft.

![Ana's app sends a command to server S1, the leader. S1 sends entry 81 to the four servers S2 to S5](./figures/cluster.svg)
*Figure 6: The app talks to the leader, and the leader sends each entry to the others. S1 is Vera, S2 Hugo, S3 Mina, S4 Karl and S5 Rosa, on the whole page.*

| Word | In the club | In plain words |
|---|---|---|
| **Log** | the cash book | a list to which one adds lines at the end |
| **Entry** | line 81: Ana takes out 100 | one line of the log, with its number and its period |
| **Leader** | Vera, later Mina | the one server that decides what the next line is |
| **Follower** | whoever writes down what the leader says | a server that copies the leader's log |
| **Term** | period 7, 8, 9 | the number of a leader's time in office. It only goes up |
| **Heartbeat** | the call every hour | "I'm still here" |
| **Election timeout** | the patience of three to six hours | how long a follower waits before it wants to lead |
| **Majority** | three of five | more than half, so two majorities always share somebody |
| **Committed** | "yes, it's booked" | no later leader can lack this entry |

**Where the picture stops being true.** What takes an hour in the club takes a twentieth of a second between servers, so the whole afternoon is over in under half a second. Vera makes one call after another, a server sends to all at once. And five treasurers would sooner or later talk it over like reasonable people. Servers can't. They have only the rules, and that's why each rule has to be right by itself. One thing is the same in both worlds: everybody may be slow or silent, but nobody lies. Raft has no protection against a server that does.

**Where you've met it.** Big websites run on thousands of computers, and a small group with a method like this one keeps the list of what runs where. You notice it when it breaks. In October 2021 the game platform Roblox was [closed for three days](#rc-35) because its group had become slow. And in November 2020 a half-broken network device at the company Cloudflare made such a group [vote again and again](#rc-34).

**In one breath**: five computers keep the same list, one of them leads, and a new entry counts when the leader knows that three of the five have it. If the leader falls silent, the others vote for a new one: it takes three votes, and nobody votes for a computer whose list is older than their own. Any three of the five include one that has the last confirmed entry, so whoever wins has it too, and two of the five can fail without losing anything that was confirmed.

But what exactly do the servers send each other, how long does it take, and how do you choose the hours?

# Level 2: How it works
The club becomes a payment company. The five towns are now three buildings, an hour is 50 thousandths of a second, and thousands of people want to be written down.

**Words for this level.** A *cluster* is a group of servers that work as one. A *client* is a program that asks something of it, such as Ana's app, and a *command* is what it asks. `ms` is a thousandth of a second. A *disk* keeps its content without power, and the main memory doesn't. Programs write into memory first, and a *flush* (its name in programs is `fsync`) waits until the bytes are really on the disk. A *round trip* is the way of a message there and the way of the answer back. A *zone* is a building with its own power and network. A *snapshot* is the state itself, written down in one piece: all balances, instead of all the lines that led to them. *The paper* is the text of 2014 in which Diego Ongaro and John Ousterhout described Raft. [[1]](#r1) *p50* is the value that half of all cases stay below, and *p99* is the one that 99 of 100 stay below.

## Reference cluster
| Parameter | Value | In the club | Origin |
|---|---|---|---|
| Voters | S1 to S5 in 3 zones: S1, S2 in A, S3, S4 in B, S5 in C | five treasurers | set |
| Majority | 3 of 5, so 2 crashes are survived | three of five | calc |
| Round trip between zones | 0.6 ms, one way 0.3 ms | | set |
| Flush | 0.9 ms at p50, 12 ms at p99 | writing a line, about a minute | set |
| Heartbeat | every 50 ms | a call every hour | set |
| Election timeout | drawn anew each time from 150 to 300 ms | patience of 3 to 6 hours | set, the range the paper recommends |
| Snapshots and catching up | 8 GB of state, copied at 100 MB/s, while 1,000 entries/s arrive | | set |
| Real crashes of a leader | one a year | | set |
| Busy leader, for the question of how often a slow disk causes an election | its disk flushes without a pause, 598 times a second at the mean of 1.67 ms | | set, calc |
| Start of the story | S1 leads term 7, entry 80 is committed everywhere | noon | set |

The scale is one hour to 50 ms, so a minute is 0.83 ms (**calc**). The row about snapshots is for a server that was away for so long that it needs the whole state. Times leave out the processor, waiting lines and the client's own network. **calc** means computed here, **set** means chosen for this page. *Transfer T1* is Ana's 100.00, entry 81. Large companies cut their accounts into parts called *shards*, each with a Raft group of its own. This page follows one group.

<a id="pt-05"></a>
## `PT-05` Leader, Follower & Candidate
<!-- Parts | Who does what | The three roles of a server, and what moves it from one to the next -->
Every treasurer can lead, but only one does at a time. It's the same with servers: all five run the same program, and each one is in one of three roles.

```mermaid
stateDiagram-v2
    [*] --> Follower
    Follower --> Candidate: heard nothing for<br/>150 to 300 ms
    Candidate --> Leader: votes from<br/>a majority
    Candidate --> Follower: somebody<br/>else leads
    Leader --> Follower: sees a<br/>higher term
```
*Figure 7: Silence makes a server ask, a majority makes it the leader, and a higher term or a sitting leader sends it back. No server can depose another by order.*

- **Follower**: answers, copies, and starts nothing. Each message from the leader restarts its timer.
- **Candidate**: raises the term by one, votes for itself and asks the others. Karl did that at a quarter past three. If nobody wins, its next timer starts another term.
- **Leader**: takes the commands of the clients, sends entries, and sends a heartbeat when there's nothing else to send.

**The term is what holds it together.** It's in every message. Whoever receives a higher one adopts it and becomes a follower at once. Whoever receives a lower one refuses and answers with its own. That's how Vera learned at seven in the evening that her time was over, and nobody had to look for her. [[1]](#r1)

Two servers can take themselves for the leader at the same time, as Vera and Mina did from ten to four until seven. That's allowed. They have different terms, and only the newer one can still find a majority.

<a id="pt-06"></a>
## `PT-06` Replicated Log
<!-- Parts |  | What an entry is, when it's committed, and when it's carried out -->
The log is the cash book. An entry has three parts: its **index** (the line number), the **term** in which it was first written, and the command. This page writes `(7, 81)` for the entry of term 7 at index 81. The term comes first, because it also decides first when two logs are compared.

![The logs of five servers in cells. Entry 81 is on S1, S2 and S3. Entry 82, a payment of Mia, is only on S1 and S2. Everything up to 81 is colored as committed](./figures/logs.svg)
*Figure 8: An ordinary moment in term 7, on a day without trouble. Followers may be behind. What counts is how far three of the five have got, and that S1, who leads, knows it.*

An entry goes through three states, and they're easy to confuse:

| State | Meaning | In the club |
|---|---|---|
| **Appended** | it's in the log of at least one server. It can still disappear | Vera has written the line |
| **Committed** | it's in the log of every future leader. It can't disappear any more | three books have it, and the leader who dictated it knows that |
| **Applied** | the command was carried out: Ana's balance is now 400 and not 500 | Ana's page is up to date |

Each server applies the committed entries in the order of the log. The program that does so is called a **state machine**: from the same start, with the same commands in the same order, it always gets to the same state. So the servers don't have to compare their balances. It's enough that they agree on the log. What such a program must not do (ask the clock, roll dice) belongs to [State Machine Replication](../state-machine-replication/README.md).

The **commit index** is the number up to which everything is committed. The leader raises it and tells the followers in its next message. [[1]](#r1)

<a id="fl-07"></a>
## `FL-07` Entry Commit Timeline
<!-- The Normal Way |  | From the command's arrival to the answer, with every wait -->
When nothing is broken, an entry takes one round trip and one flush. The client waits until three disks have the entry, and until the leader has heard of the third. Everything else happens beside that path or after the answer.

```mermaid
sequenceDiagram
    participant A as Ana's app
    participant S1 as S1 (leader)
    participant F as S2 to S5
    A->>S1: T1 ana -100.00
    Note over S1: 0.0 ms: append (7, 81),<br/>start the own flush
    S1->>F: entry (7, 81)
    Note over F: 0.3 ms: write and flush
    F->>S1: 1.2 ms: yes, I have 81
    Note over S1: 1.5 ms: third copy known,<br/>committed, apply
    S1->>A: yes
    S1->>F: next message:<br/>commit index 81
```
*Figure 9: One round trip of 0.6 ms and one flush of 0.9 ms make 1.5 ms. Followers learn of the commit only afterwards.*

The message that carries an entry is called `AppendEntries`, and the one that asks for a vote `RequestVote`. Raft needs hardly more than these two.

| ms | S1 (leader, zone A) | S3 (zone B). S4 and S5 do the same |
|---:|---|---|
| 0.00 | appends (7, 81) in memory, starts its own flush, sends | |
| 0.30 | | receives, checks that 80 matches, writes, starts its flush |
| 0.90 | own flush done: one copy | |
| 1.20 | | flush done, answers yes |
| 1.50 | knows the third copy: commit index 81. Applies the debit, answers Ana's app | |
| up to 51.50 | the next message carries commit index 81 | applies the debit 0.3 ms after it was sent |

- **S2 isn't what S1 waits for.** S2 sits in the same zone and answers sooner. But 3 copies are needed, and no zone has more than 2 voters. So at least one of the three is in another zone, 0.3 ms away. That's the price for surviving the loss of a zone.
- **Followers are behind by design.** After 1.5 ms S1 has debited Ana, and S3 hasn't. Whoever reads from S3 now sees the old balance. A read that always sees every write confirmed before it is called *linearizable*, and it has [a price](#op-25).
- **Committed and answered are two moments.** Three disks have entry 81 at 1.2 ms. S1 knows it at 1.5 ms, and Ana's app later still.

Sources: [[1]](#r1)[[2]](#r2)

<a id="fl-08"></a>
## `FL-08` Leader Election
<!-- The Normal Way |  | How five servers find a new leader, and the two rules that keep it honest -->
If the leader is silent for too long, somebody else has to take over, without knowing whether it's dead or only out of reach. An election goes like this:

1. **A timer rings.** Each follower has drawn a time between 150 and 300 ms. The shortest one ends first.
2. **It raises the term**, votes for itself, flushes both to disk, and asks all others at once.
3. **The others answer.** Each has one vote per term and gives it to the first who asks, if that server's log is at least as up to date as its own.
4. **Three votes make a leader.** It sends a heartbeat right away, so that nobody else starts.
5. **It appends an empty entry of its own term** (a *no-op*, for "no operation"). When that one is committed, everything before it is committed too.

From the ring to the leader that takes two flushes and one round trip: 0.9 + 0.3 + 0.9 + 0.3 = 2.4 ms (**calc**). Nearly the whole time without a leader is waiting for the timer. During that time nobody can write. Reads that must be current wait as well.

**What if several ask at the same moment?** Then the votes can split, nobody gets three, and a new timer decides. That's why the times are random. With our values it happens in about 1 of 2,600 elections, which [Level 3](#le-19) measures.

**What "up to date" means**: the log whose last entry has the higher term wins. Only if those are equal, the longer one. This is the rule by which Hugo refused Karl. [Build your own](#by-39) switches it off and loses Ana's money.

Sources: [[1]](#r1)[[2]](#r2)

<a id="us-09"></a>
## `US-09` Cluster Size & Cost
<!-- In Use | Choose and run it | Why it's three or five servers, never four, and what each one costs -->
More servers survive more crashes, and every write has to reach more of them. A group of n needs ⌊n / 2⌋ + 1 for a majority, where ⌊ ⌋ means rounding down.

| Voters | Majority | Crashes survived | Messages per write | When |
|---:|---:|---:|---:|---|
| 1 | 1 | 0 | 0 | on your laptop |
| 3 | 2 | 1 | 4 | most clusters. While one server is being updated, no other may fail |
| 4 | 3 | 1 | 6 | never on purpose: one more copy than 3, and nothing gained |
| 5 | 3 | 2 | 8 | what many others depend on: one server in repair, and one may still crash |
| 7 | 4 | 3 | 12 | rare |

One row by hand: with 5 voters the leader sends 4 messages and gets 4 answers, so 8 (**calc**).

- **It isn't there for speed.** All writes go through one leader. Five servers write no faster than one, they write more safely. Whoever needs more runs [many groups side by side](#pe-30).
- **Every entry is stored 5 times and flushed 5 times.** Raft is for data that is small and must not be wrong: who leads, what runs where, the balance of an account.
- **Distance counts double**, because every write waits for a round trip to the majority. With the majority in the same region that's 0.6 ms. If it has to cross to a region 115 ms away, each write waits 115 ms.
- **Spread over three zones, never two.** With two zones one of them holds the majority, and if exactly that one fails, everything stops.

The general arithmetic is in [Quorums](../../replication-mechanics/quorums/README.md). Sources: [[1]](#r1)[[10]](#r10)

<a id="us-10"></a>
## `US-10` etcd Settings & Commands
<!-- In Use |  | How you start, ask and watch a real Raft cluster -->
Hardly anybody writes Raft for their work. One takes a program that has it inside. The best known is **etcd**, a small database for settings: a name goes in with a value, and all servers agree on it. This starts one of five members, with made-up addresses:

```bash
etcd --name s1 \
  --listen-peer-urls             http://10.0.1.1:2380 \
  --initial-advertise-peer-urls  http://10.0.1.1:2380 \
  --listen-client-urls           http://10.0.1.1:2379 \
  --advertise-client-urls        http://10.0.1.1:2379 \
  --initial-cluster s1=http://10.0.1.1:2380,s2=http://10.0.1.2:2380,s3=http://10.0.2.1:2380,s4=http://10.0.2.2:2380,s5=http://10.0.3.1:2380 \
  --heartbeat-interval  100 \
  --election-timeout    1000
```

The last two lines are the hourly call and the patience, in ms. 100 and 1,000 are etcd's defaults, written here only so that you see them. The reference cluster uses the shorter values of the paper, because its story is easier to follow with them. For a real cluster take etcd's. *Listen* is where the member itself hears, *advertise* is the address that the others should use. This is without encryption, for trying it out. A real cluster uses `https` and certificate files.

| Command | What it does |
|---|---|
| `etcdctl put account/ana 400` | one entry through the log. It returns when the entry is committed |
| `etcdctl get account/ana` | a current read. The answering member first makes sure that the leader is still the leader |
| `etcdctl get account/ana --consistency=s` | asks one member without that check. Faster, and the answer may be old |
| `etcdctl endpoint status --cluster -w table` | one line per member. `IS LEADER` says who leads. `RAFT TERM` should be equal everywhere and stand still, and `RAFT INDEX` should grow at the same pace |
| `etcdctl move-leader ID` | hands over the leadership before a planned restart |

- **All members need the same two time values.** A member with a shorter patience than the others would start one election after another.
- **Start with the defaults.** The heartbeat should be about one round trip between the members, the election timeout at least 10 of them. Shorter isn't better: [Leader Flapping](#pr-32) shows what 150 ms would cost with our disks.

Sources: [[8]](#r8)[[9]](#r9)[[30]](#r30)[[34]](#r34)

<a id="us-11"></a>
## `US-11` Raft & Its Alternatives
<!-- In Use |  | When Raft is the right tool, and when something simpler or faster will do -->
Raft gives you one order for everything, and no confirmed entry is lost while a majority lives. You pay with a round trip per write, and with silence when the majority is gone. Not everything needs that.

| Way | A confirmed write is lost if | Who takes over after a crash | Take it for |
|---|---|---|---|
| One main server, copies follow later | it dies before the copy was made | a person, or a program that has to be right about who is dead | data where the last second may be missing |
| One main server, one copy confirmed at once | both die | the same open question | databases with somebody on call |
| **Raft** | a majority loses its disks | the servers themselves, in under a second to some seconds | who leads, settings, locks, the parts of a distributed database |
| Paxos and Multi-Paxos, an older method for the same task | the same | the same | the same. [Raft vs Multi-Paxos](#pr-33) compares them |
| Any server writes, readers ask several | depends on the numbers chosen | nobody has to | shopping carts and counters. There's no single order |

- **"Who takes over" is the real difference.** Copying data is easy. That exactly one server continues after a cut, and that it has everything, is what Raft is about.
- **Don't put your large data in it.** etcd advises at most 8 GB. Keep the pointer in Raft and the pictures elsewhere.
- **If you only need a leader for your own program**, don't build an election. Ask a store that has one: [Leader Election](../../coordination-services/leader-election/README.md).

So far everything went well, or one server fell silent and the others knew what to do. Now to the millisecond: which bytes are on which disk when the leader disappears, and what if the disk, the timer or the network cable does something that the plan doesn't contain?

Sources: [[2]](#r2)[[27]](#r27)

# Level 3: Under the hood
Ana's entry once more, now in milliseconds and bytes. Then what each rule protects, what the paper leaves to you, and three real failures.

<a id="sl-12"></a>
## `SL-12` Leader Cut Off Mid-Entry
<!-- Slow Motion | One event, ten moments | What each of the five logs contains while the leader disappears and comes back -->
This is Vera's afternoon as five servers live it. S1 sends entry 81 to S2 and S3. Before the packets for S4 and S5 leave, its network fails. S1 itself goes on running, and that makes it more interesting than a crash.

![Slow motion in ten steps. S1 is cut off after sending entry 81 to S2 and S3. S4 asks for votes in term 8 and is refused by S2 and S3. S3 wins term 9, appends a no-op at 82 and commits 81 and 82. S1 comes back, steps down, and its own entry 82 is replaced](./figures/crash.svg)
*Figure 10: 194.5 ms without a commit, two elections, and at the end five equal logs. The times are the output of `build/step4.py`.*

| ms | In the club | What happens | S1 | S2 | S3 | S4 | S5 |
|---:|---|---|---|---|---|---|---|
| 0.0 | noon | S1 appends (7, 81), sends to S2 and S3, is cut off | 7, 81 | 7, 80 | 7, 80 | 7, 80 | 7, 80 |
| 1.2 | | S2 and S3 have flushed it. Their answers are lost | 7, 81 | 7, 81 | 7, 81 | 7, 80 | 7, 80 |
| 100 | 14:00 | S1 appends Paul's (7, 82), alone | 7, 82 | 7, 81 | 7, 81 | 7, 80 | 7, 80 |
| 160.0 | 15:12 | S4's timer rings: term 8, votes for itself, flushes | | | | asks | |
| 161.2 | | yes from S5. No from S2 and S3 | | no | no | | yes |
| 190.0 | 15:48 | S3's timer rings: term 9 | | | asks | | |
| 191.2 | | yes from all three that it reaches | | yes | | yes | yes |
| 192.4 | | S3 leads and appends the no-op (9, 82) | 7, 82 | 7, 81 | 9, 82 | 7, 80 | 7, 80 |
| 194.5 | | third copy of 82 is on disk and S3 knows it: 81 and 82 are committed | 7, 82 | 9, 82 | 9, 82 | 9, 82 | 9, 82 |
| 350.6 | 19:00 | S1 is back, sends as leader of term 7, gets "term 9" and steps down | 7, 82 | 9, 82 | 9, 82 | 9, 82 | 9, 82 |
| 392.7 | | S3's next message replaces (7, 82) with (9, 82) on S1 | 9, 82 | 9, 82 | 9, 82 | 9, 82 | 9, 82 |

The cells show the last entry of each log. Every message takes 0.3 ms here, also inside a zone, and every flush 0.9 ms.

- **Why 192.4 ms**: 190.0 + 0.9 (flush the own vote) + 0.3 (ask) + 0.9 (the voters flush) + 0.3 (answer).
- **Why 2.1 ms more and not 1.5**: S3 and S2 have entry 81, so they are two copies of the no-op after 1.5 ms. The third must come from S4 or S5, and those lack 81. They refuse the first message, and S3 sends 81 and 82 together: 0.6 + 0.6 + 0.9 = 2.1 ms (**calc**).
- **S5 votes twice, and that's fine**: once for S4 in term 8 and once for S3 in term 9. One vote per *term*.
- **A refusal doesn't restart the timer.** S3 said no to S4 at 161.2 ms, and its own timer went on running to 190. In the paper only a message from the current leader, or a vote that is given, starts it again. Otherwise a server with an old log could keep the good candidates from ever asking. [[32]](#r32) etcd is simpler here: any higher term restarts the timer, also when the vote is refused. [[5]](#r5)
- **Ana's app has waited since 0.0 ms** for an answer that S1 can no longer give. It has to ask again, and the next topic says what can then have happened.

Sources: [[1]](#r1)[[5]](#r5)[[32]](#r32)

<a id="sl-13"></a>
## `SL-13` Leader Crash During Commit
<!-- Slow Motion |  | Which copies of entry 81 survive, for each instant -->
In the run above, entry 81 survived because three books had it. One call less, and it could have gone the other way. Whether the debit exists afterwards depends only on how many disks had it when S1 disappeared, somewhere in the 1.5 ms of [the timeline](#fl-07). Here S1 loses power, and "the next term" is the first in which somebody wins.

| S1 dies | Entry 81 is flushed on | Who can win the next term | Entry 81 | Ana's app |
|---|---|---|---|---|
| before it sends | S1 at most | S2 to S5 | gone, unless S1 is back in time to win itself | timeout |
| with 2 copies on disk | S1, S2 | S2, or one of S3, S4, S5 with the votes of the other two | **either way** | timeout |
| with 3 copies, before the answers arrive | S1, S2, S3 | only S2 or S3. S4 gets at most S4 and S5 | stays | timeout, though it's safe |
| after its answer | S1, S2, S3 or more | only those that have it | stays | knows it |

- **One more crash** in the third row: S2 dies as well. S3, S4 and S5 are left, only S3 can win, and it has entry 81. That is what "survives 2 crashes" means.
- **A timeout means unknown, not failed.** Three of the four rows look the same to Ana's app. If it asks again, the debit can happen twice, unless the command carries an ID that the state machine remembers. That part belongs to [State Machine Replication](../state-machine-replication/README.md).
- **S1 comes back** as a follower of the new term. In the first two rows its own copy of 81 can be overwritten by another entry 81. That's correct, because nobody was told yes.

Sources: [[1]](#r1)

<a id="me-14"></a>
## `ME-14` RequestVote & Up-to-Date Check
<!-- Messages | What they really say | The fields of a vote, its bytes, and the two lines of code that protect every commit -->
Karl's question was: "I want to lead period 8. My last line is 80, from period 7. Do you vote for me?" There's nothing more in the real message. Here is Mina's, the one that won:

```text
S3 -> S2                               S2 -> S3
  term          9                        term         9
  candidateId   S3                       voteGranted  true
  lastLogTerm   7
  lastLogIndex  81
```

As bytes, in the format of etcd 3.7, printed by `wire.py`. Each field is a tag (field number × 8, plus 0 for a number or 2 for bytes with a length) and a value. They're written in hexadecimal, so 51 is 5 × 16 + 1 = 81. [[7]](#r7)

```text
MsgVote       12 bytes  08 05 | 10 02 | 18 03 | 20 09  | 28 07     | 30 51
                        type 5  to 2    from 3  term 9   logTerm 7   index 81
MsgVoteResp    8 bytes  08 06 | 10 03 | 18 02 | 20 09       a "no" adds  50 01  (reject = true)
```

Real member IDs are random 64-bit numbers, and one of those takes up to 10 bytes instead of 1. The connection adds its own headers.

| The voter says no if | Example | What it protects |
|---|---|---|
| the candidate's term is lower than its own | S1 comes back and asks for term 8, the others are in term 9 | old terms stay closed |
| it already voted for another server in this term | S5 voted for S4 in term 8, and now S2 asks in term 8 | one leader per term |
| its own log is more up to date | S3 ends in (7, 81), S4 offers (7, 80) | committed entries |

The third rule is one line in etcd's raft package: [[25]](#r25)

```go
func (l *raftLog) isUpToDate(their entryID) bool {
	our := l.lastEntryID()
	return their.term > our.term || their.term == our.term && their.index >= our.index
}
```

**The longest log doesn't win.** This scene stands apart from Ana's afternoon. Suppose term 7 began at index 71 and S5 missed all of it. S5 had led term 6, was cut off, and appended 25 entries (71 to 95) that nobody else ever saw.

![Two logs. S3 has terms up to 6 until index 70 and term 7 from 71 to 81. S5 has terms up to 6 until index 70 and term 6 from 71 to 95](./figures/newer.svg)
*Figure 11: 95 entries lose against 81. Electing S5 would erase entries 71 to 80 of term 7, and all of them were confirmed.*

| Server | Last entry | Votes it can get |
|---|---|---|
| S3 | (7, 81) | S2, S3, S4, S5 |
| S2, S4 | (7, 80) | S2, S4, S5. S3 refuses |
| S5 | (6, 95) | only its own |

- **Why the term is the better witness**: an entry of term 7 proves that a majority had moved to term 7. From then on nothing from term 6 can become committed behind its back.
- **A higher term always wins the conversation.** Whoever sees one adopts it and becomes a follower, even if it then refuses the vote. That's useful after a crash and harmful after a network cut ([PreVote](#le-20)).

Sources: [[1]](#r1)[[7]](#r7)[[25]](#r25)

<a id="me-15"></a>
## `ME-15` AppendEntries & Log Matching
<!-- Messages |  | How one message carries data, heartbeat, consistency check and commit -->
Before Vera dictates a new line, she reads out the line above it: "After line 80, from period 7, comes line 81." Whoever has something else at 80 says stop. One line of comparison is enough to know that two whole books are equal up to there.

```text
S1 -> S3                                S3 -> S1
  term          7                         term     7
  leaderId      S1                        success  true
  prevLogIndex  80
  prevLogTerm   7
  entries       [(7, 81) "T1 ana -100.00"]
  leaderCommit  80
```

![The 36 bytes of the message in three rows of 12: type, to, from, term, logTerm, index, then the entry with term 7, index 81 and 14 bytes of data, then commit 80](./figures/bytes.svg)
*Figure 12: The whole message for Ana's debit has 36 bytes: 12 for who and where, 22 for the entry, 2 for the commit index. Computed by `wire.py`.*

| Bytes | Field in etcd | Name in the paper | Value |
|---|---|---|---|
| `08 03` | type | | 3 = `MsgApp` |
| `10 03`, `18 01` | to, from | leaderId | S3, S1 |
| `20 07` | term | term | 7 |
| `28 07`, `30 50` | logTerm, index | prevLogTerm, prevLogIndex | (7, 80), the entry *before* the new one |
| `3a 14` | entries, 20 bytes follow | entries | `10 07` term 7, `18 51` index 81, `22 0e` 14 bytes of data |
| `40 50` | commit | leaderCommit | 80 |

The answer `MsgAppResp` has 10 bytes: `08 04 10 01 18 03 20 07 30 51`, "I have everything up to 81". etcd up to 3.6 writes two more bytes per entry, `08 00` for "type 0, ordinary entry". The code generator that came with 3.7 leaves out what isn't set. [[7]](#r7)[[31]](#r31)

The follower does this, in order:
1. Term lower than mine: answer no.
2. No entry at 80 with term 7: answer no.
3. An entry at 81 with a **different term**: delete it and everything after it.
4. Append what's missing, flush, answer yes.
5. Set the commit index to the smaller of `leaderCommit` and the last entry this message covered.

- **Why one comparison is enough**: a leader creates at most one entry per index in its term and never moves it. So equal (term, index) means equal command. And each entry was only accepted after its predecessor matched, so everything before it is equal too, back to entry 1. This is the *Log Matching Property*.
- **A common bug in step 3** is to cut the log on every message. A delayed copy of an old message then deletes newer entries that the follower has already confirmed. Cut only at a real conflict.
- **A heartbeat in the paper is the same call with no entries.** It still carries `leaderCommit`, and that's how followers learn that 81 is committed. etcd has a message of its own for it, `MsgHeartbeat`, with 10 bytes.

Sources: [[1]](#r1)[[7]](#r7)

<a id="me-16"></a>
## `ME-16` Conflict Backtracking
<!-- Messages |  | How the point where two logs part is found in one round trip -->
Karl and Rosa lacked one line, and they said so. A server that was away for a day may lack a million, or have wrong ones. The leader doesn't know where the two logs part, and it can only ask about one index at a time. It starts at its own end and gets a no each time, until it reaches the last common entry.

So the number of refusals is **the leader's last index minus the last common index**. How many wrong entries the follower has doesn't matter: what lies beyond the leader's end is never asked about, it's cut.

| S5's log (**calc**, 0.6 ms per refusal) | Leader ends at | Last common | Step back by one entry | With a hint in the refusal |
|---|---:|---:|---:|---|
| 25 wrong entries of term 6, as in [RequestVote & Up-to-Date Check](#me-14) | 81 | 70 | 11 = 6.6 ms | 1 = 0.6 ms: "I have term 6 there, starting at 71" |
| Cut off while the leader wrote 1,000 entries | 1,081 | 81 | 1,000 = 600 ms | 1 = 0.6 ms: "my log ends at 81" |
| New and empty | 1,000,000 | 0 | 1,000,000 = 10 min | 1 = 0.6 ms: "my log ends at 0" |

- **etcd skips on both sides.** `findConflictByTerm` walks back to the first entry whose term isn't higher than the one the other side reported. The follower does it before answering, the leader does it again with the answer.
- **Is it worth it?** The authors doubted it, because failures are rare and rarely leave many wrong entries. The last row is the answer: without the hint, adding a server means walking through the whole log. In practice the old entries are gone by then, and it gets a snapshot ([Snapshots](#op-24)).
- **Deleting is safe here.** The entries that are cut were never committed, so nobody was told yes. Some may even have been on 3 disks ([Commit Rule for Older Terms (Figure 8)](#sp-21)).

Sources: [[1]](#r1)[[2]](#r2)[[25]](#r25)

<a id="ds-17"></a>
## `DS-17` Persistent State & Flush Order
<!-- Durable State | What a server must remember | Which three fields survive a crash, and which message has to wait for which flush -->
Imagine that Mina votes for Hugo, takes a nap, and forgets it. Then Rosa calls about the same period, and Mina votes again. After a power cut a server has only its disk. It may forget who the leader was and what was committed, because others can tell it. It may not forget a promise it made. Raft makes two kinds of promise, "I voted for X in term T" and "I have this entry", and they need three fields.

| Field | On disk? | If it's lost in a crash |
|---|---|---|
| `currentTerm` | yes | the server takes part in an old term again, and can vote twice in it |
| `votedFor` | yes | two leaders in one term, see [Double Vote After Lost fsync](#ds-18) |
| `log[]` | yes | a copy that a leader has counted no longer exists |
| `commitIndex` | not needed | starts at 0 and is learned again from the leader |
| `lastApplied` | not needed if the state machine lives in memory. If it lives on disk: yes, in the same transaction as the state | the log is replayed. If it was saved apart from the state, an entry is skipped or applied twice |
| `nextIndex[]`, `matchIndex[]` | no | every new leader builds them from scratch |

S1's disk holds this just after the debit is appended, inside log records that add a length and a checksum (**calc**, `wire.py`):

```text
Entry      10 07 | 18 51 | 22 0e 54 31 20 61 6e 61 20 2d 31 30 30 2e 30 30
           Term 7  Index   Data, 14 bytes: "T1 ana -100.00"
                   81                                              = 20 bytes
HardState  08 07 | 10 01 | 18 50
           term 7  vote 1  commit 80                               =  6 bytes
```

**Flush before reply.** A reply is a promise, and the receiver acts on it at once. So each reply has bytes that must be on disk before it leaves.

| Message | Must be flushed first | What a crash breaks if it isn't |
|---|---|---|
| `RequestVote` from a candidate | its new term and its vote for itself | after the restart it votes for someone else in the same term |
| Vote granted | term and `votedFor` | two leaders in one term |
| `AppendEntries` answered with success | every entry it confirms, and the term | the leader counts a copy that is gone |
| `AppendEntries` from the leader | its term. Its own copy of the entry may still be on the way to the disk | nothing, as long as the leader doesn't count itself yet |
| Answer to the client | nothing more: 3 flushed copies already exist | nothing |
| Rejections in a known term, heartbeats | nothing | nothing |

- **The commit index isn't a durable fact.** etcd does store it next to term and vote, but its `MustSync` asks for a flush only when there are new entries or when term or vote changed. A commit index that is too low after a restart costs a little waiting and nothing else.
- **etcd broke the `lastApplied` rule once.** Since a refactoring in 3.5.0 a periodic commit could save the new index a moment before the entry's changes. After a crash in that window the member took the entry for done and skipped it, and its data differed from the others without any error. It was released in June 2021, confirmed in March 2022 and fixed in 3.5.3 a month later.
- **A lost disk is a lost member.** A server that lost any of these fields can't come back under its old name. It has to be removed and added as a new one.
- **The leader's own flush isn't special.** Its disk is one of five. It counts itself when its flush returns, not when it sends ([Write Latency](#pe-28)).
- **One flush per batch, not per entry.** The rule says "before the reply", so 50 entries may share one flush and one reply.

What a flush really guarantees on a given file system and drive belongs to [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md).

Sources: [[1]](#r1)[[2]](#r2)[[4]](#r4)[[6]](#r6)[[7]](#r7)[[26]](#r26)

<a id="ds-18"></a>
## `DS-18` Double Vote After Lost fsync
<!-- Durable State |  | How one skipped flush elects two leaders in one term -->
Mina's nap, on real disks. This scene stands apart from the run of Figure 10: all logs are equal, and S1 has just restarted. Two majorities of 5 always share a server (3 + 3 > 5). That server gives one vote per term, so one term has at most one leader. The whole argument hangs on the shared server remembering its vote.

```text
S3 answers votes before the flush. All logs are equal, S1 has just restarted.

  1. S2 starts term 8 and asks for votes. S4 says yes. S3 says yes, its flush is still pending.
  2. S2 has S2, S3, S4 = 3 votes: leader of term 8.
  3. S3 loses power and restarts. Its disk says: term 7, voted for S1.
  4. S5 heard nothing of this. It times out and starts term 8 as well.
  5. S1 says yes, it never voted in term 8. S3 says yes, for the second time.
  6. S5 has S5, S1, S3 = 3 votes: also leader of term 8.
```

- **What follows is silent.** Both leaders first append the same empty entry (8, 82), and then each an entry (8, 83) with a different command. Raft compares logs by term and index only, so no check ever sees the difference.
- **Two leaders in different terms are normal.** An old leader that is cut off still believes in term 7 while term 8 runs. It can't commit anything, because 3 servers have moved on. What it can still do to the outside world is the subject of [Split Brain](../../failure-models/split-brain/README.md) and [Fencing Tokens](../../coordination-services/distributed-locks-fencing-tokens/README.md).

Sources: [[1]](#r1)[[2]](#r2)

<a id="le-19"></a>
## `LE-19` Randomized Election Timeouts
<!-- Leader Election | Silence, and who breaks it | How often 5 servers split the vote, simulated and by formula -->
The treasurers draw their patience by lot. If all of them lost it at the same moment, each would vote for itself and nobody would reach 3. Raft has no tie-break rule. It relies on the first one having finished before the second one wakes up.

How long is "finished"? The first candidate must flush its vote and reach the others: 0.9 + 0.3 = 1.2 ms. Whoever times out within that window has already voted for itself. The program [split_vote.py](split_vote.py) kills S1 and lets the other 4 run, all with timers that started at the same heartbeat, which is the worst case:

```text
5 voters, leader dead, 4 alive, 3 votes needed, 100,000 elections per row
timeout ms  one-way ms  flush ms   split 1st term   median ms    p99 ms   max terms
 150-300           0.3       0.9           0.03%        176.3     254.6           2
 150-300           0.3      12.0           3.57%        199.0     433.9           4
 150-300          15.0       0.9           5.84%        206.8     465.3           5
 150-155           0.3       0.9          24.35%        153.4     607.9           8
 150-151           0.3       0.9         100.00%       1206.0    5720.0          87
1000-2000          0.3       0.9           0.00%       1161.8    1687.3           2
```

![A falling line on two log axes. With a spread of 5 ms 24 % of the first terms are split, with 150 ms it's 0.04 %. Simulation and formula lie on each other](./figures/split.svg)
*Figure 13: Twice the spread, a quarter of the split votes. Flush 0.9 ms, one way 0.3 ms, 4 of 5 servers alive. Computed by `split_vote.py curve`, 100,000 elections per point.*

- **Check by hand (calc).** With fixed delays the earliest request reaches both idle voters first, so two candidates don't split the vote. It takes three of the four timers inside the window. With x = window / spread that has probability 6x² - 8x³ + 3x⁴. For x = 1.2 / 150 it is 0.04 %, for 12.3 / 150 it is 3.6 %, for 15.9 / 150 it is 5.8 %, for 1.2 / 5 it is 24.5 %.
- **A real network is worse.** When delays vary, two candidates are enough to split 2 to 2. The first two timers fall within 1.2 ms of each other in 1 - (1 - 0.008)⁴ = 3.2 % of elections, which is the upper limit for this cluster.
- **The spread has to beat flush plus one-way delay**, not only the network. In the 1 ms row the window is wider than the spread and the first term always fails.
- **The median (calc)**: the earliest of 4 timers is at 150 + 150 × (1 - 0.5^¼) = 173.9 ms, plus twice flush and one-way delay = 176.3 ms. Counted from the crash, subtract the age of the last heartbeat, on average 25 ms.
- **The paper measured** a median downtime of 287 ms with 150 to 155 ms, on 5 servers with about 15 ms broadcast time and unequal logs, so some candidates couldn't win. Without randomness elections took more than 10 s. The dissertation advises a spread of 10 to 20 times the one-way latency.

Measured with Python 3 on an Apple M1 Max. The times are simulated and don't depend on the machine.

Sources: [[1]](#r1)[[2]](#r2)

<a id="le-20"></a>
## `LE-20` PreVote & CheckQuorum
<!-- Leader Election |  | How a server that was cut off is kept from ending a healthy term -->
Suppose Rosa's telephone only fails to ring. She hears nobody, loses patience, and calls round for period 8, then for 9, then for 10. Each of her calls forces everyone into a new period, although Vera is fine.

S5 is cut off. It times out, raises its term, gets no votes, and repeats this every 225 ms on average. After 50 rounds, 50 × 0.225 = 11 s (**calc**), it stands at term 57. When the network heals, its first message carries 57, the healthy leader of term 7 steps down, and the group has no leader for one election.

| Situation | Plain Raft | PreVote | PreVote + CheckQuorum |
|---|---|---|---|
| Cut-off server returns with a high term | leader is deposed once | term never rose, nothing happens | nothing happens |
| S3 can speak but hears nobody, 3 servers | deposed again and again | nothing happens | nothing happens |
| S4 reaches only S2, and S5 only S3 | no leader reaches both, so one of them always starts the next election | both are refused | both are refused |
| One server is dead, and the leader reaches only one of the other three | those three elect a new leader | that one still hears the leader and refuses, the other two are one vote short: **no new leader** | the leader misses its majority and steps down |

The toy Raft of [Build your own](#by-37) shows the second and third row in numbers, for six simulated minutes with timers of 150 to 300 ms (`build/answer3.py` and `switch.py`):

| Broken | Elections won, plain Raft | With PreVote |
|---|---:|---:|
| S3 can speak but hears nobody, 3 servers | 717 | 0 |
| S4 reaches only S2, S5 only S3, 5 servers | 745 | 0 |

That's a new leader every half second: 360 s / 745 = 0.48 s.

- **PreVote**: before raising its term, a server asks "would you vote for me?". Others say no while they still hear a leader. No term changes, nothing is flushed.
- **CheckQuorum**: a leader that hasn't heard from a majority for one election timeout steps down by itself. Vera would have stopped at some point in the afternoon, instead of waiting for Hugo's news.
- **You need both.** PreVote alone repairs the first three rows and breaks the last. Howard and Abraham showed the third and the last row in 2020, after the outage at [Cloudflare](#rc-34).
- **In etcd's raft package the two hang together**: a voter refuses because it still hears a leader only if CheckQuorum is on. With PreVote alone it checks just term and log, so a cut-off server with an up-to-date log can still win. etcd itself has both on.
- **Defaults**: etcd and TiKV have PreVote on. In the plain raft package both are options that the caller has to set.

Sources: [[2]](#r2)[[5]](#r5)[[8]](#r8)[[15]](#r15)[[16]](#r16)[[23]](#r23)

<a id="sp-21"></a>
## `SP-21` Commit Rule for Older Terms (Figure 8)
<!-- Safety Proof | What makes a commit final | Why a majority of copies isn't yet a commit -->
Why did Mina dictate an empty line before she counted Ana's? It sounds obvious that an entry on 3 of 5 disks is safe. It isn't if the entry is from an older term. The paper's Figure 8 shows how such an entry is erased:

![Four states of the entry at index 2. In a, S1 and S2 have term 2. In b, S5 has term 3. In c, S1, S2 and S3 have term 2. In d, all five have term 3](./figures/figure8.svg)
*Figure 14: In c three of five servers have the entry of term 2, and in d it's gone from all of them. The marked server leads.*

| State | What happens |
|---|---|
| a | S1 leads term 2 and reaches only S2 |
| b | S1 dies. S5 leads term 3 with votes from S3, S4 and itself. It writes an entry of its own and reaches nobody |
| c | S5 dies, S1 leads term 4 and copies the old entry to S3. Now it's on 3 of 5 |
| d | S1 dies. S5 ends in term 3, and 3 > 2, so S2, S3 and S4 vote for it. It overwrites the entry |

A leader that only counts copies would confirm the entry in c, and d would erase a confirmed write.

- **The rule**: a leader counts copies only for entries of its **own** term. As soon as one of those is on a majority, everything before it is committed as well, because the logs match. Had S1 in c put an entry of term 4 on 3 servers, S5 couldn't have won. [Exercise 4](#by-40) runs both.
- **That's why a new leader writes an empty entry first.** At 192.4 ms S3 leads term 9 with (7, 81) in its log, and may neither count it nor answer reads that depend on it. It writes the no-op (9, 82). When that one is on 3 disks, 81 and 82 are both committed. Without it, T1 would wait for the next client write, which at night can take minutes.
- **Copies and commit are different things.** A majority of copies is necessary. It becomes a commit when the leader of the entry's own term knows of it, or when a later entry of the current leader covers it.

Sources: [[1]](#r1)[[2]](#r2)[[5]](#r5)

<a id="sp-22"></a>
## `SP-22` Leader Completeness
<!-- Safety Proof |  | The proof that every new leader has every committed entry -->
All of the safety rests on one sentence: a committed entry is in the log of every later leader. The proof looks for the first leader that breaks it and shows that it can't have been elected.

| Step | Claim | Why |
|---:|---|---|
| 1 | Entry 81 of term 7 is committed. Let U be the first later term whose leader lacks it | assumption |
| 2 | Some server V stored 81 **and** voted for U's leader | 3 + 3 > 5 |
| 3 | V stored 81 first and voted afterwards | after voting in U, V would refuse a leader of term 7 |
| 4 | V still had 81 when it voted | all leaders between 7 and U had it, and a follower deletes only what conflicts with a leader |
| 5 | U's leader was at least as up to date as V | otherwise V would have refused |
| 6a | Same last term: its log is at least as long as V's, so it contains 81 | log matching, a contradiction |
| 6b | Higher last term: the leader that created that last entry had 81, so U's leader has it too | log matching, a contradiction |

- **Each step uses one rule of this page.** Step 3 needs the durable term, step 2 the durable vote and entry, step 5 the vote check, step 1 the commit rule for older terms. Remove one flush and the proof has a hole at exactly that line.
- **What the proof doesn't cover**: disks that return wrong data ([Corrupt Log Entries](#op-27)), changes of the member list ([Membership Changes & Learners](#op-23)), and any promise about time. Raft is safe with arbitrarily bad clocks. It only stops making progress.

Sources: [[1]](#r1)

<a id="op-23"></a>
## `OP-23` Membership Changes & Learners
<!-- Operations | What the paper leaves to you | How to replace a server without two majorities, and why an empty voter is a danger -->
Vera moves away, and Emil takes her place. Until everybody has heard of it, some treasurers count with Vera and others with Emil. Servers, too, switch to a new member list at different moments. For a while two groups could each find a majority under their own list and elect two leaders. There are two ways out: change so little that all majorities overlap, or ask both majorities.

- **One at a time.** Going from 4 to 5 voters, a majority of 3 of 4 and one of 3 of 5 always share a server. That holds only if one list follows the other, and [the bug of 2015](#rc-36) is about just that.
- **Joint consensus.** For a while every decision needs a majority of the old list and one of the new list. It allows any change at once and never had this bug.

Which one to use is a question of zones. S1's machine is replaced by S6 in the same zone A, and then zone A fails (**calc**):

| Way | Voters in between | Majority | Left without zone A | Result |
|---|---|---:|---|---|
| Add S6, then remove S1 | 6, three of them in A | 4 | S3, S4, S5 | 3 < 4, writes stop |
| Remove S1, then add S6 | 4 | 3 | S3, S4, S5 | works, but one more crash stops it |
| Joint | old 5 and new 5 | 3 and 3 | S3, S4, S5 | 3 in both, works |

CockroachDB moved to joint consensus for this reason: swapping a replica inside a region briefly put two of its copies there.

**A new server is empty.** It has nothing in its log, but as a voter it raises the majority at once. Until it has caught up, the group has more to wait for and no more help. A *learner* gets the log and has no vote.

| Group of 3, one voter is down | Voters | Majority | Servers with the full log | Writes |
|---|---:|---:|---:|---|
| before | 3 | 2 | 2 | work |
| add an empty voter | 4 | 3 | 2 | **stop** until it has caught up |
| add it as a learner | 3 | 2 | 2 | work |
| promote it when it's level | 4 | 3 | 3 | work |

- **How long is the gap?** With 8 GB of state at 100 MB/s (**set**) it is 80 s.
- **When is it level?** The dissertation copies in rounds. Each round sends what the leader had at its start, so each is shorter than the last. If the last of a fixed number, such as 10, takes less than an election timeout, the server may vote.
- **The other trap is a typing error.** `etcdctl member add` takes effect before the new process starts. In a cluster of 1, a wrong address raises the majority to 2 and stops the cluster at once. A learner with a wrong address does no harm.
- **Replacing a dead server**: remove first, then add. The other order goes through the second row.
- **The removed server** may never learn that it's out, because nobody sends it anything. It times out and asks for votes with ever higher terms. Comparing logs doesn't stop it, because its log can be new enough. The others must refuse for as long as they hear a leader, which in etcd is CheckQuorum's work ([PreVote & CheckQuorum](#le-20)).

**If a majority is gone for good**, for example 3 of 5 disks, Raft can't go on, and that's right: nobody left can know what the others had confirmed. People have to decide then. They build a new cluster from a backup (`etcdutl snapshot restore`) or from one survivor (`--force-new-cluster`), and whatever was confirmed but isn't in there is lost. So keep backups, and practise it before you need it.

Sources: [[1]](#r1)[[2]](#r2)[[14]](#r14)[[18]](#r18)[[34]](#r34)[[35]](#r35)


<a id="op-24"></a>
## `OP-24` Snapshots
<!-- Operations |  | When to cut the log, and how to send 8 GB without chasing your own tail -->
At the end of the year a club starts a new cash book, and its first line is the balance of the old one. The log grows forever, the state doesn't. A server writes its state to disk together with the index and term of the last entry in it, and drops the log up to there. The trouble starts when a slow follower needs an entry that has been dropped. Then it has to get the whole state.

| Step (**calc**, 1,000 entries/s, 100 MB/s, both **set**) | Value |
|---|---:|
| etcd takes a snapshot every 10,000 entries | every 10 s |
| It keeps 5,000 older entries for slow followers | covers a pause of 5 s |
| Sending 8 GB, the largest size that etcd advises | 80 s |
| New entries during the transfer | 80,000 |
| How much of that the kept entries cover | 6 % |

- **The loop**: the follower finishes loading, asks for the next entry, and that one was dropped long ago. It needs a new snapshot, and so on. etcd therefore pauses the dropping of entries while it sends a snapshot.
- **Heartbeats go on during the transfer.** The paper's `InstallSnapshot` sends chunks, and each one also resets the follower's election timer.
- **Every server takes its own snapshots.** Having the leader send them to everyone would waste the network for data the followers can write themselves.
- **Last index and last term must be in it**, because the next `AppendEntries` is checked against exactly that entry. So must the member list as of that index: the entries that changed it are dropped with the log.

Sources: [[1]](#r1)[[2]](#r2)[[13]](#r13)[[27]](#r27)

<a id="op-25"></a>
## `OP-25` Linearizable Reads (ReadIndex, Leases)
<!-- Operations |  | What a correct read costs, and what each method trusts -->
At six in the evening somebody asks Vera for Ana's balance. She looks into her book and answers honestly, and she's wrong, because Mina has been leading for two hours. A leader that answers a read from memory may have been replaced without knowing it, and then the balance is old. So a read needs proof that S1 is still the leader. There are three prices for that proof.

| Read | Network | Flush | Wait (**calc**) | Trusts |
|---|---|---|---:|---|
| As a log entry | 1 round trip | yes | 1.5 ms | nothing extra |
| ReadIndex | 1 round trip, shared by all waiting reads | no | 0.6 ms | nothing extra |
| ReadIndex, answered by a follower | the same plus one to ask the leader | no | 1.2 ms | nothing extra |
| Leader lease | none | no | 0 ms | that clocks run at nearly the same speed |
| Any server, no check | none | no | 0 ms | nothing, and the answer may be old |

**ReadIndex**: 1. The leader has committed an entry of its own term, the no-op. 2. It notes its commit index, here 81. 3. It sends heartbeats and waits for a majority. 4. It waits until entry 81 is applied. 5. It answers. Step 3 proves that nobody else was leader when the heartbeats left.

**Leader lease**: a majority answered the heartbeat sent at time t. None of them starts an election before t + 150 ms, and none may vote for another server before that either. Until then S1 reads without asking. The second half isn't in basic Raft: voters must refuse candidates while they hear a leader, and that's why etcd's package allows leases only together with CheckQuorum. A bound for clock drift has to come off that. TiKV holds its lease for at most 9 s with an election timeout of 10 s, so 10 % of drift and pauses are covered.

- **When it breaks**: the leader's process stops after checking the clock, for example in a [virtual machine](../../../cloud/compute/virtual-machines/README.md) that is being moved, and goes on after the lease is over. The dissertation advises against leases unless the speed is needed, and etcd's raft package has ReadIndex as its default.
- **It happened.** In June 2014 Jepsen cut etcd and Consul in two and read old values from both, although the reads were called consistent: any node that took itself for the leader answered from memory [[28]](#r28). Raft allows two such nodes at once, in different terms.
- Timing and safe margins are in [Leases](../../coordination-services/leases/README.md).

Sources: [[2]](#r2)[[5]](#r5)[[15]](#r15)

<a id="op-26"></a>
## `OP-26` Leadership Transfer
<!-- Operations |  | How a planned restart avoids about 153 ms without a leader -->
Before she goes on holiday, Vera calls Mina: "You're up to date. Ask for votes now." A restart for an update looks like a crash to the others: they wait for a timeout. But the old leader knows that it's about to go. It can tell a successor to skip the wait.

1. S1 stops taking new commands.
2. It brings S3's log level with its own.
3. It sends `TimeoutNow` to S3.
4. S3 starts term 8 at once. S1 sees the higher term and steps down.

| | Crash | Transfer (**calc**) |
|---|---:|---:|
| Detection, counted from the crash | 149 ms at the median: the first timer after 173.9, minus the age of the last heartbeat, 25 | 0.3 ms, one message |
| Election: flush, ask, flush, answer | 2.4 ms | 0.9 + 0.3 + 0.9 + 0.3 = 2.4 ms |
| No-op committed | 1.5 ms | 1.5 ms |
| Together | about 153 ms, with the median of [Randomized Election Timeouts](#le-19) | 4.2 ms |

- **It's always safe**: for S3 it's as if its clock had jumped ahead, and Raft doesn't trust clocks.
- **If S3 doesn't take over** within an election timeout, S1 gives up the transfer and takes commands again.
- **PreVote and leases must know about it.** Voters refuse candidates while they hear a leader, so this election has to carry a mark that it's wanted. And S1 must give up its read lease first.

Sources: [[2]](#r2)[[5]](#r5)

<a id="op-27"></a>
## `OP-27` Corrupt Log Entries
<!-- Operations |  | Why truncating a corrupt log can erase a committed write -->
Coffee on page 79. May Vera tear out everything from there and copy it again from the others? Raft assumes that a disk returns what was written, or nothing. When a checksum fails in the middle of the log, the obvious repair is to cut the log there and fetch the rest again. That breaks the promise "I have this entry" exactly like a missing flush.

```text
Entries 79 to 81 are committed on S1, S2, S3. S4 and S5 are slow and end at 78.

  1. S1 restarts, finds 79 damaged, cuts its log back to 78.
  2. S2 and S3 crash. Only 2 servers are down, so the group must go on.
  3. S1, S4, S5 all end at 78. They elect a leader and write new entries 79 to 81.
  4. S2 and S3 return and overwrite their good copies. Three confirmed writes are gone.
```

| Reaction to a bad checksum | Safe? | Available? |
|---|---|---|
| Stop the server | yes | one server less, until someone steps in |
| Cut the log and go on | **no** | yes |
| Delete everything, rejoin under the same name | **no** | yes |
| Leave, rejoin as a new member | yes | one server less until it has caught up |
| Ask the others for the damaged entry (CTRL) `exp` | yes | yes, as long as one good copy is reachable |

- **Alagappan and others** injected such faults in 2018. They found the loss above in ZooKeeper and in LogCabin, the Raft of the dissertation's author. etcd sometimes stopped the server, which is safe.
- **The damaged end of a log is a different case.** A half-written last entry after a power cut was never confirmed, so it may be cut. The difficulty is telling the two apart.

Sources: [[2]](#r2)[[21]](#r21)

<a id="pe-28"></a>
## `PE-28` Write Latency & Parallel Leader Flush
<!-- Performance | Where the milliseconds go | Latency of one write as a sum, and why the leader needn't wait for its own disk -->
Vera can write line 81 first and then pick up the telephone, or dictate while she writes. The straightforward leader flushes first and sends afterwards, so two flushes stand one after the other. But its disk is only one of five, and it may send at once.

| Case (**calc**) | Flush first, then send | Send and flush in parallel |
|---|---:|---:|
| All disks at p50 | 0.9 + 0.6 + 0.9 = 2.4 ms | 0.6 + 0.9 = 1.5 ms |
| Leader's disk takes 12 ms | 12 + 0.6 + 0.9 = 13.5 ms | 1.5 ms, three followers are enough |
| One follower takes 12 ms | 2.4 ms | 1.5 ms |
| Three of five disks take 12 ms | 13.5 ms | 12 ms if the leader is one of them, otherwise 0.6 + 12 = 12.6 ms |
| Share of writes slower than 12 ms | 1 % | 0.001 % |
| p99 of a commit, about | 12 + 0.6 + 0.9 = 13.5 ms | 0.6 ms + the p89 of one disk, about 4.1 ms |

- **The last two rows**: in the first column one slow flush of the leader is enough, 1 in 100. In the second, 3 of 5 flushes must be slow at once: 10 × 0.01³ × 0.99² + 5 × 0.01⁴ × 0.99 + 0.01⁵ = 9.9 × 10⁻⁶. Turned around, 3 of 5 are slow together in 1 % of the writes if each one is slow in 10.6 %, so the group's p99 is about the p89 of a single disk. The 13.5 ms add the leader's p99 to a follower's median: the leader dominates, because it needs only the second fastest of four followers. All of this assumes that disks are slow independently. Shared storage, the same firmware or one common burst of writes break that.
- **May a leader confirm an entry that isn't on its own disk yet?** Yes, if 3 followers have it. After a crash it simply gets the entry back from them.
- **A smaller write quorum is possible.** Only the election quorum and the write quorum have to share a server, so 2 for writes and 4 for elections work too ([Paxos & Multi-Paxos](../paxos-multi-paxos/README.md) has the proof). S1 then waits for S2 in its own zone alone. The price comes when zone A fails: 3 servers are left, an election needs 4, and the newest writes exist only in the zone that's gone (**calc**).
- **A majority hides slow servers.** This is also why a sick follower goes unnoticed until a second one fails. Watch how far each follower is behind, not only the latency of writes.

Sources: [[2]](#r2)[[4]](#r4)

<a id="pe-29"></a>
## `PE-29` Batching & Pipelining
<!-- Performance |  | How 667 writes/s become tens of thousands on the same disks -->
If ten members call while Vera is still writing, she dictates their ten lines in one call. One write at a time gives 1 / 1.5 ms = 667 per second, and the disks and the network are idle most of the time. A flush costs nearly the same for 1 entry as for 50. So entries that arrive during a flush share the next one.

| Setup (**calc**) | Limit | Entries/s |
|---|---|---:|
| One at a time | 1.5 ms per round | 667 |
| Batches of 50, one after the other | 50 per 1.5 ms | 33,333 |
| Pipelining, 1 entry per flush | 0.9 ms per flush | 1,111 |
| Pipelining, 45 entries per flush | 45 per 0.9 ms | 50,000 |

- **Pipelining** sends the next batch before the last one is confirmed. The limit is then the flush alone, not flush plus round trip. The check of `prevLogIndex` keeps the order right if a message is lost.
- **These limits use the median flush, and a rate follows the mean.** With the slow flushes of our disk the mean is 1.67 ms ([Leader Flapping](#pr-32)). That's 598 flushes per second and not 1,111, and 26,900 entries and not 50,000.
- **Measured**: etcd 3.2 with 3 members and 256-byte values wrote 583 per second with 1 client at 1.6 ms, and 44,341 per second with 1,000 clients at 22 ms. That fits: 1 / 1.6 ms = 625, and 1,000 / 44,341 = 22.6 ms (**calc**).
- **The price is latency under load**, 22 ms instead of 1.6 ms, almost all of it waiting in line.
- **Limits**: LogCabin sends at most 1 MB per message, so that a large one doesn't hold up the heartbeats. TiKV allows 1 MB and 256 messages in flight, CockroachDB 128 messages.

Sources: [[2]](#r2)[[4]](#r4)[[11]](#r11)[[15]](#r15)[[16]](#r16)

<a id="pe-30"></a>
## `PE-30` Multi-Raft
<!-- Performance |  | How one server takes part in 10,000 groups -->
One group has one leader, and so the throughput of one machine. Databases cut their data into ranges and give each its own group. Now each server is in thousands of groups, and doing nothing becomes expensive.

| 10,000 idle groups on our 5 servers, 50 ms heartbeat (**calc**) | Messages/s |
|---|---:|
| Each group on its own: 10,000 × 4 followers × 20/s, and the answers | 1,600,000 |
| One heartbeat per pair of servers: 5 × 4 × 20/s, and the answers | 800 |
| Heartbeat every 2 s like TiKV, still per group | 40,000 |

- **TiKV** sends a heartbeat every 2 s, waits 10 s for an election, and lets idle groups sleep (`hibernate_regions`, on by default).
- **CockroachDB** moved the question "is this server alive?" out of the single groups. Stores watch each other, and a range's leader rests on that shared signal.
- **The disk is shared as well.** If the entries of many groups go into one log file, they share a flush, and batching works even if each group writes little.
- **The price**: one slow server is now a slow leader for thousands of ranges. With 10,000 groups each of 5 servers leads 2,000, and a crash means 2,000 elections at the same time.

Moving and splitting ranges belongs to [Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md).

Sources: [[15]](#r15)[[17]](#r17)

<a id="pr-31"></a>
## `PR-31` etcd, TiKV, CockroachDB & Kafka
<!-- Production | The protocol in real systems | What each one changed, with its defaults -->
All four say Raft, and none runs the paper as it stands. The differences are in timing, in reads, and in who starts the conversation.

| Default in the source code (December 2026) | etcd | TiKV | CockroachDB | Kafka (KRaft) |
|---|---|---|---|---|
| Heartbeat | 100 ms | 2 s | 1 s | none, followers fetch |
| Shortest election timeout | 1 s | 10 s | 2 s, up to 4 s | 2 s without a successful fetch |
| Silence a leader can afford (**calc**) | 0.9 s | 8 s | 1 s | the followers ask, so up to 2 s |
| Against needless elections | PreVote | PreVote | CheckQuorum, which makes PreVote stricter | see the KRaft page |
| Reads | ReadIndex | lease, 9 s | leader lease | see the KRaft page |
| Groups | 1 | thousands | thousands | 1, for metadata |

- **etcd** is the reference: one group, small data, correct reads by default.
- **TiKV and CockroachDB** wait much longer before an election, because they'd rather have one slow range than thousands of needless elections.
- **Kafka turned the direction around.** The follower asks "what comes after offset 81 of epoch 7?" The question holds the consistency check and the confirmation at once. Index and term are called offset and epoch. This log must be flushed before it's confirmed, unlike Kafka's normal topics.
- **The paper's 150 to 300 ms** is the value of a laboratory. etcd starts at 1 s, about 1,700 times the round trip of our zones, because pauses and slow disks are what costs a leader its job, not the network.

Products: [Coordination Stores](../../coordination-services/coordination-stores/README.md), [KRaft](../../log-internals/broker-metadata-quorum/README.md).

Sources: [[8]](#r8)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[19]](#r19)[[20]](#r20)

<a id="pr-32"></a>
## `PR-32` Leader Flapping
<!-- Production |  | How slow disks cost leaders their job, and which timeout loses the least time -->
If Vera needed four hours to write one line, she couldn't call anybody meanwhile, and the others would vote. Here we assume a busy leader whose disk flushes without a pause, and that a long flush also holds up its heartbeats. Leadership changes several times an hour, no machine has crashed, and the network is fine. Most often it's the disk. If the leader has to flush before it can go on, a long flush delays its heartbeats, and the followers take it for dead.

| Setting | Heartbeat | Shortest timeout | A stall of this length can cost the leader its job (**calc**) |
|---|---:|---:|---:|
| Reference cluster | 50 ms | 150 ms | 100 ms, 8 times the p99 flush. 150 ms always does |
| etcd default | 100 ms | 1,000 ms | 900 ms, 75 times |
| etcd across regions, round trip 115 ms | 115 ms | 1,150 ms | 1,035 ms |

**Eight times the p99 sounds safe and isn't.** The disk flushes 2.15 million times an hour, so what counts is one flush in a million. A lognormal curve through our two points, 0.9 ms at p50 and 12 ms at p99, has 12 flushes in a million above 100 ms. The program `flap.py` in this folder takes the first of the four followers' timers, subtracts the age of the last heartbeat, and counts the flushes that last longer:

| Timers drawn from | Heartbeat | False elections a year, our disk | Without a leader, a year | False elections a year, disk with p99 of 5 ms |
|---|---:|---:|---:|---:|
| 150 to 300 ms, the paper | 50 ms | 49,500 = 5.7 an hour | 2.5 h | 0.14 |
| 300 to 600 ms | 50 ms | 1,310 | 473 s | 0.00004 |
| 500 to 1,000 ms | 50 ms | 81 | 50 s | none |
| 1 to 2 s, like etcd's default of 10 to 19 ticks | 100 ms | 1.7 | 3.3 s | none |
| 1.5 to 3 s | 100 ms | 0.14 | **2.0 s** | none |
| 3 to 6 s | 100 ms | 0.001 | 3.6 s | none |

![Three lines over the shortest timeout. False alarms fall steeply, the cost of a real crash rises slowly, and their sum is lowest near 1,500 ms](./figures/timeout.svg)
*Figure 15: With this disk 150 ms costs 2.5 hours a year, and 1,500 ms costs 2 seconds. Computed by `flap.py curve`, heartbeat 50 ms, one real crash a year, and a leader that flushes without a pause.*

One row by hand: with etcd's default the first of four timers rings after 1.2 s on average. 1.7 false elections and one real crash a year (**set**) make 2.7 × 1.2 s = 3.3 s without a leader. Shorter timers lose more to false alarms, longer ones more to the real crash, and the best value for this disk is near 1.5 s. Real disks stall more often than a lognormal curve says, so measure yours.

| etcd metric | What it says |
|---|---|
| `wal_fsync_duration_seconds` | should stay below 10 ms at p99. Our 12 ms is already above that |
| `leader_changes_seen_total` | should stand still. Each step costs about one election timeout of writes |
| `proposals_pending` | grows while there's no leader or the disk can't follow |

- **Order of repair**: give the log its own disk or take the [noisy neighbor](../../../system-design/multi-tenancy/noisy-neighbors/README.md) off it. The last column shows why: with a p99 of 5 ms even the paper's timers hold, and a real crash is still noticed in a fifth of a second. Then look at CPU and pauses. Only then raise the timeout.
- **The smallest safe timeout (calc)** is the heartbeat plus the longest stall that the leader should survive plus one way. For a stall of 500 ms that's 50 + 500 + 0.3 = 551 ms, more than three times the 150 ms of the paper.
- **A longer timeout has a price**: a real crash takes just as much longer to notice. etcd advises a heartbeat near the round trip and an election timeout of at least 10 round trips, at most 50 s.
- **A disk can be too slow and still alive.** A leader whose flush takes a minute, but which goes on sending heartbeats, would keep its job and confirm nothing. That's why etcd ties its heartbeats to the disk.

Sources: [[9]](#r9)[[10]](#r10)[[12]](#r12)

<a id="pr-33"></a>
## `PR-33` Raft vs Multi-Paxos
<!-- Production |  | What a log without gaps makes easy, and what it costs -->
Both keep a log with a leader and a majority, and in normal operation they send the same messages. Howard and Mortier wrote both in the same words in 2020 and found that they really differ in one thing: how a leader is chosen.

| | Raft | Multi-Paxos |
|---|---|---|
| Who may lead | only a server whose log is up to date | any server |
| Where missing entries come from | the leader has them all already | the votes bring them along |
| An old entry under a new leader | keeps its term | gets the new leader's term |
| When an old entry counts as committed | once an entry of the current term covers it | once it's on a majority under the new term |
| Gaps in the log | never | possible in many variants |
| Votes per term | one vote per server | terms are split among the servers, no two share one |

- **What Raft gains**: a vote is a few bytes, however long the logs are. And (term, index) names the same command forever, which makes debugging and proofs simpler.
- **What it costs**: the best placed server can't lead if it's one entry behind. And without gaps one delayed entry holds up all later ones, even if they concern other accounts.
- **Easier to understand?** The study in the paper says so. Howard and Mortier think that much of it is the presentation, not the algorithm.

Paxos itself, with its phases and gaps, is in [Paxos & Multi-Paxos](../paxos-multi-paxos/README.md).

Sources: [[1]](#r1)[[24]](#r24)

<a id="rc-34"></a>
## `RC-34` Cloudflare etcd Outage, 2020
<!-- Real Cases | What broke in the world | How a half-dead switch kept elections running while no server had failed -->
**What people saw.** On 2 November 2020 the control panel of Cloudflare, a company that protects and speeds up websites, was up to 80 times slower than normal, and at times a quarter of the calls to its programming interface failed. The websites themselves were still served. No server had crashed. [[22]](#r22)

**What happened inside.** A switch, the device that connects the servers of a rack, stopped forwarding part of its traffic but didn't go down. If it had died, a second one would have taken over. An etcd cluster of three used it, and one of its three connections was dead: node 1 no longer heard node 3, the leader. Both could still reach node 2.

![Three nodes over time. Node 3's heartbeat reaches node 2 but not node 1. Node 1 asks node 2 for a vote in term 8 and gets a no, because its log is older. Node 2 answers node 3's next heartbeat with term 8, and node 3 steps down](./figures/switch.svg)
*Figure 16: The leader reaches a majority, itself and node 2, and still loses its office. Node 1's higher term travels to it through node 2. The times are those of our reference cluster, rounded to whole milliseconds after 100, and the distances between them aren't to scale.*

So it goes round: node 1 hears nobody and raises the term. Node 2 adopts the term. If entries were written since the cut, node 1's log is older and it gets a no, otherwise a yes. Either way node 3 falls. If node 3 wins the next election, node 1 doesn't hear that either, and it begins again.

| Time (UTC) | Event |
|---|---|
| 14:43 | the switch fails partly |
| 14:44 | etcd errors begin. Without a stable leader the cluster can only be read |
| 14:45 | a program that manages databases, and relies on etcd, makes a copy the new main database. A bug then forces it to rebuild all other copies |
| about 14:49 | the switch recovers by itself after 6 minutes, etcd is fine again |
| 21:20 | the first copy is rebuilt, performance is back to normal |

**The cause.** Plain Raft has no rule against a server that can't hear a healthy leader and calls for votes. In the report's words, "node 1 repeatedly initiated leader elections, voting for itself", while node 2 kept voting for node 3.

**How long should that last?** `switch.py` cuts the same connection in the toy Raft, 100 times with other random timers:

```text
plain Raft  elections won: median 1, at most 4. Calm after 440 ms at the median, 1763 ms at most. S2 leads in the end: 100 of 100
PreVote     elections won: median 0, at most 0. Calm after 0 ms at the median, 0 ms at most. S2 leads in the end: 0 of 100
five servers, S4 reaches only S2, S5 only S3, six minutes:
plain Raft  745 elections won, the last one after 360 s
PreVote     0 elections won, the last one after 0 s
```

- **Three servers with one dead connection calm down by themselves**, usually in under half a second. As soon as S2 is elected, everybody hears the leader, and nobody has a reason to ask again. Cloudflare's cluster didn't find this way out for six minutes. Why its node 2 never led, which version ran and with which settings, is not public.
- **Five servers can go on for ever** if no single one reaches all others, as in the last lines. That's the example of Howard and Abraham. [[23]](#r23)
- **Six minutes became 6 hours and 33 minutes**, says the report. Its own times, 14:43 to 21:20, give 6 h 37 min. Consensus was back when the switch was. The rest was the reaction of a system that took "no leader" for "no database".
- **It wasn't Byzantine for Raft**, although the report has that word in its title. *Byzantine* means that a server lies or tells different servers different things. Here messages were lost between two of them, which is called an omission fault.

**What was changed, and what helps.** PreVote stops it at the first question: node 2 still hears node 3 and refuses. In etcd that refusal needs CheckQuorum too. With both a leader that reaches a majority keeps its office ([PreVote & CheckQuorum](#le-20)). And test it: cut single connections, not whole servers. A test that only kills machines never finds this. Cloudflare fixed the bug that made every copy start anew, and right after the incident it made the automatic change of the main database less eager, because that step did the lasting damage. The report doesn't say whether it changed anything in etcd.

In the club: Vera and Mina can't hear each other, both can hear Hugo, and Mina's impatience reaches Vera through Hugo.

Sources: [[22]](#r22)[[23]](#r23)

<a id="rc-35"></a>
## `RC-35` Roblox Outage, 2021
<!-- Real Cases |  | How leaders that were slow, and not dead, kept a game platform closed for three days -->
**What people saw.** From the afternoon of 28 October 2021 fewer and fewer players could get into the games of Roblox, and then nobody could. It took until 31 October. Roblox and HashiCorp, the maker of the software, published what they found. [[29]](#r29)

**What happened inside.** Roblox's servers find each other through Consul, a store that uses Raft with 5 voters, and 5 more servers that only answer reads. When its writes became slow, services no longer found each other, and the tools that start programs and hand out passwords stood still as well, because they needed Consul too.

| Pacific time | Event |
|---|---|
| 27 October, 14:00 | a new way of sending updates, *streaming*, is switched on for the service that routes traffic, and that service gets 50 % more machines |
| 28 October, 13:37 | one Consul server has a busy processor. The median write takes 2 s, and under 300 ms is normal |
| 16:35 | the number of players has fallen to half |
| 19:00 | most of the cluster is on new machines with 128 cores instead of 64. No better |
| 29 October, 02:00 to 04:00 | everything is stopped and restored from a snapshot. No better |
| 30 October, 15:51 | streaming is off, the median write is back at 300 ms. But some servers are slow whenever *they* are the leader |
| 31 October, 16:45 | all players are back, 73 hours after the start by the report's count |

**The cause was two causes.** Under very many reads and writes, streaming made all of them wait for one single queue inside the program. On the new machines with two processors that got worse. The second one sat in the Raft log itself. Consul kept it in BoltDB, a file that never shrinks: deleted entries leave free pages of 4 kB, and a list says which ones are free. The file was 4.2 GB with 489 MB of data in it. The list named nearly a million free pages, 7.8 MB, and it was written out again with every append.

![Two bars. New entries at most 16 kB, the list of free pages 7,800 kB](./figures/freelist.svg)
*Figure 17: To store at most 16 kB, the leader wrote 7.8 MB more. That's 7,800 / 16 = 488 times as much. Source: the report of Roblox [[29]](#r29).*

- **Raft has no rule that replaces a slow leader.** The slow ones needed 2 to 3 s per write. Elections did happen now and then, but they could hand the office to another slow server, which then kept it. The team got out by keeping certain servers from staying leaders, before it knew why they were slow.
- **The size of the log file depended on its past**, so two servers with equal data had different disks to fight with. Only a look into the file showed it.
- **One group for everything.** Finding services, passwords and starting programs all hung on one cluster, and the monitoring needed it as well.

**What was changed.** The files were compacted. In January 2022 Roblox was testing a Consul version in which BoltDB is replaced by its successor bbolt, whose free list doesn't grow like that. Its monitoring no longer depends on Consul, and some critical services were moved to a cluster of their own. Consul has since got another store for its log: plain files, written only at the end, of which the oldest is deleted as a whole. It needs no free list. [[33]](#r33)

In the club: whoever leads may be slow for ever, as long as they call every hour. And before each new line they copy out a list of all the empty pages they've ever had.

Sources: [[29]](#r29)[[33]](#r33)

<a id="rc-36"></a>
## `RC-36` Single-Server Membership Bug, 2015
<!-- Real Cases |  | How a simpler way to change members could erase a committed entry -->
**What people saw.** Nothing, and that's the point. Ongaro's dissertation of 2014 describes how to change the member list by one server at a time, which is simpler than joint consensus. On 10 July 2015 he wrote to the Raft mailing list that this way isn't safe. Huanchen Zhang had found the case with pen and paper. [[3]](#r3)

**What happens inside.** A server uses the newest member list in its log, whether that entry is committed or not (etcd waits until it's applied). The start is a list of four, C = S1 to S4. Two leaders in two terms each change it by one server: D = C with S5, and E = C without S1.

![Three states of the member list on S1 to S5. In term 1 S1 and S5 have D, the others C. In term 2 S2 and S3 have E. In term 3 all have D](./figures/members.svg)
*Figure 18: E was committed in term 2 and is gone in term 3. D and E never followed each other, so their majorities needn't overlap.*

| Term | What happens | Majority |
|---:|---|---|
| 1 | S1 leads, appends D, copies it to S5 only, then goes offline | D isn't committed |
| 2 | S2 leads with votes from S2, S3 and S4. It appends E and copies it to S3 | E has three members, S2 to S4. 2 of 3 have it: committed |
| 3 | S1 is back and still uses D. It gets votes from S1, S4 and S5 | 3 of 5: S1 leads and overwrites E |

**The cause** is one missing condition. A majority of three (S2 to S4) and one of five (S1 to S5) can miss each other: S2 and S3 here, S1, S4 and S5 there. The argument "neighboring lists always overlap" was right, but D and E aren't neighbors. Both are neighbors of C.

**What was changed.** One line: a leader may append a member list only after it has committed an entry of its own term, in practice after its no-op. S2 would first have needed an entry of term 2 on 3 of the 4 servers of C. With S1 away these are S2, S3 and S4. All three then end in term 2 and refuse S1, which ends in term 1, and S1 is left with two votes, its own and S5's. etcd and CockroachDB also offer joint consensus.

No loss of data in a real system is reported there. **The lesson**: an argument that sounds complete can miss a case for a year. How such cases are found by machine is in [TLA+ & Model Checking](../../proving-a-design/tla-plus-model-checking/README.md).

In the club: Vera had told only the newcomer that there are five now, and Hugo meanwhile told the others that there are three. Both could find a "majority".

Sources: [[2]](#r2)[[3]](#r3)

# Build your own
Five servers in one Python program, with a simulated clock and a network that you can cut. Python 3.9 or later is enough. The clock jumps from event to event, so a second takes no time and each run prints the same.

<a id="by-37"></a>
## `BY-37` Votes & Elections
<!-- Build Your Own | Start here | From one voting rule to five servers that find a leader on their own -->
Make a folder with the name `build`, open a terminal in it (the window in which you type commands), and save each program there under the name that stands below it, such as `step1.py`. Each step uses the ones before it, so you only type what's new. The line with `$` is what you type to start it.

**Step 1: who gets a vote?** The three reasons for a no, and nothing else. In Python a `class` describes a kind of thing, here a server with its term, its vote and its log, and `self` is the one server whose function is running. The logs start with 80 old entries, so that the numbers are those of the page.

```python
# Step 1: who gets a vote? Five servers, no network and no clock yet.
class Server:
    CHECK_LOG = True                                  # step 5 switches this rule off

    def __init__(self, name):
        self.name, self.term, self.voted_for = name, 7, "S1"
        self.log = [(0, "")] + [(7, "old")] * 80      # (term, command), entries 1 to 80

    def last(self):
        return self.log[-1][0], len(self.log) - 1     # term and index of the last entry

    def vote(self, term, candidate, last):
        if term > self.term:                          # a new term: the vote is free again
            self.term, self.voted_for = term, None
        if term < self.term or self.voted_for not in (None, candidate):
            return False
        if self.CHECK_LOG and last < self.last():     # its log is older than mine
            return False
        self.voted_for = candidate
        return True


if __name__ == "__main__":
    servers = {name: Server(name) for name in ("S1", "S2", "S3", "S4", "S5")}
    for name in ("S1", "S2", "S3"):
        servers[name].log.append((7, "ana -100"))     # entry 81 reached three of them
    for term, name in ((8, "S4"), (9, "S3")):         # S1 can't be reached any more
        last = servers[name].last()
        yes = [s for s in ("S2", "S3", "S4", "S5") if servers[s].vote(term, name, last)]
        print(f"term {term}: {name} offers {last}, yes from {' '.join(yes)}: {len(yes)} of 5")
```

```text
$ python3 step1.py
term 8: S4 offers (7, 80), yes from S4 S5: 2 of 5
term 9: S3 offers (7, 81), yes from S2 S3 S4 S5: 4 of 5
```

That's Karl and Mina. Python compares two pairs such as (7, 80) and (7, 81) by their first numbers, and only if those are equal by the second. So `last < self.last()` is already the up-to-date rule: first the term, then the index.

**Step 2: a clock, a network and timers.** `Net` keeps a list of future events and always takes the earliest. A message is an event 0.3 ms later. A flush is a wait of 0.9 ms before the answer leaves. `Server` adds the roles.

```python
# Step 2: a clock, a network and timers. Five servers find a leader on their own.
import heapq
import random
import step1

ONE_WAY, FLUSH, BEAT = 0.3, 0.9, 50                   # ms, the values of the reference cluster


class Net:
    """A clock that jumps from event to event, and links that can be cut."""
    def __init__(self, seed=1, quiet=False):
        self.now, self.queue, self.count, self.quiet = 0.0, [], 0, quiet
        self.rng, self.servers, self.broken = random.Random(seed), {}, set()

    def at(self, ms, call, *args):                    # do it in so many ms
        self.count += 1
        heapq.heappush(self.queue, (self.now + ms, self.count, call, args))

    def run(self, until):
        while self.queue[0][0] <= until:
            self.now, _, call, args = heapq.heappop(self.queue)
            call(*args)
        self.now = until

    def send(self, src, dst, kind, *fields):
        if (src, dst) not in self.broken:
            self.at(ONE_WAY, getattr(self.servers[dst], "on_" + kind), src, *fields)

    def cut(self, name, *others):
        self.broken |= {(name, other) for other in others} | {(other, name) for other in others}

    def heal(self):
        self.broken.clear()

    def say(self, text):
        if not self.quiet:
            print(f"{self.now:6.1f}  {text}")


class Server(step1.Server):
    def __init__(self, name, net):
        super().__init__(name)
        self.net, self.role, self.votes, self.timer = net, "follower", set(), 0
        net.servers[name] = self
        self.wait()

    def wait(self, ms=None):                          # a new timer. The old one no longer counts
        self.timer += 1
        self.net.at(ms or self.net.rng.uniform(150, 300), self.on_timeout, self.timer)

    def tell_all(self, kind, *fields):
        for other in self.net.servers:
            if other != self.name:
                self.net.send(self.name, other, kind, *fields)

    def see(self, term):                              # whoever sees a higher term, follows
        if term > self.term:
            self.term, self.voted_for = term, None
            if self.role == "leader":
                self.net.say(f"{self.name} sees term {term} and steps down")
                self.wait()
            self.role = "follower"

    def on_timeout(self, timer):
        if timer == self.timer and self.role != "leader":
            self.role, self.term, self.voted_for = "candidate", self.term + 1, self.name
            self.votes = {self.name}
            self.net.say(f"{self.name} hears no leader, asks in term {self.term} with {self.last()}")
            self.wait()
            self.net.at(FLUSH, self.tell_all, "ask", self.term, self.last())

    def on_ask(self, src, term, last):
        self.see(term)
        yes = self.vote(term, src, last)              # the rule of step 1
        self.net.say(f"  {self.name} says {'yes' if yes else 'no'} to {src}")
        if yes:
            self.wait()                               # only a yes restarts the timer
        self.net.at(FLUSH, self.net.send, self.name, src, "vote", self.term, yes)

    def on_vote(self, src, term, yes):
        self.see(term)
        if yes and self.role == "candidate" and term == self.term:
            self.votes.add(src)
            if len(self.votes) > len(self.net.servers) // 2:
                self.net.say(f"{self.name} leads term {term}, votes from {' '.join(sorted(self.votes))}")
                self.lead()

    def lead(self):
        self.role = "leader"
        self.beat(self.term)

    def beat(self, term):                             # "I'm still here", every 50 ms
        if self.role == "leader" and term == self.term:
            self.tell_all("append", term)
            self.net.at(BEAT, self.beat, term)

    def on_append(self, src, term):
        self.see(term)
        if term == self.term:
            self.role = "follower"
            self.wait()


if __name__ == "__main__":
    net = Net(seed=1)
    for name in ("S1", "S2", "S3", "S4", "S5"):
        Server(name, net)
    net.run(1000)
    print("roles after a second:", {s.name: s.role for s in net.servers.values()})
```

```text
$ python3 step2.py
 170.2  S1 hears no leader, asks in term 8 with (7, 80)
 171.4    S2 says yes to S1
 171.4    S3 says yes to S1
 171.4    S4 says yes to S1
 171.4    S5 says yes to S1
 172.6  S1 leads term 8, votes from S1 S2 S3
roles after a second: {'S1': 'leader', 'S2': 'follower', 'S3': 'follower', 'S4': 'follower', 'S5': 'follower'}
```

From the ring at 170.2 to the leader at 172.6 it takes the 2.4 ms of [Leader Election](#fl-08). Change the `seed` and another server wins. A timer that was replaced still rings, but `on_timeout` sees its old number and ignores it.

<a id="by-38"></a>
## `BY-38` Replication & a Cut-Off Leader
<!-- Build Your Own |  | Add the log and the commit rule, then live through Vera's afternoon -->
**Step 3: the log.** The leader remembers for each server what to send next (`next`) and what it surely has (`match`). `saved` is the commit rule: an entry counts once a majority has it, and only if it's from the leader's own term. An older one counts together with it, which is why Mina wrote an empty line first ([Figure 14](#sp-21)). A follower that refuses names its commit index, because everything up to there is certainly right. That's simpler than etcd's search, and takes one round trip too.

```python
# Step 3: the log. An entry counts as soon as a majority has it.
import step2
from step2 import FLUSH, BEAT, Net


class Server(step2.Server):
    def __init__(self, name, net):
        super().__init__(name, net)
        self.commit, self.accounts = 80, {"ana": 500, "paul": 200}

    def lead(self):
        self.next = {s: len(self.log) for s in self.net.servers}     # what to send next
        self.match = {s: 0 for s in self.net.servers}                # what each one has
        self.propose("no-op")                         # an entry of its own term comes first
        self.role = "leader"
        self.net.at(BEAT, self.beat, self.term)

    def propose(self, command):
        self.log.append((self.term, command))
        self.net.say(f"{self.name} appends {self.last()} {command!r}")
        for other in self.net.servers:
            self.send_log(other)
        self.net.at(FLUSH, self.saved, self.name, len(self.log) - 1, self.term)

    def send_log(self, to):
        if to != self.name:
            prev = self.next[to] - 1
            self.net.send(self.name, to, "append", self.term, prev, self.log[prev][0],
                          self.log[prev + 1:], self.commit)

    def beat(self, term):
        if self.role == "leader" and term == self.term:
            for other in self.net.servers:
                self.send_log(other)
            self.net.at(BEAT, self.beat, term)

    def on_append(self, src, term, prev, prev_term, entries, commit):
        super().on_append(src, term)                  # step 2: a leader is there
        if term < self.term:
            return self.net.send(self.name, src, "appended", self.term, False, 0)
        if prev >= len(self.log) or self.log[prev][0] != prev_term:
            assert prev > self.commit, "the leader lacks an entry that is committed here"
            return self.net.send(self.name, src, "appended", term, False, self.commit)
        for i, entry in enumerate(entries, prev + 1):
            if i < len(self.log) and self.log[i][0] != entry[0]:
                self.net.say(f"{self.name} crosses out {self.log[i]} at {i}")
                del self.log[i:]
            if i == len(self.log):
                self.log.append(entry)
        have = prev + len(entries)
        self.learn(min(commit, have))
        self.net.at(FLUSH if entries else 0, self.net.send, self.name, src, "appended", term, True, have)

    def on_appended(self, src, term, yes, have):
        self.see(term)
        if yes:
            self.saved(src, have, term)
        elif self.role == "leader" and term == self.term:
            self.next[src] = have + 1                 # go back to what it's sure of
            self.send_log(src)

    def saved(self, who, index, term):
        if self.role == "leader" and term == self.term:
            self.match[who] = max(self.match[who], index)
            self.next[who] = max(self.next[who], index + 1)
            half = len(self.match) // 2
            safe = sorted(self.match.values(), reverse=True)[half]    # a majority has it
            if self.log[safe][0] == self.term:        # count copies of the own term only
                self.learn(safe)

    def learn(self, index):
        while self.commit < index:
            self.commit += 1
            self.apply(self.log[self.commit][1])
            if self.role == "leader":
                self.net.say(f"{self.name}: entry {self.commit} is committed")

    def apply(self, command):
        if command != "no-op":
            who, amount = command.split()
            self.accounts[who] += int(amount)


def cluster(n=5, seed=1, quiet=False, kind=Server):
    net = Net(seed, quiet)
    s = [kind(f"S{i + 1}", net) for i in range(n)]
    s[0].role, s[0].next, s[0].match = "leader", dict.fromkeys(net.servers, 81), dict.fromkeys(net.servers, 80)
    net.at(BEAT, s[0].beat, 7)                        # S1 leads term 7
    return net, s


def show(net):
    for s in net.servers.values():
        tail = "  ".join(f"{i}:({t}, {c})" for i, (t, c) in enumerate(s.log) if i > 80)
        print(f"        {s.name} term {s.term} {s.role:9} commit {s.commit}  {tail}")


if __name__ == "__main__":
    net, s = cluster()
    s[0].propose("ana -100")
    net.run(60)
    show(net)
```

```text
$ python3 step3.py
   0.0  S1 appends (7, 81) 'ana -100'
   1.5  S1: entry 81 is committed
        S1 term 7 leader    commit 81  81:(7, ana -100)
        S2 term 7 follower  commit 81  81:(7, ana -100)
        S3 term 7 follower  commit 81  81:(7, ana -100)
        S4 term 7 follower  commit 81  81:(7, ana -100)
        S5 term 7 follower  commit 81  81:(7, ana -100)
```

1.5 ms, as in [Entry Commit Timeline](#fl-07). The run stops at 60 ms, after the heartbeat of 50 ms told the followers the commit index.

**Step 4: cut the network and watch.** The timers of S3 and S4 are set by hand, so that they ring at 190 and 160 ms.

```python
# Step 4: cut the leader off in the middle of entry 81, and watch.
from step3 import cluster, show

net, (s1, s2, s3, s4, s5) = cluster()
net.cut("S1", "S4", "S5")
s1.propose("ana -100")                                # reaches S2 and S3 ...
net.cut("S1", "S2", "S3")                             # ... and now S1 is alone
net.run(1)
s3.wait(189)                                          # the timers of the page: 190 and 160 ms
s4.wait(159)
net.run(100)
s1.propose("paul -50")                                # S1 still takes itself for the leader
net.run(345)
show(net)
print("        S1 is connected again")
net.heal()
net.run(400)
show(net)
assert all(s.log[81:] == [(7, "ana -100"), (9, "no-op")] for s in net.servers.values())
```

```text
$ python3 step4.py
   0.0  S1 appends (7, 81) 'ana -100'
 100.0  S1 appends (7, 82) 'paul -50'
 160.0  S4 hears no leader, asks in term 8 with (7, 80)
 161.2    S2 says no to S4
 161.2    S3 says no to S4
 161.2    S5 says yes to S4
 190.0  S3 hears no leader, asks in term 9 with (7, 81)
 191.2    S2 says yes to S3
 191.2    S4 says yes to S3
 191.2    S5 says yes to S3
 192.4  S3 leads term 9, votes from S2 S3 S4
 192.4  S3 appends (9, 82) 'no-op'
 194.5  S3: entry 81 is committed
 194.5  S3: entry 82 is committed
        S1 term 7 leader    commit 80  81:(7, ana -100)  82:(7, paul -50)
        S2 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S3 term 9 leader    commit 82  81:(7, ana -100)  82:(9, no-op)
        S4 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S5 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S1 is connected again
 350.6  S1 sees term 9 and steps down
 392.7  S1 crosses out (7, 'paul -50') at 82
        S1 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S2 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S3 term 9 leader    commit 82  81:(7, ana -100)  82:(9, no-op)
        S4 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
        S5 term 9 follower  commit 82  81:(7, ana -100)  82:(9, no-op)
```

Compare it with Figure 10. In the middle S1 still says `leader` and has Paul's entry, with commit index 80. It never learned that its entry 81 was safe.

<a id="by-39"></a>
## `BY-39` Break It
<!-- Build Your Own |  | Switch off one rule, lose Ana's money, and let random cuts find the mistake -->
**Step 5: without the up-to-date rule.** This time S1 confirms entry 81 before it's cut off. Ana has her yes.

```python
# Step 5: break it. Without the up-to-date rule a confirmed entry disappears.
from step3 import Server, cluster, show

for rule in (True, False):
    Server.CHECK_LOG = rule
    print("up-to-date rule", "on" if rule else "off")
    net, (s1, s2, s3, s4, s5) = cluster()
    for lonely in ("S4", "S5"):
        net.cut(lonely, "S1", "S2", "S3")
    s1.propose("ana -100")
    net.run(10)                                       # S1, S2, S3 have it: Ana hears yes
    s3.wait(180)
    s4.wait(150)
    net.heal()
    net.cut("S1", "S2", "S3", "S4", "S5")
    net.run(240)
    show(net)
```

```text
$ python3 step5.py
up-to-date rule on
   0.0  S1 appends (7, 81) 'ana -100'
   1.5  S1: entry 81 is committed
 160.0  S4 hears no leader, asks in term 8 with (7, 80)
 161.2    S2 says no to S4
 161.2    S3 says no to S4
 161.2    S5 says yes to S4
 190.0  S3 hears no leader, asks in term 9 with (7, 81)
 191.2    S2 says yes to S3
 191.2    S4 says yes to S3
 191.2    S5 says yes to S3
 192.4  S3 leads term 9, votes from S2 S3 S4
 192.4  S3 appends (9, 82) 'no-op'
 194.5  S3: entry 81 is committed
 194.5  S3: entry 82 is committed
        S1 term 7 leader    commit 81  81:(7, ana -100)
        S2 term 9 follower  commit 80  81:(7, ana -100)  82:(9, no-op)
        S3 term 9 leader    commit 82  81:(7, ana -100)  82:(9, no-op)
        S4 term 9 follower  commit 80  81:(7, ana -100)  82:(9, no-op)
        S5 term 9 follower  commit 80  81:(7, ana -100)  82:(9, no-op)
up-to-date rule off
   0.0  S1 appends (7, 81) 'ana -100'
   1.5  S1: entry 81 is committed
 160.0  S4 hears no leader, asks in term 8 with (7, 80)
 161.2    S2 says yes to S4
 161.2    S3 says yes to S4
 161.2    S5 says yes to S4
 162.4  S4 leads term 8, votes from S2 S3 S4
 162.4  S4 appends (8, 81) 'no-op'
 162.7  S2 crosses out (7, 'ana -100') at 81
 162.7  S3 crosses out (7, 'ana -100') at 81
 163.9  S4: entry 81 is committed
        S1 term 7 leader    commit 81  81:(7, ana -100)
        S2 term 8 follower  commit 81  81:(8, no-op)
        S3 term 8 follower  commit 81  81:(8, no-op)
        S4 term 8 leader    commit 81  81:(8, no-op)
        S5 term 8 follower  commit 81  81:(8, no-op)
```

With the rule S4 gets two votes and S3 leads. Without it S4 leads and writes its own entry 81 over Ana's. S1 has told her yes, and her entry is left only in the book that nobody asks any more. No error appears anywhere.

**Step 6: test it with chance.** One run by hand shows one mistake. This program makes 300 runs with random cuts, and checks two promises after each step: never two leaders in one term, and never two different entries at the same committed place.

```python
# Step 6: test it. Random cuts, and two promises that have to hold in every run.
import random
from step3 import Server, cluster


class Watched(Server):
    def lead(self):
        self.net.leaders.setdefault(self.term, set()).add(self.name)
        super().lead()

    def learn(self, index):
        super().learn(index)
        for i in range(81, self.commit + 1):          # every server must agree, for ever
            mine = self.log[i] if i < len(self.log) else None
            if self.net.promised.setdefault(i, mine) != mine:
                raise AssertionError("two servers applied different entries")


def run(seed):
    net, servers = cluster(seed=seed, quiet=True, kind=Watched)
    net.leaders, net.promised, net.broken_promise = {}, {}, False
    rng = random.Random(seed)
    try:
        for round in range(30):
            net.heal()
            for name in rng.sample(list(net.servers), 2):          # two servers lose links
                net.cut(name, *rng.sample(list(net.servers), 4))
            for s in servers:
                if s.role == "leader":
                    s.propose(f"ana -{round}")
            net.run((round + 1) * 200)
        net.heal()
        net.run(8000)
    except AssertionError:                            # from here, or from on_append in step 3
        net.broken_promise = True
    twice = any(len(names) > 1 for names in net.leaders.values())
    return len(net.promised), len(net.leaders), twice, net.broken_promise


for rule in (True, False):
    Server.CHECK_LOG = rule
    results = [run(seed) for seed in range(300)]
    print(f"up-to-date rule {'on ' if rule else 'off'}: {sum(r[0] for r in results):,} entries, "
          f"{sum(r[1] for r in results):,} leaders, two leaders in a term: {sum(r[2] for r in results)} runs, "
          f"a confirmed entry changed: {sum(r[3] for r in results)} of 300 runs")
```

```text
$ python3 step6.py
up-to-date rule on : 8,206 entries, 3,341 leaders, two leaders in a term: 0 runs, a confirmed entry changed: 0 of 300 runs
up-to-date rule off: 966 entries, 622 leaders, two leaders in a term: 0 runs, a confirmed entry changed: 300 of 300 runs
```

- **With the rule** no promise was broken in 300 runs. That isn't a proof, but it's how real databases are tested too: cut the network at random and compare what was promised with what's there ([Jepsen Tests](../../proving-a-design/jepsen-tests/README.md)).
- **Without it** every single run fails, and most of them early. That's why there are so few entries: a run ends at its first broken promise.
- **Two leaders in one term never appear**, also without the rule. That promise hangs on another one, one vote per term.

What the toy leaves out: crashes with a lost memory, snapshots, member changes, reads, and real disks. A flush here is only a wait.

<a id="by-40"></a>
## `BY-40` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that run -->
**1. Even numbers.** Which groups of 3, 4, 5 and 6 servers still confirm an entry if one server is cut off, and which if two are? Guess first.

<details><summary>Answer</summary>

The file is `build/answer1.py`:

```python
# Exercise 1: which groups still confirm an entry when one or two servers are cut off?
from step3 import cluster

for n in (3, 4, 5, 6):
    for lonely in (1, 2):
        net, s = cluster(n, quiet=True)
        for server in s[-lonely:]:
            net.cut(server.name, *net.servers)
        s[0].propose("ana -100")
        net.run(60)
        print(f"{n} servers, {lonely} cut off: {'confirmed' if s[0].commit == 81 else 'waits'}")
```

```text
3 servers, 1 cut off: confirmed
3 servers, 2 cut off: waits
4 servers, 1 cut off: confirmed
4 servers, 2 cut off: waits
5 servers, 1 cut off: confirmed
5 servers, 2 cut off: confirmed
6 servers, 1 cut off: confirmed
6 servers, 2 cut off: confirmed
```

4 behaves like 3, and 6 like 5. The extra server only raises the majority.
</details>

**2. The second try.** Ana's app got no answer and sends its command again. Both copies are committed. Change the state machine so that she pays only once.

<details><summary>Answer</summary>

Give each command a number of its own, and let the state machine remember which ones it has carried out. The memory is part of the state, so it's equal on every server and has to go into the snapshot.

The file is `build/answer2.py`:

```python
# Exercise 2: Ana's app got no answer and sends the same command again.
import step3


class Server(step3.Server):
    def __init__(self, name, net):
        super().__init__(name, net)
        self.done = set()                             # part of the state, the same on every server

    def apply(self, command):
        if "#" in command:
            command, order = command.split(" #")
            if order in self.done:
                return
            self.done.add(order)
        super().apply(command)


for kind, command in ((step3.Server, "ana -100"), (Server, "ana -100 #T1")):
    net, s = step3.cluster(quiet=True, kind=kind)
    s[0].propose(command)
    net.run(10)
    s[0].propose(command)
    net.run(60)
    print(f"{command!r} sent twice: {len(s[2].log) - 81} entries, Ana has {s[2].accounts['ana']}")
```

```text
'ana -100' sent twice: 2 entries, Ana has 300
'ana -100 #T1' sent twice: 2 entries, Ana has 400
```

Both entries stay in the log. Only the second one does nothing. Raft can't do this for you, because for the log they're two different entries.
</details>

**3. PreVote.** Three servers, and S3 can speak but hears nobody. Count the leaders of six minutes. Then add *PreVote*: before a server raises the term, it asks the others whether they would vote for it at all, and whoever has just heard a leader doesn't answer. [Level 3](#le-20) explains what that's good for.

<details><summary>Answer</summary>

The file is `build/answer3.py`:

```python
# Exercise 3: PreVote. Three servers, S1 leads, and one link is broken.
import step3


class Server(step3.Server):
    heard = 0.0

    def on_append(self, src, term, *rest):
        if term >= self.term:
            self.heard = self.net.now                 # a leader has called
        super().on_append(src, term, *rest)

    def on_timeout(self, timer):
        if timer == self.timer and self.role != "leader":
            self.maybe = {self.name}                  # ask first, and leave the term alone
            self.wait()
            self.tell_all("preask", self.term + 1, self.last())

    def on_preask(self, src, term, last):
        quiet = self.role != "leader" and self.net.now - self.heard >= 150
        if quiet and term > self.term and last >= self.last():
            self.net.send(self.name, src, "preyes", term)

    def on_preyes(self, src, term):
        if self.role != "leader" and term == self.term + 1:
            self.maybe.add(src)
            if len(self.maybe) > len(self.net.servers) // 2:
                super().on_timeout(self.timer)        # now the real election


def six_minutes(kind, *broken):
    leaders = []

    class Counted(kind):
        def lead(self):
            leaders.append(self.name)
            super().lead()

    net, s = step3.cluster(3, quiet=True, kind=Counted)
    net.broken |= set(broken)
    net.run(360_000)
    return len(leaders), max(x.term for x in s)


if __name__ == "__main__":
    for what, broken in (("S1 and S3 don't hear each other", [("S1", "S3"), ("S3", "S1")]),
                         ("S3 can speak but hears nobody", [("S1", "S3"), ("S2", "S3")])):
        for name, kind in (("plain Raft", step3.Server), ("PreVote", Server)):
            print("%s, %-10s %5d new leaders in 6 minutes, highest term %d" % (what, name, *six_minutes(kind, *broken)))
```

```text
S1 and S3 don't hear each other, plain Raft     2 new leaders in 6 minutes, highest term 11
S1 and S3 don't hear each other, PreVote        0 new leaders in 6 minutes, highest term 7
S3 can speak but hears nobody, plain Raft   717 new leaders in 6 minutes, highest term 1615
S3 can speak but hears nobody, PreVote        0 new leaders in 6 minutes, highest term 7
```

With one dead connection plain Raft finds S2, which reaches both, and stays there. With a deaf server it never ends: S3 raises the term, the leader falls, a new one is elected, and S3 doesn't hear that either.
</details>

**4. Figure 8 of the paper**, which is [Figure 14](#sp-21) here. Entry 2 of term 2 is on three of five disks, and S5 ends in term 3. Show with step 1 alone that S5 can win, and that it can't if S1 also copied an entry of its own term.

<details><summary>Answer</summary>

The file is `build/answer4.py`:

```python
# Exercise 4: Figure 8 of the paper. Entry 2 of term 2 is on three of five disks, and still not safe.
from step1 import Server

for own_term_entry in (False, True):
    s = {}
    for name, terms in (("S1", [1, 2]), ("S2", [1, 2]), ("S3", [1, 2]), ("S4", [1]), ("S5", [1, 3])):
        s[name] = Server(name)
        s[name].term, s[name].log = 4, [(0, "")] + [(t, "x") for t in terms]
        if own_term_entry and name in ("S1", "S2", "S3"):
            s[name].log.append((4, "x"))              # S1 also copied an entry of its own term 4
    copies = sum(len(x.log) > 2 and x.log[2][0] == 2 for x in s.values())
    yes = [n for n in ("S2", "S3", "S4", "S5") if s[n].vote(5, "S5", s["S5"].last())]    # S1 has crashed
    result = "leads and overwrites entry 2" if len(yes) >= 3 else "can't lead"
    print(f"entry of term 4 on a majority: {own_term_entry!s:5}  copies of entry 2: {copies}  "
          f"S5 gets {len(yes)} votes and {result}")
```

```text
entry of term 4 on a majority: False  copies of entry 2: 3  S5 gets 4 votes and leads and overwrites entry 2
entry of term 4 on a majority: True   copies of entry 2: 3  S5 gets 2 votes and can't lead
```

The number of copies is 3 both times. What makes the difference is the entry of term 4 behind it.
</details>

The other programs of this page: `python3 split_vote.py` prints the table of split votes, `python3 flap.py` the one of false elections (it needs numpy), `python3 switch.py` the replay of the Cloudflare case, and `python3 wire.py` the bytes of all messages.

# Reference
For looking up: the common mistakes, the formulas, the words and the sources.

<a id="rf-41"></a>
## `RF-41` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| Any entry that's on a majority of disks is committed | Only if it's from the term of the leader who counts, or lies below such an entry ([Figure 8](#sp-21)) |
| The longest log wins the election | The last term decides first. 95 entries lose against 81 ([RequestVote](#me-14)) |
| Raft never has two leaders | Never two in the same term. An old one can go on for hours in an older term, and it can't commit anything |
| A timeout means that the write failed | It means unknown. The entry may be safe, lost, or saved later ([Leader Crash](#sl-13)) |
| What the leader answers is always current | Only after it has made sure that it's still the leader ([Linearizable Reads](#op-25)) |
| More servers make it faster | Each write goes through one leader and to all others. More servers survive more, and write no faster |
| A short election timeout means less time without a leader | With slow disks it means more. With our disk and a busy leader 150 ms cost 2.5 hours a year, and 1,500 ms cost 2 seconds ([Leader Flapping](#pr-32)) |
| If a majority can talk to each other, there's always a leader | Not in plain Raft. It needs PreVote and CheckQuorum ([PreVote](#le-20)) |
| A leader with a problem gets replaced | Only if it falls silent. A slow one stays ([Roblox](#rc-35)) |

<a id="rf-42"></a>
## `RF-42` Formulas & Constants
<!-- Reference |  | Quorums, timeouts and throughput with worked numbers -->
| Quantity | Formula | Reference cluster |
|---|---|---:|
| Majority | ⌊n / 2⌋ + 1 | 3 |
| Crashes survived | ⌊(n - 1) / 2⌋ | 2 |
| Write, leader flush in parallel | round trip + flush | 1.5 ms |
| Write, leader flushes first | flush + round trip + flush | 2.4 ms |
| Election, after the timeout | 2 × (flush + one way) | 2.4 ms |
| Earliest of k timers, mean | low + spread / (k + 1), k = 4 | 180 ms |
| Split vote with fixed delays, 4 alive of 5 | 6x² - 8x³ + 3x⁴, x = (flush + one way) / spread | 0.04 % |
| Entries/s with pipelining | entries per flush / mean flush time | 598 × batch, 1,111 × batch with the median |
| Stall that costs the leader its job | shortest timeout - heartbeat | 100 ms |
| Terms after isolation | time / 225 ms | 4.4 per second |

| Voters | Majority | Crashes survived |
|---:|---:|---:|
| 3 | 2 | 1 |
| 4 | 3 | 1 |
| 5 | 3 | 2 |
| 6 | 4 | 2 |
| 7 | 4 | 3 |

An even number needs one more copy and survives nothing extra. The general arithmetic is in [Quorums](../../replication-mechanics/quorums/README.md). The paper's timing rule is: time to reach everyone ≪ election timeout ≪ time between failures. Here 1.5 ms at p50 and about 4 ms at p99, against 150 ms and months.

Sources: [[1]](#r1)

<a id="rf-43"></a>
## `RF-43` Glossary
<!-- Reference |  | Terms with their place in the club -->
| Term | Meaning | In the club |
|---|---|---|
| Term | number of a leader's time in office, only goes up | period 7, 8, 9 |
| Entry | one command with its term and index | a numbered line in the cash book |
| Appended, committed, applied | in one log, in every future leader's log, carried out | written, booked, Ana's page changed |
| Commit index | number up to which everything is committed | "up to line 81 it's booked" |
| Heartbeat | message that only says that the leader is there | the call every hour |
| Election timeout | silence after which a follower wants to lead | the patience of three to six hours |
| Split vote | nobody reaches a majority in a term | two ask at the same moment, and each has some of the votes |
| PreVote | asking for votes without raising the term | "would you vote for me, if I asked?" |
| CheckQuorum | a leader steps down when it can't reach a majority | Vera notices that nobody answers, and stops |
| No-op | empty first entry of a new leader | Mina's empty line 82 |
| ReadIndex | commit index that a read must wait for | "read it to me, but only from line 81 on" |
| Learner | gets the log, has no vote | a trainee who writes along |
| Snapshot | state up to an index, replaces the log before it | the closing balance of the old book |
| Joint consensus | two member lists at once, a majority of each | old and new treasurers both have to agree |
| State machine | carries out the committed commands in order | whoever keeps the members' balances |

<a id="rf-44"></a>
## `RF-44` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Ongaro, Ousterhout, "In Search of an Understandable Consensus Algorithm (Extended Version)", 2014 [link](https://raft.github.io/raft.pdf) | `read` |
| <a id="r2"></a>2 | Ongaro, "Consensus: Bridging Theory and Practice", dissertation, Stanford, 2014 [link](https://raw.githubusercontent.com/ongardie/dissertation/0c10ea1b53d73bf6d163bdde8e4141a1cbd8f36a/stanford.pdf) | `read` |
| <a id="r3"></a>3 | Ongaro, "bug in single-server membership changes", raft-dev, 10 July 2015 [link](https://groups.google.com/g/raft-dev/c/t4xj6dJTP6E) | `read` |
| <a id="r4"></a>4 | etcd-io/raft, README [link](https://raw.githubusercontent.com/etcd-io/raft/2acdff9d79e3242acdf7ed1e9a556e1f7f5024e8/README.md) | `read` |
| <a id="r5"></a>5 | etcd-io/raft, raft.go [link](https://raw.githubusercontent.com/etcd-io/raft/2acdff9d79e3242acdf7ed1e9a556e1f7f5024e8/raft.go) | `read` |
| <a id="r6"></a>6 | etcd-io/raft, rawnode.go, function MustSync [link](https://raw.githubusercontent.com/etcd-io/raft/2acdff9d79e3242acdf7ed1e9a556e1f7f5024e8/rawnode.go) | `read` |
| <a id="r7"></a>7 | etcd-io/raft, raft.proto [link](https://raw.githubusercontent.com/etcd-io/raft/2acdff9d79e3242acdf7ed1e9a556e1f7f5024e8/raftpb/raft.proto) | `read` |
| <a id="r8"></a>8 | etcd, server/embed/config.go [link](https://raw.githubusercontent.com/etcd-io/etcd/a859bf2eb4d58866d6f49ed07351cea9bfd41cc0/server/embed/config.go) | `read` |
| <a id="r9"></a>9 | etcd documentation 3.5, Tuning [link](https://etcd.io/docs/v3.5/tuning/) | `read` |
| <a id="r10"></a>10 | etcd documentation 3.5, FAQ [link](https://etcd.io/docs/v3.5/faq/) | `read` |
| <a id="r11"></a>11 | etcd documentation 3.5, Performance [link](https://etcd.io/docs/v3.5/op-guide/performance/) | `read` |
| <a id="r12"></a>12 | etcd documentation 3.5, Metrics [link](https://etcd.io/docs/v3.5/metrics/) | `read` |
| <a id="r13"></a>13 | etcd, server/etcdserver/server.go [link](https://raw.githubusercontent.com/etcd-io/etcd/a859bf2eb4d58866d6f49ed07351cea9bfd41cc0/server/etcdserver/server.go) | `read` |
| <a id="r14"></a>14 | etcd documentation 3.5, Learner design [link](https://etcd.io/docs/v3.5/learning/design-learner/) | `read` |
| <a id="r15"></a>15 | TiKV, raftstore/src/store/config.rs [link](https://raw.githubusercontent.com/tikv/tikv/d6fcee31c9e421c59e191a3c03b7212cd61f9b33/components/raftstore/src/store/config.rs) | `read` |
| <a id="r16"></a>16 | CockroachDB, pkg/base/config.go [link](https://raw.githubusercontent.com/cockroachdb/cockroach/11147ab57483aac4cbd8bf18193ff0492f409db6/pkg/base/config.go) | `read` |
| <a id="r17"></a>17 | CockroachDB documentation, Replication Layer [link](https://www.cockroachlabs.com/docs/stable/architecture/replication-layer) | `read` |
| <a id="r18"></a>18 | Cockroach Labs, "Availability and region failure: Joint consensus in CockroachDB" [link](https://www.cockroachlabs.com/blog/joint-consensus-raft/) | `read` |
| <a id="r19"></a>19 | Apache Kafka, QuorumConfig.java [link](https://raw.githubusercontent.com/apache/kafka/3c5eb8715a07f704f723013f9d4b5f07ee2525e2/raft/src/main/java/org/apache/kafka/raft/QuorumConfig.java) | `read` |
| <a id="r20"></a>20 | Apache Kafka, KIP-595: A Raft Protocol for the Metadata Quorum [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-595%3A+A+Raft+Protocol+for+the+Metadata+Quorum) | `read` |
| <a id="r21"></a>21 | Alagappan and others, "Protocol-Aware Recovery for Consensus-Based Storage", FAST 2018 [link](https://www.usenix.org/system/files/conference/fast18/fast18-alagappan.pdf) | `read` `exp` |
| <a id="r22"></a>22 | Cloudflare, "A Byzantine failure in the real world", November 2020 [link](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/) | `read` |
| <a id="r23"></a>23 | Howard, Abraham, "Raft does not Guarantee Liveness in the face of Network Faults", 12 December 2020 [link](https://decentralizedthoughts.github.io/2020-12-12-raft-liveness-full-omission/) | `read` |
| <a id="r24"></a>24 | Howard, Mortier, "Paxos vs Raft: Have we reached consensus on distributed consensus?", 2020 [link](https://arxiv.org/abs/2004.05074) | `read` |
| <a id="r25"></a>25 | etcd-io/raft, log.go, function findConflictByTerm [link](https://raw.githubusercontent.com/etcd-io/raft/2acdff9d79e3242acdf7ed1e9a556e1f7f5024e8/log.go) | `read` |
| <a id="r26"></a>26 | etcd, "v3.5 data inconsistency postmortem", 2022 [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.6.0/Documentation/postmortems/v3.5-data-inconsistency.md) | `read` |
| <a id="r27"></a>27 | etcd documentation 3.5, System limits [link](https://etcd.io/docs/v3.5/dev-guide/limit/) | `read` |
| <a id="r28"></a>28 | Kingsbury, "Jepsen: etcd and Consul", June 2014 [link](https://aphyr.com/posts/316-jepsen-etcd-and-consul) | `read` |
| <a id="r29"></a>29 | Roblox, "Roblox Return to Service 10/28-10/31 2021", January 2022 [link](https://blog.roblox.com/2022/01/roblox-return-to-service-10-28-10-31-2021/) | `read` |
| <a id="r30"></a>30 | etcd 3.7.5, etcdctl/README.md [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.5/etcdctl/README.md) | `read` |
| <a id="r31"></a>31 | etcd-io/raft 3.6.0, raftpb/raft.pb.go, function MarshalToSizedBuffer of Entry [link](https://raw.githubusercontent.com/etcd-io/raft/v3.6.0/raftpb/raft.pb.go) | `read` |
| <a id="r32"></a>32 | Gjengset, "Students' Guide to Raft", 2016 [link](https://thesquareplanet.com/blog/students-guide-to-raft/) | `read` |
| <a id="r33"></a>33 | HashiCorp, Consul documentation, WAL LogStore backend overview, opened December 2026 [link](https://developer.hashicorp.com/consul/docs/deploy/server/wal) | `read` |
| <a id="r34"></a>34 | etcd documentation 3.6, Configuration options [link](https://etcd.io/docs/v3.6/op-guide/configuration/) | `read` |
| <a id="r35"></a>35 | etcd documentation 3.6, Disaster recovery [link](https://etcd.io/docs/v3.6/op-guide/recovery/) | `read` |
