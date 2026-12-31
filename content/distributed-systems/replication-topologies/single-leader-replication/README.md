<!-- AD-08.44 | deep | L -->
# Single-Leader Replication
`AD-08.44` [Distributed Systems](../../README.md) › Replication › Replication Topologies · about 85 minutes

One server decides the order of all changes and sends them on as a numbered list, and other servers keep a copy by repeating the list. Most business databases in the world run like this. After this page you can set up a copy of a running database, say at every moment how far behind it is and what would be missing if the leader died now, and you know the two accidents that a copy doesn't protect you from.

**Needs**: [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md). **Leads to**: [Synchronous vs Asynchronous Replication](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md), [Replication Lag](../../replication-mechanics/replication-lag/README.md), [Failover & Promotion](../../replication-mechanics/failover-promotion/README.md), [Multi-Leader Replication](../multi-leader-replication/README.md), [Shared-Storage Databases (Aurora)](../../../data-storage/cloud-native-databases/shared-storage-databases/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Chess Evening</a></td><td>Why two hundred people can follow a game that they can't see</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Move on Its Way</a></td><td>What happens between the table and the big board, second by second</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Late Board & a Long Break</a></td><td>How a new board joins in the middle, and what a break costs</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Lights & the Cat</a></td><td>Two accidents that several boards don't prevent</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From Boards to Databases</a></td><td>Which part of a computer system is the table, the sheet and the photograph</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Leader & Followers -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Leader & Followers</h3>
    <h8>Who may write</h8></td>
    <td nowrap><code>LF-06</code></td><td><a href="#lf-06">One Writer</a></td><td>Why a single writer needs no agreement, and what that costs</td></tr>
    <tr><td nowrap><code>LF-07</code></td><td><a href="#lf-07">Four Ways to Ship a Log</a></td><td>What exactly is in the list: bytes, rows or commands</td></tr>
    <tr><td nowrap><code>LF-08</code></td><td><a href="#lf-08">What a Commit Waits For</a></td><td>When L says "done", and how that changes what can get lost</td></tr>
    <!-- Using It -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Using It</h3>
    <h8>From nothing to a copy</h8></td>
    <td nowrap><code>US-09</code></td><td><a href="#us-09">Setting Up a Follower</a></td><td>The commands that turn an empty machine into F1</td></tr>
    <tr><td nowrap><code>US-10</code></td><td><a href="#us-10">Reading from Followers</a></td><td>Which questions may get an answer that's a little old</td></tr>
    <tr><td nowrap><code>US-11</code></td><td><a href="#us-11">Read Capacity & Write Ceiling</a></td><td>How much two followers add, and what they can never add</td></tr>
    <tr><td nowrap><code>US-12</code></td><td><a href="#us-12">PostgreSQL, MySQL, MongoDB & Redis</a></td><td>The same design in four products, and where the defaults differ</td></tr>
    <tr><td nowrap><code>US-13</code></td><td><a href="#us-13">When Another Design Fits Better</a></td><td>Four questions that lead away from a single leader, or back to it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 44 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>T1 from L to F1</h8></td>
    <td nowrap><code>SM-14</code></td><td><a href="#sm-14">One Change in Slow Motion</a></td><td>What is on which disk after each tenth of a millisecond, and who sees it</td></tr>
    <tr><td nowrap><code>SM-15</code></td><td><a href="#sm-15">The Four Positions</a></td><td>Which of the four numbers grows tells you what's slow</td></tr>
    <!-- On the Wire -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>On the Wire</h3>
    <h8>Real messages</h8></td>
    <td nowrap><code>WI-16</code></td><td><a href="#wi-16">Handshake: "I Have Everything up to Here"</a></td><td>How F1 asks for the log, and who remembers what</td></tr>
    <tr><td nowrap><code>WI-17</code></td><td><a href="#wi-17">Log Message, Byte by Byte</a></td><td>The 142 bytes in which Ana's 100.00 travel</td></tr>
    <tr><td nowrap><code>WI-18</code></td><td><a href="#wi-18">What T1's Record Says</a></td><td>How 72 bytes name a page, a slot and two changed bytes</td></tr>
    <tr><td nowrap><code>WI-19</code></td><td><a href="#wi-19">What F1 Answers</a></td><td>Three reports of 39 bytes, and why one of them isn't enough</td></tr>
    <!-- Replay -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Replay</h3>
    <h8>One reader of the list</h8></td>
    <td nowrap><code>RE-20</code></td><td><a href="#re-20">Replay with One Process</a></td><td>Why a follower can fall behind a leader with 64 cores</td></tr>
    <tr><td nowrap><code>RE-21</code></td><td><a href="#re-21">MySQL: Relay Log & Parallel Workers</a></td><td>How several workers replay one list without mixing up its order</td></tr>
    <tr><td nowrap><code>RE-22</code></td><td><a href="#re-22">Replay Conflicts</a></td><td>Why a long report on F1 is canceled, or stops the replay for everybody</td></tr>
    <!-- Copies -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Copies</h3>
    <h8>A picture that takes three hours</h8></td>
    <td nowrap><code>CO-23</code></td><td><a href="#co-23">Base Backup of a Moving Database</a></td><td>How a copy is right although the data changed under it</td></tr>
    <tr><td nowrap><code>CO-24</code></td><td><a href="#co-24">Replication Slots</a></td><td>The promise that protects a follower and can fill the leader's disk</td></tr>
    <tr><td nowrap><code>CO-25</code></td><td><a href="#co-25">Catch Up, Rewind or Copy Again</a></td><td>Three ways back for a server that was away, and how to tell which one is open</td></tr>
    <tr><td nowrap><code>CO-26</code></td><td><a href="#co-26">Cascading Replication</a></td><td>A follower that feeds other followers</td></tr>
    <!-- When It Fails -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>When It Fails</h3>
    <h8>Two histories</h8></td>
    <td nowrap><code>FA-27</code></td><td><a href="#fa-27">Unsent Tail & Timelines</a></td><td>What is missing when L dies, and why L can't simply come back</td></tr>
    <tr><td nowrap><code>FA-28</code></td><td><a href="#fa-28">Replica Drift</a></td><td>How a copy becomes different without any error message</td></tr>
    <tr><td nowrap><code>FA-29</code></td><td><a href="#fa-29">Replication Isn't a Backup</a></td><td>How long the cat needs to reach every copy, and what stays out of her reach</td></tr>
    <!-- Other Designs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Other Designs</h3>
    <h8>Log without copies</h8></td>
    <td nowrap><code>SY-30</code></td><td><a href="#sy-30">Shared Storage: Amazon Aurora</a></td><td>What is left of this page when all servers use one disk</td></tr>
    <tr><td nowrap><code>SY-31</code></td><td><a href="#sy-31">Raft vs Primary-Replica</a></td><td>The same list, and who decides after a crash</td></tr>
    <!-- Running It -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Running It</h3>
    <h8>Numbers and alarms</h8></td>
    <td nowrap><code>OP-32</code></td><td><a href="#op-32">What to Watch</a></td><td>Three questions to the two servers, and a clock that lies</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What really happened</h8></td>
    <td nowrap><code>RC-33</code></td><td><a href="#rc-33">Uber, 2016</a></td><td>A mistake in replay that no checksum of the log could find</td></tr>
    <tr><td nowrap><code>RC-34</code></td><td><a href="#rc-34">GitLab, January 31, 2017</a></td><td>A follower that fell too far behind, and the repair that hit the leader</td></tr>
    <tr><td nowrap><code>RC-35</code></td><td><a href="#rc-35">matrix.org, September 2, 2025</a></td><td>The same mistake eight years later, with a different end</td></tr>
    <tr><td nowrap><code>RC-36</code></td><td><a href="#rc-36">Chatwoot, February 4, 2026</a></td><td>A forgotten slot and a terabyte of log</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Chess evening in Python</h8></td>
    <td nowrap><code>BY-37</code></td><td><a href="#by-37">Numbers, a Break & a Picture</a></td><td>A follower that asks "from N on", comes back after a crash, and starts from a snapshot</td></tr>
    <tr><td nowrap><code>BY-38</code></td><td><a href="#by-38">A Leader That Dies</a></td><td>Two processes, a real connection, and a line that nobody else has</td></tr>
    <tr><td nowrap><code>BY-39</code></td><td><a href="#by-39">Break It</a></td><td>Two servers with the same position and different balances</td></tr>
    <tr><td nowrap><code>BY-40</code></td><td><a href="#by-40">Exercises</a></td><td>Four questions with programs as answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td nowrap><code>RF-41</code></td><td><a href="#rf-41">What People Get Wrong</a></td><td>Eleven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-42</code></td><td><a href="#rf-42">Formulas & Constants</a></td><td>The sums of this page in one place</td></tr>
    <tr><td nowrap><code>RF-43</code></td><td><a href="#rf-43">Glossary</a></td><td>Terms with their image from the chess evening</td></tr>
    <tr><td nowrap><code>RF-44</code></td><td><a href="#rf-44">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A chess evening in a small town. No computer needed, and no chess either.

<a id="id-01"></a>
## `ID-01` A Chess Evening
<!-- The Idea | A scene | Why two hundred people can follow a game that they can't see -->
Two good players meet in the library of a small town, and far more people want to watch than fit into the back room. So the game has one table and several boards.

![A wooden chess board with its pieces set up, seen at an angle from above](./figures/chess-game.jpg)
*Figure 1: One table, one game, one order of moves. Everybody else has to be told. Photo: Wilfredo Rodríguez (Wilfredor), [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Chess_game_Staunton_No._6_perfil_view_8.jpg). Scaled down.*

**Paulina** sits at the table in the back room. She writes down every move and gives it a number: 39, 40, 41. (Chess players count a move of White and one of Black together. Paulina doesn't, she numbers every single one.) Then she reads the line out on the telephone. In the hall next door, **Arvid** listens and moves the pieces on a big board for two hundred people. In the café across the street, **Selin** does the same.

![Three rooms. In the back room stand the only table and Paulina with her sheet, which ends at line 41. Arvid's big board in the hall is at move 40, Selin's in the café at move 39](./figures/rooms.svg)
*Figure 2: Moves are made at one table only. The boards show the same game, a little later.*

This works without any discussion, for one reason: **moves are made at one table only**. So there's one order, and nobody has to agree on anything. Arvid never asks Selin what she has. If the audience in the café could move pieces too, there would soon be two different games.

And the numbers do more than they seem to. If Arvid has line 40 and hears line 42, he knows at once that one is missing. If somebody asks him how far he is, one number is the whole answer. The players make a move about every three minutes, 80 in an evening.

<a id="id-02"></a>
## `ID-02` One Move on Its Way
<!-- The Idea |  | What happens between the table and the big board, second by second -->
A move needs 23 seconds from the table to the big board in the hall. Follow move 41, "rook to d1".

![Four pictures. Paulina writes line 41. She reads it out on the telephone. At second 13 Jette looks at the big board, which still shows move 40, while Arvid is writing. At second 23 the board shows move 41](./figures/move41.svg)
*Figure 3: The hall shows the truth, but an old one. Jette isn't shown anything wrong, she looks ten seconds too early.*

1. **Second 0 to 9.** The rook stands on its new square. Paulina writes line 41 on her sheet. Only then does she lift the telephone: if she spoke first and fainted before writing, the hall would have a move that isn't on the sheet.
2. **Second 9 to 12.** She reads the line out.
3. **Second 12 to 21.** Arvid writes the line on his own pad first. If somebody bumps into his board, he can set it up again from the pad.
4. **Second 21 to 23.** He moves the big piece.

**Jette** sits in the first row. At second 13 she looks up and sees the position after move 40. At second 23 she would have seen move 41. The board is late, and it's never mixed up: it always shows the game as it really was, a moment ago.

Does anybody at the table wait for the hall? No. The players go on, whether Arvid is fast or slow. One could make them wait until the hall has the move, and that has its price. It's the subject of a [page of its own](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md).

<a id="id-03"></a>
## `ID-03` A Late Board & a Long Break
<!-- The Idea |  | How a new board joins in the middle, and what a break costs -->
Just before move 41, at nine o'clock, the school calls. They'd like a board too, and **Imke** will look after it. But 40 moves are over, and nobody wants to play them again.

![Three pictures. Imke asks at nine whether the school may watch, 40 moves are over. Paulina takes a photograph of the table and writes "after move 40" on it. Imke sets up the picture and gets the lines from 41 on](./figures/school.svg)
*Figure 4: A picture of one moment, with its number, and then all lines after that number. That's how every copy begins.*

So somebody takes a photograph of the table and writes **"after move 40"** on it. Imke sets up her board from the photograph and asks for the lines from 41 on. A few minutes later nobody could tell her board from Arvid's.

The number on the photograph is as important as the picture. Without it Imke wouldn't know whether move 40 is already in it. She might play it twice, or leave it out.

A break works the same way. Earlier in the evening, Selin had gone to the kitchen when her board was at move 30. She came back at move 39 and said: "I'm at 30." Paulina read her the lines from 31 to 39, and that was all. This only worked because Paulina had **kept** those lines. She normally throws old sheets away. When she knows that somebody is away, she keeps them, and if that somebody never comes back, the paper piles up until the table is full.

<a id="id-04"></a>
## `ID-04` The Lights & the Cat
<!-- The Idea |  | Two accidents that several boards don't prevent -->
With so many boards, the game seems to be safe. Two accidents show where that ends.

**The lights go out** in the back room, right after move 42. The queen stands on her new square, Paulina has written the line down, and then she's in the dark with a dead telephone. The hall is at 41.

![Three pictures. Paulina writes line 42, queen to f6. Then the telephone is silent, and Arvid's board is at move 41. The hall goes on from its own board with another move 42, king to h8](./figures/lights.svg)
*Figure 5: Whoever goes on from the hall's board goes on without move 42, and can't even know that it's missing.*

If the evening goes on in the hall, somebody plays from Arvid's board. The next move there gets the number 42. Now there are two different moves with the same number: one on Paulina's sheet in the dark, and one in the hall. When the lights come back, Paulina can't simply join in and ask for line 43. She has to give up her own 42 first.

**The cat** was last winter. She jumped on the table, and all pieces fell. Paulina reported what happened at the table, as she always does. Twenty-three seconds later the boards were empty too.

![Three pictures. The cat empties the table. Arvid's board and the café's board are emptied as well. An old photograph after move 20 and lines 21 to 26 bring the game back](./figures/cat.svg)
*Figure 6: Boards copy everything, accidents too. What helps is an old picture that nobody updates, and the list.*

What saved that game was a photograph "after move 20" that lay in a drawer, and the sheet: set up the picture, play lines 21 to 26, and stop before the cat. **A copy that follows isn't a backup.** You need both.

<a id="id-05"></a>
## `ID-05` From Boards to Databases
<!-- The Idea |  | Which part of a computer system is the table, the sheet and the photograph -->
A bank keeps its customers' balances in a database, a program that stores data in tables. If it runs on one computer, that computer can break, and it can only answer so many questions in a second. So the bank uses several. Such a computer, which answers the requests of others, is called a **server**. One of the servers is the table, and the others are boards.

![Ana's phone sends "take 100.00" to the leader, whose list ends at line 41. The list goes to two followers that are at line 40 and 39. Somebody who looks at a statement reads from a follower](./figures/bank.svg)
*Figure 7: Ana pays, and the change goes to one server only. The numbered list goes from there to the others, which are a little behind.*

| Word | At the chess evening | In plain words |
|---|---|---|
| **Leader** | the table, with Paulina | the only server that accepts changes. Also called primary or source |
| **Follower** | Arvid's, Selin's and Imke's boards | a server that repeats the leader's changes. Also called replica or standby |
| **Log** | the sheet with its lines | the list of all changes, in order. New ones go to the end |
| **Position** | the number of the line | how far somebody has got in the log |
| **Replay** | moving the big piece | carrying out the next line of the log on one's own data |
| **Lag** | "the hall is at 40, the table at 41" | how far a follower is behind |
| **Base backup** | the photograph "after move 40" | a copy of all data, with the position that belongs to it |
| **Slot** | Paulina's note that Selin is at 30 | the leader's promise to keep the log for one follower |

The other people and accidents have their counterparts too. Jette is somebody who reads from a follower. The lights are a leader that dies. The cat is a table that somebody deletes by mistake.

**Where the picture stops being true.** A chess game has 80 moves in an evening, our database makes 5,000 changes in a second. At that pace, all moves of the evening would be over in a sixtieth of a second. Arvid understands chess and would notice a silly move, while a follower carries out whatever the log says. And the two players could be asked what move 42 was. If a leader's disk is destroyed, there's nobody to ask.

**Where you've met it.** When you change your profile picture and the old one is still there after you reload the page, one possible reason is that you've read from a board that was a little behind.

**In one breath.** One server decides the order of all changes and writes them into a numbered list. The others copy the list and repeat it, so they show the same data a little later. A new one starts with a picture of the data and the number at which it was taken.

How do the lines travel from one computer to another, who may read where, and how many boards does one table bear? That's Level 2.

# Level 2: How it works
The town grows into a bank. Instead of a move every three minutes there are 5,000 changes a second. The table is server L, Arvid's board is F1, Selin's is F2, and Imke's is F3.

The words of this level:

| Word | In plain words |
|---|---|
| **Server** | a computer, or a program on it, that answers requests of others |
| **Row** | one line of a table in the database: account 7, Ana, 500.00 |
| **Page** | the piece of 8 KB in which a database reads and writes its tables on the disk. It holds many rows |
| **Lock** | "wait, I'm changing this row". The next one who wants to change it waits |
| **Index** | a sorted list next to the table, so that a row is found without reading them all. It has to be updated as well when rows change |
| **Transaction** | changes that count together or not at all: 100 less for Ana, 100 more for Bruno |
| **Commit** | the moment from which a transaction counts |
| **Flush** | wait until the data is really on the disk, so that it survives a power failure |
| **Write-ahead log** | the full name of the log in many databases: a change is written there first, and into the pages later |
| **Checkpoint** | every few minutes the changed pages go to the disk too. After that, a restart no longer needs the older log |
| **Promote** | make a follower the new leader, because the old one is dead or has to be repaired |
| **Majority** | more than half: 2 of 3, 3 of 5 |
| **Millisecond** (ms) | a thousandth of a second |

![Ana's app writes to L. L sends its log to F1, F2 and F3. Readers ask F1 and F2](./figures/system.svg)
*Figure 8: All changes go to one server. The log goes from there to the followers, and reads can go to any of them.*

1. Ana's app sends "take 100.00 from account 7" to **L**. The followers would refuse it: they only answer questions.
2. L adds the change to its log, flushes it, and tells the app: done.
3. A **sender** on L, one per follower, passes on each new piece of the log over a connection that stays open.
4. A **receiver** on F1 writes the piece into F1's own log and flushes it.
5. The **replay** on F1 takes one record after the other and changes the data. From then on, readers on F1 see it.

## Reference database
| Parameter | Value | Origin |
|---|---|---|
| Leader L and follower F1 | two buildings in one city, 0.6 ms there and back | set |
| Follower F2 | Frankfurt, 90 ms there and back, so at least 45 ms behind | set |
| Changes | 5,000 a second, each a transaction of its own | set |
| Log per change | 2 KB on average, with indexes and whole pages | set |
| Log in all | 5,000 x 2 KB = 10 MB/s = 36 GB an hour = 864 GB a day | calc |
| Data, disk | 2 TB of data on a disk of 4 TB | set |
| One flush | 0.9 ms usually (half of them are faster), 12 ms for the slowest in 100. The slow ones pull the **average** to 1.7 ms ([computed here](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md)) | set |
| Lag of F1 | usually 2 ms, 200 ms under load. Loss counts it only as far as F1 hasn't **flushed** ([Unsent Tail & Timelines](#fa-27)) | set |
| Copying all data | 200 MB/s | set |
| Replay when it's in a hurry | 50 MB/s of log | set |
| Reads | one server answers 20,000 a second if it does nothing else | set |
| Work of 5,000 changes a second | 40 % of L, and 15 % of each follower | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. Where nothing else is said, the page describes PostgreSQL 17. Version 19 came out in November 2026, and what changed is named where it matters.

<a id="lf-06"></a>
## `LF-06` One Writer
<!-- Leader & Followers | Who may write | Why a single writer needs no agreement, and what that costs -->
If only one server accepts changes, two changes can never disagree about their order. That's the whole trick, and it's why this design is so simple.

Take account 7 with 500.00 and two payments of 400.00 at the same moment. On one server, the second payment waits for the lock on the row, then sees 100.00 and is refused. On two servers that both accept changes, each sees 500.00, each says yes, and the conflict shows up when it's too late to refuse:

```mermaid
sequenceDiagram
    participant A as Payment A
    participant X as Server X<br/>(accepts changes)
    participant Y as Server Y<br/>(accepts changes)
    participant B as Payment B
    A->>X: take 400.00 from account 7
    B->>Y: take 400.00 from account 7
    X-->>A: done, 100.00 left
    Y-->>B: done, 100.00 left
    X->>Y: account 7 is now 100.00
    Y->>X: account 7 is now 100.00
    Note over X,Y: 800.00 were paid out of 500.00,<br/>and both copies agree on 100.00
```
*Figure 9: Two servers that both accept changes both say yes. Afterwards the copies agree, and the money is gone.*

The rules for repairing such conflicts are the subject of [multi-leader replication](../multi-leader-replication/README.md). With a single leader you don't need them. You pay in three other places:

- **All changes go through one machine.** More followers don't make changes faster ([Read Capacity & Write Ceiling](#us-11)).
- **Far users wait.** Ana in Frankfurt reads from F2 nearby, but each of her changes travels to L and back, 90 ms.
- **If L dies, nobody can write** until another server takes its place. This change is called failover. Who decides it, and how, has [its own page](../../replication-mechanics/failover-promotion/README.md).

<a id="lf-07"></a>
## `LF-07` Four Ways to Ship a Log
<!-- Leader & Followers |  | What exactly is in the list: bytes, rows or commands -->
Paulina could say "rook to d1", or "a piece now stands on d1 and none on a1", or "White attacks". All three describe the move, but only two of them lead to the same board everywhere. Databases have the same choice.

| What the log says | Example for Ana's payment | Good for | Its price | Who |
|---|---|---|---|---|
| **Bytes in pages** (physical) | page 0 of file 16384: a new version of the row in its 4th place, with the balance bytes `40 9c` | an exact copy of the whole server, with little work for the follower | same major version and same kind of machine. A damaged page image or a mistake in replay stays in the copy | PostgreSQL, streaming replication |
| **Rows** (logical) | table accounts, row 7: balance 400.00 | another version, another product, only some tables | each row is looked up again on the follower. PostgreSQL's logical replication doesn't carry `CREATE TABLE` and other changes of structure | MySQL (`ROW`, its default), MongoDB, logical replication in PostgreSQL |
| **Commands** (statements) | `UPDATE accounts SET ...` | small logs, one line for a million rows | every command with a random number or a clock can come out differently on each server | MySQL's `STATEMENT`, an old way. Redis sends commands too, and rewrites those that would come out differently |
| **Nothing**: the disk is shared | L sends log records to a storage service, and readers use the same storage | new readers within minutes, no second copy of the data | only within one provider's system | Amazon Aurora |

A rule for the choice: **physical** (bytes) for a standby that has to take over, **logical** (rows) for moving to another version or feeding another system ([Live Data Migration](../../../system-design/system-evolution/live-data-migration/README.md) uses it). MySQL has marked `binlog_format` as deprecated, so rows are the future there. What goes wrong with commands is shown in [Replica Drift](#fa-28), and the formats themselves are compared in [Replication Logs](../../replication-mechanics/replication-logs/README.md).

Sources: [[9]](#r9)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[16]](#r16)

<a id="lf-08"></a>
## `LF-08` What a Commit Waits For
<!-- Leader & Followers |  | When L says "done", and how that changes what can get lost -->
In this page's normal case, L says "done" as soon as its **own** disk has the change. The followers get it a moment later. That's called **asynchronous**, and it's the default of PostgreSQL's streaming replication.

| L waits for | A payment takes | If L is destroyed now |
|---|---:|---|
| its own flush | 0.9 ms | the last changes can be missing, although L said "done": those that F1 hasn't flushed |
| F1's flush too | 0.9 + 0.6 + 0.9 = 2.4 ms | F1 has everything that was confirmed |

The second line is **synchronous** replication. If F1 fails there, L has to wait or give up the promise. All of this, with its settings and its traps, belongs to [Synchronous vs Asynchronous Replication](../../replication-mechanics/synchronous-vs-asynchronous-replication/README.md). (**calc** from the reference table, without queues.)

Sources: [[3]](#r3)

<a id="us-09"></a>
## `US-09` Setting Up a Follower
<!-- Using It | From nothing to a copy | The commands that turn an empty machine into F1 -->
The photograph and the number on it are one command, `pg_basebackup`. Before it, L needs an account for the copier and a rule that lets it in. This is a new F1 for PostgreSQL 17. If you've never typed such lines, read only the sentences between them.

**First**, on L, in the language of the database: create an account that may copy, and limit how much log L keeps for a follower that stays away.

```sql
-- on L, once
CREATE ROLE copier LOGIN REPLICATION PASSWORD '...';
ALTER SYSTEM SET listen_addresses = 'localhost, 10.0.2.10';   -- L's own address. Needs a restart of L
ALTER SYSTEM SET max_slot_wal_keep_size = '200GB';   -- see below, the default is "no limit"
SELECT pg_reload_conf();
```

Without the second line, L only listens to programs on its own machine, and F1 hears "connection refused". The limit in the third is explained in [Replication Slots](#co-24): when a follower stays away for longer, L deletes the log, and the follower has to be copied again.

**Second**, on L, one line in the file that says who may connect from where. `hostssl` means encrypted connections only, so L needs `ssl = on` and a certificate. Debian's and Ubuntu's packages bring both, a server that was set up with `initdb` alone doesn't:

```
# on L, in pg_hba.conf: who may copy, and from where. Then reload.
hostssl  replication  copier  10.0.2.11/32  scram-sha-256
```

**Third**, on the empty machine F1: check on which machine you are, then copy everything from L.

```bash
hostname
sudo -u postgres pg_basebackup -h l.internal -U copier -D /var/lib/postgresql/17/main -R -C -S f1 -c fast -P
```

`-S f1 -C` creates the slot `f1` on L, so that L keeps the log from now on. `-R` writes down where F1 finds its leader, and creates the empty file `standby.signal`, which tells the server that it's a follower. `-c fast` starts at once instead of waiting for L's next regular checkpoint, and `-P` shows the progress. The command runs as `postgres`, the user of the database, or else the files have the wrong owner and the server won't start. Give F1 a name before its first start, with `cluster_name = 'f1'` in its `postgresql.conf`. Otherwise L sees every follower as `walreceiver`, and nobody can say which one is missing.

Then start the server, and look from L. An `lsn` (log sequence number) is PostgreSQL's word for a position in the log:

```sql
SELECT application_name, state, sent_lsn, write_lsn, flush_lsn, replay_lsn, replay_lag
FROM pg_stat_replication;
```

Three accidents belong to these lines:

- **`hostname` isn't decoration.** `pg_basebackup` wants an empty folder, so people delete the old one first. Two of the [real cases](#rc-34) below are about somebody who did that on the wrong machine.
- **A password in `-R`'s file.** The connection data ends up in `postgresql.auto.conf`. If the password came from `~/.pgpass`, keep it there.
- **The account may read everything.** `REPLICATION` means the whole server, all databases. Give it its own role and its own address.

The programs of this page run the same command with a slot on two servers on one computer. The lines for the network, `pg_hba.conf`, `sudo` and `cluster_name` weren't run here.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)

<a id="us-10"></a>
## `US-10` Reading from Followers
<!-- Using It |  | Which questions may get an answer that's a little old -->
Jette saw an old position, and for a spectator that's fine. For the player it wouldn't be. Before an application reads from followers, somebody has to sort its questions into two lists.

| Question | Where | Why |
|---|---|---|
| Is there enough money for this payment? | L, in the same transaction as the change | the answer decides something |
| Ana's balance, right after her own payment | L, or a follower that is known to be far enough | she knows what she did, and an old number looks like a lost payment |
| Ana's statements of last year | F1 or F2 | a few milliseconds don't matter |
| Tonight's report over all accounts | a follower of its own | it's long, and it disturbs others ([Replay Conflicts](#re-22)) |
| Is this email address already taken? | L, through a unique index | two people may ask at the same moment |

"Known to be far enough" can be exact, because every state has a number. The application remembers the position of its own change and lets the follower wait until it has replayed that position. PostgreSQL 19 has a command for it, `WAIT`. More ways, and what users see without them, are in [Replication Lag](../../replication-mechanics/replication-lag/README.md).

Two readings one after the other can also hit two different followers, first F1 and then the slower F2. Then time seems to run backwards: the payment is there, and after a reload it's gone. Sending each user to the same follower avoids that, until this follower fails.

Sources: [[8]](#r8)

<a id="us-11"></a>
## `US-11` Read Capacity & Write Ceiling
<!-- Using It |  | How much two followers add, and what they can never add -->
Every board shows the whole game, so every follower also has the work of the whole game. That's why followers multiply reads and never writes.

By hand, with the reference table: 5,000 changes a second take 40 % of L, so L can still answer 0.6 x 20,000 = 12,000 reads a second. Replay takes 15 % of a follower, which leaves 0.85 x 20,000 = 17,000. L, F1 and F2 together: 12,000 + 2 x 17,000 = **46,000 reads a second** instead of 12,000.

![Reads per second against writes per second for L alone, with two and with five followers. All lines fall, and all end at 12,500 writes a second](./figures/capacity.svg)
*Figure 10: Followers lift the line, and don't move the wall. At 12,500 changes a second L is full, with two followers or with twenty. Computed from the reference table, as in the line above.*

The wall stands at 5,000 / 0.4 = **12,500 changes a second** (**calc**). In practice it comes earlier, because the wait on a machine that's 90 % busy is long. Three more things to count before you order machines:

- **One of them will fail.** With F2 gone, 29,000 reads a second are left. Plan with that number, not with 46,000.
- **Five followers mean five times the traffic**, 50 MB/s out of L. A follower that feeds other followers takes this off L ([Cascading Replication](#co-26)).
- **Before you split the data**, look at what each change costs. An index that nobody uses is written on every change, a program that commits after every single row can commit once for a thousand, and a bigger machine is a purchase and not a project. After that comes [sharding](../../sharding-strategies/hash-partitioning/README.md): several leaders, each for a part of the accounts.

<a id="us-12"></a>
## `US-12` PostgreSQL, MySQL, MongoDB & Redis
<!-- Using It |  | The same design in four products, and where the defaults differ -->
All four have one leader and a list. They differ in what the list says, and in who acts when the leader dies. (GTID is MySQL's number for a transaction that's the same on all servers. Sentinel and Group Replication are parts of Redis and MySQL that watch the servers and choose a new leader.)

| | PostgreSQL 17 to 19 | MySQL 9.7 | MongoDB 9.0 | Redis 8 |
|---|---|---|---|---|
| The list | write-ahead log, bytes in pages | binary log, rows | oplog, one entry per changed document | stream of commands |
| A position | byte in the log, `0/5A3F8210` | file and byte, or a set of transaction numbers (GTID) | time stamp with a counter | replication ID and offset |
| "Done" means, by default | on the leader's disk | on the leader's disk | a majority has it (`w: "majority"`) | in the leader's memory. By default, copies go to the disk only now and then |
| Replay | one process | 4 workers, commits in the original order | several threads, in batches | one thread |
| A follower was away too long | needs a slot or an archive, or a new copy | needs the old binary logs, or a new copy | needs the oplog to reach back far enough, or a new copy | asks for the missing part. If the leader's buffer no longer has it, a full copy starts by itself |
| New leader | a person, or an extra program such as Patroni that watches the servers | a person, or a tool. Group Replication decides by itself | the group votes, after 10 s without the primary | a person, Sentinel or Redis Cluster |

Two cells deserve a second look. In PostgreSQL **nothing** in the database itself promotes a follower: without a tool, somebody gets a call at night. And MongoDB's commit waits for a majority, so its normal case is the synchronous one. (For MySQL, the default for the disk and the choice of a new leader come from the source code of 8.4. The other cells come from the manual of 9.7.)

Sources: [[3]](#r3)[[9]](#r9)[[10]](#r10)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[35]](#r35)[[36]](#r36)[[37]](#r37)[[38]](#r38)

<a id="us-13"></a>
## `US-13` When Another Design Fits Better
<!-- Using It |  | Four questions that lead away from a single leader, or back to it -->
A single leader is the right start for nearly every application. These questions show when it isn't:

```mermaid
flowchart TB
    A{"More changes than<br/>one machine bears?"} -->|yes| S["Sharding: one leader<br/>per part of the data"]
    A -->|no| B{"Must a write succeed<br/>while L can't be reached?"}
    B -->|"yes, everywhere,<br/>and conflicts are fine"| M["Several leaders,<br/>or no leader"]
    B -->|"yes, within seconds<br/>and without loss"| R["Consensus,<br/>such as Raft"]
    B -->|"no, a minute<br/>is acceptable"| P["Single leader with<br/>followers"]
```
*Figure 11: Size, availability and loss lead away from a single leader. If none of them does, it's the simplest design that works.*

"Without loss" and "a minute" are the words to argue about. A bank can live with a minute, but not with a lost payment. So a real one would take a single leader and let commits wait for F1, 2.4 ms instead of 0.9. This page goes on with the default, which doesn't wait, so that you see what's at stake. **Consensus** means that the servers agree by majority on each change and on who leads. [Raft](../../consensus/raft/README.md) is the best-known method for it. It needs no person at night and loses no confirmed change, and [Raft vs Primary-Replica](#sy-31) compares the two. [Leaderless stores](../leaderless-replication/README.md) go the other way.

A single leader **loses** in one common case that has nothing to do with size: users on several continents who all write. Then each change of most users crosses an ocean.

You can now run it. What you can't answer yet: what exactly is in those bytes, why does a follower stand still for thirty seconds although the network is fine, and why did the leader's disk fill up while everybody slept? That's Level 3.

# Level 3: Under the hood
One change on its way through two servers, the bytes that carry it, and what happens when one of them stops for a while.

| Parameter | Value | Where |
|---|---|---|
| Version | PostgreSQL 17.10, printed outputs from an Apple M1 Max with macOS | the programs next to this page |
| T1's debit | log position `0/5A3F8210`, account 7, Ana, 500.00 to 400.00 | set, and made real by `capture.py` |
| Largest piece the sender puts into one message | 128 KB | `MAX_SEND_SIZE` in `walsender.c` |
| `max_standby_streaming_delay` | 30 s | default |
| `max_slot_wal_keep_size` | -1, no limit | default |
| `wal_keep_size` | 0, nothing extra is kept | default |
| `hot_standby_feedback` | off | default |
| `wal_receiver_status_interval` | 10 s, the longest silence between two status reports | default |
| Replay of the first record after a quiet moment | 0.2 ms, with waking up the process. Under load the records follow each other at 50 MB/s | set |
| Reading a page that isn't in memory | 0.1 ms | set |
| Connections on L that work at the same time | 64 | set |
| Pages that aren't in memory, per change | 3 on a bad day | set |

Sources: [[1]](#r1)[[5]](#r5)

<a id="sm-14"></a>
## `SM-14` One Change in Slow Motion
<!-- Slow Motion | T1 from L to F1 | What is on which disk after each tenth of a millisecond, and who sees it -->
T1 is the transaction in which Ana pays 100.00, and its debit is the change that takes the money from her account. This is move 41 again, ten thousand times faster: a second at the chess evening is 0.1 ms here. Paulina's nine seconds of writing are L's flush of 0.9 ms, her three seconds on the telephone are the 0.3 ms to F1, and Jette is a reader who comes a millisecond too early. The positions are shortened to their last four digits.

![Slow motion in nine steps. The log position 8280 moves from L to F1's written, flushed and replayed positions, and a reader at F1 sees 500.00 before and 400.00 after replay](./figures/t1.svg)
*Figure 12: The same bytes become visible at F1 in three steps: written, flushed, replayed. A reader who comes before the third step sees the old balance.*

| Time | What happens | At the chess evening |
|---:|---|---|
| 0.0 ms | L puts the debit and the commit of T1 into its log, 112 bytes from `8210` on. They're only in memory | the rook stands on d1 |
| 0.9 ms | L's disk has them, up to `8280`. Ana's app hears "done", and the sender may start | the line is on Paulina's sheet |
| 1.2 ms | F1 has written them into its own log file, and reports `written` | Arvid has heard the line |
| 1.3 ms | a reader on F1 sees 500.00 | Jette looks up at second 13 |
| 1.5 ms | L learns that F1 has written them | |
| 2.1 ms | F1's disk has them too. It reports `flushed` and wakes the replay | the line is on Arvid's pad |
| 2.3 ms | replay has changed the page. The reader now sees 400.00 | the big rook moves |
| 2.4 ms | L learns: safe on two disks | |
| 2.6 ms | L learns: visible on F1 | |

(**calc** from the reference tables, without queues. L shows the new balance at 0.9 ms and F1 at 2.3, so F1 is 1.4 ms behind here. The 2 ms of the reference table leave room for the queues of a busy day.)

Two details of the order matter, and both are in the source code:

- **L sends nothing that it hasn't flushed.** It could start 0.9 ms earlier. But if L then crashed and came back without those bytes, F1 would have applied a change that never happened on L. The comment in `walsender.c` gives this reason: followers must not have applied any log that got lost on the leader. [Raft](../../consensus/raft/README.md) may send first, because there an unconfirmed entry can be taken back on every server. A PostgreSQL follower can't take back what it has replayed. So F1 can miss changes that L has, and never the other way round, as long as the flush is honest. With `fsync = off`, or a drive that says "done" too early, F1 can be ahead of an L that comes back. What F1 **can** have is a change whose "done" never reached Ana, because L died after the flush and before the answer. After such a crash the app has to look before it pays again.
- **F1 replays nothing that it hasn't flushed.** The receiver flushes, raises the shared position, and only then wakes the replay (`XLogWalRcvFlush`). So `written`, `flushed`, `replayed` always come in this order.

Sources: [[1]](#r1)[[6]](#r6)

<a id="sm-15"></a>
## `SM-15` The Four Positions
<!-- Slow Motion |  | Which of the four numbers grows tells you what's slow -->
A PostgreSQL position is a byte number in an endless log, written in hexadecimal (base 16) with a slash in the middle. So "how far behind" is a subtraction. T1's debit starts at `0/5A3F8210`, and the end of its commit is `0/5A3F8280`: hex 280 minus hex 210 is hex 70, which is **112 bytes**.

The same number tells you the file. A log file has 16 MB, which is six hex digits. `5A` is the number of the file, `3F8210` is the place in it: byte 4,162,064 of `00000001000000000000005A`. (The leading `00000001` is the timeline, see [Unsent Tail & Timelines](#fa-27).)

L keeps four such numbers for each follower, in the view `pg_stat_replication`. Each gap between two of them has its own cause:

| Gap | Something is slow here | First look at |
|---|---|---|
| L's position minus `sent` | the sender, or the network is full | bandwidth, L's processor |
| `sent` minus `written` | the way | round trip, packet loss |
| `written` minus `flushed` | F1's disk | flush times on F1 |
| `flushed` minus `replayed` | F1's replay | a long report, or replay at its limit |

Here is the last gap on purpose. A program writes 2,000 payments a second, and for three seconds the replay on F1 is paused with `pg_wal_replay_pause()`:

```text
$ python3 positions.py
calm: F1 shows the new balance 0.1 ms after L said yes (median of 300, slowest 4.9 ms)
DROP TABLE has reached F1 after 0.1 ms (median of 20, slowest 1.9 ms)

2,000 payments/s, replay is paused from second 3 to 6. MB behind L:
second   sent  written  flushed  replayed
   0.5   0.04     0.08     0.08      0.10
   1.0   0.00     0.00     0.00      0.00
   1.5   0.00     0.00     0.00      0.00
   2.0   0.00     0.03     0.03      0.03
   2.5   0.00     0.00     0.00      0.00
   3.0   0.00     0.00     0.00      0.00
   3.5   0.00     0.00     0.00      1.01
   4.0   0.00     0.00     0.00      1.81
   4.5   0.00     0.00     0.00      2.48
   5.0   0.00     0.00     0.00      2.92
   5.5   0.00     0.00     0.00      3.31
   6.0   0.00     0.00     0.00      3.65
   6.5   0.00     0.00     0.00      0.00
   7.0   0.00     0.00     0.00      0.00
   7.5   0.00     0.00     0.00      0.00
   8.0   0.00     0.00     0.00      0.00
   8.5   0.00     0.00     0.00      0.00
   9.0   0.00     0.00     0.00      0.00
   9.5   0.00     0.00     0.00      0.00
log written during the pause: 2.52 MB of whole pages and 1.04 MB of everything else

8 writers as fast as they can for 5 s, then F1 replays the same log alone:
42,641 payments/s, 40 MB of log in 5 s, replayed in 0.47 s = 10.7 times as fast
43,074 payments/s, 40 MB of log in 5 s, replayed in 0.59 s = 8.4 times as fast
40,457 payments/s, 43 MB of log in 5 s, replayed in 0.60 s = 8.3 times as fast
slowest round 8 times, fastest 11 times
```

![MB behind L over ten seconds. The replayed line rises between second 3 and 6 and falls back to zero at once, the other three stay at zero](./figures/positions.svg)
*Figure 13: Replay stands still, and the other three positions go on. The bytes are safe on F1, but nobody can see them. Measured by positions.py on an Apple M1 Max.*

Read the output from top to bottom:

- **In the calm case** F1 shows a new balance after 0.1 ms. That's far below the 1.4 ms of the slow motion, because there's no network here, and a flush on macOS doesn't wait until the drive itself has everything. What's left is the work of the processes. The bank's milliseconds come from its disks and its cable.
- **During the pause**, 6,000 payments make up to 3.65 MB. T1 took 112 bytes, and 6,000 x 112 bytes are only 0.67 MB. A part of the difference are new index entries, for rows whose page had no room for a second version. The larger part are whole pages: the first change to a page after a checkpoint puts the whole page into the log, 2.52 MB in these three seconds. That's also why the line gets flatter: more and more pages have already had their first change.
- **The last four rows** are read in [Replay with One Process](#re-20).

Sources: [[31]](#r31)

<a id="wi-16"></a>
## `WI-16` Handshake: "I Have Everything up to Here"
<!-- On the Wire | Real messages | How F1 asks for the log, and who remembers what -->
Selin said "I'm at 30", and that's nearly the whole protocol. For the next topics a small listener sat between L and a real F1 and wrote down each byte (`capture.py`). This is how F1 began:

```text
$ python3 decode.py hello
F1: IDENTIFY_SYSTEM
L:  7725174705985855600 | 1 | 0/5A000000 | NULL
F1: START_REPLICATION SLOT "f1" 0/5A000000 TIMELINE 1
L:  W (from here on, both sides send copy data)
```

1. `IDENTIFY_SYSTEM`: who are you? L answers with the number of its database, which was drawn when it was created. A follower with another number is refused, even if its tables look the same. Then come its timeline (1) and its current position.
2. `START_REPLICATION`: send me everything from `0/5A000000` on. F1 found out the position itself, from its own log. L doesn't have to remember it. It only uses the slot to know what it must **keep**.
3. `W`: from now on, both sides talk whenever they like, on the same connection.

F1 asked for a round number, because the base backup had just ended the log file before. If it already has a part of a file, it still asks from the beginning of that file and writes the known part again. That costs at most 16 MB, and it leaves no file with a gap.

Sources: [[2]](#r2)[[6]](#r6)

<a id="wi-17"></a>
## `WI-17` Log Message, Byte by Byte
<!-- On the Wire |  | The 142 bytes in which Ana's 100.00 travel -->
Ana's payment travels in 142 bytes. 30 of them are the envelope, and 112 are a piece of L's log file, unchanged.

![A message of 142 bytes: a head of 30 bytes with d, length, w, start, end and clock, then record 1 with 72 bytes, the commit record with 34 and 6 filling bytes](./figures/message.svg)
*Figure 14: The envelope says where the piece belongs. The content is what L has on its disk, byte for byte.*

```text
$ python3 decode.py data
L sends 142 bytes
64                                               d: copy data
00 00 00 8d                                      length 141, without the letter
77                                               w: a piece of the log
00 00 00 00 5a 3f 82 10                          it starts at 0/5A3F8210
00 00 00 00 5a 3f 82 80                          L has flushed up to 0/5A3F8280
00 03 06 dd 55 16 6d d9                          L's clock, in microseconds since 2000-01-01
112 bytes of log, the same bytes as in L's file:
    0/5A3F8210   48 00 00 00 e5 02 00 00 70 01 00 5a 00 00 00 00
    0/5A3F8220   40 0a 00 00 8b ed 47 a3 00 20 0c 00 7f 06 00 00
    0/5A3F8230   05 00 00 00 00 40 00 00 00 00 00 00 ff 0e 08 00
    0/5A3F8240   06 00 03 80 02 28 18 00 40 9c e5 02 00 00 03 00
    0/5A3F8250   00 60 00 00 00 00 04 00 22 00 00 00 e5 02 00 00
    0/5A3F8260   10 82 3f 5a 00 00 00 00 00 01 00 00 f3 f5 58 c0
    0/5A3F8270   ff 08 dd 67 16 55 dd 06 03 00 00 00 00 00 00 00
```

The sender doesn't understand what it sends. It copies bytes from a file into a connection, up to 128 KB at once, and that's why one leader can feed several followers with little effort. Position `0/5A3F8280` is the first byte that F1 does **not** have yet, the next line to ask for.

Sources: [[1]](#r1)[[2]](#r2)

<a id="wi-18"></a>
## `WI-18` What T1's Record Says
<!-- On the Wire |  | How 72 bytes name a page, a slot and two changed bytes -->
"Rook to d1" fits into a few letters because everybody has the same board. The log record is as short for the same reason: F1 has the same page 0 with the same old row in slot 3.

```text
$ python3 decode.py record
48 00 00 00                                      this record has 72 bytes
e5 02 00 00                                      transaction 741
70 01 00 5a 00 00 00 00                          the record before it starts at 0/5A000170
40 0a                                            what: HOT_UPDATE (0x40) of Heap (10), a changed row
00 00                                            unused
8b ed 47 a3                                      checksum (CRC-32C) of the record
00 20 0c 00                                      one page is changed, with 12 bytes of row data
7f 06 00 00 05 00 00 00 00 40 00 00              tablespace 1663, database 5, table file 16384
00 00 00 00                                      page 0 of that file
ff 0e                                            14 bytes about the update follow the row data
08 00 06 00                                      as in the old row: the first 8 bytes and the last 6
03 80 02 28 18 00                                header of the new row, and a filling byte
40 9c                                            the bytes that differ: 40000 cents = 400.00
e5 02 00 00                                      the old row was ended by transaction 741
03 00                                            old row: slot 3 of the page
00 60                                            flags: parts of the old row are left out
00 00 00 00                                      nobody has ended the new row
04 00                                            new row: slot 4
```

The row in the database has 40 bytes. The record brings **two** of them, `40 9c`. That's 40000 in little-endian, lowest byte first, so 400.00 in cents. The old balance 50000 was `50 c3`. Account number, name and the six upper bytes of the balance are the same as before, so the record only says "copy the first 8 and the last 6 bytes from the old row".

PostgreSQL's own tool shows the same record, and the commit after it:

```text
$ python3 decode.py waldump
rmgr: Heap        len (rec/tot):     72/    72, tx:        741, lsn: 0/5A3F8210, prev 0/5A000170, desc: HOT_UPDATE old_xmax: 741, old_off: 3, old_infobits: [], flags: 0x60, new_xmax: 0, new_off: 4, blkref #0: rel 1663/5/16384 blk 0
rmgr: Transaction len (rec/tot):     34/    34, tx:        741, lsn: 0/5A3F8258, prev 0/5A3F8210, desc: COMMIT 2026-12-30 19:03:35.202781 UTC
```

This shortness has a price. The record means nothing without the right page below it. If F1's page 0 were damaged, or if F1 had skipped one earlier record, the two bytes would land in a wrong row, and nothing in this record says so. The checksum protects the **record** on its way, not the page it's applied to. That's the kind of accident Uber met in [`RC-33`](#rc-33).

Sources: [[7]](#r7)[[34]](#r34)

<a id="wi-19"></a>
## `WI-19` What F1 Answers
<!-- On the Wire |  | Three reports of 39 bytes, and why one of them isn't enough -->
F1 reports three times for one payment, once for each step of the slow motion. "After" counts from the clock in L's message:

```text
$ python3 decode.py answers
   after  written    flushed    replayed
 2441 us  0/5A3F8280 0/5A3F8210 0/5A3F8210
 2548 us  0/5A3F8280 0/5A3F8280 0/5A3F8210
 3312 us  0/5A3F8280 0/5A3F8280 0/5A3F8280
the last one, byte by byte:
64                                               d: copy data
00 00 00 26                                      length 38
72                                               r: status of a follower
00 00 00 00 5a 3f 82 80                          written
00 00 00 00 5a 3f 82 80                          flushed
00 00 00 00 5a 3f 82 80                          replayed
00 03 06 dd 55 16 7a c9                          F1's clock
00                                               0: no answer needed
```

The first answer has only `written` moved, the second also `flushed`, the third also `replayed`. This is where the four positions of [The Four Positions](#sm-15) come from, and a commit that waits for F1 waits for one of these messages.

The times here are from one run, with a listener in between and both servers on one busy laptop. They show the order, not the speed. And one report isn't enough: if F1 answered only at the end, L couldn't tell a slow disk from a slow replay.

Sources: [[2]](#r2)[[6]](#r6)

<a id="re-20"></a>
## `RE-20` Replay with One Process
<!-- Replay | One reader of the list | Why a follower can fall behind a leader with 64 cores -->
In the hall, one person moves the pieces, however many players there are. In PostgreSQL, L works with many processes at the same time, and F1 replays with **one**. If two records touch the same page, their order matters, and one process gets that right without any effort.

That sounds like a bottleneck, and often it isn't. L has to understand each command, find the row, check the rules and wait for its disk. The replay only does the last bit: this page, these bytes. In the measurement above, one replay process went through the work of eight writers 8 to 11 times as fast as they had produced it. (The three rounds differ, and the reason isn't explained here.)

The measurement hides the case that hurts: **all its pages were in memory.** When a page has to come from the disk first, the numbers turn around. With the values of the table above, 0.1 ms for a read:

- L has 64 connections, and each waits for its own read. Together they get up to 64 / 0.1 ms = 640,000 pages a second, if the drive can do that many.
- The replay waits for one read after the other: 1 / 0.1 ms = **10,000 pages a second**. With 5,000 changes a second that each touch three cold pages, it needs 15,000. It never catches up.

Since version 15, PostgreSQL looks ahead in the log and asks for the pages early (`recovery_prefetch`, default `try`, only where the system has `posix_fadvise`, so on Linux and not on macOS). Whole pages in the log help too, because then nothing has to be read. That's the reason why a longer distance between checkpoints makes the log smaller and the replay slower.

A replay that's too slow by 10 % is worse than it sounds. It isn't "10 % behind", it falls behind by 6 more minutes every hour.

Sources: [[28]](#r28)

<a id="re-21"></a>
## `RE-21` MySQL: Relay Log & Parallel Workers
<!-- Replay |  | How several workers replay one list without mixing up its order -->
MySQL ships rows and not pages, so its follower has more work per change and needs help. It splits the job: a receiver writes the leader's list into files of its own, the **relay log**. A coordinator reads them and gives the transactions to workers, four by default.

Which ones may run side by side? Those that can't touch the same rows, and L knows them. If two transactions were both ready to commit at the same time, both held all their locks. So they had no row in common, and L writes that into the binary log as two numbers:

| Transaction | `last_committed` | `sequence_number` | May start as soon as |
|---|---:|---:|---|
| Ana pays | 40 | 41 | 40 is done |
| Bruno pays | 40 | 42 | 40 is done, so together with 41 |
| Carl pays | 40 | 43 | 40 is done, so together with 41 and 42 |
| Ana pays again | 41 | 44 | 41 is done |

(An example, with the numbers of this page.) A quiet leader commits one after the other, so by this rule nothing may run in parallel. **Writesets** find more: L compares fingerprints of the changed rows, and calls everything independent that shares none. In 8.0 this had to be switched on. Since 8.4 it needs row format, and the option that chose the method is gone.

By default the workers also **commit** in the original order (`replica_preserve_commit_order`). Without it, a reader could see payment 43 before 41, a state that never existed on L. Four workers can't help at all with one large transaction: a `DELETE` of ten million rows is a single job for a single worker.

Sources: [[9]](#r9)[[10]](#r10)[[29]](#r29)[[30]](#r30)

<a id="re-22"></a>
## `RE-22` Replay Conflicts
<!-- Replay |  | Why a long report on F1 is canceled, or stops the replay for everybody -->
Somebody in the hall is still drawing the position after move 40, and Arvid wants to move the rook. Either the artist loses the picture, or everybody else waits.

On F1 it looks like this. A report reads a table for a long time and must see it as it was at the start. Meanwhile somebody deletes rows on L, and L's clean-up ([vacuum](../../../data-storage/day-to-day-operations/vacuum-dead-rows/README.md)) removes them for good. L would never remove rows that one of its own readers still needs. But L doesn't know about the report on F1. The clean-up arrives in the log, and the replay stands before a page that the report still needs.

F1 waits, by default for up to 30 seconds, and then cancels the report. Here with 2 seconds:

```text
$ python3 trouble.py report
report on F1 counts 100000 payments
one second later F1 has received everything: True
and has replayed everything:                 False
after 2 seconds:
ERROR:  canceling statement due to conflict with recovery
DETAIL:  User query might have needed to see row versions that must be removed.
```

The second and third line are the lesson: F1 had received everything, and showed **none of it to anyone** while it waited. So one report makes F1 up to 30 seconds late for all its readers. There are three ways out, and each has a loser:

| Setting | The report | The other readers of F1 | L |
|---|---|---|---|
| `max_standby_streaming_delay = 0` | is canceled at once | always fresh | nothing |
| `max_standby_streaming_delay = -1` | always finishes | can be hours late | nothing. But whoever takes over from this F1 waits for the replay first |
| `hot_standby_feedback = on` | isn't canceled by clean-ups | fresh | keeps dead rows as long as the report runs, and its tables grow |

The feedback only helps against clean-ups. An `ALTER TABLE` or `DROP TABLE` on L takes a lock that the report on F1 stands in the way of, and then the first two rows decide. The usual answer is a follower only for reports, with a long delay, and another one with a short delay that can take over. The 30 seconds count from the arrival of the log, not from the start of the report, so a report on a follower that is already late has less.

Sources: [[5]](#r5)[[17]](#r17)

<a id="co-23"></a>
## `CO-23` Base Backup of a Moving Database
<!-- Copies | A picture that takes three hours | How a copy is right although the data changed under it -->
Taking the photograph of the table takes a second. Copying 2 TB takes 2,000,000 MB / 200 MB/s = 10,000 s = **2.8 hours**, and L goes on working all the time. The first page is copied before 50 million changes that the last page already contains. The result is a picture that never existed.

The log repairs it. `pg_basebackup` notes the position before the first page:

```text
$ python3 decode.py label
START WAL LOCATION: 0/59000028 (file 000000010000000000000059)
CHECKPOINT LOCATION: 0/59000080
BACKUP METHOD: streamed
BACKUP FROM: primary
START TIME: 2026-12-30 19:03:19 UTC
LABEL: pg_basebackup base backup
START TIMELINE: 1
```

F1 starts its replay **there**, and not at the end. Each page carries the position of its last change in its header. If a record is older than the page, F1 leaves it out. If it's newer, F1 applies it. Pages that were copied halfway through a change don't matter either, because during a backup the log holds the whole page at its first change. When F1 has replayed to the position at which the copying **ended**, all pages show the same moment. Before that, it doesn't answer any question.

Now the bill for F3 (**calc**):

1. Copying takes 2.8 hours. In this time L writes 10,000 s x 10 MB/s = **100 GB** of log. `pg_basebackup` fetches it over a second connection at the same time (`-X stream`, the default), so it lies on **F3's** disk.
2. F3 replays 50 MB/s, and L adds 10 MB/s. So it gains 40 MB/s: 100,000 MB / 40 = 2,500 s = **42 minutes**. In detail: its own 100 GB take 100,000 / 50 = 2,000 s, and in this time it doesn't ask L for more. So L has to keep 2,000 s x 10 MB/s = **20 GB**. Then F3 fetches those, and the last 500 s are for them and for what comes in meanwhile.
3. F3 is level with L after 12,500 s = **3.5 hours**.

![GB of log that F3 still has to replay against hours. It rises to 100 GB after 2.8 hours and falls to zero after 3.5 hours](./figures/catchup.svg)
*Figure 15: F3 collects 100 GB of log while it copies, and works through it afterwards. Computed from the reference table, as in the lines above.*

That's the job of the slot here. Without it, or an archive, L may delete those 20 GB at one of its checkpoints, and the finished copy is worthless. If you copy the files with another tool, nobody fetches the log on the side, and L has to keep all of it.

The formula has a trap: time = backlog / (replay − write). If L rebuilds large indexes at night and writes 45 MB/s of log, the difference is 5 MB/s, and the same 100 GB take 5.6 hours. With 50 MB/s F3 never gets there. (Payments alone can't do that here: at the ceiling of 12,500 a second they make 25 MB/s.) So start a copy when such work is over, and don't do it from L if a follower can give it: `pg_basebackup` works from F1 too.

Sources: [[4]](#r4)[[20]](#r20)

<a id="co-24"></a>
## `CO-24` Replication Slots
<!-- Copies |  | The promise that protects a follower and can fill the leader's disk -->
Paulina keeps her old sheets because Selin is at 30. A slot is that note, as a small file on L: "f1 has everything up to here". Without it, L deletes old log files after its checkpoints, whether F1 has them or not. With it, L keeps them, and the default for how much is **no limit**.

`trouble.py` switches F1 off and lets L go on writing. First with the default:

```text
$ python3 trouble.py slot
limit: -1
log written   log on L's disk   slot f1
       0 MB             34 MB   reserved
      32 MB             50 MB   reserved
      64 MB             84 MB   reserved
      96 MB            101 MB   reserved
     128 MB            134 MB   extended
     160 MB            168 MB   extended
     193 MB            201 MB   extended
     225 MB            235 MB   extended
     257 MB            268 MB   extended
F1 is switched on again and gets everything. Log on L's disk: 67 MB
```

Then the same with a limit of 100 MB:

```text
$ python3 trouble.py limit
limit: 100MB
log written   log on L's disk   slot f1
       0 MB             34 MB   reserved
      32 MB             50 MB   reserved
      64 MB             84 MB   reserved
      96 MB            101 MB   reserved
     128 MB             67 MB   lost
     160 MB             67 MB   lost
     193 MB             67 MB   lost
     225 MB             67 MB   lost
     257 MB             67 MB   lost
F1 is switched on again: FATAL:  could not receive data from WAL stream: ERROR:  requested WAL segment 000000010000000000000003 has already been removed
```

![MB of log on L's disk against MB written. Without a limit the line rises to 268 MB. With a limit of 100 MB it falls back to 67 MB at 128 MB written](./figures/slot.svg)
*Figure 16: Without a limit, F1's absence is paid for by L's disk. With one, it's paid for by F1, which has to be copied again. Measured by trouble.py.*

Both outcomes are bad, but not equally bad. A lost follower costs an afternoon. A full disk on L stops **every** write of the bank. In numbers, for the reference database: 2 TB are free, and the log grows by 36 GB an hour. So L stops after 2,000 / 36 = 55.6 hours, **2.3 days** after somebody switched off F2 on a Friday evening without dropping its slot. That's Sunday night. On a test database that writes little, the same mistake takes months, and by then nobody remembers F2.

Choose the limit from the longest absence that you want to survive: 200 GB / 10 MB/s = 20,000 s = **5.6 hours**. The states in the output are the warning signs:

| `wal_status` | Means |
|---|---|
| `reserved` | what the slot needs fits into the normal size of the log (`max_wal_size`) |
| `extended` | L keeps more than usual, for this slot |
| `unreserved` | the limit is passed. At the next checkpoint files will go |
| `lost` | files are gone. The follower can't go on from L |

The limit is checked at checkpoints, so the log can grow beyond it for a while. Leave room for that. Since version 18 there's also `idle_replication_slot_timeout`, which ends slots that nobody has used for some time. It's off by default. And a slot that was used for moving to a new version, or for feeding another system, does the same harm as one for a follower, as [`RC-36`](#rc-36) shows.

Sources: [[5]](#r5)[[18]](#r18)[[19]](#r19)

<a id="co-25"></a>
## `CO-25` Catch Up, Rewind or Copy Again
<!-- Copies |  | Three ways back for a server that was away, and how to tell which one is open -->
F1 comes back after a while. What it needs depends on two questions: does anybody still have the log from its position on, and is its own log still a part of L's?

```mermaid
flowchart TB
    A{"Has F1 anything that<br/>the leader doesn't have?"} -->|no| B{"Is the log since F1's<br/>position still somewhere?"}
    B -->|"on L"| C["Catch up over<br/>the connection"]
    B -->|"in the archive"| D["Fetch it with<br/>restore_command"]
    B -->|"nowhere"| E["Copy again"]
    A -->|"yes, it was the<br/>leader before"| F{"Were wal_log_hints or<br/>checksums switched on?"}
    F -->|no| E
    F -->|yes| H{"Is the old leader's log<br/>back to the split there?"}
    H -->|yes| G["pg_rewind"]
    H -->|no| E
```
*Figure 17: The first question is about history, the second about the log. Everything is copied again if the log is gone, or if the old leader lacks a setting or its own log since the split.*

**Catch up or copy, if both are possible?** Copying takes 3.5 hours. Catching up 3.5 hours at a gain of 40 MB/s covers 500 GB of log, and that's an absence of 13.9 hours. If F1 was away longer than that, a new copy is faster (**calc**, and `build/ex1.py` prints the table). Even then, catching up can be the better choice. A new copy begins by deleting F1's folder, and if it breaks off after two hours, F1 has nothing.

`pg_rewind` finds the pages that an old leader changed after the split and fetches only those from the new one. For that it reads the old leader's own log back to the last checkpoint before the split, from its folder or the archive. And it needs one of the two settings **before** the accident. In version 17 both are off by default. Since 18, `initdb` switches checksums on.

Sources: [[3]](#r3)[[27]](#r27)[[33]](#r33)

<a id="co-26"></a>
## `CO-26` Cascading Replication
<!-- Copies |  | A follower that feeds other followers -->
If the café had telephoned Arvid instead of Paulina, she would have had one call less. A PostgreSQL follower can have followers too: it sends on what it has flushed itself.

It pays when many copies stand far away. Ten followers in Frankfurt that all ask L send 10 x 10 MB/s = 100 MB/s over the long cable. If one of them asks L and nine ask that one, it's 10 MB/s.

It costs a step more: the last one is late by the sum of both ways. And if the middle one dies, all behind it stand still until they ask somebody else. They can, with the same position, because the log is the same everywhere (`build/ex3.py` does it).

Sources: [[3]](#r3)

<a id="fa-27"></a>
## `FA-27` Unsent Tail & Timelines
<!-- When It Fails | Two histories | What is missing when L dies, and why L can't simply come back -->
Move 42 was on Paulina's sheet and nowhere else. In a database the tail is what L has confirmed and no follower has flushed. How much is that?

| Situation | L's log that F1 doesn't have | Changes |
|---|---|---:|
| Calm: 0.3 ms on the way and 1.7 ms to flush, on average | 2.0 ms | 10 |
| F1's network or disk is 200 ms late | 200 ms = 2 MB | 1,000 |
| F1's **replay** is 200 ms late, everything is flushed | 0 | 0 |
| F2 takes over from Frankfurt: 45 ms on the way and 1.7 to flush | 46.7 ms | 234 |

(**calc**: time x 5,000 changes a second. What's counted per second needs the average flush of 1.7 ms, not the usual 0.9.) This is the cautious count. If only L dies and F1 lives on, F1's receiver flushes what has already arrived before it ends, and in the calm case only the way is lost: 0.3 ms, 1 or 2 changes. The third row is worth a second look. Lag in what readers **see** and loss are two different numbers. What F1 has flushed it will replay before it becomes the leader, however long that takes. So an alarm for loss looks at `flush_lsn`, and one for old answers at `replay_lsn`.

After the change of leaders there are two different records at the same position, like the two moves with number 42. PostgreSQL gives every new leader a new number for its history, the **timeline**. It writes down where the old one ended, and names its log files after it: `00000002...` instead of `00000001...`. If old L comes back as a follower, its log on timeline 1 already goes past the point of the split. It can't follow, and it doesn't stop either. `trouble.py` lets L die with a row 42 that F1 doesn't have, promotes F1, and starts L again as its follower:

```text
$ python3 trouble.py fork
old L's log: new timeline 2 forked off current database system timeline 1 before current recovery point
F1, the new leader, has:    41 43
old L still answers with:   41 42
```

Old L repeats this line in its log, waits, and **goes on answering reads** with a 42 that no longer exists. If its tail reaches into the next log file, the new leader refuses the request too ("not in this server's history"). Either way it's you who has to act.

![Three rows of log lines. Old L has 40, 41 and 42 queen to f6 on timeline 1. The new leader has 40, 41, 42 king to h8 and 43 on timeline 2. Old L afterwards has the same lines as the new leader](./figures/fork.svg)
*Figure 18: Up to 41 both have the same history. Old L has to give up its own 42 before it may follow, by a rewind or by a new copy.*

`build/step4.py` shows the same in Python: with the check, and without it, where two servers end with the same position and different balances.

Which follower takes over, how the others and the applications find it, and how one keeps old L from accepting payments, belongs to [Failover & Promotion](../../replication-mechanics/failover-promotion/README.md).

Sources: [[3]](#r3)[[27]](#r27)

<a id="fa-28"></a>
## `FA-28` Replica Drift
<!-- When It Fails |  | How a copy becomes different without any error message -->
Lag heals by itself. Drift doesn't: F1 has the same position as L and other data. Three ways lead there.

- **Commands instead of results.** "Give Ana a random bonus" runs on L and on F1, and each server draws its own number. MySQL's manual has a list of such functions, among them `RAND()`, `UUID()` and `SYSDATE()`. A `DELETE ... LIMIT 10` without an order belongs to them too: which ten?
- **Writing on the follower.** A PostgreSQL follower refuses that. A MySQL follower accepts them by default. `read_only` stops ordinary users, and only `super_read_only` stops the administrator too, the one who wanted to repair "only this one row".
- **A mistake in the copying itself**, as in the case of Uber.

A failed replay is the good case, because it stops. The dangerous one is a change that fits: the balance is set, only to a wrong number. That's why someone has to compare. The rule from `build/ex2.py`: **compare checksums at the same position**, or you only measure the lag. For MySQL, `pt-table-checksum` does it by sending the comparison itself through the log, so that each server computes it at the same place. In PostgreSQL, `pg_amcheck` looks for damaged tables and indexes. It checks one server and doesn't compare two, so a wrong balance in a healthy page isn't its business.

And when they differ? Copy again. Repairing single rows works only if you know why they differ, and then you know of all others too.

Sources: [[12]](#r12)[[35]](#r35)[[39]](#r39)[[40]](#r40)

<a id="fa-29"></a>
## `FA-29` Replication Isn't a Backup
<!-- When It Fails |  | How long the cat needs to reach every copy, and what stays out of her reach -->
The cat needs 0.1 ms to the next board. That's what the measurement above printed for `DROP TABLE` on two servers on one computer, counted from the moment at which the client heard "done". In the reference database it's 1.4 ms. No person is that fast.

![Shelves filled with reels of magnetic tape on both sides of a narrow aisle](./figures/tape-library.jpg)
*Figure 19: Tapes on a shelf don't follow the leader. That's their value. Photo: U.S. Department of Agriculture, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Magnetic_tape_library_at_USDA.jpg). Cut to its lower half and scaled down.*

| Accident | A follower helps | A backup with the log since then helps |
|---|---|---|
| L's machine burns | yes, within a minute | yes, within hours |
| `DROP TABLE`, or an `UPDATE` without `WHERE` | no | yes, up to the moment before |
| A program writes wrong balances for a week | no | yes, if you still have the old backup |
| Somebody deletes the data folder of L | yes, it isn't a change in the log | yes |
| The provider's account is closed | no, if both are in it | only if it's stored elsewhere |

Between the two stands the **delayed follower**. With `recovery_min_apply_delay = '1h'` it receives the log at once and replays it an hour later. If somebody notices the mistake within the hour, the table can be saved. `trouble.py` does it to the last step:

```text
$ python3 trouble.py late
1. DROP TABLE on L
2. replay paused. F1 has the log of it, and still 1000 payments
   its first record: Standby LOCK
3. replayed up to this record: 1001 payments
4. copied back to L: 1001 payments
   F1 is not connected, and its slot keeps L's log
5. target removed, F1 has caught up: 1001 payments, and the delay is 1h again
```

Between 2 and 3 lies the part that people forget. `pg_waldump` finds the transaction of the `DROP`, `recovery_target_lsn` with `recovery_target_inclusive = off` makes F1 stop just before its **first** record, and with that the delay is set to 0 and F1 restarted. Between 4 and 5 lies the clean-up. With the target still set, F1 stays paused and unconnected, and its slot fills L's disk. So the target goes, F1 catches up **without** the delay, and gets the delay back at the end. (`pg_dump` brings back the table with its indexes. Changes to it after the `DROP` don't exist, and foreign keys that a `DROP ... CASCADE` removed from other tables have to be made again.)

This way is only open while an older commit still waits before the `DROP`. **The delay holds back commits and nothing else.** The lock of the `DROP` is replayed at once when it's next in line, which happens on a database where nobody else writes, or when the hour is nearly over:

```text
$ python3 trouble.py lock
1. DROP TABLE on L. F1 waits an hour before the COMMIT, and a question to F1 gets:
   ERROR:  canceling statement due to lock timeout
2. target before the first record of the DROP. F1 doesn't start:
   requested recovery stop point is before consistent recovery point
3. target before the COMMIT. F1 starts, and a question gets:
   ERROR:  canceling statement due to lock timeout
4. F1 is promoted at this place: 1001 payments
```

The questions hang, and `lock_timeout` only turns the waiting into an error. F1 can't go back before the lock either. What frees them is the way forward: stop before the `COMMIT` and **promote F1 there**. A `DROP` that never committed doesn't count, so its lock goes and the table is back. The price is F1: it's now a leader of its own. Copy the table to L, keep every application away from F1, and set it up again as a follower.

**Never promote a delayed follower without such a target.** Before it becomes a leader it replays everything that waits, the `DROP` too, and it no longer observes the delay.

A delayed follower doesn't replace a backup. It must not be the one that takes over, and it needs disk space for the waiting log, 36 GB for an hour. If commits wait for it with `remote_apply`, each takes an hour.

How to restore to a moment is the subject of [Point-in-Time Recovery](../../../data-storage/backup-recovery/point-in-time-recovery/README.md).

Sources: [[5]](#r5)

<a id="sy-30"></a>
## `SY-30` Shared Storage: Amazon Aurora
<!-- Other Designs | Log without copies | What is left of this page when all servers use one disk -->
What if the hall and the café looked at the same board? In Aurora, the leader sends its log records to a storage service and never writes pages itself. The storage keeps six copies in three buildings, and builds the pages from the records when somebody needs them. A change counts when four of the six have its record.

| | L and F1 of this page | Aurora |
|---|---|---|
| Copies of the data | one per server | six in the storage, whatever the number of servers |
| A new reader | 3.5 hours of copying | nothing to copy |
| What a reader does with the log | replays every record | only changes pages that it has in memory, and drops the rest |
| Lag | 2 ms, minutes in bad cases | "usually much less than 100 milliseconds", in Amazon's words |
| A table is dropped | gone everywhere | gone everywhere |
| Changes per second | one writer's limit | one writer's limit |

The last two rows are the point. Shared storage removes copying, catching up and slots, and it neither lifts the write ceiling nor replaces a backup. The full story is in [Shared-Storage Databases](../../../data-storage/cloud-native-databases/shared-storage-databases/README.md).

Sources: [[13]](#r13)[[32]](#r32)

<a id="sy-31"></a>
## `SY-31` Raft vs Primary-Replica
<!-- Other Designs |  | The same list, and who decides after a crash -->
Both send one ordered log from a leader to followers. The difference is what happens at the moment when the leader is silent.

| | Single leader, as on this page | [Raft](../../consensus/raft/README.md) |
|---|---|---|
| Who names the new leader | somebody outside: a person or a tool | the servers themselves, by majority |
| A confirmed change can get lost | yes, if commits don't wait for a follower | no, as long as a majority of the disks survives |
| Servers for one failure | 2, and an outside judge | 3 |
| One of two servers left | works | with 3 members, one alone can't write |
| Old leader comes back | has to be stopped or rewound from outside | gives up its unconfirmed entries by itself |
| A slow follower | doesn't slow anybody down (asynchronous) | doesn't either, as long as a majority is fast |

The two are often combined. Patroni, for example, keeps "who is the leader" in a store such as etcd, a small group of servers that uses Raft, and the terabytes stay in PostgreSQL. So the difficult decision is made by a majority, and the mass of data takes the simple way.

Sources: [[37]](#r37)[[41]](#r41)

<a id="op-32"></a>
## `OP-32` What to Watch
<!-- Running It | Numbers and alarms | Three questions to the two servers, and a clock that lies -->
"How far is the hall?" is one number, but not every way of asking for it works. `watch.py` asks the same questions three times:

```text
$ python3 watch.py
nothing to do, just after a commit
  on L, bytes : F1 {'not_sent': '0 MB', 'not_safe': '0 MB', 'not_replayed': '0 MB'}
  on L, slot  : f1 active reserved
  on F1, clock: 0 s since the last commit that was replayed
nothing to do, and nobody has written for 3 seconds
  on L, bytes : F1 {'not_sent': '0 MB', 'not_safe': '0 MB', 'not_replayed': '0 MB'}
  on L, slot  : f1 active reserved
  on F1, clock: 3 s since the last commit that was replayed
replay is paused, and L writes 20 MB
  on L, bytes : F1 {'not_sent': '0 MB', 'not_safe': '0 MB', 'not_replayed': '20 MB'}
  on L, slot  : f1 active reserved
  on F1, clock: 3 s since the last commit that was replayed
```

These are the statements:

```sql
-- on L: how many bytes haven't been sent, aren't safe, aren't visible
SELECT application_name, pg_current_wal_lsn() - sent_lsn AS not_sent,
       pg_current_wal_lsn() - flush_lsn AS not_safe, flush_lsn - replay_lsn AS not_replayed
FROM pg_stat_replication;

-- on L: what do slots hold back
SELECT slot_name, active, wal_status, pg_current_wal_lsn() - restart_lsn AS kept
FROM pg_replication_slots;

-- on F1: how old is the last commit that was replayed
SELECT now() - pg_last_xact_replay_timestamp();
```

**The clock on F1 can't tell idle from behind.** It's only an upper limit, provided that the clocks of both servers agree. In the second block it says 3 seconds although F1 has everything: nobody wrote, so there was no newer commit. Many dashboards show this as lag every night. In the third block it says the same 3 seconds, and now 20 MB really are missing. Ask in bytes first, and use the clock only if `not_replayed` isn't zero. Many teams let a small job write a line every second, then the clock is right to within a second.

| Alarm | Why this value |
|---|---|
| a follower is missing from `pg_stat_replication` | it isn't slow, it's gone, and no lag is shown for it at all |
| `not_safe` above 2 MB for a minute | more than 1,000 changes would be lost now. It includes what L hasn't sent yet |
| `not_replayed` above 500 MB | answers are about 50 seconds old (500 MB / 10 MB/s), and catching up takes 12.5 more (500 / 40) |
| `kept` above 100 GB, or `active` is false for an hour | half of the limit of 200 GB is used, 2.8 hours are left |
| disk of L above 75 % | 1 TB is left, 28 hours at 36 GB an hour |

(**calc** from the reference table. Set your own from your own rates.)

Sources: [[18]](#r18)[[31]](#r31)

<a id="rc-33"></a>
## `RC-33` Uber, 2016
<!-- Real Cases | What really happened | A mistake in replay that no checksum of the log could find -->
In July 2016 an engineer of Uber described why the company had moved from PostgreSQL to MySQL. One part is about a bug in PostgreSQL 9.2.

**What people saw.** A query for one user returned two rows: the old version and the new one. It happened after a routine promotion, in which a follower was made the leader to get more capacity. A few rows per database were wrong, "from what we could tell", and not the same ones on each follower. Parts of the application failed on the double results.

**What happened inside.** When a new leader takes over, the followers have to change to its timeline. Because of the bug they followed this switch incorrectly, and some applied log records wrongly. PostgreSQL changes a row by writing a new version and marking the old one as ended. On the followers, some of these marks were missing.

![Two servers side by side. On the leader, the old version of user 4 is marked as ended, and a query returns one row. On a follower the mark is missing, and the same query returns two rows](./figures/uber.svg)
*Figure 20: One mark is missing on the follower, and one user becomes two. Drawn after the example in Uber's report, with its user 4.*

**What they did.** They found the bug, and used it to show that the new leader had no wrong rows. Then they copied **all** followers again from it, a few at a time, because the others had to carry the load. The bug itself had long been fixed when the text appeared.

**The conclusion, and the answer.** Uber's worry was the class of mistake: a physical copy carries on whatever a bug does to pages, into every copy. In MySQL the followers compute their pages themselves from rows. Robert Haas, one of PostgreSQL's main developers, answered that what Uber really wanted was logical instead of physical replication, which wasn't in PostgreSQL's core at that time. He believed that it would address the spreading of physical damage, among other points. For another complaint, canceled queries on followers, he named `hot_standby_feedback`, and couldn't tell from the text whether Uber's engineers knew it. Christophe Pettus, in a talk in 2017, noted that the bugs had been fixed very promptly, and that MySQL isn't free of bugs either.

Both are right about something. Rows keep a damaged page on one server. But with rows, a bug in the replay can still produce wrong data, and then [Replica Drift](#fa-28) is your case. The lesson that holds for both: **after a change of leaders, compare the copies**, and keep enough machines that you can renew them one by one.

*In the hall: when the game moved to another table, some boards misunderstood which moves still counted. Everybody looked at a full board, and two of the pieces were the same rook.*

Sources: [[22]](#r22)[[23]](#r23)[[24]](#r24)

<a id="rc-34"></a>
## `RC-34` GitLab, January 31, 2017
<!-- Real Cases |  | A follower that fell too far behind, and the repair that hit the leader -->
GitLab.com ran on one leader, `db1`, and one follower, `db2`. On that evening it lost both. The whole story, with the five backups that didn't work, is a [page of its own](../../../reliability-performance/outage-case-studies/gitlab-data-loss/README.md). This is the part about replication.

| Time (UTC) | What happened |
|---|---|
| about 19:00 | the load on the database rises. Suspected cause at the time: spam. Later it turned out that a background job which removed an employee's account was a part of it |
| about 23:00 | `db2` falls behind, and then its replication fails: `db1` has already removed log files that `db2` still needs. There's no archive, so `db2` has to be copied again |
| then | an engineer empties the data folder of `db2` and starts `pg_basebackup`. It says nothing and seems to hang. First there are too few connections for senders (`max_wal_senders` was 3), then `db1` refuses to restart because `max_connections` is 8,000. After both are repaired, it still waits silently |
| about 23:30 | an engineer thinks that leftover files in the folder of `db2` are the reason, and deletes the folder again. The command runs on **`db1`**. The engineer notices and stops it a second or two later, and about 300 GB are gone |

**What was the cause?** For the copy: nothing had promised to keep the log. For the silence: `pg_basebackup` waits until the leader starts sending, and that was normal. GitLab writes that this wasn't clearly documented, neither in its own runbooks nor in the manual. For the deletion: a command on the wrong one of two machines. The report doesn't say how the mix-up happened.

**What was lost.** GitLab.com came back with a snapshot that an engineer had taken about six hours before, to fill the staging environment with fresh data for a load test. The changes between 17:20 and midnight were gone. By its own estimate that affected roughly 5,000 projects, 5,000 comments and 700 new accounts.

**What would have helped?** This is our reading, with this page's topics:

- A **slot** would have kept the log, and `db2` would have caught up. The price is disk space on `db1`, during hours in which it was under load already.
- An **archive** of the log would have helped `db2` just as well. And together with an older copy of the data, it could have brought back the hours that were lost.
- **`-c fast`** starts a copy at once. Without it, `pg_basebackup` waits for the next regular checkpoint, by default for minutes and without a word. The report doesn't say whether this was the reason here.

GitLab listed as its measures, among others, a prompt that shows more clearly on which machine one is, and an investigation of an archive with recovery to a moment.

*In the hall: Arvid's board had to be set up again, and in the dark somebody swept the pieces off the table instead of the board.*

Sources: [[21]](#r21)

<a id="rc-35"></a>
## `RC-35` matrix.org, September 2, 2025
<!-- Real Cases |  | The same mistake eight years later, with a different end -->
matrix.org is a public server of the Matrix chat network. Its database had 51 TB, on one leader and one follower. Before the change below, `db-02` was the leader and `db-01` the follower, so the names said the opposite of the truth.

```mermaid
sequenceDiagram
    participant D2 as db-02
    participant D1 as db-01
    participant S as Archive (S3)
    Note over D2: 11:17 a drive drops out
    D2->>D1: 13:27 db-01 is the leader now
    Note over D1,S: its log isn't archived:<br/>the script has an error
    Note over D2: 14:01 a second drive is missing,<br/>15:44 can't be recovered
    D1->>S: 16:50 archiving works again
    Note over D1: after 17:25 its folder is<br/>deleted by mistake
    S->>D2: 17:30 restore of 51 TB begins
    Note over D1: 17:45 the service is offline
    D1->>D2: log files that aren't in S3
    Note over D2: next day 07:21<br/>full backup is there,<br/>10:03 increments too
    Note over D2: next day 16:27<br/>all log is replayed,<br/>18:00 back in service
```
*Figure 21: The leader moved to db-01, and the archive missed a part of the log. That part still lay on db-01. Times in UTC, from the report.*

**What people saw.** The server was away from 17:45 UTC to 18:00 UTC on the next day, 24 hours and 15 minutes. No data was lost.

**What happened inside.** After the drives failed, `db-02` had to be filled again. A first attempt at restoring it from the backup broke off and left a few folders behind. The restore refuses a folder that isn't empty. So somebody deleted the leftovers, and did it on `db-01`, the leader. Three people were watching together.

**Why nothing was lost.** They had weekly full backups, daily increments, and every piece of the log in an archive. Some log files weren't there yet, because the script had failed after the change of leaders. Those were still on `db-01`, and could be copied, because not everything had been deleted.

**Why it took so long.** Copying back 51 TB took until 07:21 the next morning. Then the tool failed on the increments, because of a bug whose fix was installed on their test server and not on the real ones. And then the replay: about 18 hours of log took **5.5 hours**. They had hoped for ten minutes per hour of log, which would have been 3 hours. In the words of [Replay with One Process](#re-20): their replay was 18 / 5.5 = 3.3 times as fast as the writing, not 6 times.

**What they changed and what they considered.** More frequent increments, because these come back faster than the log can be replayed. A new version of the tool on all servers, with another test of the restore. Under discussion were a background color of the terminal that shows the role, and scripts instead of commands typed by hand.

The accident is GitLab's, the end isn't. **The followers made no difference in either case. The archive did.**

*In the hall: again the wrong board was swept clean. But this time there was a photograph in the drawer, and nearly all sheets since then.*

Sources: [[25]](#r25)

<a id="rc-36"></a>
## `RC-36` Chatwoot, February 4, 2026
<!-- Real Cases |  | A forgotten slot and a terabyte of log -->
Chatwoot sells software for customer support. On that day nobody could reach its cloud service for 12 minutes, from 12:48 to 13:00 UTC.

**What happened inside.** The team was preparing a new version of PostgreSQL with a [blue-green deployment](../../../devops-platform/release-strategies/blue-green-deployments/README.md) of Amazon RDS: a second database is built next to the first, follows it by logical replication, and takes over later. The preparation failed, stayed in a pending state, and nobody cleaned it up. Its **slot** stayed on the leader. For three days the leader kept all its log for a follower that didn't exist. About 1 TB of log came on top of 1 TB of data, and at 2 TB the automatic growth of the disk had reached its limit. The database stopped accepting connections.

| Time (UTC) | What happened |
|---|---|
| three days before | the deployment fails and is left behind, with its slot |
| February 4, 12:43 | the first connections fail |
| 12:48 | nobody can reach the service |
| 12:58 | the full disk is recognized, more space is ordered |
| 13:00 | the service is back |

**In numbers.** 1 TB in 3 days is 1,000,000 MB / 259,200 s = 3.9 MB/s (**calc**). That's a quiet database, with 40 % of the log of our reference. It doesn't take much.

**What they did.** They found the cause at 12:58, and more disk space brought the service back two minutes later. They announced alarms for the disk at 60, 75 and 90 %, a watch on the slots, and written steps for upgrades that include the cleaning up.

**The rule** is in [Replication Slots](#co-24). A limit for slots would have ended this one instead of the service. An alarm on `active = false` would have found it on the first day.

*At the table: Paulina kept every sheet for a board that had never been set up, until there was no room left to write.*

Sources: [[26]](#r26)

# Build your own
Four steps from a list with numbers to a leader that dies, and a fifth that breaks the idea. You need Python 3.9 or later, nothing else. Make a folder, and save each program there under the name that stands in the command below it: the first one as `step1.py`. Each step uses the ones before. Then open a terminal in this folder and type the line behind the `$`.

<a id="by-37"></a>
## `BY-37` Numbers, a Break & a Picture
<!-- Build Your Own | Chess evening in Python | A follower that asks "from N on", comes back after a crash, and starts from a snapshot -->
**Step 1** is the whole idea: a file with numbered lines, and a server that applies them in order.

```python
# Step 1: a log with numbers. A copy is what you get by applying every line, in order.
import os, tempfile

class Server:
    def __init__(self, folder, name):
        self.name, self.path = name, os.path.join(folder, name + ".log")
        self.accounts, self.last = {}, 0                    # the data, and the number of the last line in it
        open(self.path, "a").close()

    def lines(self, start):                                 # every line of the log file from this number on
        with open(self.path) as f:
            return [l for l in f if int(l.split()[0]) >= start]

    def add(self, line):                                    # first the log, then the data
        with open(self.path, "a") as f:
            f.write(line); f.flush(); os.fsync(f.fileno())
        self.apply(line)

    def apply(self, line):
        number, account, balance = line.split()
        assert int(number) == self.last + 1, f"{self.name} is at {self.last} and can't apply line {number}"
        self.accounts[account], self.last = balance, int(number)

    def write(self, account, balance):                      # only the leader is asked to do this
        self.add(f"{self.last + 1} {account} {balance}\n")

    def copy_from(self, other):                             # "I'm at 38, give me everything from 39 on"
        for line in other.lines(self.last + 1): self.add(line)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F1 = Server(folder, "L"), Server(folder, "F1")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        F1.copy_from(L)
        L.write("ana", "400.00")
        print("L  is at", L.last, L.accounts)
        print("F1 is at", F1.last, F1.accounts)
        F1.copy_from(L)
        print("F1 is at", F1.last, F1.accounts)
```

```text
$ python3 step1.py
L  is at 3 {'ana': '400.00', 'bruno': '200.00'}
F1 is at 2 {'ana': '500.00', 'bruno': '200.00'}
F1 is at 3 {'ana': '400.00', 'bruno': '200.00'}
```

F1 was at 2 and saw Ana's old balance. It asked for everything from 3 on, and nothing else was needed. The `assert` in `apply` is the heart of it: a line that isn't the next one is refused.

**Step 2**: the power fails on F1 while it writes a line. New is only what happens at the start.

```python
# Step 2: F1 loses its power in the middle of a line, and goes on where it stopped.
import os, tempfile
from step1 import Server as Before

class Server(Before):
    def __init__(self, folder, name):
        super().__init__(folder, name)
        with open(self.path, "rb+") as f:                   # a line without its end was never finished: cut it off
            whole = f.read().rfind(b"\n") + 1
            self.cut = f.seek(0, 2) - whole
            f.truncate(whole)
        for line in super().lines(1): self.apply(line)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F1 = Server(folder, "L"), Server(folder, "F1")
        for n in range(1, 39): L.write("ana", f"{n}.00")
        F1.copy_from(L)
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        with open(F1.path, "a") as f: f.write("39 ana 50")  # the power fails here
        F1 = Server(folder, "F1")                           # switched on again: it only has its file
        print("F1 cuts off", F1.cut, "bytes, is at", F1.last, "and asks from", F1.last + 1)
        F1.copy_from(L)
        print("F1 is at", F1.last, F1.accounts, "| same as L:", F1.accounts == L.accounts)
```

```text
$ python3 step2.py
F1 cuts off 9 bytes, is at 38 and asks from 39
F1 is at 40 {'ana': '500.00', 'bruno': '200.00'} | same as L: True
```

Half a line is worse than none, because `39 ana 50` looks like a balance of 50. A line without its end was never confirmed to anybody, so F1 cuts it off and asks for it again. PostgreSQL notices it by a checksum, a short number that is computed from the bytes of a record and stored with it.

**Step 3**: L throws old lines away. Now a newcomer needs the photograph, and somebody who was away needs a slot.

```python
# Step 3: L throws old lines away. A newcomer needs a picture with a number, and L keeps what is still needed.
import json, os, sys, tempfile
from step2 import Server as Before

class Server(Before):
    def __init__(self, folder, name):
        self.folder, self.kept = folder, {}                 # who still needs lines: name -> last line it has
        self.picture = os.path.join(folder, name + ".json")
        self.start = {"after": 0, "accounts": {}}
        if os.path.exists(self.picture):
            with open(self.picture) as f: self.start = json.load(f)
        super().__init__(folder, name)
        self.look_at_picture()

    def look_at_picture(self):                              # begin with the picture, not with line 1
        if self.last < self.start["after"]:
            self.accounts, self.last = dict(self.start["accounts"]), self.start["after"]

    def apply(self, line):
        self.look_at_picture()
        if int(line.split()[0]) > self.last: super().apply(line)

    def lines(self, start):
        found = super().lines(start)
        first = int(found[0].split()[0]) if found else self.last + 1
        if first > start: raise LookupError(f"line {start} is gone, {self.name} begins at {first}")
        return found

    def copy_from(self, other):
        super().copy_from(other)
        if self.name in other.kept: other.kept[self.name] = self.last

    def snapshot(self): return {"after": self.last, "accounts": dict(self.accounts)}

    def clean_up(self, keep=2):                             # keep the last two lines, and all that somebody still needs
        first = min([self.last - keep + 1, *(n + 1 for n in self.kept.values())])
        left = [l for l in Before.lines(self, 1) if int(l.split()[0]) >= first]
        for path, content in ((self.picture, json.dumps(self.snapshot())), (self.path, "".join(left))):
            with open(path + ".new", "w") as f: f.write(content); f.flush(); os.fsync(f.fileno())
            os.replace(path + ".new", path)                 # first the picture is safe, then the lines go
        return len(left)

def newcomer(folder, name, picture):                        # a new server that has nothing but a picture
    with open(os.path.join(folder, name + ".json"), "w") as f: json.dump(picture, f)
    return Server(folder, name)

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        L, F2 = Server(folder, "L"), Server(folder, "F2")
        for n in range(1, 31): L.write("ana", f"{n}.00")
        F2.copy_from(L)
        if "slot" in sys.argv: L.kept["F2"] = F2.last       # F2 is away from line 31 on, and L remembers that
        for n in range(31, 39): L.write("ana", f"{n}.00")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        print("L is at", L.last, "and keeps", L.clean_up(), "lines")
        picture = L.snapshot()                              # the photograph, after line 40
        L.write("ana", "400.00")
        try: Server(folder, "F4").copy_from(L)
        except LookupError as e: print("a newcomer without a picture:", e)
        F3 = newcomer(folder, "F3", picture); F3.copy_from(L)
        print("F3 with the picture:", F3.last, F3.accounts)
        try: F2.copy_from(L); print("F2 comes back:", F2.last, F2.accounts, "| L still keeps F2 lines after", L.kept.get("F2"))
        except LookupError as e: print("F2 comes back:", e)
        for old in (L, F3):                                 # everybody survives being switched off and on
            new = Server(folder, old.name); assert (new.last, new.accounts) == (old.last, old.accounts)
```

```text
$ python3 step3.py
L is at 40 and keeps 2 lines
a newcomer without a picture: line 1 is gone, L begins at 39
F3 with the picture: 41 {'ana': '400.00', 'bruno': '200.00'}
F2 comes back: line 31 is gone, L begins at 39
```

And with a slot for F2:

```text
$ python3 step3.py slot
L is at 40 and keeps 10 lines
a newcomer without a picture: line 1 is gone, L begins at 31
F3 with the picture: 41 {'ana': '400.00', 'bruno': '200.00'}
F2 comes back: 41 {'ana': '400.00', 'bruno': '200.00'} | L still keeps F2 lines after 41
```

Without the slot, L kept two lines, and F2 is in the position of GitLab's `db2`. With it, L kept ten lines for F2, and F2 came back by itself. Look at the order in `clean_up`: first the new picture is safe on the disk, then the lines go. The other way round, a power failure in between would lose the data.

<a id="by-38"></a>
## `BY-38` A Leader That Dies
<!-- Build Your Own |  | Two processes, a real connection, and a line that nobody else has -->
**Step 4**: L becomes a process of its own that answers on a network port. F1 asks `FROM 41 PERIOD 1` and gets lines as they're written. L is built to die at the worst moment: line 42 is on its disk, the customer has heard "yes", and it hasn't been sent.

```python
# Step 4: L is a process of its own, and F1 reads its log over the network. Then L dies with a line that nobody has.
import atexit, json, os, re, socket, subprocess, sys, tempfile, threading
from step3 import Server as Before, newcomer

class Server(Before):
    def __init__(self, folder, name):
        super().__init__(folder, name)
        self.periods = os.path.join(folder, name + ".periods")
        self.ended, self.period = {}, 1                     # after which line each earlier period ended
        if os.path.exists(self.periods):
            with open(self.periods) as f: self.adopt(f.read())

    def adopt(self, text):
        self.ended, self.period = json.loads(text)
        with open(self.periods, "w") as f: f.write(text)

    def promote(self): self.adopt(json.dumps([{**self.ended, str(self.period): self.last}, self.period + 1]))

    def refuses(self, start, period):                       # may this follower go on from here?
        end = self.last if period == self.period else self.ended.get(str(period), -1)
        if start - 1 > end: return f"line {start - 1} of period {period} isn't in my history, which left that period after line {end}"

def serve(server, dies_at=0, trusting=False):
    changed = threading.Condition()
    def talk(conn):
        with conn, conn.makefile("rw", newline="\n") as f:
            try: text = f.readline(100)
            except (UnicodeDecodeError, OSError): return
            new = re.fullmatch(r"SET ([a-z]{1,20}) ([0-9]{1,9}\.[0-9]{2})\n", text)
            old = re.fullmatch(r"FROM ([1-9][0-9]{0,8}) PERIOD ([1-9][0-9]{0,8})\n", text)
            if new:
                with changed:
                    server.write(*new.groups())
                    f.write(f"yes, line {server.last}\n"); f.flush()
                    if server.last == dies_at: os._exit(1)  # on L's disk, confirmed, and not sent to anybody
                    changed.notify_all()
            elif old:
                sent = int(old[1]) - 1
                try:
                    why = None if trusting else server.refuses(sent + 1, int(old[2]))
                    if why: raise LookupError(why)
                    f.write(json.dumps([server.ended, server.period]) + "\n")
                    while True:
                        with changed:
                            lines = server.lines(sent + 1) if server.last > sent else []
                            sent = max(sent, server.last)
                            if not lines: changed.wait(0.2)
                        f.write("".join(lines)); f.flush()
                except LookupError as e: f.write(f"no: {e}\n")
                except OSError: pass
            else: f.write("no: SET name amount, or FROM line PERIOD number\n")
    door = socket.create_server(("127.0.0.1", 0))
    def accept():
        while True: threading.Thread(target=talk, args=(door.accept()[0],), daemon=True).start()
    threading.Thread(target=accept, daemon=True).start()
    return door.getsockname()[1]

def ask(port, text):                                        # one request, one line as the answer
    with socket.create_connection(("127.0.0.1", port), 5) as s:
        s.sendall(text.encode() + b"\n")
        return s.makefile().readline().strip()

def follow(server, port, until):                            # ask from N+1 on, and apply until line `until` is there
    with socket.create_connection(("127.0.0.1", port), 5) as s, s.makefile("rw", newline="\n") as f:
        f.write(f"FROM {server.last + 1} PERIOD {server.period}\n"); f.flush()
        first = f.readline()
        if first.startswith("no"): return first.strip()
        server.adopt(first.strip())
        while server.last < until: server.add(f.readline())
        return f"{server.name} is at {server.last}, period {server.period}"

def play(folder, trusting):
    L = subprocess.Popen([sys.executable, os.path.abspath(__file__), "leader", folder], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    atexit.register(L.kill)
    port = int(L.stdout.readline())
    F1 = Server(folder, "F1")
    print(follow(F1, port, 40))
    print("Ana pays 100.00:   L says", ask(port, "SET ana 400.00")); print(follow(F1, port, 41))
    print("Bruno pays 50.00:  L says", ask(port, "SET bruno 150.00")); L.wait(); L.stdin.close(); L.stdout.close()
    print("L is dead. F1 has", F1.last, "lines and becomes the leader:", F1.accounts)
    F1.promote(); F1.write("carl", "75.00")
    L = Server(folder, "L")
    print("L comes back with line", L.lines(42)[0].strip(), "| F1 has line", F1.lines(42)[0].strip())
    port = serve(F1, trusting=trusting)
    ask(port, "SET ana 390.00")
    answer = follow(L, port, 43); print("L asks for more:", answer)
    if answer.startswith("no"):
        os.remove(L.path)
        L = newcomer(folder, "L", F1.snapshot()); print("L is copied anew and has", L.last, "lines")
    print("L ", L.accounts); print("F1", F1.accounts); print("the same:", L.accounts == F1.accounts)

if __name__ == "__main__":
    if sys.argv[1:2] == ["leader"]:
        L = Server(sys.argv[2], "L")
        for n in range(1, 39): L.write("ana", f"{n}.00")
        L.write("ana", "500.00"); L.write("bruno", "200.00")
        print(serve(L, dies_at=42), flush=True); sys.stdin.read()   # ends when its parent is gone
    else:
        with tempfile.TemporaryDirectory() as folder: play(folder, "trusting" in sys.argv)
```

```text
$ python3 step4.py
F1 is at 40, period 1
Ana pays 100.00:   L says yes, line 41
F1 is at 41, period 1
Bruno pays 50.00:  L says yes, line 42
L is dead. F1 has 41 lines and becomes the leader: {'ana': '400.00', 'bruno': '200.00'}
L comes back with line 42 bruno 150.00 | F1 has line 42 carl 75.00
L asks for more: no: line 42 of period 1 isn't in my history, which left that period after line 41
L is copied anew and has 43 lines
L  {'ana': '390.00', 'bruno': '200.00', 'carl': '75.00'}
F1 {'ana': '390.00', 'bruno': '200.00', 'carl': '75.00'}
the same: True
```

Line by line, that's the evening on which the lights went out. Bruno heard "yes", and his 50.00 are gone: F1 gave the number 42 to Carl. When L comes back, F1 looks at the **period**. That's a number which goes up by one with every new leader, like "the game as it went on in the hall", and PostgreSQL calls it the timeline. F1 knows that period 1 ended after line 41, and L claims to have a line 42 of it. So L has to give up its copy and gets a new one.

The server listens on `127.0.0.1` only, so nobody outside your computer can reach it. It accepts two forms of a line, and answers `no` to everything else.

<a id="by-39"></a>
## `BY-39` Break It
<!-- Build Your Own |  | Two servers with the same position and different balances -->
**First: leave out the check.** The word `trusting` switches it off:

```text
$ python3 step4.py trusting
F1 is at 40, period 1
Ana pays 100.00:   L says yes, line 41
F1 is at 41, period 1
Bruno pays 50.00:  L says yes, line 42
L is dead. F1 has 41 lines and becomes the leader: {'ana': '400.00', 'bruno': '200.00'}
L comes back with line 42 bruno 150.00 | F1 has line 42 carl 75.00
L asks for more: L is at 43, period 2
L  {'ana': '390.00', 'bruno': '150.00'}
F1 {'ana': '390.00', 'bruno': '200.00', 'carl': '75.00'}
the same: False
```

Nobody complains. Both are at line 43, both in period 2, and Bruno has 150.00 on one and 200.00 on the other. Carl exists only on F1. Every later line fits on both. A look at positions, as in [What to Watch](#op-32), shows zero lag.

**Second: send commands instead of results.** Two servers run the same three lines. In between, F1 dies after it has done line 2 and before it has noted that, so it does line 2 again:

```python
# Step 5: break it. What if the log says what to do, and not what came out?
import random, sys

class Server:
    def __init__(self, name): self.dice, self.ana, self.last = random.Random(name), 500, 0
    def run(self, line):
        number, what, value = line.split()
        if what == "bonus": self.ana += self.dice.randint(1, 6)     # each server throws its own dice
        if what == "pays": self.ana -= int(value)
        if what == "has": self.ana = int(value)                     # the result, as the leader computed it
        self.last = int(number)

def compare(title, log):
    L, F1 = Server("L"), Server("F1")
    for line in log: L.run(line)
    for line in log[:2]: F1.run(line)
    F1.run(log[1])                                          # F1 died before it noted "line 2 is done", so it does it again
    for line in log[2:]: F1.run(line)
    print(f"{title:<12} L: line {L.last}, Ana has {L.ana}   F1: line {F1.last}, Ana has {F1.ana}")
    return L.ana == F1.ana

L, rows = Server("L"), []
statements = ["1 bonus dice", "2 pays 100", "3 bonus dice"]
for line in statements: L.run(line); rows.append(f"{line.split()[0]} has {L.ana}")
print("statements:", statements); print("rows:      ", rows)
assert not compare("statements", statements)
assert compare("rows", rows)
```

```text
$ python3 step5.py
statements: ['1 bonus dice', '2 pays 100', '3 bonus dice']
rows:       ['1 has 501', '2 has 401', '3 has 402']
statements   L: line 3, Ana has 402   F1: line 3, Ana has 305
rows         L: line 3, Ana has 402   F1: line 3, Ana has 402
```

With commands, F1 took 100 from Ana twice, and threw other dice. With rows, the second time changes nothing, because "Ana has 401" is true however often one writes it down.

<a id="by-40"></a>
## `BY-40` Exercises
<!-- Build Your Own |  | Four questions with programs as answers -->
Save the answers as `ex1.py` to `ex4.py` in the same folder, because they use `step3.py`.

**1. Catch up or copy again?** F1 of the reference database was away for 1, 6, 13, 14 and 24 hours, and L has kept the log. Which way is faster, and where's the border?

<details><summary>Answer</summary>

```python
# Exercise 1: F1 was away. Is it faster to catch up, or to copy everything again?
write, replay, copy, data = 10, 50, 200, 2_000_000           # MB/s, MB/s, MB/s, MB
def catch_up(backlog): return backlog / (replay - write)    # while F1 replays, L goes on writing
anew = data / copy + catch_up(data / copy * write)
print(f"copy again: {anew / 3600:.1f} h")
for hours in (1, 6, 13, 14, 24):
    t = catch_up(hours * 3600 * write)
    print(f"away for {hours:>2} h: {hours * 36:>4} GB of log, caught up after {t / 3600:.1f} h", "-> catch up" if t < anew else "-> copy again")
print(f"the border: {anew * (replay - write) / write / 3600:.1f} h")
```

```text
$ python3 ex1.py
copy again: 3.5 h
away for  1 h:   36 GB of log, caught up after 0.2 h -> catch up
away for  6 h:  216 GB of log, caught up after 1.5 h -> catch up
away for 13 h:  468 GB of log, caught up after 3.2 h -> catch up
away for 14 h:  504 GB of log, caught up after 3.5 h -> copy again
away for 24 h:  864 GB of log, caught up after 6.0 h -> copy again
the border: 13.9 h
```

The border lies at 13.9 hours. With a slot limit of 200 GB the question doesn't even come up: after 5.6 hours the log is gone.
</details>

**2. Is F1 really the same?** Write a checksum over all balances. Show that it raises a false alarm if you compare at the wrong moment, and that it finds a balance that somebody changed on F1 by hand.

<details><summary>Answer</summary>

```python
# Exercise 2: does F1 have the same data as L? Compare checksums, but at the same line.
import hashlib, tempfile
from step3 import Server
def checksum(s): return s.last, hashlib.sha256(repr(sorted(s.accounts.items())).encode()).hexdigest()[:8]
with tempfile.TemporaryDirectory() as folder:
    L, F1 = Server(folder, "L"), Server(folder, "F1")
    L.write("ana", "500.00"); L.write("bruno", "200.00"); F1.copy_from(L)
    L.write("ana", "400.00")
    print("now:              L", checksum(L), " F1", checksum(F1), " says nothing, F1 is only late")
    at = checksum(L); F1.copy_from(L)
    print("both at line 3:   L", at, " F1", checksum(F1), " same:", at == checksum(F1))
    F1.accounts["bruno"] = "210.00"                         # somebody wrote on the copy by hand
    L.write("ana", "390.00"); at = checksum(L); F1.copy_from(L)
    print("both at line 4:   L", at, " F1", checksum(F1), " same:", at == checksum(F1))
```

```text
$ python3 ex2.py
now:              L (3, 'eeb36b63')  F1 (2, 'e2141864')  says nothing, F1 is only late
both at line 3:   L (3, 'eeb36b63')  F1 (3, 'eeb36b63')  same: True
both at line 4:   L (4, '989f7014')  F1 (4, '1183de30')  same: False
```

A checksum without a position says nothing. With the same position, a difference is always drift and never lag.
</details>

**3. A chain.** Let F2 copy from F1 and not from L. What does it cost, and what happens when F1 dies?

<details><summary>Answer</summary>

```python
# Exercise 3: F2 copies from F1 and not from L. What does L save, and what does F2 lose?
import tempfile
from step3 import Server
with tempfile.TemporaryDirectory() as folder:
    L, F1, F2 = (Server(folder, n) for n in ("L", "F1", "F2"))
    for n in range(1, 41): L.write("ana", f"{n}.00")
    F1.copy_from(L); F2.copy_from(F1); print("chain:", L.last, F1.last, F2.last)
    L.write("ana", "400.00"); F2.copy_from(F1); F1.copy_from(L)
    print("F2 asked before F1 had line 41:", L.last, F1.last, F2.last)
    F1 = None                                               # F1 dies. F2 asks L instead, with the same number
    F2.copy_from(L); print("F2 goes on at L:", L.last, "-", F2.last); assert F2.accounts == L.accounts
```

```text
$ python3 ex3.py
chain: 40 40 40
F2 asked before F1 had line 41: 41 41 40
F2 goes on at L: 41 - 41
```

F2 can be a step later than F1. After F1's death it goes on at L with the same number, because the lines are the same everywhere. That's only true as long as F1 never became a leader.
</details>

**4. Save the data from the cat.** Build a follower that stays three lines behind. Line 42 sets Ana's balance to 0.00 by mistake. Get the state before it.

<details><summary>Answer</summary>

```python
# Exercise 4: a follower that waits on purpose saves the data from the cat.
import tempfile
from step3 import Server
with tempfile.TemporaryDirectory() as folder:
    L, F1, late = (Server(folder, n) for n in ("L", "F1", "late"))
    def step(account, balance):
        L.write(account, balance); F1.copy_from(L)          # F1 follows at once
        for line in L.lines(late.last + 1):                 # the late one stays 3 lines behind
            if int(line.split()[0]) <= L.last - 3: late.add(line)
    for n in range(1, 40): step("ana", f"{n}.00")
    step("ana", "500.00"); step("ana", "400.00"); step("ana", "0.00")   # line 42 was a mistake
    print("L ", L.last, L.accounts); print("F1", F1.last, F1.accounts); print("late", late.last, late.accounts)
    for line in L.lines(late.last + 1):                     # replay up to the line before the mistake, and stop
        if int(line.split()[0]) < 42: late.add(line)
    print("late, replayed to 41:", late.last, late.accounts)
```

```text
$ python3 ex4.py
L  42 {'ana': '0.00'}
F1 42 {'ana': '0.00'}
late 39 {'ana': '39.00'}
late, replayed to 41: 41 {'ana': '400.00'}
```

F1 copied the mistake at once. The late one still had line 42 before it, and could stop at 41. Three more lines after the mistake, and the late one has it too.
</details>

The other programs of this page are next to it. `decode.py` explains the recorded bytes and needs nothing. `capture.py`, `trouble.py`, `watch.py` and `positions.py` start two PostgreSQL servers of their own in a temporary folder (with `pair.py`), and need the programs of PostgreSQL 17.

# Reference
For looking up: mistakes, formulas, words and sources.

<a id="rf-41"></a>
## `RF-41` What People Get Wrong
<!-- Reference |  | Eleven sentences that sound right -->
| People say | What's true |
|---|---|
| "We have a replica, so we have a backup" | it repeats every mistake within milliseconds ([Replication Isn't a Backup](#fa-29)) |
| "A follower takes load off the leader" | only reads that you really send there. The followers' senders are new work for the leader |
| "More followers make writes faster" | each one does all writes again ([Read Capacity & Write Ceiling](#us-11)) |
| "Lag is what we'd lose" | loss is what isn't **flushed** on a follower, old answers are what isn't **replayed** ([Unsent Tail & Timelines](#fa-27)) |
| "The lag graph shows 0, so replication works" | a follower that isn't connected has no row at all |
| "The lag graph shows 3 hours, so F1 is behind" | or nobody has written for 3 hours ([What to Watch](#op-32)) |
| "A slot makes replication safe" | it moves the risk from the follower to the leader's disk ([Replication Slots](#co-24)) |
| "The network is the bottleneck" | 10 MB/s are 80 Mbit/s. Far more often it's the replay, or a report that stops it |
| "Same position, same data" | only if both have the same history, and nobody wrote on the follower |
| "The old leader can join in again after a restart" | not if it has a tail that nobody else has |
| "The base backup is the state at its start" | it's a state only after the log up to its **end** has been replayed |

<a id="rf-42"></a>
## `RF-42` Formulas & Constants
<!-- Reference |  | The sums of this page in one place -->
| Quantity | Formula | Here |
|---|---|---|
| Log per hour | changes/s x log per change x 3,600 | 5,000 x 2 KB x 3,600 = 36 GB |
| Usual lag at rest | way + usual flush + replay | 0.3 + 0.9 + 0.2 = 1.4 ms |
| Changes lost with L | (way + average flush on the follower) x changes/s | (0.3 + 1.7) ms x 5,000 = 10 |
| Time to copy | data / copy rate | 2 TB / 200 MB/s = 2.8 h |
| Time to catch up | backlog / (replay − write) | 100 GB / 40 MB/s = 42 min |
| Until L's disk is full | free space / log rate | 2 TB / 36 GB/h = 55.6 h |
| Limit for slots | longest absence x log rate | 5.6 h x 36 GB/h = 200 GB |
| Reads of a group | R x (1 − w<sub>L</sub>) + n x R x (1 − w<sub>F</sub>) | 12,000 + 2 x 17,000 = 46,000/s |
| Write ceiling | changes/s / share of L they take | 5,000 / 0.4 = 12,500/s |

R is what one server reads if it does nothing else, w the share of a server that the changes take, n the number of followers.

<a id="rf-43"></a>
## `RF-43` Glossary
<!-- Reference |  | Terms with their image from the chess evening -->
| Term | Means | Image |
|---|---|---|
| Leader, primary, source | accepts all changes | the table |
| Follower, replica, standby | repeats them | a board |
| Log, WAL, binary log, oplog | ordered list of all changes | the sheet |
| LSN, position | byte number in the log | number of the line |
| Sender, receiver | the two ends of the connection | Paulina's and Arvid's telephone |
| Relay log | the follower's own copy of the log | Arvid's pad |
| Replay, apply | carrying out the log | moving the big piece |
| Lag | distance to the leader, in bytes or time | "the hall is at 40" |
| Base backup, snapshot | all data, with a position | photograph "after move 40" |
| Slot | the leader keeps the log for one follower | "Selin is at 30" |
| Archive | the log files, stored elsewhere | old sheets in a drawer |
| Timeline, period, epoch | the number of a history after a change of leaders | "game continued in the hall" |
| Unsent tail | confirmed on L, nowhere else | move 42 |
| Drift | same position, other data | a rook on the wrong square |
| Checkpoint | the moment from which a restart begins | a drawing of the position between two lines |

<a id="rf-44"></a>
## `RF-44` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17.10, `walsender.c`: `XLogSendPhysical`, `MAX_SEND_SIZE` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/replication/walsender.c) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17 manual, Streaming Replication Protocol [link](https://www.postgresql.org/docs/17/protocol-replication.html) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17 manual, Log-Shipping Standby Servers [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17 manual, pg_basebackup [link](https://www.postgresql.org/docs/17/app-pgbasebackup.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17 manual, settings for replication [link](https://www.postgresql.org/docs/17/runtime-config-replication.html) | `read` |
| <a id="r6"></a>6 | PostgreSQL 17.10, `walreceiver.c`: `XLogWalRcvFlush` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/backend/replication/walreceiver.c) | `read` |
| <a id="r7"></a>7 | PostgreSQL 17.10, `xlogrecord.h`: `XLogRecord` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/access/xlogrecord.h) | `read` |
| <a id="r8"></a>8 | PostgreSQL 19 release notes: `WAIT` command [link](https://www.postgresql.org/docs/release/19.0/) | `read` |
| <a id="r9"></a>9 | MySQL 9.7 manual, options of a replica [link](https://dev.mysql.com/doc/refman/9.7/en/replication-options-replica.html) | `read` |
| <a id="r10"></a>10 | MySQL 9.7 manual, replication threads [link](https://dev.mysql.com/doc/refman/9.7/en/replication-threads.html) | `read` |
| <a id="r11"></a>11 | MySQL 9.7 manual, options of the binary log [link](https://dev.mysql.com/doc/refman/9.7/en/replication-options-binary-log.html) | `read` |
| <a id="r12"></a>12 | MySQL 9.7 manual, safe and unsafe statements [link](https://dev.mysql.com/doc/refman/9.7/en/replication-rbr-safe-unsafe.html) | `read` |
| <a id="r13"></a>13 | Verbitski et al., "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases", SIGMOD 2017 [link](https://web.stanford.edu/class/cs245/readings/aurora.pdf) | `read` |
| <a id="r14"></a>14 | MongoDB manual, replication [link](https://www.mongodb.com/docs/manual/replication/) | `read` |
| <a id="r15"></a>15 | MongoDB manual, write concern [link](https://www.mongodb.com/docs/manual/reference/write-concern/) | `read` |
| <a id="r16"></a>16 | Redis manual, replication [link](https://redis.io/docs/latest/operate/oss_and_stack/management/replication/) | `read` |
| <a id="r17"></a>17 | PostgreSQL 17 manual, Hot Standby [link](https://www.postgresql.org/docs/17/hot-standby.html) | `read` |
| <a id="r18"></a>18 | PostgreSQL 17 manual, `pg_replication_slots` [link](https://www.postgresql.org/docs/17/view-pg-replication-slots.html) | `read` |
| <a id="r19"></a>19 | PostgreSQL 19 manual, settings for replication [link](https://www.postgresql.org/docs/19/runtime-config-replication.html) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17 manual, Continuous Archiving [link](https://www.postgresql.org/docs/17/continuous-archiving.html) | `read` |
| <a id="r21"></a>21 | GitLab, "Postmortem of database outage of January 31", February 10, 2017 [link](https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/) | `read` |
| <a id="r22"></a>22 | Klitzke, "Why Uber Engineering Switched from Postgres to MySQL", July 2016 [link](https://www.uber.com/blog/postgres-to-mysql-migration/) | `read` |
| <a id="r23"></a>23 | Haas, "Uber's Move Away from PostgreSQL" [link](https://enterprisedb.com/blog/ubers-move-away-postgresql) | `read` |
| <a id="r24"></a>24 | Pettus, "A PostgreSQL Response to Uber", Percona Live 2017, slides [link](https://thebuild.com/presentations/uber-perconalive-2017.pdf) | `read` |
| <a id="r25"></a>25 | Matrix.org, "Post-mortem of the September 2 outage", October 29, 2025 [link](https://matrix.org/blog/2025/10/post-mortem/) | `read` |
| <a id="r26"></a>26 | Chatwoot, "Incident Report - February 4, 2026" [link](https://www.chatwoot.com/blog/incident-report-february-4) | `read` |
| <a id="r27"></a>27 | PostgreSQL 17 manual, pg_rewind [link](https://www.postgresql.org/docs/17/app-pgrewind.html) | `read` |
| <a id="r28"></a>28 | PostgreSQL 17 manual, settings of the log: `recovery_prefetch` [link](https://www.postgresql.org/docs/17/runtime-config-wal.html) | `read` |
| <a id="r29"></a>29 | MySQL 8.4 manual, What Is New in MySQL 8.4 [link](https://dev.mysql.com/doc/refman/8.4/en/mysql-nutshell.html) | `read` |
| <a id="r30"></a>30 | MySQL 8.0 manual, `binlog_transaction_dependency_tracking` [link](https://dev.mysql.com/doc/refman/8.0/en/replication-options-binary-log.html) | `read` |
| <a id="r31"></a>31 | PostgreSQL 17 manual, `pg_stat_replication` [link](https://www.postgresql.org/docs/17/monitoring-stats.html) | `read` |
| <a id="r32"></a>32 | Amazon, Replication with Amazon Aurora [link](https://docs.aws.amazon.com/AmazonRDS/latest/AuroraUserGuide/Aurora.Replication.html) | `read` |
| <a id="r33"></a>33 | PostgreSQL 18 release notes: checksums by default [link](https://www.postgresql.org/docs/release/18.0/) | `read` |
| <a id="r34"></a>34 | PostgreSQL 17.10, `heapam_xlog.h`: `xl_heap_update` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_10/src/include/access/heapam_xlog.h) | `read` |
| <a id="r35"></a>35 | MySQL 8.4.0, `sys_vars.cc`: `read_only`, `super_read_only`, `sync_binlog` and their defaults [link](https://raw.githubusercontent.com/mysql/mysql-server/mysql-8.4.0/sql/sys_vars.cc) | `read` |
| <a id="r36"></a>36 | MySQL 8.4.0, Group Replication, `plugin.cc`: `single_primary_mode` [link](https://raw.githubusercontent.com/mysql/mysql-server/mysql-8.4.0/plugin/group_replication/src/plugin.cc) | `read` |
| <a id="r37"></a>37 | Patroni 5.0.0 documentation, introduction [link](https://patroni.readthedocs.io/en/latest/) | `read` |
| <a id="r38"></a>38 | Redis 8.0.0, `redis.conf`: append only mode [link](https://raw.githubusercontent.com/redis/redis/8.0.0/redis.conf) | `read` |
| <a id="r39"></a>39 | Percona Toolkit manual, pt-table-checksum [link](https://docs.percona.com/percona-toolkit/pt-table-checksum.html) | `read` |
| <a id="r40"></a>40 | PostgreSQL 17 manual, pg_amcheck [link](https://www.postgresql.org/docs/17/app-pgamcheck.html) | `read` |
| <a id="r41"></a>41 | etcd 3.6 documentation, FAQ [link](https://etcd.io/docs/v3.6/faq/) | `read` |
