<!-- AD-08.07 | deep | M -->
# Crash-Stop & Crash-Recovery
`AD-08.07` [Distributed Systems](../../README.md) › Theory › Failure Models · about 69 minutes

A computer stops in the middle of its work. Sometimes it stays dead. Sometimes it comes back a moment later, under its old name, and knows only what it had written down. This page is about the promises that it gave just before: which of them still hold, and what has to be on the disk before a server may say yes. It matters in every system that keeps copies of its data on several machines. After this page you can name the kind of crash that a system can stand, count its servers, and build a voter that you can stop after any instruction.

**Needs**: [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md) for Level 3. **Leads to**: [Raft](../../consensus/raft/README.md), [Byzantine Faults](../byzantine-faults/README.md), [State Machine Replication](../../consensus/state-machine-replication/README.md), [Write-Ahead Log (WAL)](../../../data-storage/engine-internals/write-ahead-log/README.md), [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Families, One Press</a></td><td>How a promise gets lost although nobody lied</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">First Write, Then Say</a></td><td>Why the pen has to come before the yes</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Four Ways to Be Gone</a></td><td>What a helper may say depends on what was left behind</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Telephone to Server</a></td><td>Five computers that elect a leader, and one that forgets</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Writing It Down -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Writing It Down</h3>
    <h8>Where a promise lives</h8></td>
    <td nowrap><code>VD-05</code></td><td><a href="#vd-05">Volatile & Durable State</a></td><td>What memory, page cache and disk hold after each kind of crash</td></tr>
    <tr><td nowrap><code>VD-06</code></td><td><a href="#vd-06">Flush Before Reply</a></td><td>The order of four calls, and the setting that turns it round</td></tr>
    <tr><td nowrap><code>VD-07</code></td><td><a href="#vd-07">Durable Protocol State</a></td><td>What has to be saved, and what can be learned again</td></tr>
    <!-- Fault Models -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fault Models</h3>
    <h8>What others know about the dead</h8></td>
    <td nowrap><code>FM-08</code></td><td><a href="#fm-08">Fail-Stop & Crash-Stop</a></td><td>Two models that sound alike, and which algorithms need which</td></tr>
    <tr><td nowrap><code>FM-09</code></td><td><a href="#fm-09">Crash-Recovery</a></td><td>What a server does between its restart and its first answer</td></tr>
    <tr><td nowrap><code>FM-10</code></td><td><a href="#fm-10">Omission Faults</a></td><td>A server that runs but misses some messages</td></tr>
    <tr><td nowrap><code>FM-11</code></td><td><a href="#fm-11">Replica Counts by Fault Model</a></td><td>f + 1, 2f + 1 or 3f + 1, by model and by proof</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 30 minutes</td></tr>
    <!-- The Vote -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Vote</h3>
    <h8>One yes and its bytes</h8></td>
    <td nowrap><code>RP-12</code></td><td><a href="#rp-12">Reply Before Flush, in Slow Motion</a></td><td>How one server elects two leaders, and how likely that is</td></tr>
    <tr><td nowrap><code>RP-13</code></td><td><a href="#rp-13">Vote Record & Torn Writes</a></td><td>The 24 bytes between one leader and two, and how half of them are recognized</td></tr>
    <tr><td nowrap><code>RP-14</code></td><td><a href="#rp-14">fsync & the Drive's Own Cache</a></td><td>What a flush costs on a real computer, and the fsync that stops too early</td></tr>
    <!-- When the Disk Lets You Down -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>When the Disk Lets You Down</h3>
    <h8>Errors, empty disks, no disks</h8></td>
    <td nowrap><code>DK-15</code></td><td><a href="#dk-15">fsync Errors</a></td><td>Why a retry after an error reports success for lost data</td></tr>
    <tr><td nowrap><code>DK-16</code></td><td><a href="#dk-16">Amnesia & Replica Replacement</a></td><td>Why a wiped replica must rejoin as a new member</td></tr>
    <tr><td nowrap><code>DK-17</code></td><td><a href="#dk-17">Diskless Recovery (VR)</a></td><td>How Viewstamped Replication relearns its state from the others</td></tr>
    <!-- Production -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Production</h3>
    <h8>Crashes on purpose, and together</h8></td>
    <td nowrap><code>PD-18</code></td><td><a href="#pd-18">Power-Loss Testing</a></td><td>Why kill -9 tests find less than pulled plugs</td></tr>
    <tr><td nowrap><code>PD-19</code></td><td><a href="#pd-19">Crash-Only Restarts</a></td><td>Why a server should have one way to start, and it is the one after a crash</td></tr>
    <tr><td nowrap><code>PD-20</code></td><td><a href="#pd-20">Correlated Crashes</a></td><td>When all replicas lose the same bytes at the same moment</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What broke in the world</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">etcd 3.5 Data Inconsistency, 2021 to 2022</a></td><td>How saving a number a moment too early made a server skip a change</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">PostgreSQL & fsync, 2018</a></td><td>How a second try turned an error message into lost data</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">NATS JetStream 2.12.1, 2025</a></td><td>What a flush every two minutes means when the power goes</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Start here</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">A Voter That Can Be Stopped Anywhere</a></td><td>Five small programs, from the lost yes to the lost book</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>A test that never fails, and a retry that lies</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Three tasks from easy to hard, with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Nine sentences that sound right, and what is true</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>Terms with their place in the village</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A village, one apple press and a telephone. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Families, One Press
<!-- The Idea | A scene | How a promise gets lost although nobody lied -->
The village owns a single apple press, and Ilse lends it out by telephone. Every Saturday it goes to one family. She keeps a book in which each Saturday has a line.

![A wooden press with a black iron screw. The barrel below it is lined with cloth and full of chopped apples](./figures/apple-press.jpg)
*Figure 1: One press, one barrel. Two families can't use it on the same day. Photo: Anne Dirkse, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Old_Fashioned_Apple_Cider_Press,_Colorado,_USA.jpg). Scaled down.*

On Tuesday Mrs. Boyle calls. "Is Saturday the 8th free?" Ilse looks at the empty line. "Yes, it's yours." She reaches for the pen, and the doorbell rings. Her daughter's baby is coming. Ilse drops everything and is gone.

Ten minutes later her nephew Tarek sits at the telephone. It's the same number, and he has her book. Mr. Nakamura calls and asks for Saturday the 8th. The line is empty, so Tarek says what Ilse would have said: "Yes, it's yours."

![Four pictures. Ilse tells Mrs. Boyle that Saturday the 8th is hers, and the line in the book is empty. The doorbell rings and she leaves, the line is still empty. Tarek tells Mr. Nakamura that Saturday the 8th is his. On Saturday Mrs. Boyle and Mr. Nakamura both stand in the yard](./figures/two-families.svg)
*Figure 2: The promise was in Ilse's head, and Ilse is gone. The number that answers is still the same.*

On Saturday two families stand in the yard, each with two hundred kilos of apples. Nobody lied, and nobody was careless with the book. Tarek read it correctly. The order was wrong: first said, then written.

<a id="id-02"></a>
## `ID-02` First Write, Then Say
<!-- The Idea |  | Why the pen has to come before the yes -->
From now on Ilse has a rule. While Mrs. Boyle waits on the line, she writes the name down, puts a check mark behind it, and only then she says yes.

![Three pictures. Ilse writes Boyle with a check mark into the book and Mrs. Boyle waits. The doorbell rings before Ilse has said yes, and the book holds the name. Mrs. Boyle calls again, and Tarek tells her that the day is hers already](./figures/write-first.svg)
*Figure 3: The same doorbell at the worst moment. This time it costs one more call, and no quarrel.*

Now the doorbell may ring whenever it likes.

- **Before she writes**: the line is empty, and nobody was promised anything. The next caller gets the day.
- **After the check mark, before the yes**: Mrs. Boyle heard only a click. She calls again, Tarek finds her name and says: "It's yours already." If she never calls again, the press stands idle for a day. That's a pity, but nobody stands in the yard in vain.
- **After the yes**: Mr. Nakamura calls, and Tarek tells him that the 8th is taken.

The rule has a price. Mrs. Boyle waits as long as the pen takes, with every single call. **A promise may leave the house only when it's in the book.**

<a id="id-03"></a>
## `ID-03` Four Ways to Be Gone
<!-- The Idea |  | What a helper may say depends on what was left behind -->
"Ilse is gone" can mean four things, and the village has to know which of them it's ready for.

![Four pictures. Mr. Nakamura says that she is gone for good and asks who takes over. Tarek finds the book with Boyle and a check mark and says it is taken. Tarek finds a half line that says Bo and says that it does not count. Tarek finds no book at all and says that he does not know what was promised](./figures/four-ways.svg)
*Figure 4: The third and the fourth picture look like small variations of the second. They're the ones that go wrong.*

- **Ilse has gone for good, and nobody ever answers.** That's the simple case. She can't promise anything anymore, so she can't contradict anybody. The village only has to notice, and give the job to somebody else.
- **Somebody comes back, with the book.** Whatever has a check mark counts. The rest was never said.
- **The pen stopped in the middle of a line.** "Sat 8: Bo" has no check mark. So it was never promised to anybody, and Tarek may cross it out.
- **The book is lost as well.** The worst thing that Tarek can do now is to buy a new book and take its empty pages for free Saturdays. He has to say: "I don't know what was promised here."

An empty line in the old book means "free". An empty new book means "I know nothing". They look the same, and that's the trap.

<a id="id-04"></a>
## `ID-04` From Telephone to Server
<!-- The Idea |  | Five computers that elect a leader, and one that forgets -->
When you order something on the internet, your order is kept on several computers, so that one of them may break. Such a computer is called a **server**. Here are five of them, and one has to lead, so that all copies stay equal. They elect it. Each of the five has one vote per round, and whoever gets three is the leader.

A vote is a promise, like Saturday the 8th: "In round 8 I'm with this one, and with nobody else." Now a server says yes, and the power goes out before the vote is stored. Eight seconds later the server is back. It has its old name, and no idea that it has voted. The next one who asks gets a yes too. Two leaders, one round: that's two families in the yard. Each of them now takes orders, and the copies drift apart without any alarm.

![Left: five servers, two with one candidate, two with the other, and server three in the middle. Right: inside server three there is a memory that is empty after a crash, and a disk that is not](./figures/five-servers.svg)
*Figure 5: Two and two are sure of their vote. So everything hangs on what the third one remembers.*

| Word | In the village | In plain words |
|---|---|---|
| **Server** | the telephone number | a computer that answers others. Its name stays the same, whoever picks up |
| **Crash** | the doorbell | a program or a whole computer stops, at any moment, without a goodbye |
| **Memory** | Ilse's head | fast, and empty after the power was gone |
| **Disk** | the book | slow, and still full after the power was gone |
| **Flush** | the pen on the paper | the order: put it on the disk now, and tell me when it's there |
| **Vote** | "Saturday the 8th is yours" | a promise that a server gives once per round |
| **Check mark** | the check mark | a small number stored with a record. It only fits if the record is whole |
| **Restart** | Tarek sits down | the server is back under its old name and reads its disk |

**Where the picture stops being true.** Ilse decides alone about the press. A server is only one voter among five, and one vote too many does harm only if it's the one that tips the scales. Mrs. Boyle and Mr. Nakamura could meet at the bakery and find out. Two candidates in a computer system may be cut off from each other for that very moment. And Ilse knows that she left in a hurry. A server that comes back knows nothing about how it went.

**Where you've met it.** A game console shows a small sign and says: "Don't switch off while this is visible." That's the pen on the paper. And when your bank writes "transfer accepted", the transfer should already be able to survive a power cut in its computer room.

**In one breath**: a computer can stop at any moment, and when it comes back it knows only what it had written to its disk. So it has to write a promise down first and give it afterwards, never the other way round. And if its disk is gone too, it may not pretend that it never promised anything.

What exactly does "written down" mean in a computer, and how many servers do you need if some of them may be gone?

# Level 2: How it works
The village grows. Instead of one telephone there are five servers, and instead of ten minutes the replacement takes 8 seconds. Mrs. Boyle is server S2, which wants to lead. Mr. Nakamura is S5, which wants the same. Ilse, and after her Tarek, is server S3. Together the five keep the orders of a web shop. Each new order or payment is one **entry** in their common list, and the leader hands out the entries.

Some words first.

- A **process** is a running program. If it dies, the computer may go on running.
- The **kernel** is the core of the operating system. A program never touches the disk itself, it asks the kernel.
- **write** is the call with which a program hands bytes to the kernel.
- The **page cache** is memory in which the kernel keeps parts of files. What a program writes lands there first.
- **fsync** is the call with which a program orders a flush: "come back when this file is really on the disk".
- A **term** is a round of an election, and has a number. A **majority** of five is three.
- A **checksum** is the check mark of the village: a number computed from a record and stored with it. If the record is cut or damaged, the two no longer fit.
- A **log** is a file to which new records are only ever added at the end.
- A **replica** is one of several copies, or the server that holds it. The letter **f** is the number of servers that may fail.

![Server S3 from left to right: the program with its memory, the page cache of the kernel, the cache inside the drive, the flash. An arrow marked write leads to the page cache, one marked fsync leads through the drive cache to the flash](./figures/places.svg)
*Figure 6: "Written" can mean any of four places. Only the last one is Ilse's book.*

The usual way of one vote:

1. S2 asks S3: "Your vote for term 8, please."
2. S3 looks up whether it has voted in term 8. It hasn't.
3. S3 writes the record "term 8, vote for S2" into its log. It's in the page cache now.
4. S3 calls fsync and waits, usually for 0.9 ms.
5. The drive reports that the record is on the flash.
6. S3 answers: "Yes."

## Reference server
**p50** and **p99** in the table mean: half of all flushes are faster than the p50, and 99 of 100 are faster than the p99.

| Parameter | Value | Origin |
|---|---|---|
| Role | S3, one of 5 voters. A majority is 3 | set |
| Zones (buildings with their own power) | 2 + 2 + 1 servers | set |
| Flush (fsync) | 0.9 ms at p50, 12 ms at p99. Between them a curve with a long tail: most are fast, a few are very slow ([RP-12](#rp-12)) | set |
| Mean of these flushes | 1.67 ms | calc |
| A flush takes longer than 2 ms | 23.7 % of all flushes, computed in [RP-12](#rp-12) | calc |
| Network, one way | 0.3 ms | set |
| Restart | 8 s, once a month. Memory is lost, the disk is kept | set |
| Election timeout (silence before a server wants to lead) | 150 to 300 ms | set |
| Down, for the comparison of group sizes | 1 % of the time per server, independently | set |
| Crashes with a common cause | 1 in 1,000 hits all five | set |
| A leader without answers from a majority steps down | after 300 ms | set |
| Load | 463 log entries a second, the busiest time of the shop | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. These are the five servers of the [Raft](../../consensus/raft/README.md) page, which explains the election itself.

**The example of this page.** S2 asks for votes in term 8. S3 says yes, and loses power. After 8 s it's back, and S5 asks it for a vote in term 8 as well. All the while S1 and S5 were cut off from S2 and S4, so they know nothing of the first election.

<a id="vd-05"></a>
## `VD-05` Volatile & Durable State
<!-- Writing It Down | Where a promise lives | What memory, page cache and disk hold after each kind of crash -->
Before you ask what Tarek knows, ask how Ilse left. "It was written" can mean four places, and each kind of crash empties another set of them.

| Where the byte is | `kill -9`, bug, out of memory | Kernel panic | Power loss | Machine or disk replaced |
|---|---|---|---|---|
| buffer inside the program | lost | lost | lost | lost |
| page cache, after `write()` | **kept** | lost | lost | lost |
| volatile cache of the drive | kept | kept | lost | lost |
| flash or platter, after a flush | kept | kept | kept | lost |
| the other replicas | kept | kept | kept, if they have other power | kept |

`kill -9` is the command that ends a process at once, without letting it clean up. A kernel panic is the crash of the operating system itself. **Volatile** means that it needs power to remember, **durable** means that it doesn't.

The second row surprises people. After `write()` the bytes belong to the kernel, and the death of the process doesn't touch them. The program [`kill9.py`](kill9.py) writes 1,000 votes of 100 bytes, never flushes, and kills itself with signal 9:

```text
$ python3 kill9.py
write() per record           signal 9, file 100,000 bytes, whole records 1,000, lost 0
8 KiB buffer in the program  signal 9, file  97,200 bytes, whole records   972, lost 28
```

With one `write()` per vote nothing is missing, although nothing was ever flushed. In the second run the program collected the votes itself. Its buffer of 8,192 bytes holds 81 of them, so 12 full buffers = 972 votes had left the process, and the last 28 died with it (**calc**). That a drive has a volatile cache of its own, which a flush must empty, is in the documentation of the kernel [[2]](#r2).

- **In containers the last column is common.** A container is a program packed so that it can run on any machine, and its volume is the disk that belongs to it. If it moves without its volume, that's a replaced machine and not a restart.
- **Replication is a place too, but a treacherous one.** Three copies in three page caches keep the bytes somewhere while one machine at a time dies. The group can still lose them: the server that comes back without its copy may form a majority with others that never had one. That has happened in a test with one power cut, see [RC-23](#rc-23).

<a id="vd-06"></a>
## `VD-06` Flush Before Reply
<!-- Writing It Down |  | The order of four calls, and the setting that turns it round -->
Ilse's rule is a handful of calls. What matters is that nothing leaves before the flush has come back without an error.

```python
# Ilse's rule on a real file: write, flush, and only then say yes. Run: python3 savevote.py
import fcntl, os, tempfile

def flush(fd):
    if hasattr(fcntl, "F_FULLFSYNC"):          # macOS: fsync alone stops at the drive's own cache
        fcntl.fcntl(fd, fcntl.F_FULLFSYNC)
    else:
        os.fsync(fd)

def open_log(path):                            # at every start, before the first vote
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND)
    folder = os.open(os.path.dirname(path), os.O_RDONLY)
    flush(folder)                              # the file's name stands in the folder, so flush that too
    os.close(folder)
    return fd

def vote(fd, record, say):
    if os.write(fd, record) != len(record):    # in the page cache, if all of it fitted
        raise OSError("half a record: stop, and answer nothing")
    flush(fd)                                  # on the disk, or an exception
    say("yes")                                 # only now

with tempfile.TemporaryDirectory() as folder:
    log = open_log(os.path.join(folder, "votes.log"))
    vote(log, b"term=8 vote=S2\n", lambda word: print("S3 to S2:", word))
    os.close(log)
```
```text
$ python3 savevote.py
S3 to S2: yes
```

Three traps are in it, and each has its line:

- **The name of a new file** isn't in the file. It stands in the directory (the folder), which is stored apart. fsync of the file doesn't promise that the directory is on the disk [[24]](#r24).
- **write may take only a part** of the record, for example when the disk is full. It returns how many bytes it took.
- **On a Mac fsync stops one place too early**, in the drive's own cache of Figure 6, see [RP-14](#rp-14).

This shows the order of the calls and isn't a finished log. The check mark is still missing: it comes in [BY-24](#by-24).

Lamport's Paxos, the oldest of the well-known election protocols, has the rule in one sentence: an acceptor, which is what it calls a voter, records its answer in stable storage before it sends it [[4]](#r4). **Stable storage** is the name for whatever survives every crash that the protocol is meant for.

Finished systems have a switch for the order, and the defaults differ:

| System | Setting | Default | What the default means |
|---|---|---|---|
| etcd 3.7 | `--unsafe-no-fsync` | `false` | flushes before it answers [[33]](#r33) |
| PostgreSQL 18 | `synchronous_commit` | `on` | a commit (the order "this change counts from now on") returns when its log is flushed [[31]](#r31) |
| Redis, with its log switched on (`appendonly yes`) | `appendfsync` | `everysec` | up to a second of confirmed writes may be lost [[30]](#r30) |
| Kafka 4.4 | `flush.messages` | none in practice | the operating system flushes when it likes. Kafka advises to rely on replicas [[32]](#r32) |
| NATS JetStream 2.15 | `sync_interval` | 2 minutes | confirms at once, see [RC-23](#rc-23) |

None of these defaults is a mistake in itself. The last three rely on something else, and you have to know on what.

<a id="vd-07"></a>
## `VD-07` Durable Protocol State
<!-- Writing It Down |  | What has to be saved, and what can be learned again -->
Ilse doesn't write down everything, only what she promised. Who called and what the weather was like may be forgotten. For a server, flushing everything is slow and flushing too little is wrong. The test for each variable is one question: **did I tell someone, and would I contradict myself without it?**

| State in S3 | On disk before what? | After losing it |
|---|---|---|
| term and vote | before the answer to a candidate [[9]](#r9) | may vote twice |
| log entries | before the confirmation to the leader [[9]](#r9) | a confirmed entry has one copy less than was counted |
| snapshot (a copy of the whole state, so that old log can go) | before the log it replaces is deleted | history with a hole |
| commit index (how far the log is confirmed) | never | learns it from the leader |
| progress of each follower (a server that takes its entries from the leader) | never | a new leader asks |
| state machine (the data itself), if the log is complete | never | is computed again from the log |
| a lease or lock it holds | nothing helps, because time went on | treats it as lost |

- **A promise can be made by silence.** A lease is a promise that ends by itself after a set time. A follower that granted a leader a [lease](../../coordination-services/leases/README.md) has promised to vote for nobody else until it ends. It says so once and then keeps quiet. If that promise was only in memory, S3 must wait one full lease after its restart before it votes.
- **Not every "no" is free.** "No, I've voted already" repeats what's on the disk. But if the question carried a higher term, S3 moves to that term first, and that belongs on the disk like a vote.

<a id="fm-08"></a>
## `FM-08` Fail-Stop & Crash-Stop
<!-- Fault Models | What others know about the dead | Two models that sound alike, and which algorithms need which -->
Fail-stop is a death certificate. Crash-stop is a phone that nobody answers. In both, a faulty server halts and never returns. The two names are often used for the same thing, but in **fail-stop** the others can *tell* that it has halted. In **crash-stop** they can't: a dead server and a slow one look the same.

A **fault model** is the list of faults that a system promises to stand. Everything that isn't on the list may break it. Schlichting and Schneider defined the fail-stop processor in 1983. At an internal error it halts before the error becomes visible, its volatile memory is lost, and its stable storage stays. A partner can detect the halt, read that storage and continue the work [[3]](#r3). It's an abstraction to be built out of ordinary machines, not a property they have.

| Model | In the village | After the fault | What the others know | Algorithms that live with it |
|---|---|---|---|---|
| Fail-stop | a sign on the door: closed for good | never returns | "S3 is dead", and that's true | primary and backup, chain replication, both with somebody who announces deaths |
| Crash-stop | it rings and rings | never returns | "no answer from S3" | majority protocols as textbooks prove them |
| Crash-recovery | Tarek with the book | returns with its disk | no answer, then a server that's behind | [Raft](../../consensus/raft/README.md), Paxos |
| Crash with amnesia | Tarek with a new book | returns under its old name, with gaps | nothing suspicious | none that lets it vote at once |
| Omission | a line that drops some calls | runs, but some messages are missing | an answer now and then | majority protocols |
| Byzantine | somebody who lies | anything, lies included | nothing | [PBFT](../../consensus/byzantine-fault-tolerance/README.md) |

**What goes wrong if you mix them up.** Two servers are enough under fail-stop: a **primary**, which takes all changes, and a **backup**, which waits to replace it. Now the network between them is cut. Each hears nothing and concludes that the other one is dead. Both accept writes, and the data splits into two histories. The algorithm was right, but the model wasn't.

**How practice builds fail-stop.** Nobody can detect a death from silence, but one can cause it. Three ways are common, and they aren't equally strong:

- **Cut its power** before the new primary starts. Then it's certain.
- **Refuse its writes.** Each new primary gets a higher number, a [fencing token](../../coordination-services/distributed-locks-fencing-tokens/README.md), and the storage turns away everybody who comes with a lower one. The old primary may still run, but it can't do harm there.
- **Wait until its lease has run out.** That's certain only if the clocks of both drift little, and if the old primary can't be held up between looking at its lease and writing. A [pause](../process-pauses/README.md), in which the whole program stands still for seconds without noticing it, breaks this, so a lease goes together with a fencing token.

"Presumed dead" becomes "out of action", and only then does the simple algorithm hold.

<a id="fm-09"></a>
## `FM-09` Crash-Recovery
<!-- Fault Models |  | What a server does between its restart and its first answer -->
Tarek sits down, and before he picks up the phone he reads the book. Real servers do the same. A protocol for them says which variables are on stable storage, and treats a server that restarts like one that was slow for 8 s.

```mermaid
flowchart TB
    A["Power is back"] --> B{"Is this my own disk?"}
    B -->|"no, or empty"| X["Don't vote.<br/>Rejoin as a new member"]
    B -->|yes| C["Read term, vote and log"]
    C --> D{"Does every record<br/>pass its checksum?"}
    D -->|"all but the last, which<br/>was cut short"| E["Cut it off.<br/>It was never promised"]
    D -->|"any other damage"| X
    D -->|yes| F["Start as a follower"]
    E --> F
    F --> G["Fetch what was missed"]
```
*Figure 7: The four pictures of the village as a program. A record that was cut short and one that was damaged later need different answers. How to tell them apart is in [RP-13](#rp-13).*

It starts as a follower, never as the leader that it may have been. Then it has to catch up: in 8 s at 463 entries a second it missed 8 × 463 = 3,704 of them (**calc**).

- **What it buys.** In crash-stop, f counts all servers that *ever* die, and after 3 of 5 the group is finished. Here f counts the servers that are down *at the same time*. All five may restart every month, and even all five at once cost time but no data.
- **Planned restarts are crashes.** 10,000 machines with a new kernel every 30 days are 333 restarts a day (**calc**). While S3 is away, the group of 5 can stand only one more failure. So a rollout restarts one member at a time, and waits until it has caught up, not until its process runs.

<a id="fm-10"></a>
## `FM-10` Omission Faults
<!-- Fault Models |  | A server that runs but misses some messages -->
Between "gone" and "lying" there's a telephone line that drops some calls. The server works correctly and loses messages: a receive buffer that's full, a broken network card, or a firewall (the filter that decides which messages may pass) that's shut in one direction. It's worse than a crash in one respect, because the server goes on acting on what little it hears.

| S3 can | What the others see | Danger |
|---|---|---|
| send, not receive | regular signs of life from a server that never reacts | a leader that nobody can correct |
| receive, not send | silence, as after a crash | S3 counts itself as a voter, the others don't |
| both, but not always | a server that seems alive one moment and dead the next | elections without end |

The remedy is to count a majority on the way out and on the way back. A leader steps down if it hasn't *heard* from a majority for an election timeout, no matter how well its own messages go out. In practice omission needs 2f + 1 servers, like a crash. It's the harder fault all the same. Suppose that every message were sure to arrive within a known time. Then silence would prove a crash, and any number of dead servers could be survived. With servers that lose messages, a working majority would still be needed, at least for the strict form of agreement: nobody ever decides differently, not even a server that fails later [[5]](#r5).

The wider family of half-working machines belongs to [Gray Failures](../../../reliability-performance/failure-modes/gray-failures/README.md), cuts to [Network Partitions](../network-partitions/README.md).

<a id="fm-11"></a>
## `FM-11` Replica Counts by Fault Model
<!-- Fault Models |  | f + 1, 2f + 1 or 3f + 1, by model and by proof -->
How many telephones does the village need if one of them may be out of order? It depends on what "out of order" may mean. All three answers come from one line of arithmetic. Of n servers, f may stay silent, so a server can wait for at most n − f answers. Take two such groups. Together they have 2(n − f) seats, but there are only n servers. So at least 2(n − f) − n = **n − 2f** servers sit in both.

| Model | What the common members must provide | Servers | f = 1 | f = 2 | The condition |
|---|---|---|---:|---:|---|
| Fail-stop | nothing. Nobody waits for the dead, one living copy is enough | f + 1 | 2 | 3 | **somebody else decides who is dead**, and is right |
| Crash, omission | one server that knows both decisions: n − 2f ≥ 1 | 2f + 1 | 3 | 5 | a server that returns still knows what it said |
| Byzantine | one *honest* server among up to f liars: n − 2f ≥ f + 1 | 3f + 1 | 4 | 7 | faults are independent, so not the same bug in all |

By hand for our group: n = 5 and f = 2 give groups of 3, and two of them share 5 − 4 = 1 server. In the example that one is S3. The whole safety of term 8 hangs on it, and that's why its vote must be on disk. With one liar, n = 4 and f = 1: groups of 3 share 4 − 2 = 2 servers, and at most one of the two lies. With only 3 servers the groups of 2 would share a single one, and that could be the liar. Schneider's survey has the f + 1 for fail-stop [[6]](#r6), Lamport, Shostak and Pease proved that fewer than 3f + 1 can't cope with f liars whose messages aren't signed [[7]](#r7).

**The cheap row isn't free, it's shared.** Someone has to know who is dead, and that someone must survive crashes too, so it's a group of 2f + 1. But one such group can serve thousands of data groups. Kafka, a store for streams of messages, works like this. A small group of servers keeps the list of the copies that are up to date, and replicates that list by majority. The messages themselves need only f + 1 copies to survive f failures [[8]](#r8). For f = 2 that's 3 copies instead of 5, or 40 % fewer disks.

The saving has a condition: the list may shrink. If two of three copies fall behind, a message counts as confirmed with a single copy. The setting `min.insync.replicas` forbids that. With a value of 2, and a sender that waits for every copy on the list (`acks=all`), a confirmed message is on two copies at least [[32]](#r32). But then writing stops after 2 failures, where a majority of five would still work. Three disks can't give both.

And what does Kafka do about a copy that comes back with less than it confirmed? It leaves the list, and must fetch everything it lacks before it counts again [[8]](#r8). That's a cure for one forgetful copy. It doesn't help if all copies on the list lose power before a flush.

What does the count do for the time in which the group can't work? Let each server be down 1 % of the time (**set**), independently of the others.

![Seven dots for groups of one to seven servers. From one to two the time without a majority rises, to three it falls steeply, to four it rises again, to five it falls, to six it rises, to seven it falls](./figures/group-sizes.svg)
*Figure 8: An even number is always a step back: a group of four is without a majority twice as long as a group of three. The vertical axis is logarithmic: each line is a tenth of the one above. Computed by models.py.*

```text
$ python3 models.py groups
servers  needed  may fail  can't work   a year
      1       1         0    1.00000%    5,256.0 min
      2       2         0    1.99000%   10,459.4 min
      3       2         1    0.02980%      156.6 min
      4       3         1    0.05920%      311.2 min
      5       3         2    0.00099%        5.2 min
      6       4         2    0.00196%       10.3 min
      7       4         3    0.00003%        0.2 min
two copies, one is enough: 0.010% = 53 min a year
```

By hand for three servers: exactly two down is 3 × 0.01² × 0.99 = 0.000297, all three down is 0.01³ = 0.000001, together 0.0298 %. The last line is the fail-stop row, with a decider that always works.

- **What people get wrong**: "Four servers are safer than three." Four need 3, so they survive one crash like three do, and there are four that can fail.

So one flush protects the only server that both majorities share. How large is the danger if it's left out, what does that flush cost, and what if the disk itself lets you down?

# Level 3: Under the hood
Ilse's telephone with real times, real bytes and a disk that isn't always honest.

<a id="rp-12"></a>
## `RP-12` Reply Before Flush, in Slow Motion
<!-- The Vote | One yes and its bytes | How one server elects two leaders, and how likely that is -->
This is Figure 2 once more, with S2 as Mrs. Boyle, S3 as Ilse and Tarek, and S5 as Mr. Nakamura. Here S3 speaks first. Its flush happens to be one of the slow ones, and the power goes 2 ms after it began.

![Slow motion in ten steps. S3 says yes to S2 while the vote is only in its memory. S2 becomes leader. The power goes and the memory is empty. S3 returns with term 7 on its disk and says yes to S5 in term 8. S5 becomes leader as well](./figures/two-leaders.svg)
*Figure 9: The disk of S3 never changes until the second vote. Every server followed its program. Times by timeline.py.*

```text
$ python3 timeline.py speak
S3 speaks first
      0.0  S2 asks S3 and S4 for a vote in term 8
      0.3  S3 says yes to S2
      1.5  S2 has S2, S3, S4 = 3 votes: leader of term 8
      2.3  S3 loses power
    302.3  S2 has heard only S4 for 300 ms, and steps down
  8,002.3  S3 is back. Its disk says: term 7, voted for S1
  8,100.0  S5 asks S1 and S3 whether they would vote for it
  8,101.5  S5 has written its own vote, and asks S1 and S3 in term 8
  8,101.8  S3 says yes to S5
  8,103.0  S5 has S5, S1, S3 = 3 votes: leader of term 8
           leaders of term 8: 2
```

The same as in the village: at 0.3 Ilse says yes, at 2.3 the doorbell rings, at 8,002.3 Tarek opens the book, at 8,101.8 he says yes. Ten minutes there are 8 seconds here, and Ilse's walk to the pen is 2 ms, so the two aren't to scale.

- **Why the others don't stop it.** S1 led term 7 and had just restarted, so nobody led when S2 asked. S1 and S5 were cut off from S2 and S4. They use PreVote: before a server raises its term, it asks whether it could win at all. So S5 is still in term 7 after 8 s, and asks for term 8, the very number that was given away.
- **S2 has stepped down by then, and that's part of the accident.** A leader sends signs of life all the time. If S2 still did, S3 would hear of term 8 before S5 asks. But for 8 s S2 had only S4, and leaders in etcd resign without a majority. So nobody tells S3 what it has forgotten. S2 tries again as well, for term 9, and could be the first to reach S3. In this run S5 is.
- **Stepping down doesn't undo anything.** As leader S2 has put entries of term 8 into its log, and S5 now does the same with other commands. Raft compares logs by term and number only. When the network is whole again, two entries "term 8, number 83" count as the same one, and the copies differ for good. The [Raft](../../consensus/raft/README.md#ds-18) page follows that up.

With the right order the same power cut is harmless. The program plays both ways in which it can fall:

```text
$ python3 timeline.py write
S3 writes first, its flush takes 3.0 ms
      0.0  S2 asks S3 and S4 for a vote in term 8
      2.3  S3 loses power
  8,002.3  S3 is back. Its disk says: term 7, voted for S1
  8,100.0  S5 asks S1 and S3 whether they would vote for it
  8,101.5  S5 has written its own vote, and asks S1 and S3 in term 8
  8,102.7  S3 says yes to S5
  8,103.0  S5 has S5, S1, S3 = 3 votes: leader of term 8
           leaders of term 8: 1

S3 writes first, its flush takes 0.9 ms
      0.0  S2 asks S3 and S4 for a vote in term 8
      1.2  S3 says yes to S2
      1.2  the vote is on S3's disk
      1.5  S2 has S2, S3, S4 = 3 votes: leader of term 8
      2.3  S3 loses power
    302.3  S2 has heard only S4 for 300 ms, and steps down
  8,002.3  S3 is back. Its disk says: term 8, voted for S2
  8,100.0  S5 asks S1 and S3 whether they would vote for it
  8,100.3  S3 answers S5: no, I'm in term 8 and my vote is given
           leaders of term 8: 1
```

First case: the flush needs 3.0 ms, the power goes in the middle of it, and S2 never heard a yes. S3 is free to vote for S5. Second case: the flush was done after 0.9 ms. S3 has the vote on its disk and refuses S5, which learns from the answer that term 8 is taken, and will ask for term 9. One leader in term 8 each time.

**How likely is it?** If S3 speaks first, the vote is in danger for as long as the flush runs. Flush times are lognormal here: their logarithms follow a bell curve. The median is 0.9 ms, and the spread is ln(12 / 0.9) / 2.326 = 1.113. So 2 ms lie ln(2 / 0.9) / 1.113 = 0.717 standard deviations above the median. Above that are **23.7 %** (**calc**).

![A falling curve: the share of flushes that are still running, against the time since the yes. It starts at 100 percent, passes 50 percent at 0.9 ms, 23.7 percent at 2 ms, which is marked, and 1 percent at 12 ms. A flat line at zero shows the right order](./figures/window.svg)
*Figure 10: Speaking first is a bet that the power stays on for a few more milliseconds. Writing first is no bet. Computed by models.py.*

```text
$ python3 models.py window
power cut after the yes   the flush is still under way
            0.1 ms                  97.6%
            0.5 ms                  70.1%
            0.9 ms                  50.0%
              1 ms                  46.2%
              2 ms                  23.7%
              3 ms                  14.0%
              5 ms                   6.2%
              8 ms                   2.5%
             12 ms                   1.0%
             20 ms                   0.3%
a confirmed log entry is in danger 56% of the time (formula), 56% (simulated)
```

Elections are rare, so a power cut in the milliseconds after a vote is very rare. Two reasons not to rely on that:

- **The same order applies to log entries, and they come all the time.** The last line of the output says: with 463 entries a second, a follower that confirms before it flushes has a confirmed entry in danger 56 % of the time. More than every second power cut would hit one.
- **The right order is cheap here.** A vote usually costs 0.9 ms more, and at most 12 ms in 99 of 100 cases, in an election that starts after 150 to 300 ms of silence.

<a id="rp-13"></a>
## `RP-13` Vote Record & Torn Writes
<!-- The Vote |  | The 24 bytes between one leader and two, and how half of them are recognized -->
What does Ilse's line look like on a real disk? In etcd, the store behind Kubernetes, the promise itself is six bytes: `08 08 10 02 18 51`. The rest is there to notice when the pen stopped halfway.

![The 24 bytes of a record in three rows of eight. First row: the length, 16. Second row: type 3, then the checksum. Third row: the end of the checksum, then term 8, vote 2 and commit 81](./figures/record.svg)
*Figure 11: The whole promise is in the last six bytes. The checksum is Ilse's check mark. It stands before the data here, which makes no difference, because it's computed over all of them. Bytes computed by wal.py.*

| Bytes | Meaning |
|---|---|
| `10 00 00 00 00 00 00 00` | length of the record: 16. The lowest byte comes first |
| `08 03` | field 1, type: 3 = state. Entries of the log have type 2 |
| `10 db 8c fb f4 0c` | field 2, checksum CRC-32C over the data of this record *and all before it in the file* |
| `1a 06` | field 3, data: 6 bytes follow |
| `08 08` | term 8 |
| `10 02` | vote for server 2 |
| `18 51` | commit index 81 (hexadecimal 51 = 5 × 16 + 1) |

The format is protobuf: a number for the field, then its value [[19]](#r19)[[35]](#r35). The program [`wal.py`](wal.py) builds it from etcd's source, and doesn't write a file that etcd would accept, because the records for metadata and snapshots at the start are left out. Real server numbers are longer too: etcd uses 64-bit ones, so the vote takes up to 10 bytes instead of 1.

```text
$ python3 wal.py
the vote: 24 bytes, from byte 504 of the file on
  length   10 00 00 00 00 00 00 00
  type     08 03
  checksum 10 db 8c fb f4 0c
  data     1a 06 | 08 08 10 02 18 51
the first record, with 4 bytes of padding:
           04 00 00 00 00 00 00 84 08 04 10 00 00 00 00 00
what a restart reads (term, vote, commit):
  both sectors written       (8, 2, 81)    end
  only the first             (7, 1, 81)    torn
  only the second            (7, 1, 81)    end
  one bit wrong in byte 300  None          damaged
```

**A torn write** is one of which only a part arrived. Drives write in sectors, here of 512 bytes, and each may have made it or not. The log on this page was filled so that the vote begins at byte 504. So its length lies in one sector and all the rest in the next. The last four lines show what a restart makes of it:

- **Only the first sector arrived.** The length says 16, and then come zeros. The checksum doesn't fit, and one of the 512-byte pieces is nothing but zeros, so etcd takes it for a torn write [[1]](#r1), and its repair cuts the file there [[34]](#r34). That's right, because a record that wasn't flushed was never confirmed to anyone. S3 is in term 7. The test is a good guess and not a proof: a flushed record whose sector turned to zeros later looks the same.
- **Only the second arrived.** The length is zero, which means "the log ends here". The remains behind it are dangerous for the next record, so etcd fills the rest of the file with zeros before it goes on writing [[22]](#r22). [Exercise 2](#by-26) shows what happens without that.
- **One flipped bit in the middle** isn't a torn write. That record was flushed, and it *was* confirmed. S3 must not cut anything here. It lost its memory, see [DK-16](#dk-16).

The code asks for a flush in exactly the cases of [VD-07](#vd-07): when there are new entries, or when the term or the vote changed. A new commit index alone is written, but not flushed [[20]](#r20). And a follower sends its messages only after the function that saves has returned. If that fails, the process ends itself [[21]](#r21).

**The leader may be quicker.** It sends new entries to the followers while its own flush still runs [[21]](#r21). That breaks no rule, because sending an entry promises nothing. What it may not do is count its own copy toward the majority before its flush is back. Votes, and the confirmations of followers, always wait.

<a id="rp-14"></a>
## `RP-14` fsync & the Drive's Own Cache
<!-- The Vote |  | What a flush costs on a real computer, and the fsync that stops too early -->
The computers of the 1950s and 60s hardly had this problem. Their working memory was made of small magnetic rings, and each stayed magnetized in one of two directions, with power or without.

![A board with a woven square of small dark rings in its middle, thin copper wires leading to its edges, and a quarter dollar beside it](./figures/core-memory.jpg)
*Figure 12: Magnetic-core memory with 18 × 24 bits. That's 54 bytes: enough for two votes of 24 bytes, and they'd still be there after a power cut. Photo: Bubba73 \(Jud McCranie\), [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Magnetic-core_memory,_18x24_bits.jpg). Scaled down.*

The Computer History Museum names non-volatile storage as one reason for its success in the 1950s [[23]](#r23). The chips that replaced it are far faster and forget, and there's more than one of them on the way: many drives report a write as done while it's still in a volatile cache of their own. The kernel must order them to empty it, which is part of what fsync does on Linux [[2]](#r2). A drive that ignores the order makes every promise on this page void.

macOS shows the difference, because it has a call for each. `fsync` hands the data to the drive. Only `F_FULLFSYNC` also asks the drive to empty its cache [[38]](#r38). The program [`flushcost.py`](flushcost.py) adds one vote of 24 bytes to a file, in four ways that take turns. An Apple M1 Max, on its internal SSD:

```text
$ python3 flushcost.py
400 rounds, times in microseconds
                             p25       p50       p90       p99   p50 in each quarter of the run
write                       17.2      22.5      57.2     680.7   21 to 23
write + fsync               61.0      73.4     121.6     491.5   68 to 78
write + F_FULLFSYNC      5,058.2   5,406.2   7,204.9  10,473.3   5,309 to 5,995
50 writes, one flush     5,392.3   6,009.6   8,250.2  14,901.5   5,522 to 6,338
mean of one flush 5.8 ms: 172 votes a second one by one, 7,865 in groups of fifty
emptying the cache of the drive as well takes 74 times as long as fsync
```

![Four curves on a logarithmic time axis: write alone and write with fsync lie at the left, below a tenth of a millisecond. Write with F_FULLFSYNC and fifty writes with one flush lie almost on each other at several milliseconds](./figures/flush-cost.svg)
*Figure 13: The two curves on the right are the only safe ones, and they hardly differ. So fifty votes cost little more than one. Measured by flushcost.py on an Apple M1 Max.*

- **A cheap fsync is a warning.** What takes well under 0.1 ms on this computer hasn't been on the flash. The expected order of magnitude for a drive without protected cache is milliseconds, and that's what the full flush shows.
- **The left two curves** end in a tail that changes from run to run, so don't compare them there.
- **The cost belongs to the flush, not to the vote.** Fifty writes with one flush take about as long as one with one. This is called group commit, and it's how a log takes many thousands of entries a second without ever speaking too early. The rule stays the same: no yes before the *common* flush. [Exercise 3](#by-26) builds it.
- **Drives with capacitors** finish their cache after a power loss. For them the third row of the table in [VD-05](#vd-05) says "kept" (see [SSD Internals](../../../hardware-silicon/storage-hardware/ssd-internals/README.md)). They can answer a flush at once. The 0.9 ms of our reference server is a value between the two worlds.
- **A slow disk looks like a dead leader.** While a flush hangs, the server that waits for it answers nobody. etcd's manual asks for flushes below 10 ms at p99 [[13]](#r13). The 12 ms of our reference server are above that, so its operator should watch this number. What it does to elections is in [Raft](../../consensus/raft/README.md#pr-32).

These numbers belong to this laptop. What a flush really guarantees on a given file system is the subject of [fsync & Write Durability](../../../operating-systems-virtualization/input-output/fsync-write-durability/README.md).

<a id="dk-15"></a>
## `DK-15` fsync Errors
<!-- When the Disk Lets You Down | Errors, empty disks, no disks | Why a retry after an error reports success for lost data -->
Ilse's pen scratches over the paper and leaves nothing. She notices, tries again, and this time it feels right. But she wrote on the table. An fsync can fail: the drive reports an error, or a network volume is gone for a moment. The obvious reaction, "try again", is a trap on Linux.

```text
  1. write()    the vote is in the page cache, the page is marked dirty (= not on the disk yet)
  2. fsync()    the drive reports an error  -> EIO. The kernel marks the page CLEAN anyway
  3. fsync()    no dirty pages left to write -> 0, "success"
  4. later      the page is dropped from memory, the next read returns the old sector
```

Rebello and others tested it in 2020. ext4, XFS and Btrfs all mark the page clean after a failed fsync. On ext4 and XFS the program even goes on reading the new data from memory, until the page is dropped. They ran PostgreSQL, LMDB, LevelDB, SQLite and Redis against such errors, and found that no strategy was sufficient in all cases [[10]](#r10). Other systems decided otherwise: FreeBSD keeps the page dirty as long as the device is still there, so that the next fsync tries again [[11]](#r11).

For a voter that gives a rule of three steps:

1. **Don't answer.** A vote whose flush failed was never given.
2. **Don't retry, stop.** An unknown disk state becomes a crash, and the protocol can handle crashes. That's fail-stop, made by hand.
3. **Don't trust the page cache afterwards.** A restarted process may read the record from memory, with a checksum that fits, although the disk has nothing. Rebello and others saw applications recover from such entries, and advise reading what's on the disk [[10]](#r10). So restart the whole machine, or read past the page cache (`O_DIRECT`), before S3 votes again. If something confirmed is missing then, it's a case for [DK-16](#dk-16).

**When a new start of the process is enough.** PostgreSQL restarts only itself, because its data files have a second source: the log, which was flushed before them. Its manual calls recovery from that log the only way to avoid losing data, preferably after the cause is found and faulty hardware is replaced [[12]](#r12). The log of a voter has no second source on the same machine. So for the log itself the third step holds, in PostgreSQL too.

What a wrong answer to this error did to a database is told in [RC-22](#rc-22).

<a id="dk-16"></a>
## `DK-16` Amnesia & Replica Replacement
<!-- When the Disk Lets You Down |  | Why a wiped replica must rejoin as a new member -->
This is Tarek with the new book. S3's drive dies. The operator puts in a new one and starts S3 with its old name and an empty directory. It looks like a restart. It's one of the most dangerous things one can do to the group, because the other four count on what S3 has confirmed.

![Three rows of five servers. First row: S1, S2 and S3 hold entry 81. Second row: S3 is back empty. Third row: S1 and S2 are cut off, S3, S4 and S5 are three votes and none of them has entry 81](./figures/amnesia.svg)
*Figure 14: A payment that three of five had confirmed is gone. Green boxes hold entry 81. Each server followed its program, and S3 looks healthy.*

Count the faults: S1 and S2 are cut off, S3 has forgotten. That's three, and five voters tolerate two. **A replica without its memory is a failed replica, no matter how healthy it looks.**

| What S3 comes back with | In the village | Right way |
|---|---|---|
| its disk, complete | the book | restart and catch up |
| its disk with a torn last record | "Sat 8: Bo" | cut the record, restart and catch up |
| an empty disk | a new book | remove S3 from the group, add a new member with a new identity |
| a backup, or an old snapshot of the virtual machine | last month's copy of the book | the same. Its past is older than its promises |

**The order matters.** With S3 dead, 4 of 5 are alive. Remove it first: 4 voters, a majority is 3, one more may fail. Add the new one first: 6 voters, a majority is 4, and until the newcomer works none may fail. The etcd manual advises the same, and shows how a group of 3 locks itself out with one mistyped address of the new member [[13]](#r13). Better still, the newcomer first learns the log without a vote.

**A shortcut that was wrong.** Google's Chubby lets a replica with a damaged disk rejoin under its name, but without a vote, until it has watched one complete round of Paxos that began after its return. A marker outside the machine tells an empty disk from a new replica [[14]](#r14). Ten years later Michael and others showed a gap: the waiting stops the replica from accepting twice, but not from breaking a promise it gave to a new leader before the crash [[15]](#r15). The new identity has no such gap, because a new member never promised anything.

- **Protect yourself**: a server that finds an empty directory although it's listed in the group must refuse to start. Scripts that "repair" a server by deleting its data turn a crash into amnesia.
- **That check doesn't see an old disk.** A restored backup has the right name on it and all the promises up to its date. Nothing on the disk can show that it's old. So whoever restores a voter from a copy has to remove it from the group and add a new member.

<a id="dk-17"></a>
## `DK-17` Diskless Recovery (VR)
<!-- When the Disk Lets You Down |  | How Viewstamped Replication relearns its state from the others -->
Could Tarek do without the book, and ask around the village what Ilse has promised? Viewstamped Replication, in its version of 2012, keeps everything in memory. A replica that returns knows nothing, takes part in nothing, and asks the others first [[16]](#r16). (A **view** there is what a term is in Raft.)

1. S3 sends `RECOVERY` with a fresh random number to all.
2. The others answer with the number and their view. The primary adds its log.
3. S3 waits for f + 1 = 3 answers with its number, including one from the primary of the newest view, installs that log, and only then takes part again. The number keeps out answers to an earlier recovery.

```mermaid
sequenceDiagram
    participant S3 as S3 (empty)
    participant P as S2, primary
    participant S4 as S4
    S3->>P: RECOVERY, number 77
    S3->>S4: RECOVERY, number 77
    S4->>S3: number 77, view 8
    P->>S3: number 77, view 8,<br/>and the whole log
    Note over S3: a third answer,<br/>then it takes<br/>part again
```
*Figure 15: Tarek asks around. Until three have answered he promises nothing. The number 77 is an example. After the paper of 2012.*

- **What it saves**: the flush of 0.9 ms per write. **What it costs**: if all replicas fail at once, the state is lost, unless some of it is on disk. The authors rely on independent failures and battery-backed power for that.
- **It has a hole.** The paper of Michael and others found that three published protocols without disks, this one included, can lose finished operations: a replica that answers and then crashes again still counts in the quorum, the group of answers that's enough. Their repair is a vector that counts the restarts of each replica, so that answers from before a restart no longer count [[15]](#r15). Without a flush, recovery is a protocol of its own, and hard to get right.

<a id="pd-18"></a>
## `PD-18` Power-Loss Testing
<!-- Production | Crashes on purpose, and together | Why kill -9 tests find less than pulled plugs -->
To know whether Ilse writes first, you have to call her away at the right moment, and take her head and not only her chair. A test finds only the losses that it can cause. Read the table of [VD-05](#vd-05) backwards: which row does your test empty?

| Test | Destroys | Finds | Is blind to |
|---|---|---|---|
| `kill -9` at random moments | memory of the process | steps that belong together but were saved apart | every missing fsync |
| panic or hard reset of a virtual machine | and the page cache | missing fsync, wrong order of files | the cache of the drive |
| LazyFS, a file system that forgets what wasn't flushed | exactly the unflushed writes, on command | missing fsync, repeatably | drives that lie |
| cutting the power | everything volatile | drives that lie as well | rare moments, because each try takes minutes |

`kill -9` isn't useless, and two of the cases below show both sides: it was enough to reproduce the error of etcd ([RC-21](#rc-21)), and it could never have shown the main one of NATS ([RC-23](#rc-23)). [Break It](#by-25) lets you see the blindness yourself.

A pulled plug for a single database is the subject of [Durability](../../../data-storage/acid/durability/README.md).

<a id="pd-19"></a>
## `PD-19` Crash-Only Restarts
<!-- Production |  | Why a server should have one way to start, and it is the one after a crash -->
Tarek does the same whether Ilse said goodbye or not: he reads the book. A server that shuts down in an orderly way and one that lost power should start through the same code. Then the path that matters most is used at every rollout, 333 times a day in the fleet of [FM-09](#fm-09), and not only on the worst day of the year. Candea and Fox proposed exactly that in 2003, as *crash-only software*: stopping is crashing, and starting is recovering [[36]](#r36).

- **What an orderly shutdown may still do** is save time: hand over the leadership, write a snapshot so that the next start reads less log. Nothing may *depend* on it.
- **A start that takes longer than the patience of whoever watches it** is a loop. Say that the log needs 90 s to read, and the health check kills the process after 60 s (both **set**, for this example only). Then it never comes up. Measure the start with a full log, not with an empty one.
- **The crash that returns.** If a certain log entry makes the program crash, the restart reads it again and crashes again. That's no longer a crash fault but a bug in all replicas at once, and it leads to the next topic.

<a id="pd-20"></a>
## `PD-20` Correlated Crashes
<!-- Production |  | When all replicas lose the same bytes at the same moment -->
Five villages with five Ilses are safe from one doorbell. They aren't safe from a storm that takes down all the telephone lines. "Three copies in memory are as good as one on disk" needs two conditions: the three don't die together, and none of them comes back and votes without its copy. This topic is about the first, [RC-23](#rc-23) shows the second. The calculation with independent crashes looks wonderful and is worthless.

By hand: each server is down 8 s a month, 8 / 2,592,000 = 3.1 × 10⁻⁶ of the time. Three particular ones at once: (3.1 × 10⁻⁶)³. There are 10 ways to choose 3 of 5, which makes 2.9 × 10⁻¹⁶ of the time, 9 nanoseconds a year. Now let one crash in 1,000 have a cause that hits all five (**set**), such as a power cut, a kernel bug or a bad release. Then all five are down in 3.1 × 10⁻⁹ of the time, **ten million times more often**. The shared cause *is* the risk, and the independent part can be left out.

![A falling line: seconds per year in which a majority is down, against how rare a common cause is. At one crash in a thousand it stands at 0.1 seconds. At one in ten billion it meets the flat line of chance alone, at 9 nanoseconds](./figures/together.svg)
*Figure 16: Chance alone is so small that one shared crash in ten billion already doubles it. Computed by models.py.*

```text
$ python3 models.py together
one server is down 3.1e-06 of the time
three of five by chance: 2.9e-16 of the time = 9 ns a year
one crash in 10,000,000,000 hits all five: 3.1e-16 of the time = 9.7e-09 s a year, 1 times as much
one crash in      1,000,000 hits all five: 3.1e-12 of the time = 9.7e-05 s a year, 10,498 times as much
one crash in          1,000 hits all five: 3.1e-09 of the time = 0.097 s a year, 10,497,600 times as much
one crash in            100 hits all five: 3.1e-08 of the time = 0.97 s a year, 104,976,000 times as much
```

| Shared cause | What dies in all five | What saves you |
|---|---|---|
| power of one zone | with 2 + 2 + 1 servers at most two of them | the third zone |
| power of the building, if all five are in it | everything unflushed | flush before the answer |
| a release or a setting, rolled out everywhere | all processes, not the page cache | one member at a time, with a pause |
| the same poisoned input | every process that applies it, again after each restart | [State Machine Replication](../../consensus/state-machine-replication/README.md) |

- **For S3 that means**: the flush before the answer isn't only there for the day on which S3 dies alone. It's there for the day on which nobody remembers.
- **The decision is legitimate either way.** Not flushing is a fair trade for a stream of clicks. It has to be a decision, in a sentence that names the shared cause: "If the building loses power, the last 2 minutes are gone."

Common causes across a whole system are treated in [Correlated Failures](../../../reliability-performance/failure-modes/correlated-failures/README.md).

<a id="rc-21"></a>
## `RC-21` etcd 3.5 Data Inconsistency, 2021 to 2022
<!-- Real Cases | What broke in the world | How saving a number a moment too early made a server skip a change -->
**What people saw.** Users of etcd 3.5 (the fault was in 3.5.0 to 3.5.2) reported members of one cluster that held different data. The first report in the project's timeline is from December 1, 2021. The maintainers write that they know of no user who reported corruption in production, and that no user had switched on the check for it, because it was still marked as experimental [[17]](#r17).

**What happened inside.** etcd keeps its data twice: in the log, and in a database file that's built from the log. The file also stores the number of the last entry that it contains, so that a restart knows where to go on. The change and the number have to be saved in one step. Since a refactoring in 3.5.0 a periodic save could write the new number a moment before the change itself.

```mermaid
sequenceDiagram
    participant W as Log
    participant E as etcd
    participant D as Database file
    W->>E: entry 82
    E->>E: in memory:<br/>last applied = 82
    Note over E,D: the periodic save falls<br/>into this moment
    E->>D: last applied = 82
    Note over E: crash
    D->>E: restart: last applied = 82
    Note over E,D: entry 82 counts as done<br/>and is skipped for good
```
*Figure 17: The window is tiny, and it needs a crash inside it. Our entry 82 stands for any entry. After the postmortem of etcd.*

**The cause** was that order, in a hook that ran with every save. The project reproduced it by killing a member with SIGKILL (`kill -9`) under high load. The postmortem says that the reports had one thing in common, high memory pressure, with etcd running out of memory from time to time.

**What was changed.** Corruption was confirmed on March 25, 2022, a statement went out on March 29, and version 3.5.3 with the fix came on April 24, 2022. The postmortem also names the tests that should have found it: they existed, but nobody maintained them [[17]](#r17).

The rule is that of [VD-07](#vd-07): a number that says "done up to here" is a promise about other data, so both go to the disk in one step. In the village: Ilse ticked the line off before she had written the name.

<a id="rc-22"></a>
## `RC-22` PostgreSQL & fsync, 2018
<!-- Real Cases |  | How a second try turned an error message into lost data -->
**What people saw.** A user had corrupted data in PostgreSQL after an error of the storage below it. At the end of March 2018 Craig Ringer reported the reason to the developers' mailing list [[25]](#r25)[[27]](#r27).

**What happened inside.** PostgreSQL writes changes to its log first, and later to the data files. From time to time a **checkpoint** makes sure that the data files are on the disk, and from then on the older log isn't needed. In Ringer's words the failure went like this:

| Step | PostgreSQL | Linux with XFS |
|---:|---|---|
| 1 | writes blocks into the page cache | tries to write them out, the storage fails |
| 2 | fsync, as part of the checkpoint | returns the error EIO, and clears the mark of the error |
| 3 | the checkpoint counts as failed. Right so far | |
| 4 | tries the checkpoint again, with a new fsync | success: nothing is waiting anymore |
| 5 | the checkpoint is complete, recovery will start behind it | the blocks never reached the disk |

**The cause** was a difference between two sentences. PostgreSQL took a successful fsync for "everything since the last *successful* fsync is on the disk". It means "everything since the last fsync" [[25]](#r25). PostgreSQL had relied on the retry for 20 years [[10]](#r10). The kernel developers explained their side too: the most common cause of such errors is a USB stick that somebody pulls out, and pages that can never be written can't be kept forever [[27]](#r27).

**What was changed.** Since the updates of February 14, 2019 (11.2 and its siblings back to 9.4) a failed flush of a data file ends in a PANIC: the server crashes on purpose and rebuilds its pages from the log [[11]](#r11)[[26]](#r26). The rebuilt pages are written and flushed anew, so the failed ones don't matter. That needs an error that is reported in time. With ext4 in its mode `data=journal`, the fsync that fails can report success, and only the next one the error. By then the checkpoint is complete and the log behind it is gone, so the PANIC comes too late [[10]](#r10). If the flush of the *log* fails, the restart is less safe: Rebello and others found a case in which PostgreSQL accepted a log entry that was only in the page cache [[10]](#r10). The switch `data_sync_retry` brings the old behavior back. It's off by default, and the manual says why: the second attempt may be reported as successful although the data is lost [[12]](#r12).

A deliberate crash was the cure for the data files, because a crash is the one fault for which the database has a plan ([DK-15](#dk-15)). In the village: the second stroke of the pen felt fine because the first one had already used up the warning.

<a id="rc-23"></a>
## `RC-23` NATS JetStream 2.12.1, 2025
<!-- Real Cases |  | What a flush every two minutes means when the power goes -->
**What people saw.** NATS is a messaging system, and JetStream is its part that keeps messages on several servers. The testers of Jepsen simulated power failures with LazyFS, and published their report in December 2025. In one run 131,418 of 930,005 messages were gone, about 30 seconds of writes [[18]](#r18). That's 14.1 % of all messages in the run (**calc**).

**What happened inside.** By default JetStream confirms a message at once and flushes every two minutes. It relies on its replicas. Hitting all of them in the same moment isn't even necessary. According to the report it's enough that single servers fail within a few seconds of each other. In another run a series of such single failures, in the first two minutes, made NATS delete the whole stream. The report goes further: a single power cut can be enough. The testers showed it with five servers, and helped the bad moment along by pausing some of them. In this run the flush interval was set to 10 s, to keep the test short [[37]](#r37).

![Three rows of five servers. First row: n1 and n2 are paused, n3, n4 and n5 confirm writes. Second row: n3 loses power and returns without the unflushed writes. Third row: n4 and n5 are paused, n1, n2 and n3 are a majority that lacks the writes](./figures/one-cut.svg)
*Figure 18: One power cut, and about five seconds of confirmed writes were missing on n1 and n2. Green boxes hold the writes. After issue 7567 of the NATS server.*

Compare it with Figure 14: it's the same picture, with a power cut instead of a new disk. A server that returns without its unflushed data has amnesia. Which server lost which writes wasn't always as tidy as in the drawing. In a run of the same kind records were missing on other servers too, which the report calls odd and doesn't explain.

**The cause** was a default, not a slip in the code. The documentation of the setting did say that JetStream relies on replication for data after a crash of the operating system. The promise to users said "successfully persisted".

**What was changed.** NATS documented the risk [[18]](#r18). The maker Synadia writes that version 2.12.3 has improvements that came out of the findings. It also explained the choice between speed and safety, and advises servers in several zones, or `sync_interval: always` where a loss must be avoided [[29]](#r29). In the code of version 2.15.0 the default is still two minutes [[28]](#r28). The issue about the single power cut was still open in December 2026 [[37]](#r37).

```text
$ python3 nats.py
lost 131,418 of 930,005 messages = 14.1 %
the shop of this page, 463 events a second: up to 55,560 confirmed events between two flushes
```

In the village: Ilse says yes all day and writes everything down in the evening. It works, as long as the other villages remember what she said.

# Build your own
You write Ilse, her book and the doorbell. Save each block under the name in the command below it, all in one folder, because each step uses the ones before. They need only Python 3.9 and finish in under a second. They're also in `build/`.

<a id="by-24"></a>
## `BY-24` A Voter That Can Be Stopped Anywhere
<!-- Build Your Own | Start here | Five small programs, from the lost yes to the lost book -->
**Step 1: say first, write later.** A disk has two places, and a power cut empties one of them. The voter is a generator: after each instruction it hands back control with `yield`, and there it can be stopped.

```python
# Step 1: a voter that says yes first and writes afterwards. The power goes in between.
class Disk:
    def __init__(self):
        self.cache, self.flash = [], []        # what write() accepted, and what a flush made safe
    def write(self, line):
        self.cache.append(line)
    def flush(self):
        self.flash += self.cache
        self.cache = []
    def power_cut(self):
        self.cache = []

class Voter:
    def __init__(self, disk):                  # a start: the head is empty, so read the book
        self.disk, self.head = disk, dict(disk.flash)
    def ask(self, term, who, say):             # one instruction, then a yield: here it can be stopped
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        say("yes");                       yield "say yes"
        self.disk.write((term, who));     yield "write"
        self.disk.flush();                yield "flush"

if __name__ == "__main__":
    disk = Disk()
    ilse = Voter(disk).ask(8, "S2", lambda word: print("S3 to S2:", word))
    print("done:", next(ilse))
    print("done:", next(ilse))
    disk.power_cut()
    print("power cut. On the disk:", disk.flash)
    for _ in Voter(disk).ask(8, "S5", lambda word: print("S3 to S5:", word)):
        pass
```
```text
$ python3 step1.py
done: remember
S3 to S2: yes
done: say yes
power cut. On the disk: []
S3 to S5: yes
```

The line of Mrs. Boyle is missing, and Tarek says yes to Mr. Nakamura.

**Step 2: ring the doorbell everywhere.** One unlucky stop proves little about the others. So stop after no instruction, after one, after two and so on, and count the leaders each time.

```python
# Step 2: stop S3 after every single instruction, and count the leaders of term 8.
from step1 import Disk, Voter

def leaders(voter, stop, crash="power_cut"):
    disk, votes = Disk(), {"S2": 2, "S5": 2}   # S2 has S2 and S4, S5 has S5 and S1. S3 decides
    def say_to(who):
        def say(word):
            votes[who] += word == "yes"
        return say
    vote = voter(disk).ask(8, "S2", say_to("S2"))
    done = "nothing"
    for _ in range(stop):
        done = next(vote)
    getattr(disk, crash)()                     # S3 dies here
    for _ in voter(disk).ask(8, "S5", say_to("S5")):
        pass                                   # it's back, and S5 asks
    return done, [who for who, n in votes.items() if n >= 3]

def table(voter):
    wrong = 0
    for stop in range(5):
        done, won = leaders(voter, stop)
        wrong += len(won) > 1
        print(f"stopped after {done:9} leaders of term 8: {' and '.join(won) or 'none'}")
    return wrong

if __name__ == "__main__":
    wrong = table(Voter)
    print(f"{wrong} of 5 stops give two leaders")
    assert wrong == 2
```
```text
$ python3 step2.py
stopped after nothing   leaders of term 8: S5
stopped after remember  leaders of term 8: S5
stopped after say yes   leaders of term 8: S2 and S5
stopped after write     leaders of term 8: S2 and S5
stopped after flush     leaders of term 8: S2
2 of 5 stops give two leaders
```

Two stops of five are fatal: between "say yes" and "flush". After the flush all is well again. A test that stops at a random moment would have to hit that gap. Here nothing is random.

**Step 3: write first.** The same four instructions, in Ilse's new order.

```python
# Step 3: the same instructions in the right order. First on the disk, then out of the house.
from step1 import Disk, Voter
from step2 import table

class Careful(Voter):
    def ask(self, term, who, say):
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        self.disk.write((term, who));     yield "write"
        self.disk.flush();                yield "flush"
        say("yes");                       yield "say yes"

if __name__ == "__main__":
    wrong = table(Careful)
    print(f"{wrong} of 5 stops give two leaders")
    assert wrong == 0

    disk, heard = Disk(), []                   # stopped between flush and yes: S2 never got its answer
    vote = Careful(disk).ask(8, "S2", heard.append)
    for _ in range(3):
        next(vote)
    disk.power_cut()
    for _ in Careful(disk).ask(8, "S2", heard.append):
        pass
    print("S2 asks a second time and hears:", heard[0])
    assert heard == ["yes"]
```
```text
$ python3 step3.py
stopped after nothing   leaders of term 8: S5
stopped after remember  leaders of term 8: S5
stopped after write     leaders of term 8: S5
stopped after flush     leaders of term 8: none
stopped after say yes   leaders of term 8: S2
0 of 5 stops give two leaders
S2 asks a second time and hears: yes
```

No stop gives two leaders. The fourth line is the price: S3's vote is on the disk, but S2 never heard of it, and S5 is refused. Term 8 has no leader, and the next election takes term 9. The last line shows the way out for S2: it asks again and hears yes, because the same vote for the same server isn't a second promise.

**Step 4: the check mark.** Now the book is a real sequence of bytes. S3 has voted for S2 in term 8, flushed and said. Then it writes a vote for term 10, and the power goes after 0 bytes, after 1, after 2 and so on. (On a real drive the pieces are 512 bytes. In this toy they are single bytes.)

```python
# Step 4: the pen stops in the middle of a line. A check mark at its end tells whole lines from half ones.
import re, zlib

SAFE = b"term=8 vote=S2"                       # flushed, and said
NEXT = b"term=10 vote=S1"                      # the power goes while this line is written

def plain(line):
    return line
def marked(line):
    return line + b" %08x" % zlib.crc32(line)

def read_plain(line):
    return line
def read_marked(line):
    text, _, mark = line.rpartition(b" ")
    return text if mark == b"%08x" % zlib.crc32(text) else b""

def restart(book, read):                       # the last line that says something counts
    term, vote = 0, None
    for line in book.split(b"\n"):
        found = re.match(rb"term=(\d+)(?: vote=(\w+))?", read(line))
        if found:
            term, vote = int(found[1]), found[2]
    return term, vote

def says_yes(state, term, who):                # Raft's rule: no old term, and one vote per term
    return term > state[0] or (term == state[0] and state[1] in (None, who))

def cuts(write, read):
    broken = []
    for n in range(len(write(NEXT)) + 1):      # n bytes of the new line reached the disk
        state = restart(write(SAFE) + b"\n" + write(NEXT)[:n], read)
        if says_yes(state, 8, b"S5"):
            broken.append(f"  cut after {n:2} bytes: S3 reads term {state[0]}, and gives term 8 away again")
        elif state[1] not in (None, b"S1", b"S2"):
            broken.append(f"  cut after {n:2} bytes: S3 reads a vote for '{state[1].decode()}', whom nobody knows")
    return n + 1, broken

if __name__ == "__main__":
    for name, write, read in (("without a check mark", plain, read_plain), ("with a check mark", marked, read_marked)):
        n, broken = cuts(write, read)
        print(f"{name}: {len(broken)} of {n} cuts are misread")
        print("".join(line + "\n" for line in broken), end="")
    assert not broken
```
```text
$ python3 step4.py
without a check mark: 2 of 16 cuts are misread
  cut after  6 bytes: S3 reads term 1, and gives term 8 away again
  cut after 14 bytes: S3 reads a vote for 'S', whom nobody knows
with a check mark: 0 of 25 cuts are misread
```

After 6 bytes the line reads `term=1`. The reader believes it, falls back from term 8 to term 1, and gives term 8 away for the second time. **A half line can destroy an older promise that was safe on the disk.** With a check mark all cuts are recognized.

**Step 5: the lost book.** An empty disk and a new server look the same. So the book gets a line 0 that says whose it is, written once when the group is founded.

```python
# Step 5: the book is gone. An empty disk must not be taken for a book without promises.
from step1 import Disk
from step3 import Careful

MEMBERS = {"S1", "S2", "S3", "S4", "S5"}       # kept by the group, not by S3

class Lost(Exception):
    pass

def first_start(name, disk):                   # only once, when the group is founded
    disk.write((0, name))                      # line 0 says whose book this is
    disk.flush()
    return Careful(disk)

def start(name, disk):                         # every later start
    if name in MEMBERS and (0, name) not in disk.flash:
        raise Lost(f"{name} is a member, but this disk isn't its book. Remove {name}, add a new member.")
    return Careful(disk)

def ask(voter, term, who):
    heard = []
    for _ in voter.ask(term, who, heard.append):
        pass
    return heard[0]

if __name__ == "__main__":
    disk = Disk()
    print("S3 to S2:", ask(first_start("S3", disk), 8, "S2"))
    disk.power_cut()
    print("restart with its disk. S3 to S5:", ask(start("S3", disk), 8, "S5"))
    print("restart with a new disk, no question asked. S3 to S5:", ask(Careful(Disk()), 8, "S5"))
    try:
        start("S3", Disk())
        raise SystemExit("this must not happen")
    except Lost as reason:
        print("restart with a new disk, with the check:", reason)

    disk = Disk()                              # and a disk that isn't empty, but old
    voter = first_start("S3", disk)
    backup = Disk()
    backup.flash = list(disk.flash)            # copied before the vote
    ask(voter, 8, "S2")
    print("restart with a backup from yesterday, with the check. S3 to S5:", ask(start("S3", backup), 8, "S5"))
```
```text
$ python3 step5.py
S3 to S2: yes
restart with its disk. S3 to S5: no
restart with a new disk, no question asked. S3 to S5: yes
restart with a new disk, with the check: S3 is a member, but this disk isn't its book. Remove S3, add a new member.
restart with a backup from yesterday, with the check. S3 to S5: yes
```

The list `MEMBERS` belongs to the group, and not to S3. A server that has forgotten everything can't know that it has forgotten something.

The last line is a warning. S3 gets a copy of its own disk that's older than its vote. Line 0 is there, the check passes, and term 8 is given away a second time. No program on S3 can notice that. Only the person who restores the copy knows, and has to add a new member instead.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | A test that never fails, and a retry that lies -->
**Delete the flush.** Somebody finds the voter too slow and takes out `self.disk.flush()`. The tests kill the process with `kill -9` at every instruction. What do they say?

```python
# Break it 1: somebody deletes the flush. Which test notices?
from step1 import Disk, Voter
from step2 import leaders
from step3 import Careful

class NoFlush(Voter):
    def ask(self, term, who, say):
        if self.head.get(term, who) != who:
            say("no")
            return
        self.head[term] = who;            yield "remember"
        self.disk.write((term, who));     yield "write"
        say("yes");                       yield "say yes"

def kill_9(self):                              # the process dies. The kernel writes its cache out later
    self.flush()
Disk.kill_9 = kill_9

print(f"{'':17}{'kill -9':>10}{'power cut':>12}")
found = {}
for name, voter, steps in (("say, then write", Voter, 4), ("write, no flush", NoFlush, 3), ("write, flush, say", Careful, 4)):
    for crash in ("kill_9", "power_cut"):
        found[name, crash] = sum(len(leaders(voter, stop, crash)[1]) > 1 for stop in range(steps + 1))
    print(f"{name:17}{found[name, 'kill_9']:>10}{found[name, 'power_cut']:>12}")
print("stops with two leaders in term 8")
assert found["write, no flush", "kill_9"] == 0 and found["write, no flush", "power_cut"] == 1
```
```text
$ python3 break1.py
                    kill -9   power cut
say, then write           1           2
write, no flush           0           1
write, flush, say         0           0
stops with two leaders in term 8
```

The middle row is the one to remember. With `kill -9` the voter without a flush is as good as the correct one: 0. Only the power cut tells them apart. Even the voter that speaks before it writes gets away with one of its two fatal stops, because after `write()` the kernel keeps the bytes.

**Try the flush again.** The disk fails once, like the storage in [RC-22](#rc-22).

```python
# Break it 2: the flush fails once, and the voter tries again. The disk behaves like Linux with ext4 or XFS.
from step1 import Disk
from step3 import Careful

class SickDisk(Disk):
    failures = 1
    def flush(self):
        if self.failures:
            self.failures -= 1
            self.cache = []                    # the pages count as clean now, although nothing was written
            raise OSError(5, "Input/output error")
        super().flush()

class Retry(Careful):
    def ask(self, term, who, say):
        for step in super().ask(term, who, say):
            yield step
            if step == "write":
                try:
                    self.disk.flush()
                except OSError as error:
                    print("  flush:", error.strerror, "- so once more")

def run(voter):
    disk, leaders = SickDisk(), []
    def asks(who):
        try:
            for _ in voter(disk).ask(8, who, lambda word: word == "yes" and leaders.append(who)):
                pass
        except OSError as error:
            print("  flush:", error.strerror, "- S3 stops without an answer")
    asks("S2")
    disk.power_cut()
    asks("S5")
    print("  S3 said yes to", " and ".join(leaders))
    return leaders

print("try again:")
assert run(Retry) == ["S2", "S5"]
print("stop:")
assert run(Careful) == ["S5"]
```
```text
$ python3 break2.py
try again:
  flush: Input/output error - so once more
  S3 said yes to S2 and S5
stop:
  flush: Input/output error - S3 stops without an answer
  S3 said yes to S5
```

The second flush had nothing left to write and reported success. The voter that stops never said yes to S2, so nothing is broken. The toy forgets the failed record at once. A real Linux may go on showing it from memory, and that's why [DK-15](#dk-15) asks for more than a new start of the process.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Three tasks from easy to hard, with answers that run -->
**1. The candidate's own vote.** S3 now does everything right. But S2, which wants to lead, counts its vote for itself before it's on its disk. It wins with S3 and S4, loses power, and comes back. Can term 8 get two leaders?

<details><summary>Answer</summary>

Yes. A candidate is a voter too, and its first vote goes to itself. After the restart S2 has forgotten it and votes for S5, which has S1 already.

```python
# Exercise 1: S3 does everything right. But S2 asks for votes before its vote for itself is on the disk.
from step1 import Disk, Voter
from step3 import Careful

def term_8(own_vote):
    disks = {name: Disk() for name in ("S1", "S2", "S3", "S4", "S5")}
    votes = {"S2": 0, "S5": 0}
    def ask(voter, name, who, stop=9):
        def say(word):
            votes[who] += word == "yes"
        for n, _ in enumerate(voter(disks[name]).ask(8, who, say), 1):
            if n == stop:
                return
    ask(own_vote, "S2", "S2", stop=2 if own_vote is Voter else 4)   # it counts itself and goes on
    ask(Careful, "S3", "S2")
    ask(Careful, "S4", "S2")
    disks["S2"].power_cut()                    # S2, the new leader, loses power and comes back
    for name in ("S5", "S1", "S2"):
        ask(Careful, name, "S5")
    return votes

for name, own_vote in (("S2 speaks first", Voter), ("S2 writes first", Careful)):
    votes = term_8(own_vote)
    print(f"{name}: S2 got {votes['S2']} votes, S5 got {votes['S5']}")
assert term_8(Voter) == {"S2": 3, "S5": 3} and term_8(Careful) == {"S2": 3, "S5": 2}
```
```text
$ python3 ex1.py
S2 speaks first: S2 got 3 votes, S5 got 3
S2 writes first: S2 got 3 votes, S5 got 2
```

</details>

**2. Behind the torn line.** S3 restarts, finds a torn last line, ignores it as it should, and adds its next vote to the end of the file. Every line has a check mark. What goes wrong at the restart after that?

<details><summary>Answer</summary>

The new line sticks to the torn one, and together they have no valid check mark. So a vote that was flushed and said is ignored. The tail has to be cut off *before* anything new is written. etcd does that, see [RP-13](#rp-13).

```python
# Exercise 2: after a torn line S3 goes on writing right behind it. Every line has its check mark.
from step4 import marked, read_marked, restart, says_yes

TORN = marked(b"term=8 vote=S2") + b"\n" + marked(b"term=9 vote=S1")[:11]

def go_on(book, cut_tail):
    if cut_tail:                               # drop what has no check mark
        lines = book.split(b"\n")
        while lines and not read_marked(lines[-1]):
            lines.pop()                        # only from the end: damage in the middle is another matter
        book = b"".join(line + b"\n" for line in lines)
    return book + marked(b"term=9 vote=S2") + b"\n"      # flushed, and then said

for name, cut_tail in (("writes on", False), ("cuts the tail first", True)):
    state = restart(go_on(TORN, cut_tail), read_marked)
    again = says_yes(state, 9, b"S5")
    print(f"{name}: after the next restart S3 knows term {state[0]}, and would {'also vote for S5' if again else 'refuse S5'} in term 9")
    assert again is not cut_tail
```
```text
$ python3 ex2.py
writes on: after the next restart S3 knows term 8, and would also vote for S5 in term 9
cuts the tail first: after the next restart S3 knows term 9, and would refuse S5 in term 9
```

</details>

**3. Fifty votes, one flush.** S3 is a member of fifty groups, and all of them elect at once. One flush per vote is slow. Write a version with a single flush, and prove for every possible stop that no yes left the house without its line on the disk.

<details><summary>Answer</summary>

Write all lines, flush once, then say all fifty. The proof tries every stop: 3 instructions for each vote one by one, or 50 + 1 + 50 for the group, and each time the stop after nothing.

```python
# Exercise 3: fifty questions at once, for fifty groups. One flush for all, and still no yes too early.
from step1 import Disk

class Counting(Disk):
    flushes = 0
    def flush(self):
        super().flush()
        self.flushes += 1

def batch(disk, questions, say):
    for group, who in questions:
        disk.write((group, 8, who));      yield
    disk.flush();                         yield
    for question in questions:
        say(question);                    yield

def one_by_one(disk, questions, say):
    for question in questions:
        yield from batch(disk, [question], say)

QUESTIONS = [(group, "S2") for group in range(50)]
for way in (one_by_one, batch):
    stops = 0
    while True:                                # stop after 0, 1, 2 ... instructions
        disk, said = Counting(), []
        run = way(disk, QUESTIONS, said.append)
        ended = sum(1 for _, _ in zip(range(stops), run)) < stops
        disk.power_cut()
        for group, who in said:                # every yes that left the house is in the book
            assert (group, 8, who) in disk.flash
        if ended:
            break
        stops += 1
    print(f"{way.__name__:10} {disk.flushes:3} flushes, {stops:4} stops tried, no yes without its line")
```
```text
$ python3 ex3.py
one_by_one  50 flushes,  151 stops tried, no yes without its line
batch        1 flushes,  102 stops tried, no yes without its line
```

What it makes worse: the first of the fifty waits until the last line is written. And one failed flush now fails fifty votes.

</details>

The page's other programs print the tables of Level 2 and 3: `kill9.py`, `models.py`, `timeline.py`, `wal.py`, `nats.py`, and `flushcost.py`, which measures your own disk.

# Reference

For looking things up: the usual mistakes, the words, and the sources.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right, and what is true -->
| Sentence | What's true |
|---|---|
| "We tested it with `kill -9`, so our writes are durable." | That test can't see a missing fsync. The page cache survives the process ([BY-25](#by-25)) |
| "It's written, `write()` came back without an error." | It's in the memory of the kernel. Only a flush without an error makes it durable |
| "The flush failed, so we try again." | On Linux the second one may report success for data that's gone. Stop, and before the next vote read what's really on the disk, past the page cache |
| "With three replicas we don't need fsync." | A server that lost its unflushed copy can form a majority with others that never had one. One power cut was enough for that ([RC-23](#rc-23)) |
| "The server is back and green, so all is well." | A server that comes back with an empty disk is a failed one that looks healthy |
| "Four servers are safer than three." | They survive one crash as well, and are without a majority for twice as long |
| "Fail-stop and crash-stop are the same." | In fail-stop the others know for certain. That saves f servers, and somebody has to provide the certainty |
| "A torn last record means that the disk is corrupt." | It's the normal trace of a power cut. It was never promised, so it's cut off. Damage in the middle is another matter |
| "The chance that three servers fail at once is one in millions of billions." | That's chance alone. Common causes are what happens |

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | Terms with their place in the village -->
| Term | Meaning | In the village |
|---|---|---|
| Fault model | the list of faults a protocol was proved against | what the village is ready for |
| Fail-stop | halts for good, and others can tell | a sign on the door |
| Crash-stop | halts for good, and others can't be sure of it | a phone nobody answers |
| Crash-recovery | halts, returns, and still has its stable storage | Tarek with the book |
| Amnesia | returns without part of what it promised | Tarek with a new book |
| Stable storage | what outlives every crash in the model | ink in the book |
| Follower | a server that takes its entries from the leader | – |
| Lease | a promise that ends by itself after a set time | "I'll keep the day for you until noon" |
| Page cache | memory of the kernel, in front of the disk | a note on the desk, not in the book yet |
| Flush, fsync | the order to make it durable, and the wait for it | the pen on the paper |
| Torn write | part new, part old after a power loss | "Sat 8: Bo" |
| Checksum | a number computed from the record, stored with it | the check mark |
| Group commit | many records share one flush | ten names written down in one go, then ten calls |
| Omission | messages are missing, the server is well | a line that drops some calls |
| Correlated crash | one cause, many crashes | a storm over all the villages |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | etcd 3.7.0, `server/storage/wal/decoder.go`, `isTornEntry` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/storage/wal/decoder.go) | `read` |
| <a id="r2"></a>2 | Linux kernel documentation, "Explicit volatile write back cache control", read in December 2026 [link](https://docs.kernel.org/block/writeback_cache_control.html) | `read` |
| <a id="r3"></a>3 | Schlichting, Schneider, "Fail-Stop Processors: An Approach to Designing Fault-Tolerant Computing Systems", *ACM TOCS* 1(3), 1983 [link](https://www.cs.cornell.edu/fbs/publications/Fail_Stop.pdf) | `read` |
| <a id="r4"></a>4 | Lamport, "Paxos Made Simple", 2001 [link](https://lamport.azurewebsites.net/pubs/paxos-simple.pdf) | `read` |
| <a id="r5"></a>5 | Charron-Bost, Schiper, "Uniform consensus is harder than consensus", *Journal of Algorithms* 2004, abstract [link](https://infoscience.epfl.ch/record/88273/files/CT96-JACM.pdf) | `read` |
| <a id="r6"></a>6 | Schneider, "The State Machine Approach: A Tutorial" [link](https://www.cs.cornell.edu/fbs/publications/ibmFault.sm.pdf) | `read` |
| <a id="r7"></a>7 | Lamport, Shostak, Pease, "The Byzantine Generals Problem", *ACM TOPLAS* 4(3), 1982 [link](https://www.microsoft.com/en-us/research/uploads/prod/2016/12/The-Byzantine-Generals-Problem.pdf) | `read` |
| <a id="r8"></a>8 | Apache Kafka 4.4 documentation, "Design", section on replication [link](https://kafka.apache.org/44/design/design/) | `read` |
| <a id="r9"></a>9 | Ongaro, Ousterhout, "In Search of an Understandable Consensus Algorithm (Extended Version)", figure 2, 2014 [link](https://pdos.csail.mit.edu/6.824/papers/raft-extended.pdf) | `read` |
| <a id="r10"></a>10 | Rebello and others, "Can Applications Recover from fsync Failures?", *USENIX ATC* 2020 [link](https://www.usenix.org/system/files/atc20-rebello.pdf) | `read` |
| <a id="r11"></a>11 | PostgreSQL wiki, "Fsync Errors" [link](https://wiki.postgresql.org/wiki/Fsync_Errors) | `read` |
| <a id="r12"></a>12 | PostgreSQL 18 documentation, 19.14 "Error Handling", `data_sync_retry` [link](https://www.postgresql.org/docs/18/runtime-config-error-handling.html) | `read` |
| <a id="r13"></a>13 | etcd 3.7 documentation, "FAQ" [link](https://etcd.io/docs/v3.7/faq/) | `read` |
| <a id="r14"></a>14 | Chandra, Griesemer, Redstone, "Paxos Made Live: An Engineering Perspective", section 5.1, *PODC* 2007 [link](https://static.googleusercontent.com/media/research.google.com/en//archive/paxos_made_live.pdf) | `read` |
| <a id="r15"></a>15 | Michael, Ports, Sharma, Szekeres, "Recovering Shared Objects Without Stable Storage", *DISC* 2017 [link](https://drops.dagstuhl.de/storage/00lipics/lipics-vol091-disc2017/LIPIcs.DISC.2017.36/LIPIcs.DISC.2017.36.pdf) | `read` |
| <a id="r16"></a>16 | Liskov, Cowling, "Viewstamped Replication Revisited", MIT, 2012 [link](https://pmg.csail.mit.edu/papers/vr-revisited.pdf) | `read` |
| <a id="r17"></a>17 | etcd, "v3.5 data inconsistency postmortem", 2022 [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/Documentation/postmortems/v3.5-data-inconsistency.md) | `read` |
| <a id="r18"></a>18 | Kingsbury, "Jepsen: NATS 2.12.1", 2025 [link](https://jepsen.io/analyses/nats-2.12.1) | `read` |
| <a id="r19"></a>19 | etcd 3.7.0, `server/storage/wal/encoder.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/storage/wal/encoder.go) | `read` |
| <a id="r20"></a>20 | etcd raft 3.7.0, `rawnode.go`, `MustSync` [link](https://raw.githubusercontent.com/etcd-io/raft/v3.7.0/rawnode.go) | `read` |
| <a id="r21"></a>21 | etcd 3.7.0, `server/etcdserver/raft.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/etcdserver/raft.go) | `read` |
| <a id="r22"></a>22 | etcd 3.7.0, `server/storage/wal/wal.go`, `ReadAll` and `Save` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/storage/wal/wal.go) | `read` |
| <a id="r23"></a>23 | Computer History Museum, "1953: Whirlwind computer debuts core memory" [link](https://www.computerhistory.org/storageengine/whirlwind-computer-debuts-core-memory/) | `read` |
| <a id="r24"></a>24 | Linux manual, fsync(2) [link](https://man7.org/linux/man-pages/man2/fsync.2.html) | `read` |
| <a id="r25"></a>25 | Craig Ringer, "PostgreSQL's handling of fsync() errors is unsafe and risks data loss at least on XFS", pgsql-hackers, 2018 [link](https://www.postgresql.org/message-id/CAMsr%2BYHh%2B5Oq4xziwwoEfhoTZgr07vdGG%2Bhu%3D1adXx59aTeaoQ%40mail.gmail.com) | `read` |
| <a id="r26"></a>26 | PostgreSQL 11.2 release notes, February 14, 2019 [link](https://www.postgresql.org/docs/release/11.2/) | `read` |
| <a id="r27"></a>27 | LWN.net, "PostgreSQL's fsync() surprise", 2018 [link](https://lwn.net/Articles/752063/) | `read` |
| <a id="r28"></a>28 | NATS Server 2.15.0, `server/filestore.go`, `defaultSyncInterval` [link](https://raw.githubusercontent.com/nats-io/nats-server/v2.15.0/server/filestore.go) | `read` |
| <a id="r29"></a>29 | Synadia, "Jepsen: NATS 2.12.1", 2025 [link](https://www.synadia.com/blog/jepsen-nats-2-12-1) | `read` |
| <a id="r30"></a>30 | Redis documentation, "Redis persistence", read in December 2026 [link](https://redis.io/docs/latest/operate/oss_and_stack/management/persistence/) | `read` |
| <a id="r31"></a>31 | PostgreSQL 18 documentation, 19.5 "Write Ahead Log" [link](https://www.postgresql.org/docs/18/runtime-config-wal.html) | `read` |
| <a id="r32"></a>32 | Apache Kafka 4.4 documentation, "Topic Configs", `flush.messages` [link](https://kafka.apache.org/44/configuration/topic-configs/) | `read` |
| <a id="r33"></a>33 | etcd 3.7.0, `server/etcdmain/help.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/etcdmain/help.go) | `read` |
| <a id="r34"></a>34 | etcd 3.7.0, `server/storage/wal/repair.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/server/storage/wal/repair.go) | `read` |
| <a id="r35"></a>35 | etcd raft 3.7.0, `raftpb/raft.proto`, `HardState` [link](https://raw.githubusercontent.com/etcd-io/raft/v3.7.0/raftpb/raft.proto) | `read` |
| <a id="r36"></a>36 | Candea, Fox, "Crash-Only Software", *HotOS IX*, 2003 [link](https://www.usenix.org/legacy/events/hotos03/tech/full_papers/candea/candea.pdf) | `read` |
| <a id="r37"></a>37 | nats-server, issue 7567, "JetStream split-brain due to single-node power failure with pauses/partitions", opened on November 19, 2025, read in December 2026 [link](https://github.com/nats-io/nats-server/issues/7567) | `read` |
| <a id="r38"></a>38 | macOS manual, fsync(2) [link](https://developer.apple.com/library/archive/documentation/System/Conceptual/ManPages_iPhoneOS/man2/fsync.2.html) | `read` |
