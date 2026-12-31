<!-- AD-08.84 | deep | L -->
# Exactly-Once Processing
`AD-08.84` [Distributed Systems](../../README.md) › Messaging › Delivery Guarantees · about 83 minutes

A program adds up money, and it crashes in the middle. When it starts again, some messages come a second time. Exactly-once processing means that the sum is right all the same, as if each message had counted once. No network can promise that a message arrives only once, but a program can save its result and its place in the list in one stroke, and then a repeat does no harm. After this page you can choose between the four ways to do that, follow Flink and Kafka through a crash second by second, and say where the promise ends. In the last part you build it, and crash it 1,000 times.

**Needs**: [At-Least-Once Delivery](../at-least-once-delivery/README.md) for Level 2, [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md) helps in Level 3. **Leads to**: [Idempotent & Transactional Producers](../../log-internals/idempotent-transactional-producers/README.md), [Stateful Operators & Checkpoints](../../../data-engineering/stream-processing/stateful-operators-checkpoints/README.md), [Transactional Inbox](../../transaction-protocols/transactional-inbox/README.md), [Design an Ad Click Aggregator](../../../system-design/hard-system-problems/design-an-ad-click-aggregator/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Ten Thousand Coins</a></td><td>How a careful man gets a wrong sum although he remembers half of everything</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Line for Both</a></td><td>Why two notes fail, and one line with two numbers doesn't</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">The Red Chip</a></td><td>How four people take one note without stopping the work</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">The Card in the Mailbox</a></td><td>What no envelope can take back</td></tr>
    <tr><td nowrap><code>ID-05</code></td><td><a href="#id-05">From the Fountain to the Computer</a></td><td>The notebook, the chip and the mailbox as programs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 21 minutes</td></tr>
    <!-- The Promise -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Promise</h3>
    <h8>What can be promised</h8></td>
    <td nowrap><code>PR-06</code></td><td><a href="#pr-06">Delivered, Executed, Counted</a></td><td>Which of the three meanings of "exactly once" is possible</td></tr>
    <tr><td nowrap><code>PR-07</code></td><td><a href="#pr-07">Two Saves & the Gap</a></td><td>What a crash between two saves does, and why no order helps</td></tr>
    <!-- Four Ways -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Four Ways</h3>
    <h8>Where result and place meet</h8></td>
    <td nowrap><code>WA-08</code></td><td><a href="#wa-08">The Place in Your Own Database</a></td><td>The simplest method, in one transaction and with one guard</td></tr>
    <tr><td nowrap><code>WA-09</code></td><td><a href="#wa-09">Names on the Messages</a></td><td>When the source repeats itself, and what it costs to remember</td></tr>
    <tr><td nowrap><code>WA-10</code></td><td><a href="#wa-10">Results That Overwrite Themselves</a></td><td>How a repeat becomes harmless without any transaction</td></tr>
    <tr><td nowrap><code>WA-11</code></td><td><a href="#wa-11">Kafka's Transactions</a></td><td>How messages out and places in are committed together</td></tr>
    <tr><td nowrap><code>WA-12</code></td><td><a href="#wa-12">Checkpoints of a Whole Job</a></td><td>Mr. Bashir's envelope as a setting, and its three important numbers</td></tr>
    <tr><td nowrap><code>WA-13</code></td><td><a href="#wa-13">Which Way When</a></td><td>From your source and your sink to the cheapest method that's right</td></tr>
    <tr><td nowrap><code>WA-14</code></td><td><a href="#wa-14">Flink, Kafka Streams, Spark & Dataflow</a></td><td>The same promise in four engines, and what each one leaves to you</td></tr>
    <!-- What It Costs -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What It Costs</h3>
    <h8>The bill</h8></td>
    <td nowrap><code>CO-15</code></td><td><a href="#co-15">Commit Interval</a></td><td>How a commit after every gift compares with one after ten seconds</td></tr>
    <tr><td nowrap><code>CO-16</code></td><td><a href="#co-16">A Seller's Sentence</a></td><td>How to read "exactly once" in a product's documentation</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 33 minutes</td></tr>
    <!-- The Red Chip -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Red Chip</h3>
    <h8>One consistent note</h8></td>
    <td nowrap><code>BA-17</code></td><td><a href="#ba-17">Crash at 10:00:17</a></td><td>The way of a barrier through the job, a crash, and the way back, in eleven moments</td></tr>
    <tr><td nowrap><code>BA-18</code></td><td><a href="#ba-18">Why the Adders Wait</a></td><td>What goes wrong without waiting, and the older idea behind the barrier</td></tr>
    <!-- The Tray -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>The Tray</h3>
    <h8>Output that waits</h8></td>
    <td nowrap><code>TX-19</code></td><td><a href="#tx-19">A Kafka Transaction, Step by Step</a></td><td>Who writes what until messages in several partitions become valid at once</td></tr>
    <tr><td nowrap><code>TX-20</code></td><td><a href="#tx-20">The COMMIT Marker, Byte by Byte</a></td><td>The 78 bytes that make a transaction valid, and what two readers see</td></tr>
    <tr><td nowrap><code>TX-21</code></td><td><a href="#tx-21">Last Stable Offset</a></td><td>Why one open transaction holds up everybody, and what readers see over a crash</td></tr>
    <tr><td nowrap><code>TX-22</code></td><td><a href="#tx-22">Epochs Against the Old Copy</a></td><td>How a program that was only slow is kept from writing after its successor</td></tr>
    <tr><td nowrap><code>TX-23</code></td><td><a href="#tx-23">The Tray in Two Phases</a></td><td>How a checkpoint and an outside system decide together</td></tr>
    <tr><td nowrap><code>TX-24</code></td><td><a href="#tx-24">Expired Transaction</a></td><td>The fault that needs a long night: a job that was down for longer than its tray lived</td></tr>
    <!-- The Limits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>The Limits</h3>
    <h8>What no checkpoint covers</h8></td>
    <td nowrap><code>LI-25</code></td><td><a href="#li-25">Where the Stroke Ends</a></td><td>Mails, payments, copies before the job and after it, and the best that's left</td></tr>
    <tr><td nowrap><code>LI-26</code></td><td><a href="#li-26">Code That Answers Differently</a></td><td>Why a replay needs the same answer twice, and what the clock does to it</td></tr>
    <!-- Measured -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>A thousand crashes</h8></td>
    <td nowrap><code>ME-27</code></td><td><a href="#me-27">Killed at Random</a></td><td>How often four designs are wrong, with real kills and with simulated ones</td></tr>
    <tr><td nowrap><code>ME-28</code></td><td><a href="#me-28">Recount</a></td><td>Why the careful also check, and a method that's older than computers</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-29</code></td><td><a href="#rc-29">Jepsen on Kafka, 2024</a></td><td>A late "commit" that cut somebody else's transaction in two</td></tr>
    <tr><td nowrap><code>RC-30</code></td><td><a href="#rc-30">Uber's Ad Events, 2021</a></td><td>Three methods in one chain, because each covers what the others don't</td></tr>
    <tr><td nowrap><code>RC-31</code></td><td><a href="#rc-31">Google's Photon, 2013</a></td><td>A system for billing that would rather miss a click for hours than count it twice</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 14 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Hands on</h8></td>
    <td nowrap><code>BY-32</code></td><td><a href="#by-32">From Two Notes to a Red Chip</a></td><td>Six steps from a wrong sum to a job that survives 1,000 crashes</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Break It</a></td><td>Four ways to lose the promise, each with a command</td></tr>
    <tr><td nowrap><code>BY-34</code></td><td><a href="#by-34">Exercises</a></td><td>Four tasks from a sum in your head to a chip that overtakes</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-35</code></td><td><a href="#rf-35">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Formulas</a></td><td>Five short sums for your own job</td></tr>
    <tr><td nowrap><code>RF-37</code></td><td><a href="#rf-37">Glossary</a></td><td>The words of this page in one line each</td></tr>
    <tr><td nowrap><code>RF-38</code></td><td><a href="#rf-38">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A town empties its fountain and counts the coins. No computer needed.

<a id="id-01"></a>
## `ID-01` Ten Thousand Coins
<!-- The Idea | A scene | How a careful man gets a wrong sum although he remembers half of everything -->
People throw a coin into the fountain and wish for something. In Figure 1 you can see the crowd that a famous one draws, all along the edge of the water. Once a year the town lets the water out, and the animal shelter gets the money. This year there are ten thousand coins.

![The Trevi Fountain in Rome in daylight: a wide basin of green water in front of a palace wall with columns, rocks and statues](./figures/fountain.jpg)
*Figure 1: The Trevi Fountain in Rome, the most famous place for this habit. The fountain of our story is smaller, and it's counted by hand. Photo: Wilfredo Rodríguez (Wilfredor), [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Fontaine_Trevi_-_Rome.jpg). Scaled down.*

Ruben counts. He has laid the coins on a long table, in a hundred rows of a hundred. He goes along the rows, says the number of each coin in his head, and adds its value on a calculator. He's just added coin number 4,310 when his telephone rings.

Ten minutes later he's back. The calculator still says 2,155.40. But at which coin was he? Somewhere in row 44, at the tenth coin or so.

![Three pictures. Ruben adds coin 4,310 and his calculator says 2,155.40. His phone rings. Back at the table he still sees the sum, but the number of the coin is gone, and he guesses](./figures/phone.svg)
*Figure 2: The sum survived the call. The place didn't, and a sum without its place is worth nothing.*

If he starts one coin too early, coin 4,310 is added a second time, and the shelter seems to be richer by 1.00. If he starts one coin too late, coin 4,311 never counts, and 0.10 is missing. Either way nobody will notice. A wrong sum looks exactly like a right one.

<a id="id-02"></a>
## `ID-02` One Line for Both
<!-- The Idea |  | Why two notes fail, and one line with two numbers doesn't -->
So he begins to take notes: after each coin the sum on his pad, and the number of the coin on a slip of paper. That's better, until the phone rings **between the two notes**. Now the pad says 2,155.40 and the slip still says 4,309, so coin 4,310 counts twice. Then he turns the order around, first the slip, then the pad. The next call leaves "4,310" on the slip and a pad without that coin, and it never counts. The order of the notes only decides which mistake he makes.

The cure is small. He writes both numbers **in one line**, and not after each coin but after each full row:

> 4,300 coins, 2,150.10

If the phone rings at coin 4,310, he forgets what the calculator says. He goes back to his line, types in 2,150.10, and counts on from the start of row 44.

![Three pictures. Ruben's notebook has one line with both numbers. The phone rings at coin 4,310. He goes back to the line, sets his calculator to 2,150.10 and counts the ten coins of row 44 once more](./figures/line.svg)
*Figure 3: Ten coins pass through his hands twice. Each of them counts once, because the sum has gone back to the line as well.*

That's the whole secret of this page. He doesn't avoid the repeat. He makes it harmless, because **the sum and the place always go back together**. Two things have to be true for it to work: the coins must still lie in their rows, so that he can go back at all, and counting them again must give the same result as before.

<a id="id-03"></a>
## `ID-03` The Red Chip
<!-- The Idea |  | How four people take one note without stopping the work -->
The next year the town has emptied all its fountains, and one person would need days. So a crew stands at the table. The coins stay in their rows, so that anybody can go back to them. Salma and Farida each go along rows of their own. For every coin they write its value on a paper tag and slide the tag along the table, so that two lines of tags come in. Ruben and Ivy sit where both lines end. Ruben takes the tags of the small coins out of both lines and adds them up, Ivy takes those of 1.00.

Now one line in one notebook isn't enough. The places are in the heads of Salma and Farida, the sums in the heads of Ruben and Ivy. And they can't simply write down their numbers at the same moment. Farida's line is long, so there are always tags on the way that she has already sent and that nobody has added yet. A note at ten past ten sharp would have them in no sum at all, and after a break they'd be missing.

They could stop the table for every note. Mr. Bashir from the animal shelter has a better idea. Every ten minutes he rings a bell. Then this happens:

1. Salma and Farida write down their place, and each lays **a red chip** into her line, right behind the last tag that she has sent.
2. The chip slides along with the tags. Nobody overtakes.
3. Ruben sees the chip in Salma's line first. He takes no more tags out of this line for now, because what comes behind the chip belongs to the next note. He goes on with Farida's line.
4. Then Farida's chip comes too. Now he has added every tag in front of both chips, and none behind them. He writes this sum on a slip, and goes back to work on both lines. Ivy does the same.
5. Mr. Bashir puts the four slips into one envelope. Only an envelope with all four slips counts.

![A long table with two lines of paper tags that run to Ivy and Ruben at its right end. In each line lies a red chip. Salma's chip has arrived, with two tags waiting behind it. Farida's chip is still far away. Mr. Bashir stands beside the table with the envelope](./figures/chips.svg)
*Figure 4: Salma's chip is there, Farida's isn't. The two tags behind Salma's chip have to wait. Everything in front of the chips goes into this envelope, everything behind them into the next.*

The four slips were written at different minutes. All the same they fit together, because they speak about the same coins: all those in front of the chips and none behind them.

At 10:17 a glass of lemonade tips over, and both calculators are dead. Nobody panics. All four take their slips out of the last complete envelope, the one of ten past ten. Ruben and Ivy type in their sums, Salma and Farida go back to their places in the rows. The tags are thrown away, and the two write the last seven minutes of tags once more. The coins are still there. The sum at the end is right.

<a id="id-04"></a>
## `ID-04` The Card in the Mailbox
<!-- The Idea |  | What no envelope can take back -->
One coin of 1.00 is wrapped in a piece of paper: "For the dogs. Minna, 9 Mill Lane". Salma copies the name onto the tag. Somebody like that gets a thank-you card. Ivy gets the tag at 10:12, writes a card, and drops it into the mailbox at the door.

Then comes the lemonade. Everybody goes back to ten past ten, and the tag for the wrapped coin comes along the table again. Ivy writes a card. Two days later Minna has two.

![Two rows of a story. Above, Ivy posts Minna's card at once, the lemonade tips over, and the tag comes again: two cards. Below, the card waits in a tray, the lemonade tips over, the tray is emptied into the bin, and only the second card is posted](./figures/card.svg)
*Figure 5: A sum can be set back. A card in the mailbox can't. In the tray it still can.*

Sums and places go back to the envelope. The mailbox doesn't. So from now on the cards lie in **a tray** until the envelope is complete, and only then Mr. Bashir takes them to the mailbox. If the lemonade comes first, he throws the tray's cards away, because they'll be written again. Minna waits a few minutes longer for her card, but she gets one.

One small gap stays. If Mr. Bashir is called away between the mailbox and his tick "cards posted", he can't know later whether they're gone. Nobody on this side of the mailbox can close that gap. Only Minna could, if each card had a number: "I've got this one already."

<a id="id-05"></a>
## `ID-05` From the Fountain to the Computer
<!-- The Idea |  | The notebook, the chip and the mailbox as programs -->
Many towns now have a small plate at the fountain: hold your phone against it, and you give ten cents. No coin falls into the water. Instead a **message** goes to a computer: "gift number 4,310, 1.00, for the shelter in Alder". The messages stand in a long list. A program walks along the list and adds up a sum for each town. If the program crashes, everything that it had in its head is gone, and a new copy starts. So whatever has to survive goes onto the computer's **disk**, which keeps it even without power. A **database** is a program that looks after such notes, and it can write several numbers as one line: all of them, or none.

Where does it start, and with which sum? That's Ruben's question.

![The list of gifts as cells, gift 4,300 to 4,310. The program reads them and keeps its sum in memory. Below it a database on disk holds one line, place 4,300 and sum 2,150.10, saved together](./figures/computer.svg)
*Figure 6: The list keeps the coins in their rows. The line on the disk holds both numbers. The program's memory is the calculator.*

| Word | At the fountain | In plain words |
|---|---|---|
| **Message** | a coin | a small note that something happened, waiting in a list |
| **Place** | "4,300 coins" | how far the program has come in the list |
| **State** | the sum on the calculator | what the program has worked out so far |
| **Crash** | the lemonade | the program stops at once, and its memory is empty |
| **Replay** | counting row 44 again | reading messages a second time after a crash |
| **Checkpoint** | the complete envelope | places and sums that fit together, kept in a safe spot |
| **Side effect** | the card in the mailbox | something out in the world that can't be taken back |
| **Exactly once** | the right sum | each message counts once in the result, however often it was read |

**Where the picture stops being true.** Ruben can be called away in the middle of his line, with only one number written. In a database that can't happen. Ruben also remembers a little after a phone call, and a crashed program knows nothing except what's on the disk. And a coin exists once. A message can be sent twice, and then two of the same lie on the table before Salma even begins. No chip and no envelope notices that.

**Where you've met it.** A video game that goes back to the last save point: your gold and your place in the castle go back together. If only your place went back, you could collect the same gold again and again. The step counter that shows a little less after your phone has restarted, and then catches up. And the bank that sends you the same text message twice, although it took the money only once.

**In one breath**: nobody can prevent that some messages are read twice. But if the result and the place in the list are always saved in one stroke, both go back together after a crash, and each message counts once. What has already left the house, like a letter, can't go back, so it has to wait for the save, or the receiver must notice the repeat.

How does a program put two numbers into one stroke, when one of them belongs to a database and the other to a message system?

# Level 2: How it works
A company now runs these plates at a thousand fountains. Ten million gifts come in on a day, and each town wants to see its sum. The words for this level:

- **Broker**: the server that keeps the lists of messages. In our example it runs [Apache Kafka](../../brokers/apache-kafka/README.md), which many companies use for this.
- **Topic**: one named list, here `gifts`. It's cut into **partitions**, separate lists that can be read side by side. Ours has two, A and B: Salma's line and Farida's.
- **Offset**: the number of a message in its partition. The first is 0. So a program that has done 4,300 messages goes on at offset 4,300. To save this place at the broker is to **commit** the offset.
- **Job**: the program that never ends, here `sums`. It runs as several **tasks**: two readers (Salma, Farida) and two adders (Ruben, Ivy). The adders no longer share the work by the size of a coin but by town, so that each town has one adder.
- **Producer** and **consumer**: a program that puts messages into a topic, and one that reads them. The job is both: it consumes gifts and produces results.
- **Engine**: ready-made software that runs such jobs on many computers and looks after crashes. Flink and Spark are two of them.
- **State**: what a task has in memory, here the sums. **Sink**: the place where results go, such as a table, another topic or a file.
- **Transaction**: a group of changes that a database or a broker saves together or not at all.
- **Database**: a program that keeps tables of data safely on disk. **SQL** is the language in which it takes orders.
- **ms** is a thousandth of a second, **GB** a billion bytes, **peak** the busiest hour.

![The plates send gifts to a broker with the partitions A and B. In the job, reader A and reader B pass them to two adders, Ruben and Ivy. The adders write to a sink. A coordinator collects the checkpoint in a safe store](./figures/parts.svg)
*Figure 7: The same table as programs. The coordinator is Mr. Bashir, the store holds his envelopes.*

One gift on its normal way:

1. **Read.** Reader A gets the message at offset 4,303 of partition A: 1.00 for Alder.
2. **Pass on.** It sends the gift to the adder that owns Alder.
3. **Add.** The adder raises the sum of Alder in its memory.
4. **Checkpoint.** Every ten seconds the places of the readers and the sums of the adders are saved as one.
5. **Show.** The results of these ten seconds become visible in the sink.

If a task dies between 3 and 4, the job goes back to the last checkpoint and does steps 1 to 3 again.

## Reference job
| Parameter | Value | Origin |
|---|---|---|
| Gifts | 10 million a day = 115.7/s, in the peak four times as many = 463/s | set, calc |
| Towns | 1,000, one sum for each | set |
| Topic `gifts` | 2 partitions, A and B, half of the gifts in each | set |
| The job can handle | 1,852 gifts/s, four times the peak | set |
| Checkpoint | every 10 s, complete 1.6 s after its start | set |
| After a crash | 2 s until the job is back | set |
| One commit over the network | 5 ms | set, as in [At-Least-Once Delivery](../at-least-once-delivery/README.md) |
| A remembered message ID | about 100 bytes with its index | measured there |
| Kafka cancels a transaction | after 60 s, at most 15 minutes [[1]](#r1)[[2]](#r2) | Kafka's defaults |

**set** is a value chosen for this page, **calc** is computed here by [`arithmetic.py`](arithmetic.py). Kafka is version 4.4, Flink 2.4.

<a id="pr-06"></a>
## `PR-06` Delivered, Executed, Counted
<!-- The Promise | What can be promised | Which of the three meanings of "exactly once" is possible -->
People mean three different things by "exactly once", and only the last one can be had.

| Meaning | At the fountain | Possible? |
|---|---|---|
| **Delivered once**: the message crosses the network one time | the tag slides along the table one time | No. If the answer gets lost, the sender must send again or give up ([Two Generals](../../fundamental-limits/two-generals-problem/README.md)) |
| **Executed once**: your code runs one time for each message | Ivy picks up Minna's tag one time | No. A crash between the work and the note forces a second run |
| **Counted once**: the result is what it would be if each message had been handled one time | the sum is right | Yes, under conditions |

The conditions are the same for every system that uses the word:

1. **The source can be read again** from a given place. A log such as Kafka can. A plain network connection can't.
2. **The result and the place are saved in one stroke**, or the result is written so that a second time changes nothing.
3. **What leaves the job takes part in that stroke**, or its receiver recognizes a repeat.

That's why some people say *effectively once*. It's the more honest name for the same thing.

This page stands between several neighbors:

| Question | Page |
|---|---|
| Where do copies come from, and how do I make my own handler safe? | [At-Least-Once Delivery](../at-least-once-delivery/README.md) |
| How does a server answer the same request twice without doing it twice? | [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) |
| How does a change in my database surely become a message? | [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md) |
| How do two databases agree on yes or no? | [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md) |
| Who reads which partition, and what happens when a reader disappears? | [Consumer Groups](../../messaging-models/consumer-groups/README.md) |
| Which minute does a late message belong to? | [Watermarks & Late Data](../../../data-engineering/stream-processing/watermarks-late-data/README.md) |
| **How do a whole job, its state and its output come through a crash as one?** | this page |

<a id="pr-07"></a>
## `PR-07` Two Saves & the Gap
<!-- The Promise |  | What a crash between two saves does, and why no order helps -->
A program has its sum in a database and its place at the broker. These are two systems, so there are two saves, and a crash fits between them. Ruben's two notes were the same thing.

![Three time lines. Sum first, then place: a crash in the gap counts the row twice. Place first, then sum: a crash in the gap loses the row. Both in one transaction: there is no gap](./figures/gap.svg)
*Figure 8: The order chooses the mistake. Only one stroke removes the gap.*

| Order | A crash in the gap leaves | After the restart | Its name |
|---|---|---|---|
| sum, then place | a new sum and an old place | the messages count twice | at least once |
| place, then sum | a new place and an old sum | the messages never count | at most once |
| both in one stroke | both old or both new | right | exactly once |

The gap is short, so the mistake is rare. That makes it worse: no test finds it, and the sums are wrong by a little, now and then. In [Killed at Random](#me-27) we kill a real program 600 times to see it.

So everything that follows is an answer to one question: **where can the result and the place meet?** There are four answers. The place moves to the result (into the database), the result moves to the place (into the broker), both move to a third spot (a checkpoint), or they never meet, and the result is written so that a repeat doesn't matter.

<a id="wa-08"></a>
## `WA-08` The Place in Your Own Database
<!-- Four Ways | Where result and place meet | The simplest method, in one transaction and with one guard -->
If the results go into a database anyway, put the place beside them. It's Ruben's line in the notebook, and it needs no special feature of the broker. Kafka's own documentation calls letting the consumer store its offset in the same place as its output the simpler and more general way for outside systems [[3]](#r3).

```python
# The place in your own database: the whole recipe, on SQLite. PostgreSQL takes the same SQL, with its driver's way to pass values.
import sqlite3

db = sqlite3.connect(":memory:", isolation_level=None)
db.executescript("""
CREATE TABLE sums  (town text PRIMARY KEY, total bigint NOT NULL);     -- in cents
CREATE TABLE place (part int  PRIMARY KEY, next  bigint NOT NULL);     -- one row per partition
INSERT INTO place VALUES (0, 4300), (1, 3900) ON CONFLICT DO NOTHING;  -- once: where each partition begins. A new job says 0
""")

def start(part):
    row = db.execute("SELECT next FROM place WHERE part = ?", (part,)).fetchone()
    if row is None:
        raise SystemExit(f"partition {part} has no place. Stop, and let a person decide")
    return row[0]                                    # now tell the broker's client to jump there: seek

def save(part, began, gifts):
    """gifts: (offset, town, cents), in order. began: where this copy found the place. False: somebody else was faster.
    On an error of the database let the program end: the open transaction is then taken back, sum and place together."""
    if not gifts:
        return True                                  # an empty row moves nothing
    towns = {}
    for _, town, cents in gifts:                     # first the work that can fail, then BEGIN
        towns[town] = towns.get(town, 0) + cents
    upto = gifts[-1][0] + 1                          # the last offset plus one. Never count: offsets have holes
    db.execute("BEGIN")
    moved = db.execute("UPDATE place SET next = ? WHERE part = ? AND next = ?", (upto, part, began)).rowcount
    if moved != 1:
        db.execute("ROLLBACK")
        return False                                 # don't try again: ask for the place, or end
    for town in sorted(towns):                       # everybody takes the towns in the same order
        db.execute("INSERT INTO sums VALUES (?, ?) ON CONFLICT (town) DO UPDATE SET total = sums.total + excluded.total",
                   (town, towns[town]))
    db.execute("COMMIT")
    return True

if __name__ == "__main__":
    row = [(4300, "Birch", 20), (4301, "Alder", 100), (4303, "Birch", 20)]    # 4302 is a hole
    began = start(0)
    print("saved:", save(0, began, row), "| the same row from a second copy:", save(0, began, row))
    print("place:", start(0), "| sums:", dict(db.execute("SELECT * FROM sums ORDER BY town")))
```
```text
$ python3 place.py
saved: True | the same row from a second copy: False
place: 4304 | sums: {'Alder': 100, 'Birch': 40}
```

SQL in four lines: `UPDATE` moves the place, but only if it still stands where this copy found it. `INSERT ... ON CONFLICT` adds a row for a new town, and if the town is there already, it raises its total. `ROLLBACK` takes back everything since `BEGIN`. And a crash anywhere before `COMMIT` does the same by itself.

Four things carry the promise:

- **At the start the program asks its own database** where to go on, and tells the broker's client to jump there (`seek`). The offsets that the broker keeps are now only good for a monitoring screen.
- **It moves the place only from where it found it.** `AND next = ?` is the guard against a second copy of the program that works on the same row. We also ran two at once on PostgreSQL 17: the second one waits, then changes 0 rows, and gives up. A missing row changes 0 rows too. That's why `place` gets its rows before the first run, with an offset that the topic still holds.
- **It asks again after every change of partitions.** Whoever takes over a partition reads its row first, and never trusts a number that it still has in memory.
- **It sorts the towns.** Two tasks that change the same two towns in opposite order wait for each other forever, until the database ends one of them ([Deadlock](../../../low-level-design/concurrency-challenges/deadlock/README.md)).

**When it loses.** The sum and the place must lie in *one* database that has transactions. As soon as the results go to two places, a database and a search engine, the stroke covers only one of them. And each commit costs the database a write to its disk, so the messages have to come in rows, not one by one ([Commit Interval](#co-15)).

<a id="wa-09"></a>
## `WA-09` Names on the Messages
<!-- Four Ways |  | When the source repeats itself, and what it costs to remember -->
The place protects against your own crash. It doesn't protect against a sender that puts the same gift into the list twice: the two copies have two offsets, 2,500 and 2,501, and both look new. Then each gift needs a name of its own, and the job remembers which names it has seen, in the same transaction as the sum. How to choose the name, and how the insert works when two copies come at the same moment, is in [At-Least-Once Delivery](../at-least-once-delivery/README.md#sm-10).

What's left is the price. A place is one row per partition. Names are one row per message:

| Kept for | Names | At 100 bytes each |
|---|---:|---:|
| 10 minutes in the peak | 277,800 | 0.03 GB |
| 1 day | 10,000,000 | 1 GB |
| 15 days | 150,000,000 | 15 GB |
| the place instead | 2 rows | nothing worth counting |

One row by hand: 10 million gifts x 100 bytes = 1,000,000,000 bytes = 1 GB. So a job forgets names after a while, and then a copy that comes later counts again. In step 3 of [Build Your Own](#by-32) a memory of 1,000 places catches the copy right behind its original and misses the one that comes 6,500 places later.

The rule: **the place for your own repeats, names for other people's.** Most jobs need the first, and the second only if they can't trust the sender.

<a id="wa-10"></a>
## `WA-10` Results That Overwrite Themselves
<!-- Four Ways |  | How a repeat becomes harmless without any transaction -->
Object stores and many search engines have no transactions across several writes. There the result gets a name that follows from its input, and a repeat overwrites it with itself.

A job that writes a file for each row of gifts calls it `gifts/part-0/000000004300`: the partition and the first offset. If it crashes after the file and before saving its place, it does row 44 again and writes the same bytes to the same name. Nobody sees a difference. Three things break it:

- **A name from the clock or from a random number.** The second file lies beside the first, and both are read.
- **Rows of another length on the second run.** If the name says "from 4,300 to 4,400" and the repeat takes 300 gifts at once, the name is new and the old file stays. So the borders have to be the same on every run: always cut at fixed places, such as every 100 offsets, or save the borders before the work begins. The start alone as a name helps only as long as no more than one file was written since the last saved place. Exercise 3 plays all this through.
- **A sum that's added.** `total = total + 50.10` isn't an overwrite. "The total after offset 4,400 is 2,200.50" is.

The reader of the files has to cope with one thing: for a moment, after a crash, there's a result for which the job hasn't saved its place yet. It isn't wrong, only early.

<a id="wa-11"></a>
## `WA-11` Kafka's Transactions
<!-- Four Ways |  | How messages out and places in are committed together -->
If the results are messages again, in the same Kafka cluster, the place can go to them. A consumer's offsets are messages too, in an internal topic. So Kafka offers a transaction that covers several partitions and that topic: all new messages and the new places become valid together, or none of them [[4]](#r4).

```java
// producer: transactional.id=cards-0        consumer: isolation.level=read_committed, enable.auto.commit=false
producer.initTransactions();                    // finishes or cancels what an earlier run left open, and locks it out
consumer.subscribe(List.of("gifts"));
while (running) {
    var gifts = consumer.poll(Duration.ofMillis(100));
    if (gifts.isEmpty()) continue;
    producer.beginTransaction();
    for (var gift : gifts)
        producer.send(new ProducerRecord<>("cards", gift.key(), card(gift.value())));
    producer.sendOffsetsToTransaction(gifts.nextOffsets(), consumer.groupMetadata());
    producer.commitTransaction();               // cards and places: both, or none
}
```

This program writes a card message for each gift. Four things to know before you copy it:

- **There's no `catch`, on purpose.** On any error the program ends, and whatever watches over it starts it again. `initTransactions()` then waits until the old transaction is finished, and the consumer begins at the last committed place. Whoever catches the error and calls `abortTransaction()` must also set the consumer back by hand, because it has already moved on in memory. [Jepsen on Kafka, 2024](#rc-29) shows what happens otherwise.
- **After a timeout in `commitTransaction()`** the commit may have happened. You may call it again, but never `abortTransaction()` [[5]](#r5).
- **A message that always crashes the program** now crashes it forever. It needs a way out: a second topic for messages that can't be handled, where a person looks at them later. That's a [Dead-Letter Queue](../dead-letter-queues/README.md), and it's written in the same transaction.
- **The reader has to play along.** A consumer's default is `read_uncommitted`, and it also gets the messages of canceled transactions [[6]](#r6). The promise is made by the writer and kept by the reader's settings.

**When it loses.** The transaction covers one Kafka cluster and nothing else. A mail, a row in a database or a topic in a second cluster isn't in it. And a sum that the program keeps in memory isn't either: Kafka Streams therefore writes each change of its state into a topic of its own, a *changelog*, inside the same transaction.

<a id="wa-12"></a>
## `WA-12` Checkpoints of a Whole Job
<!-- Four Ways |  | Mr. Bashir's envelope as a setting, and its three important numbers -->
A large job has many readers, many adders and gigabytes of state. It would be slow to send each change of each sum to a database. So engines such as [Apache Flink](../../../data-engineering/stream-processing/stream-engines/README.md) keep the state in the tasks and save **the places and all states together** from time to time, with red chips in the lines. After a crash the whole job goes back to the last complete checkpoint.

```java
env.enableCheckpointing(10_000);                                  // the bell, every 10 s. Without this line: no checkpoints
KafkaSink<String> sink = KafkaSink.<String>builder()
    .setBootstrapServers("broker:9092")
    .setRecordSerializer(serializer)                              // topic and format, left out here
    .setDeliveryGuarantee(DeliveryGuarantee.EXACTLY_ONCE)         // the tray. The default is NONE
    .setTransactionalIdPrefix("fountain-sums")                    // must be unique in the cluster
    .setProperty("transaction.timeout.ms", "900000")              // 15 minutes, the most that a broker allows by default
    .build();
```

The defaults are the trap here. Checkpoints are off [[7]](#r7), the sink promises nothing [[8]](#r8), its transactions want an hour while the broker allows 15 minutes, so that the job is refused at the start [[9]](#r9)[[2]](#r2), and the readers of the output see canceled results. Four settings in three programs, and each one can undo the others.

- **The interval** decides how much is read again after a crash, and how long results wait in the tray.
- **The timeout of the transactions** must be longer than the interval, plus the time that a checkpoint takes, plus the longest time that the job may be down ([Expired Transaction](#tx-24)).
- **The store** for the checkpoints has to survive the computer that crashed. By default Flink keeps them in the memory of its coordinator [[7]](#r7).

**When it loses.** The results come late, by up to one interval. A job that must answer within 50 ms, such as a fraud check at the till, can't wait for the tray. It answers at once, and its receiver has to recognize repeats.

<a id="wa-13"></a>
## `WA-13` Which Way When
<!-- Four Ways |  | From your source and your sink to the cheapest method that's right -->
Look first at where the results go. The sink decides more than the engine.

| Your results go to | Take | Because | Doesn't help against |
|---|---|---|---|
| one database with transactions | the place in that database | one stroke, no new system, results visible at once | the sender's own copies |
| topics of the same Kafka cluster | Kafka's transactions, by hand or with Kafka Streams | places and messages lie in the same broker | readers with `read_uncommitted` |
| files, an object store, a search index | names that follow from the input | nothing to coordinate | another cut on the second run |
| several of these, or a lot of state | an engine with checkpoints, and a sink that waits for them | one mark for the whole job | a job that's down for longer than its transactions live |
| a partner, a mail, a payment | at least once, with a number that the partner checks | there is no stroke that covers both | a partner that ignores the number |
| a screen that's only looked at | at least once, and a recount at night | a crash repeats at most 10 s of a day | anybody who bills with the number |

And a second look at the source: if the sender itself can write a message twice, add names to every row of this table.

The last row is a real choice and not laziness. With a place saved every 10 s, a crash in the peak repeats at most 4,630 gifts, 0.05 % of a day's 10 million. If the number is replaced by a [recount](#me-28) at night, that may be cheaper than a tray that everybody waits for.

<a id="wa-14"></a>
## `WA-14` Flink, Kafka Streams, Spark & Dataflow
<!-- Four Ways |  | The same promise in four engines, and what each one leaves to you -->
The four well-known engines promise the same thing for their own state. They differ in how long results wait, and in which sinks take part.

| | How it goes back | Results wait for | What it leaves to you |
|---|---|---|---|
| **Flink** 2.4 | chips in the lines, all states and places in one checkpoint | the checkpoint interval you set | checkpoints are off, and the Kafka sink's default is `NONE` [[7]](#r7)[[8]](#r8) |
| **Kafka Streams** 4.4 | places, results and changes of state in one Kafka transaction | 100 ms with `exactly_once_v2` [[10]](#r10) | the default is `at_least_once`, and only Kafka topics are covered |
| **Spark Structured Streaming** 4.3 | rows of input (*micro-batches*) with their offsets written down before the work | one batch | its file sink is exactly once, its Kafka sink at least once [[11]](#r11)[[12]](#r12) |
| **Google Dataflow** | each message has a name, and every stage throws away names that it knows | the engine decides | side effects of your own code, and sinks outside [[13]](#r13) |

Kafka Streams saves every 30 s in its default mode, and every 100 ms in the exact one [[10]](#r10): there a transaction is not only a protection, it's also what readers wait for.

<a id="co-15"></a>
## `CO-15` Commit Interval
<!-- What It Costs | The bill | How a commit after every gift compares with one after ten seconds -->
Each stroke costs a wait: the drive has to confirm that the line is safe. Ruben doesn't write a line after each coin either. We measured it, with a small job that adds up gifts for 1,000 towns and saves sums and place in one transaction:

```text
$ python3 bench.py
gifts per commit   gifts/s: median   lowest to highest   ms per commit   without the flush: gifts/s
               1               206        200 to     210           4.85                      16,473
              10             1,957      1,798 to   2,173           5.11                     100,767
              46             9,336      8,577 to   9,696           4.93                     268,807
             463            84,233     70,918 to  87,765           5.50                     484,136
           4,630           415,530    414,622 to 417,574          11.14                     683,770
```

*Python 3 from Homebrew and SQLite on an Apple M1 Max, one process, five runs per row. `fullfsync=1` makes a Mac wait until the drive has really written.*

If you run it with Apple's own `/usr/bin/python3`, a commit takes only 0.3 to 0.4 ms and the first row looks far better. That isn't a faster drive but a weaker promise: Apple's SQLite answers the same setting with `F_BARRIERFSYNC`, which keeps the order of the writes and doesn't wait until they're safe. After a power cut the last commits can be missing ([synchronous, fsync() & F_FULLFSYNC](../../../systems/sqlite/README.md#ic-07)). Sum and place are then missing together, so the count stays right.

![Gifts per second against gifts per commit, both axes in powers of ten. The measured points climb from about 200 to over 400,000. A second curve, computed for a commit of 5 ms over the network and 0.54 ms of work per gift, climbs from 180 to 1,850. A dashed line marks the peak of 463 gifts a second](./figures/interval.svg)
*Figure 9: With a commit after every single gift, both stay below the peak of 463/s. Ten gifts per commit are enough. Points measured by bench.py, the curve computed for the reference job. The points do almost no work per gift, so they keep climbing. The job needs 0.54 ms of work for each gift, and its curve levels off at 1,852/s.*

One commit takes about 5 ms, whether it covers 1 gift (4.85 ms) or 46 (4.93 ms). So a commit after every gift allows only 206 gifts/s, and the peak brings 463. The last column is the control: the same program without waiting for the drive is about 80 times as fast with one gift per commit. The wait is the price, not the transaction.

The reference job in numbers: its work takes 1 s / 1,852 = 0.54 ms per gift, and a commit over the network 5 ms. One gift per commit: 1 / (5 + 0.54) ms = 181/s, too slow. Ten per commit: 10 / (5 + 5.4) ms = 962/s, enough for the peak. From there on a longer interval buys little speed, and it costs on two other sides:

| Commit after | Gifts in the peak | Read again after a crash, mean | Results wait up to |
|---:|---:|---:|---:|
| 0.1 s | 46 | 23 | 0.1 s |
| 1 s | 463 | 232 | 1 s |
| 10 s | 4,630 | 2,315 | 10 s |
| 60 s | 27,780 | 13,890 | 60 s |

So a small job that writes into a database takes a second or less. A large job has a different reason for a long interval: each checkpoint has to upload its state to a safe store. That can be gigabytes, or, where the engine saves only the differences, whatever has changed since the last one.

<a id="co-16"></a>
## `CO-16` A Seller's Sentence
<!-- What It Costs |  | How to read "exactly once" in a product's documentation -->
The words stand in many manuals, and they're true for what the manual describes. Three questions show how far they reach: *Between which two points? For how long? What if my program crashes after the work?*

| The manual says | Between | For how long | If your program crashes after the work |
|---|---|---|---|
| **Amazon SQS** FIFO queues: "exactly-once processing" | the sender and the queue | the same message sent again within 5 minutes isn't added [[14]](#r14) | the message comes again |
| **Google Pub/Sub**: "exactly-once delivery" | the service and a subscriber that pulls, in one region | no second delivery after a successful acknowledgment [[15]](#r15) | it wasn't acknowledged, so it comes again |
| **Kafka**, `enable.idempotence`: "exactly one copy of each message is written in the stream" [[1]](#r1) | a producer and one partition | as long as this producer lives, and only for its own second attempts | a restarted program is a new producer |
| **Kafka**: transactions | topics in and topics out, in one cluster | until the transaction is finished or timed out | canceled, and done again: right |

The third row, Kafka's idempotent producer, works with numbers: it counts its batches per partition, and the broker remembers the last 5 of each producer. That's why at most 5 requests may be unanswered at a time [[1]](#r1). More in [Idempotent & Transactional Producers](../../log-internals/idempotent-transactional-producers/README.md).

In the first three rows the last cell means the same: **your own work isn't covered.** The sentence speaks about the transport, and the gap between your work and your "done" stays yours.

Four ways, one idea. The hardest one is the red chip: how can a job with hundreds of tasks take one consistent note while it goes on working, and what exactly happens when it crashes at 10:00:17?

# Level 3: Under the hood
The job that adds up gifts, watched by the hundredth of a second. One minute at Mr. Bashir's table is one second here: the bell of ten past ten rings at 10:00:10, and the lemonade tips over at 10:00:17. It's a quiet night hour, so each partition brings only one gift every 0.7 s. A real job would give each town to one adder. Our film has only one fountain, and as at the table Ruben adds up the gifts below 1.00 and Ivy those of 1.00, so that there are two sums to follow.

<a id="ba-17"></a>
## `BA-17` Crash at 10:00:17
<!-- The Red Chip | One consistent note | The way of a barrier through the job, a crash, and the way back, in eleven moments -->
Flink calls the red chip a **barrier**: a small special message that a reader puts into its stream, with the number of the checkpoint on it. Barriers never overtake gifts [[16]](#r16). From reader A to the adders it takes 0.2 s. Line B is fuller, and there it takes 1.5 s.

![Slow motion in eleven steps. Reader A and reader B on the left, the adders Ruben and Ivy in the middle, the envelope and the tray on the right. The barrier leaves both readers, arrives first in line A, two gifts wait, the slips are written, the job crashes and goes back to the envelope](./figures/barrier.svg)
*Figure 10: The state of the job goes back to the envelope, places and sums together. Times, places and slips are printed by [`build/step5.py`](build/step5.py), the sums in between follow from the same gifts.*

| Time | What happens | Ruben | Ivy | Tray |
|---|---|---:|---:|---|
| 10:00:10.00 | Bell 2. Reader A notes offset 4,300, reader B 3,900. Each sends a barrier | | | empty |
| 10:00:10.20 | A's barrier reaches both adders. From now on they leave line A alone | | | empty |
| 10:00:11.25 | Two gifts have come behind A's barrier, A 4,300 (0.20) at 10.55 and A 4,301 (1.00) now. They wait | | | empty |
| 10:00:11.50 | B's barrier is here. Both write their slips, then take the two waiting gifts | 1,549.60 | 2,509.00 | empty |
| 10:00:11.60 | Both slips are safe: **checkpoint 2 is complete**. The sums have already moved on | 1,549.80 | 2,510.00 | empty |
| 10:00:12.65 | Ivy adds Minna's gift, A 4,303. The card goes into the tray | 1,550.00 | 2,513.00 | 1 card |
| 10:00:17.00 | **Crash.** The readers were at 4,310 and 3,910. Two gifts of line B were still on the way | 1,552.60 | 2,517.00 | thrown away |
| 10:00:19.00 | Back. Sums from the slips, readers at 4,300 and 3,900 | 1,549.60 | 2,509.00 | empty |
| 10:00:19.50 | Minna's gift comes again, and the card is written again | 1,550.00 | 2,511.00 | 1 card |
| 10:00:20.00 | Bell 3. The readers note 4,310 and 3,910 | 1,550.90 | 2,512.00 | 1 card |
| 10:00:21.60 | Checkpoint 3 is complete. Its slips say 1,552.80 and 2,518.00. The card is mailed | 1,555.00 | 2,520.00 | mailed |

Three things to look at:

- **The work of 5.5 seconds is gone**, everything that the adders did between their slips of 11.50 and the crash at 17.00. The readers go back even further, to the places of 10.00. Of the 20 gifts that the readers had sent since the bell, 18 were already added. Their 3.00 and 8.00 disappear from the sums, and then they come again.
- **The two gifts that were on the way in line B** at the crash are in no memory any more. Nobody has to look for them. They stand behind offset 3,900, so they're read again.
- **The slips of 11.50 don't contain the state of 11.50.** They contain exactly the gifts in front of offsets 4,300 and 3,900. That's why they fit places that were noted 1.5 s earlier.

The adders don't stand still while their slips are saved. With gigabytes of state that would take minutes. In a real engine a task takes a quick local copy, goes on with its work, and uploads the copy in the background, which Flink's manual calls asynchronous [[16]](#r16). "Complete" means that the last upload has been confirmed. Here that's the 0.1 s from 11.50 to 11.60. More in [Stateful Operators & Checkpoints](../../../data-engineering/stream-processing/stateful-operators-checkpoints/README.md).

After the restart the job reads faster than the gifts come in, here one every 0.1 s in each line, until it has caught up.

<a id="ba-18"></a>
## `BA-18` Why the Adders Wait
<!-- The Red Chip |  | What goes wrong without waiting, and the older idea behind the barrier -->
Ruben leaves Salma's line alone for 1.3 seconds. What if he didn't? Then the gifts A 4,300 and A 4,301 would be in the slips, and the envelope would say "line A: 4,300" beside sums that already hold two gifts more. After a crash both are read again, and count twice:

```text
$ python3 step5.py nowait
...
at the end: Ruben 1,560.90, Ivy 2,533.00, off by +1.20, Minna got 1 card(s)
```

![Two versions of the same envelope. With waiting, the sums end where the places end. Without waiting, the sums hold two gifts of line A that lie behind the place 4,300, and these come again after a crash](./figures/align.svg)
*Figure 11: Without waiting nothing is lost and nothing looks odd. The sums are just ahead of the places by 1.20.*

This is a mode that you can choose, and Flink calls it `AT_LEAST_ONCE` [[16]](#r16). In our quiet hour it costs two gifts per crash. In the peak it's 1.3 s x 231 gifts/s = 301 gifts.

**The general rule** is older than stream engines. In 1985 Chandy and Lamport asked how several computers can take a picture of their common state while they go on working [[17]](#r17). Such a picture is a **consistent cut** if it never shows a message as received that isn't shown as sent. "Sent, but not yet received" is allowed, and then the message belongs to the picture as well, as the content of the wire. They solved it with a marker in each channel. A stream job can do with less: if everybody waits until all barriers are there, nothing in front of the barrier is left on the wires, and the envelope needs no wires [[18]](#r18).

**When waiting hurts.** Suppose the adders can't keep up, and gifts pile up in the lines. The barrier stands at the end of that pile. With 30 s of work in front of it, the checkpoint takes 30 s too, and the job can't save itself just when it's in trouble. Then the older idea helps: since version 1.11 Flink has **unaligned checkpoints**, in which the barrier overtakes the pile, and the overtaken gifts are saved in the envelope [[19]](#r19). The checkpoint is quick again, but larger, and it writes more to the store. Exercise 4 plays it through with ten coins.

<a id="tx-19"></a>
## `TX-19` A Kafka Transaction, Step by Step
<!-- The Tray | Output that waits | Who writes what until messages in several partitions become valid at once -->
The tray is a Kafka transaction. The messages in it aren't hidden somewhere: they're written into the topic at once, each into its partition, and only a mark at the end says whether they count. This is the program from [Kafka's Transactions](#wa-11), as messages between programs:

```mermaid
sequenceDiagram
    autonumber
    participant J as Job
    participant C as Coordinator<br/>(a broker)
    participant P as Output<br/>partitions
    participant O as Offsets topic
    J->>C: InitProducerId, name "cards-0"
    C-->>J: producer 233, epoch 7
    Note over C: lists each partition<br/>before its first<br/>message
    J->>P: messages, marked 233/7
    J->>O: place A = 4,400, marked 233/7
    J->>C: EndTxn: commit
    Note over C: writes "prepare commit"<br/>into its own log
    C-->>J: ok
    C->>P: COMMIT marker
    C->>O: COMMIT marker
    Note over C: writes "complete"
```
*Figure 12: The decision falls with the line "prepare commit". Everything after it is delivery.*

- **The coordinator** is one of the brokers. It keeps a log of its own about the state of each transaction, in the internal topic `__transaction_state`.
- **The list of partitions** stands in that log before the first message lands in one of them. In the old protocol the client asks for it, in the new one the partition's broker does it at the first write [[21]](#r21). So the coordinator knows where markers have to go, also when the job is dead. With the first partition on the list the clock of the timeout starts [[1]](#r1).
- **The epoch** is a number that tells an old program from a new one with the same name ([Epochs](#tx-22)).
- **The line in the coordinator's log is the stroke.** Before it, a crash of the job ends in "abort". After it, the coordinator goes on writing markers until every partition has one, even if the coordinator itself is restarted in between [[4]](#r4). The job gets its "ok" as soon as this line is stored, before the first marker is sent [[36]](#r36).
- **For a moment the partitions differ**: the marker may be in partition 0 already and not yet in partition 1. A reader of both can see half of a transaction for some milliseconds. "All or none" is true for what stays, not for what's visible at one instant.

It's a [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md) with the brokers as participants. The job isn't one of them. It only asks.

<a id="tx-20"></a>
## `TX-20` The COMMIT Marker, Byte by Byte
<!-- The Tray |  | The 78 bytes that make a transaction valid, and what two readers see -->
The marker is an ordinary entry in the partition's log, with an offset of its own. It's a batch with one record in it, a *control batch* [[20]](#r20). This one ends the transaction of producer 233, with a version of the protocol in which each transaction gets a new epoch, so the marker carries 8 [[21]](#r21):

```text
$ python3 marker.py
  0  00 00 00 00 00 00 00 04  baseOffset
  8  00 00 00 42              batchLength
 12  00 00 00 05              partitionLeaderEpoch
 16  02                       magic
 17  6d 3d 9b 4f              crc
 21  00 30                    attributes
 23  00 00 00 00              lastOffsetDelta
 27  00 00 01 a2 c6 64 9a 50  baseTimestamp
 35  00 00 01 a2 c6 64 9a 50  maxTimestamp
 43  00 00 00 00 00 00 00 e9  producerId
 51  00 08                    producerEpoch
 53  ff ff ff ff              baseSequence
 57  00 00 00 01              recordsCount
 61  20 00 00 00              record: length, attributes, deltas
 65  08                       key length
 66  00 00 00 01              key: version 0, type 1 = COMMIT
 70  0c                       value length
 71  00 00 00 00 00 0c        value: version 0, coordinatorEpoch
 77  00                       headers
read_uncommitted: ['Alder 50.10', 'Birch 0.90', 'Cedar 12.40', 'Dale 3.20', 'Elm 7.00']
read_committed: ['Alder 50.10', 'Cedar 12.40'], stops before offset 5
```

*Built by [`marker.py`](marker.py) after the rules of Kafka's 4.4 format, not recorded from a broker.*

![The 78 bytes in rows of 16, each field with its name and value: among them the attributes 00 30, the producer ID 233, the epoch 8, and the key whose last two bytes are 1 for COMMIT](./figures/bytes.svg)
*Figure 13: Four fields matter: whose transaction, which epoch, "this is a control batch", and the type.*

- **`attributes` = 0x0030** has two bits set: 0x10 says "part of a transaction", 0x20 says "control batch". A client library sees the second bit and doesn't hand the record to your program.
- **The key** holds version 0 and type 1. Type 0 would be ABORT [[22]](#r22).
- **`baseSequence` = ff ff ff ff** is -1: a marker has no sequence number.
- **`batchLength` = 0x42 = 66** counts everything after itself: 66 + 12 = 78 bytes.

The last two lines of the output are two readers of the same small log of eight entries. At offsets 1 and 3 stand a message and its ABORT, at 0, 2 and 4 two messages and their COMMIT. The reader with `read_uncommitted` gets all five messages, the canceled one too. The one with `read_committed` gets two.

A marker also uses up an offset. So in a topic with transactions the offsets that your program sees have holes, and "last offset minus first offset" is no longer the number of messages.

<a id="tx-21"></a>
## `TX-21` Last Stable Offset
<!-- The Tray |  | Why one open transaction holds up everybody, and what readers see over a crash -->
Look at "Elm 7.00" in that output, at offset 6. Its transaction is committed, the marker stands at 7, and still the `read_committed` reader doesn't get it. The message "Dale 3.20" at offset 5 belongs to a transaction that's still open, and a reader gets messages in the order of their offsets. So it stops before 5. That border is the **last stable offset**: the first message of the oldest open transaction.

![A log of eight entries. Offsets 0 to 4 are finished. At 5 lies a message of an open transaction. The committed message at 6 and its marker at 7 lie behind it and must wait](./figures/lso.svg)
*Figure 14: One forgotten transaction stops all careful readers of the partition, also for the messages of others.*

That's why the broker limits how long a transaction may stay open. And it's why results wait: with a checkpoint every 10 s, a gift becomes visible 1.6 to 11.6 s after it was thrown in, 6.6 s in the mean. The first number is the time that a checkpoint takes, the second one adds a full interval.

![Three curves over 40 seconds. The gifts thrown in rise evenly. What a read_uncommitted reader has received stops at the crash at 17 s, rises steeply after the restart, and stays 3,241 above the truth. What a read_committed reader has received climbs in stairs and never goes above it](./figures/visible.svg)
*Figure 15: The crash gives the careless reader 3,241 results too many, for good. The careful one only sees a lower step. Computed by [`visible.py`](visible.py) for the peak.*

By hand: the job had worked for 7 s since the last places, 7 x 463 = 3,241. These results already stood in the topic, marked as part of a transaction that never got its COMMIT. After the restart they were written again.

<a id="tx-22"></a>
## `TX-22` Epochs Against the Old Copy
<!-- The Tray |  | How a program that was only slow is kept from writing after its successor -->
The program that seems to be dead is often only slow: a long pause, a network that's gone for a minute. Its successor has started, and then the old one wakes up with a full row in its memory. Such a program is called a **zombie**. In step 4 of [Build Your Own](#by-32) Ruben is the zombie and Ivy the successor:

```text
$ python3 step4.py
no guard   Ivy saves        Ruben saves        book at 4,400, off by +51.00
place      Ivy saves        Ruben is refused   book at 4,400, off by +0.00
epoch      Ivy saves        Ruben is refused   book at 4,400, off by +0.00

no guard   Ruben saves      Ivy saves          book at 4,400, off by +51.00
place      Ruben saves      Ivy is refused     book at 4,400, off by +0.00
epoch      Ruben is refused Ivy saves          book at 4,400, off by +0.00
```

Without a guard, row 44 counts twice. Both guards save the sum, but look at the last block, in which Ruben wakes up *before* Ivy's first save. The guard on the place lets him through and throws Ivy out. The sum is right, and the wrong one goes on working. The **epoch** is a number that grows with each new start, and only the owner of the highest one may write. It decides who, not only what.

Kafka does both:

- **Same name, higher epoch.** Whoever calls `initTransactions()` with the `transactional.id` "cards-0" gets the next epoch, and requests with an older one are refused from then on. The old program gets an error at its next write, and must end.
- **Same group, newer membership.** If partitions move between running programs, their producers have different names, and no epoch helps. That's why `sendOffsetsToTransaction` takes `consumer.groupMetadata()`: the broker refuses places from a member that's no longer on the current list [[23]](#r23). More on these lists in [Consumer Groups](../../messaging-models/consumer-groups/README.md).

So the name must be stable for the same piece of work and unique among different ones. A random name for each start locks nobody out. Two different jobs with the same name lock each other out, again and again.

It's the same idea as the [fencing token](../../coordination-services/distributed-locks-fencing-tokens/README.md) of a lock.

<a id="tx-23"></a>
## `TX-23` The Tray in Two Phases
<!-- The Tray |  | How a checkpoint and an outside system decide together -->
The checkpoint is saved by the engine, the transaction by the broker. That's two systems again, and so there's a gap again. A sink closes it with two phases, and the checkpoint is the decision between them:

1. **With the barrier: prepare.** The sink sends everything in its tray to the broker, waits until it's stored, and writes *the name of the transaction* on its slip. For the gifts behind the barrier it opens a new transaction.
2. **Checkpoint complete: decide.** Now the envelope says that this transaction must be committed.
3. **Afterwards: commit.** The coordinator tells all sinks, and they commit.

| Crash | What the restarted job finds | What it does |
|---|---|---|
| before "complete" | an older envelope, and a transaction that no envelope knows | cancel it. The gifts are read again |
| between "complete" and "commit" | an envelope with the name of an open transaction | commit it now. The gifts are **not** read again |
| after "commit" | the same envelope, the transaction is already finished | commit it once more. The broker says yes to the second time |

The middle row is the reason for all the trouble: the places have already moved on, so nobody will ever make these results again. The open transaction in the broker is their only copy. That's why a sink of this kind needs a system in which a prepared transaction survives the death of its client, and in which a second commit does no harm. PostgreSQL can do it with [`PREPARE TRANSACTION`](../../transaction-protocols/two-phase-commit/README.md#us-10), if somebody has switched that on: from then on the transaction doesn't belong to the connection any more, and its state lies on the disk [[35]](#r35). A second `COMMIT PREPARED` answers there that the name "does not exist", and the sink has to read that as "already done". An ordinary open transaction can't do it. It's gone as soon as the client is.

**Kafka stands in between.** The transaction does live on in the broker. But the official client can't come back to it: after a restart, `initTransactions()` cancels what was left open [[5]](#r5). Flink's sink therefore uses a producer of its own that reaches into the private fields of the official one, puts the old producer number and epoch back in [[34]](#r34), and then sends the commit [[24]](#r24). Don't build this yourself. KIP-939 is Kafka's plan for an official way [[26]](#r26).

<a id="tx-24"></a>
## `TX-24` Expired Transaction
<!-- The Tray |  | The fault that needs a long night: a job that was down for longer than its tray lived -->
Now put that middle row together with the limit from [Last Stable Offset](#tx-21). The broker cancels a transaction that has been open for too long. It can't know that an envelope somewhere has promised to commit it.

![A time line of one night. The checkpoint is complete at 02:00:00, the job dies before the commit, the broker cancels the transaction at 02:15, and the job comes back at 02:20 and asks for a commit that's no longer possible](./figures/expired.svg)
*Figure 16: Both sides follow their rules, and row 43 is in nobody's hands.*

```text
$ python3 break2.py
down for 10 min, goes on                200 results visible, 200 are right. Sum off by +0.00
down for 20 min, goes on                100 results visible, 200 are right. Sum off by -50.30
20 min, writes row 43 again             200 results visible, 200 are right. Sum off by +0.00
the same, and a second crash            300 results visible, 200 are right. Sum off by +50.30
notes the new tray first, second crash  200 results visible, 200 are right. Sum off by +0.00
```

In the second line 100 results are missing, and the job runs on in good health. (The last three lines try to repair it, see [Break It](#by-33).) This isn't only a toy's behavior. Flink's Kafka sink, version 5.1.0, writes "Unable to commit transaction" into its log in this case, as an error or only as a warning, and marks the commit as failed for a known reason [[24]](#r24). And of that mark Flink 2.4 says that it "only logs the error, discards the comittable and continues" [[25]](#r25).

**How likely is it?** It takes one thing: more time than the timeout between the sink's first write into a tray and a successful commit. There are two ways to get there. A job crashes and stays down. Then the crash must have fallen between "complete" and "commit". If we set 0.1 s of every 10 for that, it's 1 crash in 100, and of those only the ones after which the job stays down for longer than the timeout. (The 0.1 s is chosen, not measured. Measure it in your own job.) Or nothing crashes at all: the job runs, but the *broker* is in trouble, and the sink tries its commits again and again until the time is up. A checkpoint that hangs for 15 minutes after the sink has prepared does the same. What's lost is at least one interval, in the peak 4,630 results.

**What helps:**

- **Make the timeout longer than your longest night.** Raise `transaction.max.timeout.ms` at the broker, 15 minutes by default, and `transaction.timeout.ms` in the sink. Flink's manual asks for more than the longest checkpoint plus the longest restart [[8]](#r8). The price: a transaction that's really forgotten now holds up all careful readers for that long.
- **Raise an alarm on every "Unable to commit transaction"**, warnings included. After a timeout Flink's manual expects a `ProducerFencedException` with it [[8]](#r8). Right after a restart such a warning can also be harmless, so compare what went in with what came out. A second alarm belongs on every job that's been down, and on every checkpoint that's been running, for half the timeout.
- **Results that carry the whole sum** ("Alder has 2,150.10") heal with the next one. Results that carry a difference ("50.10 more for Alder") leave a hole forever.
- **Know the way back**: start from an *older* checkpoint, if you keep some. Then the lost rows are made again, but also rows that were already committed, so the readers get repeats. The recount decides which is worse.

Kafka 4.4 has a setting for programs that decide elsewhere, `transaction.two.phase.commit.enable`. A transaction of such a producer never expires [[1]](#r1)[[26]](#r26). It's off by default, at the producer and at the broker [[2]](#r2), and both have to turn it on. Then a forgotten transaction needs a person. The other half of the plan is still missing: the documented `KafkaProducer` of 4.4 has no method with which a restarted program could take up its prepared transaction again [[5]](#r5).

<a id="li-25"></a>
## `LI-25` Where the Stroke Ends
<!-- The Limits | What no checkpoint covers | Mails, payments, copies before the job and after it, and the best that's left -->
Draw a line around everything that goes back together after a crash. Inside, repeats don't matter. Whatever crosses the line may happen twice.

![A border around the source's places, the state, the checkpoint and the tray. Outside lie the sender with its own repeats, a mail, a payment at a partner, a second cluster and a reader with read_uncommitted](./figures/border.svg)
*Figure 17: Before you believe in "exactly once", draw this line for your own system, and count the arrows that cross it.*

```text
$ python3 step5.py direct
...
at the end: Ruben 1,560.70, Ivy 2,532.00, off by +0.00, Minna got 2 card(s)
```

The same job, with the same right sums, but Ivy's card goes out as soon as it's written. The engine did nothing wrong. A call to a partner inside your own function isn't something that it can take back. Dataflow's manual says it openly: a message may run through your code several times, and side effects aren't covered [[13]](#r13).

| Effect outside | The best that's left |
|---|---|
| a payment at a provider | send a number that follows from the gift ("gift-4303"), and the provider keeps it from happening twice: an [idempotency key](../../../apis-backend/correctness-patterns/idempotency/README.md) |
| a row in somebody else's database | a unique name in that row |
| a mail | write it into the tray as a message, and let one small service send it. A second mail is still possible if that service dies between sending and noting |
| something that must never happen twice, and may be missing | note first, then act: at most once, and a list of the doubtful cases for a person |

**Copies before the job.** A phone sends "gift 0.50" and gets no answer, because the train goes into a tunnel. It sends again. The topic now holds two messages, and the job counts both, exactly once each. The promise begins at the first offset, not at the finger of the giver. So the phone has to make up a name for the gift *before* the first attempt and send the same name again, and somebody has to remember names ([Names on the Messages](#wa-09)). A name that the server gives on arrival comes too late: it gives two.

**Copies after the job.** Many companies copy their topics into a second cluster. The copying program is itself a reader and a writer, with a crash in between. Kafka's own copier, MirrorMaker, can do it exactly once when it runs as its own cluster, since version 3.5.0, but only if somebody turns on `exactly.once.source.support`, and only if the source is read with `read_committed` [[27]](#r27). One more trap stays: the same message has another offset in the second cluster. A place that was saved for the first one means nothing there. If your job moves over, it needs translated places, and a translation is careful, so some messages come again.

<a id="li-26"></a>
## `LI-26` Code That Answers Differently
<!-- The Limits |  | Why a replay needs the same answer twice, and what the clock does to it -->
Going back only works if counting again gives the same result. A row of coins does. A program that asks the clock, rolls dice, or looks up today's exchange rate doesn't.

```text
$ python3 break1.py
the clock on the wall
   minute 70: no crash  30.50   crash  30.50
   minute 71: no crash  29.50   crash  19.80   -9.70
   minute 72: no crash  27.50   crash   0.00   -27.50
   minute 73: no crash  34.30   crash  71.40   +37.10
   minute 74: no crash  29.70   crash  29.70
   minute 75: no crash   0.00   crash   0.10   +0.10
   together:  no crash 151.50   crash 151.50
the time on the coin
   minute 70: no crash  30.50   crash  30.50
   minute 71: no crash  29.50   crash  29.50
   minute 72: no crash  27.50   crash  27.50
   minute 73: no crash  34.30   crash  34.30
   minute 74: no crash  29.70   crash  29.70
   together:  no crash 151.50   crash 151.50
```

The job adds up gifts per minute, crashes, and needs 20 seconds to come back. Every gift counts once, and the totals agree. But in the first version the program asks its own clock which minute it is. Minute 72 gets nothing. The job had counted its gifts, but only in memory, and the last note was from coin 4,300. When it counts them again, its clock already says minute 73. So minute 73 gets them all, and minute 71 loses its last 9.70 as well. In the second version the time stands on the gift, and the crash leaves no trace. That's [Event Time vs Processing Time](../../../data-engineering/stream-processing/event-time-vs-processing-time/README.md), seen from the side of crashes.

How bad it is depends on what has already left the house:

- **Nothing has left**, all results were in the tray: then only the second answer exists. It's *an* answer, but not the one from before.
- **The first answer is outside**: now there are two that contradict each other, and a file that was to be overwritten with itself changes its content.

Where a random or outside value is needed, get it once and save it in the state, or make it from the message: a name from a hash of the gift, the rate that was valid at the gift's time.

<a id="me-27"></a>
## `ME-27` Killed at Random
<!-- Measured | A thousand crashes | How often four designs are wrong, with real kills and with simulated ones -->
A promise about crashes is tested with crashes. First a real program. It counts gifts, saves after every ten, and gets a `SIGKILL` at a random moment, the signal that a program can't refuse. Then another copy finishes the work.

```text
$ python3 kills.py
place, then sum    150 kills   too few:  15   too many:   0   off by -10 to +0 gifts
sum, then place    150 kills   too few:   0   too many:  20   off by +0 to +10 gifts
names, then place  150 kills   too few:   0   too many:   0   off by +0 to +0 gifts
one transaction    150 kills   too few:   0   too many:   0   off by +0 to +0 gifts
```

*Python 3 and SQLite on an Apple M1 Max. Work 0.1 ms per gift, both saves without waiting for the drive.*

The two designs with a gap are wrong in 15 and 20 of 150 kills, about 1 in 9, because the gap is short beside the work. (The share depends on the moment: when we repeated it on a busy computer, the first design was wrong in 23 and in 35 of 150.) With 5 crashes in a test there's a fair chance to see nothing at all (8/9 to the power of 5 = 55 %). And if a run is wrong, it's wrong by exactly one row of ten.

Then the whole job with barriers, tray and card, in step 6 of [Build Your Own](#by-32), 1,000 simulated crashes for each design:

```text
$ python3 step6.py
chips are waited for  cards in the tray  wrong sums:   0, up to +0.00   two cards:   0   no card: 0
chips are waited for  cards at once      wrong sums:   0, up to +0.00   two cards: 317   no card: 0
nobody waits          cards in the tray  wrong sums: 699, up to +1.20   two cards:   0   no card: 0
nobody waits          cards at once      wrong sums: 699, up to +1.20   two cards: 317   no card: 0
```

A crash almost anywhere after the first complete checkpoint makes the sums wrong if nobody waits. The two cards need a crash after Minna's card and before the next complete checkpoint: from 12.65 to 21.60 are 8.95 of the 27 seconds in which the crash can come, so about 33 %. The run says 317 of 1,000.

What such a test can't show: the design with two phases against a real broker, and the gap between "complete" and "commit". In this program both are the same instant.

<a id="me-28"></a>
## `ME-28` Recount
<!-- Measured |  | Why the careful also check, and a method that's older than computers -->
Exactly-once protects against crashes. It doesn't protect against a wrong setting, a bug in the adder, or a transaction that expired. So people who bill with their numbers count a second time, in another way.

![A photograph from 1897. A man in a vest pours metal discs out of a pan beside a large pair of scales. On the left stand stacked drawers full of discs, and a board on the wall lists dollars coined per month](./figures/mint.jpg)
*Figure 18: "Weighing and counting", the coiner's department of the U.S. Mint in New Orleans, 1897. The weight of a bag checks the count, and it makes other mistakes than a counter does. Photo: E.S. Gardner, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Weighing_and_Counting_-_Coiners_Dept_New_Orleans_Mint_1897.jpg). Scaled down.*

For the job `sums` that's three checks, from cheap to dear:

1. **Every minute: in against out.** Messages read, minus messages thrown away as repeats, equals messages counted. Off by exactly one interval means a lost or repeated tray.
2. **Every hour: the age of the oldest open transaction**, and the number of failed commits. Both should be small.
3. **Every night: count again from the start.** Read the day's gifts from the topic or its archive, throw away repeated names, add up per town, and compare. This run isn't in a hurry, so its code can be simple, and it shouldn't share code with the fast job, or it repeats its bugs.

What the third check can't see is a gift that never reached the topic. Only the phone company's bill knows that one. More in [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md).

<a id="rc-29"></a>
## `RC-29` Jepsen on Kafka, 2024
<!-- Real Cases | It happened | A late "commit" that cut somebody else's transaction in two -->
**What people saw.** Jepsen is Kyle Kingsbury's project that tests whether databases keep their promises, by breaking the computers under them. In 2024 the company Buf paid for a test of Bufstream 0.1, a system that speaks Kafka's language. The test wrote numbers in transactions while computers were paused and networks cut, and it canceled some transactions on purpose. One of these had written 424, 926 and 927. Fifteen reads saw the 424, although the transaction was canceled. Nobody ever saw the other two [[28]](#r28).

**What happened inside.** A client had sent "commit" for a transaction and got no quick answer. The library quietly sent a second "commit" to another computer, which said yes. The client went on, finished a second transaction, and began a third. It had just written 424 when the *first* "commit" arrived, late, and committed whatever was open.

```mermaid
sequenceDiagram
    autonumber
    participant J as Client<br/>(producer 233)
    participant N3 as Node n3
    participant N4 as Node n4
    J-)N3: commit (transaction 1), delayed
    J->>N4: commit (transaction 1), again
    N4-->>J: ok
    Note over J,N4: transaction 2 begins and is aborted
    J->>N3: transaction 3: write 424
    Note over N3: the late commit<br/>arrives now
    Note over N3: 424 is committed
    J->>N3: write 926 and 927
    J->>N3: abort
    Note over N3: only 926 and 927<br/>are canceled
```
*Figure 19: One transaction, cut in two. The report calls it a torn transaction.*

**The cause.** A line that was missing in the protocol. "Commit" said who sent it, but not *which transaction* it meant. The report calls this a fundamental flaw in Kafka's protocol, and saw canceled writes and torn transactions with Kafka itself as well, when processes were paused [[28]](#r28).

**What was changed.** Kafka already had a plan against forgotten transactions, KIP-890. With it the epoch grows with *every transaction*, not only with every new program, and a late "commit" carries an old number and is refused [[21]](#r21). It's part of Kafka since version 4.0, if the cluster has `transaction.version=2` and the client is a 4.0 or newer [[29]](#r29). The ticket for this fault, KAFKA-17754, was marked as fixed on August 12, 2026 [[30]](#r30). An older client still speaks the old protocol, also with a new broker.

**A second finding is still open.** After an abort, the consumer doesn't go back by itself. In a test without any faults, 17,048 of 19,269 pairs of transactions simply went on after the canceled messages, and so these were never handled. The ticket, KAFKA-17582, was open when we looked in December 2026 [[31]](#r31). That's the reason why the program in [Kafka's Transactions](#wa-11) ends itself instead of calling `abortTransaction()`.

**At the fountain**: the bell for the first envelope rang an hour late, and Mr. Bashir closed the envelope that happened to be open. Since then each bell says the number of its envelope.

<a id="rc-30"></a>
## `RC-30` Uber's Ad Events, 2021
<!-- Real Cases |  | Three methods in one chain, because each covers what the others don't -->
**What they needed.** Uber had begun to show ads in its food app. Advertisers pay for what is counted, so a click that counts twice is money taken wrongly, and Uber wrote that it can't afford to overcount [[32]](#r32).

**How it's built.** Raw events come from the phones into Kafka. A Flink job cleans them, throws away repeats, and adds up clicks per ad and minute. Its results go to another Kafka topic, and from there to the service that watches the budgets, to a table for analysis and to an archive.

```mermaid
flowchart TB
    P["Phones"] --> K1["Kafka: raw events"]
    K1 --> F["Flink job: remembers event names,<br/>adds up per minute"]
    F -->|"transaction, committed with<br/>the checkpoint every 2 minutes"| K2["Kafka: results with an ID"]
    K2 -->|"read_committed"| B["Budget service:<br/>ID as key"]
    K2 -->|"read_committed"| U["Load job"]
    U --> PI["Pinot:<br/>overwrites by ID"]
    U --> H["Hive: removes<br/>repeated IDs"]
```
*Figure 20: The tray in the middle, names before it, and names after it.*

**The decision** is that none of the methods is trusted alone:

- Copies among the raw events: the job remembers the events that it has seen, in its state. The post adds that this also stops some kinds of fraud.
- The job's own crash: checkpoint and transaction together, every 2 minutes, and all readers of the results use `read_committed`.
- Everything behind the topic: each result carries an ID. The budget service uses it as its key, Pinot overwrites a row with the same ID, and in Hive it serves to remove repeats.

**A detail worth a second look.** The ID is *random*, made anew by the job. After a crash the same minute would get a different one, and the systems behind it would take the two for different results. It works because the first one never became visible: its transaction was canceled. A random ID is safe only behind a tray.

**What it costs.** A minute's results wait for the end of the minute and then for the next checkpoint, up to 2 minutes more. The post calls the whole "near real-time". It doesn't say how many repeats were caught.

**At the fountain**: Salma sorts out coins that were thrown in twice, the cards wait in the tray, and each card has a number for Minna.

<a id="rc-31"></a>
## `RC-31` Google's Photon, 2013
<!-- Real Cases |  | A system for billing that would rather miss a click for hours than count it twice -->
**What they needed.** Photon joins two streams: searches and clicks on ads. The joined list is used for bills, so a click must never be in it twice, and a click that's missing costs Google the money. The paper asks for 99.9999 % of the events within a few seconds and for 100 % within a few hours [[33]](#r33). That's an unusually open description: *at most once* at every moment, *exactly once* in the end.

**What happens inside.** The same work runs in several data centers, so each click is handled several times on purpose. Before a worker writes a result, it enters the click's name in a common register, which is kept in several places at once with [Paxos](../../consensus/paxos-multi-paxos/README.md). If the name is there already, the worker drops its result. That's "place first, then sum": a crash after the entry and before the output loses the click.

**What went wrong early on.** In a test installation a noticeable number of clicks was missing. The register had entered the name, but its answer got lost or came too late. The worker asked again, was told "this name is taken", and dropped the click. It had been stopped by its own entry.

```mermaid
sequenceDiagram
    autonumber
    participant W as Worker
    participant R as Register of names
    participant O as Output
    W->>R: enter click 7
    Note over R: click 7 is entered
    R--xW: the "ok" gets lost
    W->>R: enter click 7, again
    alt before the change
        R-->>W: taken
        Note over W: drops the click
    else after it
        R-->>W: taken, by you
        W->>O: click 7
    end
```
*Figure 21: The worker is stopped by its own entry. Once the entry says who made it, the second attempt goes through. Drawn after the paper's description.*

**What was changed.** Each entry now also says *who* made it: the worker's address, its process and a time. If the same worker asks again, it's told to go on. The paper says that this reduced the missing clicks by two orders of magnitude, so to about a hundredth. For the rest, a second program looks for names that are in the register and not in the output. It reads who made the entry, and only if that worker has crashed or been restarted does it take the name out and send the click through once more [[33]](#r33). As long as the worker lives, it may still be about to write. Names are deleted after N days, and events that come even later are thrown away, because nobody could tell any more whether they're repeats.

**At the fountain**: Ivy ticks off Minna's coin before she writes the card. If she finds the tick after a phone call, she looks at whose handwriting it is. And at night somebody compares the ticks with the cards.

# Build your own
A counting table in six steps, with Python 3.9 or newer and nothing else. Make an empty folder and save the programs there as `step1.py`, `step2.py` and so on, or copy the page's folder `build/`. They have to lie side by side, because each step uses the coins from `step1.py`. The line with the `$` is the command to type.

<a id="by-32"></a>
## `BY-32` From Two Notes to a Red Chip
<!-- Build Your Own | Hands on | Six steps from a wrong sum to a job that survives 1,000 crashes -->
**Step 1: two notes.** The coins are made by a random generator with a fixed seed, so that you get the same ones as Ruben. The "disk" is a small dictionary, and the crash is a `return` between the two notes.

```python
# Step 1: a table full of coins, a sum and a place. The phone rings between the two notes.
import random

coins = random.Random(108797).choices([10, 20, 50, 100], [25, 20, 25, 30], k=10_000)    # in cents

def count(disk, order, phone=None):
    total, place = disk["sum"], disk["place"]        # after a crash, the disk is all that's left
    while place < len(coins):
        total += coins[place]
        place += 1
        for name in order:                           # two notes, one after the other
            disk[name] = total if name == "sum" else place
            if place == phone and name == order[0]:
                return                               # the crash: the second note is never written

def money(cents):
    return f"{cents / 100:,.2f}"

if __name__ == "__main__":
    for order in (["sum", "place"], ["place", "sum"]):
        disk = {"sum": 0, "place": 0}
        count(disk, order, phone=4310)
        print(f"{order[0]} first. Crash, and the disk says: {disk['place']:,} coins, {money(disk['sum'])}")
        count(disk, order)
        off = disk["sum"] - sum(coins)
        print(f"   at the end {money(disk['sum'])}, right is {money(sum(coins))}: off by {off / 100:+.2f}")
```
```text
$ python3 step1.py
sum first. Crash, and the disk says: 4,309 coins, 2,155.40
   at the end 4,930.40, right is 4,929.40: off by +1.00
place first. Crash, and the disk says: 4,310 coins, 2,154.40
   at the end 4,928.40, right is 4,929.40: off by -1.00
```

That's the [scene from Level 1](#id-02): 1.00 too much or 1.00 too little, the value of coin 4,310.

**Step 2: one stroke.** Now the disk is a real database file. Sum and place stand in one row and are saved in one transaction, after every hundredth coin. New is also the first line of `count`: it asks the book before it does anything.

```python
# Step 2: sum and place in one row, saved in one transaction after every hundredth coin.
import os, sqlite3, sys, tempfile
from step1 import coins, money

def open_book(path):
    db = sqlite3.connect(path, isolation_level=None)             # we say BEGIN and COMMIT ourselves
    db.execute("CREATE TABLE IF NOT EXISTS book (id INTEGER PRIMARY KEY, place INTEGER, total INTEGER)")
    db.execute("INSERT OR IGNORE INTO book VALUES (1, 0, 0)")
    return db

def count(db, every=100, crash=None):
    place, total = db.execute("SELECT place, total FROM book").fetchone()    # first of all: where was I?
    began = place
    while place < len(coins):
        for coin in coins[place:place + every]:
            total += coin
            place += 1
            if place == crash:
                db.close()                                       # total and place in memory are gone
                return began, place
        db.execute("BEGIN")
        db.execute("UPDATE book SET place = ?, total = ?", (place, total))
        db.execute("COMMIT")                                     # both numbers, or none
    return began, place

if __name__ == "__main__":
    every, crash = (int(a) for a in sys.argv[1:3]) if len(sys.argv) > 2 else (100, 4310)
    if every < 1 or not 1 <= crash <= len(coins):
        sys.exit("every must be 1 or more, crash a coin between 1 and 10,000")
    with tempfile.TemporaryDirectory() as folder:
        path = os.path.join(folder, "book.db")
        count(open_book(path), every, crash)
        db = open_book(path)
        place, total = db.execute("SELECT place, total FROM book").fetchone()
        print(f"crash at coin {crash:,}. The book says: {place:,} coins, {money(total)}")
        count(db, every)
        place, total = db.execute("SELECT place, total FROM book").fetchone()
        print(f"counted again: {crash - (crash - 1) // every * every} coins")
        print(f"at the end {money(total)}, right is {money(sum(coins))}")
        assert total == sum(coins)
```
```text
$ python3 step2.py
crash at coin 4,310. The book says: 4,300 coins, 2,150.10
counted again: 10 coins
at the end 4,929.40, right is 4,929.40
```

**Step 3: names.** The sender puts gift 2,500 into the list three times. The place can't help, because each copy has its own.

```python
# Step 3: the sender repeats itself. The names of the gifts are kept in the same transaction.
import sqlite3
from step1 import coins, money

gifts = [(f"gift-{n}", cents) for n, cents in enumerate(coins)]
log = gifts[:2501] + [gifts[2500]] + gifts[2501:9000] + [gifts[2500]] + gifts[9000:]    # gift-2500 lies there three times

def count(keep):
    """keep: for how many places a name is remembered. 0: no names at all."""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE book (place INTEGER, total INTEGER)")
    db.execute("INSERT INTO book VALUES (0, 0)")
    db.execute("CREATE TABLE seen (name TEXT PRIMARY KEY, place INTEGER)")
    for start in range(0, len(log), 100):
        row = log[start:start + 100]
        db.execute("BEGIN")
        for place, (name, cents) in enumerate(row, start):
            new = db.execute("INSERT INTO seen VALUES (?, ?) ON CONFLICT DO NOTHING", (name, place)).rowcount if keep else 1
            if new:
                db.execute("UPDATE book SET total = total + ?", (cents,))
        db.execute("DELETE FROM seen WHERE place < ?", (start + len(row) - keep,))
        db.execute("UPDATE book SET place = ?", (start + len(row),))
        db.execute("COMMIT")                         # names, sum and place: one stroke
    return db.execute("SELECT total FROM book").fetchone()[0], db.execute("SELECT count(*) FROM seen").fetchone()[0]

if __name__ == "__main__":
    print(f"gift-2500 is worth {money(coins[2500])}. It stands at places 2,500, 2,501 and 9,001")
    for keep in (0, 1_000, len(log)):
        total, names = count(keep)
        print(f"names kept for {keep:6,} places: {names:6,} names at the end, sum off by {(total - sum(coins)) / 100:+.2f}")
    assert count(len(log))[0] == sum(coins)
```
```text
$ python3 step3.py
gift-2500 is worth 0.10. It stands at places 2,500, 2,501 and 9,001
names kept for      0 places:      0 names at the end, sum off by +0.20
names kept for  1,000 places:  1,000 names at the end, sum off by +0.10
names kept for 10,002 places: 10,000 names at the end, sum off by +0.00
```

No names: both copies count, 0.20 too much. A memory of 1,000 places catches the neighbor and misses the late one. Look at the line with `DELETE`: it belongs into the same transaction, or a crash could forget a name too early.

**Step 4: the zombie.** Ruben has row 44 in his head when the phone rings. Ivy takes over. `GUARDS` holds the three versions of one `UPDATE`.

```python
# Step 4: Ruben is only slow, not gone. Ivy has taken over, and then he comes back with his row.
import sqlite3
from step1 import coins, money

GUARDS = {"no guard": "", "place": " AND place = :began", "epoch": " AND epoch = :epoch"}

class Counter:
    def __init__(self, db, name):
        self.db, self.name = db, name
        db.execute("UPDATE book SET epoch = epoch + 1")          # whoever starts gets the next number
        self.place, self.epoch = db.execute("SELECT place, epoch FROM book").fetchone()

    def add_row(self):                                           # a hundred coins, in memory only
        self.part = sum(coins[self.place:self.place + 100])

    def save(self, guard):
        done = self.db.execute("UPDATE book SET total = total + :part, place = :next WHERE 1 = 1" + GUARDS[guard],
                               {"part": self.part, "next": self.place + 100, "began": self.place, "epoch": self.epoch}).rowcount
        self.place += 100 if done else 0
        return f"{self.name} {'saves' if done else 'is refused'}"

def play(guard, ivy_saves_first):
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE book (place INTEGER, total INTEGER, epoch INTEGER)")
    db.execute("INSERT INTO book VALUES (4300, ?, 0)", (sum(coins[:4300]),))
    ruben = Counter(db, "Ruben")
    ruben.add_row()                                              # row 44 is in his head, and the phone rings
    ivy = Counter(db, "Ivy")
    ivy.add_row()
    story = [w.save(guard) for w in ((ivy, ruben) if ivy_saves_first else (ruben, ivy))]
    place, total = db.execute("SELECT place, total FROM book").fetchone()
    return story, place, total - sum(coins[:place])

if __name__ == "__main__":
    for ivy_first in (True, False):
        for guard in GUARDS:
            story, place, off = play(guard, ivy_first)
            print(f"{guard:9}  {story[0]:16} {story[1]:18} book at {place:,}, off by {off / 100:+.2f}")
            assert off == 0 or guard == "no guard"
        print()
```

```text
$ python3 step4.py
no guard   Ivy saves        Ruben saves        book at 4,400, off by +51.00
place      Ivy saves        Ruben is refused   book at 4,400, off by +0.00
epoch      Ivy saves        Ruben is refused   book at 4,400, off by +0.00

no guard   Ruben saves      Ivy saves          book at 4,400, off by +51.00
place      Ruben saves      Ivy is refused     book at 4,400, off by +0.00
epoch      Ruben is refused Ivy saves          book at 4,400, off by +0.00
```

New is the number `epoch`. In the last block only the epoch stops Ruben: the guard on the place lets him through and refuses Ivy.

**Step 5: the red chip.** Two lines, two adders, a tray, a crash. The program is a small simulation: a list of events, sorted by time, and each event can put new ones into it. `life` counts the restarts, so that whatever was on its way before the crash is ignored. Read the loop at the end first, one event at a time:

| Event | What it does | What it puts into the list |
|---|---|---|
| `read` | a reader takes the next gift | `coin`, after the way of its line, and the next `read` |
| `coin` | an adder adds it, or lets it wait behind a chip | nothing |
| `bell` | both places are noted | a `chip` in each line |
| `chip` | the second one makes an adder write its slip | `full`, 0.1 s after the last slip |
| `full` | this envelope is now the one to go back to, and its cards are mailed | nothing |
| `crash` | everything in memory is gone | `back`, 2 s later |
| `back` | places and sums come out of the envelope | `read` for both lines |

```python
# Step 5: two lines, two adders, a chip in the line, and a crash at 10:00:17.
import heapq, itertools, random, sys
from step1 import coins, money

LINES = {"A": coins, "B": random.Random(5).choices([10, 20, 50, 100], [25, 20, 25, 30], k=10_000)}
WAY = {"A": 0.2, "B": 1.5}                       # seconds from the reader to the adders. B's way is longer
FROM = {"A": 4290, "B": 3890}                    # here the film begins
TO = {"A": 4330, "B": 3930}                      # and here the lines end
CARD = ("A", 4303)                               # Minna's coin: somebody wants to thank her
STORE = 0.1                                      # seconds until a slip is safe

def adder_of(cents):
    return "Ivy" if cents == 100 else "Ruben"

def right_sum(adder, places):
    return sum(c for line, end in places.items() for c in LINES[line][:end] if adder_of(c) == adder)

START = {a: right_sum(a, FROM) for a in ("Ruben", "Ivy")}
RIGHT = sum(right_sum(a, TO) for a in START)

def play(wait=True, tray=True, crash=17.0, tell=None):
    events, order, life = [], itertools.count(), 0
    def at(t, what, *args):
        heapq.heappush(events, (round(t, 2), next(order), life, what, args))
    def say(t, text):
        if tell is not None:
            tell.append((t, text))
    def due(line):                               # one coin every 0.7 s, the first after the bell at 10.35
        return 10.35 + 0.7 * (place[line] - FROM[line] - 10)
    def start(t, note):
        """Everything that is in memory comes from the last complete envelope."""
        nonlocal place, total, chips, held, cards
        place, total = dict(note["place"]), dict(note["total"])
        chips, held, cards = {"Ruben": set(), "Ivy": set()}, {"Ruben": [], "Ivy": []}, []
        for line in LINES:
            at(max(t, due(line)), "read", line)
    def add(t, adder, line, n):
        cents = LINES[line][n]
        total[adder] += cents
        if (line, n) == CARD:
            say(t, f"Ivy adds Minna's coin, {line} {n:,}")
            (cards if tray else mailed).append((t, "Minna"))

    place = total = chips = held = cards = None
    mailed, slips, full = [], {}, {"place": FROM, "total": START, "cards": []}
    start(0, full)
    for t in (10.0, 20.0, 30.0):
        at(t, "bell", round(t / 10) + 1)
    if crash:
        at(crash, "crash")
    while events:
        t, _, born, what, args = heapq.heappop(events)
        if born != life and what not in ("bell", "back"):
            continue                             # it was on its way when the crash came
        if what == "read":
            line, = args
            if place[line] < TO[line]:
                at(t + WAY[line], "coin", line, place[line])
                place[line] += 1
                at(max(t + 0.1, due(line)), "read", line)
        elif what == "coin":
            line, n = args
            adder = adder_of(LINES[line][n])
            if wait and line in chips[adder]:    # its chip has come, the other one hasn't
                held[adder].append((line, n))
                say(t, f"{adder} lets {line} {n:,} ({money(LINES[line][n])}) wait")
            else:
                add(t, adder, line, n)
        elif what == "bell" and place:
            slips = {"place": dict(place), "total": {}, "cards": []}
            say(t, f"bell {args[0]}: places A {place['A']:,} and B {place['B']:,} are noted, a chip goes into each line")
            for line in LINES:
                at(t + WAY[line], "chip", line)
        elif what == "chip":
            line, = args
            for adder in ("Ruben", "Ivy"):
                chips[adder].add(line)
                if len(chips[adder]) == 2:       # both chips are here: write the slip, then go on
                    slips["total"][adder] = total[adder]
                    say(t, f"both chips are here. {adder}'s slip: {money(total[adder])}")
                    waiting, held[adder], chips[adder] = held[adder], [], set()
                    for coin in waiting:
                        add(t, adder, *coin)
            if len(slips["total"]) == 2:
                slips["cards"], cards = cards, []
                at(t + STORE, "full", slips)
            else:
                say(t, f"the chip of line {line} is here")
        elif what == "full":
            full, = args                         # from now on this is the envelope to go back to
            mailed += full["cards"]
            say(t, f"the envelope is complete. Cards mailed: {len(full['cards'])}")
        elif what == "crash":
            say(t, f"crash. Ruben had {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, places A {place['A']:,} and B {place['B']:,}")
            life, place = life + 1, None         # a new life: whatever was on its way is lost
            at(t + 2, "back")
        elif what == "back":
            start(t, full)
            say(t, f"back to the envelope: Ruben {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, places A {place['A']:,} and B {place['B']:,}")
    off = sum(total.values()) - RIGHT
    return total, off, len(mailed)

if __name__ == "__main__":
    words = sys.argv[1:]
    if set(words) - {"nowait", "direct"}:
        sys.exit("usage: python3 step5.py [nowait] [direct]")
    film = []
    total, off, letters = play("nowait" not in words, "direct" not in words, tell=film)
    for t, text in film:
        print(f"10:00:{t:05.2f}  {text}")
    print(f"at the end: Ruben {money(total['Ruben'])}, Ivy {money(total['Ivy'])}, off by {off / 100:+.2f}, Minna got {letters} card(s)")
```
```text
$ python3 step5.py
10:00:10.00  bell 2: places A 4,300 and B 3,900 are noted, a chip goes into each line
10:00:10.20  the chip of line A is here
10:00:10.55  Ruben lets A 4,300 (0.20) wait
10:00:11.25  Ivy lets A 4,301 (1.00) wait
10:00:11.50  both chips are here. Ruben's slip: 1,549.60
10:00:11.50  both chips are here. Ivy's slip: 2,509.00
10:00:11.60  the envelope is complete. Cards mailed: 0
10:00:12.65  Ivy adds Minna's coin, A 4,303
10:00:17.00  crash. Ruben had 1,552.60, Ivy 2,517.00, places A 4,310 and B 3,910
10:00:19.00  back to the envelope: Ruben 1,549.60, Ivy 2,509.00, places A 4,300 and B 3,900
10:00:19.50  Ivy adds Minna's coin, A 4,303
10:00:20.00  bell 3: places A 4,310 and B 3,910 are noted, a chip goes into each line
10:00:20.20  the chip of line A is here
10:00:20.20  Ruben lets A 4,310 (0.10) wait
...
```

The last line of the full output is the one that counts: at the end the sums are off by +0.00, and Minna got 1 card.

Figure 10 takes its moments from these lines.

**Step 6: the test.** One crash proves nothing. So: 1,000 crashes at random moments, for each of the four combinations.

```python
# Step 6: the test. 1,000 crashes at random moments, for each of the four ways.
import random
from step5 import play

if __name__ == "__main__":
    for wait in (True, False):
        for tray in (True, False):
            rng = random.Random(84)
            ends = [play(wait, tray, crash=round(rng.uniform(3, 30), 2)) for _ in range(1000)]
            wrong = [off for _, off, _ in ends if off]
            twice = sum(letters > 1 for *_, letters in ends)
            never = sum(letters < 1 for *_, letters in ends)
            print(f"{'chips are waited for' if wait else 'nobody waits':20}  {'cards in the tray' if tray else 'cards at once':18}"
                  f" wrong sums: {len(wrong):3}, up to {max(wrong, default=0) / 100:+.2f}   two cards: {twice:3}   no card: {never}")
            assert never == 0 and (not wait or not wrong) and (not tray or not twice)
```

```text
$ python3 step6.py
chips are waited for  cards in the tray  wrong sums:   0, up to +0.00   two cards:   0   no card: 0
chips are waited for  cards at once      wrong sums:   0, up to +0.00   two cards: 317   no card: 0
nobody waits          cards in the tray  wrong sums: 699, up to +1.20   two cards:   0   no card: 0
nobody waits          cards at once      wrong sums: 699, up to +1.20   two cards: 317   no card: 0
```

Only the first line has neither a wrong sum nor a second card: with waiting and with the tray.

<a id="by-33"></a>
## `BY-33` Break It
<!-- Build Your Own |  | Four ways to lose the promise, each with a command -->
1. **Nobody waits for the second chip**: `python3 step5.py nowait`. The sum at the end is 1.20 too high. Find the two coins in the output of the normal run.
2. **The card goes out at once**: `python3 step5.py direct`. The sums are right, and Minna gets two cards.
3. **Ask the clock**: `python3 break1.py`. The program is short. Its output stands in [Code That Answers Differently](#li-26).

```python
# Break it: the program asks the clock. Every coin still counts once, but in which minute?
from step1 import coins, money

def run(crash, ask_the_clock):
    """Coin n is thrown in at second n and counted at once. A note is taken every 100 coins. A crash costs 20 seconds."""
    book = {"place": 4200, "minutes": {}}
    clock, place, minutes = 4200, 4200, {}
    while place < 4500:
        minute = (clock if ask_the_clock else place) // 60       # now, or the time that's written on the coin
        minutes[minute] = minutes.get(minute, 0) + coins[place]
        place += 1
        clock = max(clock + 1, place) if clock <= place else clock     # behind? then count without a pause
        if place == crash:
            clock, place, minutes, crash = clock + 20, book["place"], dict(book["minutes"]), None
        elif place % 100 == 0:
            book = {"place": place, "minutes": dict(minutes)}
    return minutes

if __name__ == "__main__":
    for ask in (True, False):
        calm, crashed = run(None, ask), run(4390, ask)
        print("the clock on the wall" if ask else "the time on the coin")
        for m in sorted(calm.keys() | crashed.keys()):
            a, b = calm.get(m, 0), crashed.get(m, 0)
            print(f"   minute {m}: no crash {money(a):>6}   crash {money(b):>6}   {'' if a == b else f'{(b - a) / 100:+.2f}'}".rstrip())
        print(f"   together:  no crash {money(sum(calm.values()))}   crash {money(sum(crashed.values()))}")
        assert sum(calm.values()) == sum(crashed.values()) and (ask or calm == crashed)
```

4. **Sleep too long**: `python3 break2.py`, the [expired transaction](#tx-24).

```python
# Break it: the note is safe, the tray isn't open for ever. The broker closes it after 15 minutes.
from step1 import coins

LIMIT = 15 * 60                                      # seconds, the broker's transaction timeout

class Broker:
    def __init__(self):
        self.trays, self.topic = {}, []
    def write(self, name, rows, now):
        self.trays[name] = ("open", rows, now)
    def commit(self, name, now):
        state, rows, since = self.trays[name]
        if state == "open" and now - since > LIMIT:
            state = "aborted"                        # nobody asked for it: the broker cleaned up
        elif state == "open":
            state = "committed"
            self.topic += rows
        self.trays[name] = (state, rows, since)
        return state

def night(minutes_down, repair, crashes=1):
    broker, now = Broker(), 0
    broker.write("tray 43", coins[4200:4300], now)   # row 43 is written, but nobody may read it yet
    note = {"place": 4300, "tray": "tray 43"}        # the checkpoint is complete ...
    now += minutes_down * 60                         # ... and the job dies before it can say "commit"
    for start in range(crashes):                     # it starts, and with crashes=2 it dies again after the repair
        state = broker.commit(note["tray"], now)     # finish what the note promises
        if state != "committed" and repair:
            again = f"tray 43, attempt {start + 2}"
            broker.write(again, coins[4200:4300], now)    # read row 43 once more from the source
            if repair == "noted":
                note = {"place": 4300, "tray": again}     # first the note, then the commit
            broker.commit(again, now)
    broker.write("tray 44", coins[4300:4400], now)
    broker.commit("tray 44", now)
    return len(broker.topic), sum(broker.topic) - sum(coins[4200:4400])

if __name__ == "__main__":
    for text, args in (("down for 10 min, goes on", (10, None)), ("down for 20 min, goes on", (20, None)),
                       ("20 min, writes row 43 again", (20, "quick")), ("the same, and a second crash", (20, "quick", 2)),
                       ("notes the new tray first, second crash", (20, "noted", 2))):
        n, off = night(*args)
        print(f"{text:39} {n} results visible, 200 are right. Sum off by {off / 100:+.2f}")
```

The third line checks the answer to its commit and writes the lost row again. That looks like a cure, and the fourth line shows the catch: if the job dies once more, its note still names the old tray, and row 43 comes a third time and counts twice. Only when the new tray is noted *before* it's committed does a second crash do no harm. That's the order of the two phases again. And it works only for results that follow from the source alone. If they came from a sum in memory, that sum has moved on, and the only way back is an older checkpoint.

<a id="by-34"></a>
## `BY-34` Exercises
<!-- Build Your Own |  | Four tasks from a sum in your head to a chip that overtakes -->
**1. Half a row (easy).** Ruben writes a line after every 50 coins, and the phone rings when he has added coin 4,310. What does the line say, and how many coins does he count again? What if it rings at coin 4,300, just before he writes?

<details><summary>Answer</summary>

```text
$ python3 step2.py 50 4310
crash at coin 4,310. The book says: 4,300 coins, 2,150.10
counted again: 10 coins
at the end 4,929.40, right is 4,929.40
```
```text
$ python3 step2.py 50 4300
crash at coin 4,300. The book says: 4,250 coins, 2,122.40
counted again: 50 coins
at the end 4,929.40, right is 4,929.40
```

The line of 4,300 falls on a multiple of 50 as well, so nothing changes at 4,310: ten coins. At coin 4,300 the row is full but not yet written, so the last line says 4,250 and he counts all 50 again. The mean over all moments is half a row. The worst case is a whole one.

</details>

**2. Two houses (medium).** The sums lie in the shelter's database, the places in the broker, and no transaction covers both. The program saves the sums and then the place. How do you get right sums without any new system?

<details><summary>Answer</summary>

Save the place *twice*: in the shelter's database together with the sum, and in the broker as before. After a crash only the shelter's copy counts.

```python
# Exercise 2: the sum is in the shelter's database, the place in the broker. No transaction covers both.
from step1 import coins

def run(trust, crash_after):
    shelter, broker, runs = {"sum": 0, "place": 0}, {"place": 0}, 0
    while broker["place"] < 1000:
        place = broker["place"] if trust == "broker" else shelter["place"]
        for start in range(place, 1000, 100):
            shelter = {"sum": shelter["sum"] + sum(coins[start:start + 100]), "place": start + 100}    # one transaction
            if start + 100 == crash_after and runs == 0:
                break                                # the crash, before the broker hears of it
            broker["place"] = start + 100
        runs += 1
        if runs > 2:
            break
    return shelter["sum"] - sum(coins[:1000]), broker["place"]

for trust in ("broker", "shelter"):
    for crash_after in (400, 1000):
        off, place = run(trust, crash_after)
        print(f"after a crash at {crash_after:5,} trust the {trust:7}: sum off by {off / 100:+7.2f}, the broker's place is {place:,}")
```
```text
$ python3 ex2.py
after a crash at   400 trust the broker : sum off by  +52.00, the broker's place is 1,000
after a crash at 1,000 trust the broker : sum off by  +52.60, the broker's place is 1,000
after a crash at   400 trust the shelter: sum off by   +0.00, the broker's place is 1,000
after a crash at 1,000 trust the shelter: sum off by   +0.00, the broker's place is 900
```

Trusting the broker counts one row twice. Trusting the shelter is right, even if the broker's place is behind (last line: 900 instead of 1,000). The broker's place is now only a hint for a monitoring screen. It's the method from [The Place in Your Own Database](#wa-08).

</details>

**3. Files that overwrite themselves (medium).** A job writes the sum of each row of 100 coins into a file. It crashes after the second file, before it has saved its place. After the restart it takes 300 coins at once, because it's behind. Which names are safe?

<details><summary>Answer</summary>

```python
# Exercise 3: results in files. Whoever repeats a row writes the same file again. Or doesn't.
import os, tempfile
from step1 import coins

def write_row(folder, start, size, name):
    path = os.path.join(folder, name(start, size))
    with open(path + ".part", "w") as f:             # half a file never gets the final name
        f.write(str(sum(coins[start:start + size])))
    os.replace(path + ".part", path)

def run(name, size_after):
    with tempfile.TemporaryDirectory() as folder:
        write_row(folder, 0, 100, name)
        write_row(folder, 100, 100, name)            # and now a crash: the note still says place 100
        for start in range(100, 1000, size_after):
            write_row(folder, start, size_after, name)
        total = sum(int(open(os.path.join(folder, f)).read()) for f in os.listdir(folder))
        return total - sum(coins[:1000])

ticks = iter(range(10**6))
by_clock = lambda start, size: f"row-{next(ticks):06}"            # a new name each time, as from a clock
by_place = lambda start, size: f"row-{start:06}"
by_range = lambda start, size: f"row-{start:06}-{start + size:06}"
for title, name, size in (("name from the clock", by_clock, 100), ("name from the place", by_place, 100),
                          ("the same, rows of 300", by_place, 300), ("from and to, rows of 300", by_range, 300)):
    print(f"{title:25} sum off by {run(name, size) / 100:+.2f}")
```
```text
$ python3 ex3.py
name from the clock       sum off by +56.80
name from the place       sum off by +0.00
the same, rows of 300     sum off by +0.00
from and to, rows of 300  sum off by +56.80
```

A new name for each attempt leaves the old file lying: the second row counts twice. The first place as a name is safe here even with larger rows, because the new file starts at the same place as the old one and covers it. "From and to" looks more careful and is wrong here, because the repeat has other borders and so another name.

The start alone isn't always enough either. If two files had been written since the last note, rows 100 and 200, and the repeat writes 100 to 400, then the file "200" stays and counts twice. So the borders have to be the same on every run: save them before the work, as Spark does with its list of offsets, or always cut at fixed places.

</details>

**4. The chip overtakes (hard).** Line B is full, and its chip is far behind. The adder doesn't want to wait. What has to go into the envelope besides the sum, so that nothing is lost and nothing counts twice?

<details><summary>Answer</summary>

```python
# Exercise 4: the chip overtakes. Nobody waits, but the coins that it has passed go into the envelope.
from step1 import coins

def run(when_chip_a_comes):
    """Line A's chip is at the adder, line B still has coins on the way: b_way. Returns the sum after a crash and a restore."""
    a, b = coins[:60], coins[5000:5060]
    place = {"A": 40, "B": 40}                       # noted by the readers when the bell rang
    total = sum(a[:40]) + sum(b[:30])                # ten coins of B are still on the way
    b_way = b[30:40]
    if when_chip_a_comes == "wait":                  # aligned: first count what's left of B, then write
        total += sum(b_way)
        envelope = {"place": place, "total": total, "way": []}
    elif when_chip_a_comes == "overtake":            # unaligned: write now, with the coins on the way
        envelope = {"place": place, "total": total, "way": list(b_way)}
    else:                                            # write now, and forget the ten
        envelope = {"place": place, "total": total, "way": []}
    total = envelope["total"] + sum(envelope["way"])                                   # the crash, and the way back
    total += sum(a[envelope["place"]["A"]:]) + sum(b[envelope["place"]["B"]:])
    return total - sum(a) - sum(b), len(envelope["way"])

for way in ("wait", "forget", "overtake"):
    off, extra = run(way)
    print(f"{way:9} sum off by {off / 100:+.2f}, coins in the envelope: {extra}")
```
```text
$ python3 ex4.py
wait      sum off by +0.00, coins in the envelope: 0
forget    sum off by -4.60, coins in the envelope: 0
overtake  sum off by +0.00, coins in the envelope: 10
```

The coins that are on the way in line B in front of its chip. The reader has already noted 40 as its place, so it won't send them again. If the adder writes its sum now and forgets them, they're lost. With them in the envelope the sum is right, and nobody has waited. The price is a larger envelope: with 30 s of gifts in the lines in the peak, 30 x 463 = 13,890 gifts.

</details>

The page's other programs print the tables and graphs: `arithmetic.py`, `visible.py`, `marker.py`, `place.py`, and the two measurements `bench.py` and `kills.py`.

# Reference
To look something up, or to win an argument at the coffee machine.

<a id="rf-35"></a>
## `RF-35` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | In fact |
|---|---|
| "Exactly once means that each message is processed once" | It counts once. After a crash your code runs again for the messages since the last checkpoint |
| "It's impossible, somebody proved it" | Delivering once over a network that loses messages is impossible. Counting once is not, if place and result are saved together |
| "We've turned on exactly-once in Flink" | Then the state is safe. The output needs a sink that takes part, and readers with `read_committed` |
| "Kafka's transactions cover our database too" | They cover topics and offsets of one Kafka cluster |
| "The guarantee removes duplicates" | Only its own. Two copies from the sender are two messages, and both count |
| "The checkpoint is a snapshot of one moment" | Its parts are saved at different times. They belong to the same *messages*, not to the same second |
| "We save after every message, so nothing can repeat" | One message can still repeat, and at 5 ms per save the job reaches 181/s |
| "The job runs again and has no errors, so nothing was lost" | An expired transaction is one line in a log, and the job goes on |

<a id="rf-36"></a>
## `RF-36` Formulas
<!-- Reference |  | Five short sums for your own job -->
| What | Formula | Reference job in the peak |
|---|---|---|
| Speed with a commit of c after n messages, work w each | 1 / (w + c / n) | n = 10: 1 / (0.54 + 0.5) ms = 962/s |
| Read again after a crash, mean | rate x interval / 2, plus rate x the time that a checkpoint takes | 463 x (5 + 1.6) = 3,056 |
| Results wait | time of a checkpoint, up to that plus one interval | 1.6 to 11.6 s |
| Memory for names | rate x time kept x 100 bytes | 10 million a day x 15 days = 15 GB |
| Timeout of the transactions | more than interval + checkpoint + longest time down | 2 hours down: more than 7,212 s, so 3 hours |

The second line is larger than in the table of [Commit Interval](#co-15): there a commit takes no time worth counting. With barriers, the gifts that came in while the checkpoint was still being written are read again too.

<a id="rf-37"></a>
## `RF-37` Glossary
<!-- Reference |  | The words of this page in one line each -->
Message, place, state, crash, replay, checkpoint, side effect and exactly once stand in the table of [From the Fountain to the Computer](#id-05).

| Term | Meaning | At the fountain |
|---|---|---|
| Alignment | an adder waits until the barriers of all its inputs are there | the two tags behind Salma's chip |
| Barrier | a mark in the stream that separates two checkpoints | the red chip |
| Consistent cut | a picture of many parts that fit the same messages | four slips about the same coins |
| Coordinator | the program that starts checkpoints and declares them complete | Mr. Bashir |
| Epoch | a number that grows with each start, or each transaction | who sits on Ruben's chair now |
| Last stable offset | where careful readers have to stop | the first tray that's still open |
| Sink | where results go | the notebook, the tray |
| Transaction marker | the entry that makes a transaction valid or void | "posted" or "binned" on the tray |
| Zombie | an old copy that was only slow | Ruben, back from the telephone |

<a id="rf-38"></a>
## `RF-38` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Apache Kafka 4.4 documentation, Producer Configs: `transaction.timeout.ms`, `transaction.two.phase.commit.enable` [link](https://kafka.apache.org/44/configuration/producer-configs/) | `read` |
| <a id="r2"></a>2 | Apache Kafka 4.4 documentation, Broker Configs: `transaction.max.timeout.ms` [link](https://kafka.apache.org/44/configuration/broker-configs/) | `read` |
| <a id="r3"></a>3 | Apache Kafka 4.4 documentation, Design: Message Delivery Semantics [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r4"></a>4 | Apache Kafka, KIP-98: Exactly Once Delivery and Transactional Messaging [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-98+-+Exactly+Once+Delivery+and+Transactional+Messaging) | `read` |
| <a id="r5"></a>5 | Apache Kafka 4.4 API documentation, KafkaProducer: `initTransactions`, `commitTransaction` [link](https://kafka.apache.org/44/javadoc/org/apache/kafka/clients/producer/KafkaProducer.html) | `read` |
| <a id="r6"></a>6 | Apache Kafka 4.4 documentation, Consumer Configs: `isolation.level` [link](https://kafka.apache.org/44/configuration/consumer-configs/) | `read` |
| <a id="r7"></a>7 | Apache Flink 2.4 documentation, Checkpointing [link](https://nightlies.apache.org/flink/flink-docs-release-2.4/docs/dev/datastream/fault-tolerance/checkpointing/) | `read` |
| <a id="r8"></a>8 | Apache Flink 2.4 documentation, Kafka connector: Fault Tolerance of the KafkaSink [link](https://nightlies.apache.org/flink/flink-docs-release-2.4/docs/connectors/datastream/kafka/) | `read` |
| <a id="r9"></a>9 | flink-connector-kafka 5.1.0, KafkaSinkBuilder.java: `DEFAULT_KAFKA_TRANSACTION_TIMEOUT` = 1 hour [link](https://raw.githubusercontent.com/apache/flink-connector-kafka/v5.1.0/flink-connector-kafka/src/main/java/org/apache/flink/connector/kafka/sink/KafkaSinkBuilder.java) | `read` |
| <a id="r10"></a>10 | Apache Kafka 4.4 documentation, Kafka Streams Configs: `processing.guarantee`, `commit.interval.ms` [link](https://kafka.apache.org/44/configuration/kafka-streams-configs/) | `read` |
| <a id="r11"></a>11 | Apache Spark 4.3.0 documentation, Structured Streaming: APIs on DataFrames and Datasets, table of sinks [link](https://spark.apache.org/docs/latest/streaming/apis-on-dataframes-and-datasets.html) | `read` |
| <a id="r12"></a>12 | Apache Spark 4.3.0 documentation, Structured Streaming + Kafka Integration Guide: Writing Data to Kafka [link](https://spark.apache.org/docs/latest/streaming/structured-streaming-kafka-integration.html) | `read` |
| <a id="r13"></a>13 | Google Cloud documentation, Dataflow: Exactly-once processing, read in December 2026 [link](https://docs.cloud.google.com/dataflow/docs/concepts/exactly-once) | `read` |
| <a id="r14"></a>14 | Amazon SQS Developer Guide, Exactly-once processing, read in December 2026 [link](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/FIFO-queues-exactly-once-processing.html) | `read` |
| <a id="r15"></a>15 | Google Cloud documentation, Pub/Sub: Exactly-once delivery, read in December 2026 [link](https://docs.cloud.google.com/pubsub/docs/exactly-once-delivery) | `read` |
| <a id="r16"></a>16 | Apache Flink 2.4 documentation, Stateful Stream Processing: barriers, recovery, exactly once vs. at least once [link](https://nightlies.apache.org/flink/flink-docs-release-2.4/docs/concepts/stateful-stream-processing/) | `read` |
| <a id="r17"></a>17 | Chandy, Lamport, "Distributed Snapshots: Determining Global States of Distributed Systems", ACM Transactions on Computer Systems, 1985 [link](https://lamport.azurewebsites.net/pubs/chandy.pdf) | `read` |
| <a id="r18"></a>18 | Carbone, Fóra, Ewen, Haridi, Tzoumas, "Lightweight Asynchronous Snapshots for Distributed Dataflows", 2015 [link](https://arxiv.org/abs/1506.08603) | `read` |
| <a id="r19"></a>19 | Apache Flink 2.4 documentation, Checkpointing under backpressure [link](https://nightlies.apache.org/flink/flink-docs-release-2.4/docs/ops/state/checkpointing_under_backpressure/) | `read` |
| <a id="r20"></a>20 | Apache Kafka 4.4 documentation, Message Format: record batch and control batches [link](https://kafka.apache.org/44/implementation/message-format/) | `read` |
| <a id="r21"></a>21 | Apache Kafka, KIP-890: Transactions Server-Side Defense [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-890%3A+Transactions+Server-Side+Defense) | `read` |
| <a id="r22"></a>22 | Apache Kafka 4.4.0, ControlRecordType.java and EndTxnMarker.json [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/clients/src/main/java/org/apache/kafka/common/record/internal/ControlRecordType.java) | `read` |
| <a id="r23"></a>23 | Apache Kafka, KIP-447: Producer scalability for exactly once semantics [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-447%3A+Producer+scalability+for+exactly+once+semantics) | `read` |
| <a id="r24"></a>24 | flink-connector-kafka 5.1.0, KafkaCommitter.java [link](https://raw.githubusercontent.com/apache/flink-connector-kafka/v5.1.0/flink-connector-kafka/src/main/java/org/apache/flink/connector/kafka/sink/internal/KafkaCommitter.java) | `read` |
| <a id="r25"></a>25 | Apache Flink 2.4.0, Committer.java: `signalFailedWithKnownReason` [link](https://raw.githubusercontent.com/apache/flink/release-2.4.0/flink-core/src/main/java/org/apache/flink/api/connector/sink2/Committer.java) | `read` |
| <a id="r26"></a>26 | Apache Kafka, KIP-939: Support Participation in 2PC [link](https://cwiki.apache.org/confluence/display/KAFKA/KIP-939%3A+Support+Participation+in+2PC) | `read` |
| <a id="r27"></a>27 | Apache Kafka 4.4 documentation, Geo-Replication: Exactly once [link](https://kafka.apache.org/44/operations/geo-replication-cross-cluster-data-mirroring/) | `read` |
| <a id="r28"></a>28 | Jepsen, "Bufstream 0.1.0", November 2024 [link](https://jepsen.io/analyses/bufstream-0.1.0) | `read` |
| <a id="r29"></a>29 | Apache Kafka 4.4 documentation, Transaction Protocol [link](https://kafka.apache.org/44/operations/transaction-protocol/) | `read` |
| <a id="r30"></a>30 | Apache Kafka issue KAFKA-17754, "A delayed EndTxn message can cause aborted read, lost writes, atomicity violation", read in December 2026 [link](https://issues.apache.org/jira/rest/api/2/issue/KAFKA-17754?fields=status,resolution,fixVersions,summary,resolutiondate) | `read` |
| <a id="r31"></a>31 | Apache Kafka issue KAFKA-17582, "Unpredictable consumer position after transaction abort", read in December 2026 [link](https://issues.apache.org/jira/rest/api/2/issue/KAFKA-17582?fields=status,resolution,fixVersions,summary,resolutiondate) | `read` |
| <a id="r32"></a>32 | Uber, "Real-Time Exactly-Once Ad Event Processing with Apache Flink, Kafka, and Pinot", September 23, 2021 [link](https://www.uber.com/blog/real-time-exactly-once-ad-event-processing/) | `read` |
| <a id="r33"></a>33 | Ananthanarayanan and others, "Photon: Fault-tolerant and Scalable Joining of Continuous Data Streams", Google, SIGMOD 2013 [link](https://research.google.com/pubs/archive/41318.pdf) | `read` |
| <a id="r34"></a>34 | flink-connector-kafka 5.1.0, FlinkKafkaInternalProducer.java [link](https://raw.githubusercontent.com/apache/flink-connector-kafka/v5.1.0/flink-connector-kafka/src/main/java/org/apache/flink/connector/kafka/sink/internal/FlinkKafkaInternalProducer.java) | `read` |
| <a id="r35"></a>35 | PostgreSQL 17 documentation, PREPARE TRANSACTION [link](https://www.postgresql.org/docs/17/sql-prepare-transaction.html) | `read` |
| <a id="r36"></a>36 | Apache Kafka 4.4.0, TransactionCoordinator.scala: `endTransaction`, the answer to the client stands before `addTxnMarkersToSend` [link](https://raw.githubusercontent.com/apache/kafka/4.4.0/core/src/main/scala/kafka/coordinator/transaction/TransactionCoordinator.scala) | `read` |
