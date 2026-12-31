<!-- AD-08.54 | deep | M -->
# Failover & Promotion
`AD-08.54` [Distributed Systems](../../README.md) › Replication › Replication Mechanics · about 64 minutes

One computer takes all the changes, others keep copies. When the first one falls silent, a copy has to take over: that's a **failover**, and making the copy the new chief is its **promotion**. Every shop, bank and chat that must not stop depends on it. After this page you can say what has to happen in which order, compute how long it lasts and what it loses, run one with two real database servers, and stop the old chief from coming back as a second one.

**Needs**: [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md), [Synchronous vs Asynchronous Replication](../synchronous-vs-asynchronous-replication/README.md). **Leads to**: [Split Brain](../../failure-models/split-brain/README.md), [Leader Election](../../coordination-services/leader-election/README.md), [RPO & RTO](../../../reliability-performance/disaster-recovery/rpo-rto/README.md), [Failover Drills](../../../reliability-performance/disaster-recovery/failover-drills/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Quarter to Eight</a></td><td>How long one waits for somebody who may be ill or only late</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Two Queens, One Throne</a></td><td>What goes wrong when only the new one is told</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Porter</a></td><td>Why the door comes before the stage</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Stage to Database</a></td><td>The same evening among computers, and the words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Planning a Failover -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Planning a Failover</h3>
    <h8>Seconds, doors, candidates</h8></td>
    <td nowrap><code>FO-05</code></td><td><a href="#fo-05">Where the Seconds Go</a></td><td>Which step takes how long, and what users see meanwhile</td></tr>
    <tr><td nowrap><code>FO-06</code></td><td><a href="#fo-06">Patience</a></td><td>How long to wait before silence counts as death</td></tr>
    <tr><td nowrap><code>FO-07</code></td><td><a href="#fo-07">Fencing</a></td><td>Four ways to lock the door, and who still gets through each</td></tr>
    <tr><td nowrap><code>FO-08</code></td><td><a href="#fo-08">Candidate Selection</a></td><td>Who may take over, and when nobody should</td></tr>
    <tr><td nowrap><code>FO-09</code></td><td><a href="#fo-09">Automatic or by Hand</a></td><td>When a machine should decide alone, and what must hold it back</td></tr>
    <tr><td nowrap><code>FO-10</code></td><td><a href="#fo-10">Planned Switchover</a></td><td>The same change with nobody ill: no loss and two seconds of waiting</td></tr>
    <tr><td nowrap><code>FO-11</code></td><td><a href="#fo-11">Patroni, Orchestrator & Cloud Services</a></td><td>What existing tools do about each step</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- In Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>In Slow Motion</h3>
    <h8>Second by second</h8></td>
    <td nowrap><code>SM-12</code></td><td><a href="#sm-12">One Takeover in Slow Motion</a></td><td>Each step with its time, from T1 to the first new write</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">The Same Night without a Fence</a></td><td>Two histories, and why they can't be put together again</td></tr>
    <!-- Timelines -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Timelines</h3>
    <h8>Epochs on disk</h8></td>
    <td nowrap><code>TI-14</code></td><td><a href="#ti-14">Timeline History File</a></td><td>The 42 bytes that say which history is the right one</td></tr>
    <tr><td nowrap><code>TI-15</code></td><td><a href="#ti-15">pg_rewind</a></td><td>How L forgets its own end and follows F1, without copying 2 TB</td></tr>
    <!-- What's Lost -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>What's Lost</h3>
    <h8>Counted, not guessed</h8></td>
    <td nowrap><code>LO-16</code></td><td><a href="#lo-16">Measured: Loss & Downtime</a></td><td>How many confirmed writes were missing in twelve real takeovers</td></tr>
    <tr><td nowrap><code>LO-17</code></td><td><a href="#lo-17">Vanished Commits</a></td><td>What Ana and Bruno see, and how one gets lost writes back</td></tr>
    <tr><td nowrap><code>LO-18</code></td><td><a href="#lo-18">Reused Numbers</a></td><td>Why two customers can get the same order number</td></tr>
    <!-- Clients -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Clients</h3>
    <h8>The slowest step</h8></td>
    <td nowrap><code>CL-19</code></td><td><a href="#cl-19">Client Reconnection</a></td><td>Why some programs still write to the old leader after hours</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>One company, six years apart</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">GitHub, September 2012</a></td><td>A takeover because of load, and numbers that meant somebody else</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">GitHub, October 21, 2018</a></td><td>43 seconds without a line, and 24 hours and 11 minutes of repair</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Leader, Two Followers & a Monitor</a></td><td>From a dead leader to a fence that holds</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>A hasty monitor kills a healthy leader</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four tasks from easy to hard, with answers that ran</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>The most expensive mistakes in one line each</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page, each with its counterpart in the theater</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A full theater, a queen who isn't there, and a door that nobody thinks of. No computer needed.

<a id="id-01"></a>
## `ID-01` Quarter to Eight
<!-- The Idea | A scene | How long one waits for somebody who may be ill or only late -->
The house is full, and at eight the curtain goes up. It's a quarter to eight, and Vivian's dressing room is empty. She plays the queen.

![A full theater seen from the balcony. The red curtain is closed and lit, the audience is waiting](./figures/curtain.jpg)
*Figure 1: In a quarter of an hour somebody has to stand behind this curtain as the queen. Photo: Kurt Kaiser, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Theater_Show.jpg). Cropped and scaled down.*

Barnaby is the stage manager: he decides what happens behind the curtain. He calls Vivian. No answer. Is she ill? Is she sitting in a train with an empty phone, five minutes away? **From where he stands, both look exactly the same: silence.**

If he gives up after the first call, he replaces a queen who comes through the door a moment later. If he waits until he's sure, the audience goes home. So he has made himself a rule: a call every two minutes, and after the fifth one without an answer he decides. The first is at 7:45, the fifth at 7:53, and at 7:55 there's still no answer to it.

Two others know the role. The play still changes a little from rehearsal to rehearsal, and each change has a number.

- **Ottilie** is in the building. She has learned changes 1 to 40, everything up to yesterday noon.
- **Philippa** lives in another town. She knows last week's version, changes 1 to 35.
- **Vivian** knows all 42. Numbers 41 and 42 came in yesterday's evening rehearsal, and she hasn't shown them to anybody yet.

Whoever goes on tonight, something is missing. With Ottilie it's two changes, with Philippa seven. Barnaby takes Ottilie.

<a id="id-02"></a>
## `ID-02` Two Queens, One Throne
<!-- The Idea |  | What goes wrong when only the new one is told -->
He could make a mistake now, and it's a very natural one. He could think only of the stage.

![Four pictures. At five to eight Barnaby makes Ottilie the queen. At eight she plays. At twenty past eight Vivian runs in through the open stage door. In the third act two queens stand on the stage, and the duke asks what he should do: one lets him stay, the other banishes him](./figures/queens.svg)
*Figure 2: Every single step was reasonable. Nobody told Vivian that she isn't the queen tonight.*

Vivian was never ill. Her train had stopped in a tunnel. At twenty past eight she runs through the stage door, out of breath, already in costume, and goes on. Why shouldn't she? She's the queen, and nobody has told her otherwise.

In her version change 41 says that the duke may stay. Ottilie doesn't know that one, so she has made up an ending of her own this evening: the duke is banished. Now both stand there, and each is right in her own version. The two versions can't be mixed. The duke can't stay and go.

<a id="id-03"></a>
## `ID-03` The Porter
<!-- The Idea |  | Why the door comes before the stage -->
What Barnaby really does has two more steps. They're the reason why he has been stage manager for twenty years.

![Four pictures. Barnaby asks the wardrobe whether anybody has heard from Vivian. He tells the porter that no other queen may pass. At eight a slip in every program says Tonight: Ottilie. At twenty past eight the porter stops Vivian, and she learns Ottilie's version first](./figures/porter.svg)
*Figure 3: First the old queen can't act any more. Only then the new one may.*

| Time | What he does | Why |
|---|---|---|
| 7:55 | decides that she counts as missing | five calls, no answer |
| 7:56 | asks the wardrobe and the box office whether anybody has heard from her | perhaps only his own phone is broken |
| 7:57 | tells the porter: nobody else in a queen's costume may pass | **from here on there can't be two** |
| 7:58 | chooses Ottilie and not Philippa | she knows more |
| 7:59 | sends her on: "You're the queen" | |
| 8:00 | has a slip put into every program: "Tonight: Ottilie" | so that everybody knows who counts |

At 8:20 Vivian does come, and the porter stops her. She's angry for a minute. Then she sits down with the script and learns the version that has been played tonight. Her changes 41 and 42 are crossed out. If the author still wants them, he can add them again tomorrow, with new numbers, after a look at what they do to tonight's ending.

**A takeover has two halves, and people forget the first one: make sure that the old one can't act any more, and only then let the new one act.**

<a id="id-04"></a>
## `ID-04` From Stage to Database
<!-- The Idea |  | The same evening among computers, and the words for it -->
Ana has 500 euros in her account and sends Bruno 100. A computer writes that down. It's called the **leader**, because every change goes to it. Another computer in another building, the **follower**, copies each change a moment later. A program, the **monitor**, asks the leader every two seconds whether it's still there. And there's a switch for the leader's electricity, with a line of its own, so that the monitor can use it even when nothing else gets through.

One night the leader is silent. The monitor stands where Barnaby stood. It can't know whether the leader is dead or whether only the line to it is broken. In the second case the leader is well, and it goes on telling everybody who can still reach it: "done."

![Ana's phone, a leader and a follower, a power switch and a monitor. The monitor first has the switch cut the leader's power, then tells the follower to lead. The phone goes to the follower afterwards](./figures/roles.svg)
*Figure 4: The numbers on the monitor's arrows are the whole subject. Arrow 1 comes before arrow 2.*

| Word | In the theater | In plain words |
|---|---|---|
| **Leader** | the queen on stage: Vivian, then Ottilie | the computer that takes in every change |
| **Follower** | Ottilie and Philippa before eight | a computer with a copy, ready to take over |
| **Failover** | the whole quarter of an hour | another computer takes over because the leader is silent |
| **Promotion** | "You're the queen" | the moment in which a follower becomes the leader |
| **Fence** | the porter | whatever makes sure that the old leader can't act any more, here the power switch |
| **Unreplicated writes** | changes 41 and 42 | what only the old leader had |
| **Epoch** | "Tonight: Ottilie" | a number that says whose turn it is, one higher after each takeover |
| **Split brain** | two queens in the third act | two computers that both believe they lead |

**Where the picture stops being true.** Two queens on one stage see each other at once, and so does the audience. Two leaders in two buildings don't. Each works on in peace, and the damage is found hours later. Also, Vivian in her tunnel can't play for anybody. A leader that's cut off can: whoever sits in its own building still reaches it, and gets one "done" after the other that nobody else will ever hear of. And a theater has one stage door. A computer has many, so the surest porter is the one who switches its power off.

**Where you've met it.** Before a pilot hands the plane to the other one, both say it aloud: "You have control." "I have control." That's a planned takeover, and there's never a second with two or with none. When a banking app says "please try again in a moment" and works again half a minute later, you may have watched an unplanned one.

**In one breath**: when the computer in charge falls silent, nobody can tell whether it's dead or only out of reach. So somebody waits a while, makes sure that the old one can't act any more, and only then puts the copy that knows most in charge. What the old one hadn't passed on yet is lost, unless a human finds it later.

How long is "a while", and what if the computer that needs a porter has no such switch?

# Level 2: How it works
The theater is a database now. A minute there is a second here: the curtain that went up after a quarter of an hour is the first new write after 15 seconds.

These words come up from here on:

- A **server** is a computer that works for others over a network. **L** is the leader (Vivian), **F1** the follower in another building of the same city (Ottilie), **F2** the one in Frankfurt, on another continent (Philippa).
- A **client** is a program that asks a server, for example the bank's app. It holds a **connection**, a line that stays open for many questions. Programs keep a number of them ready, the **pool**.
- A **transaction** is a group of changes that count all together or not at all. **Commit** is its last step. Ours is **T1**: Ana sends Bruno 100.00. A **write** is any transaction that changes something.
- The **log** is the file into which a leader writes every change, one record behind the other. Followers get this log and nothing else. A place in it is a **position**, such as `0/5A3F8210`, counted in bytes and written with the digits 0 to 9 and A to F. A higher position means: knows more.
- **Lag** is how far a follower is behind, in seconds or in bytes. **Standby** is another word for a follower that waits to take over.
- With **asynchronous** replication the leader says "yes" before a follower has the change. With **synchronous** replication it waits.
- To **fence** a server means to make sure that it can't write any more, whatever it believes itself.
- An **epoch** counts the leaders. PostgreSQL, the database of our examples, calls it **timeline**. L leads in epoch 1, F1 in epoch 2.
- A **cache** keeps things in fast memory so that they needn't be fetched again. After a start it's empty, and everything is slow until it has filled.
- **DNS** is the network's telephone book: it turns a name such as `db.shop.example` into an address.

![Clients and the monitor on the left. Building A holds a payout job, the leader L and a power switch on a second network. F1 stands in building B, F2 in Frankfurt](./figures/parts.svg)
*Figure 5: The payout job stands in L's own building. When building A is cut off, it's the only one that still reaches L, and it will matter.*

This is the way of a failover:

1. **Detect.** The monitor asks L every 2 seconds. When five questions in a row stay without an answer, L is suspected.
2. **Confirm.** It asks F1 and F2 whether they still hear L. Perhaps only the monitor's own line is broken.
3. **Fence.** L's power is switched off through a second network, and the switch answers "off".
4. **Choose.** The follower with the highest position is taken.
5. **Promote.** F1 stops following, starts epoch 2 and takes writes.
6. **Redirect.** The clients learn the new address, and F2 is told to follow F1 from now on. Until F2 has caught up, F1 has no fresh copy.
7. **Repair**, later and without haste. L comes back as a follower, and somebody looks at what was lost.

## Reference database
| Parameter | Value | Origin |
|---|---|---|
| Leader L, followers F1 and F2 | building A, building B in the same city, Frankfurt. 2 TB each | set |
| Replication | asynchronous | set |
| Writes | 5,000 commits/s, 2 KB of log each = 10 MB/s | set |
| Of these, the payout job in building A | 100 commits/s | set |
| This night F1 is behind by | 0.2 s, because the nightly jobs fill the line | set |
| This night F2 is behind by | 3 s | set |
| Monitor | a question every 2 s, an answer is due before the next one, five misses | set |
| Confirm, fence, choose, promote, redirect | 1 s each | set |
| Client | gives up on a write after 1 s, then looks the address up again | set |
| Short silences of a healthy leader | 300 a year, half of them under 0.5 s, a few much longer (lognormal, σ = 1) | set |
| Real deaths of a leader | 2 a year | set |
| Takeover by a human | 5 minutes at the desk, 30 minutes at night | set |
| Planned switchover | 2 s without writes | set |
| T1 | confirmed at 03:11:59.9, its first record lies at `0/5A3F8210` | set |
| The line of building A | cut at 03:12:00, works again at 03:12:35 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="fo-05"></a>
## `FO-05` Where the Seconds Go
<!-- Planning a Failover | Seconds, doors, candidates | Which step takes how long, and what users see meanwhile -->
From the cut to the first new write it takes 15 seconds. Most of it isn't work. It's waiting for certainty.

![A bar for each step over 15 seconds. Detect takes the first 10, then confirm, fence, choose, promote and redirect take one second each](./figures/seconds.svg)
*Figure 6: The database needs one second of the fifteen. Ten go to the question whether L is dead at all.*

During this time every write from outside gets an error: 15 × 4,900 = **73,500 writes** (**calc**, `night.py`). Reads can go on at F1 and F2 if the program allows answers that are a little old.

How much a year is that? Four such nights are 4 × 15 = 60 seconds. A system that promises to be up 99.99 % of the time may be down for 52.6 minutes a year. So the seconds of a clean failover are cheap. Expensive are the ones that need a human at night, and those that go wrong.

<a id="fo-06"></a>
## `FO-06` Patience
<!-- Planning a Failover |  | How long to wait before silence counts as death -->
Barnaby's rule was five calls, two minutes apart. Why not two calls? Because most silences end by themselves. A network is overloaded for a second, or a server stands still while its host computer is busy.

With 300 such silences a year and two real deaths, as in the table above, patience buys this:

![A falling curve on logarithmic axes. With 0.2 seconds of patience there are about 250 false takeovers a year, with 10 seconds one in 20 months](./figures/patience.svg)
*Figure 7: Up to about ten seconds every second of patience saves many false takeovers. After that it saves almost none. Line computed, dots played through, by detection.py.*

```
$ python3 detection.py
patience | false takeovers a year  | seconds without a leader a year
       s | computed | played      | real deaths | false ones |   both
     0.2 |   253.95 |   254.05    |          10 |       1270 |   1280
     0.5 |   162.81 |   163.00    |          11 |        814 |    825
       1 |    83.83 |    83.96    |          12 |        419 |    431
       2 |    30.28 |    30.19    |          14 |        151 |    166
       5 |     4.27 |     4.25    |          21 |         21 |     42
       8 |     1.17 |     1.15    |          28 |          6 |     33
      10 |     0.59 |     0.60    |          32 |          3 |     35
      20 |     0.05 |     0.05    |          54 |          0 |     54
      30 |     0.01 |     0.01    |          76 |          0 |     76
      60 |     0.00 |     0.00    |         142 |          0 |    142
```

One row by hand. With five questions every 2 seconds, a silence under 8 seconds can't swallow all five, and one over 10 always does. Of all silences 0.28 % are longer than 8 seconds and 0.14 % are longer than 10. In between chance decides, so about 0.2 % of 300, or 0.6 a year, end in a takeover for nothing.

The last column is smallest at 8 to 10 seconds, and 5 doesn't look much worse. But it only counts seconds. **A false takeover also loses writes**, because it's a real one for the data. So one stays on the patient side. Common tools do the same: by default MongoDB waits for 10 seconds, [[24]](#r24) Patroni for PostgreSQL and Sentinel for Redis for 30. [[5]](#r5)[[25]](#r25) And how long silences last is assumed here, not measured. If yours have more long ones among them, the best patience is longer. So log the silences of your own leader before you choose.

Better than more patience is a second pair of eyes. Orchestrator, a tool for MySQL, calls a leader dead only if it can't reach it itself **and** the followers say that they've lost it too. [[1]](#r1) That's Barnaby's question to the wardrobe. It adds a second to the wait, and it finds one kind of false alarm: the monitor's own broken line. It doesn't replace the wait, because a leader that stands still for five seconds is silent for its followers too. And it doesn't help when the leader's building is cut off as a whole, as in our night. Then all agree, and the leader is alive all the same.

How such suspicion is computed belongs to [Failure Detectors & Heartbeats](../../coordination-services/failure-detectors-heartbeats/README.md).

<a id="fo-07"></a>
## `FO-07` Fencing
<!-- Planning a Failover |  | Four ways to lock the door, and who still gets through each -->
The porter is the step that gets left out, because on a good day nobody notices that he's missing. If L is really dead, there's nobody to stop. PostgreSQL's manual says plainly that one needs a way to tell the old leader that it isn't one any more, and gives its rough name: **STONITH**, "Shoot The Other Node In The Head". [[2]](#r2)

There are four common fences, and they don't stop the same people:

- **New address**: DNS or a list points to F1 now. That's a signpost and not a lock.
- **Doorman**: all clients go through a program in between, a **proxy**, and it lets nobody through to L any more.
- **Own time limit**: L may lead only as long as the monitor renews its permission, a [lease](../../coordination-services/leases/README.md). Without a new one it stops by itself. The monitor waits until that time is over for certain.
- **Power off**: a switch that obeys the monitor over a second network cuts L's electricity. In a cloud the provider's programming interface does the same to a [virtual machine](../../../cloud/compute/virtual-machines/README.md).

![A row of blue sockets at the bottom of a computer cabinet. Two of them are in use, and a cable leads into the strip from the right](./figures/power-switch.jpg)
*Figure 8: A power strip whose sockets are opened and closed by a computer, one by one. Two are in use here. For a database it's the last word: whatever L believes, without electricity it writes nothing. Photo: Davidbatet, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Active_Power_Distribution_Unit.JPG). Scaled down.*

![A table of five kinds of writers and four fences. A new address stops only clients that look it up. A doorman also stops old connections from outside. The own time limit and power off also stop the job next to L](./figures/fences.svg)
*Figure 9: Only the two on the right stop somebody who stands next to L. Each of them has a hole of its own.*

The two orange fields are the holes. A program that hangs can't look at its own time limit. When it wakes up, it may finish one more write before it notices. A **watchdog** closes this: a small timer in the machine that restarts it by force if nobody winds it up again in time. And a server whose power comes back starts as what it was. So it has to ask who leads **before** it takes its first write.

**If the switch doesn't answer, there's no promotion.** "I sent the command" isn't a fence. Only "it's off" is one.

A fifth way, the strongest, works when the data lies in a store that all leaders share. Each write carries its leader's epoch, and the store remembers the highest one that it has seen and refuses anything lower. A number used like this is called a [fencing token](../../coordination-services/distributed-locks-fencing-tokens/README.md). It doesn't help here: L writes to its own disk, and that disk belongs to L and refuses nothing. [Raft](../../consensus/raft/README.md), a method by which several servers agree on one log, has this fence built in. There a write counts only when more than half of the servers accept it, two of three or three of five, and they refuse an old leader.

<a id="fo-08"></a>
## `FO-08` Candidate Selection
<!-- Planning a Failover |  | Who may take over, and when nobody should -->
Barnaby took the one who knew more. With real positions, and L's end of the log at the moment of the cut:

```
$ python3 night.py positions
server | behind | log ends at | missing commits
L      |    0 s |  0/5A4EC450 |       0
F1     |  0.2 s |  0/5A303FD0 |   1,000
F2     |    3 s |  0/588500D0 |  15,000
```

One row by hand: F1 is 0.2 s behind, that's 0.2 × 5,000 = 1,000 commits or 2,000,000 bytes. `5A4EC450` minus 2,000,000 is `5A303FD0`. T1 begins at `5A3F8210`. That's a higher position, so it comes after the end of F1's log, and F1 doesn't have it.

The rules, in this order:

1. **The newest epoch first, then the highest position.** A server that comes back from an older epoch can have a longer log and still be wrong ([Exercise 1](#by-24)).
2. **What has reached its disk counts**, not only what it has already put into its tables. It finishes that before it takes over.
3. **Near enough.** F2 has only the wrong place: every write from the city would cross an ocean and back.
4. **The same settings**, size and version as L. A small follower takes over and falls over.
5. **Nobody, if the gap is too large.** If only F2 is left, the choice is 15,000 lost commits or a longer night. That's a decision for the owner of the data, made beforehand and written down.

Before the choice, the followers must get nothing more from L. With L's power off that's so by itself. With another fence, make sure of it. Otherwise the position that you compared isn't the one that you promote. If the winner isn't the one with the most, the others have to be [rewound](#ti-15) too.

With one synchronous follower the rule is simpler: the one whose "I have it" was awaited has everything that got a yes. If L waits for whichever of two followers answers first, you must ask both, because nobody has noted which one it was for the last commit.

By hand, with PostgreSQL, choosing, promoting and turning F2 around are a few commands. The fence isn't among them: PostgreSQL has none. In the names of its functions `wal` is the log and `lsn` a position in it.

```sql
-- on F1 and F2, after the fence: what has arrived?
SELECT GREATEST(pg_last_wal_receive_lsn(), pg_last_wal_replay_lsn());
-- on F1: wait for no follower that isn't there, then lead
ALTER SYSTEM SET synchronous_standby_names = '';
SELECT pg_reload_conf();
SELECT pg_promote();
-- on F2: follow F1 from now on
ALTER SYSTEM SET primary_conninfo = 'host=f1 user=replicator application_name=f2';
SELECT pg_reload_conf();
```

**Why two positions?** The first is what has been received, the second what has been applied. Normally the first is ahead. But a follower that was restarted while L was gone starts its count of the received at the beginning of a 16 MB file. In a trial with version 17 such a follower said `0/4000000` received and `0/4028B70` applied. Whoever compares only the first passes over the better candidate.

**Why the empty list?** It matters if L waited for F1, with `synchronous_standby_names = 'f1'`. F1 usually has the same line in its own settings, because it began as a copy of L. As a leader it then waits for a follower called f1, which is itself, and in the trial its first commit hung. With the empty list F1 leads without a synchronous follower. That's a state for tonight and not for good: as soon as L or another near follower has caught up, put its name there.

Turning F2 around works because F2 has less than F1. A follower that's ahead of the new leader is refused, just as L will be. F1 also has to keep its log until F2 and L have fetched it. `wal_keep_size` or a [replication slot](../../replication-topologies/single-leader-replication/README.md) does that.

<a id="fo-09"></a>
## `FO-09` Automatic or by Hand
<!-- Planning a Failover |  | When a machine should decide alone, and what must hold it back -->
A machine needs 15 seconds. For a human at night we assume 30 minutes (**set**): wake up, log in, understand, dare. Over a year with two real deaths that's half a minute against an hour (**calc**: 2 × 15 s, 2 × 30 min).

| Let a machine do it, if | Let a human decide, if |
|---|---|
| the fence is certain, and it has been tried | nobody can say for sure that the old one is off |
| a synchronous follower stands nearby, so nothing is lost | the takeover throws away confirmed writes that can't be repeated |
| the new leader can do the work from where it stands | it stands far away or is much smaller |
| it happens on single servers, a few times a year | half the building is dark, and nobody knows why |

Whoever automates it needs **a brake**. If a leader fails because there's too much work, the next one gets the same work, with an empty memory cache, and fails too. The monitor would then pass the crown around in circles. So after one automatic takeover the next one is blocked for a while. Orchestrator's documentation sets one hour. [[3]](#r3) GitHub met this circle in [2012](#rc-20).

And it needs a **maintenance switch**: a restart on purpose looks like a death.

<a id="fo-10"></a>
## `FO-10` Planned Switchover
<!-- Planning a Failover |  | The same change with nobody ill: no loss and two seconds of waiting -->
Most changes of leader aren't accidents. A server gets new memory or a new version. Then the old leader can help, and that changes everything:

```mermaid
sequenceDiagram
    participant C as Clients
    participant L
    participant F1
    Note over L: takes no more writes
    L->>F1: the rest of the log
    F1->>L: I have it all
    Note over F1: checked, epoch 2,<br/>takes writes
    C->>F1: next write
    Note over L: follows F1
```
*Figure 10: "You have control." "I have control." Nothing is lost, because L stops before F1 starts.*

F1 is 0.2 s behind, so the rest arrives quickly, and closing connections and the new address take longer: about 2 seconds in all. `build/step5.py` runs it. When a PostgreSQL leader is shut down normally, it does the middle part by itself: it sends what's left, its last record included, waits until the follower has it, and only then exits. [[4]](#r4) **But it only waits for followers that are connected at that moment.** Two real servers show it. L confirms 100 rows and is then shut down normally, once with a whole line and once with a cut one:

```
$ python3 histories.py stop
line whole:  L says "shut down". F1 is past L's last checkpoint: yes  rows at F1: 100 of 100
line cut:    L says "shut down". F1 is past L's last checkpoint: NO   rows at F1: 0 of 100
```

In both cases L stops within a moment and reports nothing unusual. (Here the cut closes the connection. If a line dies without a word, L still believes in it and waits, until `wal_sender_timeout` ends that after 60 s by default. [[26]](#r26) Then it stops just as calmly.) So check before you promote: `pg_controldata` on the stopped L prints its "Latest checkpoint location", and `pg_last_wal_receive_lsn()` on F1 has to be higher. If it isn't, start L again and don't promote. Afterwards L comes back as a follower of F1, with an empty file `standby.signal` in its folder and F1's address in `primary_conninfo`.

Do it at noon every few weeks, on purpose. It's the only honest test of whether F1 has the right settings and whether all clients find it. PostgreSQL's manual gives the same advice. [[2]](#r2)

<a id="fo-11"></a>
## `FO-11` Patroni, Orchestrator & Cloud Services
<!-- Planning a Failover |  | What existing tools do about each step -->
Nobody has to build the monitor. Patroni is a program that runs next to each PostgreSQL server and does Barnaby's work. Orchestrator does it for MySQL from outside. Cloud providers do it behind the scenes. But everybody has to know which of the steps their tool takes, and which one it leaves to them.

| | Decides that L is dead | Fence | What may be lost |
|---|---|---|---|
| **Patroni** (PostgreSQL) | L's permission in a small separate store runs out, after 30 s by default [[5]](#r5) | L's own time limit: Patroni stops the database if it can't renew. A watchdog can be added [[6]](#r6) | what F1 lacks, see below |
| **Orchestrator** (MySQL) | it and L's followers have all lost L [[1]](#r1) | none by itself, you attach your own command | what the best follower lacks |
| **Amazon RDS Multi-AZ** | the provider | the provider's | nothing that got a yes should be: its standby is synchronous [[7]](#r7). Typically 60 to 120 s [[8]](#r8) |
| **Amazon Aurora** | the provider | the provider's. Leader and followers share one store | nothing that this store has confirmed. Typically back in under 60 s, often under 30 [[9]](#r9) |
| **Raft** inside the database | a follower stops hearing it, and more than half of the servers vote for a new one | built in | nothing that got a yes |

**Dead machine or dead program?** The 30 seconds hold when L's whole machine falls silent, or Patroni on it. If only PostgreSQL crashes, Patroni first tries to start it again there, for up to 300 s by default (`primary_start_timeout`). [[5]](#r5) That's often right, since nothing is lost that way. But whoever has promised 30 seconds should know it.

**The monitor itself mustn't be alone.** If one computer decides, its own broken line makes the wrong decision, and its own death means that nobody decides. So Patroni's store usually runs on three or five machines, and more than half of them have to agree. Orchestrator can be set up the same way.

**A limit that says less than it seems to.** Patroni has the setting `maximum_lag_on_failover`: a follower that's further behind may not take over. In the manual's words the real worst case is that limit **plus everything written in the last `ttl` seconds** (the 30 seconds of the table), because L's position is only noted now and then. [[10]](#r10) With its default of 1 MiB, about a million bytes, [[11]](#r11) and our 10 MB/s:

```
$ python3 night.py patroni
Patroni's bound:  1,048,576 + 30 x 10,000,000 = 301,048,576 bytes = 150,524 commits
```

So a limit of about one megabyte can allow a loss of three hundred, some 150,000 commits. That's the worst case. On average the noted position is only 5 s old, half of Patroni's round of 10 s, which makes about 51 MB. In our night F1 lacks 2 MB, more than the limit, and would most likely be let through all the same: L's last noted position is some seconds old, and F1 is long past it. The loss would be the 1,000 commits that F1 lacks, plus what L confirms until it's stopped. Whoever may lose nothing takes synchronous replication and not a smaller number here. Also, Patroni doesn't compare epochs by default. `check_timeline: true` switches that on. [[10]](#r10)

That's the plan of a takeover. What really happens in those 15 seconds, byte by byte, and what does the night look like if the fence is missing?

# Level 3: Under the hood
Now the same night with real times, real files and a real promotion. PostgreSQL 17 is the example. The two servers of the runs below stand on one laptop and exist only while the program runs.

Four more words are used here:

- **Checkpoint**: a moment at which the database has brought its tables on disk up to its log. After a crash it starts reading the log there.
- **Block** (or page): the 8 KB piece in which PostgreSQL reads and writes its tables.
- **TCP**: the rules by which two computers send each other bytes without gaps. A connection is a TCP connection.
- **Proxy**: a program that stands between clients and servers and passes everything on.

<a id="sm-12"></a>
## `SM-12` One Takeover in Slow Motion
<!-- In Slow Motion | Second by second | Each step with its time, from T1 to the first new write -->
It's 03:11:59.9. L tells Ana's phone "done", and T1 is on L's disk. F1 is 0.2 s behind because of the nightly jobs, so T1 is still waiting at L when an excavator cuts the line of building A.

![Animation in nine steps. L confirms T1, the line is cut, the monitor waits for ten seconds, asks F1 and F2, switches L's power off, chooses F1, promotes it, and the clients find it](./figures/takeover.svg)
*Figure 11: Between second 0 and second 12 the payout job gets a "yes" for every write. Nobody outside the building will ever see one of them.*

| Time | What happens | In the theater |
|---:|---|---|
| -0.1 s | L writes T1 and says yes. F1 doesn't have it yet | change 41 in yesterday's rehearsal |
| 0 s | the line is cut. L is well, clients outside get errors, the payout job goes on | 7:45, the first call |
| 2 to 10 s | five answers are missing, one after the other | 7:47 to 7:55 |
| 11 s | F1 and F2 say that they've heard nothing either | 7:56, the wardrobe |
| 12 s | the power switch answers "off". **Now there can't be two** | 7:57, the porter |
| 13 s | F1 lacks 1,000 commits, F2 15,000. F1 is chosen | 7:58 |
| 14 s | F1 opens timeline 2 and takes writes | 7:59 |
| 15 s | the clients have looked the address up again. First new write | 8:00, the slip |
| 35 s | the line works again, L stays off | 8:20, Vivian at the door |

This cut came just before a question went out. Had it come just after an answer, the first missing one would have been due up to 2 seconds later. So the detection takes 10 to 12 seconds from the cut.

What did it cost? L had 1,000 commits that F1 lacks. And the payout job got another 100 a second until the power went off:

```
$ python3 night.py loss
fence at 12 s:    1,000 + 12 x 100 = 2,200 commits with a yes that F1 doesn't have
no fence, 35 s:  1,000 + 35 x 100 = 4,500, and F1 has 98,000 that L doesn't have
refused in 15 s:  15 x 4,900 = 73,500 writes
```

**The second part of the loss grows until the fence.** Everybody computes the lag. Hardly anybody computes the writes that a leader which is cut off goes on confirming. With synchronous replication there would be hardly any: L would wait for F1's answer and never get it. In PostgreSQL that takes `synchronous_standby_names = 'f1'`, because `synchronous_commit = on` alone waits for no follower. And it's no fence. If the client's own time limit cancels such a wait, PostgreSQL answers with a success and a warning, and the commit stays on L alone ([Canceled Waits](../synchronous-vs-asynchronous-replication/README.md#cw-12)).

<a id="sm-13"></a>
## `SM-13` The Same Night without a Fence
<!-- In Slow Motion |  | Two histories, and why they can't be put together again -->
Now the same cut, and step 3 is left out. "L is dead anyway." At second 14 F1 becomes the leader, at second 15 the clients come. Two servers say yes now.

After 35 seconds the line works again. L has 4,500 commits that F1 has never seen, and F1 has 98,000 that L doesn't know (**calc**, the second line above). And it doesn't end there. Clients with an old connection may find L well and willing, and go on writing to it.

![One line of history splits at position 0/5A303FD0 into two. Above, L goes on with T1 and T2, and Ana has 400. Below, F1 goes on with T3, and Ana has 50](./figures/fork.svg)
*Figure 12: Each branch is correct by itself. Together they spend 550 of Ana's 500 euros.*

Can't one simply add L's commits to F1? For some writes yes, for others there's no right answer. Ana had 500.00. On L she has sent Bruno 100.00, that's T1. Bruno had 200.00 and has sent Chloe 50.00 right after it, that's T2. On F1 nobody knows about either. Ana still sees 500.00 there and sends Chloe 450.00: T3. T1 and T3 were both allowed by the server that was asked. Neither would have been allowed after the other. `histories.py` does exactly this with two real servers, and then tries to enter T1 once more:

```
$ python3 histories.py fork
...
Balances:
  L : Ana  400.00  Bruno  250.00  Chloe  140.00
  F1: Ana   50.00  Bruno  200.00  Chloe  540.00
T1 once more, at F1:
  ERROR:  new row for relation "accounts" violates check constraint "accounts_balance_check"
```

The database refuses, and it's right. Now a person has to decide who carries the 50 euros: the bank, Ana or Bruno. That's the duke who can't stay and go.

What a system with two leaders looks like from the inside, and how one notices it, belongs to [Split Brain](../../failure-models/split-brain/README.md).

<a id="ti-14"></a>
## `TI-14` Timeline History File
<!-- Timelines | Epochs on disk | The 42 bytes that say which history is the right one -->
After "Tonight: Ottilie" everybody knows which queen counts. PostgreSQL has such a slip too. It's a file with one line. Here's what lies on the two disks after the promotion, from the same run. In our night F1's log ends at `0/5A303FD0`, 500 commits before T1. The run leaves these out: F1 ends exactly where T1 begins, so that the two histories are easy to compare.

```
$ python3 histories.py fork
Files of the log at L:  00000001000000000000005A
Files of the log at F1: 00000001000000000000005A 00000002.history 00000002000000000000005A
00000002.history holds: '1\t0/5A3F8210\tno recovery target specified\n'

L, timeline 1, from 0/5A3F8210:
  0/5A3F8210  HOT_UPDATE      transaction 740, row version 4 becomes 7
  0/5A3F8258  HOT_UPDATE      transaction 740, row version 5 becomes 8
  0/5A3F82A0  COMMIT          (time)
  0/5A3F82C8  HOT_UPDATE      transaction 741, row version 8 becomes 9
  0/5A3F8310  HOT_UPDATE      transaction 741, row version 6 becomes 10
  0/5A3F8358  COMMIT          (time)
F1, timeline 2, from 0/5A3F8210:
  0/5A3F8210  END_OF_RECOVERY tli 2; prev tli 1; time (time); wal_level replica
  0/5A3F8248  CHECKPOINT_REDO wal_level replica
  0/5A3F8268  FPI_FOR_HINT    , blkref #0: rel 1663/5/1249 blk 16 FPW
  0/5A3FA288  HOT_UPDATE      transaction 740, row version 4 becomes 7

...
```

**The file `00000002.history`** has three fields with a tab between them: [[12]](#r12)

| Bytes | Field | Means |
|---|---|---|
| `1` | parent timeline | timeline 2 comes out of timeline 1 |
| `0/5A3F8210` | switch point | up to here the two are the same |
| `no recovery target specified` | reason | for people: it was a promotion, not a restore up to a chosen point |

After a second takeover, `00000003.history` has two lines, and so on: the whole family tree in a few bytes. The manual advises to keep these files for ever, they cost nothing. [[13]](#r13)

**The names of the log files** begin with the timeline. That's why old and new can't overwrite each other, not even in a common archive:

![Two file names in three parts of eight digits each. On L 00000001 and on F1 00000002, then on both 00000000 and 0000005A](./figures/filename.svg)
*Figure 13: Position 0/5A3F8210 lies in the 16 MB piece number 5A. That piece exists twice now, and only the first eight digits differ.*

**The records** show how little else differs. At `0/5A3F8210` L has the first half of T1, and F1 has a record that says "end of recovery, timeline 2, before that 1". Even the transaction numbers are the same: 740 is T1 on L and T3 on F1. A position or a number without its timeline says nothing any more.

**Who compares the timelines?** A number stops nobody by itself. In PostgreSQL a follower compares when it fetches the log, and so does `pg_rewind`. A client's `INSERT` carries no timeline, and L asks nobody before it says yes. So timeline 2 keeps L from *following* wrongly, and it doesn't keep L from *leading*. That takes a fence, or a program such as Patroni that looks up who leads.

Sources: [[12]](#r12)[[13]](#r13)

<a id="ti-15"></a>
## `TI-15` pg_rewind
<!-- Timelines |  | How L forgets its own end and follows F1, without copying 2 TB -->
Vivian sits down with the script, crosses out 41 and 42, and learns what was played tonight. For L that's the program `pg_rewind`. Why can't L just follow F1? The same program tries it first:

```
$ python3 histories.py rewind
L as a follower of F1, just so. Its log says:
  new timeline 2 forked off current database system timeline 1 before current recovery point 0/5A3F83F8

pg_rewind:
  pg_rewind: servers diverged at WAL location 0/5A3F8210 on timeline 1
  pg_rewind: rewinding from last common checkpoint at 0/59000080 on timeline 1
  pg_rewind: Done!

L follows F1 now:
  L : Ana   50.00  Bruno  200.00  Chloe  540.00
  F1: Ana   50.00  Bruno  200.00  Chloe  540.00
```

The first message is the fence for followers. L has gone past the point where the new history forks off, so F1's records don't fit behind its own. Records can only be applied, never taken back.

`pg_rewind` goes a way around this: [[14]](#r14)

1. It reads both history files and finds the fork, `0/5A3F8210`.
2. It goes back to the last checkpoint **before** the fork. From there it reads L's own log and notes every block that L has changed.
3. It copies just these blocks from F1. All other files, such as settings and new log files, it copies whole.
4. L starts as a follower. It applies F1's log from that checkpoint on, and afterwards it's the same as F1.

What does that save? Say L's power comes back after 30 minutes:

| Way | Work | Time (**calc**) |
|---|---|---:|
| New copy | 2 TB at 200 MB/s = 10,000 s. Meanwhile 100 GB of new log have come. L applies 50 MB/s while 10 new ones arrive, so 100,000 / 40 = 2,500 s | 12,500 s = 3 h 28 min |
| Rewind | a few blocks and the log of 30 minutes, 1,800 s × 10 MB/s = 18 GB at 200 MB/s = 90 s. With what comes meanwhile 18.9 GB to apply, so 18,900 / 40 = 473 s | 563 s = 9 min 23 s |

(200 and 50 MB/s are the set values of [Single-Leader Replication](../../replication-topologies/single-leader-replication/README.md).)

**Three conditions, all to be met before the night:**

- `wal_log_hints = on`, or the database was created with checksums. PostgreSQL 17 has neither by default. [[14]](#r14) Since version 18 a new database has checksums unless one says no. [[15]](#r15)
- L still has its log back to the last checkpoint **before** the fork, in the run `0/59000080`, which is one file earlier. And F1 has kept the 18 GB for it.
- L was shut down. If it wasn't shut down cleanly, `pg_rewind` first starts it alone for a moment to repair it.

If a rewind breaks off halfway, L's data folder is most likely no longer usable, and only a new copy helps. [[14]](#r14)

**First save, then rewind.** Afterwards T1 and T2 exist nowhere: the last two lines of the run above show the same balances on both. Copy L's whole data folder before you type the command. The log files alone aren't enough: they don't show what was in the rows.

```sh
pg_rewind -D /srv/pg/data --source-server="host=f1 user=postgres dbname=postgres" -R
```

It runs on L, with the database stopped. If F1 shall wait for L later, add `application_name=l` inside the quotation marks. Without it L reports as `walreceiver`, and a list with the name `l` waits for ever. The `-R` makes L a follower of F1. **Without it L starts as a second leader.** The rewind also replaces L's configuration files by F1's, so look at them before the start. [[14]](#r14)

<a id="lo-16"></a>
## `LO-16` Measured: Loss & Downtime
<!-- What's Lost | Counted, not guessed | How many confirmed writes were missing in twelve real takeovers -->
Is the loss really rate times lag? `takeover.py` tries it. One client writes as fast as it can and keeps its own list of every "yes". A line of a chosen length lies between leader and follower. Then all processes of the leader are killed at once and the line is cut, as if the building had gone. A monitor that asks every 0.1 s and gives up after five misses promotes the follower. Then the old leader is rewound, follows, and the roles are swapped for the next run.

```text
$ python3 takeover.py
         |          |     seconds from the kill on      |      |             | unanswered
line, ms | writes/s | detect | fence  | promote | in all | lost | rate x line | but there
     0.3 |     5346 |   0.58 |   0.00 |    0.04 |   0.62 |    4 |           2 | 0 of 1
     0.3 |     2944 |   0.61 |   0.00 |    0.08 |   0.69 |    2 |           1 | 0 of 1
     0.3 |     4664 |   0.60 |   0.00 |    0.04 |   0.64 |    2 |           1 | 0 of 1
    45.0 |     5270 |   0.61 |   0.00 |    0.03 |   0.64 |  221 |         237 | 0 of 1
    45.0 |     5302 |   0.61 |   0.00 |    0.04 |   0.64 |  208 |         239 | 0 of 1
    45.0 |     5274 |   0.58 |   0.00 |    0.03 |   0.61 |  203 |         237 | 0 of 1
   200.0 |     5136 |   0.61 |   0.00 |    0.02 |   0.63 | 1150 |        1027 | 0 of 1
   200.0 |     4948 |   0.59 |   0.00 |    0.04 |   0.62 | 1177 |         990 | 0 of 1
   200.0 |     6102 |   0.61 |   0.00 |    0.03 |   0.64 | 1162 |        1220 | 0 of 1
The leader waits for the follower's disk (synchronous_standby_names = 'f1'):
    45.0 |       22 |   0.62 |   0.00 |    0.04 |   0.66 |    0 |           1 | 0 of 1
    45.0 |       22 |   0.61 |   0.00 |    0.04 |   0.65 |    0 |           1 | 0 of 1
    45.0 |       22 |   0.60 |   0.00 |    0.04 |   0.63 |    0 |           1 | 0 of 1
```

Measured on an Apple M1 Max with PostgreSQL 17.10, both servers on its one internal drive, one client, small tables.

![Dots for nine asynchronous takeovers lie near a rising straight line: a few lost commits at 0.3 ms, about 200 at 45 ms and about 1,000 at 200 ms. Three synchronous ones at 45 ms lie at zero](./figures/lost.svg)
*Figure 14: The loss is the writing rate times the lag. Whoever waits for the follower loses nothing. Measured by takeover.py.*

- **Loss.** It's roughly rate times lag: at 200 ms and about 5,000 writes a second between 1,000 and 1,200 commits, the size of our night. On the two longer lines the count is up to a fifth away from the product, below it at 45 ms and mostly above it at 200 ms. We haven't found out why. The program also checks that it's always the **newest** ones that are missing, without gaps.
- **Synchronous**: 0 of 3 runs lost a commit. The price stands in the second column. One client gets a "yes" every 45 ms, which makes 22 a second.
- **Time.** Nearly all of it is detection: five misses at 0.1 s take about 0.6 s. The first unanswered question goes out up to 0.1 s after the kill, the fifth 0.4 s later, and its answer is due 0.1 s after that. The promotion itself takes a few hundredths of a second. That's an idle little database. A follower that still has to apply a minute of log needs that time on top.
- **The last column** is the write that was on its way when the leader died. The client got no answer. Here it was never there afterwards, but it could be. A program that simply sends it again may pay twice ([Partial Failure](../../failure-models/partial-failure/README.md)).

<a id="lo-17"></a>
## `LO-17` Vanished Commits
<!-- What's Lost |  | What Ana and Bruno see, and how one gets lost writes back -->
In the morning nobody gets an error message. That's what makes this loss so unpleasant. Everybody just sees something that doesn't fit:

| Who | At 03:11:59.9 | At 03:12:15, at F1 | What they think |
|---|---|---|---|
| Ana | "done", 400.00 | 500.00 | "The transfer failed." She sends it again, or spends it elsewhere |
| Bruno | gets a message: 100.00 have come | 200.00 as before | "Ana has taken it back." |
| The mail program | has sent Bruno the message | | nothing. Mails can't be rewound |
| The ledger at F1 | | T1 doesn't exist | nothing. It can't know that something is missing |

The last row matters most: **F1 can't say what it lacks.** Only L's disk knows, and the clients that got a yes. So this is the way to get it back:

1. Leave the database on L off. Copy its whole data folder to another machine.
2. List what L's log holds after the fork. `pg_waldump` shows positions, times and transaction numbers, but for a changed row only its place and not its content. For the content one starts the copy, without any network, and compares its tables with F1's. MySQL's binary log holds the changed rows themselves, if it's set to rows.
3. Sort. Some writes fit without trouble, others have been repeated by the customer, and others clash with what has happened since. [Exercise 3](#by-24) does it for T1 and T2.
4. Enter the first kind again **as new transactions** at F1, each under its old name, so that it can't be entered twice.

How many are there? F1's file `00000002.history` names the position of the fork. Everything after it in L's log is missing at F1, so one counts the COMMIT records there with `pg_waldump`. If L's disk is gone as well, only an estimate is left, from the lag that was recorded shortly before. A value from a minute ago says little: L writes 600 MB in a minute.

<a id="lo-18"></a>
## `LO-18` Reused Numbers
<!-- What's Lost |  | Why two customers can get the same order number -->
Vivian had numbers 41 and 42. If Ottilie's next change is called 41 as well, everybody who has written "see 41" somewhere is wrong now. Databases give out such numbers all day: order 7001, 7002, and so on.

F1 goes on counting where its copy of the counter stands. Whatever L gave out after that is given out again. The numbers have already gone into mails, caches and other databases. There, "order 7001" suddenly means somebody else's.

PostgreSQL softens this without meaning to. It doesn't log each number, but reserves 32 ahead with one record. [[16]](#r16) After a takeover it skips the rest of them. `histories.py` lets L give out 10 numbers before the cut and some more after it:

```
$ python3 histories.py numbers
After the cut L gave out | highest number at L | first number of F1 | given out twice
                       5 |                  15 |                 34 |               0
                     100 |                 110 |                 34 |              77
                    1000 |                1010 |                 34 |             977
```

With 5 more numbers nothing happens, because F1 starts at 34. With 1,000 more, 977 are used twice. One row by hand: L's highest is 10 + 1,000 = 1,010, F1 starts at 34, and 1,010 - 34 + 1 = 977.

- **Cure after the takeover**: before the first client comes, set each counter forward by much more than the possible loss. At 15,000 lost commits, a jump of a million costs nothing.
- **Cure for ever**: names that nobody counts, such as long random ones, or the epoch as a part of the number.
- **Caches** need the same thought. A cache may hold a row that no longer exists. After a takeover, empty it for everything that changed in the last minutes, or let it expire.

GitHub's trouble with numbers in [2012](#rc-20) was probably this one.

<a id="cl-19"></a>
## `CL-19` Client Reconnection
<!-- Clients | The slowest step | Why some programs still write to the old leader after hours -->
The slip "Tonight: Ottilie" helps only those who read it. A program looks up the address once, opens a connection, and may use it for days.

![Six horizontal lines on a scale from 1 to 10,000 seconds. An address stays in PgBouncer for 15 s and in Java for 30 s. A sent write waits on Linux for at least 15 minutes. A connection lives in HikariCP for 30 minutes and in PgBouncer for an hour. A silent connection is noticed after 2 hours and 11 minutes](./figures/cling.svg)
*Figure 15: F1 leads after 15 seconds. Without settings of its own, a client can need hours to notice.*

Two cases look alike and are opposites:

**L is off.** No answer comes, not even a refusal. If a client's data was never acknowledged by L's machine, Linux tries again 15 times, and that takes at least 924.6 s, about 15 minutes. [[17]](#r17) If L had acknowledged the question and died before the answer, the client just waits. For the network that's a silent connection, and nothing is wrong with silence. Only a **keepalive** ends it, a small "are you still there?". PostgreSQL's C library has it switched on, [[21]](#r21) with Linux's times: the first after 2 hours, then 9 of them 75 s apart, 7,200 + 675 = 7,875 s or 2 h 11 min. [[17]](#r17) In a program without it, that connection is never checked.

**L is alive.** That's worse, because nothing fails. The connection works, the pool's health check says "fine", and every write gets its yes from the wrong server. Only an age limit in the pool ends it. HikariCP, a common one for Java, takes 30 minutes by default, and never closes a connection that's in use. [[19]](#r19) PgBouncer, a proxy for PostgreSQL, closes old connections when it sees that the name leads elsewhere now, as soon as each is free. If the name stays the same, its age limit of one hour is left. [[20]](#r20) A program without a pool has no limit at all. This fault is hard to find: if, say, three of forty servers still write to L, customers complain about data that comes and goes.

So the client needs settings of its own:

```bash
psql "host=db-a,db-b port=5432,5432 dbname=shop target_session_attrs=read-write connect_timeout=2 tcp_user_timeout=5000 keepalives_idle=5 keepalives_interval=2 keepalives_count=3"
```

The text in quotation marks is a connection string. All programs that use PostgreSQL's C library, libpq, understand it.

- **Both addresses** and `read-write`: it tries one after the other and takes the first that accepts writes. [[21]](#r21) No DNS is needed.
- `tcp_user_timeout` in milliseconds: how long sent data may stay unacknowledged. It works where the system knows it, as Linux does. [[21]](#r21)
- The three `keepalives` settings: ask after 5 s of silence, then every 2 s, and give up after 3. That finds a dead machine after about 11 s.
- **A time limit in the program itself.** L's machine may acknowledge everything while the database on it hangs. The network can't see that.
- **Its most common accident**: all this is checked only while connecting. If L is still alive and unfenced, it says "yes, I accept writes" too, and stands first in the list. This setting finds the leader. It doesn't replace the fence.
- **When a write is refused** because the server is read-only (error 25006), throw the connection away and look for the leader again. Many programs only report the error and put the connection back.

The JDK 25 of Java keeps an address for 30 seconds unless told otherwise. [[18]](#r18) Amazon warns that some Java configurations keep it until the program is restarted, and advises to set at most 60 seconds. [[8]](#r8)

A proxy that knows the leader takes this off the clients: they stay connected to it, and it changes sides. Then the proxy is the porter. But then every path has to lead through it, also that of the payout job.

<a id="rc-20"></a>
## `RC-20` GitHub, September 2012
<!-- Real Cases | One company, six years apart | A takeover because of load, and numbers that meant somebody else -->
**What people saw.** Two outages on a Monday and a Tuesday: 1 hour and 46 minutes down, and another hour very slow. Some events that were created during a short window on Tuesday appeared on the wrong people's dashboards, and for seven minutes 16 private repositories could be reached by people who had no right to them. [[22]](#r22)

**What happened inside.** GitHub had just moved to three MySQL servers with software that checks the leader's health and moves its role by itself.

```mermaid
flowchart TB
    A["Mon: a change of the tables<br/>makes the leader slow"] --> B["Its health check fails:<br/>takeover"]
    B --> C["The new leader's memory<br/>is empty: slow too"]
    C --> D["Its check fails:<br/>back again"]
    D --> E["Automation switched off.<br/>One follower never starts<br/>to copy the right leader"]
    E --> F["Tue: switched on again,<br/>the software crashes"]
    F --> G["Group a, b<br/>MySQL is stopped"]
    F --> H["Group c, alone:<br/>becomes leader 8:19"]
    H --> I["c is out of date.<br/>Powered off 8:26"]
```
*Figure 16: Four takeovers or attempts, and in none of them was a leader dead.*

**The cause.** On Monday the health check couldn't tell "busy" from "dead". The takeover then moved the full load to a server with an empty cache. On Tuesday the cluster software fell apart into two groups that rejected each other's messages. The majority rule that was configured didn't hold, and the single server c was elected, the very one that the team knew to be out of date.

Then came the numbers. GitHub kept two things in a second store, Redis, under the numbers that MySQL gives out: the events of the dashboards, and the routes that lead to a repository. For records from that window, the two stores didn't fit together any more. The report doesn't spell the last step out. The likely one is that of [Reused Numbers](#lo-18): a server that's behind counts on from an older number, and in Redis that number already belongs to somebody else's event or repository.

**What was changed.** The team made the leader's role move only when a person starts it. In the report's words, anybody on the team would have answered the question whether to fail over with "a resounding no". Warming up the memory of a follower beforehand was being tested. The fence that worked that morning was a person who powered c off. [[22]](#r22)

**In the theater**: the queen was only out of breath. Her replacement hadn't warmed up and lost her voice, so they swapped back. The next morning an understudy with an old script walked onto the stage by herself.

<a id="rc-21"></a>
## `RC-21` GitHub, October 21, 2018
<!-- Real Cases |  | 43 seconds without a line, and 24 hours and 11 minutes of repair -->
**What people saw.** For 24 hours and 11 minutes GitHub showed partly old and contradictory data. For most of that time it sent no [webhooks](../../../apis-backend/push-streaming-styles/webhooks/README.md) (messages to other companies' servers) and built no Pages sites. [[23]](#r23)

**What happened inside.** At 22:52 UTC, during planned work on an optical device, the main data center on the US East Coast lost its line to the network hub there. After 43 seconds it was back. By then the takeover had begun.

![Three places with an Orchestrator each. The one at the US East Coast is cut off. The ones at the West Coast and in a public cloud in the East make two of three votes and appoint new leaders in the West. The old leaders in the East hold a few seconds of writes](./figures/github.svg)
*Figure 17: The monitor did what it was built for. It had a majority, and it chose servers that work.*

| Time (UTC) | What happened |
|---|---|
| Oct 21, 22:52 | The line breaks for 43 s. Orchestrator's servers in the West and in the cloud form a majority and make databases in the West the leaders. When the line is back, the applications write there at once |
| 23:02 | Engineers see that the tool's picture of the databases holds only servers in the West |
| 23:13 | The way back is blocked: the East has a few seconds of writes that the West lacks, and the West has taken new ones since |
| 23:19 | Webhooks and Pages builds are stopped on purpose, to protect the data |
| Oct 22, 00:05 | Plan: restore the East from backups, let it catch up, then switch back |
| 06:51 | The first clusters are restored |
| 11:12 | All leaders are in the East again. Dozens of read copies are still hours behind |
| 16:24 | The copies have caught up, the old order is back |
| 23:03 | The queue is empty: over 5 million webhook events and 80,000 builds. Status green |

**The cause** is a permitted choice. The databases in the West were healthy, but the applications stood in the East. Most of their requests to the database now crossed the country and back, and they weren't built for that. The report says that Orchestrator acted as configured. [[23]](#r23) And it couldn't be undone, because **both** sides had writes that the other lacked. That's the [fork](#sm-13) of our night, over many clusters at once. In one of the busiest, 954 writes existed only in the East.

**What was decided.** Data before speed. They kept what both sides had, rebuilt the East from backups of several terabytes, and saved the 954 and their like from MySQL's log. When the report was written, nine days later, these were still being sorted: which had been repeated by the users themselves, which could be entered again by a program, and for which one had to ask the user. The report says that no user data was lost in the end. About 200,000 webhook messages did get dropped on the way, because they had grown older than a time limit in the queue.

**What was announced.** To set Orchestrator so that it no longer promotes a leader across regions. The tool's documentation has a switch for it today, `PreventCrossRegionMasterFailover`, and shows it as off. [[3]](#r3) Whether and when GitHub changed its setting isn't in the report.

One entry doesn't fit by the clock. At 23:13 the report speaks of nearly 40 minutes of writes in the West, although only 21 had passed since 22:52. The report doesn't explain the difference. For the cause it changes nothing: either way both sides had writes of their own.

**In the theater**: the phone was dead for a moment, and the management made Philippa the queen, by video from her own town. She's good. But every "your turn" crosses the country now, and when the management wants to go back to its own stage, both stages have played scenes that the other one lacks.

# Build your own
A theater evening in a hundred lines: a leader, two followers and a monitor, on a clock of their own in seconds. So a night takes no time, and every run is the same. You need Python 3.9 or later and nothing else. Put all files into one folder.

<a id="by-22"></a>
## `BY-22` A Leader, Two Followers & a Monitor
<!-- Build Your Own | Five steps | From a dead leader to a fence that holds -->
Save the five steps as `step1.py` to `step5.py`. Each one builds on the one before.

**Step 1: the leader really dies.** Every second a client writes one line. F1 is two lines behind, F2 seven, just as Ottilie and Philippa. At the end the program holds every "yes" against the log of the new leader.

```python
# Step 1: a leader, two followers and a monitor, on a clock of our own in seconds. At second 0 the leader's machine dies.
import sys

class Server:
    def __init__(self, name, behind):
        self.name, self.behind = name, behind       # behind: how many lines later than the leader
        self.log, self.epoch, self.on = [f"line {i}" for i in range(1, 41 - behind)], 1, True

class Night:
    asks, misses = 2, 5                              # a question every 2 s, five without an answer
    def __init__(self):
        self.L, self.F1, self.F2 = Server("L", 0), Server("F1", 2), Server("F2", 7)
        self.address, self.missed, self.plan = self.L, 0, {}      # address: where the clients send their writes
        self.yes, self.failed = [], []                            # what the clients remember
    def say(self, t, text): print(f"{t:>4} s  {text}")
    def write(self, t, who, server):
        if not self.accepts(t, server, who): self.failed.append((t, who)); return
        server.log.append(f"{who} at {t}"); self.yes.append((who, len(server.log), server.log[-1], server.name))
    def accepts(self, t, server, who): return server.on
    def reachable(self, server): return server.on    # for the monitor and for the other servers
    def copy(self, t):                               # the followers fetch what their leader has, each with its delay
        lead = self.address
        for f in (self.F1, self.F2):
            if f is not lead and self.reachable(lead): f.log = lead.log[:max(len(f.log), len(lead.log) - f.behind)]
    def monitor(self, t):
        if self.address is not self.L or self.plan or t % self.asks: return
        self.missed = 0 if self.reachable(self.L) else self.missed + 1
        if self.missed == self.misses:               # the last answer is due when the next question would go out
            down = t + self.asks
            self.plan = {down: self.verdict, down + 2: self.fence, down + 3: self.choose, down + 4: self.promote, down + 5: self.redirect}
    def verdict(self, t): self.say(t, f"L hasn't answered {self.misses} question{'s' * (self.misses > 1)}. It counts as dead")
    def fence(self, t): self.say(t, "(nobody looks after the old leader)")
    def choose(self, t):
        self.new = max((self.F1, self.F2), key=lambda s: len(s.log))
        self.say(t, f"F1 has {len(self.F1.log)} lines, F2 has {len(self.F2.log)}: {self.new.name}")
    def promote(self, t): self.new.epoch = 2; self.say(t, f"{self.new.name} becomes the leader, epoch 2")
    def redirect(self, t): self.address = self.new; self.say(t, f"the clients find {self.new.name}")
    def others(self, t): pass                        # step 2 needs it
    def happens(self, t):
        if t == 0: self.L.on = False; self.say(t, f"L dies. It has {len(self.L.log)} lines")
    def run(self, start=-1, end=36):
        for t in range(start, end + 1):
            step = self.plan.get(t)
            if step: step(t)
            self.write(t, "client", self.address)    # one write a second
            self.others(t); self.copy(t); self.happens(t); self.monitor(t)
        return self
    def check(self):                                 # hold every "yes" against the log of the leader that counts now
        lost = [y for y in self.yes if self.address.log[y[1] - 1:y[1]] != [y[2]]]
        print(f"The clients got {len(self.yes)} times yes and {len(self.failed)} times an error.")
        print(f"Yes, but not in {self.address.name}'s log: {len(lost)}")
        for who in sorted({y[0] for y in lost}):
            mine = [y for y in lost if y[0] == who]
            print(f"  {who}: {len(mine)}, from line {mine[0][1]} \"{mine[0][2]}\" to line {mine[-1][1]} \"{mine[-1][2]}\"")
        return lost

if __name__ == "__main__":
    night = Night().run(); print()
    assert len(night.check()) == 2
```

```
$ python3 step1.py
   0 s  L dies. It has 42 lines
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  (nobody looks after the old leader)
  13 s  F1 has 40 lines, F2 has 35: F1
  14 s  F1 becomes the leader, epoch 2
  15 s  the clients find F1

The clients got 24 times yes and 14 times an error.
Yes, but not in F1's log: 2
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
```

Lines 41 and 42 are Vivian's two changes. The 14 errors are the seconds from 1 to 14.

**Step 2: only the line is cut.** L is well. A payout job in its building goes on writing.

```python
# Step 2: L doesn't die. Only its line is cut, from second 0 to 35. A payout job in L's own building goes on writing there.
from step1 import Night

class CutNight(Night):
    back = 35                                        # when the line works again
    cut = False
    def reachable(self, server): return server.on and not (self.cut and server is self.L)
    def accepts(self, t, server, who): return server.on if who == "job" else self.reachable(server)
    def happens(self, t):
        if t == 0: self.cut = True; self.say(t, f"the line to L is cut. L is well and has {len(self.L.log)} lines")
        if t == self.back - 1: self.cut = False      # works from the next second on
    def others(self, t):
        if t >= 1: self.write(t, "job", self.L)      # its connection never leaves the building
    def compare(self):
        a, b = self.L.log, self.address.log
        same = next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))
        print(f"Both logs are the same up to line {same}. After that L has {len(a) - same} lines, {self.address.name} has {len(b) - same}:")
        for i in (same, same + 1): print(f"  line {i + 1}:  L \"{a[i]}\"   {self.address.name} \"{b[i]}\"")

if __name__ == "__main__":
    night = CutNight().run(); print()
    night.compare(); print()
    assert len(night.check()) == 2 + 36
```

```
$ python3 step2.py
   0 s  the line to L is cut. L is well and has 42 lines
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  (nobody looks after the old leader)
  13 s  F1 has 40 lines, F2 has 35: F1
  14 s  F1 becomes the leader, epoch 2
  15 s  the clients find F1

Both logs are the same up to line 40. After that L has 38 lines, F1 has 22:
  line 41:  L "client at -1"   F1 "client at 15"
  line 42:  L "client at 0"   F1 "client at 16"

The clients got 60 times yes and 14 times an error.
Yes, but not in F1's log: 38
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
  job: 36, from line 43 "job at 1" to line 78 "job at 36"
```

The monitor sees the same silence as in step 1, and does the same. But now "line 41" exists twice. And L never stops: at second 36 the line works again, and the job is still getting its yes.

**Step 3: an epoch.** Whoever has seen epoch 2 tells everybody from epoch 1.

```python
# Step 3: every message carries an epoch. Whoever has seen epoch 2 takes nothing from epoch 1, and tells it so.
from step2 import CutNight

class EpochNight(CutNight):
    def accepts(self, t, server, who):
        newest = max(s.epoch for s in (self.L, self.F1, self.F2) if self.reachable(s))
        if server is self.L and self.reachable(server) and server.epoch < newest and server.on:
            server.on = False; self.say(t, f"L comes back with epoch {server.epoch} and hears of epoch {newest}. It takes no more writes")
        return super().accepts(t, server, who)

if __name__ == "__main__":
    night = EpochNight().run(); print()
    assert len(night.check()) == 2 + 34
```

```
$ python3 step3.py
   0 s  the line to L is cut. L is well and has 42 lines
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  (nobody looks after the old leader)
  13 s  F1 has 40 lines, F2 has 35: F1
  14 s  F1 becomes the leader, epoch 2
  15 s  the clients find F1
  35 s  L comes back with epoch 1 and hears of epoch 2. It takes no more writes

The clients got 58 times yes and 16 times an error.
Yes, but not in F1's log: 36
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
  job: 34, from line 43 "job at 1" to line 76 "job at 34"
```

It helps, but late. A number stops the old leader only where somebody compares it. Here L does that itself, before each write, with every server that it can reach, and until second 35 it could reach none. PostgreSQL's servers don't ask each other like this ([who compares there](#ti-14)).

**Step 4: a fence.** The monitor gets a second line, to L's power switch.

```python
# Step 4: the monitor has a second line, to the power switch of L. No promotion before the switch has answered "off".
import sys
from step3 import EpochNight

class FencedNight(EpochNight):
    switch_answers = True
    def fence(self, t):
        if self.switch_answers: self.L.on = False; self.say(t, "the power switch answers: L is off"); return
        self.plan = {}; self.missed = -10**9; self.say(t, "the power switch doesn't answer. No promotion, a human is called")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    night = FencedNight()
    if mode == "noswitch": night.switch_answers = False          # the second line is dead as well
    if mode in ("hasty", "patient"): night.back = 5              # the line is only silent for 5 s
    if mode == "hasty": night.misses = 1                         # and one unanswered question is enough
    lost = night.run() and print() or night.check()
    assert len(lost) == {"": 2 + 11, "noswitch": 0, "hasty": 2 + 3, "patient": 0}[mode]
```

```
$ python3 step4.py
   0 s  the line to L is cut. L is well and has 42 lines
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  the power switch answers: L is off
  13 s  F1 has 40 lines, F2 has 35: F1
  14 s  F1 becomes the leader, epoch 2
  15 s  the clients find F1

The clients got 35 times yes and 39 times an error.
Yes, but not in F1's log: 13
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
  job: 11, from line 43 "job at 1" to line 53 "job at 11"
```

34 lost lines of the job have become 11, those before the fence. More isn't possible without synchronous replication or a shorter wait. What if the switch is dead as well?

```
$ python3 step4.py noswitch
   0 s  the line to L is cut. L is well and has 42 lines
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  the power switch doesn't answer. No promotion, a human is called

The clients got 40 times yes and 34 times an error.
Yes, but not in L's log: 0
```

No promotion, 34 errors, and **nothing lost**. That's the honest choice that's left: stand still, or risk two leaders. A person can walk to building A and look.

**Step 5: a planned change.** Nobody is ill, so L can help.

```python
# Step 5: a planned change. L is well, so it can help: it stops first, and F1 takes over when it has every line.
from step4 import FencedNight

class Planned(FencedNight):
    closed = False
    def monitor(self, t): pass                       # nobody is ill tonight
    def others(self, t): pass
    def accepts(self, t, server, who): return super().accepts(t, server, who) and not (self.closed and server is self.L)
    def happens(self, t):
        if t == 0: self.closed = True; self.say(t, f"L takes no more writes. It has {len(self.L.log)} lines, F1 has {len(self.F1.log)}")
    def copy(self, t):
        if not self.closed or self.address is not self.L: return super().copy(t)
        self.F1.log = self.L.log[:len(self.F1.log) + 1]          # the rest arrives, a line a second
        if len(self.F1.log) == len(self.L.log):
            self.say(t, f"F1 has all {len(self.F1.log)} lines"); self.new = self.F1; self.promote(t); self.redirect(t)

if __name__ == "__main__":
    night = Planned().run(end=10); print()
    assert night.check() == [] and night.L.log == night.F1.log[:42]
```

```
$ python3 step5.py
   0 s  L takes no more writes. It has 42 lines, F1 has 40
   2 s  F1 has all 42 lines
   2 s  F1 becomes the leader, epoch 2
   2 s  the clients find F1

The clients got 10 times yes and 2 times an error.
Yes, but not in F1's log: 0
```

Two seconds of waiting, and all 42 lines are there.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | A hasty monitor kills a healthy leader -->
The line is silent for only five seconds this time. A monitor that gives up after a single question fires at once:

```
$ python3 step4.py hasty
   0 s  the line to L is cut. L is well and has 42 lines
   2 s  L hasn't answered 1 question. It counts as dead
   4 s  the power switch answers: L is off
   5 s  F1 has 40 lines, F2 has 35: F1
   6 s  F1 becomes the leader, epoch 2
   7 s  the clients find F1

The clients got 35 times yes and 39 times an error.
Yes, but not in F1's log: 5
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
  job: 3, from line 43 "job at 1" to line 45 "job at 3"
```

L was well, the line came back at second 5, and still five confirmed lines are gone. The fence did its duty, so there weren't two leaders. **But a fence doesn't make a wrong decision right.** The patient monitor, with five questions, in the same five seconds:

```
$ python3 step4.py patient
   0 s  the line to L is cut. L is well and has 42 lines

The clients got 70 times yes and 4 times an error.
Yes, but not in L's log: 0
```

Four errors, nothing lost, and nobody had to wake up.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four tasks from easy to hard, with answers that ran -->
**1.** Three servers want to lead: the old L with 77 lines, the last one from epoch 1, F1 with 61 and F2 with 56, both from epoch 2. Who may?

<details><summary>Answer</summary>

F1. A longer log only means that somebody has written more, not that it was the right history. The epoch is compared first.

```python
# Exercise 1: three candidates. Which one may become the leader? Compare the epoch first, and only then the length.
servers = {"old L, just back": (1, 77), "F1": (2, 61), "F2": (2, 56)}      # name: (epoch of its last line, number of lines)
longest = max(servers, key=lambda s: servers[s][1])
newest = max(servers, key=lambda s: servers[s])                            # Python compares pairs from the left
print("only the length:", longest)
print("epoch, then length:", newest)
assert newest == "F1"
```

```
$ python3 ex1.py
only the length: old L, just back
epoch, then length: F1
```

The program prints both answers. The first would bring back the old history and throw away everything since the takeover.
</details>

**2.** You promise 99.99 % a year. How many takeovers may there be if a machine does them in 15 seconds, a human at the desk in 5 minutes, or one at night in 30?

<details><summary>Answer</summary>

```python
# Exercise 2: how many takeovers a year fit into 99.99 %?
budget = 0.0001 * 365 * 24 * 3600
for name, seconds in (("automatic, 15 s", 15), ("a human in the office, 5 min", 300), ("a human at night, 30 min", 1800)):
    print(f"{name:<30} {budget / seconds:>6.1f} takeovers a year")
print(f"The whole year has {budget / 60:.1f} minutes.")
```

```
$ python3 ex2.py
automatic, 15 s                 210.2 takeovers a year
a human in the office, 5 min     10.5 takeovers a year
a human at night, 30 min          1.8 takeovers a year
The whole year has 52.6 minutes.
```

With people on call at night, the second accident of the year already breaks the promise.
</details>

**3.** L's disk has T1 (Ana to Bruno, 100.00) and T2 (Bruno to Chloe, 50.00). F1 has T3 (Ana to Chloe, 450.00), and its balances are 50, 200 and 540. What can a program enter again by itself?

<details><summary>Answer</summary>

T2 fits, T1 doesn't. Everything that's entered keeps its old name, so a second run of the same list changes nothing.

```python
# Exercise 3: L has two payments that F1 doesn't know. Which may be entered again, at F1, without asking anybody?
new = {"Ana": 5000, "Bruno": 20000, "Chloe": 54000}                        # balances at F1 in cents, after Ana's 450.00
seen = {"T3"}                                                              # payments that F1 has
tail = [("T1", "Ana", "Bruno", 10000), ("T2", "Bruno", "Chloe", 5000), ("T3", "Ana", "Chloe", 45000)]
for name, giver, taker, cents in tail:
    if name in seen: print(name, "is there already, under the same name: leave it"); continue
    if new[giver] < cents: print(name, f"needs {cents / 100:.2f}, {giver} has {new[giver] / 100:.2f}: a human decides"); continue
    new[giver] -= cents; new[taker] += cents; seen.add(name)
    print(name, "fits:", ", ".join(f"{who} {c / 100:.2f}" for who, c in new.items()))
assert new == {"Ana": 5000, "Bruno": 15000, "Chloe": 59000}
```

```
$ python3 ex3.py
T1 needs 100.00, Ana has 50.00: a human decides
T2 fits: Ana 50.00, Bruno 150.00, Chloe 590.00
T3 is there already, under the same name: leave it
```

"Fits" only means that the rules of the database allow it. On L Bruno had 300.00 when he paid Chloe, partly from Ana's money. Whether he'd still want to pay without it, only Bruno knows. So for payments even the easy ones are shown to the customer.
</details>

**4.** There's no power switch. Give L a time limit of its own: it keeps asking the monitor "am I still the leader?", and stops when it has had no yes for 8 seconds. Why must it count from the moment when it **asked**, and why is the monitor safe although it can't see L stop?

<details><summary>Answer</summary>

L's last question with an answer left at second -2, so L's time is over at second 6. If L counted from the moment when the answer **arrived**, a slow answer would lengthen its time without the monitor knowing.

The monitor can't see L stop, so it counts from the only thing that it knows: its own last yes. From the first suspicion on it gives no more. It waits 8 seconds from the last one, plus a margin of 2 because two clocks never run quite alike, and only then promotes. Its own unanswered questions start the suspicion, but they prove nothing: if only the way back from L were broken, L would still be hearing from the monitor. The last yes and the margin hold in that case too.

```python
# Exercise 4: no power switch. L keeps asking the monitor "am I still the leader?". Each yes is good for 8 s, and L counts
# them from the moment when it asked. After its first suspicion the monitor gives no more yes.
from step3 import EpochNight

class LeaseNight(EpochNight):
    lease, margin = 8, 2                             # seconds. The margin is for clocks that don't run alike
    asked = granted = -2                             # L's last question with an answer, and the monitor's last yes
    def others(self, t):
        if self.cut and self.L.on and t - self.asked >= self.lease:
            self.L.on = False; self.say(t, f"L has had no yes for {t - self.asked} s and stops by itself")
        super().others(t)
    def fence(self, t):                              # the monitor uses only what it knows itself: its own last yes
        over = self.granted + self.lease + self.margin
        assert t >= over
        self.say(t, f"the last yes went out at {self.granted}, so L has stopped by second {over} at the latest")

if __name__ == "__main__":
    night = LeaseNight().run(); print()
    assert len(night.check()) == 2 + 5
```

```
$ python3 ex4.py
   0 s  the line to L is cut. L is well and has 42 lines
   6 s  L has had no yes for 8 s and stops by itself
  10 s  L hasn't answered 5 questions. It counts as dead
  12 s  the last yes went out at -2, so L has stopped by second 8 at the latest
  13 s  F1 has 40 lines, F2 has 35: F1
  14 s  F1 becomes the leader, epoch 2
  15 s  the clients find F1

The clients got 29 times yes and 45 times an error.
Yes, but not in F1's log: 7
  client: 2, from line 41 "client at -1" to line 42 "client at 0"
  job: 5, from line 43 "job at 1" to line 47 "job at 5"
```

Only 5 lines of the job are lost instead of 11, because L stops earlier than the switch would. What the toy can't show: a program that hangs at second 5 and wakes up at 20 hasn't looked at its clock. That's what the watchdog is for.
</details>

The other programs of this page: `night.py` (the sums), `detection.py` (patience), `histories.py` with `fork`, `rewind`, `numbers` or `stop`, and `takeover.py`. The last two need PostgreSQL 17 and `pair.py` beside them.

# Reference
Mistakes, words and sources, for looking up later.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | The most expensive mistakes in one line each -->
| They say | It's really |
|---|---|
| "The leader doesn't answer, so it's dead." | It doesn't answer **you**. It may be confirming writes to somebody next to it |
| "The promotion is the failover." | It takes a second or less. Detecting, fencing and finding the new leader take the rest |
| "We changed DNS, so nobody writes to the old one." | Open connections don't look anything up. Pools end them after 30 or 60 minutes by default, and not while they're in use. Without a pool they live as long as the program keeps them |
| "A lower time limit makes us more available." | Below about 8 s, in our example, false takeovers cost more time than the faster verdict saves, and each one can lose writes |
| "The loss is the lag at the moment of the crash." | Plus everything that a cut-off leader confirms until it's fenced |
| "We'll merge the two histories afterwards." | Each may be allowed alone and forbidden together: Ana's 500 euros were spent as 550 |
| "The longest log wins." | The newest epoch wins, then the longest log |
| "We have automatic failover, so we're safe." | At GitHub in 2018 the machine acted as configured, and it was the wrong place to lead from |
| "The old leader comes back as a follower by itself." | It starts as what it was, a leader, and takes writes. Somebody has to make it a follower, and rewind it first if it has records of its own |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page, each with its counterpart in the theater -->
| Word | Means | In the theater |
|---|---|---|
| Detection time | from the last sign of life to the verdict | five calls, ten minutes |
| Fence, STONITH | makes sure that the old leader can't write | the porter |
| Failover | an unplanned change of leader | tonight |
| Switchover | a planned one, in which the old leader helps | "You have control" |
| Promotion | a follower becomes the leader | "You're the queen" |
| Epoch, timeline, term | number of the current leader's time | "Tonight: Ottilie" |
| Fork, switch point | the last position that both histories share | change 40 |
| Rewind | take back what only the old leader had, then follow | crossing out 41 and 42 |
| Split brain | two leaders at once | two queens |
| Lease | permission to lead that runs out by itself | a pass that's valid until eight |
| Watchdog | timer that restarts a machine if nobody winds it up | |
| Flapping | the role moves back and forth | the crown goes around in circles |
| RPO, RTO | how much may be lost, how long it may last | two changes, fifteen minutes |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | orchestrator, "Failure detection" [link](https://raw.githubusercontent.com/openark/orchestrator/730db91f70344e38296dbb0fecdbc0cefd6fca79/docs/failure-detection.md) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 manual, 26.3 "Failover" [link](https://www.postgresql.org/docs/17/warm-standby-failover.html) | `read` |
| <a id="r3"></a>3 | orchestrator, "Configuration: recovery" [link](https://raw.githubusercontent.com/openark/orchestrator/730db91f70344e38296dbb0fecdbc0cefd6fca79/docs/configuration-recovery.md) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17.10, `walsender.c`, comment on shutdown [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/replication/walsender.c) | `read` |
| <a id="r5"></a>5 | Patroni 5.0.0 documentation, "Dynamic Configuration Settings", opened December 2026 [link](https://patroni.readthedocs.io/en/latest/dynamic_configuration.html) | `read` |
| <a id="r6"></a>6 | Patroni 5.0.0 documentation, "Watchdog support", opened December 2026 [link](https://patroni.readthedocs.io/en/latest/watchdog.html) | `read` |
| <a id="r7"></a>7 | Amazon RDS User Guide, "Multi-AZ DB instance deployments" [link](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZSingleStandby.html) | `read` |
| <a id="r8"></a>8 | Amazon RDS User Guide, "Failing over a Multi-AZ DB instance" [link](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/Concepts.MultiAZ.Failover.html) | `read` |
| <a id="r9"></a>9 | Amazon Aurora User Guide, "High availability for Amazon Aurora" [link](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Concepts.AuroraHighAvailability.html) | `read` |
| <a id="r10"></a>10 | Patroni 5.0.0 documentation, "Replication modes", opened December 2026 [link](https://patroni.readthedocs.io/en/latest/replication_modes.html) | `read` |
| <a id="r11"></a>11 | Patroni 5.0.0, `global_config.py` [link](https://raw.githubusercontent.com/patroni/patroni/v5.0.0/patroni/global_config.py) | `read` |
| <a id="r12"></a>12 | PostgreSQL 17.10, `timeline.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/access/transam/timeline.c) | `read` |
| <a id="r13"></a>13 | PostgreSQL 17 manual, 25.3 "Continuous Archiving", section "Timelines" [link](https://www.postgresql.org/docs/17/continuous-archiving.html) | `read` |
| <a id="r14"></a>14 | PostgreSQL 17 manual, "pg_rewind" [link](https://www.postgresql.org/docs/17/app-pgrewind.html) | `read` |
| <a id="r15"></a>15 | PostgreSQL 18 release notes [link](https://www.postgresql.org/docs/18/release-18.html) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17.10, `sequence.c` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/commands/sequence.c) | `read` |
| <a id="r17"></a>17 | Linux kernel documentation, "IP Sysctl", opened December 2026 [link](https://docs.kernel.org/networking/ip-sysctl.html) | `read` |
| <a id="r18"></a>18 | OpenJDK 25, `java.security` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-25+36/src/java.base/share/conf/security/java.security) | `read` |
| <a id="r19"></a>19 | HikariCP 6.3.0, README [link](https://raw.githubusercontent.com/brettwooldridge/HikariCP/HikariCP-6.3.0/README.md) | `read` |
| <a id="r20"></a>20 | PgBouncer, configuration, opened December 2026 [link](https://www.pgbouncer.org/config.html) | `read` |
| <a id="r21"></a>21 | PostgreSQL 17 manual, 32.1 "Database Connection Control Functions" [link](https://www.postgresql.org/docs/17/libpq-connect.html) | `read` |
| <a id="r22"></a>22 | Jesse Newland, "GitHub availability this week", September 14, 2012 [link](https://github.blog/news-insights/the-library/github-availability-this-week/) | `read` |
| <a id="r23"></a>23 | Jason Warner, "October 21 post-incident analysis", GitHub, October 30, 2018 [link](https://github.blog/news-insights/company-news/oct21-post-incident-analysis/) | `read` |
| <a id="r24"></a>24 | MongoDB manual, "Self-Managed Replica Set Configuration", `electionTimeoutMillis`, opened December 2026 [link](https://www.mongodb.com/docs/manual/reference/replica-configuration/) | `read` |
| <a id="r25"></a>25 | Redis 8.2.0, `sentinel.conf` [link](https://raw.githubusercontent.com/redis/redis/8.2.0/sentinel.conf) | `read` |
| <a id="r26"></a>26 | PostgreSQL 17 manual, 19.6 "Replication" [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
