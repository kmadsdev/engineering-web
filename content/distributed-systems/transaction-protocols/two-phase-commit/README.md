<!-- AD-08.70 | deep | L -->
# Two-Phase Commit (2PC)
`AD-08.70` [Distributed Systems](../../README.md) › Distributed Transactions › Transaction Protocols · about 95 minutes

Two databases have to change together, or not at all. Two-phase commit first asks each of them for a promise, and only then says "do it". You meet it wherever one payment, one order or one move touches two machines. After this page you can follow such a commit message by message, say who's stuck when one machine dies and why nobody can simply let them go, find a forgotten promise in PostgreSQL, and build a version that survives a crash at every step.

**Needs**: [Atomicity (All or nothing)](../../../data-storage/acid/atomicity/README.md), [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md), [Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md). **Leads to**: [Sagas](../sagas/README.md), [Transactional Outbox](../transactional-outbox/README.md), [Cross-Shard Commits (Percolator, Spanner)](../cross-shard-commits/README.md), [Try-Confirm-Cancel (TCC)](../try-confirm-cancel/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">House Against Money</a></td><td>Why neither of the two wants to go first</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Notary's Line</a></td><td>How a third person makes two things happen in one moment</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Locked Office</a></td><td>What happens if the notary falls down the stairs in between</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">One Register, Three Towns</a></td><td>How to get rid of the day in front of the locked door</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Key Safe to the Account</a></td><td>The same two rounds when you send somebody money</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- The Protocol -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Protocol</h3>
    <h8>The promise</h8></td>
    <td nowrap><code>CP-06</code></td><td><a href="#cp-06">Prepared State</a></td><td>What a database writes down before it says yes, and which rights it gives up</td></tr>
    <tr><td nowrap><code>CP-07</code></td><td><a href="#cp-07">Commit Point</a></td><td>The one moment at which T1 has happened, although no balance has changed</td></tr>
    <tr><td nowrap><code>CP-08</code></td><td><a href="#cp-08">Timeouts & Crashes</a></td><td>Who may decide what when an answer doesn't come</td></tr>
    <tr><td nowrap><code>CP-09</code></td><td><a href="#cp-09">Round Trips & Forced Writes</a></td><td>What it costs in messages, flushes and waiting</td></tr>
    <!-- Using It -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>In a real database</h8></td>
    <td nowrap><code>US-10</code></td><td><a href="#us-10">PREPARE TRANSACTION</a></td><td>The three commands in PostgreSQL, and why they're switched off</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">2PC, Saga, Outbox or One Shard</a></td><td>When two rounds are the right choice, and what else there is</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 47 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>The normal way</h8></td>
    <td nowrap><code>MO-12</code></td><td><a href="#mo-12">T1 in Slow Motion</a></td><td>Every message, flush and lock of one transfer with its time</td></tr>
    <tr><td nowrap><code>MO-13</code></td><td><a href="#mo-13">Coordinator Crash in Slow Motion</a></td><td>T1 with a power cut at 2.0 ms, and 30 seconds of silence</td></tr>
    <!-- State on Disk -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>State on Disk</h3>
    <h8>Byte by byte</h8></td>
    <td nowrap><code>ST-14</code></td><td><a href="#st-14">Prepared Transaction on Disk</a></td><td>What PostgreSQL really writes when it promises, and what's missing in it</td></tr>
    <tr><td nowrap><code>ST-15</code></td><td><a href="#st-15">Lock Without an Owner</a></td><td>Who's holding the row when the session that locked it is long gone</td></tr>
    <!-- Blocking -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Blocking</h3>
    <h8>Why nobody can let go</h8></td>
    <td nowrap><code>BL-16</code></td><td><a href="#bl-16">Blocking Problem</a></td><td>A proof in two worlds that waiting is the only safe answer</td></tr>
    <tr><td nowrap><code>BL-17</code></td><td><a href="#bl-17">Cooperative Termination</a></td><td>When the participants can end it among themselves, and when that's useless</td></tr>
    <tr><td nowrap><code>BL-18</code></td><td><a href="#bl-18">Connection Pool Exhaustion</a></td><td>How one locked row takes down a whole shard within seconds</td></tr>
    <tr><td nowrap><code>BL-19</code></td><td><a href="#bl-19">Heuristic Decisions</a></td><td>When somebody opens the key safe with a crowbar</td></tr>
    <tr><td nowrap><code>BL-20</code></td><td><a href="#bl-20">Three-Phase Commit</a></td><td>One more round so that nobody gets stuck, and the network that ruins it</td></tr>
    <!-- Speed -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Speed</h3>
    <h8>What it costs</h8></td>
    <td nowrap><code>SP-21</code></td><td><a href="#sp-21">Many Participants</a></td><td>What Google measured with 1 to 200 participants</td></tr>
    <tr><td nowrap><code>SP-22</code></td><td><a href="#sp-22">Presumed Abort & Read-Only Votes</a></td><td>Which flushes can be left out, and why that's still safe</td></tr>
    <tr><td nowrap><code>SP-23</code></td><td><a href="#sp-23">Hot Row Under 2PC</a></td><td>How many transfers a second one single account can take</td></tr>
    <tr><td nowrap><code>SP-24</code></td><td><a href="#sp-24">Distributed Deadlocks</a></td><td>Two transfers that wait for each other, and no shard that sees it</td></tr>
    <!-- Today -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Today</h3>
    <h8>How modern systems live with it</h8></td>
    <td nowrap><code>TD-25</code></td><td><a href="#td-25">Replicated Coordinator</a></td><td>A register in three copies, and a successor that needn't wait</td></tr>
    <tr><td nowrap><code>TD-26</code></td><td><a href="#td-26">Atomicity vs Isolation</a></td><td>What a reader sees who looks at both shards in the wrong millisecond</td></tr>
    <tr><td nowrap><code>TD-27</code></td><td><a href="#td-27">XA</a></td><td>The standard that lets databases of different makers commit together</td></tr>
    <tr><td nowrap><code>TD-28</code></td><td><a href="#td-28">2PC in Current Databases</a></td><td>Where the two phases are hidden in Spanner, CockroachDB, MongoDB, DynamoDB and Kafka</td></tr>
    <tr><td nowrap><code>TD-29</code></td><td><a href="#td-29">Orphaned Prepared Transactions</a></td><td>A test in March, a growing table, and a warning in June</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-30</code></td><td><a href="#rc-30">Warning After a Vacation, 2012</a></td><td>72 forgotten promises, found by a stranger on a mailing list</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">XA Rollback on Disconnect in MySQL</a></td><td>A participant that forgot its promise as soon as the caller hung up</td></tr>
    <tr><td nowrap><code>RC-32</code></td><td><a href="#rc-32">Hanging Transactions in Kafka</a></td><td>A message that came after the decision, and readers that stood still</td></tr>
    <tr><td nowrap><code>RC-33</code></td><td><a href="#rc-33">Parallel Commits in CockroachDB, 2019</a></td><td>How a database got rid of one of its two waits</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 19 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Step 1 and 2</h8></td>
    <td nowrap><code>BY-34</code></td><td><a href="#by-34">Two Commits, Then a Promise</a></td><td>From money that disappears to a line that decides</td></tr>
    <tr><td nowrap><code>BY-35</code></td><td><a href="#by-35">A Death at Every Step</a></td><td>Kill each of the three between any two lines, and look at the balances</td></tr>
    <tr><td nowrap><code>BY-36</code></td><td><a href="#by-36">Real Processes, Real Kill</a></td><td>Three programs with their own files, and SIGKILL in the middle</td></tr>
    <tr><td nowrap><code>BY-37</code></td><td><a href="#by-37">Register in Three Copies</a></td><td>A successor that doesn't have to wait for C</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">Break It</a></td><td>An early yes, an impatient shard and a lost register</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Exercises</a></td><td>Four small changes, from easy to hard</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-40</code></td><td><a href="#rf-40">What People Get Wrong</a></td><td>Sentences that sound right, and what's true</td></tr>
    <tr><td nowrap><code>RF-41</code></td><td><a href="#rf-41">Formulas</a></td><td>The sums of this page in one place</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Glossary</a></td><td>Every term with its picture from the scene</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A house is sold. No computer needed.

<a id="id-01"></a>
## `ID-01` House Against Money
<!-- The Idea | A scene | Why neither of the two wants to go first -->
Paloma sells her house to Quentin for 200,000 euros. She has the key, he has the money, and on Tuesday the two are to change places. They've never met before, and that's the whole problem.

![Two pictures. In the first Paloma hands over the key, and Quentin says that the money is on its way. In the second Quentin pays, and Paloma says that she'll look for the key](./figures/first.svg)
*Figure 1: Whoever goes first has nothing left in their hands, and can only hope.*

If Paloma gives him the key first, she may never see the money. If he pays first, he may never see the key. It needn't even be bad will. The bank can say no at the last moment, or the key can turn out to belong to her brother too.

What they want is that both things happen or neither does. No order of the two gives them that, because between the first and the second there's always a moment in which only one has happened.

<a id="id-02"></a>
## `ID-02` The Notary's Line
<!-- The Idea |  | How a third person makes two things happen in one moment -->
So they go to Umberto, the notary. People have done that for centuries.

![A painting: a notary in a yellow robe holds out a paper with a seal. In front of him a man in a gray coat opens his purse. Behind them hang bags and papers, and on the shelves stand rows of books](./figures/notary.jpg)
*Figure 2: A notary in his office, painted in 1672. One man has the paper, the other one the money, and the shelves are full of what was decided before. Photo: Job Adriaenszoon Berckheyde, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Berckheyde,_Jan_-_A_Notary_in_His_Office_-_1672.jpg).*

Umberto explains how it will go on Tuesday. Everything runs by text message, and he does it in two rounds.

**Round one: "Can you, and do you promise?"** He sends this to both at the same moment. Each of them may still say no, and then nothing happens at all. Whoever says yes has to make sure of it first. Paloma puts the key into a small safe beside her front door. It snaps shut without a code, and only Umberto knows the code that opens it. Quentin has his bank freeze the money. Then both sign their promise, and only then do they answer yes.

![A small brown key safe with four number wheels, screwed to a wall](./figures/key-safe.jpg)
*Figure 3: A key safe. Whoever closes it can't get the key back without the code. Photo: Georg Pik, [CC0](https://creativecommons.org/publicdomain/zero/1.0/deed.en), [source](https://commons.wikimedia.org/wiki/File:Key_safe,_Russia.jpg). Scaled down.*

**The line.** When both have said yes, Umberto opens his register and writes one line: "File 1: sold". In that second the house changes hands. Nobody outside knows it yet, but from now on it's true, whatever else happens.

**Round two: "Sold."** He sends both the news, Quentin gets the code, and the bank gets its word. Both tell him when they're done, and he closes the file.

![Five pictures with times. At 10:00 Umberto asks both. At 10:12 Paloma has locked the key away and signed. At 10:15 Umberto has both answers. At 10:24 the line stands in the register. At 10:36 Quentin takes the key out of the safe](./figures/plan.svg)
*Figure 4: The plan for Tuesday. The sale isn't the handing over of the key at 10:36. It's the line at 10:24.*

And if one says no? Say the bank refuses. Then Umberto writes nothing, tells Paloma that it's off, and she gets her key back. It's the same if an answer simply doesn't come. He waits for an hour, and then it's off.

The price of all this is easy to miss. After her yes, Paloma **can't change her mind any more**. She can't sell to anybody else, however much they offer. Quentin can't buy anything else with that money. Both have given away the right to say no, and that's exactly what makes the second round safe: when Umberto writes his line, he knows that nobody can still back out.

<a id="id-03"></a>
## `ID-03` The Locked Office
<!-- The Idea |  | What happens if the notary falls down the stairs in between -->
On Tuesday, everything goes to plan until a quarter past ten. Both promises are signed, and both answers have arrived. At twenty past ten an ambulance stands in front of the notary's office. Umberto has fallen down the stairs.

![Four pictures. At 10:15 both have said yes. At 10:20 the office is locked and an ambulance is outside. At noon Quentin stands there with a truck full of furniture, and Paloma has a key that she can't reach. In the evening Dimitri offers 20,000 more, and Paloma can't take it](./figures/tuesday.svg)
*Figure 5: Nobody did anything wrong, and nothing moves. Neither of them knows whether the line was written.*

At noon Paloma and Quentin stand in front of a locked door. Behind him is a truck full of furniture. They compare their phones. She said yes, he said yes. So isn't it sold?

They can't know. Umberto may have written the line at 10:19. Then the house is Quentin's, and if Paloma now took the key out by force and sold to somebody else, there would be two owners. Or he hadn't written it yet. Then nothing is sold. Nothing on their two phones tells these stories apart.

In the evening a man named Dimitri rings at Paloma's door. He'd pay 20,000 more, today. She has to send him away: "Ask me again when I know whether I still have a house."

Another promise between the two wouldn't help, and neither would a better notary. What's missing is a look into the book. On Wednesday morning Zofia takes over the office. She opens the register, and there's no line for file 1. Nothing was sold. She tells both, the key safe opens, the money is free, and the two can start again. By then Dimitri has bought another house.

Had the line been there, she'd have told both "sold", and it would have been just as right. **The register decides, not the person who writes in it.** That's why a successor can finish the work, and why a burnt register would be so much worse than a broken leg.

<a id="id-04"></a>
## `ID-04` One Register, Three Towns
<!-- The Idea |  | How to get rid of the day in front of the locked door -->
Paloma and Quentin lost a day because one locked room held the only answer. So Zofia changes one thing. From now on, two colleagues in the neighboring towns keep the same register. A house is sold when the line stands in **two of the three** books.

![Four pictures. The notary writes the line and sends it to two colleagues. When one of them has it too, it's sold. The notary falls silent. A colleague asks around, finds the line in one of two books, and tells both sides: sold](./figures/three.svg)
*Figure 6: The same fall down the same stairs. This time it costs a few minutes.*

If one office is locked, the other two are open. A colleague asks the second one: "Do you have a line for file 1?" If the line had been in two books, at least one of these two has it. Then the colleague first copies it into the second book, so that it's sure to stand in two, and tells everybody: sold. If neither has it, it can't have been in two books, so nothing was sold. The colleague then writes "off" into both. That matters. Umberto might only have been stuck in the elevator, and he must not come back and write "sold" beneath a decision that has already been made.

The two rounds stay exactly as they were. Paloma still locks her key away, and nobody can sell a promised house. What's gone is the single room that everybody has to wait for.

<a id="id-05"></a>
## `ID-05` From the Key Safe to the Account
<!-- The Idea |  | The same two rounds when you send somebody money -->
You're Ana, and you send your friend Bruno 100 euros with your phone. A big bank has too many accounts for one computer, so it spreads them over several. Your account lies on one, Bruno's on another. Take 100 away here, add 100 there: two changes on two machines that must happen together or not at all.

![Ana's phone sends "100 to Bruno" to a computer called coordinator. It asks two others. On one lies Ana's account with 500, on the other Bruno's with 50. Beside each stands who it is in the scene: Umberto, Paloma, Quentin](./figures/accounts.svg)
*Figure 7: The coordinator is Umberto, and the two computers with the accounts are Paloma and Quentin.*

If the first computer does its part and the second one then fails, 100 euros are gone. So a third program takes Umberto's place. It asks both, "can you, and do you promise?", and both note their yes on their disk and lock the account. Then it writes its line, and tells both to go ahead. In the good case that takes a few thousandths of a second. And if the third program crashes in between, Ana's account is locked, like Paloma's key, until somebody has looked into its register.

| Word | In the scene | In plain words |
|---|---|---|
| **Transaction** | the sale | several changes that belong together: all of them happen, or none |
| **Coordinator** | Umberto | the program that asks, decides and passes the decision on |
| **Participant** | Paloma, Quentin | a database that holds one part of the change |
| **Promise** (prepared) | key in the safe, promise signed | "I can do it, and I won't say no any more", written to disk |
| **Lock** | the closed key safe | nobody else may change this account until the matter is decided |
| **Commit** | "File 1: sold" | the moment from which the change is valid. Its opposite is called abort |
| **Log** | the register | a file in which a program notes what it must still know after a crash |
| **Recovery** | Zofia opens the register | what a program does after a crash: read its log and finish what was begun |

**Where the picture stops being true.** Two people can meet and agree to forget the whole thing. A database that has promised can't: it may only do what the coordinator's register says. People see the ambulance. A program sees no answer, and that looks the same whether the other one is dead, slow or cut off. A bank freezes exactly the 200,000 euros. A database usually locks the whole account, so that Ana can't even pay for a coffee. And the office stays shut for a day. A crashed program is often back within half a minute, but for a computer that's a very long time: thousands of transfers could have run.

**Where you've met it.** When you book a trip and the site takes your money and your seat in one go, somebody had to make sure of both or neither. In many weddings the couple is asked first, one after the other, "do you take ...?", and only then does the person in front say that they are married. Jim Gray, who wrote down the two rounds for computers in the 1970s, used exactly this comparison. [[1]](#r1)

**In one breath**: first everybody promises, and after a promise nobody can back out. Then one person writes one line, and that line is the moment in which it happens for all. If this person disappears between the promises and the news, everybody stands there with bound hands until somebody can read the line.

What exactly does a database write down when it promises? And how long are its hands bound?

# Level 2: How it works
The bank grows. It has 16 databases now, thousands of transfers a second, and a transfer between two of them is nothing special any more. This level needs a few words more.

| Word | Meaning |
|---|---|
| **Server** | a computer that waits for requests and answers them. Here also the program on it |
| **Shard** | one of several databases that share the data. Each account lies on exactly one shard ([Choosing a Shard Key](../../shard-operations/choosing-a-shard-key/README.md)) |
| **Row** | one entry in a table, here one account |
| **Flush** | to wait until something is really on the disk and not only in memory. It's the slow part of writing. Programs call it `fsync` |
| **Round trip** | the time for a message there and an answer back |
| **Vote** | the answer to the first question: yes or no |
| **Prepared**, in doubt | a participant that has voted yes and doesn't know the decision yet |
| **C** | the coordinator |
| **ms** | a millisecond, a thousandth of a second |

T1 is the transfer that runs through this whole page: Ana sends Bruno 100.00. Ana's row is on shard 3, Bruno's on shard 7.

![A picture of the parts. C has a register on its disk. Shard 3 has the row Ana with 500.00 and a log, shard 7 the row Bruno with 50.00 and a log. Arrows between C and both shards: prepare and vote, commit and done](./figures/parts.svg)
*Figure 8: Three machines, three disks, eight messages. What each disk holds decides what's still true after a crash.*

The way of T1, if nothing goes wrong:

1. C sends both shards their part of the work and the question: "prepare T1".
2. Shard 3 looks whether Ana has 100.00, locks her row, and writes "T1 prepared, Ana −100.00" into its log. It flushes. Shard 7 does the same for Bruno.
3. Both answer yes.
4. C writes "T1: commit" into its register and flushes. **Now T1 is committed.** C can tell Ana's phone.
5. C sends both "commit T1".
6. Both write "T1 committed" into their logs, change the balance for everybody to see, and free the row.
7. Both answer "done", and C may forget T1.

## Reference transfer
| Parameter | Value | Origin |
|---|---|---|
| T1 | 100.00 from Ana (account 7, shard 3, 500.00) to Bruno (account 12, shard 7, 50.00) | set |
| Machines | C, shard 3 and shard 7 in three buildings of one city | set |
| Message | 0.3 ms one way, so 0.6 ms for a round trip | set |
| Flush | 0.9 ms is normal (half are faster), 1 in 100 takes more than 12 ms, 1.67 ms on average | set, calc |
| T1 in the good case | committed after 2.4 ms, over after 3.9 ms, Ana's row locked for 3.3 ms, in doubt for 1.5 ms | calc |
| C after a crash | back after 30 s | set |
| Each machine | up 99.9 % of the time | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The minutes of the scene are these times: one minute there is 0.1 ms here, so 10:24 is 2.4 ms.

<a id="cp-06"></a>
## `CP-06` Prepared State
<!-- The Protocol | The promise | What a database writes down before it says yes, and which rights it gives up -->
A yes is worth something only if it survives everything that can happen to the one who said it. Paloma doesn't say "I'd like to". She locks the key away first. A shard that votes yes has therefore done three things.

1. **It has checked everything.** Is the row there? Is there enough money? Does any rule of the table forbid it? After the yes, none of these may turn into a no. (PostgreSQL can put off some checks until the end of a transaction, for example whether another table has a matching row. They run now, before the yes.)
2. **It has locked what it touched.** If somebody else could spend Ana's 500.00 in the meantime, the promise would be empty.
3. **It has written the promise to its disk and flushed**, together with everything that it needs to go either way: to make the change valid, or to take it back.

Only then does it answer. The order matters: if it answered first and lost power before the flush, it would come back without a memory of its promise, while C counts on it. ([Crash-Stop & Crash-Recovery](../../failure-models/crash-stop-crash-recovery/README.md) is about exactly this order.) The program `break1.py` in *Build your own* does it the wrong way round, and makes 100 out of nothing.

From the yes on, the shard has lost a right that every other transaction has. An ordinary transaction may be thrown away at any time, because of a crash, a time limit or a full disk. A prepared one may not be thrown away, and it may not be made valid either. The shard can only wait for the word, or ask for it.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Working: work arrives
    Working --> Aborted: votes no,<br/>or gives up by itself
    Working --> Prepared: promise flushed,<br/>votes yes
    Prepared --> Committed: C says commit
    Prepared --> Aborted: C says abort
```
*Figure 9: A participant. Out of "working" it may leave by itself. Out of "prepared" only C's word leads.*

Sources: [[2]](#r2)[[3]](#r3)

<a id="cp-07"></a>
## `CP-07` Commit Point
<!-- The Protocol |  | The one moment at which T1 has happened, although no balance has changed -->
When is the house sold? Not at the first yes, not at the second, and not when Quentin holds the key. It's sold when the line is in the register. For T1 it's the same: the **commit point** is the moment in which C's line is flushed.

That one line is what turns two changes into one. Two disks can't be written at the same instant. But a single short line on a single disk is there or it isn't. The whole protocol exists to put the decision about two machines into one place.

| Before C's line is on the disk | After it |
|---|---|
| nobody has changed a balance | T1 has happened, even if both shards don't know it yet |
| C may still decide to abort | C has to go on until both shards have confirmed |
| Ana's phone gets no "done" | Ana's phone may get its "done", 1.2 ms before her row shows it |

- **What the line says**: T1's number, the word "commit", and which shards took part, so that a restarted C knows whom to tell.
- **When it may go**: after every shard has said "done". Until then somebody could still ask. C then notes "all done", without waiting for the disk. If a crash swallows this note, C only sends the word once more.
- **What about "abort"?** It needn't be written at all. If somebody asks for a transaction that isn't in the register, the answer is "abort". Zofia did the same with file 1. This rule is called **presumed abort**, and `SP-22` shows what it saves. [[4]](#r4)
- **One yes too many isn't harmful, one line too many is.** So C counts: only with a yes from *every* participant may it write "commit". A no, or silence until the time limit, means abort.

<a id="cp-08"></a>
## `CP-08` Timeouts & Crashes
<!-- The Protocol |  | Who may decide what when an answer doesn't come -->
Paloma could have said no at any time until she answered yes. The same border runs through every crash: what matters is only whether the promise was already on the disk, and whether the line was.

| Who hears nothing | While | What it does |
|---|---|---|
| C | it waits for a vote | after its time limit it decides to abort. Silence counts as no |
| A shard | it hasn't voted yet | it throws the work away. If the question comes after all, it votes no |
| **A shard** | **it has voted yes** | **it waits and asks C, again and again. It may not decide** |
| C | it waits for "done" | it sends the decision again, for hours if need be |

After a crash, each one reads its own log and does the same as if it had only been slow:

| Who comes back | What it finds in its log | What follows |
|---|---|---|
| a shard | nothing about T1 | it had promised nothing. T1 is thrown away |
| a shard | "prepared", and nothing after it | it locks the row again, **before** it takes any new request, and asks C |
| a shard | "prepared" and "committed" | it's done |
| C | no line for T1 | T1 is aborted. Whoever asks, hears abort |
| C | "T1: commit" without "all done" | it sends "commit" again. A second one does no harm |

The program `step3.py` below kills each of the three at every step, thirteen different deaths, and wakes them up again. Each time either both balances have changed or neither has. That's the promise of 2PC, and it holds without exception as long as no log is lost. The second column of its output is the other half of the truth: in eight of the thirteen cases at least one shard is stuck until C has answered.

One rule sits behind all of this: **every message may come twice.** A shard that gets "commit T1" again says "done" again and changes nothing. A shard also remembers which transactions are over. If the question about T1 comes once more after the end, it says no. Without that, a late copy of one message would take Ana's 100.00 a second time. And T1's number is never used for another transfer, or an old answer could decide a new question.

Sources: [[2]](#r2)[[3]](#r3)[[4]](#r4)

<a id="cp-09"></a>
## `CP-09` Round Trips & Forced Writes
<!-- The Protocol |  | What it costs in messages, flushes and waiting -->
Umberto sends the same message to both at once, so a third seller wouldn't make the day longer. It's the same with shards: the number of messages grows with every shard, the number of *steps after each other* doesn't. In every commit there are two round trips (question and vote, decision and "done") and three flushes one after the other (promises, line, final words):

> 4 × 0.3 ms + 3 × 0.9 ms = **3.9 ms**, and T1 is committed after 2 × 0.3 + 2 × 0.9 = **2.4 ms**.

An ordinary transaction on one shard needs one flush, 0.9 ms. With n shards it's 4n messages, because each shard gets a question and the word, and sends a vote and a "done". And it's 2n + 1 flushes: n promises, one line, n final words.

| Shards | Messages | Flushes | C or a shard is down |
|---:|---:|---:|---:|
| 2 | 8 | 5 | 26.3 hours a year |
| 3 | 12 | 7 | 35.0 hours a year |
| 5 | 20 | 11 | 52.4 hours a year |
| 10 | 40 | 21 | 95.9 hours a year |

The last column is the price that people forget. 2PC needs **every** participant, and C as well. If each machine is up 99.9 % of the time and they fail independently, all three for T1 are up 0.999³ = 99.70 % of the time, and in the remaining 26 hours a year T1 can't be committed. With 5 shards it's 0.999⁶ = 99.40 %, or 52 hours. More participants make it less available, never more. (Copies of each participant turn this around, see `TD-25`.)

**calc**, printed by `costs.py`. The count of messages and flushes is that of the standard protocol. [[4]](#r4)

<a id="us-10"></a>
## `US-10` PREPARE TRANSACTION
<!-- Using It | In a real database | The three commands in PostgreSQL, and why they're switched off -->
PostgreSQL can play Paloma, and MySQL, MariaDB, Oracle and SQL Server can too. Umberto is another matter. Between two separate servers, PostgreSQL, MySQL and MariaDB leave his part to your program, or to a product called a transaction manager. Oracle plays it itself when one transaction reaches several Oracle databases. [[28]](#r28) SQL Server hands it to a service beside the database, the Distributed Transaction Coordinator (MS DTC). [[29]](#r29)

Shard 3 gets the work and the question in one go. `'T1'` is the name under which it will be found again:

```sql
BEGIN;
UPDATE account SET balance = balance - 100.00 WHERE id = 7 AND balance >= 100.00;
-- 0 rows? Then ROLLBACK, and vote no. Never prepare an empty promise.
PREPARE TRANSACTION 'T1';
```

**What counts as a yes?** Three things together: no statement failed, the `UPDATE` changed one row, and the database answers the last command with the words `PREPARE TRANSACTION`. Everything else is a no. The trap is in the answer. If a statement of the block has failed before, `PREPARE TRANSACTION` reports no error. It rolls everything back and answers `ROLLBACK`. A program that only watches for errors takes that for a yes, and the other shard commits alone. `recipe.py` shows it (`TD-29`).

From now on T1 belongs to no connection. The one that made it can close, and any other one can finish it:

```sql
COMMIT PREPARED 'T1';      -- or
ROLLBACK PREPARED 'T1';
```

In between, your program writes "T1: commit" to a place that survives its own crash. If that step is missing, the whole thing is only two commits with a pause between them.

- **It's off by default.** The setting `max_prepared_transactions` says how many promises may be open at the same time. It's 0, and the command answers `prepared transactions are disabled`. The manual advises to leave it like that if no transaction manager keeps track. It says that this command isn't meant for applications at all: "Unless you're writing a transaction manager, you probably shouldn't be using PREPARE TRANSACTION." [[3]](#r3)
- **Who may finish it**: the user who prepared it, or a superuser (an administrator who may do everything), and only while connected to the same database. `recipe.py` tries the wrong ones.
- **What can't be prepared**: transactions that hang on their connection. That's any that used a temporary table (it disappears with the connection), `LISTEN` or `NOTIFY` (messages to other connections), or a cursor `WITH HOLD` (a result that's read piece by piece even after the commit). [[3]](#r3)
- **A name is used once.** Take an ID that nobody will ever make again, such as a [UUID](../../coordination-services/unique-id-generation/README.md), a random number so long that two of them never meet. It has to be shorter than 200 bytes.
- **In MySQL and MariaDB** the same steps are called `XA START`, `XA END`, `XA PREPARE` and `XA COMMIT`.

Sources: [[3]](#r3)[[5]](#r5)

<a id="us-11"></a>
## `US-11` 2PC, Saga, Outbox or One Shard
<!-- Using It |  | When two rounds are the right choice, and what else there is -->
Umberto works for a house, and nobody takes a notary along to buy bread. The first question is always whether the two changes have to lie on two machines at all.

```mermaid
flowchart TB
    A{"Can both rows live<br/>on one shard?"} -->|yes| B["One ordinary commit"]
    A -->|no| C{"Does your database commit<br/>across its shards by itself?"}
    C -->|yes| D["Use that: 2PC inside,<br/>with copies"]
    C -->|no| E{"May others see<br/>a state in between?"}
    E -->|yes, one step<br/>follows the other| F["Transactional Outbox"]
    E -->|yes, and a later step<br/>may still say no| G["Saga"]
    E -->|no, and all sides<br/>can prepare| H["2PC of your own,<br/>with a register that has copies"]
```
*Figure 10: 2PC of your own is the last box, not the first.*

| Way | Others see a half-done state | Who waits when one side is down | Taking it back |
|---|---|---|---|
| One shard, one commit | never | whoever needs this shard | the database does it |
| **2PC** | no row shows a change before the decision. Two shards read at different moments can still disagree (`TD-26`) | everybody who needs a locked row | the database does it |
| [Transactional Outbox](../transactional-outbox/README.md) | yes, until the message has arrived | nobody. The message waits | not needed: the second step may be late, but it mustn't say no |
| [Saga](../sagas/README.md) | yes, for the whole duration | nobody holds a lock. The trip goes on later | a counter-step that you write yourself, and some steps have none |

- **2PC fits** when the participants belong to one team, stand close together, all know how to prepare, and the decision takes milliseconds. That's why it lives on inside databases.
- **It doesn't fit** between companies. Nobody lets a stranger lock their rows for an unknown time. It doesn't fit steps that take minutes either, or a side that can't prepare: an email, a card payment, most web APIs.
- **The bank from Level 1** has a third way. It can keep its accounts as a [ledger](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md), a book in which every movement of money gets a line of its own. Then shard 3 books the 100.00 out of Ana's account into one named "in transit", and a message makes shard 7 book them out of there into Bruno's. Bruno's 100.00 come some moments later, but no row waits for another machine.

Pat Helland, who had built such systems, wrote in 2007 that programmers of very large systems simply don't use distributed transactions, and design their data so that one transaction stays on one machine. [[6]](#r6) Five years later the authors of Spanner, Google's database that spreads over the whole world, answered that they'd rather let programmers deal with slow transactions than have them code around missing ones. [[7]](#r7) Both are still right, each for their own case.

So the good case takes 3.9 ms. What happens in it, step by step? And what does it look like from the inside when C dies at 2.0 ms?

# Level 3: Under the hood
The same Tuesday, this time in milliseconds. What runs here ran on this machine:

| What | Version | Used for |
|---|---|---|
| Computer | Apple M1 Max, macOS | all programs of this page |
| PostgreSQL | 17, a throwaway server in a temporary folder | the promise on disk, locks, growth, transfers per second |
| Kafka, MariaDB, MongoDB | 4.4, 12, 9.0 | documentation only, nothing was measured |

And these values, all of them **set**, belong to single topics:

| Value | Used for |
|---|---|
| The shoe shop's account gets 40 payments a second | the full pool, the hot row |
| Shard 3 has 100 connections and answers 2,000 other requests a second, 2 ms each. Callers give up after 5 s | the full pool |
| A stuck shard asks C every 100 ms | the crash in slow motion |
| 265 writing transactions a second | the forgotten promise |

<a id="mo-12"></a>
## `MO-12` T1 in Slow Motion
<!-- Slow Motion | The normal way | Every message, flush and lock of one transfer with its time -->
This is Umberto's timetable again, with 0.1 ms for each of his minutes. Watch two things: which row is locked, and which disk has just learned something.

![Slow motion in eight steps: C asks, both shards lock and write their promise, both votes arrive, C writes its line, both hear commit, write it and free their rows](./figures/good.svg)
*Figure 11: One transfer, eight moments. The balances change last. T1 has been true since 2.4 ms. Times from timeline.py.*

| Time | In the scene | What happens | Who's locked |
|---:|---|---|---|
| 0 ms | 10:00 | C sends work and question to both | nobody |
| 0.3 | 10:03 | both shards check, lock their row and write the promise | Ana, Bruno |
| 1.2 | 10:12 | both promises are flushed, both answer yes. **From here on they are in doubt** | Ana, Bruno |
| 1.5 | 10:15 | C has two votes and writes its line | Ana, Bruno |
| 2.4 | 10:24 | the line is flushed. **T1 is committed.** C answers Ana's phone and sends the word | Ana, Bruno |
| 2.7 | 10:27 | both have the word and write it | Ana, Bruno |
| 3.6 | 10:36 | flushed, 400.00 and 150.00 are visible | nobody |
| 3.9 | 10:39 | C knows that both are done, and may forget T1 | nobody |

- **Work and question share a message here.** That's possible when a transfer needs only one statement per shard. If a program first reads, thinks and then writes, each of these steps adds a round trip in front, and the locks of the first one are held through all of them.
- **The slowest vote sets the pace.** The times above assume a normal flush of 0.9 ms everywhere. Of two flushes the slower one takes 2.62 ms on average, while a single one takes 1.67.
- **Could the row be free at 2.7 ms?** The decision is safe on C's disk by then, so a shard could let go before its own flush. It would have to ask C again after a crash. PostgreSQL doesn't do that: `COMMIT PREPARED` writes and flushes its own record first, then frees the locks.

<a id="mo-13"></a>
## `MO-13` Coordinator Crash in Slow Motion
<!-- Slow Motion | The stairs | T1 with a power cut at 2.0 ms, and 30 seconds of silence -->
Now C loses power at 2.0 ms, at twenty past ten. It has both votes, and its line is on the way to the disk, but not on it.

![Slow motion in eight steps: both shards have promised, C dies while it writes, Ana's coffee waits for the lock, C comes back after 30 seconds, finds no line, and answers abort](./figures/crash.svg)
*Figure 12: 0.4 ms were missing. Ana's row stays locked for 30 s. Times from timeline.py.*

| Time | What happens |
|---:|---|
| 1.2 ms | both promises are flushed |
| 1.5 | C has both votes and begins to write its line |
| **2.0** | **C loses power.** The line would have been safe at 2.4 |
| 2.7 | both shards expected the word around now. They hear nothing, and begin to ask |
| 400 | Ana pays for a coffee, 4.50. Her row is locked, the payment waits |
| 30,002 | C is running again and has read its register. There's no line for T1 |
| about 30,053 | each shard asks every 100 ms. The next question is answered: "abort" |
| about 30,054 | "aborted" is flushed. Ana has 500.00, her row is free, the coffee goes through |

(PostgreSQL waits for this last flush. The protocol doesn't ask for it: a shard that lost the note would ask again and hear "abort" again, see `SP-22`.)

The row was locked 9,107 times as long as in the good case, for the lack of 0.4 ms. And if C had died just after its line was on disk at 2.4 ms, before the word left it? Then the table would look the same until 30,002 ms, and end with "commit". **From inside shard 3, the two crashes can't be told apart**, and that's the whole difficulty.

What about restarting shard 3? It doesn't help. `step4.py` does it: the promise is read from the log, and the row is locked again before the first request comes in.

<a id="st-14"></a>
## `ST-14` Prepared Transaction on Disk
<!-- State on Disk | Byte by byte | What PostgreSQL really writes when it promises, and what's missing in it -->
What does Paloma's signed promise look like in a real database? First, it's a record in the write-ahead log, flushed before `PREPARE TRANSACTION` returns. Most promises live so shortly that this is all there ever is. If a checkpoint comes by while T1 is still open, PostgreSQL copies the record into a file of its own in the folder `pg_twophase`, because older parts of the log may be deleted afterwards. [[9]](#r9)

This is T1's file, whole. `prepared.py save` caught it, and `state_file.py` reads it:

```text
$ python3 state_file.py
   0  3445f957 0c010000 e3020000 05000000
  16  c25c4843 de060300 0a000000 00000000
  32  00000000 00000000 00000000 00000000
  48  00000000 00000300 00000000 00000000
  64  00000000 00000000 54310000 00000000
magic 0x57f94534, 268 bytes, transaction 739, database 5, prepared 2026-12-30 20:10:11 UTC
identifier 'T1' (3 bytes with its zero), checksum 5ad9a963 is right

  80  lock on relation 16389: RowExclusiveLock
 112  lock on transaction 739: ExclusiveLock
 144  lock on relation 16384: RowExclusiveLock
 176  statistics: 0 rows inserted, 1 updated, 0 deleted
 256  end
```

![The first 80 bytes of the file as a grid of fields: magic, total length, transaction 739, database 5, time of the promise, owner, seven counters, length of the name, and the name T1](./figures/file.svg)
*Figure 13: The head of a real promise, and T1's name behind it. All numbers have their lowest byte first, so e3 02 00 00 is 0x2e3 = 739.*

| Bytes | Value | Meaning |
|---|---|---|
| 0 to 3 | `34 45 f9 57` | 0x57f94534, the mark of this file format |
| 4 to 7 | `0c 01 00 00` | 0x10c = 268, the length of the file |
| 8 to 11 | `e3 02 00 00` | 739, the number of the transaction on this server |
| 12 to 15 | `05 00 00 00` | the database. Only somebody connected to it may finish T1 |
| 16 to 23 | `c2 5c 48 43 de 06 03 00` | when it was prepared, in microseconds since January 1, 2000 |
| 24 to 27 | `0a 00 00 00` | user 10, the one who prepared it |
| 28 to 51 | zeros | no subtransactions, no files to delete, and so on |
| 54 and 55 | `03 00` | the name has 3 bytes, with its closing zero |
| 72 to 74 | `54 31 00` | "T1" |
| 80 to 175 | three records | the locks to take again after a restart: the table, its index, and the transaction's own number |
| 176 to 255 | one record | "1 row updated", for the statistics |
| 264 to 267 | checksum | CRC-32C of everything before it |

What's **not** in it is the most interesting part. There's no Ana, no 100.00 and no 400.00. The new version of her row has long been written into the table's page and into the log, marked with transaction 739. Whether it counts is decided by one question: did 739 commit? So a promise costs PostgreSQL 268 bytes here, however many rows it touches. And commit means to write down that 739 is valid, not to change the rows again.

Sources: [[9]](#r9)[[10]](#r10)

<a id="st-15"></a>
## `ST-15` Lock Without an Owner
<!-- State on Disk |  | Who's holding the row when the session that locked it is long gone -->
The key safe stays shut even when Paloma leaves the house. `prepared.py` shows it on a real server: one session prepares T1 and closes its connection, then others try their luck.

```text
$ python3 prepared.py
The session has prepared T1 and closed its connection.
=> SELECT gid, owner, database, now() - prepared < interval '1 minute' AS fresh FROM pg_prepared_xacts
   T1 | postgres | postgres | t
=> SELECT locktype, coalesce(relation::regclass::text, 'number ' || transactionid), mode, coalesce(pid::text, 'no process') FROM pg_locks WHERE pid IS NULL ORDER BY 1, 2
   relation | account | RowExclusiveLock | no process
   relation | account_pkey | RowExclusiveLock | no process
   transactionid | number 739 | ExclusiveLock | no process
=> SELECT owner, xmax FROM account WHERE id = 7
   Ana | 739
=> SELECT owner, balance FROM account ORDER BY id
   Ana | 500.00
   Carl | 80.00

Ana pays for a coffee:
   waits for a lock. pg_blocking_pids says: {0}
   after a second: ERROR:  canceling statement due to lock timeout
   Carl's row in the same table: paid at once

Its record in the log:
   rmgr: Transaction len (rec/tot): 293/ 293, ... desc: PREPARE gid T1:
Files in pg_twophase before a checkpoint: 0, after it: 1 with 268 bytes

The server was killed and started again.
=> SELECT gid FROM pg_prepared_xacts
   T1
COMMIT PREPARED 'T1', from a session that has never seen T1 before:
=> SELECT owner, balance FROM account ORDER BY id
   Ana | 400.00
   Carl | 75.50
=> SELECT count(*) AS promises FROM pg_prepared_xacts
   0
```

Read it slowly, because in production you see it from the other end, as a query that hangs.

- **The lock has no process.** `pg_locks` shows no `pid`, so there's nobody to end. In PostgreSQL a row lock isn't kept in memory at all. The row itself says "changed by 739" (its `xmax`), and whoever wants it waits for the end of 739.
- **`pg_blocking_pids` says `{0}`.** It names the processes that you're waiting for, and it has no process to name. The manual defines this 0 as a prepared transaction. [[30]](#r30) If you see it, look into `pg_prepared_xacts`.
- **Reading isn't blocked.** Ana's balance shows 500.00, the last valid version. Only somebody who wants to change the row waits. In a database that locks rows for reading too, readers would stand in line as well.
- **Without `lock_timeout` the coffee would wait for ever.** The default is 0, no limit.
- **A crash changes nothing.** The server was killed and started again, and T1 is still there. The manual describes it like this on purpose: a restart that quietly freed the row would have broken the promise.

Sources: [[3]](#r3)[[9]](#r9)

<a id="bl-16"></a>
## `BL-16` Blocking Problem
<!-- Blocking | Why nobody can let go | A proof in two worlds that waiting is the only safe answer -->
Couldn't shard 3 wait for ten seconds and then decide by itself? Paloma asked herself the same at noon in front of the locked door. Take two Tuesdays that look the same to her.

| | World A | World B |
|---|---|---|
| Shard 3 votes yes | yes | yes |
| Shard 7's yes | arrives in time | arrives after C's time limit |
| C decides | commit, and tells shard 7 | abort, and tells shard 7 |
| Shard 7 | has added 100.00 to Bruno | has thrown it away |
| Then | C dies, and the line to shard 7 is cut | the same |
| **What shard 3 has seen** | **"I voted yes", then silence** | **"I voted yes", then silence** |

A program can only act on what it has seen, so whatever rule shard 3 follows, it does the same in both worlds. "After ten seconds, abort" is wrong in A: Bruno has 100.00 that nobody paid. "After ten seconds, commit" is wrong in B: Ana's 100.00 are gone. A longer time limit doesn't change this, since both worlds stay silent for as long as you like. So it has to wait.

Is that a weakness of these two phases, and would a cleverer protocol do better? No. Every protocol has, for each participant, a moment at which it has given its word and doesn't yet know the result. If the connection breaks exactly there, it's stuck. Bernstein, Hadzilacos and Goodman state it as a general rule: when messages can be lost, or when everybody can fail at once, **every** protocol for atomic commit can block. [[2]](#r2)

What can be changed is how likely it is, and how long it lasts:

- **Fewer seconds in doubt**: machines near each other, fast flushes, nothing slow between the two phases.
- **More who know the answer**: ask the other participants (`BL-17`), or give the register copies (`TD-25`).
- **Less damage while it lasts**: time limits for everybody else (`BL-18`).

Two neighbors look similar and aren't. In the [Two Generals Problem](../../fundamental-limits/two-generals-problem/README.md) both have to act at an agreed time, and no protocol can do that safely. Here nobody has a deadline, so it's allowed to wait and ask, and it works. In [Raft](../../consensus/raft/README.md) three of five are enough to go on. Here *all* have to say yes, because each one holds a part that nobody else has. And in [Partial Failure](../../failure-models/partial-failure/README.md) the caller doesn't know whether the work was done. Here it's the worker who doesn't know whether it should count.

<a id="bl-17"></a>
## `BL-17` Cooperative Termination
<!-- Blocking |  | When the participants can end it among themselves, and when that's useless -->
Paloma and Quentin compared their phones, and it didn't help, because both had only promised. On another day it would have helped. If a shard is stuck, it can ask the others, provided that C's first message named them.

| What the other shard says | What the stuck one may do |
|---|---|
| "I've heard commit" (or abort) | the same. The decision is known |
| "I voted no" | abort. C can't have decided to commit |
| "I haven't voted yet" | abort, **if** the other one writes down its no first and keeps to it |
| "I've voted yes and know nothing" | nothing. Both are stuck |

The third row has a trap. Once the other shard has said "then let's drop it", it has voted. When C's question arrives late, it must answer no. *Exercise 4* builds this.

The method costs nothing in the good case and helps against a broken line to C. It doesn't help in the most common sad case: all shards have the question and say yes, and C dies before it sends the word. The questions leave together, so then nearly always everybody is in the last row. In T1 that's any death of C after 0 ms, when both questions are on their way, and before the word leaves at 2.4 ms.

Sources: [[2]](#r2)

<a id="bl-18"></a>
## `BL-18` Connection Pool Exhaustion
<!-- Blocking |  | How one locked row takes down a whole shard within seconds -->
One stuck row sounds harmless. Ana's coffee waits, and the other accounts on shard 3 work as before. But suppose the row in doubt isn't Ana's. It belongs to a shoe shop that gets 40 payments a second.

Each payment that waits for the row **keeps a connection to the database** while it waits. The shard has 100 of them. The other customers send 2,000 requests a second, 2 ms each, which keeps 2,000 × 0.002 = 4 connections busy. The 96 that are left fill up at 40 a second:

> 96 / 40 = **2.4 s**, and then nobody gets a connection, whatever row they want.

![A graph over 60 seconds. C dies at second 5. Without a time limit the answered requests fall from about 2,000 a second to zero after some two seconds, and come back at second 35. With a lock timeout of one second the line hardly moves](./figures/pool.svg)
*Figure 14: One locked row, one dead coordinator, and after about two seconds a whole shard that answers nobody. The burst at the end is the line that had formed, cut off at 2,500 here. Simulated by crash.py.*

```text
$ python3 crash.py
by hand: 4 connections do the ordinary work, 40 more a second wait for the row, full after 2.4 s
answered per second      second 5     6     7     8    20    34    35    36   whole minute
C away 30 s               2002  2003  1972   163     0     0     0 12252     61.8%, pool full after 2.0 s
C away 0.3 s              2002  2053  2015  1943  2016  2016  2071  2027    100.0%
30 s, lock_timeout 1 s    2002  2003  1972  1892  1986  1986  2022  2076     99.1%
with the limit 44 of 100 connections are busy, and only requests for this one row fail: 2.0%
```

The simulation fills the pool after 2.0 s and not after 2.4, because payments arrive at random and not evenly. With twenty other random orders it was between 1.9 and 2.8 s. Three things follow:

- **`lock_timeout` is the cheapest protection.** About 40 × 1 s = 40 connections wait at any time. Payments to this one shop fail, 2 % of all requests, and everybody else is served. The condition: rate × limit has to stay well below the size of the pool. With a limit of 3 s it's 120 connections, and nothing is won.
- **It doesn't free the row.** The shop gets no money until C is back. And the caller has to know what to do with the error: try again later, under the same number.
- **If the coordinator is replaced within a second**, this pool doesn't fill. That's what `TD-25` is about.

How likely is it that a crash of C hits the shop's row? The row is in doubt for 3.22 ms per payment on average, 40 times a second: 13% of the time. The busiest rows are the most likely ones to be stuck.

<a id="bl-19"></a>
## `BL-19` Heuristic Decisions
<!-- Blocking |  | When somebody opens the key safe with a crowbar -->
At some point on that Tuesday, somebody says: "Call a locksmith. It's surely sold." The people who wrote the standards knew that this would happen, and gave it a name. A **heuristic decision** is made by a participant, or by the person in front of its screen, without knowing C's line. ("Heuristic" is a polite word for a guess.)

The XA standard allows a participant to do that, "to unlock shared resources", and asks for one thing in return: it has to remember what it did and report it as soon as C is back. There are four codes for it: [[11]](#r11)

| Code | Number | Meaning |
|---|---:|---|
| `XA_HEURCOM` | 7 | it guessed commit |
| `XA_HEURRB` | 6 | it guessed abort |
| `XA_HEURMIX` | 5 | it did both, a part of each |
| `XA_HEURHAZ` | 8 | it may have done something, and doesn't know what |

None of these repairs anything. If the guess was wrong, one shard has committed and the other hasn't, and a person has to find out what 100.00 are missing where. `break1.py impatient` plays it.

Some databases let you choose the guess in advance. SQL Server has the option `in-doubt xact resolution`: 0 means no guess, and the database doesn't come up while one of its transactions can't be resolved. 1 means "presume commit", 2 "presume abort". [[12]](#r12) The default is 0. It's the uncomfortable one, and the honest one.

If you have to do it by hand:

1. Look for C's register first, also in its backup and its copies. If there's a line, it isn't a guess.
2. Then ask every other participant. One that has committed or aborted settles it.
3. Only then guess. **Write down** the number, the guess, the time and your name, on all sides.
4. When C comes back, compare. It must not find the transaction gone and count that as "done".

<a id="bl-20"></a>
## `BL-20` Three-Phase Commit
<!-- Blocking |  | One more round so that nobody gets stuck, and the network that ruins it -->
What if Umberto sent one message more? In 1981 Dale Skeen described such a protocol. [[13]](#r13) Between the votes and the commit there's a round "I'm about to say sold". Only when all have confirmed that, does he write the line.

The gain: nobody ever hears "commit" while somebody else is still completely in the dark. If C dies, the others look at each other. Has one of them heard "about to"? Then everybody had voted yes, and they commit. Has none? Then C can't have committed, and they abort. Nobody waits.

Now cut the network at the wrong place:

![C has died. A cut in the network separates shard 3 from shard 7. Shard 7 has heard "about to commit" and commits. Shard 3 hasn't heard it and aborts](./figures/three-phase.svg)
*Figure 15: Both follow the rule, and money appears out of nothing. Each side believes that the other one is dead.*

The rule was right only as long as "I hear nothing from shard 7" means "shard 7 is dead". Skeen's paper says so on its first pages: it assumes that the network never fails, and that it reliably reports which machine has failed. Real networks promise neither. It also needs a survivor who remembers: if all machines go down at once, they have to wait for each other here too. [[2]](#r2) There's a version that survives a cut, and it's allowed to block again. [[2]](#r2)

And it costs a round trip and a flush more in every single transfer, for a failure that happens a few times a year. That's why it's in every textbook and in hardly any product. The way that won doesn't add a round. It copies the register (`TD-25`).

<a id="sp-21"></a>
## `SP-21` Many Participants
<!-- Speed | What it costs | What Google measured with 1 to 200 participants -->
Since all shards work at the same time, more of them shouldn't take longer. But C has to wait for the *slowest*, and with every participant it gets more likely that one of them has a bad moment. Spanner's authors measured it in 2012, three zones with 25 servers each: [[7]](#r7)

![A graph with the number of participants on a stretched axis from 1 to 200. The mean stays between 17 and 43 milliseconds up to 50 participants, then rises to 71 and 151. The 99th percentile stays around 75 to 105, then rises to 131 and 320](./figures/spanner.svg)
*Figure 16: Up to 50 participants the slowest 1 in 100 stay between 75 and 105 ms, while the mean grows from 17 to 43 ms. At 200 the mean is nine times that of one. The horizontal axis has unequal steps. Numbers from table 4 of the Spanner paper, each with a spread that isn't drawn. Drawn by draw.py from these numbers.*

| Participants | Mean | 99 of 100 are faster than |
|---:|---:|---:|
| 1 | 17.0 ms | 75.0 ms |
| 2 | 24.5 | 87.6 |
| 5 | 31.5 | 104.5 |
| 10 | 30.0 | 95.6 |
| 50 | 42.7 | 93.7 |
| 100 | 71.4 | 131.2 |
| 200 | 150.5 | 320.3 |

The step from one to two is the one that matters most in daily life: 24.5 against 17.0 ms, 44 % more. It's the step from "all rows in one group" to "a real two-phase commit". So the best thing that you can do for this protocol is to need it rarely, by [choosing the shard key](../../shard-operations/choosing-a-shard-key/README.md) so that rows which change together live together.

<a id="sp-22"></a>
## `SP-22` Presumed Abort & Read-Only Votes
<!-- Speed |  | Which flushes can be left out, and why that's still safe -->
In 1986 a flush meant waiting for a spinning disk.

![The inside of an opened hard disk: shiny platters and an arm with the read and write head at its tip](./figures/disk.jpg)
*Figure 17: To flush one line, the arm has to be in the right place and the right spot has to come round beneath the head. At 7,200 turns a minute that's 4.2 ms on average for the turning alone. Photo: Mfield, Matthew Field, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Hard_disk_platters_and_head.jpg). Scaled down.*

Half a turn at 7,200 turns a minute takes 60,000 / 7,200 / 2 = 4.2 ms, and the disks of 1986 turned more slowly. Five flushes for one transfer hurt. Three people at IBM therefore asked of each one: what would go wrong without it? [[4]](#r4)

**Presumed abort.** Zofia found no line and said "off". So Umberto needn't have written a no at all. If C doesn't know a transaction, the answer is abort. That saves everything around an abort: C's flush, the flushes of the others, and their "done". For two shards, one of which says no:

| | Messages | Flushes |
|---|---:|---:|
| Abort, everything written down | 6 | 4 |
| Abort, presumed | 5 | 1 |
| Commit, either way | 8 | 5 |

It saves nothing for a commit. And one thing has to be right: while C is still collecting votes, "I have no line for T1" must not be answered with "abort". In `step3.py` that's the word `wait`.

**Presumed commit** is the same idea the other way round, from the same paper: no line means commit. Now the shards needn't flush their final word, and needn't say "done". But C has to flush one line more, **before** its first question: "I'm beginning T1 with shards 3 and 7". Without it, a C that crashed while it was counting votes would come back, find nothing, and call a transfer committed that never was. For a commit with n shards that's 3n messages and n + 2 flushes, so 6 and 4 for T1 instead of 8 and 5. An abort now has to be flushed and confirmed by everybody who said yes.

**Read-only votes.** A shard that only read something has nothing to make valid and nothing to undo. It answers "read-only", lets go, and isn't called again: one round trip and no flush instead of two and two.

This one has a trap, and the XA standard warns of it in one sentence: it's only safe if *all* work of the transaction was finished before the first question. [[11]](#r11) Suppose that T1 also checks on shard 9 whether Bruno's account is open. Shard 9 says "open, read-only", and frees the row at 0.3 ms. If shard 3 begins its part later than that, somebody can close Bruno's account and change something at Ana's in between, and T1 has seen a mixture that never existed. So the two savings on this page don't add up blindly. Whoever sends work and question in one message, as T1 does, may not use read-only votes without a second thought.

**One participant.** If all rows lie on one shard, there's nothing to coordinate. C hands over the decision: "commit it yourself". That's an ordinary commit, one flush. Good systems notice this by themselves.

Sources: [[4]](#r4)[[11]](#r11)

<a id="sp-23"></a>
## `SP-23` Hot Row Under 2PC
<!-- Speed |  | How many transfers a second one single account can take -->
There's only one key safe at Paloma's door, so there can be only one sale at a time. A row that every transfer needs works through them one after the other, and the time that each one keeps it sets the limit. More machines don't help.

How long does T1 keep the shop's row? From the lock to the last flush: the slower one of two promises, vote and word on their way, C's line, and the shard's own final flush. With *average* flushes, because a rate follows the average:

> 2.62 + 0.6 + 1.67 + 1.67 = 6.57 ms (2.62, 1.67 rounded), so 1,000 / 6.57 = **152 a second**

![Bars: one commit on one shard 598 changes a second, two phases in one room 167, two phases with 0.6 ms round trip 152, two phases with Frankfurt 90 ms away 10](./figures/hot.svg)
*Figure 18: The most changes a second that one row can take. Three flushes in a row cost far more than a city's width, and a second city costs everything. Computed by costs.py.*

```text
$ python3 costs.py
shards   commit: messages flushes   abort: messages flushes   presumed: messages flushes   all up at 99.9 % each
     2                  8       5                 6       4                    5       1      99.70%,  26.3 h a year without
     3                 12       7                10       6                    8       2      99.60%,  35.0 h a year without
     5                 20      11                18      10                   14       4      99.40%,  52.4 h a year without
    10                 40      21                38      20                   29       9      98.91%,  95.9 h a year without

mean flush 1.67 ms, the slower one of two 2.62 ms
one row, changes a second                    row held   at most
one commit on one shard                        1.67 ms     598/s
two phases, all in one room                    5.97 ms     167/s
two phases, 0.6 ms round trip                  6.57 ms     152/s
two phases, 90 ms round trip (Frankfurt)      95.97 ms      10/s
in doubt 3.22 ms on average: with 40 payments a second on one row it's in doubt 13% of the time

one line alone 0.9 ms, in 2 of 3 copies 1.5 ms
three machines            committed after 2.4 ms, row held 3.3 ms, end after 3.9 ms
three groups of 3 copies  committed after 3.6 ms, row held 5.1 ms, end after 5.7 ms
```

And in a real database? `hot.py` starts two PostgreSQL servers on this computer and lets eight clients send transfers. The flush here is a quick one, because macOS doesn't wait for the drive itself. So compare the rows with each other, not with the graph.

```text
$ python3 hot.py
                             1 client      8 clients, one row   8 clients, a row each
one commit                    0.11 ms     9,877 to 11,542/s    26,274 to 29,980/s
two phases                    0.33 ms     2,433 to  2,912/s     2,452 to  2,912/s
two phases, 0.6 ms apart      2.20 ms       803 to    882/s     3,428 to  3,501/s
(the flush here is fsync on a Mac, which doesn't wait for the drive itself)
```

- **First column**: one client alone. It shows how long one transfer takes with nobody in the way.
- **"One row" against "a row each"** is the control. With 0.6 ms between the machines the same eight clients get several times as much done when they don't share a row. So it isn't the computer that's full. It's the row.
- **The numbers themselves move a lot.** An earlier run, on a busier computer, managed less than half as much in the last line. The relation stayed: three to five times as much with a row each.
- **For two phases without distance the last two columns hardly differ.** The row isn't the limit there. The register is a part of it, because each transfer flushes it separately: in a control run without `os.fsync(register)` both columns rose to between 3,100 and 5,000 a second. The rest is one computer that plays two servers, a coordinator and eight clients.

What helps when a row is too hot: put its transfers on one shard, collect them and book the sum once a second, or split the row into several that are added up ([Double-Entry Ledgers](../../../apis-backend/correctness-patterns/double-entry-ledgers/README.md) shows both). A faster network inside one city gains little at the times of this page: 167 changes a second instead of 152. A shorter flush gains more, because three of them come one after the other.

<a id="sp-24"></a>
## `SP-24` Distributed Deadlocks
<!-- Speed |  | Two transfers that wait for each other, and no shard that sees it -->
Paloma sells to Quentin, and on the same morning Quentin sells his old flat to Paloma, at another notary's. Each has promised something and waits for the other. T1 takes Ana's row on shard 3 and wants Bruno's on shard 7. T2 goes the other way round. If both wait, they wait for ever.

One database finds such a circle by itself: PostgreSQL looks after one second (`deadlock_timeout`). But here the circle has one half on each shard. **Shard 3 sees only that T2 waits for T1, shard 7 only that T1 waits for T2.** Each of these is perfectly ordinary.

| Cure | How | When it loses |
|---|---|---|
| Same order everywhere | every transfer takes its rows in the order of shard and account | work goes out to the shards one after another, a round trip more for each |
| Give up after a while | `lock_timeout`, abort, and try again after a random pause | under load, transfers that were only slow are thrown away too |
| Don't wait at all | a locked row means a no at once, as in `step2.py` | a hot row makes nearly every transfer fail |
| Look for the circle | all shards report who waits for whom to one place | another service, and its picture is always a little old |

*Exercise 2* shows the circle and the first two cures.

<a id="td-25"></a>
## `TD-25` Replicated Coordinator
<!-- Today | How modern systems live with it | A register in three copies, and a successor that needn't wait -->
Zofia's three towns are how almost every modern database does it. The protocol keeps its two phases, but no promise and no decision lies on a single machine any more. Each participant is a group of three copies, and so is the register. A line counts as written when two of three have it. [Raft](../../consensus/raft/README.md) or Paxos sees to that. Both are recipes by which several machines agree on one thing, even if some of them are down.

![C writes "T1: commit" to three copies. Two have confirmed, so it counts. C falls silent. A successor with number 1 asks two copies, finds the line in one of them, writes it again under its own number, and tells the shards: commit](./figures/copies.svg)
*Figure 19: Any two of three books share at least one with any other two. So the successor can't miss a line that counted.*

The cost, at the times of this page: a line in two of three copies takes a round trip and a flush, 1.5 ms instead of 0.9. T1 is then committed after 3.6 ms instead of 2.4 and keeps the row for 5.1 ms instead of 3.3 (**calc**, `costs.py`). The gain: when a machine dies, its group chooses another leader, and nobody has to repair the dead one first. How soon depends on a time limit that somebody has set. With the values of the Raft paper it's 0.15 to 0.3 s. In Spanner's paper a leader keeps its office for 10 s by default, and about 10 s after a whole zone was killed, all groups had leaders again. [[7]](#r7) The shoe shop's pool of `BL-18` fills in 2.4 s, so this value matters. The 2PC on top has only participants that don't stay away for long.

The successor has to follow three rules, and `step5.py` tries them in 256 orders:

1. **Announce yourself with a higher number**, and get the word of two copies that they'll refuse lower ones from now on.
2. **If one or both have a line, the one with the higher number is the decision.** Write it again under your own number, even if you don't know whether it had already counted.
3. **If neither has one, write "abort" into two copies.** Now silence isn't enough any more. The old C may only have been slow, and its late line has to bounce off something.

Why the higher number? C's "commit" may have reached only one book before C fell silent. The first successor asks the other two, finds nothing, and writes "abort" into both. That counts, and the shards are told. A second successor may now find the old "commit" in one book and the "abort" in the other. The older line is a leftover that never counted.

The third rule is the price for not waiting. With one register, no line meant abort. With three, somebody has to *write* the abort.

**Paxos Commit** goes one step further. In 2004 Jim Gray and Leslie Lamport showed that the coordinator's line isn't needed at all. Each participant writes its own vote directly into the copies. If all votes stand there as yes, it's committed, and anybody can read that. With 2F + 1 copies it survives F failures. In their count it needs five message delays until everybody knows, one more than 2PC. If the copies send their answers straight to all participants, it's four as well, for more messages. If F is 0, it *is* 2PC. [[14]](#r14)

<a id="td-26"></a>
## `TD-26` Atomicity vs Isolation
<!-- Today |  | What a reader sees who looks at both shards in the wrong millisecond -->
"Both or neither" is a promise about the end. It doesn't say what somebody sees who looks while it's happening. The two shards don't free their rows at the same instant. If shard 7 has a slow flush, 12 ms instead of 0.9, it's finished at 2.7 + 12 = 14.7 ms and shard 3 at 3.6.

![A step graph of Ana's and Bruno's balances added up. It shows 550 until 3.6 ms, then 450 until 14.7 ms, then 550 again](./figures/between.svg)
*Figure 20: For 11.1 ms, somebody who adds up both accounts misses 100.00. Nothing is broken, and no log will ever show it. Computed from the times of timeline.py.*

A report that adds up all accounts at this moment is wrong by 100.00. MongoDB's manual says it openly about its own transactions across shards: a reader outside, at read concern "local", can see the first write without the second. [[18]](#r18)

| What stops it | How | Price |
|---|---|---|
| Readers lock too | a reader locks every row that it reads, on all shards, and keeps all locks until it has read everything | readers and writers wait for each other, deadlocks, and readers that are stuck when C dies |
| One time stamp for all shards | T1 gets *one* time, and a reader asks every shard for the state "as of" one time | clocks or a central counter: [Cross-Shard Commits (Percolator, Spanner)](../cross-shard-commits/README.md) |
| Live with it | reports leave out the last seconds, or read from a ledger with "in transit" | somebody has to know it |

It isn't enough to wait at promised rows. A reader can read Ana's 500, then T1 runs from start to end, and then it reads Bruno's 150: 650 in all, and it has never met a promise.

Two PostgreSQL servers with `PREPARE TRANSACTION` do none of the first two by themselves. (A reader can lock for itself, with `SELECT ... FOR SHARE` on both.) Each one alone is perfectly isolated, and both together aren't ([Isolation](../../../data-storage/acid/isolation/README.md)). *Exercise 3* shows both wrong sums.

<a id="td-27"></a>
## `TD-27` XA
<!-- Today |  | The standard that lets databases of different makers commit together -->
Umberto doesn't care who made the key safe. In 1991 the X/Open group wrote down a set of function calls so that one transaction manager could work with databases and [message queues](../../messaging-models/message-queues/README.md) of any maker. It's called **XA**. [[11]](#r11)

| Call | In this page's words |
|---|---|
| `xa_start`, `xa_end` | the following work belongs to T1, end of the work |
| `xa_prepare` | "can you, and do you promise?" Answers: yes, read-only, or rolled back |
| `xa_commit`, `xa_rollback` | the word |
| `xa_recover` | "which promises do you still have?" C's first question after a restart |
| `xa_forget` | "I've read about your guess, you may forget it" |

In Java it's behind `XADataSource` and the `@Transactional` of an application server. There the coordinator sits *inside the application*, with its register as a file on that server's disk. This is the weak point in practice, more than the protocol itself:

- The application runs in a container. It's thrown away and started somewhere else, and its disk is gone. **The register was on it.** All its promises are orphans now.
- Each server needs a name of its own that stays the same, or after a restart it takes the promises of a colleague for its own and rolls them back in the middle of their work.
- Someone rebuilds the old server from yesterday's backup. The register lacks today's lines, and C answers "abort" for transactions that were committed.

So before you use XA, ask three things: where is the register, who copies it, and who looks at `xa_recover` when the application isn't coming back? A user on PostgreSQL's mailing list described in 2010 what it looks like if the answer is "nobody": under JBoss, an application server, single promises stayed behind "forever", and the new transactions waited for their rows. [[27]](#r27)

<a id="td-28"></a>
## `TD-28` 2PC in Current Databases
<!-- Today |  | Where the two phases are hidden in Spanner, CockroachDB, MongoDB, DynamoDB and Kafka -->
Hardly anybody writes a coordinator today, and still most big systems run millions of two-phase commits. They've changed three things: where the line stands, who may finish the work, and what a reader does with an open promise.

| System | Coordinator and its line | If the coordinator dies |
|---|---|---|
| **Spanner** | the leader of one of the groups that take part. Promise and line go through Paxos | the group chooses a new leader, who reads both. "Running two-phase commit over Paxos mitigates the availability problems" [[7]](#r7) |
| **CockroachDB** | a program on the server that the client talks to. The line is a record beside the data, copied by Raft | whoever runs into an open write looks at the record. If the coordinator has stopped sending signs of life, an open transaction (`PENDING`) is aborted. One that's just committing (`STAGING`) counts as committed if all writes on its list have arrived (`RC-33`) [[16]](#r16) |
| **DynamoDB** | one of many coordinators. The state of each transaction stands in a "ledger", itself a DynamoDB table | recovery managers scan the ledger for stalled transactions, and a storage node that meets one reports it. Another coordinator goes on. Two at the same time do no harm [[17]](#r17) |
| **MongoDB** | one of the shards that take part. The list of shards and the decision stand in a document of their own, `config.transaction_coordinators`, and count when a majority of the copies has them [[31]](#r31) | the shard's next primary finds the document when it takes over, and goes on from there [[31]](#r31) |
| **Kafka** | one broker per group of producers. The line is a record in an internal topic, the "word" a marker in each partition | the next leader of that part of the topic goes on. See `RC-32` |

DynamoDB's variant is the most different one. A promise there isn't a lock on which others wait. If an item has an open promise, a second transaction for it is turned away, and a plain read gets the old value at once. [[17]](#r17) The authors chose this because a lock needs somebody to clean up after a crash. Nobody waits, and in return more transactions fail when many want the same item.

<a id="td-29"></a>
## `TD-29` Orphaned Prepared Transactions
<!-- Today |  | A test in March, a growing table, and a warning in June -->
Imagine that Umberto's successor never comes, and that nobody notices. On March 10 somebody tries out a script on the production database. It prepares a transaction in an empty test table and crashes. No row is locked that anybody needs, so nobody waits, and nobody complains.

**What it does all the same.** PostgreSQL keeps old versions of rows as long as somebody might still need them, and [vacuum](../../../data-storage/day-to-day-operations/vacuum-dead-rows/README.md) clears them away later. An open transaction might still need everything from its beginning on. A forgotten promise is a transaction that has been open since March, so in its database nothing that died later can be cleared away. `orphan.py` updates 10,000 accounts ten times over, once with and once without an orphan in *another* table:

```text
$ python3 orphan.py
round                   0     1     2     3     4     5     6     7     8     9    10
clean database, MB    1.1   2.2   2.2   2.2   2.2   2.2   2.2   2.2   2.2   2.2   2.2
with an orphan, MB    1.1   2.2   3.3   4.4   5.5   6.6   7.7   8.7   9.8  10.9  12.0
a sum over all accounts reads 267 pages, and 1467 with the orphan
VACUUM says:  tuples: 0 removed, 110000 remain, 100000 are dead but not yet removable
VACUUM says:  removable cutoff: 739, which was 11 XIDs old when operation ended
the oldest promise is 11 transactions old
after ROLLBACK PREPARED and 10 more rounds: 13.1 MB, a sum reads 1600 pages
after VACUUM FULL: 1.1 MB, a sum reads 134 pages
  100 transactions a second: 200 million after  23.1 days, warnings after  243.9, no more writes after  248.2
  265 transactions a second: 200 million after   8.7 days, warnings after   92.0, no more writes after   93.7
 1000 transactions a second: 200 million after   2.3 days, warnings after   24.4, no more writes after   24.8
```

![A graph over ten rounds. The clean table stays at 2.2 MB. The one with an orphan grows by 1.1 MB in every round, up to 12.0](./figures/orphan.svg)
*Figure 21: The orphan never touched this table. It grows by its own full size in every round. Measured by orphan.py on PostgreSQL 17.*

With only 11 transactions of age the orphan already holds everything up. "Dead but not yet removable" is the sentence to look for. And ending it doesn't shrink the file. The space is used again, but only `VACUUM FULL`, which locks the whole table, or a tool such as `pg_repack` gives it back.

**Then the numbers run out.** PostgreSQL counts transactions with 32 bits, and a row may be at most about 2.1 billion transactions old before it has to be "frozen". The orphan stops the freezing. At 265 writing transactions a second:

| When | What |
|---|---|
| March 10 | the test |
| after 8.7 days | 200 million. Vacuum writes a warning into the server's log: "cutoff for removing and freezing tuples is far in the past", with the hint "You might also need to commit or roll back old prepared transactions" [[20]](#r20) |
| for weeks | tables grow, queries get slower, somebody buys a bigger machine |
| June 10, after 92.0 days | 40 million are left. Clients get warnings: "must be vacuumed within ... transactions" [[19]](#r19) |
| June 11, after 93.7 days | 3 million are left. PostgreSQL refuses every new transaction that writes [[19]](#r19) |

**Finding it** takes one query, and any role may run it:

```sql
SELECT gid, database, owner, prepared, age(transaction)
FROM pg_prepared_xacts
WHERE prepared < now() - interval '5 minutes'
ORDER BY prepared;
```

A healthy promise lives for milliseconds, so five minutes is generous. Put an alarm on it. If the answer has rows for a second time, somebody has to look.

**Ending it** starts with the question whether a coordinator still exists that knows this name. If it's running, let it finish, and find out why it doesn't: it may be about to write its line, and your `ROLLBACK PREPARED` would come in between. If it's stopped for good and its register is complete, look there. If there's a line, it's `COMMIT PREPARED`, otherwise `ROLLBACK PREPARED`. To guess here is a heuristic decision (`BL-19`). Then there's the small print, tried out by `recipe.py`:

```text
$ python3 recipe.py
postgres@postgres: BEGIN; CREATE TABLE t (n int); PREPARE TRANSACTION 'test-mar
    ERROR:  prepared transactions are disabled
    HINT:  Set "max_prepared_transactions" to a nonzero value.
a statement failed, and the program prepares all the same:
    BEGIN                                      BEGIN
    SELECT 1 / 0                               ERROR:  division by zero
    PREPARE TRANSACTION 'T9'                   ROLLBACK
    promises in pg_prepared_xacts: 0
watcher@shop: SELECT gid, database, owner, age(transaction), prepared < no
    test-march | shop | app | 1 | t
watcher@shop: ROLLBACK PREPARED 'test-march'
    ERROR:  permission denied to finish prepared transaction
    HINT:  Must be superuser or the user that prepared the transaction.
postgres@postgres: ROLLBACK PREPARED 'test-march'
    ERROR:  prepared transaction belongs to another database
    HINT:  Connect to the database where the transaction was prepared to finish it.
app@shop: ROLLBACK PREPARED 'test-march'
    done
watcher@shop: SELECT count(*)
    0
```

**Preventing it**: leave `max_prepared_transactions` at 0 if you don't use it. The first line of the output above is then all that a stray test can do. If you do use it, the value counts *all* promises open at the same time, and orphans take up places for good.

Sources: [[3]](#r3)[[19]](#r19)[[20]](#r20)[[21]](#r21)

<a id="rc-30"></a>
## `RC-30` Warning After a Vacation, 2012
<!-- Real Cases | What really happened | 72 forgotten promises, found by a stranger on a mailing list -->
**What people saw.** On June 30, 2012, somebody who looks after a PostgreSQL 9.0.4 server with five databases came back from vacation. For five days, the log had been saying: "oldest xmin is far in the past", and "Close open transactions soon to avoid wraparound problems". They did the obvious things. Autovacuum was on and had been for over nine months. They vacuumed everything by hand, and the warning came again. They looked for open transactions in the list of connections, and there were none. The next ideas in their message were to shut everything down, or to dump all five databases and load them into a new server. [[22]](#r22)

**What had happened inside.** Somebody on the list answered eight hours later with a single hint: see if there's a prepared transaction still open. There were **72 of them**, from various dates in April, more than two months old. They didn't show up among the connections, because a promise has no connection (`ST-15`).

![Bars on one scale. The default limit for the warning is 200 million, found were 208 million, after the cleaning the oldest database was at 125 million, and the end of all writing lies at 2,144 million](./figures/ages.svg)
*Figure 22: The warning came early. Nine tenths of the way to the standstill were still left. Found and cleaned values from the thread, the limits are the defaults of PostgreSQL 17. Source: the thread on pgsql-admin.*

**The value.** All eight databases on the server, the two templates included, had the same age: 208,249,541 transactions. That's a clue in itself. Each database takes the age of its oldest table, and some tables, such as the list of users, are shared by all. A promise in one database holds back the shared tables, and with them everybody (this explanation is ours, from the code of version 17 [[21]](#r21). A small server of that version behaved like it: after one promise in one database and a `VACUUM (FREEZE)` everywhere, all five databases that were vacuumed had exactly the age of the promise).

**What was changed.** The 72 were removed, everything was vacuumed again, and the ages fell to between 15 and 125 million. Another subscriber warned that the tables might be badly bloated by now, and the answer was to plan a maintenance window for a fresh copy. The thread doesn't say which program had left the 72 behind, and nobody asks whether one of them should have been committed.

**The rule** is `TD-29`: an alarm on the age of the oldest promise, and `max_prepared_transactions = 0` where nobody uses it.

In the language of the scene: 72 key safes had been hanging in the street since April, and the street sweeper wasn't allowed to pass a single one.

<a id="rc-31"></a>
## `RC-31` XA Rollback on Disconnect in MySQL
<!-- Real Cases |  | A participant that forgot its promise as soon as the caller hung up -->
**What people saw.** You prepare a transaction in MySQL, the answer is OK, and you close the connection. Then you connect again to finish it, and it's gone. A user of Percona Server, a variant of MySQL, reported it in July 2013 for versions 5.5 and 5.6 and called it a known issue, with a link to MySQL's own bug 12161. [[23]](#r23)

**What happened inside.** MySQL kept a prepared transaction tied to the session that had made it. If the *server* crashed, the promise was found again. If only the *client* went away, the server cleaned up as after any broken connection, and rolled back. That's the wrong way round for the case that matters most: the client of a participant is the coordinator, and its crash is exactly what a promise is meant to survive.

```mermaid
sequenceDiagram
    participant C as C
    participant M as Shard 3<br/>(MySQL 5.5)
    participant P as Shard 7
    C->>M: XA PREPARE T1
    M-->>C: OK
    C->>P: XA PREPARE T1
    P-->>C: OK
    Note over C: writes its line,<br/>tells shard 7
    C->>P: XA COMMIT T1
    Note over C,M: C crashes,<br/>its connection closes
    Note over M: rolls T1 back
    Note over P: has committed T1
```
*Figure 23: Two OKs, one line, and still half a transfer.*

**The value** is one bit: does a promise belong to a session or to the database? MariaDB, which had inherited the behavior, says in its manual today that it "violated XA guarantees and could have caused inconsistent data, if the transaction in question was already irrevocably committed in another XA participant". [[5]](#r5)

**What was changed.** Percona's report is marked as fixed in 5.7, in 5.7.10, and as "won't fix" in 5.1. The manuals of MySQL 8.0 and of MariaDB now say that a prepared transaction stays until somebody commits it or rolls it back. [[23]](#r23)[[5]](#r5)[[8]](#r8) (The date and the version of MySQL's own repair stand in its bug tracker, which didn't open for us.)

**The rule** is `CP-06`: test the promise before you trust it. Prepare, *close the connection*, restart the server, and look whether it's still there. That's the test that `prepared.py` does.

In the language of the scene: Umberto hung up the telephone, and Paloma's key safe sprang open.

<a id="rc-32"></a>
## `RC-32` Hanging Transactions in Kafka
<!-- Real Cases |  | A message that came after the decision, and readers that stood still -->
**What people saw.** [Kafka](../../brokers/apache-kafka/README.md) stores messages in logs, and a producer can write into several of them in one transaction. Readers with `read_committed` only read up to the first transaction that's still open. Some of these readers stopped and never went on. The log went on growing behind them. Before there were tools for it, some users deleted the topic and made a new one to get out. [[25]](#r25)

**What happened inside.** Kafka's transactions are a two-phase commit with a coordinator. When it has decided, it writes a marker into every partition that took part: committed, or aborted. The trouble was a message that got stuck in the network and arrived *after* the marker. [[24]](#r24)

```mermaid
sequenceDiagram
    participant P as Producer
    participant C as Coordinator
    participant B as Partition
    P-xB: message of transaction 1,<br/>stuck in the network
    Note over C: time limit<br/>is over: abort
    C->>B: marker "aborted"
    P->>B: the late message arrives
    Note over B: opens<br/>a transaction that<br/>nobody will close
```
*Figure 24: The decision is made, everybody has been told, and then somebody begins again.*

For the partition, the late message looked like the start of something new. For the coordinator, transaction 1 was over. So nobody was ever going to write a marker for it: an orphan, made by a delay instead of a crash.

**The value** was the producer's *epoch*, a small number that says which life of the producer a message comes from. It only went up when a producer was replaced, and not from one transaction to the next. So the partition couldn't tell an old message from a new one.

**What was changed.** First came tools to find and end such transactions (`kafka-transactions.sh --find-hanging`, KIP-664). Then KIP-890 closed the hole. Since Kafka 4.0, with new producers, the epoch goes up **with every transaction**, and a message with yesterday's number is refused. [[24]](#r24)[[26]](#r26)

**The rule** is the last sentence of `CP-08`: a number belongs to one transaction only. A shard that has aborted T1 has to turn away work for T1 that arrives later.

In the language of the scene: the letter "I promise" got lost in the mail, arrived three weeks after the sale was called off, and somebody dutifully locked the key away.

<a id="rc-33"></a>
## `RC-33` Parallel Commits in CockroachDB, 2019
<!-- Real Cases |  | How a database got rid of one of its two waits -->
**What people saw.** CockroachDB spreads its data over groups of three copies, often in different regions, and then every agreement among the copies has to travel between them. Each distributed transaction waited for **two** of them, one after the other: first all writes, then the record that says "committed". [[15]](#r15)

**The idea.** Why does the second one have to wait for the first? Because the line may only be written when all promises are there. Unless the line says so itself. The new record has the state `STAGING` and lists every write that belongs to the transaction. It's sent off together with the writes. The rule for "sold" becomes: *the record stands there, and so does every write on its list.*

![Two timelines until the client gets its answer. One after the other: way, promises, way back, line, 3.6 ms in all. Parallel commits: promises and line at the same time, 2.1 ms in all](./figures/parallel.svg)
*Figure 25: The line no longer waits for the promises. Computed with the times of costs.py. With copies in three regions, the 1.5 ms become many times that, and so does the saving.*

**What it costs.** As long as everything goes well, C sees that all writes have arrived, answers the client, and turns the record into a plain "committed" afterwards. But if C dies in between, "is it sold?" isn't one line any more. Whoever runs into such a transaction has to go through the whole list. If every write is there, it's committed. If one is missing, they first make sure that it can't arrive any more, and then abort. The authors call this expensive, and took care that it's rarely needed. [[15]](#r15)

**What was changed.** It came with version 19.2, which was announced in the post, and is still described in the manual of today. [[16]](#r16) The post promised to halve the latency of such transactions.

**The rule** is `CP-07`, read very exactly: the commit point needn't be a single line. It has to be a *fact that anybody can check later and that can't change any more*.

In the language of the scene: Umberto writes "sold, if both promises have come in" before they have. Whoever opens the book has to look for the two promises too.

# Build your own
Your own notary, in five steps. It needs Python 3.9 or later and nothing else. Put all files into one folder.

<a id="by-34"></a>
## `BY-34` Two Commits, Then a Promise
<!-- Build Your Own | Step 1 and 2 | From money that disappears to a line that decides -->
Start with the scene at its worst: no notary, two commits, and a program that dies in between.

```python
# Step 1: two databases, two commits. Ana (shard 3) sends Bruno (shard 7) 100, and the program dies
# between the two. Run: python3 step1.py
def transfer(first, second, dies):
    shard3, shard7 = {"Ana": 500}, {"Bruno": 50}
    for step in (first, second):
        if step == "take":
            shard3["Ana"] -= 100                   # one commit on shard 3
        else:
            shard7["Bruno"] += 100                 # one commit on shard 7
        if dies:
            break                                  # the program is gone, its first commit stays
    return shard3["Ana"], shard7["Bruno"]

for first, second in (("take", "give"), ("give", "take")):
    for dies in (False, True):
        ana, bruno = transfer(first, second, dies)
        print(f"{first} first, {'then it dies' if dies else 'no crash    '}:  Ana {ana}  Bruno {bruno:3}  together {ana + bruno}")
```

```text
$ python3 step1.py
take first, no crash    :  Ana 400  Bruno 150  together 550
take first, then it dies:  Ana 400  Bruno  50  together 450
give first, no crash    :  Ana 400  Bruno 150  together 550
give first, then it dies:  Ana 500  Bruno 150  together 650
```

Whichever goes first, a crash leaves 450 or 650 where 550 should be. So ask first. A shard gets a log (its disk), locks and open promises (its memory), and C gets a register:

```python
# Step 2: ask first, then decide. A shard that says yes writes it down, locks the row and gives up the
# right to say no. The coordinator's line is the moment of the commit. Run: python3 step2.py
class Shard:
    def __init__(self, name, rows):
        self.name, self.start = name, dict(rows)
        self.log = []                              # the disk: what stands here survives a crash
        self.wake()

    def wake(self):                                # the memory: empty after a crash
        self.rows, self.locks, self.ready, self.over = dict(self.start), {}, {}, set()

    def prepare(self, tx, row, change):            # phase 1: can you, and do you promise?
        if tx in self.ready:                       # the same question again, or a second, different one
            return "yes" if self.ready[tx] == (row, change) else "no"
        if tx in self.over:
            return "no"                            # a question that comes after the end
        if row not in self.rows or row in self.locks or self.rows[row] + change < 0:
            return "no"
        self.log.append(("prepared", tx, row, change))     # first write, then speak
        self.locks[row] = tx
        self.ready[tx] = (row, change)
        return "yes"

    def finish(self, tx, word):                    # phase 2: "commit" or "abort"
        if tx in self.ready:
            row, change = self.ready.pop(tx)
            self.log.append((word, tx))
            if word == "commit":
                self.rows[row] += change
            del self.locks[row]
        self.over.add(tx)
        return "done"                              # also for a word that comes twice

class Coordinator:
    def __init__(self):
        self.register = []                         # its disk

    def transfer(self, tx, work):                  # work: [(shard, row, change), ...]
        if tx in self.register:
            return "commit"                        # the client asks again: it has happened long ago
        votes = [shard.prepare(tx, row, change) for shard, row, change in work]
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            self.register.append(tx)               # from here on it has happened
        for shard, _, _ in work:
            shard.finish(tx, word)
        return word

if __name__ == "__main__":
    s3, s7, c = Shard("shard 3", {"Ana": 500}), Shard("shard 7", {"Bruno": 50}), Coordinator()
    for tx, amount in (("T1", 100), ("T2", 900)):
        word = c.transfer(tx, [(s3, "Ana", -amount), (s7, "Bruno", +amount)])
        print(f"{tx}, {amount} from Ana to Bruno: {word:6}  {s3.rows} {s7.rows}")
    print("T1 once more:", c.transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)]), s3.rows, s7.rows)
    assert (s3.rows["Ana"], s7.rows["Bruno"]) == (400, 150)
    print("log of shard 3:", s3.log)
    print("log of shard 7:", s7.log)
    print("register of C: ", c.register)
```

```text
$ python3 step2.py
T1, 100 from Ana to Bruno: commit  {'Ana': 400} {'Bruno': 150}
T2, 900 from Ana to Bruno: abort   {'Ana': 400} {'Bruno': 150}
T1 once more: commit {'Ana': 400} {'Bruno': 150}
log of shard 3: [('prepared', 'T1', 'Ana', -100), ('commit', 'T1')]
log of shard 7: [('prepared', 'T1', 'Bruno', 100), ('commit', 'T1'), ('prepared', 'T2', 'Bruno', 900), ('abort', 'T2')]
register of C:  ['T1']
```

T2 is the interesting one. Ana has only 400 left, so shard 3 says no. Shard 7 had said yes, and gets its row back with "abort". C's register doesn't mention T2 at all: that's presumed abort. And the third line is a client that got no answer and sends T1 again. C finds it in its register and says "commit" without moving the money twice. That works only as long as C keeps the line. If the line is gone, both shards say no, and the client hears "abort" about a transfer that has happened. So a real system keeps the numbers of its clients' orders for longer than its register. A shard here holds one row per transfer. If a second question about T1 names another row or amount, it says no, and doesn't repeat a yes that it never gave. The set `over` makes a shard remember what's finished: it says no to a question that comes after the end.

Nothing survives a crash yet. The log is written, but nobody reads it.

<a id="by-35"></a>
## `BY-35` A Death at Every Step
<!-- Build Your Own | Step 3 | Kill each of the three between any two lines, and look at the balances -->
Now everybody can die, and everybody can come back. `wake` reads the shard's log from the top, and `ask` is the question to C's register. `SafeShard(Shard)` means: everything that `Shard` can do, plus the lines below. The class `Crash` counts the steps of one run and kills at the one you want.

```python
# Step 3: kill each of the three at every step, wake them up again, and look whether both or neither
# has happened. Run: python3 step3.py
from step2 import Shard, Coordinator

class Dead(Exception):
    pass

class Crash:                                       # counts the steps of one run, and kills at one of them
    def __init__(self, victim, at):
        self.victim, self.at, self.step, self.where = victim, at, 0, None

    def here(self, who, what):                     # called between any two steps of `who`
        if who == self.victim:
            self.step += 1
            if self.step >= self.at:               # dead, and it stays dead until somebody wakes it
                self.where = self.where or what
                raise Dead(who)

class SafeShard(Shard):
    crash = Crash(None, 0)

    def prepare(self, tx, row, change):
        self.crash.here(self.name, "before its promise")
        answer = super().prepare(tx, row, change)
        self.crash.here(self.name, "after its promise")
        return answer

    def finish(self, tx, word):
        self.crash.here(self.name, "before the decision")
        done = super().finish(tx, word)
        self.crash.here(self.name, "after the decision")
        return done

    def wake(self):                                # read the disk from the top
        super().wake()
        for entry in self.log:
            if entry[0] == "prepared":
                _, tx, row, change = entry
                self.ready[tx], self.locks[row] = (row, change), tx
            else:
                word, tx = entry
                self.over.add(tx)
                if tx in self.ready:               # a no can stand there without a promise before it
                    row, change = self.ready.pop(tx)
                    self.rows[row] += change if word == "commit" else 0
                    del self.locks[row]

class SafeCoordinator(Coordinator):
    crash = Crash(None, 0)

    def __init__(self):
        super().__init__()
        self.open = set()                          # memory: still counting the votes

    def transfer(self, tx, work):
        if tx in self.register:
            return "commit"
        self.open.add(tx)
        votes = []
        for shard, row, change in work:
            self.crash.here("C", "before question %d" % (len(votes) + 1))
            try:
                votes.append(shard.prepare(tx, row, change))
            except Dead:
                votes.append("silence")            # no answer counts as no
        self.crash.here("C", "with all votes, no line yet")
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            self.register.append(tx)
        self.open.discard(tx)
        for shard, _, _ in work:
            self.crash.here("C", "with its line, before word to " + shard.name)
            try:
                shard.finish(tx, word)
            except Dead:
                pass                               # it will ask when it's back
        return word

    def ask(self, tx):                             # a shard that has promised wants to know
        if tx in self.register:
            return "commit"
        return "wait" if tx in self.open else "abort"      # no line, and nobody is counting: it never happened

def run(victim, at):
    crash = SafeShard.crash = SafeCoordinator.crash = Crash(victim, at)
    s3, s7 = SafeShard("shard 3", {"Ana": 500}), SafeShard("shard 7", {"Bruno": 50})
    c = SafeCoordinator()
    try:
        c.transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)])
    except Dead:
        c.open.clear()                             # C's memory is gone, its register isn't
    SafeShard.crash = Crash(None, 0)
    if victim in ("shard 3", "shard 7"):
        (s3 if victim == "shard 3" else s7).wake()
    stuck = [s.name for s in (s3, s7) if s.ready]
    for s in (s3, s7):
        for tx in list(s.ready):
            word = c.ask(tx)
            if word != "wait":
                s.finish(tx, word)
    ana, bruno = s3.rows["Ana"], s7.rows["Bruno"]
    assert (ana, bruno) in ((400, 150), (500, 50)) and not s3.locks and not s7.locks
    assert (ana == 400) == ("T1" in c.register)
    return crash.where, stuck, ana, bruno

if __name__ == "__main__":
    print(f"{'who dies':8} {'when':42} {'stuck until C answers':21}  Ana  Bruno")
    for victim in ("C", "shard 3", "shard 7"):
        for at in range(1, 9):
            where, stuck, ana, bruno = run(victim, at)
            if where:
                print(f"{victim:8} {where:42} {' and '.join(stuck) or '-':21}  {ana}  {bruno:5}")
```

```text
$ python3 step3.py
who dies when                                       stuck until C answers  Ana  Bruno
C        before question 1                          -                      500     50
C        before question 2                          shard 3                500     50
C        with all votes, no line yet                shard 3 and shard 7    500     50
C        with its line, before word to shard 3      shard 3 and shard 7    400    150
C        with its line, before word to shard 7      shard 7                400    150
shard 3  before its promise                         -                      500     50
shard 3  after its promise                          shard 3                500     50
shard 3  before the decision                        shard 3                400    150
shard 3  after the decision                         -                      400    150
shard 7  before its promise                         -                      500     50
shard 7  after its promise                          shard 7                500     50
shard 7  before the decision                        shard 7                400    150
shard 7  after the decision                         -                      400    150
```

The two `assert` lines are the point of the program: both or neither, no lock left over, and Ana's money has moved exactly if the register has the line. Look at the third and the fourth row. The shards are in the same state in both, and the result is the opposite. That's `BL-16` in two lines of output.

<a id="by-36"></a>
## `BY-36` Real Processes, Real Kill
<!-- Build Your Own | Step 4 | Three programs with their own files, and SIGKILL in the middle -->
Until now, dying was an exception in one program. Here are three processes, programs that the system runs side by side. They only know each other through messages, and their files are really flushed. A message goes through a **socket**, a kind of telephone line between two programs: one writes into it, the other one reads. `os.kill(..., SIGKILL)` asks the system to end C at once. The program gets no chance to say goodbye or to tidy up, like in a power cut.

```python
# Step 4: three real processes, real files, and a real kill. Everything talks through sockets in a
# temporary folder. Run: python3 step4.py            (C dies with all votes, before its line)
#                    or: python3 step4.py late       (C dies after its line, before it tells anybody)
import atexit, json, os, signal, socket, subprocess, sys, tempfile, time

def call(home, who, limit=2.0, **message):         # one question, one answer, or None
    try:
        with socket.socket(socket.AF_UNIX) as s:
            s.settimeout(limit)
            s.connect(f"{home}/{who}.sock")
            s.sendall(json.dumps(message).encode() + b"\n")
            return json.loads(s.makefile().readline())
    except (OSError, ValueError):
        return None                                # dead, silent or too late: from here they look the same

def write(path, entry):                            # first the disk, then the mouth
    with open(path, "a") as f:
        f.write(json.dumps(entry) + "\n")
        f.flush()
        os.fsync(f.fileno())

def read(path):
    return [json.loads(line) for line in open(path)] if os.path.exists(path) else []

def serve(home, who, answer, tick=lambda: None):   # one message after the other
    path = f"{home}/{who}.sock"
    if os.path.exists(path):
        os.remove(path)
    with socket.socket(socket.AF_UNIX) as s:
        s.bind(path)
        s.listen(50)
        s.settimeout(0.05)
        while os.getppid() == PARENT:              # ends with the program that started it
            tick()
            try:
                caller, _ = s.accept()
            except socket.timeout:
                continue
            with caller:
                try:
                    caller.settimeout(1)
                    reply = answer(json.loads(caller.makefile().readline()))
                    caller.sendall(json.dumps(reply).encode() + b"\n")
                except (OSError, ValueError, KeyError, TypeError, AttributeError):
                    pass                           # the caller is gone, or that wasn't a message

def shard(home, who, row, balance):
    log, rows, ready, over = f"{home}/{who}.log", {row: balance}, {}, set()
    for e in read(log):                            # after a crash: read the disk from the top
        if e["what"] == "prepared":
            ready[e["tx"]] = e
        else:
            e = {**ready.pop(e["tx"]), "what": e["what"]}
            over.add(e["tx"])
            rows[e["row"]] += e["change"] if e["what"] == "commit" else 0

    def finish(tx, word):
        if word in ("commit", "abort"):
            over.add(tx)
        if tx in ready and word in ("commit", "abort"):
            write(log, {"what": word, "tx": tx})
            e = ready.pop(tx)
            rows[e["row"]] += e["change"] if word == "commit" else 0
        return "done"

    def answer(m):
        locked = any(e["row"] == m.get("row") for e in ready.values())
        if m["do"] == "prepare":
            if m["tx"] in ready:                   # the same question again, or a second, different one
                e = ready[m["tx"]]
                return "yes" if (e["row"], e["change"]) == (m["row"], m["change"]) else "no"
            if m["tx"] in over:
                return "no"
            if locked or rows.get(m["row"], -1) + m["change"] < 0 or m["row"] not in rows:
                return "no"
            write(log, {"what": "prepared", "tx": m["tx"], "row": m["row"], "change": m["change"]})
            ready[m["tx"]] = m
            return "yes"
        if m["do"] == "finish":
            return finish(m["tx"], m["word"])
        if m["do"] == "pay":                       # an ordinary payment on this shard alone
            return "locked" if locked else "paid" if m["row"] in rows else "no such row"
        return {"rows": rows, "stuck": sorted(ready)}

    asked = [0.0]
    def tick():                                    # whoever has promised and hears nothing, asks
        if ready and time.monotonic() - asked[0] > 0.1:
            asked[0] = time.monotonic()
            for tx in list(ready):
                finish(tx, call(home, "C", 0.2, do="ask", tx=tx))
    serve(home, who, answer, tick)

def coordinator(home, die):
    register = f"{home}/C.register"
    committed = {e["tx"] for e in read(register)}

    def answer(m):
        if m["do"] == "ask":                       # one message at a time, so nobody is counting votes now
            return "commit" if m["tx"] in committed else "abort"
        if m["tx"] in committed:
            return "commit"                        # sent twice, done once
        work = m["work"]
        votes = [call(home, s, do="prepare", tx=m["tx"], row=r, change=c) for s, r, c in work]
        if die == "early":
            os.kill(os.getpid(), signal.SIGKILL)   # all votes are here, the line isn't written
        word = "commit" if votes == ["yes"] * len(work) else "abort"
        if word == "commit":
            write(register, {"tx": m["tx"]})
            committed.add(m["tx"])
        if die == "late":
            os.kill(os.getpid(), signal.SIGKILL)   # the line is written, nobody knows
        for s, _, _ in work:
            call(home, s, do="finish", tx=m["tx"], word=word)
        return word
    serve(home, "C", answer)

class Cluster:                                     # starts the three, and ends them
    def __init__(self):
        self.home, self.kids = tempfile.mkdtemp(prefix="2pc-"), {}
        atexit.register(self.stop)
        signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))

    def start(self, who, *more):
        self.kids[who] = subprocess.Popen([sys.executable, os.path.abspath(__file__), "child", str(os.getpid()), self.home, who, *more])
        while call(self.home, who, do="ask" if who == "C" else "look", tx="-") is None:
            time.sleep(0.01)

    def stop(self):
        for kid in self.kids.values():
            kid.kill()
            kid.wait()
        subprocess.run(["rm", "-r", self.home])

    def look(self):
        a, b = (call(self.home, s, do="look") for s in ("shard3", "shard7"))
        return f"Ana {a['rows']['Ana']}  Bruno {b['rows']['Bruno']}  stuck: {a['stuck'] + b['stuck'] or 'nobody'}"

    def settled(self):                             # wait for the state, not for a time
        while any(call(self.home, s, do="look")["stuck"] for s in ("shard3", "shard7")):
            time.sleep(0.02)

if __name__ == "__main__" and sys.argv[1:2] == ["child"]:
    PARENT, home, who = int(sys.argv[2]), sys.argv[3], sys.argv[4]
    coordinator(home, sys.argv[5]) if who == "C" else shard(home, who, sys.argv[5], int(sys.argv[6]))
elif __name__ == "__main__":
    die = "late" if sys.argv[1:] == ["late"] else "early"
    t1 = dict(do="transfer", tx="T1", work=[["shard3", "Ana", -100], ["shard7", "Bruno", 100]])
    k = Cluster()
    k.start("shard3", "Ana", "500")
    k.start("shard7", "Bruno", "50")
    k.start("C", die)
    print("before:              ", k.look())
    print("C's answer to T1:    ", call(k.home, "C", **t1))
    print("C is dead:           ", k.look())
    print("Ana pays for coffee: ", call(k.home, "shard3", do="pay", row="Ana"))
    k.kids["shard3"].kill()
    k.kids["shard3"].wait()
    k.start("shard3", "Ana", "500")
    print("shard 3 restarted:   ", k.look())
    k.start("C", "never")
    k.settled()
    print("C is back:           ", k.look())
    print("Ana pays for coffee: ", call(k.home, "shard3", do="pay", row="Ana"))
    print("T1 is sent once more:", call(k.home, "C", **t1), "", k.look())
    print("C's register:        ", read(f"{k.home}/C.register") or "empty")
```

```text
$ python3 step4.py
before:               Ana 500  Bruno 50  stuck: nobody
C's answer to T1:     None
C is dead:            Ana 500  Bruno 50  stuck: ['T1', 'T1']
Ana pays for coffee:  locked
shard 3 restarted:    Ana 500  Bruno 50  stuck: ['T1', 'T1']
C is back:            Ana 500  Bruno 50  stuck: nobody
Ana pays for coffee:  paid
T1 is sent once more: abort  Ana 500  Bruno 50  stuck: nobody
C's register:         empty
```

This is Paloma's Tuesday. C died with both votes, and the coffee finds a locked row. Killing shard 3 and starting it again doesn't free it. When C is back, the shards' next question gets its answer: there's no line, so abort. Now the same with C dying a moment later:

```text
$ python3 step4.py late
before:               Ana 500  Bruno 50  stuck: nobody
C's answer to T1:     None
C is dead:            Ana 500  Bruno 50  stuck: ['T1', 'T1']
Ana pays for coffee:  locked
shard 3 restarted:    Ana 500  Bruno 50  stuck: ['T1', 'T1']
C is back:            Ana 400  Bruno 150  stuck: nobody
Ana pays for coffee:  paid
T1 is sent once more: commit  Ana 400  Bruno 150  stuck: nobody
C's register:         [{'tx': 'T1'}]
```

Until "C is back", the output is the same, line for line. Then it goes the other way. The last question is the client's, who sends T1 once more: it gets the same answer as the register, and the balances stay.

- **Nothing is left behind.** The program ends its three children and deletes its folder when it's over, also if you stop it with Ctrl-C. And a child that notices that its parent is gone ends itself.
- **`tick`** is what a stuck shard does: it asks every 0.1 s. So C needn't remember on its own whom it still has to tell. That also covers a shard that was away when the word came.
- **C works on one message at a time.** So it never has to answer "wait": while it counts votes, it isn't listening. A real one counts many votes at once and needs the word from step 3.
- **On a Mac** `os.fsync` doesn't make the drive itself write (`fcntl.F_FULLFSYNC` does). For a killed process that makes no difference, for a power cut it does.

<a id="by-37"></a>
## `BY-37` Register in Three Copies
<!-- Build Your Own | Step 5 | A successor that doesn't have to wait for C -->
Zofia's three books. A copy keeps two things: the highest number that it has promised to follow, and the line with the number of its writer. The successor visits, reads, and writes again.

```python
# Step 5: a register in three copies. The line counts when two of three have it, and a successor can
# finish T1 while C is still lying on the floor. Run: python3 step5.py
from itertools import product

class Copy:                                        # one of the three registers
    def __init__(self):
        self.up, self.promised, self.line = True, 0, None       # line: (number of the writer, word)

    def write(self, number, word):
        if not self.up or number < self.promised:
            return False                           # closed, or somebody newer has been here
        self.promised, self.line = number, (number, word)
        return True

    def visit(self, number):                       # "from now on I'm in charge. What stands here?"
        if not self.up or number <= self.promised:
            return None
        self.promised = number
        return [self.line]                         # a list, because the line may be missing

def decide(copies, number, word):                  # True if two of three have written it
    return sum(copy.write(number, word) for copy in copies) >= 2

def succeed(copies, number):                       # the successor: read two, repeat what stands there
    found = [seen[0] for seen in (copy.visit(number) for copy in copies) if seen]
    if len(found) < 2:
        return None                                # with one copy alone nobody may decide
    lines = [line for line in found if line]
    word = max(lines)[1] if lines else "abort"     # no line in two of three: C can't have finished
    return word if decide(copies, number, word) else None

def play(reached, closed, late, closed_later):
    """C's line reaches some copies, then C falls silent. One copy is closed while the first successor
    works, perhaps another one while a second successor does. If `late`, C was only slow, and goes on."""
    copies = [Copy() for _ in range(3)]
    said = "commit" if sum(copy.write(0, "commit") for copy, r in zip(copies, reached) if r) >= 2 else None
    if closed is not None:
        copies[closed].up = False
    word = succeed(copies, 1)
    for copy in copies:
        copy.up = True
    if late:                                       # C wakes up and writes to the rest
        wrote = [copy.write(0, "commit") for copy, r in zip(copies, reached) if not r]
        said = "commit" if sum(reached) + sum(wrote) >= 2 else said
    if closed_later is not None:
        copies[closed_later].up = False
    return said, word, succeed(copies, 2)

if __name__ == "__main__":
    print("copies with C's line  C told the shards  the successor says")
    for n in range(4):
        seen = {play([i < n for i in range(3)], closed, False, None)[:2] for closed in (None, 0, 1, 2)}
        print(f"{n:20}  {'commit' if n >= 2 else 'nothing':17}  {' or '.join(sorted({w for _, w in seen}))}")
    runs = [play(*r) for r in product(product((True, False), repeat=3), (None, 0, 1, 2), (False, True), (None, 0, 1, 2))]
    split = sum(len({w for w in run if w}) > 1 for run in runs)
    print(f"{len(runs)} orders tried. Two different words: {split}. No word at all: {sum(None in run[1:] for run in runs)}")
    assert split == 0
```

```text
$ python3 step5.py
copies with C's line  C told the shards  the successor says
                   0  nothing            abort
                   1  nothing            abort or commit
                   2  commit             commit
                   3  commit             commit
256 orders tried. Two different words: 0. No word at all: 0
```

The second row is the one to think about. C's line had reached one book of three, so it didn't count, and C hadn't told anybody. If the successor happens to read that book, it finishes the job with "commit". If that book is the closed one, it decides "abort". Both are right, because nobody had heard anything yet. What must never happen is that the first successor says one thing and the second one another, and that's what the 256 orders check.

This is the core of Paxos, a method from 1998 by which several machines agree on one value even if some are silent. Here the value is one decision per transaction ([Paxos & Multi-Paxos](../../consensus/paxos-multi-paxos/README.md)). A real system lets [Raft](../../consensus/raft/README.md) keep the whole register as one log.

The other programs of this page print the tables of Levels 2 and 3: `timeline.py`, `costs.py`, `crash.py` and `state_file.py` run anywhere. `prepared.py`, `orphan.py`, `recipe.py` and `hot.py` need PostgreSQL and start a server of their own in a temporary folder.

<a id="by-38"></a>
## `BY-38` Break It
<!-- Build Your Own | Three ways | An early yes, an impatient shard and a lost register -->
Each of the three breaks one rule, and each time money appears or disappears without any error message.

```python
# Break it, in three ways. Run: python3 break1.py early       (shard 3 says yes before its line is on the disk, and crashes)
#                               python3 break1.py impatient   (shard 3 waits, gets tired of it and decides alone)
#                               python3 break1.py register    (C comes back with an empty register)
import sys
from step3 import SafeShard, SafeCoordinator

class EarlyShard(SafeShard):
    def prepare(self, tx, row, change):
        answer = super().prepare(tx, row, change)
        if answer == "yes" and self.name == "shard 3":
            self.log.pop()                         # "I'll write it down in a moment", then the power goes
            self.wake()
        return answer

def show(what):
    print(f"{what:34} Ana {s3.rows['Ana']}  Bruno {s7.rows['Bruno']:3}  together {s3.rows['Ana'] + s7.rows['Bruno']}")

how = sys.argv[1] if len(sys.argv) > 1 else "early"
if how not in ("early", "impatient", "register"):
    sys.exit("early, impatient or register?")
s3 = (EarlyShard if how == "early" else SafeShard)("shard 3", {"Ana": 500})
s7, c = SafeShard("shard 7", {"Bruno": 50}), SafeCoordinator()
work = [(s3, "Ana", -100), (s7, "Bruno", +100)]
if how == "early":
    print("C says:", c.transfer("T1", work))
else:
    for shard, row, change in work:
        shard.prepare("T1", row, change)
    c.register.append("T1")                        # C writes its line ...
    s7.finish("T1", "commit")                      # ... tells shard 7, and falls silent
    show("shard 3 has heard nothing yet:")
    if how == "impatient":
        s3.finish("T1", "abort")                   # "it surely hasn't happened"
    else:
        c = SafeCoordinator()                      # a new C, and nobody kept a copy of the register
    for tx in list(s3.ready):
        s3.finish(tx, c.ask(tx))
show("at the end:")
print("lost or made out of nothing:", s3.rows["Ana"] + s7.rows["Bruno"] - 550)
```

**The early yes.** Shard 3 answers before its promise is on the disk, and loses power. It comes back, knows nothing of T1, and answers C's "commit" politely with "done".

```text
$ python3 break1.py early
C says: commit
at the end:                        Ana 500  Bruno 150  together 650
lost or made out of nothing: 100
```

**The impatient shard.** Shard 3 waits, gets tired of it, and guesses. This is a heuristic decision.

```text
$ python3 break1.py impatient
shard 3 has heard nothing yet:     Ana 500  Bruno 150  together 650
at the end:                        Ana 500  Bruno 150  together 650
lost or made out of nothing: 100
```

**The lost register.** C comes back on a new machine with an empty register. "No line" now has two meanings, and presumed abort picks the wrong one.

```text
$ python3 break1.py register
shard 3 has heard nothing yet:     Ana 500  Bruno 150  together 650
at the end:                        Ana 500  Bruno 150  together 650
lost or made out of nothing: 100
```

The third one is the nastiest, because every program did what it should. That's why the register deserves better care than any other disk of the system: copies, and never an older backup in its place. If a register is really lost, C has to be told so. It must then answer "I don't know", not "abort", for everything older than its new beginning.

<a id="by-39"></a>
## `BY-39` Exercises
<!-- Build Your Own | Try it yourself | Four small changes, from easy to hard -->
**1. A shard that only reads.** T1 also asks shard 9 whether Bruno's account is open. How many messages and flushes does that cost if shard 9 is treated like everybody else, and how many if it may answer "read-only"? Work it out first, then build it.

<details><summary>Answer</summary>

Treated like the others: 4 × 3 = 12 messages and 2 × 3 + 1 = 7 flushes. With a read-only vote shard 9 gets one question, gives one answer and is left alone: 12 − 2 = 10 messages and 7 − 2 = 5 flushes.

```python
# Exercise 1: a shard that only reads. It checks that Bruno's account isn't closed, promises nothing and
# is never called again. Run: python3 ex1.py
from step2 import Shard, Coordinator

class CountingShard(Shard):
    calls = flushes = 0

    def prepare(self, tx, row, change):
        CountingShard.calls += 1
        if change == 0:                            # nothing to undo, nothing to redo
            return "read" if row in self.rows and row not in self.locks else "no"
        CountingShard.flushes += 1
        return super().prepare(tx, row, change)

    def finish(self, tx, word):
        CountingShard.calls += 1
        CountingShard.flushes += tx in self.ready
        return super().finish(tx, word)

class ShortCoordinator(Coordinator):
    def transfer(self, tx, work):
        votes = [(shard, shard.prepare(tx, row, change)) for shard, row, change in work]
        word = "abort" if any(vote == "no" for _, vote in votes) else "commit"
        bound = [shard for shard, vote in votes if vote == "yes"]
        if word == "commit" and bound:
            self.register.append(tx)
            CountingShard.flushes += 1
        for shard in bound:
            shard.finish(tx, word)
        return word

for note, change in (("writes a line of its own", 1), ("only reads", 0)):
    CountingShard.calls = CountingShard.flushes = 0
    s3, s7, s9 = CountingShard("3", {"Ana": 500}), CountingShard("7", {"Bruno": 50}), CountingShard("9", {"open": 1})
    word = ShortCoordinator().transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", 100), (s9, "open", change)])
    print(f"shard 9 {note:25} {word}, {2 * CountingShard.calls} messages, {CountingShard.flushes} flushes")
```

```text
$ python3 ex1.py
shard 9 writes a line of its own  commit, 12 messages, 7 flushes
shard 9 only reads                commit, 10 messages, 5 flushes
```

After its answer shard 9 protects nothing any more. Somebody may close Bruno's account before T1 commits. If that must not happen, shard 9 has to promise like the others.

</details>

**2. Two transfers in opposite directions.** Ana sends Bruno 100 and Bruno sends Ana 30, at the same moment, and a locked row now means "wait" instead of "no". Show that they get stuck. Then try a limit for waiting, and a fixed order of the shards.

<details><summary>Answer</summary>

```python
# Exercise 2: Ana sends Bruno 100, Bruno sends Ana 30, at the same moment. Each shard has promised its row
# to another transfer. What if the second question waits instead of hearing no? Run: python3 ex2.py
def play(first, second, patience):
    """Two transfers take their rows one after the other. A turn is one step of time."""
    want = {"T1": list(first), "T2": list(second)}
    holder, waits, log = {}, {"T1": 0, "T2": 0}, []
    for turn in range(1, 12):
        for tx in ("T1", "T2"):
            if not want[tx]:
                continue
            row = want[tx][0]
            if holder.get(row) in (None, tx):
                holder[row] = tx
                want[tx].pop(0)
                if not want[tx]:                   # it has both rows: commit, and let go
                    log.append(f"{tx} commits in turn {turn}")
                    holder = {r: t for r, t in holder.items() if t != tx}
            else:
                waits[tx] += 1
                if waits[tx] == (patience if tx == "T1" else patience + 2):     # not both at once
                    log.append(f"{tx} gives up in turn {turn}")
                    want[tx] = []
                    holder = {r: t for r, t in holder.items() if t != tx}
    return ", ".join(log) or "nobody ever finishes"

A, B = "Ana's row on shard 3", "Bruno's row on shard 7"
print("each its own row first, no limit:   ", play([A, B], [B, A], 99))
print("each its own row first, limit 3:    ", play([A, B], [B, A], 3))
print("both take shard 3 first, no limit:  ", play([A, B], [A, B], 99))
```

```text
$ python3 ex2.py
each its own row first, no limit:    nobody ever finishes
each its own row first, limit 3:     T1 gives up in turn 4, T2 commits in turn 4
both take shard 3 first, no limit:   T1 commits in turn 2, T2 commits in turn 3
```

With the limit, one of the two is thrown away and has to come again. With a fixed order nobody is: the second one waits at the first row, before it holds anything that the other one needs. The limits of T1 and T2 differ on purpose. If both gave up in the same turn and began again in the same turn, they could do that for ever.

</details>

**3. A reader in the wrong millisecond.** Add up both balances while T1 is under way. What does a reader see who doesn't care about promises? What does one see who waits at a promised row, but reads one shard after the other? And what helps?

<details><summary>Answer</summary>

```python
# Exercise 3: somebody adds up both accounts while T1 is under way. Run: python3 ex3.py
from step2 import Shard

def start():
    return Shard("shard 3", {"Ana": 500}), Shard("shard 7", {"Bruno": 50})

def show(who, a, b):
    print(f"{who:52} {a} + {b} = {a + b}")

s3, s7 = start()                                   # 1. looks at both between the two words
s3.prepare("T1", "Ana", -100), s7.prepare("T1", "Bruno", +100)
s3.finish("T1", "commit")
show("between the two words, ignores promises:", s3.rows["Ana"], s7.rows["Bruno"])
print(f"{'between the two words, waits at promised rows:':52} waits, shard 7 is still locked: {bool(s7.locks)}")

s3, s7 = start()                                   # 2. reads Ana, then T1 runs from start to end, then Bruno
a = s3.rows["Ana"]
s3.prepare("T1", "Ana", -100), s7.prepare("T1", "Bruno", +100)
s3.finish("T1", "commit"), s7.finish("T1", "commit")
assert not s7.locks                                # it has never met a promised row
show("one after the other, waits at promised rows:", a, s7.rows["Bruno"])

s3, s7 = start()                                   # 3. locks what it reads, until it has read everything
s3.locks["Ana"] = "reader"
a = s3.rows["Ana"]
vote = s3.prepare("T1", "Ana", -100)               # T1 has to come again later
s7.locks["Bruno"] = "reader"
show(f"one after the other, keeps its own locks (T1: {vote}):", a, s7.rows["Bruno"])
```

```text
$ python3 ex3.py
between the two words, ignores promises:             400 + 50 = 450
between the two words, waits at promised rows:       waits, shard 7 is still locked: True
one after the other, waits at promised rows:         500 + 150 = 650
one after the other, keeps its own locks (T1: no):   500 + 50 = 550
```

The first reader sees 450. One who waits at promised rows is safe from that, and then sees 650: it had read Ana before T1 began, and Bruno after T1 was over. Only the third one is always right. It keeps its own locks until it has read everything, so T1 gets a no and has to come again. And if C dies at the wrong moment, a reader like that waits too.

</details>

**4. Ask each other.** C is dead. Let a stuck shard ask the other one. In which of C's possible deaths does that end the waiting?

<details><summary>Answer</summary>

```python
# Exercise 4: C is dead, and the shards may ask each other. When does that help? Run: python3 ex4.py
from step3 import SafeShard, SafeCoordinator, Crash, Dead

def state(shard):
    if shard.ready:
        return "has promised"
    return "has the word " + shard.log[-1][0] if shard.log else "hasn't voted"

def ask_the_other(other):                          # None: it doesn't know either
    if other.ready:
        return None
    if not other.log:
        other.log.append(("abort", "T1"))          # it writes its no first ...
        other.over.add("T1")                       # ... and refuses the question from now on
        return "abort"
    return other.log[-1][0]

print(f"{'C dies':40} {'shard 3':20} {'shard 7':20} asking each other")
for at in range(2, 6):
    crash = SafeShard.crash = SafeCoordinator.crash = Crash("C", at)
    s3, s7 = SafeShard("shard 3", {"Ana": 500}), SafeShard("shard 7", {"Bruno": 50})
    try:
        SafeCoordinator().transfer("T1", [(s3, "Ana", -100), (s7, "Bruno", +100)])
    except Dead:
        pass
    was, new = f"{state(s3):20} {state(s7):20}", not s7.log
    words = [ask_the_other(other) for one, other in ((s3, s7), (s7, s3)) if one.ready]
    print(f"{crash.where:40} {was} {'ends it: ' + words[0] if words[0] else 'nobody knows'}")
    if new:
        late = s7.prepare("T1", "Bruno", +100)     # C's question arrives after all
        s7.wake()                                  # and once more after a crash of shard 7
        late = late, s7.prepare("T1", "Bruno", +100)
        assert late == ("no", "no")
        print(f"{'':40} C's late question to shard 7: {late[0]}, and after a restart: {late[1]}")
```

```text
$ python3 ex4.py
C dies                                   shard 3              shard 7              asking each other
before question 2                        has promised         hasn't voted         ends it: abort
                                         C's late question to shard 7: no, and after a restart: no
with all votes, no line yet              has promised         has promised         nobody knows
with its line, before word to shard 3    has promised         has promised         nobody knows
with its line, before word to shard 7    has the word commit  has promised         ends it: commit
```

It helps in the first and the last row, and not in the two in the middle, where both have promised. Two lines matter: the other shard writes its no **before** it answers, and from then on it refuses the question about T1, also after a restart. Leave them out, and C's late question could still get a yes from it, after shard 3 has already aborted.

</details>

# Reference
The wrong sentences, the sums, the words and the sources of this page.

<a id="rf-40"></a>
## `RF-40` What People Get Wrong
<!-- Reference | Look it up | Sentences that sound right, and what's true -->
| What people say | What's true |
|---|---|
| "If both have voted yes, it's committed." | It's committed when C's line is on the disk. C may have decided to abort, because one of the votes came too late for it |
| "A prepared transaction can be rolled back after a time limit." | Not by the participant alone. It could be the only one to do so |
| "Restart the database, that frees the locks." | It doesn't, and it mustn't. The promise is read from the log and the rows are locked again |
| "2PC is a consensus protocol." | It needs a yes from everybody, and one missing machine stops it. Consensus goes on with a majority. The two are combined: 2PC across groups, consensus inside each |
| "Three-phase commit solves the blocking." | Only if the network never breaks. With a cut it can commit on one side and abort on the other |
| "2PC makes reads across shards consistent." | It makes the *end* all or nothing. In between, a reader can see one half |
| "Nobody uses 2PC any more." | Spanner, CockroachDB, MongoDB, DynamoDB and Kafka all run a form of it, with a register that has copies |
| "It's slow because of the network." | Inside one city the three flushes in a row weigh more: 5.97 of 6.57 ms per hot row |
| "An unused prepared transaction does no harm." | It stops the cleaning of its whole database, and in the end all writing |
| "2PC and two-phase locking are the same." | [Two-phase locking](../../../data-storage/isolation-locking/two-phase-locking/README.md) says when *one* database takes and frees its locks. 2PC says how several of them commit. They're often used together |

<a id="rf-41"></a>
## `RF-41` Formulas
<!-- Reference |  | The sums of this page in one place -->
| What | Formula | For T1 |
|---|---|---:|
| Messages for n shards that write | 4n | 8 |
| Flushes | 2n + 1 | 5 |
| Time until the commit | 2 ways + 2 flushes | 2.4 ms |
| Time until everybody is done | 4 ways + 3 flushes | 3.9 ms |
| A row is locked | 2 ways + 3 flushes | 3.3 ms |
| A shard is in doubt | 2 ways + 1 flush | 1.5 ms |
| Changes a second on one row | 1 / mean time that it's locked | 152 |
| All machines are up | a^(n + 1), if they fail independently | 99.70 % |
| A pool of P connections is full | (P − requests × duration) / waiting requests a second | 2.4 s |
| Share of time that a row is in doubt | rate × mean time in doubt | 13 % |

<a id="rf-42"></a>
## `RF-42` Glossary
<!-- Reference |  | Every term with its picture from the scene -->
| Term | Meaning | In the scene |
|---|---|---|
| Atomic commit | all participants commit, or all abort | sold, or not sold |
| Commit point | the moment C's line is flushed | 10:24 |
| Cooperative termination | stuck participants ask each other | comparing phones in front of the door |
| Coordinator, transaction manager | asks, decides, tells | Umberto |
| Heuristic decision | a guess by a participant | the locksmith |
| In doubt | voted yes, decision unknown | noon on Tuesday |
| Orphan | a promise whose coordinator will never come back | a key safe that nobody remembers |
| Participant, resource manager | holds a part of the change | Paloma, Quentin |
| Prepared | the promise is on the disk | key locked away, promise signed |
| Presumed abort | no line means abort | Zofia finds nothing for file 1 |
| Read-only vote | "I've nothing to change, leave me out" | a neighbor who was only asked for the address |
| Replicated coordinator | the register has copies, two of three decide | three towns |
| Wraparound | PostgreSQL's 32-bit transaction numbers come round again | |

<a id="rf-43"></a>
## `RF-43` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Jim Gray, "The Transaction Concept: Virtues and Limitations", Tandem TR 81.3, 1981 (escrow officer and wedding), and "Notes on Data Base Operating Systems", 1978 (the protocol) [link](https://jimgray.azurewebsites.net/papers/thetransactionconcept.pdf), [link](https://jimgray.azurewebsites.net/papers/dbos.pdf) | `read` |
| <a id="r2"></a>2 | Bernstein, Hadzilacos, Goodman, "Concurrency Control and Recovery in Database Systems", chapter 7, 1987 [link](https://www.microsoft.com/en-us/research/uploads/prod/2016/05/chapter7.pdf) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 Documentation, PREPARE TRANSACTION [link](https://www.postgresql.org/docs/17/sql-prepare-transaction.html) | `read` |
| <a id="r4"></a>4 | Mohan, Lindsay, Obermarck, "Transaction Management in the R* Distributed Database Management System", ACM TODS 11(4), 1986 [link](https://www.cs.cmu.edu/~15721-f24/papers/2PC.pdf) | `read` |
| <a id="r5"></a>5 | MariaDB Documentation, XA Transactions, opened December 30, 2026 [link](https://mariadb.com/kb/en/xa-transactions/) | `read` |
| <a id="r6"></a>6 | Pat Helland, "Life beyond Distributed Transactions: an Apostate's Opinion", CIDR 2007 [link](https://www.ics.uci.edu/~cs223/papers/cidr07p15.pdf) | `read` |
| <a id="r7"></a>7 | Corbett et al., "Spanner: Google's Globally-Distributed Database", OSDI 2012, table 4 and section 2.3 [link](https://research.google.com/archive/spanner-osdi2012.pdf) | `read` |
| <a id="r8"></a>8 | MySQL 8.0 Reference Manual, Restrictions on XA Transactions [link](https://docs.oracle.com/cd/E17952_01/mysql-8.0-en/xa-restrictions.html) | `read` |
| <a id="r9"></a>9 | PostgreSQL 17.10, twophase.c: life of the state file, its format, FinishPreparedTransaction [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/access/transam/twophase.c) | `read` |
| <a id="r10"></a>10 | PostgreSQL 17.10, xact.h (xl_xact_prepare) and lock.h (kinds of locks) [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/access/xact.h), [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/storage/lock.h) | `read` |
| <a id="r11"></a>11 | X/Open CAE Specification, "Distributed Transaction Processing: The XA Specification", 1991, sections 2.3 and 4 [link](https://pubs.opengroup.org/onlinepubs/009680699/toc.pdf) | `read` |
| <a id="r12"></a>12 | Microsoft Learn, SQL Server: in-doubt xact resolution [link](https://learn.microsoft.com/en-us/sql/database-engine/configure-windows/in-doubt-xact-resolution-server-configuration-option) | `read` |
| <a id="r13"></a>13 | Dale Skeen, "Nonblocking Commit Protocols", SIGMOD 1981 [link](https://www.cs.cornell.edu/courses/cs614/2004sp/papers/Ske81.pdf) | `read` |
| <a id="r14"></a>14 | Gray, Lamport, "Consensus on Transaction Commit", MSR-TR-2003-96, 2004 [link](https://arxiv.org/pdf/cs/0408036) | `read` |
| <a id="r15"></a>15 | Cockroach Labs, "Parallel Commits: An atomic commit protocol for globally distributed transactions", 2019 [link](https://www.cockroachlabs.com/blog/parallel-commits/) | `read` |
| <a id="r16"></a>16 | CockroachDB v26.4 Docs, Transaction Layer [link](https://www.cockroachlabs.com/docs/v26.4/architecture/transaction-layer) | `read` |
| <a id="r17"></a>17 | Idziorek et al., "Distributed Transactions at Scale in Amazon DynamoDB", USENIX ATC 2023 [link](https://www.usenix.org/system/files/atc23-idziorek.pdf) | `read` |
| <a id="r18"></a>18 | MongoDB Manual, Transactions, opened December 30, 2026 [link](https://www.mongodb.com/docs/manual/core/transactions/) | `read` |
| <a id="r19"></a>19 | PostgreSQL 17 Documentation, Routine Vacuuming, preventing wraparound failures [link](https://www.postgresql.org/docs/17/routine-vacuuming.html) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17.10, vacuum.c: the warning and its hint [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/commands/vacuum.c) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17.10, procarray.c: whose rows an open transaction holds back [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/storage/ipc/procarray.c) | `read` |
| <a id="r22"></a>22 | pgsql-admin, "Oldest xmin is far in the past", June 30, 2012, whole thread [link](https://www.postgresql.org/message-id/flat/CAMgLkJNg4kncZ3NaTOryzeAPzqZ5oCmNKOaSfC%3D6dkUAwvSutw%40mail.gmail.com) | `read` |
| <a id="r23"></a>23 | Percona Server bug 1204353, "XA_PREPARED transaction rollbacked when client disconnect", 2013 [link](https://bugs.launchpad.net/percona-server/+bug/1204353) | `read` |
| <a id="r24"></a>24 | Apache Kafka, KIP-890: Transactions Server-Side Defense [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-890%3A+Transactions+Server-Side+Defense) | `read` |
| <a id="r25"></a>25 | Apache Kafka, KIP-664: Provide tooling to detect and abort hanging transactions [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-664%3A+Provide+tooling+to+detect+and+abort+hanging+transactions) | `read` |
| <a id="r26"></a>26 | Apache Kafka 4.4 Documentation, Transaction Protocol [link](https://kafka.apache.org/44/operations/transaction-protocol/) | `read` |
| <a id="r27"></a>27 | pgsql-admin, "Prepared Transactions", October 8, 2010 [link](https://www.postgresql.org/message-id/AANLkTi%3DjMZW0hDZjqr9y2WbeQxWwq1a4jradoy2g7NUa%40mail.gmail.com) | `read` |
| <a id="r28"></a>28 | Oracle Database 19c, Administrator's Guide, Distributed Transactions Concepts [link](https://docs.oracle.com/en/database/oracle/oracle-database/19/admin/distributed-transactions-concepts.html) | `read` |
| <a id="r29"></a>29 | Microsoft Learn, SQL Server: BEGIN DISTRIBUTED TRANSACTION [link](https://learn.microsoft.com/en-us/sql/t-sql/language-elements/begin-distributed-transaction-transact-sql) | `read` |
| <a id="r30"></a>30 | PostgreSQL 17 Documentation, System Information Functions, pg_blocking_pids [link](https://www.postgresql.org/docs/17/functions-info.html) | `read` |
| <a id="r31"></a>31 | MongoDB source, "Sessions and Transactions": two-phase commit, the coordinator's document, recovery after a step-up [link](https://raw.githubusercontent.com/mongodb/mongo/a9a70d05694b5539835d43c8e6ceb3a28ca8735b/src/mongo/db/s/README_sessions_and_transactions.md) | `read` |
