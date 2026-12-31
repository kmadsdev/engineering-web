<!-- AD-08.32 | deep | L -->
# Paxos & Multi-Paxos
`AD-08.32` [Distributed Systems](../../README.md) › Coordination › Consensus · about 81 minutes

Several computers have to agree on one thing, although messages get lost, computers crash, and two of them want different things. Paxos is the best-known method that does this with a majority, and never takes a decision back. It runs inside Spanner and DynamoDB, the large databases of Google and Amazon. After this page you can explain why it can't decide twice, run it by hand, build it with a log on top, and name the rule that's missing when a real system gets it wrong.

**Needs**: [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md). **Leads to**: [Raft](../raft/README.md), [State Machine Replication](../state-machine-replication/README.md), [Cross-Shard Commits (Percolator, Spanner)](../../transaction-protocols/cross-shard-commits/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 13 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Five Aunts & a Telephone</a></td><td>Why "whoever calls first" can leave a family without a date for ever</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Calls & a Number</a></td><td>What the aunts promise, and what a cousin has to give up</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Ulrik Drops His 21st</a></td><td>What happens when a caller falls silent at the worst possible moment</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Phones Until Midnight</a></td><td>How two polite callers can keep each other busy, and why one caller is the cure</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">Notebook in the Bath</a></td><td>Why an aunt without her notebook must not answer as if nothing had happened</td></tr>
    <tr><td nowrap><code>ID-06</code></td><td><a href="#id-06">From Telephones to Servers</a></td><td>Which part of a computer system is the aunt, the call and the notebook</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Paxos -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Paxos</h3>
    <h8>One decision, two round trips</h8></td>
    <td nowrap><code>PX-07</code></td><td><a href="#px-07">Two Phases</a></td><td>What the four messages say, and what an acceptor checks</td></tr>
    <tr><td nowrap><code>PX-08</code></td><td><a href="#px-08">Accepted, Chosen & Learned</a></td><td>At which moment a value is decided, and who knows it</td></tr>
    <tr><td nowrap><code>PX-09</code></td><td><a href="#px-09">Ballot Numbers</a></td><td>How two servers never use the same number, without talking to each other</td></tr>
    <!-- Multi-Paxos -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Multi-Paxos</h3>
    <h8>From one decision to a list</h8></td>
    <td nowrap><code>MP-10</code></td><td><a href="#mp-10">Stable Leader</a></td><td>How the first round trip disappears</td></tr>
    <tr><td nowrap><code>MP-11</code></td><td><a href="#mp-11">Slots, Gaps & No-Ops</a></td><td>What a new leader finds, and what it writes into a line nobody can explain</td></tr>
    <!-- Using It -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Using It</h3></td>
    <td nowrap><code>US-12</code></td><td><a href="#us-12">Group Size & Placement</a></td><td>Why five, why not six, and what a far-away majority does to every write</td></tr>
    <tr><td nowrap><code>US-13</code></td><td><a href="#us-13">Paxos in Cassandra</a></td><td>The commands and settings of a database in which you can call Paxos yourself</td></tr>
    <tr><td nowrap><code>US-14</code></td><td><a href="#us-14">Paxos or Something Else</a></td><td>Which method fits, and which one only sounds alike</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 35 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One slot, two rivals</h8></td>
    <td nowrap><code>SM-15</code></td><td><a href="#sm-15">Two Proposers & a Crash</a></td><td>What each of the five disks holds while the first proposer dies at the worst moment</td></tr>
    <tr><td nowrap><code>SM-16</code></td><td><a href="#sm-16">Crash Points</a></td><td>What the next proposer finds, depending on how far the first one got</td></tr>
    <!-- Safety Proof -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Safety Proof</h3>
    <h8>Why it can't decide twice</h8></td>
    <td nowrap><code>SP-17</code></td><td><a href="#sp-17">Induction on Ballots</a></td><td>The argument that covers every later number, in four steps</td></tr>
    <tr><td nowrap><code>SP-18</code></td><td><a href="#sp-18">Two Ballot Fields</a></td><td>Shortest runs in which a missing rule lets two values through</td></tr>
    <!-- Bytes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Bytes</h3>
    <h8>What is stored and sent</h8></td>
    <td nowrap><code>DS-19</code></td><td><a href="#ds-19">Acceptor Record on Disk</a></td><td>The two records an acceptor writes, byte by byte</td></tr>
    <tr><td nowrap><code>DS-20</code></td><td><a href="#ds-20">A Real Paxos Trace</a></td><td>One user name in Cassandra, message by message, and the time that hides in the ballot</td></tr>
    <!-- Liveness -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Liveness</h3>
    <h8>When nothing is decided</h8></td>
    <td nowrap><code>LV-21</code></td><td><a href="#lv-21">Dueling Proposers</a></td><td>How long two callers can hinder each other, measured in a model</td></tr>
    <!-- Running the Log -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Running the Log</h3>
    <h8>From paper to production</h8></td>
    <td nowrap><code>LG-22</code></td><td><a href="#lg-22">Leader Takeover</a></td><td>One message that covers a million slots, and how long nobody can write</td></tr>
    <tr><td nowrap><code>LG-23</code></td><td><a href="#lg-23">Pipelining Window</a></td><td>How many decisions have to run at once, and what that costs in order</td></tr>
    <tr><td nowrap><code>LG-24</code></td><td><a href="#lg-24">Reconfiguration (Alpha)</a></td><td>How the log itself decides who may vote, and from which slot on</td></tr>
    <tr><td nowrap><code>LG-25</code></td><td><a href="#lg-25">Reads & Master Leases</a></td><td>How a leader answers without asking anybody, and what that rests on</td></tr>
    <tr><td nowrap><code>LG-26</code></td><td><a href="#lg-26">Snapshots & Catch-Up</a></td><td>What to send to a server that missed a million slots</td></tr>
    <tr><td nowrap><code>LG-27</code></td><td><a href="#lg-27">Acceptor Disk Loss</a></td><td>The fault that looks healthy for days, and why the old name must not come back</td></tr>
    <!-- Variants -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Variants</h3>
    <h8>One rule relaxed</h8></td>
    <td nowrap><code>VA-28</code></td><td><a href="#va-28">Flexible Paxos</a></td><td>Which two groups really have to meet</td></tr>
    <tr><td nowrap><code>VA-29</code></td><td><a href="#va-29">Fast Paxos</a></td><td>How "whoever calls first" comes back, with a larger group</td></tr>
    <tr><td nowrap><code>VA-30</code></td><td><a href="#va-30">EPaxos, CASPaxos & Disk Paxos</a></td><td>Without a leader, without a log, and without servers</td></tr>
    <!-- In Production -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In Production</h3>
    <h8>Where it runs</h8></td>
    <td nowrap><code>PR-31</code></td><td><a href="#pr-31">Paxos vs Raft</a></td><td>The same evening in both languages, message by message</td></tr>
    <tr><td nowrap><code>PR-32</code></td><td><a href="#pr-32">Chubby, Spanner & DynamoDB</a></td><td>What three large systems say about their own Paxos</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One rule each</h8></td>
    <td nowrap><code>RC-33</code></td><td><a href="#rc-33">Paxos Made Live, 2007</a></td><td>What broke at Google, although the algorithm was proven</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">Cassandra Lightweight Transactions, 2013 to 2021</a></td><td>How "take the highest value" and "finish what you find" were each missing once</td></tr>
    <tr><td nowrap><code>RC-35</code></td><td><a href="#rc-35">EPaxos Ballot Bug</a></td><td>The missing field that a specification and a program both lived with</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 13 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-36</code></td><td><a href="#by-36">Acceptors & Two Proposers</a></td><td>The three fields, the two calls, and the evening with a clock</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Random Runs & All Runs</a></td><td>Two ways to look for an order that breaks it, and what each of them misses</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break It</a></td><td>Take out one rule at a time and get two dates</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Five questions from counting to a trap in real code</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 4 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look things up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">What People Get Wrong</a></td><td>Nine sentences one hears often, and what's true</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas & Constants</a></td><td>Sizes, round trips and flushes at a glance</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Glossary</a></td><td>The papers' words, plain words and Raft's words</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Timeline</a></td><td>How a joke about a Greek parliament became the standard method</td></tr>
    <tr><td nowrap><code>RF-44</code></td><td><a href="#rf-44">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A family reunion and five aunts with a telephone. No computer needed.

<a id="id-01"></a>
## `ID-01` Five Aunts & a Telephone
<!-- The Idea | A scene | Why "whoever calls first" can leave a family without a date for ever -->
A family wants to meet in June, and somebody has to fix the date. Five aunts in five towns keep the family together: Hilde, Bettina, Dorothea, Winnie and Zelda. Each has a telephone and a notebook next to it. Whoever wants to know the date asks them.

![A dark blue rotary telephone with letters and digits around the dial](./figures/telephone.jpg)
*Figure 1: One call reaches one person, and nobody else hears what was said. Photo: Maxim75, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:2024-05-03_Black_rotary_phone_1.jpg). Scaled down.*

One aunt alone can't be in charge, and all five can't be needed: either way a single vacation would stop everything. So the family says: **the date is fixed as soon as three of the five have noted it.**

Two cousins start calling on the same evening, and neither knows of the other. Kaya wants June 14, Ulrik wants June 21. The aunts have a simple rule: note the first date you hear, and don't change it.

![Five aunts with notebooks. Hilde and Bettina have June 14, Winnie and Zelda have June 21, and Dorothea is on vacation](./figures/stuck.svg)
*Figure 2: Two against two, and the fifth is away. Nobody did anything wrong, and there's no date.*

If Dorothea doesn't come back, it stays like this. Could the aunts be allowed to change their minds? Then a date that's already fixed could be turned around by the next call, after half the family has bought its train tickets. That's the problem in one sentence: **if nobody may change, it can get stuck. If everybody may change, nothing is ever fixed.** So the family drops the rule "note the first date and keep it". An aunt may change her note from now on, but only in a way that can't turn a fixed date around.

<a id="id-02"></a>
## `ID-02` Two Calls & a Number
<!-- The Idea |  | What the aunts promise, and what a cousin has to give up -->
The new rules: a cousin asks first and tells second. Each round of calls gets a number. Kaya takes 1, 3, 5 and so on, Ulrik takes 2, 4, 6, so no number is ever used by both.

**The first call asks.** "I'm calling with number 1. Do you promise not to listen to anybody with a lower number from now on? And have you noted a date already?" An aunt who has promised a higher number, or this very one, says no. Otherwise she writes the new number into her notebook, and reads out what she has noted: the date, and the number under which she noted it.

**The second call tells.** Once three aunts have promised, the cousin calls again: "Then note: June 14, under number 1." An aunt notes it, unless she has promised somebody a higher number in the meantime.

And between the two calls stands the rule on which everything rests:

> If none of the three has noted a date, the cousin may name any date. If one of them has, the cousin **has to** go on with that date. If they've noted different dates, it's the one with the highest number.

So a cousin who calls can bring about *a* date, but not always *their* date. Why that's enough can be seen in one picture.

![Hilde, Bettina and Dorothea stand in a green frame with June 14 in their notebooks. Dorothea, Winnie and Zelda stand in an orange frame. Dorothea is in both](./figures/overlap.svg)
*Figure 3: Take any three of five, and then any three again. At least one aunt is in both groups. Here it's Dorothea, and she carries the old decision into the new round.*

Three noted the date, three are asked by the next caller, and 3 + 3 is more than 5. So the next caller always hears of a date that's fixed. The majority finds it, and the rule forces the caller to keep it.

<a id="id-03"></a>
## `ID-03` Ulrik Drops His 21st
<!-- The Idea |  | What happens when a caller falls silent at the worst possible moment -->
It's Monday, 19:00. Kaya calls Hilde, Bettina and Dorothea with number 1. All three promise, and nobody has noted anything. So she's free to say what she wants, and at 19:15 she begins her second calls. She tries Winnie as well, but only gets the answering machine, and speaks onto it: "Note June 14, under number 1."

![Four pictures. Kaya tells Dorothea to note June 14. Kaya's battery dies while Dorothea writes. Dorothea reads out June 14 under number 1 to Ulrik. Ulrik tells her to note June 14 under number 2](./figures/comic.svg)
*Figure 4: Ulrik wanted the 21st, and finishes the 14th. He never learns whether he had to.*

1. **19:15.** Kaya tells Hilde, Bettina and Dorothea: June 14, number 1.
2. **19:27.** Dorothea has written it down. A minute earlier Kaya's battery died in the middle of the call. Now three aunts have the date, so **it's fixed, and nobody in the world knows it.** Each aunt knows only her own notebook.
3. **19:40.** Ulrik has no idea of all this. He calls Dorothea, Winnie and Zelda with number 2. Winnie and Zelda have nothing. Dorothea reads out: "June 14, under number 1."
4. **19:55.** Ulrik has to drop the 21st. "Then note: June 14, under number 2." At 20:10 three aunts have said yes to him, and now somebody knows the date.

A little later Winnie hears Kaya's voice on her answering machine: "June 14, under number 1." She has promised number 2 by now, so she ignores it. Here it would be the same date. But a message that turns up late must never change anything.

Was Kaya's date already fixed when Ulrik called? He can't know. One aunt told him of the 14th, and the two whom he didn't ask may have it or not. **He can't tell a finished decision from a half-finished one. So he treats both alike and finishes it.** That costs him his wish, and it's always safe.

<a id="id-04"></a>
## `ID-04` Phones Until Midnight
<!-- The Idea |  | How two polite callers can keep each other busy, and why one caller is the cure -->
On Tuesday the family needs a place. Kaya wants the lake, Ulrik wants the old mill. Both begin at about the same time.

![Three pictures. Hilde refuses Kaya because she has promised 4. Ten minutes later she refuses Ulrik because she has promised 5. Shortly before midnight Kaya calls with number 31](./figures/duel-comic.svg)
*Figure 5: Each new first call breaks the other one's second call. Nothing goes wrong, and nothing gets done.*

Kaya has three promises for number 3. Before her second calls come through, Ulrik has collected promises for number 4. So Kaya is refused and starts again with 5, which spoils Ulrik's second calls. Shortly before midnight she's at number 31. No wrong decision was made, because none was made at all.

If each waited for a random time before trying again, one of them would soon get both calls through. Better still: **only one of them calls from now on.**

![Three pictures. On Wednesday Kaya calls Hilde with number 41 for all lines from 2 on. Then one round of calls fixes the lake, and another one the cherry cake](./figures/leader-comic.svg)
*Figure 6: One first call for everything that's still to come. After that, each question takes a single round.*

On Wednesday Kaya takes over. The notebooks have numbered lines by now: line 1 is the date, line 2 the place, line 3 the cake. Kaya makes her first call only once: "Number 41, for line 2 and all lines after it." When three have promised, she needs one round of calls per line. If she falls ill, Ulrik starts with 42, hears what's in the notebooks, finishes what was begun, and goes on.

<a id="id-05"></a>
## `ID-05` Notebook in the Bath
<!-- The Idea |  | Why an aunt without her notebook must not answer as if nothing had happened -->
There's one accident that the rules don't survive. On Wednesday Hilde, Bettina and Zelda noted the lake, so it was fixed. On Friday Zelda's notebook falls into the bath. The new one is empty.

![Three pictures. Zelda's notebook is ruined. On Saturday she tells Ulrik that she has noted nothing. Ulrik tells her to note the mill](./figures/bath.svg)
*Figure 7: Everybody followed the rules, and the family has two places.*

On Saturday Kaya is away, and Ulrik takes over with number 42. Dorothea and Winnie have never heard of a place. Zelda says the same, and that's the mistake: she was the one in his group who carried the decision, and she no longer knew it. So he's free to name the mill. Hilde and Bettina drive to the lake.

So an aunt writes **before** she answers, and an aunt without her notebook has no say. This is how it should have gone:

![Three pictures. Zelda with an empty notebook says that she has no say now. Kaya has Hilde note on line 4 that Zelda joins anew. After copying lines 1 to 4 Zelda tells Ulrik that line 2 is the lake](./figures/rejoin.svg)
*Figure 8: She comes back as a new member. The others decide that, she copies what's decided, and only then she answers.*

<a id="id-06"></a>
## `ID-06` From Telephones to Servers
<!-- The Idea |  | Which part of a computer system is the aunt, the call and the notebook -->
A payment company has the same problem. Two orders arrive for Ana's account at the same moment, and which one comes first decides whether there's enough money for the other. Five computers, called **servers**, keep the list of orders, and they have to agree on what stands in each line. The method is called **Paxos**.

![Two servers P1 and P2 on the left, five servers S1 to S5 on the right. P1 asks S1, S2 and S3 with number 1. P2 asks S3, S4 and S5 with number 2](./figures/servers.svg)
*Figure 9: P1 is Kaya and P2 is Ulrik. S1 to S5 are Hilde, Bettina, Dorothea, Winnie and Zelda, on the whole page.*

| Word | In the family | In plain words |
|---|---|---|
| **Proposer** | Kaya, Ulrik | the program that asks and tells |
| **Acceptor** | an aunt | a server that promises, notes and remembers |
| **Ballot** | the number of a round of calls | says which attempt is newer. Never used twice |
| **Promise** | "I won't listen to anybody lower" | the answer to the first call, with what was noted so far |
| **Accepted** | noted in one notebook | one server has it on its disk |
| **Chosen** | noted by three under the same number | decided for ever, even if nobody knows it yet |
| **Slot** | a line in the notebook | one question that gets one answer |
| **Leader** | Kaya, from Wednesday on | the one proposer that does the calling |

**Where the picture stops being true.** Kaya calls one aunt after another, and a server sends to all at once, so an evening of calls becomes a few thousandths of a second. The aunts could ring each other up and talk it over, and Zelda would still have the lake in her head after the bath. A server knows only what it has written down. And a cousin whose date was dropped has lost it, while a payment that didn't get its line simply asks for the next one. One thing is the same in both worlds: people and servers may be slow, silent or forgetful, but nobody lies. Paxos has no protection against a liar.

**Where you've met it.** Amazon's shop, its warehouses and the speaker Alexa keep their data in a system called DynamoDB. Each piece of the data lies on several servers, and they agree on every change with Paxos [[11]](#r11).

**In one breath**: "first come, first served" can get stuck, so Paxos asks before it tells. A decision counts once three of five keepers have noted it under the same call number. Before telling anything, every caller asks three of them to ignore lower numbers from now on and to read out their notes. If even one of them has noted something, the caller has to go on with that instead of their own wish, and among several with the one that has the highest call number. Any two groups of three share somebody, so a decision that was made is always found, and no later caller can turn it around.

But what exactly is in the messages, what does a decision cost, and how do you get ten thousand of them in a second?

# Level 2: How it works
The family becomes a payment company, a minute on the telephone becomes a tenth of a thousandth of a second, and instead of one date there's a list that grows by thousands of lines a second.

**Words for this level.** `ms` is a thousandth of a second. A *client* is a program that wants something, such as Ana's app. A *disk* keeps its content without power, and main memory doesn't. A *flush* waits until the bytes are really on the disk. A *round trip* is the way of a message there and of the answer back. A *zone* is a building with its own power and network, and a *[region](../../../cloud/cloud-models/regions-availability-zones/README.md)* is a group of zones in one part of the world. A *majority* is more than half: 3 of 5. *Consensus* is the name of the whole problem: several servers agree on one value, for good. A *command* is one order in the list, such as "Ana sends Bruno 100.00". The *log* is that list, and its lines are the slots.  *p50* is the value that half of all cases stay below, and *p99* the one that 99 of 100 stay below.

```mermaid
flowchart LR
    C["Client<br/>Ana's app"] --> P["Proposer P1"]
    P --> S1
    P --> S2
    P --> S3
    P --> S4
    P --> S5
    subgraph A ["Zone A"]
        S1["Acceptor S1"]
        S2["Acceptor S2"]
    end
    subgraph B ["Zone B"]
        S3["Acceptor S3"]
        S4["Acceptor S4"]
    end
    subgraph D ["Zone C"]
        S5["Acceptor S5"]
    end
```
*Figure 10: The parts. The proposer is a program, and it usually runs on one of the five servers. It's drawn apart so that its messages can be seen.*

1. Ana's app sends T1 to the proposer.
2. The proposer asks the five acceptors, and goes on as soon as three have promised.
3. It tells the five what to accept, and goes on as soon as three have accepted.
4. It tells the app "done". Each server carries out T1 on its own copy of the accounts.

If zone A loses its power, three acceptors are left, and everything goes on.

## Reference cluster
| Parameter | Value | In the family | Origin |
|---|---|---|---|
| Acceptors | S1 to S5 in 3 zones: S1, S2 in A, S3, S4 in B, S5 in C | five aunts | set |
| Majority | 3 of 5, so 2 may fail | three of five | calc |
| Proposers | P1 has the numbers 1, 3, 5 ..., P2 has 2, 4, 6 ... | Kaya, Ulrik | set |
| One way through the network | 0.3 ms, so a round trip takes 0.6 ms | a call | set |
| Flush | 0.9 ms at p50, 12 ms at p99 | writing it into the notebook | set |
| Majority far away | a round trip of 90 ms, between two regions | | set |
| Commands | 10,000 a second, 37 bytes each on an acceptor's disk | | set, calc |
| Whole state | 8 GB, copied at 100 MB/s | the notebook, retold in one letter | set |
| Slot 81 | T1: Ana sends Bruno 100.00. T2: Ana's rent of 450.00 | June 14, June 21 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. One minute is 0.1 ms, and line 1 of the notebook is slot 81 of the log. Ana's account holds 500.00, so the order of T1 and T2 matters: whichever comes second is refused for lack of money. Times leave out the processor and waiting lines.

<a id="px-07"></a>
## `PX-07` Two Phases
<!-- Paxos | One decision, two round trips | What the four messages say, and what an acceptor checks -->
Kaya's two calls are the two **phases** of Paxos. Each is one question to all acceptors, and one answer from at least three.

```mermaid
sequenceDiagram
    autonumber
    participant C as Client
    participant P as P1 (Kaya)
    participant A as S1, S2, S3
    C->>P: please decide T1
    P->>A: prepare(1)
    Note over A: write the promise<br/>to disk
    A->>P: promise(1), nothing accepted
    Note over P: free to choose: T1
    P->>A: accept(1, T1)
    Note over A: write number and<br/>value to disk
    A->>P: accepted(1)
    Note over P: three yes: now<br/>P1 knows it's chosen
    P->>C: done
```
*Figure 11: The normal way of one decision. Two round trips, and a flush before each answer.*

1. The client's command arrives at P1. It takes a number that it has never used.
2. **Prepare**: P1 asks the acceptors with that number.
3. **Promise**: an acceptor that hasn't promised this number or a higher one yet writes it to its disk. It answers with the value that it last accepted, and the number of that value.
4. **Accept**: P1 waits for three promises. If one of them carries a value, P1 takes the value with the highest number. If none does, it takes the client's command. It sends number and value.
5. **Accepted**: an acceptor writes both to its disk, unless it has promised a higher number since.
6. With three yes P1 knows that the value is chosen. It tells the client, and tells the acceptors too, so that they can use it.

| Message | Fields | An acceptor says yes if | It then writes |
|---|---|---|---|
| prepare | number | the number is **higher** than its promise | promised = number |
| accept | number, value | the number is **at least** its promise | promised = accepted number = number, accepted value = value |

Why "higher" for one and "at least" for the other? A prepare opens a new attempt, so its number has to be new. An accept belongs to the prepare before it, and carries the number that was just promised.

So an acceptor keeps three fields: the highest number it has promised, the number under which it last accepted something, and that value. This is all of Paxos that lies on a disk. A refusal isn't needed for safety. It's a courtesy that saves the proposer a time limit, if it also names the higher number.

**Three yes, not three in a fixed group.** P1 may ask all five and take the first three answers. The three that promise and the three that accept needn't be the same.

Sources: [[1]](#r1)[[24]](#r24)

<a id="px-08"></a>
## `PX-08` Accepted, Chosen & Learned
<!-- Paxos |  | At which moment a value is decided, and who knows it -->
At 19:27 the date was fixed and nobody knew. Paxos keeps three words apart for this:

| State | Means | Who can see it |
|---|---|---|
| **accepted** | one acceptor has it on disk | that acceptor |
| **chosen** | a majority accepted it under the **same** number | nobody, at that moment |
| **learned** | somebody has heard yes from a majority under one number | the proposer, and whoever it tells |

*Accepted* can still be replaced. *Chosen* can't, from the instant in which the third disk has it. The client may hear "done" only when it's *learned*. If the proposer dies between the two, the client hears nothing, and the command may still be decided. It has to ask again, with the same request number, so that the payment isn't made twice. That's true for every system of this kind, and [Raft](../raft/README.md#sl-13) shows it with Ana's payment.

**Why "under the same number"?** Two of three servers can hold the same value from different attempts, and it still isn't chosen. [Exercise 2](#by-39) builds that case by hand.

Sources: [[1]](#r1)

<a id="px-09"></a>
## `PX-09` Ballot Numbers
<!-- Paxos |  | How two servers never use the same number, without talking to each other -->
If Kaya and Ulrik both called with number 7, one aunt might note the lake under 7 and another one the mill under 7. The rule "take the highest number" would then have two answers. So **no two attempts may share a number**, and the proposers must manage that without asking anybody.

| Way | Example | Who does it |
|---|---|---|
| each server has its own remainder | with n servers, server r uses numbers whose remainder by n is r | Google's Chubby, a service in which programs keep locks and small files [[3]](#r3) |
| two parts: attempt, then server number | attempt 1 of server 2 comes before attempt 2 of server 1 | common in code. This page's `wire.py` packs both into 8 bytes |
| time plus chance | a UUID, a 16-byte name: here the time and 8 random bytes | Cassandra 3.11, a database on many servers [[20]](#r20) |

- **A higher number isn't more right.** It's only newer. It gives its owner the right to go on, and no right to a wish.
- **A proposer must not forget which numbers it has used.** Paxos Made Simple has it store the highest one on disk, and start above it after a restart [[1]](#r1). The strict rule for prepare catches a repeated number: each acceptor promises it only once. But many programs let an acceptor answer a repeated question, because answers get lost, and then two values can be chosen under one number. [Exercise 5](#by-39) shows it.
- **Clocks may be wrong.** With numbers from a clock, a server whose clock is slow loses its attempts for a while. That costs time and never a wrong decision, as long as each number is used once.

Sources: [[1]](#r1)[[3]](#r3)[[15]](#r15)

<a id="mp-10"></a>
## `MP-10` Stable Leader
<!-- Multi-Paxos | From one decision to a list | How the first round trip disappears -->
Two round trips for one line of a list is a lot. Kaya's Wednesday call removes the first one. In the first phase no value is named, so one prepare can cover slot 81 **and all later slots**. After that the proposer is the *leader*, and each command needs phase 2 only. This is **Multi-Paxos**.

![A leader sends prepare at 0 ms, gets the promise at 1.5 ms, sends accept with T1, and has the yes at 3.0 ms. Then it answers the client](./figures/lanes.svg)
*Figure 12: The upper half is needed once per leader, the lower half once per command. Way 0.3 ms, flush 0.9 ms, way 0.3 ms: 1.5 ms for each half, and most of it is the disk.*

```text
$ python3 costs.py
  N  may fail   two calls: messages  flushes    leader: messages  flushes
  3         1                     8        6                 4        3
  5         2                    16       10                 8        5
  7         3                    24       14                12        7

two calls: 3.0 ms, leader: 1.5 ms, majority in another region: 90.9 ms
open slots   values/s at 1.5 ms   values/s at 90.9 ms
         1                  667                    11
        10                6,667                   110
        15               10,000                   165
       100               66,667                 1,100
       910              606,667                10,011
for 10,000 values a second: 15 open slots nearby, 909 with a far majority
p99 of a decision: 4.1 ms with any 3 disks of 5, 2.6 ms with any 2
```

- **By hand**, for five servers: the leader is one of them and sends to four others. There and back that's 8 messages for a call, and 16 for two. All five flush. The leader's own flush runs while the others work, so it costs no extra time.
- **What the leader is not**: necessary for safety. If two servers both believe that they lead, their numbers decide, and at worst they hinder each other. That's why a guess is good enough for choosing a leader: whoever has heard nothing from the leader for a while tries it with a higher number.
- **How the others learn**: the leader adds "number 1, chosen up to slot 81" to its next message. A server may take its own entry for the chosen one only if it accepted it under that same number. Otherwise it asks for the right one.

- **The lower table**: an *open slot* is a decision that's under way. With one at a time a leader makes 1,000 / 1.5 = 667 a second, with ten at a time ten times as many. More on that in [Pipelining Window](#lg-23).

Sources: [[1]](#r1)[[3]](#r3)

<a id="mp-11"></a>
## `MP-11` Slots, Gaps & No-Ops
<!-- Multi-Paxos |  | What a new leader finds, and what it writes into a line nobody can explain -->
A leader doesn't wait for slot 81 before it sends slot 82. So when it dies, some slots are decided, some are half done, and between them there can be holes.

![Five rows, one per server, with slots 81 to 85. S2, S3 and S4 answer the new leader. T1 is in 81, T3 in 83, and nobody who answers has anything in 82. The last row shows what P2 decides: T1, no-op, T3, T5, T2](./figures/gaps.svg)
*Figure 13: P2 hears from S2, S3 and S4. It goes on with T1 and T3, and closes the hole with a line that does nothing. The result of `build/step5.py`.*

P2 becomes the leader with number 2. It asks once, for slot 81 and all later ones, and each acceptor reads out everything it has from there on. Then the rule of the single decision is applied to each slot:

- **Slot 81**: T1 was reported. Go on with T1.
- **Slot 83**: only S4 has T3, so it can't have been chosen. P2 can't be sure of that, since it doesn't hear S1 and S5. Go on with T3.
- **Slot 82**: nobody who answers has anything, so nothing can have been chosen. But slot 83 is about to be decided, and commands are carried out in order. So P2 writes a **no-op** into 82, a command that does nothing. Without it, slot 83 would have to wait for the next client.
- **From 84 on** P2 is free, and takes new commands.

And T2, which lay on S1 in slot 82? It's gone from that slot, and nobody had been told yes. Its client gets no answer, asks again, and T2 is decided in slot 85. Ana's rent comes after her payment to Bruno either way, so it finds only 400.00 and is refused.

Sources: [[1]](#r1)

<a id="us-12"></a>
## `US-12` Group Size & Placement
<!-- Using It |  | Why five, why not six, and what a far-away majority does to every write -->
The family could ask seven aunts. More would survive more, and every round of calls would get longer.

| Acceptors | Majority | May fail | Messages per command with a leader | Use |
|---:|---:|---:|---:|---|
| 3 | 2 | 1 | 4 | one group of many, when repairs are quick |
| 4 | 3 | 1 | 6 | no gain over 3 |
| 5 | 3 | 2 | 8 | one may be under repair while another fails |
| 7 | 4 | 3 | 12 | rare |

How long does a decision take? It needs three disks of five. The leader's own is usually among them, since nothing has to travel there, and then the slower of the two fastest others sets the time. If the leader's disk happens to be slow, three others do as well. That keeps rare slow flushes out of the way: at p99 a decision takes 4.1 ms, although a single flush takes 12. That counts all five disks, the leader's own among them, and the round trip to the other four. The disks alone, without the network, make the 3.6 ms in [Quorums](../../replication-mechanics/quorums/README.md#mo-14). Put a majority into one city and a decision takes 1.5 ms. Spread five servers over regions so that no majority is close, and each decision takes a far round trip: 90 + 0.9 = 90.9 ms (**calc**). More acceptors never make it faster to write. If you need more throughput, split the data into more groups, each with its own leader. A cell of Google's Chubby typically has five replicas [[13]](#r13).

Sources: [[13]](#r13)

<a id="us-13"></a>
## `US-13` Paxos in Cassandra
<!-- Using It |  | The commands and settings of a database in which you can call Paxos yourself -->
Most systems hide Paxos deep inside. Cassandra, an open source database whose rows lie on several servers each, lets you call it by name: a write with `IF` runs one Paxos decision for the *partition* of that row, which is all rows with the same first part of the key. Any server may be the proposer. There's no leader.

```sql
-- two people want the same user name: only one of them gets [applied] = True
INSERT INTO users (user_name, email) VALUES ('ana', 'ana@example.com') IF NOT EXISTS;

-- read what Paxos has decided, and finish what's half done
CONSISTENCY SERIAL;
SELECT email FROM users WHERE user_name = 'ana';
```

```yaml
# cassandra.yaml, 4.1 and later. The default is v1
paxos_variant: v2
```

These blocks follow the documentation. No Cassandra ran for this page.

| | Round trips for a write | for a serial read |
|---|---:|---:|
| `v1`, the default also in 5.0, although the file `cassandra_latest.yaml` that comes with it sets `v2` | 4: prepare, read, propose, commit | 3 |
| `v2`, only the variant changed | 3 | 1 or 2 |
| `v2`, all steps of the change done | 2 | 1 or 2 |

- **The most common accident**: the same row is written with `IF` in one place and without it in another. The plain write doesn't go through Paxos and wins or loses by its time stamp alone. Use one way for each row.
- **A time limit isn't a no.** After a `WriteTimeoutException` the value may lie on some of the three copies. On two it's chosen, and the next caller finds it. On one, the next caller finishes it if that copy answers, and otherwise it can be gone for good. Read with `SERIAL` first: that settles it one way or the other. Only then try again.
- **Changing to `v2`** has an order, given in the release notes: the variant on all servers first, then regular Paxos repairs, then `paxos_state_purging: repaired`, which can't simply be taken back, and only then may the programs write with the commit level `ANY` or `LOCAL_QUORUM`. That last step saves the second round trip [[18]](#r18).
- **Don't use it for a counter that everybody writes.** Callers for one partition get in each other's way, also when they write to different rows of it, see [Dueling Proposers](#lv-21).

Sources: [[18]](#r18)[[19]](#r19)

<a id="us-14"></a>
## `US-14` Paxos or Something Else
<!-- Using It |  | Which method fits, and which one only sounds alike -->
Not every "please agree" needs Paxos.

| You want | Take | Why |
|---|---|---|
| a list that several servers carry out in the same order | Multi-Paxos or [Raft](../raft/README.md) inside a finished product | same cost. More open source and more teaching material exist for Raft |
| to change one row only if it still has the old value | *compare-and-set*, "write this only if the old value is still there". In Cassandra that's `IF` | one decision, no log needed |
| all shards of one payment to say yes, or none | [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md) | a different question, see below |
| newest value, and nobody writes at the same time | [Quorums](../../replication-mechanics/quorums/README.md) | one round trip, no promises |
| a leader or a lock for your own service | a finished store such as etcd or ZooKeeper, with [Leases](../../coordination-services/leases/README.md), permissions that end by themselves | don't write consensus yourself |
| to survive members that lie | [Byzantine Fault Tolerance](../byzantine-fault-tolerance/README.md) | Paxos believes every answer |

**Two-phase commit looks the same and isn't.** It too has two rounds. But there **all** have to say yes, since each one holds a different part of the work, and anybody may say no. In Paxos a **majority** is enough, since all hold the same thing, and nobody votes on whether the value is good. So a single dead server can hold up two-phase commit, and can't hold up Paxos. Large databases use both. They cut their data into parts called *shards*. Each shard is a Paxos group, and two-phase commit runs between the groups. Spanner does it that way [[12]](#r12). How Paxos can even replace the coordinator of two-phase commit is in [Replicated Coordinator](../../transaction-protocols/two-phase-commit/README.md#td-25).

What Paxos can't promise is an end. If messages may take any time and even one server may crash, no method that works without chance can be sure to finish. That's a proven result, in [FLP Impossibility](../../fundamental-limits/flp-impossibility/README.md). Paxos is always safe, and it finishes as soon as one proposer is left alone for long enough.

So the rules are few. But are they enough, which of them can you leave out, and what happens then?

# Level 3: Under the hood
Monday evening with real times, then the proof, the bytes, the log at full speed, and three real systems with what broke in them.

The setting is the [Reference cluster](#reference-cluster). Names from the papers: phase 1a is prepare, 1b promise, 2a accept, 2b accepted. A *ballot* is a number together with its attempt. Where this level says "number", the papers say ballot or proposal number.

<a id="sm-15"></a>
## `SM-15` Two Proposers & a Crash
<!-- Slow Motion | One slot, two rivals | What each of the five disks holds while the first proposer dies at the worst moment -->
This is Kaya's and Ulrik's Monday between servers. Slot 81 must hold T1 or T2. P1 dies in the one tenth of a millisecond in which its value is about to be chosen.

![Slow motion in eleven steps. P1 gets three promises, sends accept(1, T1) and crashes. T1 is on S1, S2 and S3. P2 asks S3, S4 and S5 with number 2, hears T1 from S3, and has T1 accepted under number 2. A late packet of P1 is refused by S4](./figures/slowmo.svg)
*Figure 14: T1 is chosen at 2.7 ms, and somebody knows it at 7.0 ms. In brackets: the number under which it was accepted. The times are the output of `build/step2.py`.*

| ms | In the family | What happens | S1 | S2 | S3 | S4 | S5 |
|---:|---|---|---|---|---|---|---|
| 0.0 | 19:00 | P1 sends prepare(1) to S1, S2, S3 | 0, - | 0, - | 0, - | 0, - | 0, - |
| 1.2 | | the three promises are on disk | 1, - | 1, - | 1, - | 0, - | 0, - |
| 1.5 | 19:15 | three promises, no value: accept(1, T1). The packet to S4 is delayed | 1, - | 1, - | 1, - | 0, - | 0, - |
| 2.6 | 19:26 | P1 crashes | 1, - | 1, - | 1, - | 0, - | 0, - |
| 2.7 | 19:27 | **T1 is chosen** | 1, T1 (1) | 1, T1 (1) | 1, T1 (1) | 0, - | 0, - |
| 4.0 | 19:40 | P2 sends prepare(2) to S3, S4, S5 | 1, T1 (1) | 1, T1 (1) | 1, T1 (1) | 0, - | 0, - |
| 5.2 | | promises on disk | 1, T1 (1) | 1, T1 (1) | 2, T1 (1) | 2, - | 2, - |
| 5.5 | 19:55 | S3 reported T1. P2 drops T2: accept(2, T1) | 1, T1 (1) | 1, T1 (1) | 2, T1 (1) | 2, - | 2, - |
| 6.7 | | chosen a second time, the same value | 1, T1 (1) | 1, T1 (1) | 2, T1 (2) | 2, T1 (2) | 2, T1 (2) |
| 7.0 | 20:10 | P2 has three answers and knows it | 1, T1 (1) | 1, T1 (1) | 2, T1 (2) | 2, T1 (2) | 2, T1 (2) |
| 7.4 | 20:14 | P1's packet reaches S4: refused | 1, T1 (1) | 1, T1 (1) | 2, T1 (2) | 2, T1 (2) | 2, T1 (2) |

A cell shows the promise, then the accepted value with its number.

- **Look at S3 at 5.2 ms.** Promised 2, accepted under 1. Two different numbers in one notebook, and both are needed. [Two Ballot Fields](#sp-18) shows what happens to a system that keeps only one.
- **S1 and S2 don't take part in the second round at all.** They needn't. S3 alone carries the decision over.
- **The value that was chosen stays chosen, its number doesn't.** From 6.7 ms on, T1 is chosen under 1 and under 2.
- **The refusal at 7.4 ms protects a different run.** Here the late packet holds the same value. If P1 had crashed before anything was accepted, P2 would have had T2 chosen, and the late packet would hold T1.

Sources: [[1]](#r1)

<a id="sm-16"></a>
## `SM-16` Crash Points
<!-- Slow Motion |  | What the next proposer finds, depending on how far the first one got -->
What if Kaya's battery had died a call earlier? Then one or two aunts would have the date. Whether Ulrik hears of it depends on whom he reaches.

![Bars: with 0 acceptors 0 percent of the groups of three show the value, with 1 it's 60, with 2 it's 90, from 3 on 100](./figures/seen.svg)
*Figure 15: Below three it's luck, from three on it's certain. That edge is the majority. Counted by `build/ex1.py`.*

There are 10 ways to pick three of five. If one acceptor has the value, the groups without it are picked from the other four: 4 of 10, so 6 of 10 show it. With two, only 1 group of 10 misses both. With three, only two others remain, and no group of three fits in there.

| P1 dies | Slot 81 can end as | The client of T1 |
|---|---|---|
| before anybody accepted | T2 | hears nothing. T1 needs another slot |
| after 1 or 2 accepted | T1 or T2, depending on whom P2 hears | hears nothing |
| after 3 accepted | T1 only | hears nothing, or "done" |

So a client that hears nothing can conclude nothing. And a proposer that finds a value on one acceptor can't conclude either, which is why it always finishes it. The bars count groups as if each were equally likely. In a real network the nearest three answer, again and again the same.

<a id="sp-17"></a>
## `SP-17` Induction on Ballots
<!-- Safety Proof | Why it can't decide twice | The argument that covers every later number, in four steps -->
"The next caller finds the date" covers Ulrik. But what about the caller after him, and the one after that, who may never speak to anybody from Kaya's group?

![A grid with a row per number and a column per server. Number 1 is accepted on S1, S2, S3. Number 2 asked S3, S4, S5 and is accepted there. Number 3 asked S1, S4, S5 and is accepted on S4 only. Number 4 asked S2, S4, S5 and is accepted there. All rows say T1](./figures/ballots.svg)
*Figure 16: Rings show whom a number asked, green who then accepted. Each group of rings touches the green of the row that decided.*

Claim: if v is chosen under number n, then every accept message with a higher number also carries v.

1. Take the **first** number m above n whose accept message is sent. Its proposer has promises from a majority. A majority accepted v under n. The two groups share an acceptor, call it X.
2. X accepted v under n **before** it promised m. Had it promised m first, it would have refused n, because n is lower. So X reports v, or something it accepted later.
3. Nothing was sent with a number between n and m, since m is the first. So the highest number that anybody can report is n itself, and under n there is only one value: v. The proposer has to take v.
4. Now take the next number above m, and go through the same steps. Everything that was sent from n up to here carries v, so the highest report is one of those, and carries v. And so on, for every number.

Each rule was used once. Step 1 needs **majorities**. Step 2 needs the **promise**, and that X still knows it after a restart. Step 3 needs the **highest** number, and that **no number is used twice**. Leave one out and that step falls.

The proof says nothing about messages that are lost, late or doubled, and that's its strength: it never needed them to arrive.

Sources: [[1]](#r1)[[24]](#r24)

<a id="sp-18"></a>
## `SP-18` Two Ballot Fields
<!-- Safety Proof |  | Shortest runs in which a missing rule lets two values through -->
Which rule could one leave out? `build/break1.py` removes one at a time and then goes through **all** orders of calls, shortest first, with three acceptors. So these are the shortest ways to two decisions.

```text
$ python3 break1.py
caller keeps its own wish: 8 calls are enough. Random test: 27 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), 1 asks S2 (nothing), 1 tells S2 T1
    2 asks S2 (T1 under 1), 2 tells S1 T2, 2 tells S2 T2, 1 tells S3 T1
caller takes the first value it hears: 11 calls are enough. Random test: 0 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), 1 asks S2 (nothing), 1 tells S2 T1
    3 asks S2 (T1 under 1), 2 asks S3 (nothing), 2 tells S1 T2, 3 asks S1 (T2 under 2)
    3 tells S1 T1, 3 tells S2 T1, 2 tells S3 T2
acceptor ignores its promise: 8 calls are enough. Random test: 373 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), 1 asks S2 (nothing), 1 tells S1 T1
    1 tells S2 T1, 2 asks S3 (nothing), 2 tells S1 T2, 2 tells S2 T2
one number instead of two: 12 calls are enough. Random test: 0 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), 1 asks S2 (nothing), 1 tells S2 T1
    2 asks S2 (answer lost), 3 asks S2 (T1 under 2), 2 asks S3 (nothing), 2 tells S1 T2
    3 asks S1 (T2 under 2), 3 tells S1 T1, 3 tells S2 T1, 2 tells S3 T2
promise not flushed: 9 calls are enough. Random test: 16 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), S1 restarts, 1 asks S2 (nothing)
    1 tells S1 T1, 1 tells S2 T1, 2 asks S3 (nothing), 2 tells S1 T2
    2 tells S2 T2
disk lost, name kept: 9 calls are enough. Random test: 26 of 3,000 runs
    1 asks S1 (nothing), 2 asks S1 (nothing), S1 gets an empty disk, 1 asks S2 (nothing)
    1 tells S1 T1, 1 tells S2 T1, 2 asks S3 (nothing), 2 tells S1 T2
    2 tells S2 T2
```

Read it like the family's evening: "2 asks S1 (nothing)" is Ulrik's first call to S1, and S1 has noted nothing yet.

- **"Caller takes the first value it hears."** Number 3 hears T1 under 1 and T2 under 2, takes T1, and T2 gets chosen as well. The rule isn't "take over what you find", it's "take over the **highest**".
- **"One number instead of two."** S2 accepted T1 under 1 and later promised number 2. If it keeps a single number, it now reports "T1 under 2". That never happened, and it draws level with the real T2 under 2. After a promise for a still higher number it would even win.
- **"Promise not flushed."** S1 forgets a promise in a restart, and an old accept message gets through. How to write before you answer is in [Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md#rp-12).

![Two boxes. With two fields S2 says T1 under 1. With one field S2 says T1 under 2](./figures/onenumber.svg)
*Figure 17: S2 accepted T1 under number 1, and then promised number 2. With one field it reports a newer acceptance than it ever made.*

**And look at the last number in each line.** The random test found two of the six errors in none of its 3,000 runs. Both need three attempts that interlock in one particular way. A test that has run for a night without an error says little about such a rule. That's the reason why people write specifications for these protocols and let a program go through all orders, see [TLA+ & Model Checking](../../proving-a-design/tla-plus-model-checking/README.md). Lamport's own specification of Paxos has just four actions: `Phase1a`, `Phase1b`, `Phase2a`, `Phase2b` [[24]](#r24).

Sources: [[1]](#r1)[[24]](#r24)

<a id="ds-19"></a>
## `DS-19` Acceptor Record on Disk
<!-- Bytes | What is stored and sent | The two records an acceptor writes, byte by byte -->
Dorothea's notebook in bytes. The papers don't prescribe a format, so this one is the page's own. Real ones differ in details, and hold the same fields.

```text
$ python3 wire.py
ballot of Cassandra: fb282190-685c-11e6-71a2-e0d2d098d5d6
  time   136,911,587,241,370,000 x 100 ns = 2016-08-22 11:38:44.137000 UTC
  the other 8 bytes: 71a2e0d2d098d5d6

ballot = attempt x 256 + server: P1's first 257 = 0x0101, P2's first 258 = 0x0102, P1's second 513 = 0x0201

promise  23 bytes:  0f e2 f8 d8 | 01 | 00 00 00 00 00 00 00 51 | 00 00 00 00 00 00 01 02 | 00 00

accepted 37 bytes:  6c 5c 89 39 | 02 | 00 00 00 00 00 00 00 51 | 00 00 00 00 00 00 01 02 | 00 0e | 54 31 20 61 6e 61 20 2d 31 30 30 2e 30 30
             checksum   kind  slot                      ballot                    length  value
```

- **The promise belongs to the whole log**, so slot 81 here means "from 81 on". A stable leader causes one such record, and then none for as long as it leads.
- **The ballot is one number of 8 bytes** with the attempt in front. `01 02` is attempt 1 of server 2, so it's higher than `01 01`, attempt 1 of server 1. Comparing two numbers is one instruction.
- **The checksum** tells a half-written record from a whole one. The story of the torn line is in [Vote Record & Torn Writes](../../failure-models/crash-stop-crash-recovery/README.md#rp-13).
- **37 bytes for T1** means 10,000 a second × 37 = 370 KB/s per acceptor (**calc**). The bytes are harmless. The flushes aren't: at 0.9 ms one after another a disk makes 1,111 in a second, so an acceptor has to write many records with one flush. That's [group commit](../../../data-storage/read-vs-write-trade-offs/group-commit/README.md).

In code, the acceptor is short. This is Cassandra 3.11.10, shortened to its decisions [[15]](#r15):

```java
if (toPrepare.isAfter(state.promised)) {
    Tracing.trace("Promising ballot {}", toPrepare.ballot);
    SystemKeyspace.savePaxosPromise(toPrepare);
    return new PrepareResponse(true, state.accepted, state.mostRecentCommit);
}
...
if (proposal.hasBallot(state.promised.ballot) || proposal.isAfter(state.promised)) {
    Tracing.trace("Accepting proposal {}", proposal);
    SystemKeyspace.savePaxosProposal(proposal);
    return true;
}
```

`isAfter` is the "higher than" of prepare, and `hasBallot or isAfter` the "at least" of accept. `state.accepted` is what the aunt reads out. It carries its own ballot, so both numbers are there.

**A question for whoever runs it**: `savePaxosPromise` and `savePaxosProposal` are ordinary writes to a system table, and ask for no flush of their own. With the default `commitlog_sync: periodic` Cassandra confirms writes at once and flushes every 10,000 ms [[16]](#r16)[[27]](#r27). It follows from code and settings, and nobody tried it for this page, that a promise or an accepted value can be answered up to 10 s before it's safe from a power cut. By the same reading, a confirmed `IF` can be forgotten if enough copies lose power together.

Sources: [[15]](#r15)[[16]](#r16)[[27]](#r27)

<a id="ds-20"></a>
## `DS-20` A Real Paxos Trace
<!-- Bytes |  | One user name in Cassandra, message by message, and the time that hides in the ballot -->
Christopher Batey showed one decision in the log of a running Cassandra with three copies, in a talk in 2016 [[14]](#r14). Somebody registers a user name with `IF NOT EXISTS`. The lines are his, shortened, and the values of the row are left out:

```text
12:38:44.132  127.0.0.1  Parsing insert into users (...) values (...) if not exists
12:38:44.141  127.0.0.1  Sending PAXOS_PREPARE message to /127.0.0.3
12:38:44.142  127.0.0.1  Sending PAXOS_PREPARE message to /127.0.0.2
12:38:44.147  127.0.0.3  Promising ballot fb282190-685c-11e6-71a2-e0d2d098d5d6
12:38:44.166  127.0.0.1  Promising ballot fb282190-685c-11e6-71a2-e0d2d098d5d6
12:38:44.196  127.0.0.1  Sending PAXOS_PROPOSE message to /127.0.0.2
12:38:44.197  127.0.0.1  Sending PAXOS_PROPOSE message to /127.0.0.3
12:38:44.199  127.0.0.1  Accepting proposal Commit(fb282190-685c-11e6-71a2-e0d2d098d5d6, [lwts.users] key=...)
```

| In the trace | In Paxos | In the family |
|---|---|---|
| `127.0.0.1` | proposer, and one of the three acceptors | an aunt who also calls |
| `PAXOS_PREPARE` | prepare | the first call |
| `Promising ballot fb28...` | the promise | "I promise" |
| 30 ms between the last promise and the first propose | Cassandra reads the row here, to check the condition | |
| `PAXOS_PROPOSE` | accept | the second call |
| `Accepting proposal Commit(...)` | accepted, with number and value | the line in the notebook |

- **The ballot is a time.** Decoded by `wire.py`, `fb282190-685c-11e6-...` says 11:38:44.137 UTC. The log has local time, one hour ahead, so the ballot was made between parsing (.132) and sending (.141). The other 8 bytes are random, so that two attempts of the same moment still differ [[20]](#r20).
- **Three servers on one computer**: all addresses begin with 127, so the 67 ms aren't those of a real cluster.
- **The table behind it** is `system.paxos`. For each partition it holds `in_progress_ballot` (promised), `proposal_ballot` and `proposal` (accepted), and `most_recent_commit` (what's known to be decided) [[16]](#r16).
- **Acceptors there forget on purpose.** The entries expire after `gc_grace_seconds`, at least 3 hours [[16]](#r16). It's a bet that no message and no half-finished decision is older than that.

Sources: [[14]](#r14)[[16]](#r16)

<a id="lv-21"></a>
## `LV-21` Dueling Proposers
<!-- Liveness | When nothing is decided | How long two callers can hinder each other, measured in a model -->
How long can the family's Tuesday last? `duel.py` lets two proposers start up to 3 ms apart. As soon as one is refused, it takes a new number.

![Three curves of duels still open. With equal flush times and no pause 30 percent stay open for ever. With scattered flush times the curve falls to nearly 0 after 15 ms. With a random pause it reaches 0 after about 7 ms](./figures/duel.svg)
*Figure 18: Without any randomness three duels in ten never end. Chance is the cure, whether it comes from the disk or from a pause. Computed by `duel.py`, 1,000 runs for each curve.*

```text
$ python3 duel.py
same speed, second caller 1.0 ms later, no pause: after 30 ms nothing is chosen, highest number so far 29
callers  flush     pause                  p50     p99    open after 60 ms
      2  equal     no pause                2.7    > 60    29.8 %
      2  equal     random, up to 3 ms      2.7     6.2     0.0 %
      2  equal     random, up to 100 ms    2.7     4.2     0.0 %
      2  scatters  no pause                3.3    14.7     0.0 %
      2  scatters  random, up to 3 ms      3.2     7.9     0.0 %
      2  scatters  random, up to 100 ms    3.2     6.9     0.0 %
      5  equal     no pause               > 60    > 60    80.8 %
      5  equal     random, up to 3 ms      3.7    24.2     0.0 %
      5  equal     random, up to 100 ms    3.5     5.6     0.0 %
      5  scatters  no pause               15.0    > 60     8.0 %
      5  scatters  random, up to 3 ms      4.0    20.8     0.0 %
      5  scatters  random, up to 100 ms    3.8     7.7     0.0 %
```

**One duel by hand**, both equally fast, the second starting d ms after the first. P1's accept arrives at 1.8 ms, and P2's prepare at d + 0.3. So P1 is refused if d < 1.5. It hears that at 2.1 and its next prepare arrives at 2.4. P2's accept arrives at d + 1.8, and is too late if d > 0.6. For d between 0.6 and 1.5 each spoils the other one's round for ever. That's 0.9 of the 3 ms, or 30 %, and the simulation says 29.8 %.

- **In practice duels end by themselves**, because no two flushes take equally long. But with five callers and no pause even that is slow: half of the duels last longer than 15.0 ms.
- **A random pause** costs one of them a little and helps all. Cassandra 3.11 sleeps for a random time of up to 100 ms after each refusal [[20]](#r20). In the table that looks like the best line, but it only counts until **something** is chosen. The caller who sleeps waits 50 ms on average for a decision that took 3. Version 5.0 fits the pause to the measured times and lets it grow with each attempt [[21]](#r21).
- **A leader** ends the duel for good, until it's suspected wrongly. Then there are two for a moment, and it's a duel again.
- **The accident to look for**: many callers for one key, all with a short time limit. Each gives up and tries again, which adds more numbers. In Jepsen's test of 2013 most attempts on a single cell ran into the time limit at 50 a second [[23]](#r23). Put a queue in front of such a key, or give it a leader.

Sources: [[20]](#r20)[[21]](#r21)[[23]](#r23)

<a id="lg-22"></a>
## `LG-22` Leader Takeover
<!-- Running the Log | From paper to production | One message that covers a million slots, and how long nobody can write -->
When Ulrik takes over from Kaya, he asks for whole notebooks. "Prepare for slot 81 and all later slots" is one short message for infinitely many slots. An acceptor answers with entries only for those in which it has accepted something, and that's a handful [[1]](#r1).

```mermaid
sequenceDiagram
    participant P as P2 (Ulrik)
    participant A as S2, S3, S4
    Note over P: silence for<br/>150 to 300 ms
    P->>A: prepare(2, from slot 81)
    A->>P: 81: T1 under 1, 83: T3 under 1
    P->>A: accept 81 T1, 82 no-op, 83 T3
    P->>A: accept 84 T5 (new)
    A->>P: accepted 81 to 84
```
*Figure 19: One question and one bundle of answers for the whole log. The slots are those of `build/step5.py`.*

1. **Suspect**: the old leader is silent for longer than a time limit. Here it's 150 to 300 ms, as on the page about Raft.
2. **Phase 1** for all open slots: 1.5 ms.
3. **Phase 2** for what was found and for the gaps, all slots at once: 1.5 ms.
4. **New commands** may start in the slots after that, right after step 2. They only can't be carried out before the older slots are.

So the change itself takes 3 ms, and the time limit before it takes 50 to 100 times as long (**calc**). Whoever wants shorter outages works on step 1.

**How many slots can be open?** If the leader sends at most α (alpha) slots ahead of the last one it knows to be chosen, a gap can be at most α − 1 slots long [[1]](#r1). With 10,000 commands a second and 1.5 ms per decision it's about 15.

**The new leader needn't have a complete log.** In Raft it must, since nobody with an old log gets elected. In Multi-Paxos the promises bring what's missing. In return the answers can be long. A leader that was away for a while should first copy what's already decided, and only then ask.

**Old values get the new number.** T1, accepted under 1, is accepted again under 2. Raft leaves old entries with their old term and needs an extra rule for them, in [Commit Rule for Older Terms](../raft/README.md#sp-21).

Sources: [[1]](#r1)

<a id="lg-23"></a>
## `LG-23` Pipelining Window
<!-- Running the Log |  | How many decisions have to run at once, and what that costs in order -->
If Kaya waited for each round before the next, she'd get one line in 15 minutes. She doesn't have to wait.

![Two rising lines, values per second against open slots, both axes logarithmic. The near group reaches 10,000 at 15 open slots, the far group at 909](./figures/window.svg)
*Figure 20: Distance doesn't limit throughput, it only needs more open slots. Computed by `costs.py`. The lines leave out processor, disk and network, which end them sooner.*

**One point by hand**: a decision takes 1.5 ms. One after another that's 1,000 / 1.5 = 667 a second. For 10,000 a second, 10,000 × 0.0015 = 15 have to be under way at any time. With a majority in another region it's 10,000 × 0.0909 = 909.

- **The price is order.** Slot 82 can be decided before 81, but not carried out before it. One lost packet for 81 holds up everything behind it.
- **Batching is the other way**: 100 commands in one slot need 100 slots a second. It saves messages and flushes as well, and each command waits until the batch is full or its time is up.
- **Spanner's Paxos** runs many decisions at once because of long distances, and applies the writes in order [[12]](#r12).

Sources: [[12]](#r12)

<a id="lg-24"></a>
## `LG-24` Reconfiguration (Alpha)
<!-- Running the Log |  | How the log itself decides who may vote, and from which slot on -->
Zelda without her notebook has to go, and somebody new comes. Who decides that? The other aunts, in the same notebook: the list of members is just one more command.

![Six slots in two frames. Slot 85 holds the change from S5 to S6. Slots 85 to 88 are decided by S1 to S5, slots from 89 on by S1 to S4 and S6](./figures/alpha.svg)
*Figure 21: With alpha = 4 the change in slot 85 counts from slot 89 on. The three slots between were perhaps already under way.*

The trouble is the slots that are open at that moment. If slot 86 is sent before 85 is decided, who votes on 86? Lamport's answer: a change in slot i counts from slot **i + α** on, and nobody may open slot i + α before slot i is known [[22]](#r22). Then everybody who opens a slot knows its voters.

- **Alpha limits the speed.** At most α slots are open, so α = 4 gives 4 / 1.5 ms = 2,667 commands a second. For 10,000 it has to be at least 15 (**calc**).
- **Hurry it up with no-ops.** If a change must count now, the leader fills the next α − 1 slots with no-ops.
- **The new member must learn the state first**, or a dead S1 soon leaves the group with two complete copies.
- **One at a time isn't demanded here**, since each slot has exactly one list of voters. Raft uses its new list as soon as it's in the log, and needs other rules: [Membership Changes & Learners](../raft/README.md#op-23).

Google's authors wrote in 2007 that the literature called this simple, and left out its subtleties. Their random tests found errors in their own version of it [[3]](#r3).

Sources: [[3]](#r3)[[22]](#r22)

<a id="lg-25"></a>
## `LG-25` Reads & Master Leases
<!-- Running the Log |  | How a leader answers without asking anybody, and what that rests on -->
May Kaya answer "where is the reunion?" from her own notes? Two things have to be true.

- **Her notes are complete.** A new leader first gets every slot chosen that it took over, and carries them out. And a read waits until everything that was chosen before it arrived has been carried out. Between steps 2 and 3 of [Leader Takeover](#lg-22) P2 leads, knows T1 only from the reports, and hasn't carried it out. It would answer 500.00 for Ana's account, although T1 was chosen long ago and 400.00 are left.
- **Nobody has taken over in the meantime.** There are three ways to be sure of that:

| Way | Costs | Rests on |
|---|---|---|
| put the read into a slot like a command | 1.5 ms and a flush on each acceptor | nothing new |
| ask a majority whether the number is still valid, then read | 0.6 ms, no flush | nothing new |
| **master lease**: the others promise not to follow anybody else for a while | nothing per read | clocks that run at nearly the same speed |

With Google's Paxos for Chubby, the replicas refuse messages of other would-be leaders while the lease runs. Leaders there kept it for days at a time [[3]](#r3). In Spanner a leader's lease is 10 seconds long by default [[12]](#r12). The third way breaks when a clock runs wrong or a process sleeps, and the arithmetic for that is in [Leases](../../coordination-services/leases/README.md). What "newest value" means exactly is in [Linearizability](../../consistency-models/linearizability/README.md).

**Reading from any one acceptor is wrong**, even if it has the value. It may have accepted something that's never chosen, or it hasn't heard of the newest slot.

Sources: [[3]](#r3)[[12]](#r12)

<a id="lg-26"></a>
## `LG-26` Snapshots & Catch-Up
<!-- Running the Log |  | What to send to a server that missed a million slots -->
Winnie was on a cruise. Does somebody read her every line she missed, or only the result? A server that was away doesn't need votes for old slots. It needs their results, and gets them from any other server that knows them.

| Away for | Slots missed | Log to send, 37 bytes each | Snapshot to send |
|---|---:|---:|---:|
| 100 s | 1 million | 37 MB, 0.4 s | 8 GB, 80 s |
| 1 hour | 36 million | 1.3 GB, 13 s | 8 GB, 80 s |
| 6 hours | 216 million | 8 GB, 80 s | 8 GB, 80 s |

All values are **calc**, at 10,000 slots a second and 100 MB/s. So for up to six hours the log is the shorter way, if it's still kept. It also has to be carried out again, command by command, which takes longer than copying.

- **Cutting the log**: a server writes a *snapshot*, the state after slot n, and may then delete everything up to n. The snapshot must name n and the member list at that slot. Google's version hands the program a "handle" with exactly that [[3]](#r3).
- **The promise is not part of the log.** It must survive the cut. A tidy-up that deletes "everything old" and takes the promise with it does what the bath did to Zelda.

Sources: [[3]](#r3)

<a id="lg-27"></a>
## `LG-27` Acceptor Disk Loss
<!-- Running the Log |  | The fault that looks healthy for days, and why the old name must not come back -->
S5's drive fails on Friday. The operator puts in an empty one and starts S5 under its old name. It answers, its lights are green, and nothing is wrong for days. The damage shows when the leader changes and S5's empty answer completes a majority, as Ulrik's Saturday did. By then nobody thinks of the drive.

| Day | What the operator sees | What's true |
|---|---|---|
| Friday | S5 is down, 4 of 5 answer | the lake is on S1, S2 and S5's dead drive |
| Friday evening | S5 is back, 5 of 5 answer | two disks have the lake. S5's promise is gone as well |
| the next days | everything green, the leader decides new slots | slot 82 hangs on two disks |
| the leader changes | a normal takeover | S3, S4 and S5 know nothing of slot 82, and it's decided again |

- **One is enough.** A crash that leaves the disk intact costs the group nothing. An empty disk under the old name isn't a crash, it's an acceptor that breaks its word. In [Two Ballot Fields](#sp-18) the line "disk lost, name kept" needs 9 calls to decide twice.
- **Right way**: remove S5 by a decision of the group, then add S6 with the state copied. Why that order, and which shortcut turned out to be wrong, is in [Amnesia & Replica Replacement](../../failure-models/crash-stop-crash-recovery/README.md#dk-16).
- **Make the mistake impossible**: a server that finds an empty disk, although the member list names it, refuses to start. A backup of the virtual machine is the same trap with an old notebook instead of an empty one, and that check doesn't see it.

<a id="va-28"></a>
## `VA-28` Flexible Paxos
<!-- Variants | One rule relaxed | Which two groups really have to meet -->
Do two groups of aunts who **note** something have to share one? Or only a group that notes and a later group that's **asked**? Look at the proof: only step 1 needs an overlap, between those who **accepted** and those who are **asked** later. Two groups that accept under different numbers never need to meet. Howard, Malkhi and Spiegelman showed that in 2016 [[5]](#r5).

```text
$ python3 ex4.py
first calls  second calls  always meet  down: values go on  down: a new caller can start
          3             3  yes                            2                              2
          4             2  yes                            3                              1
          5             1  yes                            4                              0
          3             2  NO                             3                              2
          2             4  yes                            1                              3
```

With 4 and 2, a command needs only two disks of five. If all flushes took equally long, that would save nothing here, since all others are equally far. But flushes scatter, and at p99 it's 4.1 against 2.6 ms, because fewer slow disks are waited for (`costs.py`, with the leader's own disk as one of the five and the round trip to the others). In return a new leader needs four of five. If two are down, the old leader goes on, and if it falls too, nobody can follow it. That's a good trade when leaders seldom change and you can wait for a repair.

Sources: [[5]](#r5)

<a id="va-29"></a>
## `VA-29` Fast Paxos
<!-- Variants |  | How "whoever calls first" comes back, with a larger group -->
The first scene, in which aunts note the first date they hear, had one advantage: it was quick. Fast Paxos lets clients send straight to the acceptors, without a leader in between, and then the value is learned after two message delays instead of three [[6]](#r6).

| | Leader's round | Fast round |
|---|---|---|
| Who sends the value | the leader | each client itself |
| Way of a value | client, leader, acceptors, learner: 3 messages | client, acceptors, learner: 2 messages |
| Yes needed, of 5 | 3 | 4 |
| Two clients at once | the leader puts them in order | they may collide, and a further round settles it |

It pays with a larger group. Any two fast groups and any later group of askers must have a common member [[6]](#r6). With five acceptors and askers in threes, fast groups need four: 4 + 4 + 3 − 2 × 5 = 1. With three it would be 3 + 3 + 3 − 10, less than 1 (**calc**).

And if two clients call at once, the aunts are split again as in Figure 2. Now it isn't the end: a leader notices the collision and settles it in an ordinary round. So Fast Paxos helps where collisions are rare, and hurts where many write to the same thing.

Sources: [[6]](#r6)

<a id="va-30"></a>
## `VA-30` EPaxos, CASPaxos & Disk Paxos
<!-- Variants |  | Without a leader, without a log, and without servers -->
| Variant | What it drops | What it gains | What it costs |
|---|---|---|---|
| **EPaxos**, 2013 | the leader | any server decides commands that don't touch the same data in one round trip, with 4 of 5 servers, or 3 in the optimized version. Good across regions | commands need a graph of who comes before whom, and recovery is hard, see [EPaxos Ballot Bug](#rc-35) [[7]](#r7) |
| **CASPaxos**, 2018 | the log | one register per key. The caller sends a function such as "add 1 if it's below 10", and no log has to be cut | two round trips, or one if the same proposer changes the same key again: the next prepare travels with this accept. Duels on busy keys [[9]](#r9) |
| **Disk Paxos** | the acceptors' processors | the notebooks are plain disks in a storage network, and it goes on as long as most disks work and one server lives | each step writes own blocks and reads those of all others [[10]](#r10) |

Cassandra's `IF` is close to the second row: one decision at a time per partition, no leader, no log of old ones.

Sources: [[7]](#r7)[[9]](#r9)[[10]](#r10)

<a id="pr-31"></a>
## `PR-31` Paxos vs Raft
<!-- In Production | Where it runs | The same evening in both languages, message by message -->
In normal operation the two send the same messages. The words differ:

| Multi-Paxos | Raft | Difference |
|---|---|---|
| ballot | term | in Paxos each server has its own numbers. In Raft two may want the same term, and one vote per term decides |
| prepare | RequestVote | Raft's carries the end of the candidate's log |
| promise, with accepted values | vote, a plain yes | a Raft voter refuses whoever has an older log. A Paxos acceptor brings the newcomer up to date |
| accept(number, slot, value) | AppendEntries(term, position, entries) | Raft's also carries position and term of the entry just before. A follower that lacks that one refuses, so its log has no gaps |
| accepted | success | the same: on disk, then answer |
| chosen up to slot n, under this number | commitIndex | Raft has already compared the logs, so the position alone is enough. A Paxos server has to compare the number of each entry |
| no-op for gaps | no-op at the start of a term | Raft uses it to commit old entries |

So Raft moves the work of the takeover into the question **who may lead**, and Paxos into the question **what the leader has to take over**. Howard and Mortier wrote both in the same words in 2020, and found that they differ only in how a leader is elected. The gaps are a choice: Raft decides in order, Paxos typically may decide out of order, and then needs a way to fill the holes [[4]](#r4). What follows from it is in [Raft vs Multi-Paxos](../raft/README.md#pr-33).

Sources: [[4]](#r4)

<a id="pr-32"></a>
## `PR-32` Chubby, Spanner & DynamoDB
<!-- In Production |  | What three large systems say about their own Paxos -->
| System | One Paxos group is | Leader | Special |
|---|---|---|---|
| Chubby, Google's lock service [[13]](#r13)[[3]](#r3) | a cell, typically 5 replicas | "master" with a lease | a small database on top of a fault-tolerant log |
| Spanner, Google's database [[12]](#r12) | a *tablet*, a piece of a table | lease of 10 s by default | many slots at once. Two-phase commit between groups |
| DynamoDB, Amazon [[11]](#r11) | the replicas of one partition | renews a lease. Only the leader takes writes and strongly consistent reads | **log replicas**: members that keep only the recent log and no data |

The log replica is the acceptor of this page in its purest form: it promises, stores and answers, and knows nothing about tables. If one member of a partition dies, a log replica can be added in a few seconds, since only the recent log has to be copied [[11]](#r11). Rebuilding a full member can take several minutes, and all that time the group has one copy less.

Sources: [[3]](#r3)[[11]](#r11)[[12]](#r12)[[13]](#r13)

<a id="rc-33"></a>
## `RC-33` Paxos Made Live, 2007
<!-- Real Cases | One rule each | What broke at Google, although the algorithm was proven -->
**What it was.** Google's lock service Chubby ran on a bought database with a history of replication errors. A team replaced it with its own, built on Paxos, and wrote down what happened. A page of pseudocode had become several thousand lines of C++ [[3]](#r3).

**What went wrong**, in more than 100 machine years of operation:

| What people saw | Cause given | What followed |
|---|---|---|
| time limits hit, one leader after another replaced, each new one flooded by clients | ten times as many worker threads as before starved other important ones | they went back to the old version in one data center |
| **15 hours of data lost** in that step back | an old snapshot was used by accident. The way back was poorly documented, the operator had never done it, and nobody from the team was there | several datasets had to be rebuilt |
| about 30 minutes of data lost, months later | the upgrade script stumbled over files left by the first failed upgrade, and the cell ran on a snapshot that was months old | |
| no accident: the team noticed that a write could succeed although the leader had lost its office and got it back in between | Chubby expected such a write to fail | *epoch numbers*: each write carries a number that changes with every change of leader |
| three times a replica differed from the others | an operator's error, one never explained (perhaps faulty memory), and probably a stray memory access | a second database of checksums, compared at each access |
| small flushes hung for seconds | Linux 2.4 wrote a large snapshot at the same time | large files are written in small pieces, each flushed |

**The lesson.** None of these entries blames the two phases. The losses came from around them: old files, a step nobody had practiced, a promise between two programs that nobody had written down. Their best tool was a test that plays random failures in **one thread, from a single starting number**, so that each error can be played again exactly. It found errors in the member changes and in the handling of damaged disks [[3]](#r3). `build/step3.py` is a tiny version of it.

*In the family: the rules for the aunts were right. Somebody gave them last year's notebooks.*

Sources: [[3]](#r3)

<a id="rc-34"></a>
## `RC-34` Cassandra Lightweight Transactions, 2013 to 2021
<!-- Real Cases |  | How "take the highest value" and "finish what you find" were each missing once -->
**First error, before 2.0.1, 2013.** Cassandra 2.0 brought `IF`, on top of Paxos. Kyle Kingsbury tested it for his series Jepsen: several clients changed one cell with compare-and-set. The released 2.0.0 hung after about ten transactions. A build in which two errors were already repaired ran on, and in a run slowed to 5 a second it confirmed 829 writes and lost 3 of them, without any cut in the network [[23]](#r23).

The tests led to ticket 6012, among others: the proposer kept only the report with the most recent ballot, **whether or not it had a value**. So a server that had promised something newer and accepted nothing could hide the value of another one. In the words of this page: Zelda says "I've promised number 5 and noted nothing", and Ulrik forgets what Dorothea read out. It was fixed in 2.0.1 [[26]](#r26).

**Second error, from 2.0.0 on, repaired in 3.0.24 and 3.11.10.** This one is quieter.

![Three pictures. A write is accepted only by copy A. A reader asks B and C and finds nothing. The reader asks A and B and finds the value](./figures/cassandra.svg)
*Figure 22: Each single answer was right, and together they're impossible. After ticket 12126.*

- **What a reader could see**, according to the ticket, whose author found it by reading the code: a serial read finds nothing, and the next one finds a value that was written **before** the first read.
- **What happened inside**: a write had reached one copy of three and died. The first reader asked the other two, saw that nothing was in progress, and answered "nothing" without leaving a trace. The second one met the copy with the value, and finished it, as Paxos demands.
- **The cause**: a reader who finds nothing also makes a decision, "nothing so far", and Cassandra didn't have it accepted.
- **What was changed**: now an empty value is proposed and accepted, so that the old one can never come back. That's in 3.0.24, 3.11.10 and 4.0 [[17]](#r17)[[20]](#r20). It costs a serial read one more round trip, 3 instead of 2 in `v1` [[19]](#r19). There's a switch to turn the repair off, and the log then warns that serial reads aren't linearizable [[20]](#r20). In 4.1 came `v2`, which needs fewer round trips [[18]](#r18).

[Exercise 3](#by-39) replays it with the acceptors from this page.

*In the family: a niece asks two aunts for the place, hears "none yet", and books a hotel. An hour later a third aunt remembers Kaya's half-finished round.*

Sources: [[17]](#r17)[[18]](#r18)[[20]](#r20)[[23]](#r23)[[26]](#r26)

<a id="rc-35"></a>
## `RC-35` EPaxos Ballot Bug
<!-- Real Cases |  | The missing field that a specification and a program both lived with -->
**What it was.** EPaxos, Paxos without a leader, was published in 2013 with a proof, a specification in TLA+ and a program in Go. In 2019 Pierre Sutra showed a run in which two servers disagree [[8]](#r8).

**What happened inside.** The run has three servers and 24 steps, several of them recoveries one after another. For the same command, one server ends with an empty list of predecessors, and another one with the list {c1}. They'd carry out the two commands in different orders, and their data would differ from then on.

| Step in the paper | p1 | p2 | p3 |
|---:|---|---|---|
| 7 | | | accepted, 1, {c1} |
| 15 | accepted, 2, {} | accepted, 2, {} | accepted, 1, {c1} |
| 17 | accepted, 2, {} | accepted, 2, {} | accepted, **3**, {c1} |
| 24 | **committed, 4, {c1}** | **committed, 2, {}** | accepted, 4, {c1} |

A cell shows the state, the single ballot number, and the list. Look at p3 between steps 15 and 17: it only joined ballot 3, and from then on it seems to have accepted {c1} there [[8]](#r8).

**The cause** is in one sentence of his paper: specification and program keep a **single** ballot number, where two are needed, the last one joined and the last one under which the server voted. A server that votes in ballot 1 and then joins ballot 3 reports its old vote as if it were from the newest one. That's the line "one number instead of two" in [Two Ballot Fields](#sp-18). The pseudocode in the original paper had it right, and asked for "the most recent ballot number accepted" [[8]](#r8).

**What was changed.** Sutra names the cure, a second variable. Whether each program that was built on the code has it, his paper doesn't say, and this page hasn't checked.

**Why nobody saw it.** He notes that this run lies in a set of states too large for the model checker to search in reasonable time, so he had to lead the checker to it by hand [[8]](#r8). The random test on this page didn't find its small relative either. A finished proof covers the text it was written for. The program is another text.

*In the family: an aunt writes the number of her last promise next to an old date, and the oldest wish looks like the newest one.*

Sources: [[7]](#r7)[[8]](#r8)

# Build your own
Python 3.9 or later, nothing to install. Put all files into one folder. Each step uses the ones before it.

<a id="by-36"></a>
## `BY-36` Acceptors & Two Proposers
<!-- Build Your Own | Five steps | The three fields, the two calls, and the evening with a clock -->
**Step 1** is the whole of Paxos in about 20 lines: `prepare`, `accept` and `pick`. First the family's rule "note the first date you hear", then the two calls.

```python
# Step 1: five notebooks and two kinds of call. No network and no clock yet. Run: python3 step1.py
class Acceptor:
    """An aunt with her notebook. These three fields are all that she has to remember."""
    def __init__(self, name):
        self.name, self.promised, self.ballot, self.value = name, 0, 0, None

    def prepare(self, n):                    # first call: "Promise not to listen to anybody below n"
        if n <= self.promised:
            return ("no", self.promised)
        self.promised = n
        return ("promise", self.ballot, self.value)      # and what she has noted so far

    def accept(self, n, value):              # second call: "Then note this, under number n"
        if n < self.promised:
            return ("no", self.promised)
        self.promised = self.ballot = n
        self.value = value
        return ("accepted", n)


def pick(promises, wish):
    """The rule on which everything rests: the noted value with the highest number, or else my own wish."""
    ballot, value = max((p[1:] for p in promises), key=lambda p: p[0])
    return value if ballot else wish


def propose(n, wish, aunts):
    answers = [a.prepare(n) for a in aunts]
    promises = [r for r in answers if r[0] == "promise"]
    if len(promises) < 3:
        return print(f"  number {n}: only {len(promises)} promises, give up")
    value = pick(promises, wish)
    noted = [a.accept(n, value)[0] for a in aunts].count("accepted")
    print(f"  number {n}: wanted {wish}, told them {value}, noted by {noted} of 5" + (", decided" if noted >= 3 else ""))


def show(aunts):
    for a in aunts:
        print(f"    {a.name:8} promised {a.promised}, noted " + (f"{a.value} under {a.ballot}" if a.value else "nothing"))


if __name__ == "__main__":
    print("Whoever calls first wins. Dorothea is away:")
    book = {}
    calls = [("Hilde", "June 14"), ("Zelda", "June 21"), ("Bettina", "June 14"), ("Winnie", "June 21")]
    calls += [(name, date) for name in ("Hilde", "Bettina", "Winnie", "Zelda") for date in ("June 14", "June 21")]
    refused = [call for call in calls if book.setdefault(call[0], call[1]) != call[1]]
    dates = list(book.values())
    print(f"  June 14: {dates.count('June 14')} of 5, June 21: {dates.count('June 21')} of 5. {len(refused)} later calls changed nothing")
    assert max(dates.count(d) for d in dates) == 2

    print("Two calls and a number:")
    hilde, bettina, dorothea, winnie, zelda = aunts = [Acceptor(n) for n in ("Hilde", "Bettina", "Dorothea", "Winnie", "Zelda")]
    propose(1, "June 14", [hilde, bettina, dorothea])
    propose(2, "June 21", [dorothea, winnie, zelda])
    print("  Kaya's words on Winnie's answering machine:", winnie.accept(1, "June 14"))
    show(aunts)
    assert {a.value for a in aunts} == {"June 14"}
```

```text
$ python3 step1.py
Whoever calls first wins. Dorothea is away:
  June 14: 2 of 5, June 21: 2 of 5. 4 later calls changed nothing
Two calls and a number:
  number 1: wanted June 14, told them June 14, noted by 3 of 5, decided
  number 2: wanted June 21, told them June 14, noted by 3 of 5, decided
  Kaya's words on Winnie's answering machine: ('no', 2)
    Hilde    promised 1, noted June 14 under 1
    Bettina  promised 1, noted June 14 under 1
    Dorothea promised 2, noted June 14 under 2
    Winnie   promised 2, noted June 14 under 2
    Zelda    promised 2, noted June 14 under 2
```

Number 2 wanted June 21 and told them June 14. The last lines are the five notebooks at the end of Monday.

**Step 2** gives the same acceptors a clock, a network and a crash. `deliver` lets the acceptor decide, waits for the flush, and only then sends the answer. The proposer is driven by the answers that arrive.

```python
# Step 2: a clock, a network and a crash. Times in ms: 0.3 for each way, 0.9 to store safely. Run: python3 step2.py
import heapq
from step1 import Acceptor, pick

WAY, FLUSH = 0.3, 0.9


class World:
    def __init__(self):
        self.now, self.todo, self.count, self.dead = 0.0, [], 0, set()

    def after(self, wait, action, *args):
        self.count += 1                          # keeps events of the same moment in their order
        heapq.heappush(self.todo, (round(self.now + wait, 3), self.count, action, args))

    def run(self):
        while self.todo:
            self.now, _, action, args = heapq.heappop(self.todo)
            action(*args)

    def log(self, who, text):
        print(f"{self.now:5.1f}  {who:3} {text}")


class Proposer:
    def __init__(self, world, name, wish, servers):
        self.w, self.name, self.wish, self.servers = world, name, wish, servers

    def start(self, n, ask, late=()):
        self.n, self.promises, self.noted, self.late = n, [], [], late
        self.ask, self.value = ask, None
        self.w.log(self.name, f"prepare({n}) to {', '.join(a.name for a in ask)}")
        for a in ask:
            self.w.after(WAY, self.deliver, a, a.prepare, (n,), self.on_promise)

    def deliver(self, a, method, args, back):    # the acceptor decides, stores it, and only then answers
        reply = method(*args)
        if reply[0] == "no":
            self.w.log(a.name, f"refuses {self.name}'s number {args[0]}: promised {a.promised}")
            return self.w.after(WAY, back, a, reply)
        self.w.after(FLUSH, self.stored, a, (a.promised, a.ballot, a.value), reply, back)

    def stored(self, a, fields, reply, back):
        value = f"{fields[2]} under {fields[1]}" if fields[2] else "nothing"
        self.w.log(a.name, f"on disk: promised {fields[0]}, accepted {value}")
        on_disk[a.name] = fields
        same = [n for n, f in on_disk.items() if f[1] == fields[1] and f[2]]
        if reply[0] == "accepted" and len(same) == 3:
            self.w.log("", f"--> {fields[2]} is chosen: {', '.join(sorted(same))} have accepted number {fields[1]}")
        self.w.after(WAY, back, a, reply)

    def on_promise(self, a, reply):
        if self.name in self.w.dead or self.value or reply[0] == "no":
            return
        self.promises.append(reply)
        if len(self.promises) == 3:
            self.value = pick(self.promises, self.wish)
            why = "nobody has accepted anything, so my own" if self.value == self.wish else f"not my {self.wish}"
            self.w.log(self.name, f"three promises. accept({self.n}, {self.value}): {why}")
            for s in self.ask + list(self.late):
                self.w.after(5.9 if s in self.late else WAY, self.deliver, s, s.accept, (self.n, self.value), self.on_noted)

    def on_noted(self, a, reply):
        if self.name not in self.w.dead and reply[0] == "accepted":
            self.noted.append(a.name)
            if len(self.noted) == 3:
                self.w.log(self.name, f"three have accepted {self.value}. Now I know it")


def crash(world, name):
    world.dead.add(name)
    world.log(name, "crashes")


if __name__ == "__main__":
    on_disk = {}
    w = World()
    s = [Acceptor(f"S{i}") for i in range(1, 6)]
    p1, p2 = Proposer(w, "P1", "T1", s), Proposer(w, "P2", "T2", s)
    w.after(0.0, p1.start, 1, s[:3], [s[3]])     # P1's packet to S4 is late: it arrives after 5.9 ms
    w.after(2.6, crash, w, "P1")
    w.after(4.0, p2.start, 2, s[2:])
    w.run()
    assert {f[2] for f in on_disk.values()} == {"T1"}
```

```text
$ python3 step2.py
  0.0  P1  prepare(1) to S1, S2, S3
  1.2  S1  on disk: promised 1, accepted nothing
  1.2  S2  on disk: promised 1, accepted nothing
  1.2  S3  on disk: promised 1, accepted nothing
  1.5  P1  three promises. accept(1, T1): nobody has accepted anything, so my own
  2.6  P1  crashes
  2.7  S1  on disk: promised 1, accepted T1 under 1
  2.7  S2  on disk: promised 1, accepted T1 under 1
  2.7  S3  on disk: promised 1, accepted T1 under 1
  2.7      --> T1 is chosen: S1, S2, S3 have accepted number 1
  4.0  P2  prepare(2) to S3, S4, S5
  5.2  S3  on disk: promised 2, accepted T1 under 1
  5.2  S4  on disk: promised 2, accepted nothing
  5.2  S5  on disk: promised 2, accepted nothing
  5.5  P2  three promises. accept(2, T1): not my T2
  6.7  S3  on disk: promised 2, accepted T1 under 2
  6.7  S4  on disk: promised 2, accepted T1 under 2
  6.7  S5  on disk: promised 2, accepted T1 under 2
  6.7      --> T1 is chosen: S3, S4, S5 have accepted number 2
  7.0  P2  three have accepted T1. Now I know it
  7.4  S4  refuses P1's number 1: promised 2
```

This is the table of [Two Proposers & a Crash](#sm-15). The line with the arrow is printed by somebody who sees all disks at once. No server can do that.

<a id="by-37"></a>
## `BY-37` Random Runs & All Runs
<!-- Build Your Own |  | Two ways to look for an order that breaks it, and what each of them misses -->
A run is a list of calls in any order. A lost message is a call that doesn't happen, a late one happens later, and a lost answer is a call that only the acceptor knows of. **Step 3** plays random lists with six numbers and five acceptors.

```python
# Step 3: try to break it. A run is a list of calls in any order. Lost calls, late calls, restarts. Run: python3 step3.py
import random
from step1 import Acceptor, pick


class Group:
    """Five acceptors, and callers with numbers 1 to 6. Odd numbers want T1, even ones T2."""
    Voter = Acceptor
    pick = staticmethod(pick)

    def __init__(self, size=5):
        self.voters = [self.Voter(f"S{i + 1}") for i in range(size)]
        self.need = size // 2 + 1
        self.promises, self.value, self.votes = {}, {}, {}

    def ask(self, n, i, lost=False):             # first call. If the answer is lost, only the acceptor knows of it
        reply = self.voters[i].prepare(n)
        if reply[0] == "promise" and not lost:
            self.promises.setdefault(n, {})[i] = reply

    def tell(self, n, i):                        # second call. The value is fixed once, with the first of them
        if n not in self.value:
            self.value[n] = self.pick(self.promises[n].values(), "T1" if n % 2 else "T2")
        if self.voters[i].accept(n, self.value[n])[0] == "accepted":
            self.votes.setdefault(n, set()).add(i)

    def restart(self, i):                        # the disk is still there, so nothing is lost
        pass

    def chosen(self):                            # seen from above. No server knows this
        return {self.value[n] for n, who in self.votes.items() if len(who) >= self.need}


def random_run(group, rng, calls=60):
    story = []
    for _ in range(calls):
        n, i = rng.randint(1, 6), rng.randrange(len(group.voters))
        if rng.random() < 0.05:
            step = ("restart", i)
        elif len(group.promises.get(n, [])) >= group.need and rng.random() < 0.8:
            step = ("tell", n, i)
        else:
            step = ("ask", n, i, rng.random() < 0.1)
        getattr(group, step[0])(*step[1:])
        story.append(step)
        if step[0] == "tell" and len(group.chosen()) > 1:
            break
    return story


def test(kind, runs, seed=32):
    rng, decided, broken = random.Random(seed), 0, 0
    for _ in range(runs):
        group = kind()
        random_run(group, rng)
        decided += len(group.chosen()) == 1
        broken += len(group.chosen()) > 1
    return decided, broken


if __name__ == "__main__":
    decided, broken = test(Group, 10_000)
    print(f"10,000 random runs: {decided:,} decided, {10_000 - decided - broken:,} undecided, {broken} with two values")
    assert broken == 0
```

```text
$ python3 step3.py
10,000 random runs: 6,078 decided, 3,922 undecided, 0 with two values
```

Many runs end undecided, since six callers hinder each other. That's allowed. Two values aren't.

**Step 4** leaves nothing to chance. It begins with an empty group and makes every possible call, then every possible call after that, until no new state turns up. The rules stand there a second time, as plain functions, with a switch for each. Who has promised or accepted is kept as a number with one bit per acceptor: binary `101` means S1 and S3, `1 << i` is the bit of acceptor i, and `|` adds it.

```python
# Step 4: not some orders but all of them. Three acceptors, numbers 1 to 3, every call that is possible. Run: python3 step4.py
WISH = {1: "T1", 2: "T2", 3: "T1", 4: "T2"}
RIGHT = {"pick": "highest", "check": True, "numbers": 2, "restart": None}


def two(who):                                    # a majority of three. Bit i stands for acceptor i
    return bin(who).count("1") >= 2


def calls(state, last, rules):
    """Every state that is one call away. voter = (promised, ballot, value), caller = (who promised, best ballot, value, fixed)."""
    voters, callers, votes = state
    for i, (promised, ballot, value) in enumerate(voters):
        for n in range(1, last + 1):
            who, best, found, fixed = callers[n - 1]
            if n > promised and not fixed:                                   # first call
                after = voters[:i] + ((n, ballot, value),) + voters[i + 1:]
                told = promised if rules["numbers"] == 1 and value else ballot
                better = value and (told > best if rules["pick"] == "highest" else not found)
                heard = (who | 1 << i, told, value, False) if better else (who | 1 << i, best, found, False)
                yield ("ask", n, i, told, value), (after, callers[:n - 1] + (heard,) + callers[n:], votes)
                yield ("lost", n, i, told, value), (after, callers, votes)
            if two(who) and (n >= promised or not rules["check"]):         # second call
                what = fixed or (WISH[n] if rules["pick"] == "own" else found or WISH[n])
                after = voters[:i] + ((max(n, promised), n, what),) + voters[i + 1:]
                fix = callers[:n - 1] + ((who, best, found, what),) + callers[n:]
                yield ("tell", n, i, n, what), (after, fix, votes[:n - 1] + (votes[n - 1] | 1 << i,) + votes[n:])
        if rules["restart"] == "no flush" and promised > ballot:
            yield ("restart", 0, i, 0, 0), (voters[:i] + ((ballot, ballot, value),) + voters[i + 1:], callers, votes)
        if rules["restart"] == "empty disk" and promised:
            yield ("empty", 0, i, 0, 0), (voters[:i] + ((0, 0, None),) + voters[i + 1:], callers, votes)


def chosen(state):
    return {state[1][n][3] for n, who in enumerate(state[2]) if two(who)}


def search(last=3, **changed):
    """Breadth first: the first broken state that turns up is one with the fewest calls."""
    rules = {**RIGHT, **changed}
    first = (((0, 0, None),) * 3, ((0, 0, None, False),) * last, (0,) * last)
    came_from, level = {first: None}, [first]
    while level:
        following = []
        for state in level:
            for call, after in calls(state, last, rules):
                if after not in came_from:
                    came_from[after] = (state, call)
                    if len(chosen(after)) > 1:
                        return came_from, after
                    following.append(after)
        level = following
    return came_from, None


if __name__ == "__main__":
    states, broken = search()
    decided = sum(len(chosen(s)) == 1 for s in states)
    print(f"{len(states):,} different states, {decided:,} of them decided, two values in none: {broken is None}")
    assert broken is None
```

```text
$ python3 step4.py
94,780 different states, 70,975 of them decided, two values in none: True
```

With three acceptors and three numbers there's no order that decides twice. That isn't a proof for five acceptors and a hundred numbers. The proof is in [Induction on Ballots](#sp-17). But an error in the rules would very likely show up here, as the next program demonstrates.

<a id="by-38"></a>
## `BY-38` Break It
<!-- Build Your Own |  | Take out one rule at a time and get two dates -->
`break1.py` removes one rule at a time. The search of step 4 finds the shortest broken run, and the random test of step 3 shows how likely you'd have been to notice.

```python
# Break it: take out one rule at a time, and look for the shortest way to two values. Run: python3 break1.py [short]
import sys
from step1 import Acceptor, pick
from step3 import Group, test
from step4 import search


class NoPromise(Acceptor):                       # does whatever it's told, however low the number
    def accept(self, n, value):
        self.promised, self.ballot, self.value = max(n, self.promised), n, value
        return ("accepted", n)


class OneNumber(Acceptor):                       # reports the last number it saw, not the one it accepted under
    def prepare(self, n):
        seen = self.promised if self.value else 0
        reply = super().prepare(n)
        return reply if reply[0] == "no" else ("promise", seen, self.value)


class NoFlush(Group):                            # after a restart only the accepted value is there
    def restart(self, i):
        self.voters[i].promised = self.voters[i].ballot


class EmptyDisk(Group):                          # a new notebook under the old name
    def restart(self, i):
        self.voters[i] = Acceptor(self.voters[i].name)


def group(voter=Acceptor, pick=pick):
    return type("Broken", (Group,), {"Voter": voter, "pick": staticmethod(pick)})


RULES = [
    ("caller keeps its own wish", {"pick": "own"}, group(pick=lambda promises, wish: wish)),
    ("caller takes the first value it hears", {"pick": "first"},
     group(pick=lambda promises, wish: next((p[2] for p in promises if p[2]), wish))),
    ("acceptor ignores its promise", {"check": False}, group(NoPromise)),
    ("one number instead of two", {"numbers": 1}, group(OneNumber)),
    ("promise not flushed", {"restart": "no flush"}, NoFlush),
    ("disk lost, name kept", {"restart": "empty disk"}, EmptyDisk),
]


def words(call):
    kind, n, i, told, value = call
    return {"ask": f"{n} asks S{i + 1} ({f'{value} under {told}' if value else 'nothing'})",
            "lost": f"{n} asks S{i + 1} (answer lost)", "tell": f"{n} tells S{i + 1} {value}",
            "restart": f"S{i + 1} restarts", "empty": f"S{i + 1} gets an empty disk"}[kind]


if __name__ == "__main__":
    for name, change, kind in RULES:
        came_from, state = search(**change)
        story = []
        while came_from[state]:
            state, call = came_from[state]
            story.insert(0, words(call))
        hits = test(kind, 3_000)[1]
        print(f"{name}: {len(story)} calls are enough. Random test: {hits} of 3,000 runs")
        for k in range(0, 0 if "short" in sys.argv[1:] else len(story), 4):
            print("    " + ", ".join(story[k:k + 4]))
        assert len(story) > 5
```

```text
$ python3 break1.py short
caller keeps its own wish: 8 calls are enough. Random test: 27 of 3,000 runs
caller takes the first value it hears: 11 calls are enough. Random test: 0 of 3,000 runs
acceptor ignores its promise: 8 calls are enough. Random test: 373 of 3,000 runs
one number instead of two: 12 calls are enough. Random test: 0 of 3,000 runs
promise not flushed: 9 calls are enough. Random test: 16 of 3,000 runs
disk lost, name kept: 9 calls are enough. Random test: 26 of 3,000 runs
```

Without `short` it also prints the runs themselves, call by call. They're explained in [Two Ballot Fields](#sp-18).

**Step 5** turns one decision into a log. The acceptor keeps one promise for all slots and a dictionary of accepted commands. `take_over` is the first call for the whole notebook.

```python
# Step 5: from one decision to a log. One promise covers all slots, and a new leader closes the gaps. Run: python3 step5.py
class LogAcceptor:
    def __init__(self, name):
        self.name, self.promised, self.log = name, 0, {}         # log: slot -> (number, command)

    def prepare(self, n, first):                                 # one first call for this slot and all later ones
        if n <= self.promised:
            return None
        self.promised = n
        return {slot: entry for slot, entry in self.log.items() if slot >= first}

    def accept(self, n, slot, command):
        if n < self.promised:
            return False
        self.promised = n
        self.log[slot] = (n, command)
        return True


class Leader:
    def __init__(self, name, n):
        self.name, self.n = name, n

    def take_over(self, first, reachable):
        answers = [r for r in (a.prepare(self.n, first) for a in reachable) if r is not None]
        if len(answers) < 3:
            return print(f"{self.name}: only {len(answers)} promises for number {self.n}")
        last = max((slot for r in answers for slot in r), default=first - 1)
        print(f"{self.name}: number {self.n} promised by {len(answers)} for slot {first} and all later ones")
        for slot in range(first, last + 1):
            seen = [r[slot] for r in answers if slot in r]
            command = max(seen)[1] if seen else "no-op"          # the entry with the highest number, or an empty one
            self.send(slot, command, reachable, "seen, goes on" if seen else "gap")
        self.next = last + 1

    def send(self, slot, command, to, why="new"):
        yes = sum(a.accept(self.n, slot, command) for a in to)
        print(f"  slot {slot}: {command:5}  {why:13}  accepted by {yes} of 5" + ("  chosen" if yes >= 3 else ""))


if __name__ == "__main__":
    s1, s2, s3, s4, s5 = group = [LogAcceptor(f"S{i}") for i in range(1, 6)]
    old = Leader("P1", 1)
    old.take_over(81, group)
    print("P1 sends four commands at once. Most packets are lost, and then it's gone")
    old.send(81, "T1", [s1, s2, s3])
    old.send(82, "T2", [s1])
    old.send(83, "T3", [s4])
    old.send(84, "T4", [])
    new = Leader("P2", 2)
    new.take_over(81, [s2, s3, s4])                              # S1 and S5 don't answer
    new.send(new.next, "T5", group)
    new.send(new.next + 1, "T2", group)                          # its client got no answer and asks again
    print(f"P1 is back: {s2.accept(1, 86, 'T6')}, S2 has promised number {s2.promised}")
    print("slot   " + "  ".join(f"{a.name:9}" for a in group))
    for slot in range(81, 86):
        print(f"{slot:4}   " + "  ".join("{:9}".format("{1} ({0})".format(*a.log[slot]) if slot in a.log else "-") for a in group))
    assert [s3.log[s][1] for s in range(81, 86)] == ["T1", "no-op", "T3", "T5", "T2"]
```

```text
$ python3 step5.py
P1: number 1 promised by 5 for slot 81 and all later ones
P1 sends four commands at once. Most packets are lost, and then it's gone
  slot 81: T1     new            accepted by 3 of 5  chosen
  slot 82: T2     new            accepted by 1 of 5
  slot 83: T3     new            accepted by 1 of 5
  slot 84: T4     new            accepted by 0 of 5
P2: number 2 promised by 3 for slot 81 and all later ones
  slot 81: T1     seen, goes on  accepted by 3 of 5  chosen
  slot 82: no-op  gap            accepted by 3 of 5  chosen
  slot 83: T3     seen, goes on  accepted by 3 of 5  chosen
  slot 84: T5     new            accepted by 5 of 5  chosen
  slot 85: T2     new            accepted by 5 of 5  chosen
P1 is back: False, S2 has promised number 2
slot   S1         S2         S3         S4         S5
  81   T1 (1)     T1 (2)     T1 (2)     T1 (2)     -
  82   T2 (1)     no-op (2)  no-op (2)  no-op (2)  -
  83   -          T3 (2)     T3 (2)     T3 (2)     -
  84   T5 (2)     T5 (2)     T5 (2)     T5 (2)     T5 (2)
  85   T2 (2)     T2 (2)     T2 (2)     T2 (2)     T2 (2)
```

- **The number in brackets** is the one under which the command was accepted.
- **S1 still has T2 in slot 82**, under number 1. That's not what was decided there. The message "number 2, chosen up to 83", which this toy leaves out, tells S1 so: its entry is from number 1, so it has to fetch the right one. Without the number in that message S1 would take T2 for chosen and pay Ana's rent.
- **T5 took slot 84**, which P1 had meant for T4. T4 reached nobody, so nothing of it is left.
- **P1 is back** and is refused by S2. It doesn't need to be told that it lost its office: the number says so.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own |  | Five questions from counting to a trap in real code -->
**1.** One, two or three of five acceptors have a value. How many of the groups of three show it to the next proposer? Count by hand first.

<details><summary>Answer</summary>

```python
# Exercise 1: k of five acceptors have T1 under number 1. How many groups of three show it to the next caller?
from itertools import combinations

groups = list(combinations(range(5), 3))
for k in range(6):
    see = sum(any(i < k for i in g) for g in groups)
    print(f"{k} of 5 have it: {see:2} of {len(groups)} groups see it = {100 * see // len(groups)} %" + ("  <- chosen" if k == 3 else ""))
    assert k < 3 or see == len(groups)
```

```text
$ python3 ex1.py
0 of 5 have it:  0 of 10 groups see it = 0 %
1 of 5 have it:  6 of 10 groups see it = 60 %
2 of 5 have it:  9 of 10 groups see it = 90 %
3 of 5 have it: 10 of 10 groups see it = 100 %  <- chosen
4 of 5 have it: 10 of 10 groups see it = 100 %
5 of 5 have it: 10 of 10 groups see it = 100 %
```

From three on every group sees it. That's the same as saying: the value is chosen.

</details>

**2.** Two of three acceptors hold T1 on their disks. Can T2 still win?

<details><summary>Answer</summary>

Yes, if the two accepted it under different numbers.

```python
# Exercise 2: two of three acceptors hold T1, but under different numbers. Is T1 chosen?
from step3 import Group

g = Group(3)                                     # 1 and 3 want T1, 2 and 4 want T2
g.ask(1, 0), g.ask(1, 1), g.tell(1, 0)           # number 1: only S1 notes T1
g.ask(2, 1), g.ask(2, 2), g.tell(2, 1)           # number 2: S2 and S3 know nothing. Only S2 notes T2
g.ask(3, 0), g.ask(3, 2), g.tell(3, 2)           # number 3: S1 shows T1. Only S3 notes it
print("on the disks:", ", ".join(f"{v.name} {v.value} under {v.ballot}" for v in g.voters), "| chosen:", g.chosen() or "nothing")
g.ask(4, 0), g.ask(4, 1)                         # number 4 hears T1 under 1 and T2 under 2
g.tell(4, 0), g.tell(4, 1)
print("after number 4:", ", ".join(f"{v.name} {v.value} under {v.ballot}" for v in g.voters), "| chosen:", *g.chosen())
assert g.chosen() == {"T2"}
```

```text
$ python3 ex2.py
on the disks: S1 T1 under 1, S2 T2 under 2, S3 T1 under 3 | chosen: nothing
after number 4: S1 T2 under 4, S2 T2 under 4, S3 T1 under 3 | chosen: T2
```

Number 4 hears T1 under 1 and T2 under 2. The highest is T2. S3, which has T1 under 3, wasn't asked, and needn't have been: one acceptor under number 3 isn't a majority. So whoever counts disks has to count them per number.

</details>

**3.** A caller only wants to read. It asks a majority with a number, hears "nothing", and goes home. What can the next reader see? Repair it.

<details><summary>Answer</summary>

```python
# Exercise 3: a caller who only wants to read. Three acceptors, and T1 was accepted by A alone. Run: python3 ex3.py [close]
import sys
from step1 import Acceptor, pick

close = "close" in sys.argv[1:]                  # with it, a reader who finds nothing has "nothing" accepted
a, b, c = Acceptor("A"), Acceptor("B"), Acceptor("C")


def read(n, *voters):
    promises = [p for p in (v.prepare(n) for v in voters) if p[0] == "promise"]
    if len(promises) < 2:
        return "no majority, try a higher number"
    value = pick(promises, "nothing")
    if value != "nothing" or close:              # finish what was begun, before anybody hears of it
        if [v.accept(n, value)[0] for v in voters].count("accepted") < 2:
            return "no majority, try a higher number"
    return value


for v in (a, b):
    v.prepare(1)
a.accept(1, "T1")                                # the caller of number 1 dies here
first, second = read(2, b, c), read(3, a, b)
print(f"first read, from B and C: {first}. Second read, from A and B: {second}")
print("a third one with the old number 2:", read(2, b, c))
assert (second == "nothing") == close
```

```text
$ python3 ex3.py
first read, from B and C: nothing. Second read, from A and B: T1
a third one with the old number 2: no majority, try a higher number
```

```text
$ python3 ex3.py close
first read, from B and C: nothing. Second read, from A and B: nothing
a third one with the old number 2: no majority, try a higher number
```

This was Cassandra's error until 3.0.24 and 3.11.10. A reader who finds nothing has to have "nothing" accepted by a majority, and then the old T1 loses to a higher number. A read is a decision too, so it also has to count its answers. The last line shows a reader who comes too late with its number: it gets no result instead of a wrong one.

</details>

**4.** Must both groups be majorities? Try 4 and 2, 5 and 1, 3 and 2, and 2 and 4 of five.

<details><summary>Answer</summary>

```python
# Exercise 4: groups that aren't majorities. With 5 acceptors, which pairs of sizes are safe, and who may be down?
from itertools import combinations

print("first calls  second calls  always meet  down: values go on  down: a new caller can start")
for ask, tell in [(3, 3), (4, 2), (5, 1), (3, 2), (2, 4)]:
    meet = all(set(a) & set(t) for a in combinations(range(5), ask) for t in combinations(range(5), tell))
    print(f"{ask:11}  {tell:12}  {'yes' if meet else 'NO':11}  {5 - tell:19}  {5 - ask:29}")
    assert meet == (ask + tell > 5)
```

```text
$ python3 ex4.py
first calls  second calls  always meet  down: values go on  down: a new caller can start
          3             3  yes                            2                              2
          4             2  yes                            3                              1
          5             1  yes                            4                              0
          3             2  NO                             3                              2
          2             4  yes                            1                              3
```

The two sizes must add up to more than five. 2 and 4 is safe as well, and makes every command slow so that a rare takeover is quick.

</details>

**5.** Answers get lost, so somebody lets acceptors answer a repeated prepare: `<=` becomes `<` in `prepare`. Is that allowed? What if the caller restarts and has forgotten its last number?

<details><summary>Answer</summary>

The change is harmless as long as each number belongs to one attempt. Together with a forgetful caller it isn't.

```python
# Exercise 5: a caller restarts and has forgotten which numbers it used. The acceptors answer repeated questions.
from step1 import Acceptor, pick


class Patient(Acceptor):
    def prepare(self, n):                        # < instead of <=: "you've asked me that already, here's my answer again"
        if n < self.promised:
            return ("no", self.promised)
        self.promised = n
        return ("promise", self.ballot, self.value)


s1, s2, s3, s4, s5 = group = [Patient(f"S{i}") for i in range(1, 6)]
for s in (s1, s2, s3):
    s.prepare(1)
s1.accept(1, "T1")                               # the packets to S2 and S3 are late
value = pick([s.prepare(1) for s in (s2, s3, s4)], "T7")    # after the restart: number 1 again, another wish
print("number 1, second life:", value, [s.accept(1, value)[0] for s in (s2, s3, s4)], "-> chosen")
print("late packets of the first life:", [s.accept(1, "T1")[0] for s in (s2, s3)])
print("on the disks:", ", ".join(f"{s.name} {s.value} under {s.ballot}" for s in group if s.value))
assert [s.value for s in group].count("T1") == 3
```

```text
$ python3 ex5.py
number 1, second life: T7 ['accepted', 'accepted', 'accepted'] -> chosen
late packets of the first life: ['accepted', 'accepted']
on the disks: S1 T1 under 1, S2 T1 under 1, S3 T1 under 1, S4 T7 under 1
```

T7 was chosen by S2, S3 and S4 under number 1, and then T1 by S1, S2 and S3, also under number 1. The acceptors did nothing wrong: 1 is at least 1. So a proposer writes its number to disk before it uses it, or puts a counter of its restarts into the number.

</details>

The page's other programs are `duel.py` (how long duels last), `costs.py` (messages, flushes, open slots) and `wire.py` (ballots and records in bytes).

# Reference
Mistakes, formulas, words and sources, to look things up.

<a id="rf-40"></a>
## `RF-40` What People Get Wrong
<!-- Reference | To look things up | Nine sentences one hears often, and what's true -->
| One hears | True is |
|---|---|
| "The proposer with the highest number gets its value." | It gets the right to finish. If a value was accepted before, it has to take that one |
| "A value is chosen when the proposer has counted three yes." | It's chosen when the third disk has it. The proposer learns that later, or never |
| "Two of three servers have it, so it's decided." | Only if they accepted it under the same number |
| "Paxos needs a leader." | Only to be quick. Without one, or with two, it's still safe |
| "Paxos needs reliable clocks." | Not for its decisions. Leases for reads do |
| "An acceptor needs to store one number and a value." | Two numbers and a value. EPaxos' code showed what happens otherwise |
| "Paxos always finishes if a majority is alive." | Two proposers can hinder each other. A random pause or a leader makes that unlikely |
| "It's two-phase commit with a majority." | There everybody may say no, and all must say yes. Here nobody judges the value |
| "Tests ran for weeks, so the implementation is right." | Rare orders hide for years. Go through all orders of a small model as well |

<a id="rf-41"></a>
## `RF-41` Formulas & Constants
<!-- Reference |  | Sizes, round trips and flushes at a glance -->
| Quantity | Formula | Here |
|---|---|---|
| majority of N | floor(N / 2) + 1 | 3 of 5 |
| failures survived | N − majority | 2 |
| safe group sizes | asked + accepting > N | 3 + 3, 4 + 2, 5 + 1 |
| fast groups | 2 × fast + asked > 2 × N | 4 for N = 5 with 3 asked |
| one decision, no leader | 2 × (round trip + flush) | 2 × (0.6 + 0.9) = 3.0 ms |
| one decision, stable leader | round trip + flush | 1.5 ms, if every flush takes 0.9 ms |
| messages with a leader | 2 × (N − 1) | 8 |
| open slots needed | rate × time of a decision | 10,000 × 0.0015 = 15 |
| most commands a second with alpha | alpha / time of a decision | 4 / 0.0015 = 2,667 |
| longest gap after a crash | alpha − 1 slots | 3 for alpha = 4 |

<a id="rf-42"></a>
## `RF-42` Glossary
<!-- Reference |  | The papers' words, plain words and Raft's words -->
| Word | Plain | In Raft |
|---|---|---|
| acceptor | server that promises and stores | voter |
| ballot, proposal number, round | number of an attempt | term |
| instance, slot, decree | one decision in the list | index |
| learner | whoever wants to know what was chosen | follower that applies entries |
| no-op | command that does nothing | no-op |
| phase 1, prepare and promise | ask, and be told what's there | election |
| phase 2, accept and accepted | tell, and have it stored | replication |
| proposer, coordinator, distinguished proposer | whoever asks and tells | candidate, leader |
| quorum | a group that's large enough | majority |
| Synod | single-decree Paxos, the method for one decision | |
| master lease | the others' promise to follow nobody else for a while | leader lease |

<a id="rf-43"></a>
## `RF-43` Timeline
<!-- Reference |  | How a joke about a Greek parliament became the standard method -->
![A harbor on the island of Paxos: a red sailing ship, small boats, white houses and wooded hills](./figures/gaios.jpg)
*Figure 23: The harbor of Gaios on the Greek island of Paxos, which gave the method its name. The parliament of the story never existed. Photo: Philippe Teuwen, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Paxos-Gaios-Agios_Nikolaos.jpg). Scaled down.*

| Year | What |
|---|---|
| 1988 | Oki and Liskov publish Viewstamped Replication. Google's Chubby paper later calls it the same protocol [[13]](#r13) |
| 1990 | Leslie Lamport submits "The Part-Time Parliament". It tells the method as the lost customs of an island whose lawmakers keep wandering off, each with a ledger in indelible ink. The reviewers find it mildly interesting and want the story out. Lamport lets it lie [[25]](#r25) |
| 1998 | It's printed, still with the island. Colleagues had meanwhile built systems with it [[25]](#r25)[[2]](#r2) |
| 2001 | "Paxos Made Simple" explains it again, in plain English [[1]](#r1) |
| 2006, 2007 | Google describes Chubby, and what the paper hadn't said [[13]](#r13)[[3]](#r3) |
| 2012 | Spanner: a Paxos group for each piece of a table [[12]](#r12) |
| 2013 | EPaxos. Cassandra 2.0 brings `IF` [[7]](#r7)[[23]](#r23) |
| 2016 | Flexible Paxos: only the two phases have to meet [[5]](#r5) |
| 2019 | The missing ballot field in EPaxos [[8]](#r8) |
| 2022 | Amazon describes DynamoDB with Multi-Paxos and log replicas [[11]](#r11) |

Sources: [[1]](#r1)[[2]](#r2)[[25]](#r25)

<a id="rf-44"></a>
## `RF-44` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Lamport, "Paxos Made Simple", 2001 [link](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf) | `read` |
| <a id="r2"></a>2 | Lamport, "The Part-Time Parliament", *ACM TOCS* 16(2), 1998 [link](https://lamport.azurewebsites.net/pubs/lamport-paxos.pdf) | `read` |
| <a id="r3"></a>3 | Chandra, Griesemer, Redstone, "Paxos Made Live: An Engineering Perspective", *PODC* 2007 [link](https://static.googleusercontent.com/media/research.google.com/en//archive/paxos_made_live.pdf) | `read` |
| <a id="r4"></a>4 | Howard, Mortier, "Paxos vs Raft: Have we reached consensus on distributed consensus?", 2020 [link](https://arxiv.org/pdf/2004.05074) | `read` |
| <a id="r5"></a>5 | Howard, Malkhi, Spiegelman, "Flexible Paxos: Quorum intersection revisited", 2016 [link](https://arxiv.org/pdf/1608.06696) | `read` |
| <a id="r6"></a>6 | Lamport, "Fast Paxos", Microsoft Research MSR-TR-2005-112 [link](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/tr-2005-112.pdf) | `read` |
| <a id="r7"></a>7 | Moraru, Andersen, Kaminsky, "There Is More Consensus in Egalitarian Parliaments", *SOSP* 2013 [link](https://www.cs.cmu.edu/~dga/papers/epaxos-sosp2013.pdf) | `read` |
| <a id="r8"></a>8 | Sutra, "On the correctness of Egalitarian Paxos", 2019 [link](https://arxiv.org/pdf/1906.10917) | `read` |
| <a id="r9"></a>9 | Rystsov, "CASPaxos: Replicated State Machines without logs", 2018 [link](https://arxiv.org/pdf/1802.07000) | `read` |
| <a id="r10"></a>10 | Gafni, Lamport, "Disk Paxos" [link](https://lamport.azurewebsites.net/pubs/disk-paxos.pdf) | `read` |
| <a id="r11"></a>11 | Elhemali and others, "Amazon DynamoDB: A Scalable, Predictably Performant, and Fully Managed NoSQL Database Service", *USENIX ATC* 2022 [link](https://www.usenix.org/system/files/atc22-elhemali.pdf) | `read` |
| <a id="r12"></a>12 | Corbett and others, "Spanner: Google's Globally-Distributed Database", *OSDI* 2012 [link](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-16.pdf) | `read` |
| <a id="r13"></a>13 | Burrows, "The Chubby lock service for loosely-coupled distributed systems", *OSDI* 2006 [link](https://www.usenix.org/legacy/event/osdi06/tech/full_papers/burrows/burrows.pdf) | `read` |
| <a id="r14"></a>14 | Batey, "LWTs in practice", slides, Cassandra Summit 2016 [link](https://www.slideshare.net/slideshow/cassandra-summit-lwts/66102086) | `read` |
| <a id="r15"></a>15 | Cassandra 3.11.10, `PaxosState.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-3.11.10/src/java/org/apache/cassandra/service/paxos/PaxosState.java) | `read` |
| <a id="r16"></a>16 | Cassandra 3.11.10, `SystemKeyspace.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-3.11.10/src/java/org/apache/cassandra/db/SystemKeyspace.java) | `read` |
| <a id="r17"></a>17 | Cassandra ticket 12126, "CAS Reads Inconsistencies" [link](https://issues.apache.org/jira/browse/CASSANDRA-12126) | `read` |
| <a id="r18"></a>18 | Cassandra 4.1.0, `NEWS.txt` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-4.1.0/NEWS.txt) | `read` |
| <a id="r19"></a>19 | Cassandra 5.0.9, `cassandra_latest.yaml`, section on `paxos_variant` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.9/conf/cassandra_latest.yaml) | `read` |
| <a id="r20"></a>20 | Cassandra 3.11.10, `StorageProxy.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-3.11.10/src/java/org/apache/cassandra/service/StorageProxy.java) | `read` |
| <a id="r21"></a>21 | Cassandra 5.0.9, `ContentionStrategy.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.9/src/java/org/apache/cassandra/service/paxos/ContentionStrategy.java) | `read` |
| <a id="r22"></a>22 | Lamport, Malkhi, Zhou, "Reconfiguring a State Machine" [link](https://lamport.azurewebsites.net/pubs/reconfiguration-tutorial.pdf) | `read` |
| <a id="r23"></a>23 | Kingsbury, "Jepsen: Cassandra", 2013 [link](https://aphyr.com/posts/294-jepsen-cassandra) | `read` |
| <a id="r24"></a>24 | Lamport, `Paxos.tla`, in the TLA+ examples [link](https://raw.githubusercontent.com/tlaplus/Examples/edebd2a47f09eb49e8c5a2fe6ea02259bed252f2/specifications/Paxos/Paxos.tla) | `read` |
| <a id="r25"></a>25 | Lamport, "The Writings of Leslie Lamport", entries on both papers [link](https://lamport.azurewebsites.net/pubs/pubs.html) | `read` |
| <a id="r26"></a>26 | Cassandra ticket 6012, "CAS does not always correctly replay inProgress rounds" [link](https://issues.apache.org/jira/browse/CASSANDRA-6012) | `read` |
| <a id="r27"></a>27 | Cassandra 3.11.10, `cassandra.yaml` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-3.11.10/conf/cassandra.yaml) | `read` |
