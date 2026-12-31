<!-- AD-08.38 | deep | M -->
# Distributed Locks & Fencing Tokens
`AD-08.38` [Distributed Systems](../../README.md) › Coordination › Coordination Services · about 64 minutes

Several computers want to change the same thing, and only one may do it at a time. So they ask a third one for permission, a lock. The trouble starts when the owner of the lock stops for a moment, and wakes up believing that it still has it. That happens in nightly jobs, payouts, file servers and databases. After this page you can say which of your locks may fail without harm, give the others the one number that stops a late write, and build both yourself.

**Needs**: [Race Conditions & Critical Sections](../../../low-level-design/concurrency-basics/race-conditions-critical-sections/README.md) for Level 2. **Leads to**: [Leases](../leases/README.md), [Leader Election](../leader-election/README.md), [Split Brain](../../failure-models/split-brain/README.md), [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md), [Coordination Stores (etcd, ZooKeeper, Consul)](../coordination-stores/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Washing Machine</a></td><td>How two careful people ruin five white shirts</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Wrong Slip</a></td><td>Why even tidying up can do harm</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Door That Reads</a></td><td>The one place where a late hand can be stopped</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Laundry Room to Server</a></td><td>The same Saturday in a computer, and the words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Lock Basics -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Lock Basics</h3>
    <h8>A name, an owner and an end</h8></td>
    <td nowrap><code>LB-05</code></td><td><a href="#lb-05">Efficiency vs Correctness Locks</a></td><td>Two reasons to lock, and how much safety each needs</td></tr>
    <tr><td nowrap><code>LB-06</code></td><td><a href="#lb-06">Lock Expiry</a></td><td>Why a lock across machines needs an end, and what the end costs</td></tr>
    <tr><td nowrap><code>LB-07</code></td><td><a href="#lb-07">Acquire, Renew & Release (Redis)</a></td><td>The three requests, and the one that removes somebody else's lock</td></tr>
    <!-- Fencing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Fencing</h3>
    <h8>The store decides</h8></td>
    <td nowrap><code>FE-08</code></td><td><a href="#fe-08">Fencing Tokens</a></td><td>How one comparison stops the older owner</td></tr>
    <tr><td nowrap><code>FE-09</code></td><td><a href="#fe-09">Token Sources</a></td><td>Who gives out numbers that never go backwards</td></tr>
    <tr><td nowrap><code>FE-10</code></td><td><a href="#fe-10">Unfenced Resources</a></td><td>What to do when the target is an email API</td></tr>
    <tr><td nowrap><code>FE-11</code></td><td><a href="#fe-11">Version Checks Instead of Locks</a></td><td>When you need no lock at all</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Late Writes -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Late Writes</h3>
    <h8>Ten seconds under a magnifying glass</h8></td>
    <td nowrap><code>LW-12</code></td><td><a href="#lw-12">Late Write in Slow Motion</a></td><td>Every part works as designed, and the file is still wrong</td></tr>
    <tr><td nowrap><code>LW-13</code></td><td><a href="#lw-13">Token Before the First Read</a></td><td>Why comparing only at the write still loses data</td></tr>
    <tr><td nowrap><code>LW-14</code></td><td><a href="#lw-14">Pause Length vs Lease</a></td><td>How long a worker may sleep, and what the numbers change</td></tr>
    <tr><td nowrap><code>LW-15</code></td><td><a href="#lw-15">Foreign Release</a></td><td>One late DEL, and the lock is broken until the queue is empty</td></tr>
    <!-- Lock Services -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Lock Services</h3>
    <h8>What the real ones promise</h8></td>
    <td nowrap><code>LS-16</code></td><td><a href="#ls-16">Locks on the Wire (Redis, etcd)</a></td><td>The bytes of a lock, and the write that is tied to it</td></tr>
    <tr><td nowrap><code>LS-17</code></td><td><a href="#ls-17">Conditional Writes (S3 If-Match)</a></td><td>A keypad that's already mounted, and its answer 412</td></tr>
    <tr><td nowrap><code>LS-18</code></td><td><a href="#ls-18">Redlock Debate</a></td><td>Five Redis servers, clocks, and what each side got right</td></tr>
    <tr><td nowrap><code>LS-19</code></td><td><a href="#ls-19">PostgreSQL Advisory Locks</a></td><td>A lock without a timer, next to the data</td></tr>
    <tr><td nowrap><code>LS-20</code></td><td><a href="#ls-20">Long-Held Locks</a></td><td>The owner that works for six hours</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It really happened</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">GitHub, December 22, 2012</a></td><td>Kill orders that never arrived, and pairs of file servers that shot each other</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">HBase & the Long Pause, 2010 to 2012</a></td><td>A server declared dead wakes up and opens a new log</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Jepsen & etcd Locks, 2020</a></td><td>A correct store, and locks that lost 18 % of the updates</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>It fails first, then it holds</h8></td>
    <td nowrap><code>BY-24</code></td><td><a href="#by-24">A Lock Service, Two Workers & a Pause</a></td><td>From a board with slips to a store that says no</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Break It</a></td><td>A blind release, and four of five runs for nothing</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Exercises</a></td><td>Four questions, from a sum to an endless loop</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-27</code></td><td><a href="#rf-27">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Glossary</a></td><td>Terms with an everyday image</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Sources</a></td><td>Where every claim comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A student home, one washing machine and a board with slips. No computer needed.

<a id="id-01"></a>
## `ID-01` One Washing Machine
<!-- The Idea | A scene | How two careful people ruin five white shirts -->
Thirty students share one washing machine. So that nobody quarrels, there's a board next to the door with a pad of numbered slips. Whoever wants the machine tears one off. It has two halves with the same text: "Machine is yours, 2 to 4 o'clock, slip 33." One half goes on the hook of the board, the other into your pocket.

A slip has an end for a good reason. Somebody once took one, went home for the weekend, and the machine stood empty for two days.

![A tiled laundry room with four front-loading washing machines in a row, green baskets on top, and an ironing board](./figures/laundry-room.jpg)
*Figure 1: The laundry room of a dormitory. This one has four machines, ours has only one. Photo: Drmnh, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Laundry_room_at_E-house_dorm.jpg). Scaled down.*

On Saturday at two, Tamsin takes slip 33. She sits down on the bench for a moment, and at twelve past two she's asleep.

At four her time is over. Viggo comes with five white shirts. He looks at the clock and at the board, and does everything right: he tears off slip 34, puts the shirts in, and goes upstairs to get the washing powder.

At twelve past four Tamsin wakes up. For her, no time has passed. The slip in her hand says that the machine is hers. She opens the door a hand's breadth, throws in her red socks and leaves. Viggo comes back, fills in the powder and presses the button.

![Four pictures. At two Tamsin takes slip 33 from the board. At four she sleeps on the bench, and Viggo has slip 34. At twelve past four Tamsin holds slip 33 and throws red socks into the machine with the white shirts. At six Viggo holds pink shirts](./figures/pink-shirts.svg)
*Figure 2: Nobody broke a rule on purpose. The slip in Tamsin's hand was true when she read it, and wrong when she used it.*

The board did its job. It never gave the machine to two people at once. But the board hangs on the wall, and the socks fly into the machine. Between the two there's nobody who compares.

<a id="id-02"></a>
## `ID-02` The Wrong Slip
<!-- The Idea |  | Why even tidying up can do harm -->
Suppose that Tamsin wakes up, looks at the clock and is ashamed. She throws nothing in. She only does what the house rules ask for: whoever is done takes the slip off the hook. So she takes down the slip that hangs there.

It's Viggo's slip. The hook is empty now, and an empty hook means that the machine is free. At a quarter past four Rashad comes, tears off slip 35 and puts his new black jeans in with the shirts.

![Three pictures. Tamsin takes slip 34 off the hook. The hook is empty, and Rashad takes slip 35. Rashad's jeans and Viggo's shirts are in the machine together](./figures/wrong-slip.svg)
*Figure 3: Tamsin was late once. From now on everybody who tidies up takes down the slip of the next one.*

And it goes on. At six Viggo takes out five gray shirts and takes down the slip that hangs there. It's Rashad's, whose time runs until a quarter past six. The hook is empty again, and the next one walks in too early. One late hand has broken the board for as long as somebody is waiting.

The cure is small: **read the number before you take a slip down.** If it isn't yours, leave it.

![Two pictures. Tamsin, who holds slip 33, reads 34 on the hook and leaves it there. Rashad sees slip 34 on the hook and decides to wait](./figures/right-slip.svg)
*Figure 4: One look at the number, and Rashad waits. This cure protects the board. The shirts need another one.*

<a id="id-03"></a>
## `ID-03` A Door That Reads
<!-- The Idea |  | The one place where a late hand can be stopped -->
How do you protect the shirts from the socks? Every idea that comes to mind first fails.

- **Tamsin looks at her slip once more.** She did. She can fall asleep again between looking and throwing.
- **The slips last longer.** Then she sleeps longer some day, and if somebody forgets a slip, everybody waits longer.
- **The board shouts "time is up!"** Whoever sleeps doesn't hear it.

The caretaker finds the right place: the door of the machine. He mounts a small keypad on it. Whoever wants to open the door types the number of their slip. The machine remembers the highest number that it has ever seen, and it opens for that number or a higher one.

![Three pictures. Viggo types 34 and the door opens. Tamsin types 33 and the door stays shut because it has seen 34. At six Viggo holds white shirts](./figures/keypad.svg)
*Figure 5: The machine knows nothing about clocks, sleep or the board. It compares two numbers.*

At four Viggo types 34. At twelve past four Tamsin types 33, and the door stays shut. She's as sleepy as before, but the shirts stay white.

One thing Viggo has to get used to. He types his number **first**, before he even looks into the drum. If he looks first, sees that it's empty and then goes to get his shirts, Tamsin's 33 still opens the door in the meantime.

<a id="id-04"></a>
## `ID-04` From Laundry Room to Server
<!-- The Idea |  | The same Saturday in a computer, and the words for it -->
A company writes invoices for many shops. Every night several computers do the work, and they must not write the same file at the same time. So each asks a small service for permission first. That's the board.

Now one of these computers stops for ten seconds. Such pauses are ordinary: the program stops to tidy up its memory, or the whole computer stands still for a moment while its work is shifted to another one. Then it goes on with the next line, and the next line says: write the file. Meanwhile somebody else was given the permission, and has already written a newer version. The old one replaces it, and an order that came in during the night never gets its invoice.

![Left the laundry room: the board gives slips to Tamsin and Viggo, Viggo puts his shirts in at 4:06, and Tamsin comes too late at 4:12. Right the computer: the lock service gives numbers to worker A and worker B, B writes at 10.5 s, and A too late at 11 s](./figures/two-worlds.svg)
*Figure 6: The dashed arrow lands on top of Viggo's work. It doesn't pass the board.*

| Word | In the laundry room | In plain words |
|---|---|---|
| **Lock** | the machine is yours | permission to change something, given to one at a time |
| **Lock service** | the board with the slips | the computer that gives out the permission |
| **Lease** | "2 to 4 o'clock" | a lock with an end, so that a lost owner doesn't block everybody |
| **Worker** | Tamsin, Viggo, Rashad | a program that wants to do the job |
| **Pause** | falling asleep | the program stands still, and doesn't notice |
| **Late write** | the red socks | a change from somebody whose time was over |
| **Store** | the washing machine | the computer that keeps the file |
| **Fencing token** | the number on the slip | a number that grows with each new owner. The store refuses everything below the highest it has seen |

**Where the picture stops being true.** Tamsin could have looked into the drum. A program doesn't look, unless somebody wrote that it should. Tamsin sees the clock on the wall when she wakes up, a program goes on in the middle of a line. And the home has a single machine with a single door. A computer job often changes three things in three places, and each of them needs its own keypad.

**Where you've met it.** "Your seats are reserved for 9:59 minutes" is a lock with an end. "This document is being edited by somebody else" is a lock. And if you ever got the same reminder twice, there may have been a lock that two programs held.

**In one breath**: permission to use something has to end by itself, or one lost owner blocks everybody. But then a sleeper can wake up and still believe in it. So every permission carries a number, and the thing itself refuses anybody who comes with an older number than it has already seen.

If the store has to check anyway, what is the lock still good for? And who gives out numbers that never go backwards?

# Level 2: How it works
The home grows: 20 workers instead of thirty students, and 10,000 invoice files instead of one machine. Each file has its own lock, so they rarely meet. Tamsin is worker A now, Viggo is worker B, Rashad is C.

Some words for this level:

- **Client**: a program that asks another one. The workers are clients of the lock service and of the store.
- **Acquire, renew, release**: take the lock, extend its end, give it back.
- **Process**: a running program. The operating system can stop it between any two instructions.
- **Transaction**: several changes that happen together or not at all.
- **Redis**: a fast store that keeps its data in memory. Many teams use it as a simple lock service, because they have it anyway.
- **etcd, ZooKeeper, Consul**: stores made for jobs like this one. Each runs on 3 or 5 servers, and a change counts only when a **majority** has it, so 3 of 5. Then two servers may break and nothing is forgotten.
- **Failover**: a second server takes over because the first one is gone.
- **ms, µs**: a thousandth and a millionth of a second.

![Worker A on the left, worker B on the right, between them the lock service at the top and the store at the bottom. The workers get the numbers 33 and 34 from the lock service and send them with their writes to the store, which remembers the highest number](./figures/parts.svg)
*Figure 7: The number is born at the top, and it's checked at the bottom. Workers only carry it.*

1. Worker A asks the lock service for `lock/file-42`. The service writes down "A, number 33, until 10 s from now" and answers 33.
2. A shows 33 to the store. The store notes that 33 is the highest number for file 42 so far.
3. A does its job. If it takes longer, A renews the lock every 3 s.
4. A writes the file and sends 33 along. The store compares: 33 isn't below 33, so it writes.
5. A releases the lock, and names its number while doing so.

Steps 1, 3 and 5 make sure that work is rarely done twice. Steps 2 and 4 make sure that an older owner never overwrites a newer one.

## Reference lock
| Parameter | Value | Origin |
|---|---|---|
| Lock | `lock/file-42`, one per file | set |
| Lease | 10 s, renewed every 3 s, as in [Leases](../leases/README.md) | set |
| Job | rebuilds file 42 from the orders of shop 42, about 1 s | set |
| Orders | 118 at the start, order 119 comes 5 s later | set |
| Workers | 20. A gets number 33, B gets 34 (the numbers of Kleppmann's example [[1]](#r1)), C gets 35 | set |
| Pause of A | 10 s, from 1.0 s to 11.0 s | set |
| Lock service | 5 servers. An answer goes out when 3 of them have stored it. How they agree is told in [Raft](../../consensus/raft/README.md) | set |
| Asking the lock service | 0.6 ms there and back, plus 1.5 ms until 3 of 5 servers have stored it = 2.1 ms | calc, with the times of the Raft page |
| Store | keeps the highest number per file, on its disk | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="lb-05"></a>
## `LB-05` Efficiency vs Correctness Locks
<!-- Lock Basics | A name, an owner and an end | Two reasons to lock, and how much safety each needs -->
Ask what happens on the day the lock fails and two workers run. Is something done twice, or is something destroyed? The answer decides everything else. The two names come from Martin Kleppmann, a researcher in distributed systems [[1]](#r1).

| | Efficiency | Correctness |
|---|---|---|
| Two workers at once mean | work done twice | a destroyed file, money moved twice |
| In the laundry room | the machine washes the same towels twice | pink shirts |
| Example | making the same small preview picture | rebuilding file 42 |
| Enough | one Redis server | a service that survives a crash without forgetting, **and** a check at the store |
| The lock service is down | go on without a lock, but limit how many do so at once | new jobs wait and somebody is alerted. An owner works until its lease ends. The store goes on comparing, it needs no service for that |

If the lock fails once in 10,000 jobs and a job costs 0.01 of a cent, better protection saves 0.000001 of a cent per job. The same rate over a million orders a day is 100 damaged orders, every day (**calc**).

<a id="lb-06"></a>
## `LB-06` Lock Expiry
<!-- Lock Basics |  | Why a lock across machines needs an end, and what the end costs -->
On one computer a lock needs no end. The operating system runs the owner, so it knows when the owner dies, and frees the lock at once. A lock service only knows that it hasn't heard from somebody.

| | Lock on one machine, such as `flock` for a file | Lock across machines |
|---|---|---|
| The owner dies | the operating system closes its files and frees the lock at once | nobody can tell until the lease ends, up to 10 s |
| The owner is paused | the lock stays, everybody waits | the lease ends, and somebody else gets the lock |
| Can two act at once? | no | yes |

The third row follows from the second. From outside, a dead owner and a sleeping one look the same: both are silent. If the service waits for the silent one, a dead owner blocks everybody forever. If it doesn't, a sleeping owner is overtaken. A lock service alone can't give you both "never stuck" and "never two". Salvatore Sanfilippo, who wrote Redis, calls a lock without automatic release "basically useless" [[2]](#r2).

The owner and the service measure the same 10 s with two different clocks, so the owner may count on a little less: 9.996 s. Why, and how long a lease should be, is told in [Leases](../leases/README.md#lt-12).

<a id="lb-07"></a>
## `LB-07` Acquire, Renew & Release (Redis)
<!-- Lock Basics |  | The three requests, and the one that removes somebody else's lock -->
A lock in Redis is a key that's written only if it doesn't exist yet, with an end and with a random value that names the owner. Renewing and releasing compare that value first. That's Tamsin's lesson: read the slip before you take it down.

```text
              Redis 8.4 and newer                      Valkey 9.0 and newer
acquire       SET lock/file-42 a7f3 NX PX 10000        the same
renew         SET lock/file-42 a7f3 IFEQ a7f3 PX 10000 the same (since 8.1)
release       DELEX lock/file-42 IFEQ a7f3             DELIFEQ lock/file-42 a7f3
never         DEL lock/file-42                         DEL lock/file-42
```

`NX` means "only if it doesn't exist", `PX 10000` means "ends after 10,000 ms", `IFEQ a7f3` means "only if the value is `a7f3`". In real life the value is longer: 20 random bytes in Redis's own recipe [[3]](#r3).

- **Older servers need a script.** Redis got `DELEX` and `SET ... IFEQ` in 8.4 [[3]](#r3)[[4]](#r4)[[5]](#r5). Valkey, which began as a copy of Redis, added `IFEQ` in 8.1 and `DELIFEQ` in 9.0 [[6]](#r6)[[7]](#r7). Before that, you send a script that compares and then deletes, and the server runs it as one step: `if redis.call("get",KEYS[1]) == ARGV[1] then return redis.call("del",KEYS[1]) else return 0 end` [[3]](#r3). First `GET`, then `DEL` from your program isn't the same: the lock can end and change hands between the two.
- **The random value isn't a fencing token.** It says who the owner is. It doesn't say who came later, so a store can't put two of them in order.
- **A failover can lose the lock.** Redis answers "it's yours" first and copies the key to its second server a moment later. If the first server dies in between, the second one takes over and has never heard of the lock. B asks and gets it, while A still holds it. Redis's own documentation describes this [[3]](#r3). The command `WAIT` lets you wait until the second server has the key. That makes the loss rarer, and its manual says that a failover can still lose such a write [[24]](#r24).

<a id="fe-08"></a>
## `FE-08` Fencing Tokens
<!-- Fencing | The store decides | How one comparison stops the older owner -->
The keypad on the door is a single comparison in the store. The lock service gives each new owner a higher number, the owner sends it with every request, and the store refuses whatever is below the highest number it has seen. The idea was in Google's own lock service, Chubby, by 2006. There the number is part of a short text that proves who holds the lock, the sequencer [[8]](#r8). Kleppmann calls it a fencing token, and this name stayed [[1]](#r1).

![Three states of the store for file 42. Highest number 33 and 118 invoices after A has shown its number. Highest 34 after B has shown its number. Then B has written 119 invoices, and A's write with 33 is refused](./figures/token-states.svg)
*Figure 8: After B's first request the store has forgotten A. It never had to find out whether A is alive.*

A database keeps tables, with one row per thing, here one row per file. There the whole mechanism is one more column and one more condition. `UPDATE` changes the rows that fit the condition behind `WHERE`, `RETURNING` hands back what they contain, and the database reports how many rows it changed:

```sql
-- B's first request, before it reads anything
UPDATE file SET token = 34 WHERE id = 42 AND token <= 34 RETURNING body;

-- A's late write
UPDATE file SET body = '118 invoices', token = 33 WHERE id = 42 AND token <= 33;   -- 0 rows
```

- **Zero rows means stop.** Somebody newer was here, or the row doesn't exist. So create the row, with its number, before the first job. A must not try again with the same number, and must not tell anybody that the job is done.
- **Compare and write are one step.** A `SELECT` followed by an `UPDATE` has the same gap as before, only smaller.
- **Show the number before you read.** That's Viggo's habit. What happens without it is played through in [Token Before the First Read](#lw-13).
- **An equal number passes**, because one owner writes many times. The order within one owner is the owner's own job: if its first message is held up in the network and arrives after its second one, the store takes it.
- **The store must not forget.** A new store, or one that comes back from an old copy, has seen no number and takes A's 33. So the highest number lies on the same disk as the file, is saved in the same step, and comes back with it. After a restore, no worker from before may go on.
- **Every place needs its own check.** If the job writes a file, a row and a search index, and only the file compares, the other two can get the late write. And a job that was cut off between the first and the second is half done: the next owner has to be able to start over.
- **The number isn't a password.** Whoever may write to the store could send 1,000,000,000, and afterwards every honest worker is refused. So the store checks who is asking as well.

<a id="fe-09"></a>
## `FE-09` Token Sources
<!-- Fencing |  | Who gives out numbers that never go backwards -->
A number must grow with every new owner of the same file, and it must never go back, not even after a crash or a restored backup. That's why it comes from the lock service and its disk, and not from the workers.

| Source | Number | Watch out |
|---|---|---|
| etcd | the revision, a counter of all changes, at the moment when the lock's key was created [[9]](#r9) | a restore from a backup goes back. `etcdutl snapshot restore --bump-revision 1000000000` lifts it over the old numbers. The manual reckons that this covers a week at fewer than 1,500 writes a second [[10]](#r10) |
| ZooKeeper | `czxid`, the number of the change that created the lock's node. A node is an entry in ZooKeeper's tree of names | the counter in the node's name grows too, but only within one parent node |
| Consul | `LockIndex`, how often this key has been taken as a lock [[25]](#r25) | it counts for one key. Don't delete the key after the job, because a new key starts a new count |
| Database | a sequence, or `token = token + 1` in a row | a second server that takes over can lack the last numbers |
| Redis | a counter next to the lock, raised with the command `INCR` | lost in the same failover as the lock |
| Clock of the worker | don't | two clocks don't agree on who came later |

Such numbers have other names elsewhere. In [Paxos](../../consensus/paxos-multi-paxos/README.md#px-09) they're ballot numbers. When data moves from one server to another, the plan carries one, and the old server refuses late orders with it ([Rebalancing & Resharding](../../shard-operations/rebalancing-resharding/README.md#mv-18)).

**Gaps are fine.** With etcd the next owner may get 34 or 5,871, because every change of the whole store counts. The store asks only whether it's higher.

**Going back does harm twice.** If the store has seen 5,000,000 and the restored service begins at 4,900,000, each correct owner is refused for the next 100,000 numbers (**calc**). After that it gets dangerous: the service gives out numbers that somebody already has. An old owner and a new one carry the same number, and an equal number passes. So the counter goes on the disk before a number leaves the house. And if it was lost all the same, go on **far above** everything that was ever given out, not just one above the highest that the store has seen. [Exercise 2](#by-26) shows why.

<a id="fe-10"></a>
## `FE-10` Unfenced Resources
<!-- Fencing |  | What to do when the target is an email API -->
A washing machine can get a keypad. An email service, a payment provider or a printer can't compare your numbers. For such a step the lock only saves work, and safety has to come from elsewhere.

| Way | Works if | What remains |
|---|---|---|
| Send a fixed name for the job, such as `invoice-42-2026-12-30` | the provider remembers names and ignores the second one. This is called idempotency | its memory ends some day, see [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) |
| Write a new file under a new name, then change one pointer with a number check | the target stores data | files that nobody points to. Clean them up |
| Write "send this" into a table, and let one sender work through it | the table compares numbers, see [Transactional Outbox](../../transaction-protocols/transactional-outbox/README.md) | the sender may repeat a mail after a crash |
| Wait after a lost lease before giving the lock to the next one (lock delay) | late writes never come later than the delay | everything that comes later |

The last one is built into Consul. There a lock hangs on a session, which says "this worker is alive". If the session ends without a goodbye, nobody gets its locks for a while, 0 to 60 s as you set it. The idea comes from Chubby, whose authors call it imperfect themselves [[8]](#r8)[[11]](#r11). It makes the accident rarer and doesn't rule it out.

<a id="fe-11"></a>
## `FE-11` Version Checks Instead of Locks
<!-- Fencing |  | When you need no lock at all -->
If the store can compare a number, it can also compare a version. Then nobody has to hold anything: read version 7, do the work, and write only if it's still version 7. This is called optimistic concurrency.

| | Lock with a number | Version check |
|---|---|---|
| Condition | `token <= 34` | `version = 7` |
| Question | has somebody newer been here? | has anybody changed it since I read it? |
| 10 workers want the same file | 10 runs, one after the other | up to 10 + 9 + ... + 1 = 55 runs, if all of them start together again (**calc**, [exercise 3](#by-26)) |
| Good for | long or expensive work | short work that rarely collides |

So what is the lock still good for? It saves the 45 wasted runs. That's efficiency, and for that a simple lock will do.

```mermaid
flowchart TB
    Q1{"What if two<br/>run at once?"}
    Q1 -->|"only work twice"| E["One Redis lock<br/>is enough"]
    Q1 -->|"damage"| Q2{"Can the target<br/>compare a number?"}
    Q2 -->|"yes, short work"| V["Version check,<br/>no lock"]
    Q2 -->|"yes, long work"| T["Lock plus<br/>fencing token"]
    Q2 -->|"no"| I["Fixed job name,<br/>or one sender<br/>behind a table"]
```
*Figure 9: The lock alone appears only on the branch where nothing can be damaged.*

If each thing may exist only once, such as one invoice per order, a unique index on the order number does it without lock, number or version. More about the choice is in [Optimistic vs Pessimistic Locking](../../../data-storage/isolation-locking/optimistic-vs-pessimistic-locking/README.md).

Until now the number came with the write and everything was fine. Is it really enough to compare at the write? And how long must a pause be to do harm?

# Level 3: Under the hood
The same ten seconds with real times, bytes and services. Some more values for this level:

| Parameter | Value | Origin |
|---|---|---|
| Lock service in the examples with bytes | Redis 8.4 or newer, etcd 3.6 or newer | set |
| Way between two machines | 0.3 ms | set, as on the Raft page |
| Time between A's last check and the arrival of its write | 1 ms | set |
| Database | PostgreSQL 17 | set |
| Computer for the measurement | Apple M1 Max, macOS, Python 3 | |

<a id="lw-12"></a>
## `LW-12` Late Write in Slow Motion
<!-- Late Writes | Ten seconds under a magnifying glass | Every part works as designed, and the file is still wrong -->
Here is Tamsin's Saturday in seconds. Twelve minutes in the laundry room are one second here, so the two hours of a slip are the 10 s of the lease.

![Animation in nine steps. Worker A gets number 33, reads 118 orders and stops. Order 119 comes in. The lease ends, worker B gets 34, reads 119 orders and writes 119 invoices. A wakes up and writes 118 invoices with 33. The plain store takes it, the comparing store refuses it](./figures/late-write.svg)
*Figure 10: Two stores get exactly the same messages. Only one of them compares. Set values, computed by story.py.*

| Time | In the laundry room | What happens | Plain store | Store that compares |
|---:|---|---|---:|---:|
| 0.0 s | 2:00, slip 33 | A gets the lock with number 33, valid until 10.0 s | 118 | 118 |
| 0.5 s | | A reads 118 orders | 118 | 118 |
| 1.0 s | 2:12, asleep | A is stopped in the middle of the job | 118 | 118 |
| 5.0 s | | order 119 comes in | 118 | 118 |
| 10.0 s | 4:00, slip 34 | the lease ends, B gets the lock with number 34 | 118 | 118 |
| 10.2 s | | B shows 34 and reads 119 orders | 118 | 118 |
| 10.5 s | 4:06, shirts in | B writes 119 invoices | 119 | 119 |
| 11.0 s | 4:12, red socks | A goes on with its next line and writes 118 invoices with number 33 | **118** | 119 |
| 11.5 s | 4:18, start | B reports that file 42 is ready | **118** | 119 |

The last row is the nasty one. B is right to report success, because its write was stored. Nobody gets an error, and order 119 has no invoice.

What people try first, and what remains:

| Idea | Why it isn't enough |
|---|---|
| A checks the lock right before it writes | a pause fits between the check and the write. If the gap is 1 ms in a job of 1 s, one pause in 1,000 hits it (**calc**). The accident gets rarer and harder to find |
| A helper thread renews the lock | the whole process stands still, the helper too |
| A longer lease | moves the limit, and a dead worker blocks file 42 for longer |
| No pauses at all | the network can hold a message back as well. Then A is awake all the time, and its write is late anyway |

How long can a pause be? Kleppmann collected cases in which the memory clean-up of a program took several minutes, and a network that held packets back for about 90 s [[1]](#r1). More causes are in [Process Pauses](../../failure-models/process-pauses/README.md).

<a id="lw-13"></a>
## `LW-13` Token Before the First Read
<!-- Late Writes |  | Why comparing only at the write still loses data -->
File 42 is rebuilt from the orders, so B doesn't care what the file held before. Many jobs are different: they read the file, add a line and write it back. For these a comparison at the write is too late.

1. A (33) reads the file and falls asleep. Its lease ends.
2. B (34) reads the same file. It hasn't written anything, so the store knows only 33.
3. A wakes up and writes with 33. The store takes it, and tells A: stored.
4. B writes with 34, made from what it read in step 2. A's line is gone, although A was told that it's safe.

If B shows 34 **before** it reads, step 3 is refused. The door is closed behind B, and what B reads can't change under its hands.

The program `orders.py` plays all orders in which the steps of A and B can fall, once each, and counts those in which a line is missing although its writer was told "stored".

![Bar chart. No check at all: 6 of 10 orders lose a line. A asks the service, then writes: 2 of 20. Number compared at the write: 3 of 10. Number shown before the read: 0 of 35. Version compared at the write: 0 of 10](./figures/orders.svg)
*Figure 11: Only the two lowest rules never lose a line. The bars count orders, not probabilities: in real life most of the bad orders are rare. Computed by orders.py.*

- **"A asks first" is better than nothing and never safe.** The 2 bad orders are those in which B gets the lock after A's question.
- **Don't read 10 % against 30 % as "asking beats the number".** After A's question its write can be on the way for any length of time, and nothing stops it. A number at the write fails only for jobs that read what they change, and showing it first closes that gap completely.
- **"Compared at the write" is a rule for jobs that don't read their target**, such as the nightly rebuild.
- **The version check needs no first step**, because reading already gives you the version.

One row by hand: A has 2 steps and B has 3, so there are 5!/(2! × 3!) = 10 orders. With no check, nothing is lost in 4 of them: the one in which A finishes before B reads, whether B takes the lock before, between or after A's two steps (3 orders), and the one in which B has finished before A reads (1 order).

<a id="lw-14"></a>
## `LW-14` Pause Length vs Lease
<!-- Late Writes |  | How long a worker may sleep, and what the numbers change -->
A worker that renews every 3 s has between 7 and 10 s left at any moment. So a pause of less than 7 s is harmless, one of more than 10 s is always too long, and in between it depends on when it hits. For a pause of 8.5 s that's (8.5 − 7) / 3 = 50 % (**calc**).

![Graph. The share of late writes is 0 up to 70 % of the lease, then rises in a straight line to 100 % at 100 % of the lease. Dots from the measurement lie near the line. A second line at the bottom shows 0 lost files with numbers](./figures/pauses.svg)
*Figure 12: The lease decides how often two workers are inside. The number decides whether that does harm. Line: formula, dots: measured by pauses.py on an Apple M1 Max.*

The measurement uses real processes, stopped with the signal `SIGSTOP`, and a lease of 200 ms instead of 10 s. The proportions are the same: 60 ms between two renewals are 30 % of the lease. B asks for the lock all the time.

```text
$ python3 pauses.py
84 rounds each, lease 200 ms, extended every 60 ms
mean pause   of the lease   B is inside   without numbers: B's file lost   with numbers: refused, lost   formula
  101.3 ms        50.7 %             0                               0                      0,    0       0 %
  131.4 ms        65.7 %             0                               0                      0,    0       0 %
  150.9 ms        75.5 %            19                              19                     19,    0      18 %
  160.7 ms        80.4 %            30                              30                     30,    0      35 %
  171.1 ms        85.5 %            37                              37                     37,    0      52 %
  181.1 ms        90.5 %            55                              55                     55,    0      68 %
  190.9 ms        95.4 %            71                              71                     71,    0      85 %
  211.0 ms       105.5 %            84                              84                     84,    0     100 %
  301.0 ms       150.5 %            84                              84                     84,    0     100 %
```

- **With numbers, the refused column grows and the lost column stays at 0.** Two workers are still inside at the same time. The work of one of them is wasted, and the file is right.
- **The refused writes are a measuring device.** Each one is an accident that didn't happen. Count them, and raise an alert when the count jumps: the lease is too short, or the machines pause too long.
- **The dots scatter around the line.** With 84 rounds a share of 50 % is off by 5 points or more in about one of three rows, simply by chance: √(0.5 × 0.5 / 84) = 5.5 %.

<a id="lw-15"></a>
## `LW-15` Foreign Release
<!-- Late Writes |  | One late DEL, and the lock is broken until the queue is empty -->
Now to the slip that Tamsin took off the hook. In Redis it's a plain `DEL lock/file-42` at the end of the job, and it stands in many programs. In the tests it's correct, because in the tests nobody is late.

![Time line of five workers from 0 to 20 s. A is inside until 12 s, B from 10 to 14, C from 12 to 16, D from 14 to 18, E from 16 to 20. From 10 to 18 s two workers are inside at any moment. Arrows show each release removing the lock of the next worker](./figures/chain.svg)
*Figure 13: A was late once. B, C and D are on time, and each of them takes down the lock of the next one. Each job needs 4 s, computed by build/break1.py.*

- A oversleeps, and at 12 s it deletes the lock. It's B's.
- C sees no lock and starts. At 14 s B is done and deletes the lock. It's C's.
- That goes on until nobody is waiting anymore. With a queue that never empties, the lock is broken for hours, and no part reports an error.

**Fencing tokens keep the file right, and can't repair the lock.** In the figure each worker shows its number before it starts, as it must if its job reads the file. So C's 35 at 12 s cancels B, who did everything right, D cancels C, and E cancels D. Of five jobs one is stored, and four runs were for nothing.

If the store compares only at the write, all five are stored, one after the other. Even A at 12 s gets through, because B's 34 hasn't arrived yet. For the nightly rebuild that's fine: the newest list comes last. For a job that reads the file it's the trap of [Token Before the First Read](#lw-13), because two are inside all the time. [Break It](#by-25) plays both. So you need the two cures together: the store that compares, and the release that reads the slip.

<a id="ls-16"></a>
## `LS-16` Locks on the Wire (Redis, etcd)
<!-- Lock Services | What the real ones promise | The bytes of a lock, and the write that is tied to it -->
What does a lock look like between two machines? The program `wire.py` builds the requests from the protocol descriptions. Redis sends each word with its length in front, and `\r\n` ends a line.

```text
$ python3 wire.py
> SET lock/file-42 a7f3 NX PX 10000
  *6\r\n$3\r\nSET\r\n$12\r\nlock/file-42\r\n$4\r\na7f3\r\n$2\r\nNX\r\n$2\r\nPX\r\n$5\r\n10000\r\n   69 bytes
< +OK\r\n  you have it, for 10,000 ms
< $-1\r\n  nothing: somebody else has it
> SET lock/file-42 a7f3 IFEQ a7f3 PX 10000
  *7\r\n$3\r\nSET\r\n$12\r\nlock/file-42\r\n$4\r\na7f3\r\n$4\r\nIFEQ\r\n$4\r\na7f3\r\n$2\r\nPX\r\n$5\r\n10000\r\n   81 bytes
< +OK\r\n  extended
< $-1\r\n  it isn't yours anymore
> DELEX lock/file-42 IFEQ a7f3
  *4\r\n$5\r\nDELEX\r\n$12\r\nlock/file-42\r\n$4\r\nIFEQ\r\n$4\r\na7f3\r\n   54 bytes
< :1\r\n   deleted
< :0\r\n   not deleted, it wasn't yours

POST /v3/kv/txn
{
 "compare": [
  {
   "target": "CREATE",
   "key": "L2xvY2svZmlsZS00Mi82OTRkODFhMQ==",
   "createRevision": "33"
  }
 ],
 "success": [
  {
   "requestPut": {
    "key": "L2ZpbGUtNDI=",
    "value": "MTE4IGludm9pY2Vz"
   }
  }
 ]
}
L2xvY2svZmlsZS00Mi82OTRkODFhMQ==   = /lock/file-42/694d81a1
L2ZpbGUtNDI=                       = /file-42
MTE4IGludm9pY2Vz                   = 118 invoices
```

- **`*6`** says that six words follow, **`$12`** that the next one has 12 bytes. The answer "somebody else has it" is five bytes, `$-1\r\n`, a value that doesn't exist.
- **A worker has to read these five bytes.** A client library often turns them into `None` or `null`. A program that doesn't look goes on without a lock. The bytes are those of RESP2, the older form of Redis's protocol. In RESP3 "nothing" is `_\r\n` [[26]](#r26).

etcd does it differently. It keeps a queue. Each worker creates a key of its own under `/lock/file-42/`, tied to its lease, and the store notes the **create revision**, a counter that grows with every change. The key with the lowest one owns the lock [[12]](#r12).

![Three keys under lock/file-42 with create revisions 33, 34 and 39. The first belongs to worker A and owns the lock. B's key watches A's key, C's key watches B's key. When A's key disappears only B is woken](./figures/etcd-queue.svg)
*Figure 14: Each one watches only the key before its own. If a thousand wait, one release wakes one of them.*

ZooKeeper's recipe has the same queue, for the same reason: it avoids the "herd effect", in which all of them wake up and one gets the lock [[13]](#r13). There each worker creates a node that gets a running number in its name and is *ephemeral*: ZooKeeper removes it when the worker's session ends.

The second half of the output is the write that etcd can protect by itself: "store file 42 **if** my lock key still exists with revision 33". Condition and write are one transaction. If the lease has ended, the key is gone, its create revision counts as 0, and the answer lacks `"succeeded": true`. It doesn't say `false`, because etcd leaves out fields that have their empty value [[27]](#r27). The form of the request is etcd's own example [[14]](#r14), the values are ours. In that form a key and its value travel in Base64, which writes any bytes with 64 harmless characters.

This works only for data that lies in etcd. For everything outside, take the revision as the fencing token.

<a id="ls-17"></a>
## `LS-17` Conditional Writes (S3 If-Match)
<!-- Lock Services |  | A keypad that's already mounted, and its answer 412 -->
Many stores have had a comparison for years, and nobody has to build one. In HTTP it's the header `If-Match`. The client names the version that it has read, the `ETag`. If the object has another one by now, the answer is `412 Precondition Failed`.

This is a real answer of Amazon S3 from December 30, 2026, for a public file of weather data. Strangers may only read there, so it's a `GET`. We ask with the version `"33"`, which the file never had:

```text
GET /ghcnd-version.txt HTTP/1.1
Host: noaa-ghcn-pds.s3.amazonaws.com
If-Match: "33"

HTTP/1.1 412 Precondition Failed
Server: AmazonS3
Content-Type: application/xml
Transfer-Encoding: chunked
Date: Wed, 30 Dec 2026 19:59:33 GMT
```

Without the condition the same request gets `200 OK` and `ETag: "9c02d13e62c30f849b31fda4227b9433"`. For writing, S3 has taken `If-None-Match` since August 2024 [[28]](#r28) and `If-Match` since November 2024 [[29]](#r29), with `PutObject`, `CopyObject` and `CompleteMultipartUpload`. If the ETags don't match, the write gets the same 412. If another request for the same object is under way, the answer can also be `409 Conflict`. Then nothing was written either [[15]](#r15).

- **It's a version check, not a fencing token.** S3 compares for "equal", not for "higher". Whoever read before the change is refused, and that covers the late write of A: it must send the ETag that it had before B came.
- **Fetch the ETag before the job, not before the write.** The nightly rebuild has no other reason to look at the old file. So A first asks for its ETag, with a `HEAD` request that returns only the headers. Then it reads the orders, and sends this ETag with the write. If it asked right before the write, it would get the ETag of B's file, and overwrite it.
- **The accident**: A wakes up, gets the 412, and its helpful library reads the new ETag and tries again with the old content. Then the red socks are in the drum after all. After a 412 or 409 the **whole job** starts again, reading included.
- **`If-None-Match: *`** is the condition "only if it doesn't exist yet". Otherwise S3 answers 412 [[15]](#r15). It suits results that are written once.

<a id="ls-18"></a>
## `LS-18` Redlock Debate
<!-- Lock Services |  | Five Redis servers, clocks, and what each side got right -->
A single Redis server that dies takes its locks along. Redlock asks five independent ones and holds the lock if at least three say yes. In 2016 Kleppmann called it "neither fish nor fowl": too expensive for efficiency, not safe enough for correctness [[1]](#r1). Sanfilippo answered a day later in the same clear words [[2]](#r2).

**The rule**: note the time, send `SET NX PX` to all five, count the answers, look at the clock again. What remains of the lease is lease − time spent − allowance for clocks [[3]](#r3). With our numbers, and clocks that differ by at most 200 millionths each: 10 s − 0.6 ms − 4 ms = 9.9954 s (**calc**).

![Five Redis servers. Before: servers 1, 2 and 3 have the lock of A. Then the clock of server 3 jumps ahead and its lock ends early. After: servers 3, 4 and 5 have the lock of B, while 1 and 2 still have the lock of A](./figures/redlock.svg)
*Figure 15: Two majorities of five always share a server. If that one forgets, both are valid.*

| Question | Kleppmann [[1]](#r1) | Sanfilippo [[2]](#r2) | What follows |
|---|---|---|---|
| Late write after a pause | no lock can prevent it. The store needs a number, and Redlock has none | true for every lock with an end. And if the store can order numbers, why do you need the lock? | both are right. No lock service replaces the check at the store |
| Number | must grow with each owner | the random value is enough: write it into the record first, and change the record only if it's still there | works for a record that everybody checks. It's a version check |
| A clock jumps | server 3 ends A's lock early, and B gets 3, 4 and 5 | don't set clocks by hand, and let the time service correct them slowly | "clocks run at nearly the same speed" needs a limit for the time service too ([Safe Lease Interval](../leases/README.md#lt-12)). "No clock ever jumps" has to be made true by whoever runs the servers |
| Pause while asking | shown as a second failure | wrong for Redlock: it looks at the clock after the majority has answered, and drops a lock that came too late | Sanfilippo is right. Only a pause **after** that look does harm |

- **A restart is the case to configure.** By default Redis has no log on disk, only snapshots that can be minutes old. With `appendonly yes` it flushes the log every second [[16]](#r16). Either way a server that loses power can forget A's lock and say yes to B. Take `appendonly yes` together with `appendfsync always`, or keep a restarted server out for longer than the longest lease [[3]](#r3). It's the same hole as a [lost vote in Raft](../../consensus/raft/README.md#ds-18).
- **The decision**: for efficiency one server is enough. For correctness you need a growing number, and a service that gives one out reliably already has a majority that agrees. Redlock stands between the two.

<a id="ls-19"></a>
## `LS-19` PostgreSQL Advisory Locks
<!-- Lock Services |  | A lock without a timer, next to the data -->
Before computers there was a lock without an end that worked. On a railway line with one track, a train may enter only if its driver holds the token, a staff, a tablet or a key. In the simplest form there's one for the whole stretch, so there's one train [[30]](#r30).

![A large hoop wrapped in red and white tape, with a small leather pouch, lies on a white slatted bench](./figures/railway-token.jpg)
*Figure 16: A railway token at Jiji station in Taiwan. On a line with this rule, no train enters the single track without it. Photo: Cheng-en Cheng, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:Token_%28for_railway_signalling%29_at_TRA_Jiji_Station_2007-06-27.jpg). Scaled down.*

Nobody takes it away because time has passed. That's its strength, and a lost token blocks the whole line. PostgreSQL's advisory locks are of this kind: a number that the database locks for you, without knowing what it means. They end with the transaction or with the connection, not by a timer [[17]](#r17).

```sql
BEGIN;
SELECT pg_advisory_xact_lock(42);              -- waits until it's free
UPDATE file SET body = '...' WHERE id = 42;    -- the lock and the write end together
COMMIT;
```

- **A relative without any owner** is a prepared transaction: its locks stay even when the connection is gone, see [Two-Phase Commit](../../transaction-protocols/two-phase-commit/README.md#st-15).
- **It needs no number for data in the same transaction.** If A sleeps, B waits. If the database ends A's connection, the transaction is rolled back, and A's late `COMMIT` meets a closed connection. For an email sent from inside the transaction this doesn't hold.
- **Outside this transaction it's a lock like the others.** If the database restarts or ends the connection, the lock is gone, and the worker may not know it yet. A file, another database or a second connection needs its own number check.
- **Give the sleeper an end.** `idle_in_transaction_session_timeout` is off by default. In the output below it's 500 ms, and the client pauses for 1.2 s: its connection is ended, and the late write doesn't arrive.
- **A machine that vanishes holds the lock for a long time.** The database learns of it from the operating system's test messages. With Linux's defaults they begin after 2 hours of silence, then come every 75 s, and 9 must stay without an answer [[31]](#r31): 7,200 + 9 × 75 = 7,875 s, more than 2 hours (**calc**). Lower `tcp_keepalives_idle`, `tcp_keepalives_interval` and `tcp_keepalives_count` for such workers.
- **Take the lock before the snapshot.** Under `REPEATABLE READ` the first statement fixes what the transaction sees, and here that's the one that waits for the lock. In the output below B waits for A, gets the lock, and still reads "118 invoices" after A has committed 119. If B then changes the same row, PostgreSQL refuses with an error. If it writes the old number somewhere else, nobody notices. Under `READ COMMITTED`, the default, B reads 119.
- **A pooler breaks the form that belongs to the connection.** PgBouncer in transaction mode may give your next transaction another connection, and its manual says "Never" for locks that belong to the connection, such as `pg_advisory_lock` [[18]](#r18). Use the form with `xact` in its name.

The program `pg_trials.py` starts a PostgreSQL server of its own and tries the sleeper, the snapshot at both levels, and the late write from [Fencing Tokens](#fe-08):

```text
$ python3 pg_trials.py
late write with 33 after 34: 0 rows
the sleeper, 500 ms allowed, 1.2 s asleep:
   FATAL:  terminating connection due to idle-in-transaction timeout
   in the file: 118 invoices
READ COMMITTED: B reads 119 invoices; in the file: B
REPEATABLE READ: B reads 118 invoices; ERROR:  could not serialize access due to concurrent update; in the file: 119 invoices
```

<a id="ls-20"></a>
## `LS-20` Long-Held Locks
<!-- Lock Services |  | The owner that works for six hours -->
Some jobs take six hours instead of a second. With a lease of 10 s that's 21,600 / 3 = 7,200 renewals in a row (**calc**), and a network cut of more than 6 s may already cost the lock, because then no renewal gets through in time ([Renewal Interval](../leases/README.md#lm-07)). So plan for the loss, and don't just take a longer lease.

| Choice | A dead worker blocks for | Work lost with the lock |
|---|---:|---:|
| Lease of 6 h, no renewal | up to 6 h | up to 6 h |
| Lease of 10 s, renewed | up to 10 s | up to 6 h |
| Lease of 10 s, intermediate result stored every 5 min, with the number | up to 10 s | up to 5 min |

- **Tie the renewal to progress.** A helper thread keeps the lock alive for a worker that hangs in an endless loop. Renew only if the work has moved since the last time. [Exercise 4](#by-26) plays both.
- **If a renewal fails, try again, and stop when your own time is over**, not at the first error. A worker that has lost its lock stops writing, even if it was nearly done.
- **Kubernetes says so itself.** The Go library with which its controllers elect a leader has the sentence "This implementation does not guarantee that only one client is acting as a leader (a.k.a. fencing)" at its top [[19]](#r19). A group of voters can give a leader a lease in two ways, and both are in [Leader Read Leases](../leases/README.md#sy-17).

<a id="rc-21"></a>
## `RC-21` GitHub, December 22, 2012
<!-- Real Cases | It really happened | Kill orders that never arrived, and pairs of file servers that shot each other -->
A lock can also be enforced with the power switch: before the second server takes over, it turns the first one off. Engineers call that STONITH, "shoot the other node in the head". It's fencing as well, and more about it is in [Failover & Promotion](../../replication-mechanics/failover-promotion/README.md).

**What people saw.** GitHub was down on a Saturday, and came back at 20:23 Pacific time. The recovery took more than five hours. The company called it one of the worst outages in its history [[20]](#r20).

**What happened inside.** GitHub kept its files on pairs of servers, one active and one standby. A program called Heartbeat watched whether the partner was still there.

![One pair of servers in four rows. First the network stands still for about 90 seconds and neither hears the other. Then the standby server sends a kill order that gets lost, and wants to take over. Then the network is back and both expect to be active. Last, both orders arrive and both servers are off](./figures/github.svg)
*Figure 17: The order to shoot traveled over the network whose failure had triggered it. After the report, which gives no exact minute for these steps.*

1. During maintenance, a program on one of two network switches was ended on purpose. The second switch misread the silence and took the more disruptive of its two ways. All traffic between the switches to which the servers are connected was blocked for about a minute and a half.
2. Many file servers heard nothing from their partner for too long. They sent the order to turn it off, and tried to take over. Some of these orders didn't get through the broken network.
3. The network came back. In a number of pairs both servers expected to be active. They turned each other off, and both were down.

**The cause**, in the terms of this page: a fence works only when it's confirmed. An order that was sent isn't a server that's off.

**What they changed.** They put the program that takes over into maintenance mode before every change of the network, however small. They announced a review of all their settings for failover, and were working with their hosting provider on the way over which the pairs talk to each other. In the recovery itself, they first found out for each pair which server had been active last, because that one had the newest data. Where the central logs didn't tell, they started one server without its file service and read its own logs.

In the laundry room: Viggo shouts up the stairs that Tamsin must tear up her slip. The door to the stairs is shut, so she may not have heard it. He goes to the machine all the same.

<a id="rc-22"></a>
## `RC-22` HBase & the Long Pause, 2010 to 2012
<!-- Real Cases |  | A server declared dead wakes up and opens a new log -->
HBase is a database on many servers. Each region server writes changes into its own log first. If the master holds it for dead, it takes the logs, splits them, and hands the work to others. That's a lock with another name: "I'm the one who writes this log."

**What could be lost.** In March 2010 a developer described this order of events as issue HBASE-2312 [[21]](#r21):

1. Server 1 is about to begin a new log file. The old one is closed, the new one doesn't exist yet.
2. The clean-up of its memory stops the whole server. The issue calls it "GC Pause of Death".
3. The master lists the log files of server 1 and begins to split them.
4. Server 1 wakes up, creates the new log and writes a change into it. The master has already made its list, so the change is lost.

At first it was called "a very corner case". In December 2010 one of the developers wrote that they had hit it twice in one week [[22]](#r22).

**The idea that failed.** Somebody proposed a lock file that server 1 checks before it creates the log. The answer in the discussion [[22]](#r22) could stand on this page: "The GC pause could hit between the two."

![Left before the change: server 1 wakes up and creates log 4 in its folder, which the master has already read. Right after the change: the master has renamed the folder, and creating log 4 fails because the folder doesn't exist](./figures/hbase.svg)
*Figure 18: The late writer isn't asked whether it's late. Its folder is gone. After the issue's description.*

**What was changed.** Before the master reads anything, it renames the folder of server 1. Until then the file system created missing folders by itself. Now a new call fails if the folder is missing. The plan was that server 1 then restarts itself. For logs that are open already the file system has a lease of its own: the master takes it over, and the old server's next write there fails. The change came with HBase 0.92.0 in January 2012, and its code has the rename with the comment "so a rogue RS doesn't create more HLogs" [[32]](#r32). RS is a region server, an HLog its log. The second half needed the new call in Hadoop's file system, and the discussion notes that version 0.20.205, with which 0.92 was built, lacked it [[22]](#r22). If the call is missing, HBase quietly takes the old one, which creates the folder again, and only a line for debugging says so [[33]](#r33). So the protection depended on which Hadoop you ran.

In the laundry room: the caretaker carries the machine into another room before Viggo loads it. Tamsin can wake up whenever she likes, and finds an empty corner.

<a id="rc-23"></a>
## `RC-23` Jepsen & etcd Locks, 2020
<!-- Real Cases |  | A correct store, and locks that lost 18 % of the updates -->
Jepsen is a test lab for distributed databases. In January 2020 it tested etcd 3.4.3 [[9]](#r9).

**What they saw.** Reads, writes and transactions kept all their promises. The locks didn't. Two clients could hold the same lock at once, even in a healthy cluster without any failure. With leases of 1, 2 or 3 s a few minutes of testing were usually enough.

**How much was lost.** Five clients added numbers to a set in memory, protected by the lock. Each one read the set and wrote it back about a second later. With leases of 2 s and a process pause every 5 s, about 18 % of the confirmed updates were lost.

**Two causes.**

- **A bug.** A client waited for the lock, and its own lease ended meanwhile. When the lock became free, the server didn't check this lease again and said: it's yours. That was repaired. Today's code looks up its own key once more after the wait, and otherwise returns "session is expired" [[12]](#r12).
- **No bug.** The rest is Tamsin. The report calls distributed locks "fundamentally unsafe" where nobody can say how long a pause or a message may take. etcd's developers agreed: the lock is safe for data in etcd with a check of the revision, and weaker for everything outside [[23]](#r23).

```mermaid
sequenceDiagram
    participant C1 as Client 1
    participant E as etcd 3.4.3
    participant C2 as Client 2
    participant C3 as Client 3
    C1->>E: lock?
    E-->>C1: yours
    C2->>E: lock? (waits)
    Note over E,C2: The lease of client 2 ends<br/>while it waits
    C1->>E: release
    E-->>C2: yours (not checked)
    C3->>E: lock?
    E-->>C3: yours
```
*Figure 19: The bug. Client 2 gets a lock without a lease, so nothing keeps client 3 out. After the report, with client 3 added to show what follows.*

**What was wrong in the documentation.** etcd's own example took a lock and then wrote with a plain `put`, without tying the write to the lock. The developers announced better documentation, and named the check of the revision as etcd's fencing token.

In the laundry room: the board was honest, the slips were numbered, and the machine had no keypad.

# Build your own
A lock service, a store and two workers, in about 200 lines of Python. The second step ruins the file, the third one saves it. Everything runs on your own computer, with 1 s instead of 10 s. You need Python 3.9 or later on macOS or Linux, because the pause is a signal that Windows doesn't have. Save each program under the name that stands in its line "Run", all in one folder: from step 2 on they use each other.

<a id="by-24"></a>
## `BY-24` A Lock Service, Two Workers & a Pause
<!-- Build Your Own | It fails first, then it holds | From a board with slips to a store that says no -->
**Step 1: the board.** A lock is an owner, a number and an end. `release` compares the number, so nobody takes down somebody else's slip.

```python
# Step 1: the board. A lock with an owner, an end and a running number.
# Run: python3 step1.py
import time


class Locks:
    def __init__(self, lease=1.0, last=32, clock=time.monotonic):
        self.lease, self.last, self.clock = lease, last, clock
        self.held = {}                              # name -> (owner, number, end)

    def acquire(self, name, owner):
        _, _, end = self.held.get(name, (None, 0, 0))
        if name in self.held and self.clock() < end:
            return None                             # somebody has it, and the time isn't over
        self.last += 1
        self.held[name] = (owner, self.last, self.clock() + self.lease)
        return self.last

    def release(self, name, number):
        if name in self.held and self.held[name][1] == number:
            del self.held[name]                     # only your own slip may be taken down
            return True
        return False


if __name__ == "__main__":
    board = Locks()
    print("0.0 s  A asks:", board.acquire("file-42", "A"))
    print("0.0 s  B asks:", board.acquire("file-42", "B"))
    time.sleep(1.05)
    print("1.0 s  B asks:", board.acquire("file-42", "B"))
    print("       A gives back 33:", board.release("file-42", 33))
    print("       B gives back 34:", board.release("file-42", 34))
```

```text
$ python3 step1.py
0.0 s  A asks: 33
0.0 s  B asks: None
1.0 s  B asks: 34
       A gives back 33: False
       B gives back 34: True
```

B asks again after 1.05 s and gets 34. A's 33 can't remove it.

**Step 2: the sleeper.** Board and store become small servers on your own computer, and each worker becomes a process. A stops itself with `SIGSTOP`, the signal that no program can refuse, exactly between reading and writing. The main program wakes it up when B has written.

The program is longer than the idea. Three parts of it matter:

- `worker` is the job: get the lock, read the orders, write the file, release. The accident is the line with `SIGSTOP` and the `write` below it.
- `play` is the director: start A, wait until it has stopped, add order 119, let B work, wake A.
- `serve` and `client` are only the telephone line between the processes. Type them and move on.

```python
# Step 2: board and store are servers, the workers are processes, and worker A is put to sleep.
# Run: python3 step2.py
import atexit, json, os, signal, socket, socketserver, subprocess, sys, threading, time
from step1 import Locks

FILE = "file-42"


class Store:
    """Keeps files, and takes every write."""
    def __init__(self):
        self.files = {}

    def read(self, name):
        return self.files.get(name)

    def write(self, name, body, number):
        self.files[name] = body
        return "stored"


def serve(thing, *calls):
    """Answers lines such as ["read", "file-42"] on a free port, one call at a time."""
    one_at_a_time = threading.Lock()

    class Handler(socketserver.StreamRequestHandler):
        def handle(self):
            while line := self.rfile.readline(65536):
                try:
                    call, *args = json.loads(line)
                    if call not in calls:
                        raise ValueError(call)
                    with one_at_a_time:
                        answer = getattr(thing, call)(*args)
                except Exception:                   # a stranger's line never stops the server
                    answer = "bad request"
                self.wfile.write(json.dumps(answer).encode() + b"\n")

    server = socketserver.ThreadingTCPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return server.server_address[1]


def client(port):
    line = socket.create_connection(("127.0.0.1", port)).makefile("rw")

    def call(*words):
        line.write(json.dumps(words) + "\n")
        line.flush()
        return json.loads(line.readline())
    return call


def say(began, words):                              # time.time(), because two processes share only this clock
    print(f"{time.time() - began:.1f} s  {words}", flush=True)


def worker(me, board, store, began, sleepy):
    time.sleep(max(0, began - time.time()))         # Python needs a moment to start, so 0.0 s is agreed on
    while (number := board("acquire", FILE, me)) is None:
        time.sleep(0.01)
    say(began, f"{me} has the lock, number {number}")
    orders = store("read", "orders")                # the job: one invoice for each order
    if sleepy:
        say(began, f"{me} has read {orders} orders and falls asleep")
        os.kill(os.getpid(), signal.SIGSTOP)        # nothing of this process runs from here ...
    answer = store("write", FILE, f"{orders} invoices", number)        # ... to here
    say(began, f"{me} writes {orders} invoices with number {number}: {answer}")
    board("release", FILE, number)


def start(program, me, *words):
    child = subprocess.Popen([sys.executable, program, me, *map(str, words)])
    atexit.register(lambda: child.poll() is None and child.kill())     # leave nobody behind
    return child


def play(program, store):
    signal.signal(signal.SIGTERM, lambda *_: sys.exit(1))
    store.files["orders"] = 118
    ports = serve(Locks(), "acquire", "release"), serve(store, "read", "write")
    began = time.time() + 0.5
    a = start(program, "A", *ports, began, "sleepy")
    os.waitpid(a.pid, os.WUNTRACED)                 # returns when A has stopped
    store.files["orders"] = 119
    say(began, "a customer sends order 119")
    start(program, "B", *ports, began).wait()       # B waits for the end of A's time, and works
    os.kill(a.pid, signal.SIGCONT)
    a.wait()
    print("file 42:", store.files[FILE])


def main(program, store):
    if len(sys.argv) > 1:
        me, board, port, began, *sleepy = sys.argv[1:]
        worker(me, client(int(board)), client(int(port)), float(began), sleepy)
    else:
        play(program, store)


if __name__ == "__main__":
    main(__file__, Store())
```

```text
$ python3 step2.py
0.0 s  A has the lock, number 33
0.0 s  A has read 118 orders and falls asleep
0.0 s  a customer sends order 119
1.0 s  B has the lock, number 34
1.0 s  B writes 119 invoices with number 34: stored
1.0 s  A writes 118 invoices with number 33: stored
file 42: 118 invoices
```

Both writes say "stored", nobody saw an error, and order 119 has no invoice. The board made no mistake: A had 33 and B had 34, one after the other.

**Step 3: the keypad.** The store keeps the highest number per file. The rest stays as it was.

```python
# Step 3: the store remembers the highest number, and refuses everything below it.
# Run: python3 step3.py
from step2 import Store, main


class CheckingStore(Store):
    def __init__(self):
        super().__init__()
        self.highest = {}                           # name of the file -> highest number so far

    def show(self, name, number):
        if type(number) is not int or number < self.highest.get(name, 0):
            return False
        self.highest[name] = number                 # compare and remember in one go
        return True

    def write(self, name, body, number):
        if not self.show(name, number):
            return f"REFUSED, {self.highest.get(name, 0)} was here"
        return super().write(name, body, number)


if __name__ == "__main__":
    main(__file__, CheckingStore())
```

```text
$ python3 step3.py
0.0 s  A has the lock, number 33
0.0 s  A has read 118 orders and falls asleep
0.0 s  a customer sends order 119
1.0 s  B has the lock, number 34
1.0 s  B writes 119 invoices with number 34: stored
1.0 s  A writes 118 invoices with number 33: REFUSED, 34 was here
file 42: 119 invoices
```

This store keeps the number in memory, so it forgets it when it's restarted, and then takes the 33. A real one writes it to the disk together with the file.

**Step 4: a job that reads the file.** A and B each want to add a line. The store compares at every write, as in step 3.

```python
# Step 4: a job that reads the file, adds a line and writes it back. A wakes up between B's read and B's write.
# Run: python3 step4.py          the number comes only with the write
#      python3 step4.py show     B shows its number before it reads
import sys
from step3 import CheckingStore


def play(show_first):
    store = CheckingStore()
    store.write("file-42", ["118"], 32)             # yesterday's owner

    def begin(me, number):
        if show_first:
            print(f"{me} shows {number}: {store.show('file-42', number)}")
        lines = store.read("file-42")
        print(f"{me} reads {lines}")
        return lines

    def finish(me, number, lines, new):
        print(f"{me} writes {lines + [new]} with {number}: {store.write('file-42', lines + [new], number)}")

    seen_by_a = begin("A", 33)                      # A reads and falls asleep. Its time runs out
    seen_by_b = begin("B", 34)                      # B is the owner now, and reads
    finish("A", 33, seen_by_a, "A's line")          # A wakes up
    finish("B", 34, seen_by_b, "B's line")
    return store.read("file-42")


if __name__ == "__main__":
    print("file 42:", play(show_first="show" in sys.argv[1:]))
```

```text
$ python3 step4.py
A reads ['118']
B reads ['118']
A writes ['118', "A's line"] with 33: stored
B writes ['118', "B's line"] with 34: stored
file 42: ['118', "B's line"]
```

A was told "stored", and its line is gone. Now B shows its number before it reads:

```text
$ python3 step4.py show
A shows 33: True
A reads ['118']
B shows 34: True
B reads ['118']
A writes ['118', "A's line"] with 33: REFUSED, 34 was here
B writes ['118', "B's line"] with 34: stored
file 42: ['118', "B's line"]
```

A's line isn't in the file this time either. But A knows it, and can ask for the lock again.

<a id="by-25"></a>
## `BY-25` Break It
<!-- Build Your Own |  | A blind release, and four of five runs for nothing -->
Take the comparison out of `release`, as in a plain `DEL`. Five workers want the file, and A oversleeps once.

```python
# Break it 1: whoever is done takes down the slip that hangs there, without reading it.
# Five workers want the same file. Everybody needs 4 s, a slip lasts 10 s, and A oversleeps once.
# Run: python3 break1.py         blind release
#      python3 break1.py own     release only your own number
#      python3 break1.py late    blind release, and the number comes only with the write
import heapq, sys
from step1 import Locks
from step3 import CheckingStore


class BlindLocks(Locks):
    def release(self, name, number):
        return self.held.pop(name, None) is not None


def play(kind, show_first=True):
    now = [0.0]
    board, store = kind(lease=10, clock=lambda: now[0]), CheckingStore()
    waiting, inside, most, result = list("BCDE"), {}, 0, []
    events = [(0.0, 0, "try", "A"), (10.0, 1, "try", None)]
    while events:
        now[0], _, what, who = heapq.heappop(events)
        if what == "try" and (who or waiting):
            who = who or waiting[0]
            number = board.acquire("file-42", who)
            if number:
                if who in waiting:
                    waiting.remove(who)
                if show_first:
                    store.show("file-42", number)   # as in step 4
                inside[who] = number
                print(f"{now[0]:4.0f} s  {who} gets {number}.   Inside: {' and '.join(inside)}")
                heapq.heappush(events, (12.0 if who == "A" else now[0] + 4, number, "done", who))
        if what == "done":
            number = inside.pop(who)
            answer = store.write("file-42", f"version of {who}", number)
            result.append((who, answer))
            print(f"{now[0]:4.0f} s  {who} writes with {number}: {answer}")
            board.release("file-42", number)
            heapq.heappush(events, (now[0], 99, "try", None))      # the next one in line looks at the board
        most = max(most, len(inside))
    return result, most


if __name__ == "__main__":
    result, most = play(Locks if "own" in sys.argv[1:] else BlindLocks, "late" not in sys.argv[1:])
    print(f"stored: {', '.join(w for w, a in result if a == 'stored')}")
    assert len(result) == 5
```

```text
$ python3 break1.py
   0 s  A gets 33.   Inside: A
  10 s  B gets 34.   Inside: A and B
  12 s  A writes with 33: REFUSED, 34 was here
  12 s  C gets 35.   Inside: B and C
  14 s  B writes with 34: REFUSED, 35 was here
  14 s  D gets 36.   Inside: C and D
  16 s  C writes with 35: REFUSED, 36 was here
  16 s  E gets 37.   Inside: D and E
  18 s  D writes with 36: REFUSED, 37 was here
  20 s  E writes with 37: stored
stored: E
```

From 10 s to 18 s there are always two inside. B, C and D were on time, and all three were refused, because the next one had already shown a higher number. If the number comes only with the write, all of them get through, but two are still inside at once:

```text
$ python3 break1.py late
   0 s  A gets 33.   Inside: A
  10 s  B gets 34.   Inside: A and B
  12 s  A writes with 33: stored
  12 s  C gets 35.   Inside: B and C
  14 s  B writes with 34: stored
  14 s  D gets 36.   Inside: C and D
  16 s  C writes with 35: stored
  16 s  E gets 37.   Inside: D and E
  18 s  D writes with 36: stored
  20 s  E writes with 37: stored
stored: A, B, C, D, E
```

With the comparison in `release`:

```text
$ python3 break1.py own
   0 s  A gets 33.   Inside: A
  10 s  B gets 34.   Inside: A and B
  12 s  A writes with 33: REFUSED, 34 was here
  14 s  B writes with 34: stored
  14 s  C gets 35.   Inside: C
  18 s  C writes with 35: stored
  18 s  D gets 36.   Inside: D
  22 s  D writes with 36: stored
  22 s  E gets 37.   Inside: E
  26 s  E writes with 37: stored
stored: B, C, D, E
```

A's mistake costs one run, its own. At 12 s nothing is released, and C waits until B is done.

<a id="by-26"></a>
## `BY-26` Exercises
<!-- Build Your Own |  | Four questions, from a sum to an endless loop -->
**1. Easy.** The lease is 10 s, and you now renew every 2 s instead of 3 s. Which pauses are harmless, and what's the chance of a late write after a pause of 9 s?

<details><summary>Answer</summary>

Right after a renewal 10 s are left, right before the next one 8 s. So up to 8 s nothing happens, and above 10 s it always does, if somebody is waiting. For 9 s the chance is (9 − 8) / 2 = 50 %. With 3 s between renewals it was (9 − 7) / 3 = 67 %. Renewing more often helps a little against medium pauses, and not at all against long ones.

</details>

**2. Medium.** The board falls off the wall: the lock service restarts and begins to count at 1 again. What does the store say? And how does the service find the right place to go on?

<details><summary>Answer</summary>

```python
# Exercise 2: the board falls off the wall and forgets its counter. Where may it go on?
from step1 import Locks
from step3 import CheckingStore

FILE = "file-42"


def night(title, restart_at):
    """A writes with 33. B gets 34 and falls asleep before the store has seen it. Then the board restarts."""
    store, board = CheckingStore(), Locks()
    store.write(FILE, "A's version", board.acquire(FILE, "A"))
    board.release(FILE, 33)
    late = board.acquire(FILE, "B")
    board = Locks(last=restart_at(store.highest[FILE]))
    number = board.acquire(FILE, "C")
    print(f"{title}: C gets {number}: {store.write(FILE, 'version of C', number)}")
    print(f"   B wakes up with {late}: {store.write(FILE, 'version of B', late)}. In the file: {store.read(FILE)}")
    return store.read(FILE)


night("begin at 1 again", lambda highest: 0)
assert night("one above the store's highest", lambda highest: highest) == "version of B"        # the accident
assert night("far above it", lambda highest: highest + 1_000_000) == "version of C"
```

```text
$ python3 ex2.py
begin at 1 again: C gets 1: REFUSED, 33 was here
   B wakes up with 34: stored. In the file: version of B
one above the store's highest: C gets 34: stored
   B wakes up with 34: stored. In the file: version of B
far above it: C gets 1000034: stored
   B wakes up with 34: REFUSED, 1000034 was here. In the file: version of C
```

Beginning at 1 again, the honest C is refused, and so are all others until the counter has reached 33. One above the store's highest looks clever and is worse. The store can't know that B already has 34, so 34 is given out twice, and B's old version replaces C's. Far above works, as long as the jump is larger than all numbers that are given out and not yet shown. The real cure is a counter that lies on the disk before its number leaves the house.

</details>

**3. Medium.** Build the store that compares versions, without any lock. How many runs do 10 workers need who all want to add a line, if they always start together?

<details><summary>Answer</summary>

```python
# Exercise 3: no lock at all. A write names the version that it was made from.
import sys


class VersionStore:
    def __init__(self):
        self.body, self.version = [], 7

    def read(self):
        return list(self.body), self.version

    def write(self, body, made_from):
        if made_from != self.version:
            return False
        self.body, self.version = body, self.version + 1
        return True


def play(workers):
    store, runs, todo = VersionStore(), 0, [f"line {n}" for n in range(1, workers + 1)]
    while todo:
        begun = [(line, *store.read()) for line in todo]        # all of them start together again
        runs += len(begun)
        todo = [line for line, body, version in begun if not store.write(body + [line], version)]
    assert len(store.body) == workers                           # nothing is lost
    return runs


workers = int(sys.argv[1]) if len(sys.argv) > 1 else 10
runs = play(workers)
assert runs == workers * (workers + 1) // 2
print(f"{workers} workers, {runs} runs, {runs - workers} of them for nothing")
```

```text
$ python3 ex3.py
10 workers, 55 runs, 45 of them for nothing
```

```text
$ python3 ex3.py 3
3 workers, 6 runs, 3 of them for nothing
```

In each round one gets through, so it's 10 + 9 + ... + 1 = 10 × 11 / 2 = 55. Nothing is lost, but 45 runs are wasted. For a job of one second that's bearable, for one of an hour it isn't.

</details>

**4. Hard.** A worker has finished 7 files and hangs in an endless loop. Its helper thread renews the lock every 3 s. When does the next worker get it? Change the helper so that it doesn't last forever.

<details><summary>Answer</summary>

```python
# Exercise 4: a worker hangs in an endless loop, and its helper thread goes on extending the lock.
# Run: python3 ex4.py            extends always
#      python3 ex4.py progress   extends only if the work has moved
import sys


def play(progress_only):
    lease, every, end, seen = 10, 3, 10, 0
    done = lambda t: min(t, 7)                      # files finished after t seconds. It hangs at 7
    for now in range(every, 3601, every):
        if now >= end:
            return f"free again after {end} s"
        if not progress_only or done(now) > seen:
            seen, end = done(now), now + lease
    return "still locked after an hour"


print(play("progress" in sys.argv[1:]))
```

```text
$ python3 ex4.py
still locked after an hour
```

```text
$ python3 ex4.py progress
free again after 19 s
```

At 9 s the helper sees 7 files instead of 6, and renews for the last time, until 19 s. At 12 s nothing has moved, so it stays silent. The price: a single step that takes longer than the lease loses the lock although the worker is healthy. So the work has to report progress more often than the lease lasts.

</details>

The other programs print the tables and graphs of this page: `python3 story.py`, `python3 orders.py`, `python3 wire.py`, and `python3 pauses.py`, which takes about 45 s. `python3 pg_trials.py` needs an installed PostgreSQL.

# Reference
To look things up.

<a id="rf-27"></a>
## `RF-27` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | What's true |
|---|---|
| "I hold the lock, so I'm alone." | You held it when you last asked. At the moment of the write nobody knows |
| "I check once more right before the write." | The pause fits between the check and the write. It gets rarer, not impossible |
| "A better lock service solves it." | etcd's store kept every promise in Jepsen's test, and its locks still lost updates. The store that's written to has to compare |
| "The random value in Redis is a fencing token." | It names the owner. It can't say who came later |
| "With tokens there's only one worker at a time." | There can be two. The older one's write is refused, its other effects aren't: an email is sent |
| "Comparing at the write is enough." | Only if the job doesn't read what it changes. Otherwise show the number before the first read |
| "I delete my lock at the end." | Perhaps it's somebody else's by then. Compare and delete in one step |
| "A longer lease is safer." | It makes late writes rarer, and a dead worker blocks everybody for longer |

<a id="rf-28"></a>
## `RF-28` Glossary
<!-- Reference |  | Terms with an everyday image -->
| Term | Meaning | Everyday image |
|---|---|---|
| Advisory lock | binds only those who ask for it | a "please knock" sign on a door without a lock |
| Create revision | etcd's counter at the moment a key was created | the number printed on the slip |
| ETag | a name for one version of a stored object | the date on a bus timetable |
| Fencing | keeping a former owner from changing anything | the keypad on the machine's door |
| Fencing token | a number that grows with each owner and is compared by the store | the number on the slip |
| Herd effect | all who wait wake up for one lock | one parking space, fifty cars |
| Lease | a lock with an end | "2 to 4 o'clock" |
| Lock delay | time in which nobody gets a lost lock | airing the room before the next guest |
| Optimistic concurrency | nobody holds anything, the write names the version it was made from | "change it only if it still says what I read" |
| STONITH | turning the other server off before taking over | pulling the plug |

<a id="rf-29"></a>
## `RF-29` Sources
<!-- Reference |  | Where every claim comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Kleppmann, "How to do distributed locking", 2016 [link](https://martin.kleppmann.com/2016/02/08/how-to-do-distributed-locking.html) | `read` |
| <a id="r2"></a>2 | Sanfilippo, "Is Redlock safe?", 2016 [link](http://antirez.com/news/101) | `read` |
| <a id="r3"></a>3 | Redis documentation, "Distributed Locks with Redis" [link](https://redis.io/docs/latest/develop/clients/patterns/distributed-locks/) | `read` |
| <a id="r4"></a>4 | Redis documentation, "SET" [link](https://redis.io/docs/latest/commands/set/) | `read` |
| <a id="r5"></a>5 | Redis documentation, "DELEX" [link](https://redis.io/docs/latest/commands/delex/) | `read` |
| <a id="r6"></a>6 | Valkey documentation, "SET" [link](https://valkey.io/commands/set/) | `read` |
| <a id="r7"></a>7 | Valkey documentation, "DELIFEQ" [link](https://valkey.io/commands/delifeq/) | `read` |
| <a id="r8"></a>8 | Burrows, "The Chubby lock service for loosely-coupled distributed systems", *OSDI* 2006 [link](https://static.googleusercontent.com/media/research.google.com/en//archive/chubby-osdi06.pdf) | `read` |
| <a id="r9"></a>9 | Kingsbury, "Jepsen: etcd 3.4.3", 2020 [link](https://jepsen.io/analyses/etcd-3.4.3) | `read` |
| <a id="r10"></a>10 | etcd documentation 3.6, "Disaster recovery" [link](https://etcd.io/docs/v3.6/op-guide/recovery/) | `read` |
| <a id="r11"></a>11 | HashiCorp, Consul documentation, "Sessions" [link](https://developer.hashicorp.com/consul/docs/dynamic-app-config/sessions) | `read` |
| <a id="r12"></a>12 | etcd 3.7.0, `client/v3/concurrency/mutex.go` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.7.0/client/v3/concurrency/mutex.go) | `read` |
| <a id="r13"></a>13 | Apache ZooKeeper 3.9 documentation, "Recipes and Solutions" [link](https://zookeeper.apache.org/doc/r3.9.3/recipes.html) | `read` |
| <a id="r14"></a>14 | etcd documentation 3.6, "Why gRPC gateway" [link](https://etcd.io/docs/v3.6/dev-guide/api_grpc_gateway/) | `read` |
| <a id="r15"></a>15 | Amazon S3 User Guide, "How to prevent object overwrites with conditional writes" [link](https://docs.aws.amazon.com/AmazonS3/latest/userguide/conditional-writes.html) | `read` |
| <a id="r16"></a>16 | Redis 8.12.0, `redis.conf`, comments on `appendonly` and `appendfsync` [link](https://raw.githubusercontent.com/redis/redis/8.12.0/redis.conf) | `read` |
| <a id="r17"></a>17 | PostgreSQL 17 documentation, "Explicit Locking" [link](https://www.postgresql.org/docs/17/explicit-locking.html) | `read` |
| <a id="r18"></a>18 | PgBouncer documentation, "Features" [link](https://www.pgbouncer.org/features.html) | `read` |
| <a id="r19"></a>19 | Kubernetes, client-go 0.35.0, `tools/leaderelection/leaderelection.go` [link](https://raw.githubusercontent.com/kubernetes/client-go/v0.35.0/tools/leaderelection/leaderelection.go) | `read` |
| <a id="r20"></a>20 | Imbriaco, "Downtime last Saturday", GitHub, December 26, 2012 [link](https://github.blog/news-insights/the-library/downtime-last-saturday/) | `read` |
| <a id="r21"></a>21 | Apache HBase, issue HBASE-2312, "Possible data loss when RS goes into GC pause while rolling HLog", description and state [link](https://issues.apache.org/jira/browse/HBASE-2312) | `read` |
| <a id="r22"></a>22 | Apache HBase, the discussion of HBASE-2312, March 2010 to November 2011, as data [link](https://issues.apache.org/jira/rest/api/2/issue/HBASE-2312?fields=fixVersions,resolution,comment) | `read` |
| <a id="r23"></a>23 | etcd, "Latest Jepsen Results against etcd 3.4.3", January 30, 2020 [link](https://etcd.io/blog/2020/jepsen-343-results/) | `read` |
| <a id="r24"></a>24 | Redis documentation, "WAIT" [link](https://redis.io/docs/latest/commands/wait/) | `read` |
| <a id="r25"></a>25 | HashiCorp, Consul documentation, "KV Store HTTP API" [link](https://developer.hashicorp.com/consul/api-docs/kv) | `read` |
| <a id="r26"></a>26 | Redis documentation, "Redis serialization protocol specification" [link](https://redis.io/docs/latest/develop/reference/protocol-spec/) | `read` |
| <a id="r27"></a>27 | etcd 3.6.0, `server/embed/serve.go`, `EmitUnpopulated: false` [link](https://raw.githubusercontent.com/etcd-io/etcd/v3.6.0/server/embed/serve.go) | `read` |
| <a id="r28"></a>28 | Amazon Web Services, "Amazon S3 now supports conditional writes", August 20, 2024 [link](https://aws.amazon.com/about-aws/whats-new/2024/08/amazon-s3-conditional-writes/) | `read` |
| <a id="r29"></a>29 | Amazon Web Services, "Amazon S3 adds new functionality for conditional writes", November 2024 [link](https://aws.amazon.com/about-aws/whats-new/2024/11/amazon-s3-functionality-conditional-writes/) | `read` |
| <a id="r30"></a>30 | Wikipedia, "Token (railway signalling)" [link](https://en.wikipedia.org/wiki/Token_%28railway_signalling%29) | `read` |
| <a id="r31"></a>31 | Linux 6.12 documentation, "IP Sysctl", `tcp_keepalive_time`, `_probes`, `_intvl` [link](https://docs.kernel.org/6.12/networking/ip-sysctl.html) | `read` |
| <a id="r32"></a>32 | Apache HBase 0.92.0, `MasterFileSystem.java` [link](https://raw.githubusercontent.com/apache/hbase/0.92.0/src/main/java/org/apache/hadoop/hbase/master/MasterFileSystem.java) | `read` |
| <a id="r33"></a>33 | Apache HBase 0.92.0, `SequenceFileLogWriter.java` [link](https://raw.githubusercontent.com/apache/hbase/0.92.0/src/main/java/org/apache/hadoop/hbase/regionserver/wal/SequenceFileLogWriter.java) | `read` |
