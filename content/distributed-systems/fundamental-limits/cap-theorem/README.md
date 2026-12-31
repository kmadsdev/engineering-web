<!-- AD-08.02 | deep | M -->
# CAP Theorem
`AD-08.02` [Distributed Systems](../../README.md) › Theory › Fundamental Limits · about 62 minutes

Two computers keep the same list, and the cable between them breaks. Now somebody asks one of them. It can answer from its own list and may be wrong, or it can refuse. The CAP theorem says that no program finds a third way. This page shows why, what the theorem doesn't say, and what good systems prepare before the cable breaks. After it you can say for each operation of a system what it should do when it's cut off, read the error that a database sends in that moment, and try out all the rules in a program of your own.

**Needs**: nothing for Level 1. For Level 3, [Linearizability](../../consistency-models/linearizability/README.md) helps. **Leads to**: [PACELC](../pacelc/README.md), [Quorums (R + W > N)](../../replication-mechanics/quorums/README.md), [Eventual Consistency](../../base/eventual-consistency/README.md), [Raft](../../consensus/raft/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Torn Cable</a></td><td>Why Tadeo has two sentences, and neither is good</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Forty-Two Tickets</a></td><td>What each sentence has cost by Saturday</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Agreed Before the Storm</a></td><td>A third office, a seat of his own, and Monday's boat</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Ferry to Computer</a></td><td>The same choice in every system that keeps copies</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Making the Choice -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Making the Choice</h3>
    <h8>Rules for a cut</h8></td>
    <td nowrap><code>CH-05</code></td><td><a href="#ch-05">C, A and P in Exact Words</a></td><td>What the three letters mean in the proof, and what they don't</td></tr>
    <tr><td nowrap><code>CH-06</code></td><td><a href="#ch-06">Majority (CP)</a></td><td>One side goes on, and the other knows that it has to stop</td></tr>
    <tr><td nowrap><code>CH-07</code></td><td><a href="#ch-07">Always Answer (AP)</a></td><td>Both sides go on, and somebody has to clean up</td></tr>
    <tr><td nowrap><code>CH-08</code></td><td><a href="#ch-08">Held Seats (Escrow)</a></td><td>Answer alone, but only up to a number that was agreed on</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Choice per Operation</a></td><td>One system, five operations, three different rules</td></tr>
    <tr><td nowrap><code>CH-10</code></td><td><a href="#ch-10">etcd, Cassandra, MongoDB & PostgreSQL</a></td><td>What the cut-off side of four databases does, and where to set it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Proof -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Proof</h3>
    <h8>Why there's no third way</h8></td>
    <td nowrap><code>PR-11</code></td><td><a href="#pr-11">Gilbert-Lynch Proof</a></td><td>Two worlds that look the same from the island</td></tr>
    <tr><td nowrap><code>PR-12</code></td><td><a href="#pr-12">Slow Lines & Timeouts</a></td><td>Why a slow message forces the same choice as a lost one</td></tr>
    <!-- Inside the Cut -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Inside the Cut</h3>
    <h8>From the first silent second to the repair</h8></td>
    <td nowrap><code>CU-13</code></td><td><a href="#cu-13">43 Seconds, Copy by Copy</a></td><td>Who answers what on both sides, and what each copy holds</td></tr>
    <tr><td nowrap><code>CU-14</code></td><td><a href="#cu-14">Old Answers & Lost Bookings</a></td><td>What the same 8,600 requests get under four rules</td></tr>
    <tr><td nowrap><code>CU-15</code></td><td><a href="#cu-15">Unavailable on the Wire</a></td><td>64 bytes that say no, and 81 that say perhaps</td></tr>
    <tr><td nowrap><code>CU-16</code></td><td><a href="#cu-16">Merging Two Histories</a></td><td>The merge that loses two sales without an error</td></tr>
    <tr><td nowrap><code>CU-17</code></td><td><a href="#cu-17">Systems with Neither C nor A</a></td><td>Why the labels CP and AP fit so few real databases</td></tr>
    <tr><td nowrap><code>CU-18</code></td><td><a href="#cu-18">CAP Availability vs Uptime</a></td><td>How Spanner chooses C and still hardly ever fails</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two cuts, from their own reports</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Municipal Credit Union, 2001</a></td><td>A bank that chose to answer, with a limit per day</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">Cloudflare, 2020</a></td><td>Six minutes of a half-broken switch, and six and a half hours of repair</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-21</code></td><td><a href="#by-21">From Proof to Held Seats</a></td><td>Six rules that all fail, and three ways to live with that</td></tr>
    <tr><td nowrap><code>BY-22</code></td><td><a href="#by-22">Break It</a></td><td>One seat alone, per day</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>A coin, an even split, a better rule, and a second way around</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A small ferry, two ticket offices and a storm. No computer needed.

<a id="id-01"></a>
## `ID-01` The Torn Cable
<!-- The Idea | A scene | Why Tadeo has two sentences, and neither is good -->
A small ferry sails to an island every Sunday. It has 40 seats, and two offices sell them: Maren's in the harbor on the mainland, and Tadeo's on the island. Each keeps a list. Before one of them hands over a ticket, they call the other office, name the seat, and wait until it's written down there too. So the two lists always say the same.

![A low stone building with a slate roof beside a road. A blue sign on the wall says Ticket Office](./figures/ticket-office.jpg)
*Figure 1: A real one: the ticket office in Penzance for the ships to the Isles of Scilly. Photo: Jowaninpensans, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Penzance_-_Ticket_Office_%28May_2020%29.jpg). Scaled down.*

On Thursday at noon a storm tears the telephone cable. By then 37 seats are sold. At five o'clock Mrs. Olufsen stands at Tadeo's counter. She'd like a seat for Sunday.

![Four pictures. Maren calls Tadeo before she sells seat 37. On Thursday at noon the cable tears. At five Mrs. Olufsen wants a seat, and Tadeo could sell her one, but perhaps Maren has sold the last three. Or he sells nothing until the line works, and perhaps three seats stay empty](./figures/cable.svg)
*Figure 2: Tadeo knows what his list says. He doesn't know what Maren has done since noon.*

He has two sentences to choose from.

- **"Here's your ticket."** His list says that three seats are free. But perhaps Maren has sold them since noon, and then two people will hold a ticket for the same seat.
- **"I can't sell anything until the line works again."** That's never wrong. But perhaps all three seats are free, and he sends Mrs. Olufsen home for nothing.

There's no third sentence that always works. "Perhaps you have a seat" is only the second one in a friendlier voice: she still doesn't know whether she'll travel. And Tadeo can't find out which of the two is right today, because to find out he'd need the line.

<a id="id-02"></a>
## `ID-02` Forty-Two Tickets
<!-- The Idea |  | What each sentence has cost by Saturday -->
The cable is mended on Saturday at seven in the morning, 43 hours after it tore. In that time five people wanted a seat: a fisherman, a teacher and a nurse at Maren's, Mrs. Olufsen and a cyclist at Tadeo's.

**If both offices refuse**, all five go home. The ferry has 37 passengers so far and three empty seats. Nobody was told anything wrong. Note that Maren has to refuse too. She knows no more about Tadeo than he knows about her.

**If both offices sell on**, everybody gets a ticket, and on Saturday the two lists lie side by side.

![Maren's list holds 37 from before, a fisherman, a teacher and a nurse, and says 40 sold, full. Tadeo's holds 37 from before, Mrs. Olufsen and a cyclist, and says 39 sold, one free. Together that's 42 tickets for 40 seats](./figures/lists.svg)
*Figure 3: Each list is in order. Only the two together show that something went wrong.*

37 + 3 + 2 = 42 tickets for 40 seats. Neither office made a mistake. Each sold only seats that were free on its own list.

**That's the whole theorem**: while the copies can't hear each other, an answer comes from what this side knows, or it doesn't come. It's often told as "consistency, availability, tolerance of broken lines: pick two of three". The three words give it its name, **CAP**: **c**onsistency means that all lists act like one, **a**vailability that everybody gets a real answer, and **p**artition tolerance that the system has to live with broken lines. But nobody picks the storm. It comes, and then there's one choice left, between a sure answer and any answer at all.

<a id="id-03"></a>
## `ID-03` Agreed Before the Storm
<!-- The Idea |  | A third office, a seat of his own, and Monday's boat -->
The theorem can't be beaten. But the damage can be made small, and nearly all of that is done while the line still works.

![Three pictures. Maren and Signe are two of three and go on selling. Tadeo sells Mrs. Olufsen the one seat that he holds. After selling 42 tickets, Maren offers the cyclist and the nurse Monday's boat and a voucher](./figures/cures.svg)
*Figure 4: Three ways to live with the storm. The first two are agreed on before it comes.*

- **A third office.** Signe sells tickets in the post office on the mainland, and her cable to Maren holds. The three have a rule: only an office that can talk to more than half of all offices, itself included, may sell. Maren and Signe are two of three, so they go on, and the fisherman, the teacher and the nurse get their seats. Tadeo is one of three, so he waits. He doesn't have to know what the others do. It's enough that he can count to one. Forty tickets, no mistake, and Mrs. Olufsen and the cyclist are sent away.
- **A seat of his own.** Two offices, and an agreement: one of the free seats belongs to Tadeo, one to Maren. Each may sell their own seat without a call. For every other seat they have to call. In the storm Tadeo sells his to Mrs. Olufsen, and Maren sells hers to the fisherman. 39 tickets, and it can never be too many. The price: the teacher, the cyclist and the nurse are refused, although one seat stays empty.
- **Put it right afterwards.** Both sell on. On Saturday they lay the lists side by side, count 42, and the two who bought last, the cyclist and the nurse, get Monday's boat and a voucher. That's a real answer too, if an apology costs less than an empty seat. It only works if each list says who bought and when. A list that says just "39" and one that says "40" can't be put together.

And not every question needs the line. "When does the boat leave on Sunday?" Tadeo reads that from an old sheet on the wall. It hardly ever changes, so he answers, and says what day the sheet is from.

<a id="id-04"></a>
## `ID-04` From Ferry to Computer
<!-- The Idea |  | The same choice in every system that keeps copies -->
You buy a seat for a concert on your phone. Behind the page stands not one computer but several, in different buildings, and each has a copy of the list of free seats. If one breaks, the others go on. Before a seat is sold, they agree on it among each other. Now a digger cuts the cable between two buildings. Both halves are healthy, both get customers, and neither hears the other. Each computer has to do what Tadeo has to do: answer from its own list, or say "try again later".

What it does was decided long before, by the people who built it, or by a setting that nobody ever looked at.

| Word | At the ferry | In plain words |
|---|---|---|
| **Copy** | Maren's list, Tadeo's list | the same information, kept on several computers |
| **Cut** | the torn cable | some computers can't hear some others, though all of them work |
| **Consistency** | both lists always act like one | whoever asks, wherever they ask, gets the newest confirmed state |
| **Availability** | every customer gets a real answer | no working computer refuses or keeps silent |
| **Majority** | two of three offices | more than half. There can't be two of them at once |
| **Held seat** | the one seat that's Tadeo's alone | a small amount that one side may give away without asking |
| **Making good** | Monday's boat and a voucher | a mistake is found afterwards and repaired |

**Where the picture stops being true.** Tadeo sees the storm, so he knows why nobody answers. A computer only notices silence. A torn cable, a crashed partner and one that's merely slow all look the same to it, and it has to choose without knowing which it is. Tadeo could also send somebody over in a boat. A computer has no other way than its lines. And five customers in 43 hours is a quiet office: a busy shop has that many in the blink of an eye.

**Where you've met it.** You write a note on your phone on a plane and another on your laptop, and later the app shows two versions of it: both devices went on without the line. Or the opposite, an app that shows only "No connection" and won't let you do anything, though what you wanted was already on the phone. Two teams, two answers to Tadeo's question.

**In one breath**: when copies of the same information can't talk to each other, each one must either answer from what it knows and risk being wrong, or refuse. Nobody can build a way around that. But you can agree beforehand who may go on, how much each may give away alone, and how a mistake is put right.

What does that look like with real servers, and how does a program know that it's on the wrong side?

# Level 2: How it works
The ferry company grows. It now runs a thousand crossings, and 200 requests arrive every second instead of five in 43 hours. One hour in the storm becomes one second, so the line is broken for 43 seconds.

These words are needed:

- A **server** is a computer that answers requests from others. Whoever sends a **request**, such as an app or a web page, is a **client**.
- A **read** asks for something ("how many seats are free?"), a **write** changes something ("sell one").
- A **replica** is a server with a copy of the data. A group of replicas that keeps the same data is a **cluster**.
- A **zone** is a building, or a group of buildings, with its own power and its own network. One zone may fail without the others.
- A **partition** is what Level 1 called a cut: messages between some replicas get lost.
- A **timeout** is the time after which somebody stops waiting for an answer.
- A **round trip** is the way of a message to another server and of its answer back. Between two zones of one city it takes well under a thousandth of a second.
- A **leader**, also called **primary**, is the replica through which all writes go, in systems that have one. The others copy from it, and are called **standbys** or followers. If the leader is lost, a standby can be **promoted**: it becomes the new leader. When the replicas vote on that among themselves, it's an **election**.
- A **commit** is the moment in which a write is final and may be confirmed.

![Three zones. Harbor holds S1 and S2 and is Maren's, the post office holds S5 and is Signe's. Together they're three of five, a majority. The island holds S3 and S4 and is Tadeo's. The line to it is broken](./figures/system.svg)
*Figure 5: Five replicas in three zones. The offices have become zones, and each of the five servers has the whole list.*

A write on a day without a storm, if the cluster keeps one truth:

1. The client sends "sell a seat on Sunday's crossing" to any server.
2. That server passes it to the leader. The leader takes the sales one after the other, so two clients never get the same seat, and sends each one to all replicas.
3. Each replica stores it and says so.
4. When three of five have stored it, the leader included, the client gets its confirmation. The other two follow a moment later.
5. A read goes to the leader as well, which first asks a majority whether it still is the leader.

Why three? Any three of five share at least one server with any other three. So whoever becomes leader later, and asks three for their vote, meets one that knows the last confirmed sale.

Now the line to the island breaks. In the harbor and the post office the way stays the same. On the island step 2 fails, because the leader can't be reached. What a replica does then is this:

```mermaid
flowchart TB
    A["request arrives at a replica"] --> B{"do I hear a majority<br/>within the timeout?"}
    B -->|yes| C["answer: newest state"]
    B -->|no| D{"what did we agree on<br/>for this operation?"}
    D -->|"one truth"| E["error, or wait"]
    D -->|"always answer"| F["answer from my copy,<br/>merge and repair later"]
    D -->|"held seats"| G["answer while my own<br/>share lasts, then error"]
```
*Figure 6: The theorem is the lower diamond. By the time a request gets there, one of the three boxes below has to be chosen, and all three have a price.*

## Reference cluster
| Parameter | Value | Origin |
|---|---|---|
| Replicas | S1 to S5 in 3 zones: harbor S1, S2, post office S5, island S3, S4 | set |
| Majority | 3 of 5 | calc |
| Leader, in a store that keeps one truth | S1, in the harbor | set |
| Round trip between zones | 0.6 ms | set |
| The line to the island is broken | 43 s, as long as GitHub's data center was cut off in October 2018 [[20]](#r20) | set |
| Crossings | 1,000 with 40 seats each | set |
| Requests | 200/s, of which 1 in 10 books a seat and the rest ask how many are free | set |
| Arriving on the island | 40 % | set |
| Sunday's crossing | 3 seats free, gets 1 % of all requests | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ch-05"></a>
## `CH-05` C, A and P in Exact Words
<!-- Making the Choice | Rules for a cut | What the three letters mean in the proof, and what they don't -->
Everyday words made this theorem famous, and misunderstood. The proof of 2002 by Seth Gilbert and Nancy Lynch uses them in a narrow sense. [[1]](#r1)

| Letter | In the theorem | What it isn't |
|---|---|---|
| **C**, consistency | The copies behave like one single list. Once a write is confirmed, every later read sees it, wherever it asks. The exact name is [linearizability](../../consistency-models/linearizability/README.md) | The C in ACID, four letters for what a database promises about a group of changes that belong together. That one means that the rules of the data hold, such as "no balance below zero" |
| **A**, availability | Every request that reaches a server which hasn't failed gets a response in the end. There's no limit for how long that takes | Uptime. "99.99 % available" is measured over a year. The A is a promise about every single request |
| **P**, partition tolerance | The network may lose any number of messages between servers | A feature that one can order. It describes what the world may do to you |

So the theorem reads: **in a network that may lose messages, no program can give a copy that's always the newest and also answer every request**.

What about a "CA system", which gives up the P? Take one that was built as if lines never broke. When one does break, it either refuses, or it answers and may be wrong, or it does something that nobody planned. "CA" means that the choice wasn't looked at. A single server without any copies has no line to lose, and the theorem doesn't speak about it. But if that server is cut off from its clients, they get no answer either.

And one is not entitled to two letters. Many systems have only one, or none ([Systems with Neither C nor A](#cu-17)).
Sources: [[1]](#r1)[[4]](#r4)[[19]](#r19)

<a id="ch-06"></a>
## `CH-06` Majority (CP)
<!-- Making the Choice |  | One side goes on, and the other knows that it has to stop -->
Maren and Signe go on, Tadeo waits. The rule "only with more than half" works because two groups that each hold more than half of the offices would have to share one, and that office would hear both. So there's at most one side that may go on, and nobody has to agree on which one after the line has broken. Systems that act like this are called **CP**: they keep the C when the P comes.

What happens with our five replicas in the 43 seconds:

- **Harbor and post office** have three of five. The leader S1 is among them, so they sell and answer as before. If it had been on the island, these three would first have to elect a new one ([Level 3](#cu-13)).
- **The island** has two of five. S3 and S4 are healthy, hold nearly all the data, and still have to refuse. In the sense of the theorem the system isn't available.

Reads need the majority as well. If S3 answered "three seats free" from its own copy, the write rule would hold and the answer would still be wrong.

**How bad is that?** Less than the word "unavailable" sounds. If such a cut comes once a month and 40 % of the requests arrive on the island, then 43 s × 40 % = 17.2 s of 30 days are lost, 17.2 / 2,592,000 = 0.0007 %. So 99.9993 % of all requests are still served (**calc**). And often it's only the line between the servers that's broken: a client that can also reach the harbor asks there, and loses the time of one failed try.

**Where it loses**:

| The cluster is cut into | Goes on | Refuses |
|---|---|---|
| 3 + 2 | the three | the two |
| 2 + 2 + 1, all three zones alone | nobody | all five |
| 2 + 2, a cluster of four | nobody | all four |
| 3 dead, 2 healthy | nobody | the two, however healthy they are |

- With an even split nobody has more than half. That's why clusters have three or five members, and why the third zone is worth its price even if it holds only one server.
- Each write costs a round trip to another zone, also on the 364 days without a storm. What to choose on those days is the subject of [PACELC](../pacelc/README.md), the continuation of this theorem.

How the replicas elect a leader, and what the old one does when it's cut off, is in [Raft](../../consensus/raft/README.md), the best-known method for it. How to size the group is in [Quorums](../../replication-mechanics/quorums/README.md).
Sources: [[2]](#r2)[[6]](#r6)

<a id="ch-07"></a>
## `CH-07` Always Answer (AP)
<!-- Making the Choice |  | Both sides go on, and somebody has to clean up -->
Both offices sell on. Systems that act like this are called **AP**: each replica that's alive answers from what it has. Nobody waits. The price comes in two parts.

| When | What goes wrong | Example |
|---|---|---|
| During the cut | old answers | the island says "three free" after the harbor has sold one |
| After it | two histories | 40 on one list, 39 on the other, 42 tickets in all. They have to become one list again: the **merge** |

Three things have to be there before the first storm:

1. **Write down what happened, not what came out.** "Ticket for Mrs. Olufsen, hour 5" can be put together with any other ticket. "39 sold" can't. The database merges without being asked, and with the wrong form of data it merges sales away, without an error ([Merging Two Histories](#cu-16)).
2. **Know the rule that may break.** Here it's "at most 40 tickets". After the merge a program has to check it, because no single sale has broken it.
3. **Have a way to make good.** Monday's boat, a refund, a letter. If there's none, as with the last dose of a medicine, don't choose this.

**Where it loses**: with everything that must exist only once. Two people pick the user name "tadeo" on two sides, both get it, and later one of them has to lose a name that they already gave to their friends.

How such systems live from day to day is in [Eventual Consistency](../../base/eventual-consistency/README.md).
Sources: [[3]](#r3)[[14]](#r14)

<a id="ch-08"></a>
## `CH-08` Held Seats (Escrow)
<!-- Making the Choice |  | Answer alone, but only up to a number that was agreed on -->
Tadeo has a seat of his own. Between "refuse everything" and "sell everything" lies a number: how much may each side give away without asking? In databases the idea is known as **escrow**, from the law, where a third party holds the money until a deal is done. [[21]](#r21)

The rule in three sentences: Every free seat belongs to one side or to nobody. A side may sell its own seats without a call. Everything that moves a seat from one owner to another needs the line.

Because each seat has only one owner, the sum can't go wrong, no matter how long the storm lasts. The size of the share is what one tunes:

| Rule for the 1,000 crossings | Seats booked in 43 s | Too many |
|---|---:|---:|
| Always answer | 834 | 2.3 on Sunday's crossing, 4.4 on all others |
| Each side holds half of the free seats | 804 | 0 |
| Each side holds 1 seat | 656 | 0 |
| Only the majority sells | 501 | 0 |

Simulated by `cut.py`, mean of 50 runs. Half of the free seats each books nearly as much as "always answer", and never one too many.

**The catch**: the shares must be handed out while the line works. An office that works out its share only when the line breaks starts from a list that may already differ from the other one, because a call was under way.

Two rules keep the sum right on real servers. A share has **one** server that gives it away. If S3 and S4 both sold Tadeo's seat without asking each other, it would be sold twice. And that server writes the sale to its disk before it confirms it. If it forgot the sale in a restart, it would sell the seat again. When the line is back, both sides first exchange what they've sold, and only then hand out new shares.

**Where it loses**:

- It protects the sum, not the answer to "how many are free?". That one is still old.
- A share can lie on the wrong side. Tadeo's seat stays empty while Maren sends people away.
- It works for things that can be counted and shared out: seats, money, stock. A user name can't be split.
- It must be a real share, taken from what's free. A rule like "each side may give away up to $200 without looking" is something else: a **limited risk**. It says how far a side may break the rule, not that the rule holds. That can be good business, if the limit counts for the whole cut. Per day it grows with the days, as [a bank in New York](#rc-19) found out.

<a id="ch-09"></a>
## `CH-09` Choice per Operation
<!-- Making the Choice |  | One system, five operations, three different rules -->
Tadeo refuses to sell, and still reads out the timetable. "Is our system CP or AP?" is the wrong question, because one system can choose anew for each operation. [[3]](#r3)

| Operation | During the cut | Why |
|---|---|---|
| When does the boat leave? | Answer, with the date of the sheet | Changes twice a year. An old answer is nearly always right |
| How many seats are free? | Answer, as "3 free at 12:00" | It's a hint. The booking checks again |
| Book a seat | Own share first, then refuse | A wrong yes costs a voucher and a bad Sunday |
| Give a ticket back | Accept, and write down that it happened, as a line of its own | Whoever hears it later can still count it. But the seat may only be sold again by a side that knows of it |
| Register a user name | Only with a majority | Can't be shared out, and is hard to take back |

Three questions decide a row. What does a wrong yes cost? What does a "no, later" cost? And can the wrong yes be found and repaired? If nobody can answer the third, take the majority.

Say in the answer what it is. "3 free, as of 12:00" and "3 free" cost the same to send, and only the first is honest.

<a id="ch-10"></a>
## `CH-10` etcd, Cassandra, MongoDB & PostgreSQL
<!-- Making the Choice |  | What the cut-off side of four databases does, and where to set it -->
You rarely write such a rule yourself. You choose it with a database, the program that keeps the data, and often with one word in a request. Four well-known ones are compared here. The table shows what the side with fewer replicas does.

It uses three settings. In Cassandra each request says how many copies must answer: `ONE` is one, `QUORUM` is more than half. In MongoDB the same setting for writes is `w`: with `w: 1` the primary alone is enough, `w: "majority"` is more than half. And a write is **rolled back** if it's undone later, although it was confirmed.

| Database | A write on the small side | A read on the small side | Where it's set |
|---|---|---|---|
| **etcd** 3.6 | error or timeout | by default error or timeout. With `--consistency=s` the local copy answers, perhaps old | per request [[6]](#r6)[[7]](#r7)[[8]](#r8) |
| **Cassandra** 5.0, 5 copies | `ONE`: accepted. `QUORUM`: error | `ONE`: the local copy. `QUORUM`: error | per request. Its command line `cqlsh` starts with `ONE` [[9]](#r9)[[29]](#r29) |
| **MongoDB** | A primary there steps down when it sees only a minority, by default after about 10 s. Until then a write with `w: 1` is confirmed and later rolled back. With `w: "majority"`, the usual default, it isn't confirmed. After that, no writes | The setting for reads is called read concern. Its default `local` answers from the server's own copy, and may return data that's taken back later. `linearizable` waits for the majority, and only a primary answers it | per request [[15]](#r15)[[16]](#r16)[[17]](#r17) |
| **PostgreSQL** 17, one primary with standbys | The primary goes on alone, wherever it is: by default it waits for no standby. With `synchronous_standby_names` set, a commit waits if fewer of the named standbys are on its side than it needs | A standby answers from its copy, perhaps old. It takes no writes | in the server's configuration, and per transaction with `synchronous_commit` [[18]](#r18) |

What that looks like (from the manuals, not run here):

```text
etcdctl get /ferry/sunday
etcdctl get /ferry/sunday --consistency=s

cqlsh> CONSISTENCY QUORUM;
cqlsh> SELECT sold FROM crossings WHERE day = 'sunday';
cqlsh> UPDATE crossings SET sold = 38 WHERE day = 'sunday' IF sold = 37;

mongosh> db.crossings.find({_id: "sunday"}).readConcern("linearizable").maxTimeMS(2000)
```

- **The first and second line** differ by one flag. The first refuses on the island, the second answers with 37, however many the harbor has sold.
- **`QUORUM` has to stand on the reads and on the writes.** With five copies, 3 + 3 > 5 makes them meet on at least one server. A write with `ONE` and a read with `QUORUM` don't have to.
- **And meeting isn't enough to sell a seat.** Two clients can both read 37, both write 38, and both get a confirmation, on a day without any storm. Even a single list can't prevent that, as long as looking and writing are two separate steps. The command with `IF sold = 37` makes them one: the 38 is written only if the 37 is still there. For that Cassandra lets the replicas vote, with a method called [Paxos](../../consensus/paxos-multi-paxos/README.md), and only one of the two clients gets through. It's slower, and on the small side it's refused too. [[31]](#r31) Whoever writes a column like that reads it with `CONSISTENCY SERIAL`, so that the read takes part in the vote. [[33]](#r33)
- **`LOCAL_QUORUM` counts only one data center.** Our three zones are close together and count as one. Other clusters span several, in different cities, and there this is a common setting. If the line between two data centers breaks, each has its own quorum, and both go on writing: across data centers that's "always answer". [[13]](#r13)
- **`maxTimeMS` belongs to `linearizable`.** It's the longest time that the read may take, in milliseconds. MongoDB's manual says to set it always, because without it the read can wait for as long as the majority is missing. [[17]](#r17)
- **PostgreSQL alone doesn't choose a new primary.** A tool around it does. If it promotes a standby on one side of the cut while the old primary goes on with the other, there are two of them, and that's called [Split Brain](../../failure-models/split-brain/README.md).

Each of these answers looks like an answer. How can we be sure that a clever program doesn't find a better one, and what do these 43 seconds look like from inside?

# Level 3: Under the hood
The proof, the 43 seconds copy by copy, the bytes of a refusal, and two cuts that were expensive.

| Object | Value | Origin |
|---|---|---|
| Silence before an election, if the leader is on the island | 150 to 300 ms | set, as in [Raft](../../consensus/raft/README.md) |
| The same by default in etcd 3.6 and in MongoDB | 1,000 ms and 10 s | [[30]](#r30)[[15]](#r15) |
| How long the island waits for the leader | 1 s | set |
| Cassandra | 5.0.6, native protocol v5 | [[9]](#r9)[[10]](#r10) |
| Its write timeout | 2,000 ms, `write_request_timeout` | [[12]](#r12) |
| Simulation | `cut.py`, 50 runs with 8,600 requests each | calc: 200/s × 43 s |

<a id="pr-11"></a>
## `PR-11` Gilbert-Lynch Proof
<!-- Proof | Why there's no third way | Two worlds that look the same from the island -->
Tadeo can't tell a quiet Thursday from one on which Maren sold a seat. That's the entire proof. Take the smallest system that has the problem: two servers, one value, and a line that loses every message.

![Two worlds. In world 0 nobody has bought anything, and the island is asked how many seats are free. In world 1 a fisherman bought a seat in the harbor and has his confirmation, and the island is asked the same. In both the island's list says 3 free and no message has arrived](./figures/worlds.svg)
*Figure 7: Cover the left half of the figure, and the two worlds are the same. The island only ever sees the right half.*

1. Suppose a program exists that always answers and is always right.
2. World 1: a client writes "2 free" in the harbor. No message gets out. The program always answers, so the client gets its confirmation.
3. After that, a client reads on the island. The program always answers, so an answer comes.
4. World 0: nobody has written anything. The same read must return 3.
5. The island has received the same in both worlds: the request, and otherwise nothing. So it answers the same, 3. In world 1 that's wrong, because the write was confirmed before the read began. So no such program exists. ∎

Nothing in it depends on how clever the program is. More servers don't help: put them into two groups, and each group plays the part of one server. More memory doesn't help, because the two memories hold the same. [Step 1 of the program](#by-21) goes through all six rules that two such servers can follow.

**Would a coin help?** Let the island say "2" with probability p, and otherwise "3". In world 0 it's wrong with probability p, in world 1 with 1 − p. The two always add up to 1, so in one of the worlds it's wrong at least half of the time ([exercise 1](#by-23)).

**What the proof doesn't need.** A real cut is short, and the proof doesn't say how often it happens. It only says that a promise without exceptions can't be kept if the network makes none.
Sources: [[1]](#r1)[[2]](#r2)

<a id="pr-12"></a>
## `PR-12` Slow Lines & Timeouts
<!-- Proof |  | Why a slow message forces the same choice as a lost one -->
Nobody tells a server "the line is broken". It sends a message and hears nothing, and a lost message sounds exactly like one that's still on its way. Gilbert and Lynch made a second result of this: if there are no clocks, a program that always answers can't even promise to be right **in those runs in which no message is lost**. At the moment in which it has to answer, it doesn't know yet which kind of run it's in. [[1]](#r1)

Real servers have clocks, so they use a timeout. With it the choice gets a date. Eric Brewer, who stated the theorem first, calls that the partition decision: when the time is up, the program gives up the operation, or goes on and risks being wrong. Trying again only moves the decision. Trying again without end is a choice as well, the one for C. [[3]](#r3)

| Timeout | What happens |
|---|---|
| 1 ms, at a round trip of 0.6 ms | Each hiccup counts as a cut. A store with one truth refuses all day long, one that always answers gives old answers without need |
| 1 s | A cut is noticed after 1 s. Until then every request on the island hangs, and so does whoever waits for it |
| none | Nobody ever gets a wrong answer. During the cut nobody on the island gets any |

A cut is therefore not a state of the network that somebody could look up. It's a decision that each server takes for itself, and two servers can take it at different moments or differently. How long to wait even without a cut is the question of [PACELC](../pacelc/README.md). How often lines really break, and in which odd ways, is in [Network Partitions](../../failure-models/network-partitions/README.md).

**With clocks, something can be saved.** If a message either arrives within a known time or is lost, a program can be right in all runs without a loss and still always answer: it waits for that time, and only then takes the risk. The impossibility stays for runs in which messages do get lost. [[1]](#r1)

<a id="cu-13"></a>
## `CU-13` 43 Seconds, Copy by Copy
<!-- Inside the Cut | From the first silent second to the repair | Who answers what on both sides, and what each copy holds -->
The five people from Level 1 come again, with an hour turned into a second. The number is how many seats of Sunday's crossing are sold, as each server has it. Above is a store that keeps one truth, below one that always answers.

![Slow motion in seven steps. Above, S1, S2 and S5 go from 37 to 40 while S3 and S4 stay at 37 and answer with errors, until the line is back and all show 40. Below, the island sells too: 39 on S3 and S4, 40 on the others, and 42 on all of them after the line is back](./figures/timeline.svg)
*Figure 8: The upper island refuses and stays behind. The lower one sells, and at second 23 both sides show 39 but mean different tickets. Computed by timeline.py.*

```text
$ python3 timeline.py
one truth: only a majority answers
   t  event                              answer   S1  S2  S5  S3  S4
  0 s  the line to the island breaks               37  37  37  37  37
  2 s  a fisherman at Maren's             seat 38  38  38  38  37  37
  5 s  Mrs. Olufsen at Tadeo's            error    38  38  38  37  37
 22 s  a teacher at Maren's               seat 39  39  39  39  37  37
 23 s  a cyclist at Tadeo's               error    39  39  39  37  37
 27 s  a nurse at Maren's                 seat 40  40  40  40  37  37
 43 s  the line is back, copies compare            40  40  40  40  40

always answer, every ticket is a row
   t  event                              answer   S1  S2  S5  S3  S4
  0 s  the line to the island breaks               37  37  37  37  37
  2 s  a fisherman at Maren's             seat 38  38  38  38  37  37
  5 s  Mrs. Olufsen at Tadeo's            seat 38  38  38  38  38  38
 22 s  a teacher at Maren's               seat 39  39  39  39  38  38
 23 s  a cyclist at Tadeo's               seat 39  39  39  39  39  39
 27 s  a nurse at Maren's                 seat 40  40  40  40  39  39
 43 s  the line is back, copies compare            42  42  42  42  42
```

- **t = 5 s.** Mrs. Olufsen. Above she gets an error, and at that moment two seats were in fact free. Below she gets seat 38, which the harbor gave to the fisherman three seconds ago.
- **t = 23 s.** All five copies of the lower store show 39. Whoever compares only totals now finds that everything is in order. In truth four tickets were sold and not two.
- **t = 27 s.** Above, the ferry is full, and the refusals of the island have harmed nobody but the two who were refused.
- **t = 43 s.** Above, S3 and S4 fetch three writes, and that's all. Below, the lists are merged and show 42. The cut is over, and the work begins.

**Closer: one sale on each side.** The upper store again, now in milliseconds.

```mermaid
sequenceDiagram
    participant C as customer
    participant I as S3, island
    participant L as S1, leader
    participant R as S2 and S5
    Note over C,L: the fisherman, in the harbor
    C->>L: 0 ms: sell a seat
    L->>R: store it
    R-->>L: 1.5 ms: stored
    L-->>C: seat 38: three of five have it
    Note over C,I: Mrs. Olufsen, on the island
    C->>I: 0 ms: sell a seat
    I-xL: pass it on: lost
    Note over I: silence: broken,<br/>slow or dead?
    I-->>C: 1,000 ms: error
```
*Figure 9: The fisherman notices nothing. Mrs. Olufsen waits more than 600 times as long, for a no.*

The 1.5 ms are a round trip of 0.6 ms and a write to disk of 0.9 ms, typical values without any queue (**calc**, as in [Raft](../../consensus/raft/README.md)). One thing has changed for the fisherman after all. On other days the leader needs the two fastest of four replicas. Now it needs both that are left, so the slower one sets the pace, and if one more fails, nobody sells.

**And if the leader sat on the island?** Then S1, S2 and S5 first have to notice that it's silent and elect a new one, which in our cluster takes 150 to 300 ms and a round of votes. Real defaults are longer. etcd waits 1 s. MongoDB waits 10 s, and its manual gives up to 12 s as the usual time until there's a new primary: more than a quarter of our 43 s. For that long no write is confirmed by a majority anywhere, on neither side. The old leader finds out that it has no majority, and steps down: etcd and MongoDB both document it. [[6]](#r6)[[15]](#r15) Until it does, it's a server that believes it leads, and there may be two of those for a while. [[17]](#r17) Say it has just taken a sale, and copied it to S4 but to nobody else. That's two of five, so it was never confirmed. The harbor elects a new leader without knowing of it, and after the cut the sale is overwritten. Its customer got a timeout, and that isn't a no. So a careful store makes it ask a majority before each read, or gives it a [lease](../../coordination-services/leases/README.md), which runs out by itself.

<a id="cu-14"></a>
## `CU-14` Old Answers & Lost Bookings
<!-- Inside the Cut |  | What the same 8,600 requests get under four rules -->
Four rules, the same requests. An answer is **old** if it differs from the number that a single list with all sales would show.

```text
$ python3 cut.py
mean of 50 runs, 8,600 requests each, 40% of them on the island
rule              answered  on the island  old answers  seats booked  too many: Sunday  others
majority             60.0%           0.0%            0           501               0.0     0.0
always answer       100.0%         100.0%        1,385           834               2.3     4.4
held seats, 1        97.8%          98.2%        1,350           656               0.0     0.0
held seats, half     99.6%          99.6%        1,350           804               0.0     0.0
by hand: an ordinary crossing on the island, 21.7% old on average, Sunday's 80.7%
```

Read it by columns:

- **Answered.** The majority loses exactly the island, 40 % of all requests during the 43 s, and nothing after them. The rules with held seats refuse only bookings.
- **Old answers.** Only the majority has none. Held seats have about as many as "always answer": they protect the sum, not the reading.
- **Too many.** Sunday's crossing goes over by 2.3 tickets on average. Level 1 with its 2 was an ordinary storm. The other 999 crossings together add 4.4, from those that were nearly full. Whoever looks at the average crossing, with 20 seats free, sees no problem at all.

**One value by hand.** How many of the island's answers are old? The harbor side books 200 × 0.1 × 0.6 = 12 seats/s. 99 % of them are spread over 999 crossings, so each one sees 12 × 0.99 / 999 = 0.0119 sales a second, or x = 0.511 in 43 s. The answer about a crossing is right as long as the other side hasn't sold there, which has the probability e^(−x) after 43 s. Averaged over the whole time, 1 − (1 − e^(−0.511)) / 0.511 = 21.7 % are old. For Sunday's crossing x = 12 × 0.01 × 43 = 5.16, and 80.7% are old. The more people want something, the worse its old copy is.

![Two curves over 43 seconds. The one for an ordinary crossing rises slowly to 40 percent, with the dots of the simulation on it or slightly below. The one for Sunday's crossing passes 50 percent after 6 seconds and nears 100](./figures/old.svg)
*Figure 10: On an ordinary crossing a short cut does little harm. On Sunday's, every second answer is old after 6 s. Lines: formula, dots: simulated by cut.py with "always answer". Late dots lie below the line, because the formula doesn't know that full crossings sell nothing more.*

That's an argument for a mixed rule: answer from the own copy for the first seconds and refuse afterwards. It has a name, [Bounded Staleness](../../consistency-models/bounded-staleness/README.md). It needs a clock that tells how old the copy is, not one that tells how old the cut is. And the more people want something, the shorter the allowed age has to be: for Sunday's crossing even 6 s are too long.

<a id="cu-15"></a>
## `CU-15` Unavailable on the Wire
<!-- Inside the Cut |  | 64 bytes that say no, and 81 that say perhaps -->
What Tadeo says to Mrs. Olufsen, in Cassandra's language. A client on the island writes a row for a ticket with the level `QUORUM`. (It's a plain write. By itself it doesn't stop two sales of the last seat, that takes the `IF` of [Level 2](#ch-10).) The server that takes the request knows from its failure detector, the part that notes who has stopped answering, that only S3 and S4 are alive. It doesn't even try, and sends this:

```text
$ python3 wire.py
Unavailable, 64 bytes
0000  85 00 00 07 00 00 00 00 37 00 00 10 00 00 27 43  ........7.....'C
0010  61 6e 6e 6f 74 20 61 63 68 69 65 76 65 20 63 6f  annot achieve co
0020  6e 73 69 73 74 65 6e 63 79 20 6c 65 76 65 6c 20  nsistency level
0030  51 55 4f 52 55 4d 00 04 00 00 00 03 00 00 00 02  QUORUM..........
read back: code 0x1000, 'Cannot achieve consistency level QUORUM', level 4, required 3, alive 2

...
```

![The 64 bytes in rows of eight. Version 85, flags 00, stream 00 07, opcode 00, length 00 00 00 37, error code 00 00 10 00, text length 00 27, 39 bytes of text, level 00 04, required 00 00 00 03, alive 00 00 00 02](./figures/unavailable.svg)
*Figure 11: The last ten bytes hold the whole theorem: level QUORUM, 3 required, 2 alive. Built by wire.py from the specification, not captured from a server.*

| Bytes | Value | Meaning |
|---|---|---|
| 0 | `85` | an answer (highest bit) in version 5 of the protocol |
| 1 | `00` | no flags |
| 2 to 3 | `00 07` | stream 7: the answer to the client's request number 7 |
| 4 | `00` | opcode ERROR |
| 5 to 8 | `00 00 00 37` | 55 bytes follow |
| 9 to 12 | `00 00 10 00` | error code 0x1000, Unavailable |
| 13 to 14 | `00 27` | 39 bytes of text |
| 15 to 53 | `43 61 6e …` | "Cannot achieve consistency level QUORUM" |
| 54 to 55 | `00 04` | the level: QUORUM |
| 56 to 59 | `00 00 00 03` | required: 3 replicas |
| 60 to 63 | `00 00 00 02` | alive: 2 replicas |

In version 5 a frame with a length and checksums is wrapped around this. It's left out here. [[9]](#r9)

**An answer, and still not available.** The client got 64 bytes, quickly. Why does the theorem not count that? Because the A asks for a response of the service: for a read the value, for a write its confirmation. If an error counted, a server that always says "error" would be perfectly available, and never wrong.

**Before the failure detector knows.** In the first seconds the server still believes that all five are alive. So it sends the write to all of them, and waits. Two replicas confirm, the third answer never comes, and after 2,000 ms the client gets another error, code 0x1100:

```text
$ python3 wire.py
...
Write timeout, 81 bytes
0000  85 00 00 07 00 00 00 00 48 00 00 11 00 00 30 4f  ........H.....0O
0010  70 65 72 61 74 69 6f 6e 20 74 69 6d 65 64 20 6f  peration timed o
0020  75 74 20 2d 20 72 65 63 65 69 76 65 64 20 6f 6e  ut - received on
0030  6c 79 20 32 20 72 65 73 70 6f 6e 73 65 73 2e 00  ly 2 responses..
0040  04 00 00 00 02 00 00 00 03 00 06 53 49 4d 50 4c  ...........SIMPL
0050  45                                               E
read back: code 0x1100, 'Operation timed out - received only 2 responses.', level 4, received 2, block for 3, SIMPLE
```

For the client these two errors are worlds apart:

| | Unavailable, 0x1000 | Write timeout, 0x1100 |
|---|---|---|
| The write was sent to replicas | no | yes |
| Stored on | none | here on 2, S3 and S4 |
| After the cut | nothing happens | it can still reach the others: through notes that are kept for servers that were away (hints, for up to 3 h by default), or when a read or a repair run compares the copies [[32]](#r32). Until then a read can miss it, and a later one find it |
| The client may | try again, or refuse | not conclude that it failed |

**Timeout means "I don't know", not "no".** Mrs. Olufsen reads "error", buys a second ticket, and on Saturday she has two. That's why a retry has to carry the same number as the first try, so that it counts only once: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).
Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12)[[32]](#r32)

<a id="cu-16"></a>
## `CU-16` Merging Two Histories
<!-- Inside the Cut |  | The merge that loses two sales without an error -->
On Saturday the two lists become one. In the form "a number and the time of its last change", the usual rule is **last write wins**: the version with the latest time stays. Maren's sheet says 40, changed at hour 27. Tadeo's says 39, changed at hour 23. So 40 stays.

And 40 looks right. The ferry is full, no rule is broken, no error is written anywhere. But 42 people have tickets, and the names of Mrs. Olufsen and the cyclist are on no list. They'll find out on the pier.

On a crossing that isn't full, nobody finds out at all. Say 20 seats are sold before the cut, then three in the harbor and two on the island, and the harbor sold last. The merged number is 23, in truth it's 25. Two passengers more than the list says get on the ferry. There's room for them, so nobody asks. It comes to light weeks later, when somebody holds the money in the till against the number of tickets. **Look for it that way**: count the same thing twice, from two sources that are written separately, and compare every day.

| What's stored | Merged by | Result here | Loses |
|---|---|---|---|
| "40 sold" with a time | latest time | 40 | the two sales of the island |
| "40 sold" | larger number | 40 | the same two |
| One counter per side: harbor +3, island +2 | add up both | 42 | nothing, but doesn't know who |
| One row per ticket, each with its own key | keep all rows | 42, with names | nothing |

Only the last one also tells who has to be written to. `build/step4.py` shows the first and the last row.

- **Cassandra** merges by last write wins, column by column. [[13]](#r13) One row per ticket is safe there, one column `sold` isn't.
- **Amazon's Dynamo** gave both versions of a shopping cart to the shop's own program, which merged them. Something that was added was never lost. But things that a customer had deleted could come back. [[14]](#r14) A deletion has to be written down as an event too.
- **"Latest" needs clocks that agree**, and each side has its own. If Tadeo's is slow, his later sale loses: [Clock Skew & NTP](../../time-order/clock-skew-ntp/README.md).

The order in "first come, first served" comes from the same clocks. For a voucher that's good enough.

<a id="cu-17"></a>
## `CU-17` Systems with Neither C nor A
<!-- Inside the Cut |  | Why the labels CP and AP fit so few real databases -->
Take the most common setup there is: one primary that takes the writes, and standbys that copy it with a small delay and answer reads.

- **Not C**: a standby is a moment behind, also without any cut. A read there can miss a confirmed write.
- **Not A**: whoever is cut off from the primary can't write.

By the strict definitions this is neither CP nor AP. It isn't broken either. For most applications it's a good bargain. Martin Kleppmann went through several databases in 2015 and asked people to stop using the two labels. [[5]](#r5) Gilbert and Lynch make the same point from the other side: real systems split their work into parts, and some parts give up a little of both. [[2]](#r2)

So ask for sentences, not for letters:

| Instead of | Ask |
|---|---|
| "Is it CP?" | What does a read return that asks a replica without a majority? With the settings that we use? |
| "Is it AP?" | Which writes are accepted on the small side, and by which rule are they merged? |
| "Is it consistent?" | Can a client see its own write a second later, on another server? |
| "Is it highly available?" | What does a client get in the first ten seconds of a cut, and what after that? |

And then try it: cut the line in a test, and look at the answers. Cut it in one direction only as well.
Sources: [[2]](#r2)[[4]](#r4)[[5]](#r5)

<a id="cu-18"></a>
## `CU-18` CAP Availability vs Uptime
<!-- Inside the Cut |  | How Spanner chooses C and still hardly ever fails -->
Google's database Spanner keeps one truth across continents, and Google sells it as highly available. Does it break the theorem? Eric Brewer, who works there, gave the answer in 2017: technically no, it's CP. When a cut comes it chooses C. In effect yes, because cuts are so rare that its users don't plan for them. [[19]](#r19)

His numbers, for Google's own network:

| Observation | What it says |
|---|---|
| 7.6 % of the internal incidents with Spanner belonged to the network, 52.5 % came from users, such as overload or wrong settings | Cuts aren't the main worry. An incident isn't an outage either: some are masked |
| No quorum of Spanner was ever on the small side of a cut. Single data centers and regions did get cut off | Cuts happened, and a majority was still there |
| Chubby, another of Google's stores that keeps one truth over long distances, reached 99.99958 % on average, counting outages of 30 s and more | 0.0000042 × 31,536,000 s = 132 s a year are left (**calc**) |

**What was bought.** A private network, in which every packet runs over Google's own lines. It makes cuts rare, not impossible. The theorem stands, and what changes is how often it's asked. Whoever runs the same software over the public internet gets the same C, and more refusals.

**What to take from it.** The A of the theorem is a promise about the worst moment, uptime is an average. A CP system with three good zones can have the better uptime than an AP system that falls over because of a bad release.

<a id="rc-19"></a>
## `RC-19` Municipal Credit Union, 2001
<!-- Real Cases | Two cuts, from their own reports | A bank that chose to answer, with a limit per day -->
![A cash machine set into an old stone wall, under a carved arch](./figures/cash-machine.jpg)
*Figure 12: Behind each cash machine stands a line to a bank. What it does without the line, the bank has decided long before. This one is in Trogir, Croatia. Photo: Pudelek (Marcin Szala), [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Cash_Machine_in_Trogir.JPG). Scaled down.*

**What people saw.** Municipal Credit Union is a cooperative bank in New York with almost 300,000 members at the time, many of them police officers and firefighters. After the attack of September 11, 2001, its cards went on working in cash machines. The receipts showed no balance, and one couldn't ask for it. [[22]](#r22)[[24]](#r24) Some members noticed that the money kept coming, whatever was in their account.

**What happened inside.** The bank's office stood next to the World Trade Center. Most withdrawals ran through NYCE, a network of cash machines, which asks the bank about each one. After the attack its questions went unanswered. [[24]](#r24) How long that lasted is told in two ways. A trade magazine wrote that the bank was offline until early November. [[24]](#r24) The bank's own managers said a year later that they did get a line again, but only a weak one over the telephone. NYCE waited 10 s for an answer, and had to decide about half of the payments by itself. In October that was still so at peak hours. [[26]](#r26) If the managers are right, this wasn't a clean cut. It was the slow line of [Slow Lines & Timeouts](#pr-12), where every request ends in a decision.

For such times there's a rule called **stand-in**: the bank tells the network up to which amount it may pay out without an answer. NYCE's manager said that nearly all its banks use it. [[22]](#r22) It looks like Tadeo's held seat, and is a different rule. His seat was taken from the free ones, so it can't be sold twice. Here nothing was set aside from any account, so even the first payment can go below zero. It's a **limited risk**: the rule may be broken, by at most so much.

**The decision.** "No answer within 10 s" could mean "refuse" or "pay". The management chose "pay", and the board stood behind it. [[26]](#r26)[[22]](#r22) It knew that some would take advantage. Its lawyer said that some members were missing after the attack and their families needed money. [[22]](#r22) The limit was $200 per day, and was raised to $500 per day ten days after the attack. [[23]](#r23) It stayed like that until early November. [[24]](#r24)

**Which value let it grow.** The words "per day", and the raise to $500. A limit per cut says how much one can lose. A limit per day only says how fast.

![Two lines over 50 days. The limit per day adds up to 2,000 dollars after 10 days, 18,000 after six weeks and 22,000 after 50 days. One limit per cut stays at 200](./figures/limit.svg)
*Figure 13: Six weeks at the daily limit are $18,000 for one card. Computed by limit.py from the two reported limits: 10 × 200 + 32 × 500.*

One of the largest cases that the prosecutor described was of that size: 54 withdrawals, 23 of them for $500, and $18,111.01 below zero after about six weeks. [[22]](#r22) NYCE could decline by card number and daily limit. It didn't know any balance, so by itself it couldn't stop an empty account. The bank's own books had stood still too after the attack, a trade paper wrote, so a perfect line might not have helped at once. [[23]](#r23) How some got more than the daily limit in one day isn't settled in these reports. NYCE's manager suspected several cards for one account. [[23]](#r23)

**What it cost.** About 4,000 members overdrew their accounts, together by about $15 million. [[24]](#r24) The reports don't agree on how much each took: the prosecutor spoke of at least $1,000 for as many as 4,000 people, the bank's lawyer said that the vast majority was below $100. [[25]](#r25)[[22]](#r22) The two can't both hold for the same 4,000. In August 2002 the prosecutor went public with 101 names, some arrested and some still sought. They had overdrawn at least $7,500 each, and hadn't agreed with the bank on paying it back. [[22]](#r22)[[23]](#r23) By October 2002 the bank had $9 million back. [[26]](#r26) In 2005 one of the bank's directors wrote that less than $2 million was still open, and that members had taken out more than $140 million of their own money in the same weeks. [[27]](#r27) That's about $9 of right answers for each wrong dollar (**calc**: 140 / 15).

**What was changed.** Still during those weeks, the bank began to send NYCE lists of cards that were far below zero, and those were refused. In 2002 it built a second center in New Jersey. The old arrangement, a rented backup in Pennsylvania, had been overbooked on the day, because so many companies needed it at once. The lines of the new one form a triangle, so that one may break. [[26]](#r26) The bank stood by its decision. [[22]](#r22)

Eric Brewer uses the same machine as his example for a chosen bound: cash machines pay out up to a fixed sum k without the line, for instance $200, and refuse after that. The bank compensates the rest with fees and by asking for its money. [[3]](#r3) **In the language of the ferry**: Tadeo has no seat of his own. He may sell one without knowing whether it's free, and in New York he was allowed another one every morning, until November.

<a id="rc-20"></a>
## `RC-20` Cloudflare, 2020
<!-- Real Cases |  | Six minutes of a half-broken switch, and six and a half hours of repair -->
**What people saw.** On November 2, 2020, the control panel of Cloudflare, which protects and speeds up websites, was up to 80 times slower than usual. At times only 75 % of the calls to its programming interface succeeded. It lasted 6 hours and 33 minutes. The network that delivers the websites of its customers worked on "without a hitch". [[28]](#r28)

**What happened inside.** A network switch didn't die. It passed some packets on and lost others. Behind it stood one of three servers of an etcd cluster, a small store that keeps one truth by majority.

![A triangle. Node 1 and node 2 are connected, node 2 and node 3 are connected. The way from node 1 to node 3 leads through the bad switch, which loses some packets](./figures/triangle.svg)
*Figure 14: This isn't a clean cut. Nodes 2 and 3 were a majority all the time, and node 1 kept unseating their leader. After the report.*

| Time (UTC) | Event |
|---|---|
| 14:43 | The switch begins to misbehave |
| 14:44 | Errors in etcd. Node 1 starts one election after the other. In each, writes stop, so the cluster can only be read |
| 14:45 | The tool that manages the databases can't record in etcd that two primaries are healthy. It makes replicas the new primaries. No data is lost |
| about 14:47 to 21:20 | The main effect. A bug forces all replicas of a new primary to be built again. The database for logins has to serve all reads alone, and is overloaded |
| 14:49 | The switch recovers by itself, "six minutes later". The main effect goes on |

The start of the longest row is computed: 21:20 minus 6 h 33 min.

**Which decision was the cause.** Several, one on top of the other. Nodes 2 and 3 could talk to each other, so a majority was there and the theorem didn't demand an outage. The elections of node 1 kept stopping it. (Raft has a guard against that, PreVote: a server first asks whether it would win at all. Whether it was switched on isn't in the report.) The report calls the fault Byzantine, which means that a part tells others false things. A note at its end agrees with readers that "omission fault" fits better: messages were lost, and nobody lied. Then the databases. Two healthy primaries couldn't record in etcd that they were healthy, because it took no writes. The tool that manages them read the missing record as a dead primary, and promoted replicas. And the repair cost more than the fault, because after each change of the primary the replicas started from nothing.

**What was changed.** The team turned off work that could wait, and sent reads to replicas in the second data center by hand, which wasn't automatic yet. Right after the incident they changed the setting that makes a replica the new primary, because for at least one database it shouldn't happen so quickly. The bug that forced the rebuilding was known before, and by the time of the report it was fixed. [[28]](#r28)

**What it teaches here**: the theorem only says what's impossible. A system can be down although it needn't be, and most of the damage came later, from a program that had only one plan for silence. The network that serves visitors wasn't touched. That it can go on while the control panel is ill is a design of its own: [Control Plane vs Data Plane](../../../system-design/core-trade-offs/control-plane-vs-data-plane/README.md). Why elections with one bad line can go round in circles is in [Raft](../../consensus/raft/README.md). **In the language of the ferry**: for six minutes the telephone only crackled. Somebody took that for an empty office, handed the main list to the clerk at the next desk, and all the others had to copy it again from the first line. That took until the evening.

# Build your own
All rules that are possible, then the ferry with each way out. Five small files for the five steps, then a few for the exercises. Python 3.9 or later, nothing to install. Save each one under the name that stands behind `python3` in the line below it (`step1.py`, `step2.py` and so on), all in one folder.

<a id="by-21"></a>
## `BY-21` From Proof to Held Seats
<!-- Build Your Own | Five steps | Six rules that all fail, and three ways to live with that -->
**Step 1: try every rule.** Two offices, no line. The harbor can confirm a purchase or stay silent, the island can say "old", "new" or nothing. That's 2 × 3 = 6 rules, and each is tested in both worlds of the proof.

```python
# Step 1: every possible office, tried out. Two copies, "harbor" and "island", and no message gets through.
# World 0: nobody buys. World 1: somebody buys in the harbor. In both, a customer then asks on the island.
WRITER = ["says done", "is silent"]             # what the harbor may do with a purchase it can't pass on
READER = ["says old", "says new", "is silent"]  # what the island may answer while it hears nothing


def world(sale, writer, reader):
    """Is every answer in this world right, and does everybody get one?"""
    confirmed = sale and writer == "says done"
    right = {"says old": not confirmed,         # old is wrong once the purchase was confirmed
             "says new": sale,                  # new is wrong if nobody bought
             "is silent": True}[reader]         # silence is never wrong
    answered = reader != "is silent" and not (sale and writer == "is silent")
    return right, answered


both = 0
print("harbor     island     always right  always an answer")
for writer in WRITER:
    for reader in READER:                       # one rule for both worlds: the island can't tell them apart
        worlds = [world(sale, writer, reader) for sale in (False, True)]
        right, answered = (all(column) for column in zip(*worlds))
        both += right and answered
        print(f"{writer:10} {reader:10} {'yes' if right else 'NO':13} {'yes' if answered else 'NO'}")
print(f"rules that manage both: {both} of {len(WRITER) * len(READER)}")
assert both == 0
```

```text
$ python3 step1.py
harbor     island     always right  always an answer
says done  says old   NO            yes
says done  says new   NO            yes
says done  is silent  yes           NO
is silent  says old   yes           NO
is silent  says new   NO            NO
is silent  is silent  yes           NO
rules that manage both: 0 of 6
```

Read the two right columns: no row has "yes" twice. The first row is "always answer", and the third is a side without a majority. The fifth manages neither, so being silent doesn't make a system right by itself. What's worth a second look is `for sale in (False, True)`: each rule has to serve both worlds, because the office doesn't know in which one it is. Without that line the theorem would be gone.

**Step 2: the ferry.** Offices with lists, five customers, and a rule that says when an office may sell. It gets the number of offices that it hears, itself included.

```python
# Step 2: the ferry. An office sells from its own list, and a rule says when it may.
SEATS, SOLD = 40, 37                            # 37 seats are on every list when the cable tears
STORY = [(2, "Maren", "a fisherman"), (5, "Tadeo", "Mrs. Olufsen"), (22, "Maren", "a teacher"),
         (23, "Tadeo", "a cyclist"), (27, "Maren", "a nurse")]          # hours since the cable tore


class Office:
    def __init__(self, name):
        self.name, self.tickets = name, set()   # tickets sold since the cable tore

    def free(self):
        return SEATS - SOLD - len(self.tickets)


def wait(office, hears, offices):               # sell only if everybody can hear it
    return hears == offices


def go_on(office, hears, offices):              # sell from your own list
    return True


def cut(rule, sides):
    """Play the story. Offices on the same side hear each other. Returns the offices and who was sent away."""
    offices = {name: Office(name) for side in sides for name in side}
    refused = []
    for hour, name, customer in STORY:
        side = next(s for s in sides if name in s)
        if offices[name].free() > 0 and rule(offices[name], len(side), len(offices)):
            for other in side:
                offices[other].tickets.add((hour, name, customer))
        else:
            refused.append(customer)
    return offices, refused


def report(rule, sides):
    offices, refused = cut(rule, sides)
    tickets = set().union(*(o.tickets for o in offices.values()))
    total = SOLD + len(tickets)
    print(f"{rule.__name__:14} {total} sold, {len(refused)} sent away, {max(0, total - SEATS)} too many")
    return total, len(refused)


TWO = [["Maren"], ["Tadeo"]]
if __name__ == "__main__":
    assert report(wait, TWO) == (37, 5)
    assert report(go_on, TWO) == (42, 0)
```

```text
$ python3 step2.py
wait           37 sold, 5 sent away, 0 too many
go_on          42 sold, 0 sent away, 2 too many
```

That's Level 1: everybody sent away, or two tickets too many.

**Step 3: a third office.** New is only one line, the rule.

```python
# Step 3: a third office. Signe's has a cable of its own to Maren's, and that one holds.
from step2 import TWO, report


def majority(office, hears, offices):           # sell if you hear more than half, yourself included
    return hears > offices / 2


THREE = [["Maren", "Signe"], ["Tadeo"]]
if __name__ == "__main__":
    assert report(majority, THREE) == (40, 2)   # Maren and Signe go on, Tadeo waits
    assert report(majority, TWO) == (37, 5)     # with two offices, one is never more than half
```

```text
$ python3 step3.py
majority       40 sold, 2 sent away, 0 too many
majority       37 sold, 5 sent away, 0 too many
```

The second line of the output is the same rule with two offices. One of two isn't more than half, so both stop. A majority needs a third member.

**Step 4: the lists become one.** First in the way that loses two sales, then in the way that finds them.

```python
# Step 4: the cable is back, and two lists have to become one. Two ways.
from step2 import SEATS, SOLD, TWO, cut, go_on

offices, _ = cut(go_on, TWO)

# Way 1: each office kept only a number and the hour of its last change. The latest hour wins.
sheets = [(max(o.tickets)[0], SOLD + len(o.tickets), o.name) for o in offices.values()]
for hour, number, name in sheets:
    print(f"{name}'s sheet: {number} sold, last change at hour {hour}")
hour, number, name = max(sheets)
true = SOLD + sum(len(o.tickets) for o in offices.values())
print(f"latest wins: {number} sold, from {name}. No error. In truth {true} tickets are out, so {true - number} are lost\n")
assert (number, true) == (40, 42)

# Way 2: each office kept every ticket. Put them together, first come first served.
tickets = sorted(set().union(*(o.tickets for o in offices.values())))
for place, (hour, name, customer) in enumerate(tickets, SOLD + 1):
    print(f"ticket {place}: hour {hour:2}, {name}, {customer}{'' if place <= SEATS else ': Monday, and a voucher'}")
assert [t[2] for t in tickets[SEATS - SOLD:]] == ["a cyclist", "a nurse"]
```

```text
$ python3 step4.py
Maren's sheet: 40 sold, last change at hour 27
Tadeo's sheet: 39 sold, last change at hour 23
latest wins: 40 sold, from Maren. No error. In truth 42 tickets are out, so 2 are lost

ticket 38: hour  2, Maren, a fisherman
ticket 39: hour  5, Tadeo, Mrs. Olufsen
ticket 40: hour 22, Maren, a teacher
ticket 41: hour 23, Tadeo, a cyclist: Monday, and a voucher
ticket 42: hour 27, Maren, a nurse: Monday, and a voucher
```

Mrs. Olufsen keeps her seat. She was the second to buy. In the first way she had vanished from the list.

**Step 5: held seats.**

```python
# Step 5: seats that belong to an office. Each holds one, handed out while the cable was whole.
import step2
from step2 import SEATS, TWO, report

HELD = 1


def held_seat(office, hears, offices):          # everybody hears you: sell. Otherwise only your own seat
    share = min(HELD, (SEATS - step2.SOLD) // offices)      # only free seats can be handed out
    mine = sum(1 for ticket in office.tickets if ticket[1] == office.name)
    return hears == offices or mine < share


if __name__ == "__main__":
    assert report(held_seat, TWO) == (39, 3)
    for sold in (38, 39, 40):                   # and if fewer than three seats were free?
        step2.SOLD = sold
        print(f"{SEATS - sold} free:", end=" ")
        assert report(held_seat, TWO)[0] <= SEATS
```

```text
$ python3 step5.py
held_seat      39 sold, 3 sent away, 0 too many
2 free: held_seat      40 sold, 3 sent away, 0 too many
1 free: held_seat      39 sold, 5 sent away, 0 too many
0 free: held_seat      40 sold, 5 sent away, 0 too many
```

Two offices are enough here, both sides sell, and one seat stays empty: that's the price. The last three lines start with fewer free seats. With one free seat there's nothing to share between two, so nobody may sell it alone. The rule is made for two offices and a cable that's torn from the start. With three, the two that still hear each other also have to leave alone what the third one holds, and that's [exercise 3](#by-23). Take out the `min(...)` and put `share = HELD` in its place, and the run stops at "1 free" with 41 tickets.

<a id="by-22"></a>
## `BY-22` Break It
<!-- Build Your Own |  | One seat alone, per day -->
Turn "one seat alone" into "one seat alone per day", as in New York, and let the cable stay torn for a week.

```python
# Break it: "one seat alone" becomes "one seat alone per day". The cable stays down for a week.
from step2 import SEATS, SOLD

for days in range(1, 8):
    alone = {"Maren": 0, "Tadeo": 0}
    for day in range(days):
        for name in alone:
            if SOLD + alone[name] < SEATS:       # each looks at its own list only
                alone[name] += 1
    total = SOLD + sum(alone.values())
    print(f"after day {days}: {total} sold, {max(0, total - SEATS)} too many")
assert total == 43
```

```text
$ python3 break.py
after day 1: 39 sold, 0 too many
after day 2: 41 sold, 1 too many
after day 3: 43 sold, 3 too many
after day 4: 43 sold, 3 too many
after day 5: 43 sold, 3 too many
after day 6: 43 sold, 3 too many
after day 7: 43 sold, 3 too many
```

On the first day the rule holds. On the second it's broken, and it stops at 43 only because each office has a list of its own that says "full" at some point. The [network of cash machines](#rc-19) had no such list. The repair is to count from the last answer that the other side gave, not from midnight.

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | A coin, an even split, a better rule, and a second way around -->
**1. A coin.** The island answers "new" with probability p. Which p makes it wrong least often, whatever world it's in? Think first, then run `coin.py`.

<details><summary>Answer</summary>

```python
# Exercise 1: the island throws a coin. It says "new" with probability p, otherwise "old".
print("p     wrong if nobody bought  wrong if somebody did  the worse of both")
worst = []
for tenth in (0, 1, 3, 5, 7, 9, 10):
    p = tenth / 10
    worst.append(max(p, 1 - p))
    print(f"{p:.1f}   {p:21.0%}  {1 - p:21.0%}  {worst[-1]:17.0%}")
assert min(worst) == 0.5
```

```text
$ python3 coin.py
p     wrong if nobody bought  wrong if somebody did  the worse of both
0.0                      0%                   100%               100%
0.1                     10%                    90%                90%
0.3                     30%                    70%                70%
0.5                     50%                    50%                50%
0.7                     70%                    30%                70%
0.9                     90%                    10%                90%
1.0                    100%                     0%               100%
```

The best is p = 0.5, and then it's wrong half of the time in both worlds. A coin moves the mistake from one world to the other and never makes it smaller. What helps is knowing something about the worlds: if 99 of 100 Thursdays are quiet, "old" is right on 99 of 100 days. That's what a store that always answers relies on.

</details>

**2. Four offices.** The cable tears so that two and two can hear each other. How many tickets are sold under the majority rule? And what if it tears into three and one? And with a fifth office?

<details><summary>Answer</summary>

```python
# Exercise 2: four offices, and the cable tears in the middle.
from step2 import report
from step3 import majority

report(majority, [["Maren", "Signe"], ["Tadeo", "Ines"]])            # 2 + 2
report(majority, [["Maren", "Signe", "Ines"], ["Tadeo"]])            # 3 + 1
report(majority, [["Maren", "Signe", "Olaf"], ["Tadeo", "Ines"]])    # 3 + 2, a fifth office
```

```text
$ python3 even.py
majority       37 sold, 5 sent away, 0 too many
majority       40 sold, 2 sent away, 0 too many
majority       40 sold, 2 sent away, 0 too many
```

Two of four isn't more than half, so both sides stop, and four offices are worse off than three with one torn cable. The fourth member doesn't let the group survive one more loss, it only adds a way to split evenly. The fifth does.

</details>

**3. Better than both.** Three offices, a majority rule, and Tadeo still holds one seat. What do Maren and Signe have to respect, and who travels now?

<details><summary>Answer</summary>

```python
# Exercise 3: a majority that also respects the seat Tadeo holds.
from step2 import SEATS, SOLD, cut
from step3 import THREE

HELD = {"Tadeo": 1}                             # Maren and Signe hold none, they're the majority


def combined(office, hears, offices):
    mine = sum(1 for ticket in office.tickets if ticket[1] == office.name)
    if hears == offices:
        return True
    if hears > offices / 2:                     # leave alone what the silent ones hold
        return office.free() > sum(n for name, n in HELD.items() if name != office.name)
    return mine < HELD.get(office.name, 0)


offices, refused = cut(combined, THREE)
tickets = sorted(set().union(*(o.tickets for o in offices.values())))
print(f"{SOLD + len(tickets)} sold: {', '.join(t[2] for t in tickets)}")
print(f"sent away: {', '.join(refused)}")
assert SOLD + len(tickets) == SEATS and refused == ["a cyclist", "a nurse"]
```

```text
$ python3 combined.py
40 sold: a fisherman, Mrs. Olufsen, a teacher
sent away: a cyclist, a nurse
```

The majority sells everything except the seat that the silent side holds. All 40 seats are sold, none twice, and Mrs. Olufsen has her ticket at once. The nurse is refused instead. A held seat doesn't create a seat, it moves the refusal. If nobody had come to Tadeo, his seat would have stayed empty.

</details>

**4. Around the storm.** The line between the servers is broken, but the customers on the island can still reach the harbor's web page over the mobile network. Which of the four rules in `cut.py` gains the most from it, and what has to be built?

<details><summary>Answer</summary>

The majority. All the requests that it refused, 40 % during the 43 s, can now be sent to the harbor and are answered there, right and new. The rules that always answer gain little, because hardly anything was refused. What has to be built: the client gets an error quickly (a timeout well below its own patience), knows a second address, and sends the booking there with the same request number, so that it counts only once if the first try did get through.

</details>

The other programs of this page print the tables of Level 3: `python3 timeline.py`, `python3 cut.py`, `python3 cut.py graph`, `python3 wire.py` and `python3 limit.py`. They lie one folder above, and `timeline.py` needs `build/step2.py`.

# Reference
The mistakes, the words and the sources, for looking up.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right -->
| People say | In truth |
|---|---|
| "Consistency, availability, partition tolerance: pick two." | Cuts happen to you, you don't pick them. While one lasts, you choose between C and A. Without one, you can have both |
| "We're a CA system." | Then nobody has decided yet what happens during a cut |
| "The database is CP." | It depends on the request. etcd with `--consistency=s` answers from an old copy, Cassandra with `QUORUM` refuses |
| "CP means that everything is down during a cut." | The side with the majority goes on. Our cluster loses 40 % of the requests for 43 s |
| "AP means that the data is wrong." | It's old in places, and afterwards it's merged. A merge that throws something away loses facts for good. And one that loses nothing can still leave a broken rule, such as 42 tickets for 40 seats |
| "Our data center has a good network, so CAP doesn't matter." | Cloudflare's cut was one switch in one data center |
| "The C is the one from ACID." | The C here is about copies that act like one. The other one is about rules inside the data |
| "Timeout means that it failed." | It means that nobody knows. The write may lie on two copies and count later |
| "A limit makes offline mode safe." | Only a limit for the whole cut does. Per day it grows with the days |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Term | Meaning | At the ferry |
|---|---|---|
| **AP** | gives an answer on every side of a cut, perhaps an old one | both offices sell on |
| **Availability (CAP)** | every request to a working server gets a real response | nobody is sent away |
| **Compensation** | an action that makes up for a mistake that's already out in the world | Monday's boat and a voucher |
| **Consistency (CAP)** | linearizability: all copies together act like one | both lists as one |
| **CP** | gives no answer where it can't be sure | Tadeo waits |
| **Escrow** | shares that one side may use without asking | Tadeo's own seat |
| **Last write wins** | of two versions the one with the later time stays | the newer sheet, and the other goes into the bin |
| **Majority, quorum** | more than half of all members, present or not | two of three offices |
| **Merge** | making one history out of two | Saturday, both lists on one table |
| **Partition** | some servers can't hear some others | the torn cable |
| **Replica** | a server with a copy of the data | an office with its list |
| **Stand-in** | a network answers in place of a bank that can't be reached, up to a limit | "if you can't reach us, sell one more, even if we don't know whether it's free" |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Seth Gilbert, Nancy Lynch, "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services", ACM SIGACT News, 2002 [link](https://www.comp.nus.edu.sg/~gilbert/pubs/BrewersConjecture-SigAct.pdf) | `read` |
| <a id="r2"></a>2 | Seth Gilbert, Nancy Lynch, "Perspectives on the CAP Theorem", 2012 [link](https://groups.csail.mit.edu/tds/papers/Gilbert/Brewer2.pdf) | `read` |
| <a id="r3"></a>3 | Eric Brewer, "CAP Twelve Years Later: How the 'Rules' Have Changed", 2012 [link](https://www.infoq.com/articles/cap-twelve-years-later-how-the-rules-have-changed/) | `read` |
| <a id="r4"></a>4 | Martin Kleppmann, "A Critique of the CAP Theorem", 2015 [link](https://arxiv.org/pdf/1509.05393) | `read` |
| <a id="r5"></a>5 | Martin Kleppmann, "Please stop calling databases CP or AP", May 11, 2015 [link](https://martin.kleppmann.com/2015/05/11/please-stop-calling-databases-cp-or-ap.html) | `read` |
| <a id="r6"></a>6 | etcd 3.6 documentation, "Failure modes" [link](https://etcd.io/docs/v3.6/op-guide/failures/) | `read` |
| <a id="r7"></a>7 | etcd 3.6 documentation, "etcd API guarantees" [link](https://etcd.io/docs/v3.6/learning/api_guarantees/) | `read` |
| <a id="r8"></a>8 | etcd 3.6.6, README of `etcdctl` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.6.6/etcdctl/README.md) | `read` |
| <a id="r9"></a>9 | Apache Cassandra 5.0.6, "CQL Binary Protocol v5" [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/doc/native_protocol_v5.spec) | `read` |
| <a id="r10"></a>10 | Apache Cassandra 5.0.6, `UnavailableException.java`, and `ReplicaPlans.java` in the folder `locator`, which checks before sending [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/exceptions/UnavailableException.java) | `read` |
| <a id="r11"></a>11 | Apache Cassandra 5.0.6, `RequestTimeoutException.java` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/exceptions/RequestTimeoutException.java) | `read` |
| <a id="r12"></a>12 | Apache Cassandra 5.0.6, `cassandra.yaml` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/conf/cassandra.yaml) | `read` |
| <a id="r13"></a>13 | Apache Cassandra 5.0 documentation, "Dynamo" [link](https://cassandra.apache.org/doc/5.0/cassandra/architecture/dynamo.html) | `read` |
| <a id="r14"></a>14 | DeCandia and others, "Dynamo: Amazon's Highly Available Key-value Store", SOSP 2007 [link](https://www.allthingsdistributed.com/files/amazon-dynamo-sosp2007.pdf) | `read` |
| <a id="r15"></a>15 | MongoDB manual, "Replica Set Elections", opened in December 2026 [link](https://www.mongodb.com/docs/manual/core/replica-set-elections/) | `read` |
| <a id="r16"></a>16 | MongoDB manual, "Default MongoDB Read Concerns/Write Concerns", opened in December 2026 [link](https://www.mongodb.com/docs/manual/reference/mongodb-defaults/) | `read` |
| <a id="r17"></a>17 | MongoDB manual, "Read Concern linearizable", opened in December 2026 [link](https://www.mongodb.com/docs/manual/reference/read-concern-linearizable/) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17 manual, "Replication" [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r19"></a>19 | Eric Brewer, "Spanner, TrueTime & The CAP Theorem", Google, 2017 [link](https://static.googleusercontent.com/media/research.google.com/en//pubs/archive/45855.pdf) | `read` |
| <a id="r20"></a>20 | GitHub, "October 21 post-incident analysis", October 30, 2018 [link](https://github.blog/2018-10-30-oct21-post-incident-analysis/) | `read` |
| <a id="r21"></a>21 | Patrick O'Neil, "The Escrow Transactional Method", ACM TODS, December 1986 [link](https://doi.org/10.1145/7239.7265) | `lit` |
| <a id="r22"></a>22 | David Morrison, "New York credit union hit for $15 million post 9/11 fraud sticks by decision", Credit Union Times, August 13, 2002 [link](https://cutimes.com/2002/08/13/new-york-credit-union-hit-for-15-million-post-911-fraud-sticks-by-decision) | `read` |
| <a id="r23"></a>23 | David Morrison, "Municipal CU's ATM fraud fallout continues", Credit Union Times, August 27, 2002 [link](https://cutimes.com/2002/08/27/municipal-cus-atm-fraud-fallout-continues-experts-looking-for-answers) | `read` |
| <a id="r24"></a>24 | Ivan Schneider, "Municipal Credit Union Gets Looted $20 At A Time", Bank Systems & Technology, October 4, 2002 [link](https://banktech.com/municipal-credit-union-gets-looted-%2420-at-a-time-/d/d-id/1289042.html) | `read` |
| <a id="r25"></a>25 | CBS News, "9/11: N.Y. Credit Union Looted", August 6, 2002 [link](https://www.cbsnews.com/news/9-11-ny-credit-union-looted/) | `read` |
| <a id="r26"></a>26 | Credit Union Times, "Municipal CU opens high-tech back-up facility", October 2, 2002 [link](https://cutimes.com/2002/10/02/municipal-cu-opens-hightech-backup-facility-cu-leaders-say-criticism-of-disaster-recovery-plan-too-harsh) | `read` |
| <a id="r27"></a>27 | C. Richard Wagner, director of the credit union, letter "Setting the Record Straight on 'Stolen' Money", Credit Union Times, April 26, 2005 [link](https://cutimes.com/2005/04/26/setting-the-record-straight-on-stolen-money) | `read` |
| <a id="r28"></a>28 | Cloudflare, "A Byzantine failure in the real world", November 2020 [link](https://blog.cloudflare.com/a-byzantine-failure-in-the-real-world/) | `read` |
| <a id="r29"></a>29 | Apache Cassandra 5.0.6, `cqlshmain.py` [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/pylib/cqlshlib/cqlshmain.py) | `read` |
| <a id="r30"></a>30 | etcd 3.6.6, `server/embed/config.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.6.6/server/embed/config.go) | `read` |
| <a id="r31"></a>31 | Apache Cassandra 5.0 documentation, "Data Manipulation" [link](https://cassandra.apache.org/doc/5.0/cassandra/developing/cql/dml.html) | `read` |
| <a id="r32"></a>32 | Apache Cassandra 5.0 documentation, "Read repair" [link](https://cassandra.apache.org/doc/5.0/cassandra/managing/operating/read_repair.html) | `read` |
| <a id="r33"></a>33 | Apache Cassandra 5.0.6, `StorageProxy.java`, which sends reads with `SERIAL` through Paxos [link](https://raw.githubusercontent.com/apache/cassandra/cassandra-5.0.6/src/java/org/apache/cassandra/service/StorageProxy.java) | `read` |
