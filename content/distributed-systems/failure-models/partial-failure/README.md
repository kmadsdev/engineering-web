<!-- AD-08.09 | deep | M -->
# Partial Failure
`AD-08.09` [Distributed Systems](../../README.md) › Theory › Failure Models · about 63 minutes

One computer asks another one to do something, and no answer comes. Was it done? This page is about the only honest reply, "I don't know", and about programs that stay right all the same. It matters wherever two computers work together: payments, orders, bookings. After this page you can say what silence proves and what it doesn't, write a client that never pays twice, and ask a real database what became of a lost "yes".

The mean part: the program that takes silence for a "no" passes every test on a good day.

**Needs**: nothing for Level 1. For Level 2 it helps to know [Two Generals Problem](../../fundamental-limits/two-generals-problem/README.md), which shows why no exchange of messages removes the doubt. **Leads to**: [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Sagas](../../transaction-protocols/sagas/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Leif Isn't Back</a></td><td>Four things that may have happened, and one empty hallway</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Second Envelope</a></td><td>Why both obvious answers are wrong in two of the four stories</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Number 17</a></td><td>A number, two books and a careful question</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Hallway to Computers</a></td><td>Why a power cut in your own kitchen is the easy case</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Ambiguous Outcomes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Ambiguous Outcomes</h3>
    <h8>What silence means</h8></td>
    <td nowrap><code>AO-05</code></td><td><a href="#ao-05">Three Outcomes</a></td><td>Which errors are a clear no, and which only sound like one</td></tr>
    <tr><td nowrap><code>AO-06</code></td><td><a href="#ao-06">Total vs Partial Failure</a></td><td>What a single computer gives you for free, and a second one takes away</td></tr>
    <!-- Client Handling -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Client Handling</h3>
    <h8>After the silence</h8></td>
    <td nowrap><code>CH-07</code></td><td><a href="#ch-07">Retries With a Number</a></td><td>Which operations may simply be repeated, and what makes the others so</td></tr>
    <tr><td nowrap><code>CH-08</code></td><td><a href="#ch-08">Status Queries & Cancels</a></td><td>Asking what became of 17, and making a no stay a no</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Intent Log</a></td><td>Why the note comes before the call, and what finds the rest at night</td></tr>
    <tr><td nowrap><code>CH-10</code></td><td><a href="#ch-10">Decision Table</a></td><td>What to do after a timeout, by kind of operation</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Slow Motion -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Slow Motion</h3>
    <h8>One debit, four times</h8></td>
    <td nowrap><code>SM-11</code></td><td><a href="#sm-11">Four Worlds in Slow Motion</a></td><td>What each side knows at each moment, in ms</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Killed, Frozen & Cut Off</a></td><td>What a client sees when a real server dies, freezes or never hears it</td></tr>
    <!-- Unknown on the Wire -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Unknown on the Wire</h3>
    <h8>How systems say it</h8></td>
    <td nowrap><code>UE-13</code></td><td><a href="#ue-13">Error Codes for "Unknown"</a></td><td>The names that real interfaces give to the empty hallway</td></tr>
    <tr><td nowrap><code>UE-14</code></td><td><a href="#ue-14">COMMIT Without an Answer</a></td><td>Thirteen bytes, a lost yes, and a database that can be asked</td></tr>
    <!-- Races & Crashes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Races & Crashes</h3>
    <h8>When messages overtake each other</h8></td>
    <td nowrap><code>RA-15</code></td><td><a href="#ra-15">Status Query Race</a></td><td>Why "never seen" and an 18 make two debits</td></tr>
    <tr><td nowrap><code>RA-16</code></td><td><a href="#ra-16">Client Crash Points</a></td><td>A client that dies before the note, after it, and after sending</td></tr>
    <!-- Failures at Scale -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Failures at Scale</h3>
    <h8>From one call to many</h8></td>
    <td nowrap><code>FS-17</code></td><td><a href="#fs-17">Fan-Out</a></td><td>How 1 in 10,000 becomes 1 in 100</td></tr>
    <tr><td nowrap><code>FS-18</code></td><td><a href="#fs-18">Expected Failures in a Fleet</a></td><td>How many of 10,000 servers and their disks break today</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened to others</h8></td>
    <td nowrap><code>RC-19</code></td><td><a href="#rc-19">Facebook's IPO, 2012</a></td><td>Orders sent again, because the confirmations were missing</td></tr>
    <tr><td nowrap><code>RC-20</code></td><td><a href="#rc-20">jetcd, 2021 to 2025</a></td><td>A library that sent transactions twice and reported the second answer</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">NFS Soft Mounts</a></td><td>A file system that must call silence an error, or wait for ever</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">Four Worlds & a Number</a></td><td>From one silent call to a client that survives everything</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It</a></td><td>A number that's new for each try</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>From a sum to the comparison on Sunday</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A chimney sweep, an envelope and a boy who doesn't come back. No computer needed.

<a id="id-01"></a>
## `ID-01` Leif Isn't Back
<!-- The Idea | A scene | Four things that may have happened, and one empty hallway -->
Marit has had two chimneys swept, and she owes the sweep, Mrs. Quist, 100 for them. Mrs. Quist lives at the other end of town and has no telephone. So at six in the evening Marit puts the money into an envelope and gives it to Leif, the boy next door. He's to hand it over, get a receipt, and be back by seven.

![Ten chimney sweeps in dark work clothes on a metal roof, around a brick chimney. A round brush hangs from a rope on the chimney. Behind them the roofs of a town](./figures/sweeps.jpg)
*Figure 1: If the sweep is up here, nobody opens the door below. Sweeps on a roof in Stockholm, between 1905 and 1920. Photo: Axel Swinhufvud, Stockholms stadsmuseum, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Sotare_p%C3%A5_ett_tak_i_Stockholm.jpg). Scaled down.*

It's seven, and there's no Leif. What happened? Four stories fit:

- **A. He never got there.** He took the wrong bus and stands at the lake, with the envelope in his pocket.
- **B. He got there, and nothing was done.** Mrs. Quist was up on a roof, nobody opened, and he went off to play.
- **C. It was done, and only the news is missing.** Mrs. Quist has the 100. Leif met his friends on the way back, and the receipt is in his pocket.
- **D. It's just taking longer.** Mrs. Quist is still at supper, and Leif waits at her gate. She takes the envelope at 7:08, and at 7:18 he's at Marit's door.

![Four pictures of Leif at 7:00. A: on the wrong bus, at the lake. B: nobody opens, Mrs. Quist is on a roof. C: she has the 100, and he plays. D: he waits at her gate. In all four Marit's hallway is empty](./figures/worlds.svg)
*Figure 2: Four evenings that have little in common, except for the last line. From the hallway they look the same.*

Marit can think as hard as she likes. An empty hallway is all she has, and it fits all four. **No receipt doesn't mean "not paid". It means "I don't know".**

<a id="id-02"></a>
## `ID-02` The Second Envelope
<!-- The Idea |  | Why both obvious answers are wrong in two of the four stories -->
Marit has two obvious ideas, and both go wrong.

**"No Leif, no money. I'll send another envelope."** At seven sharp Leif's sister Runa sets out, with another 100. In stories A and B that's right. In C and D Mrs. Quist now has 200 for work that cost 100.

![Marit sends Runa with a second envelope. In A and B Mrs. Quist has 100 afterwards. In C and D she has 200](./figures/double.svg)
*Figure 3: The same second envelope repairs two of the evenings and spoils the other two. Marit can't see which one she's in.*

**"Leif is a good boy, it'll be fine."** In C and D that's right. In A and B Mrs. Quist waits for her money, and nobody knows it.

Waiting a little longer helps in D only. At 7:18 the door opens. In the other three it doesn't open at 7:30 either, and Marit knows as much as before. Of course Leif comes home some day and can be asked. A computer's lost message never does.

<a id="id-03"></a>
## `ID-03` Number 17
<!-- The Idea |  | A number, two books and a careful question -->
What helps isn't a faster boy. It's a way of sending that's right in all four stories.

**A number and two books.** Before Leif goes, Marit writes into her household book "17: 100 to Mrs. Quist, sent". Then she writes 17 on the envelope. Mrs. Quist has a book too: she notes each number that she takes money for. Now Marit may send a second envelope whenever she's in doubt, as long as it also says 17. If 17 is already in Mrs. Quist's book, she sends it back, with another receipt.

![Marit notes: 17, 100, sent. Mrs. Quist takes envelope 17 and writes 17 into her book. When Runa brings another 17, she sends it back with a receipt. Her tin holds 100](./figures/number.svg)
*Figure 4: The second envelope can't do harm any more. Marit still doesn't know what happened to the first one, and she doesn't need to.*

Why does the note come first? If Marit falls asleep over the waiting, she looks into her book in the morning, sees "17, sent", without a tick, and goes on from there. Without the note she'd only have a vague feeling that something was still open.

**A question.** Marit could also send Runa without money: "Do you have 17?" A "yes" settles it. A "no" is trickier than it looks. Take story A, and Leif has found the right bus at last. At 7:20 Mrs. Quist tells Runa "no 17 here", and that's true. So Marit sends a new envelope, number 18. At 8:00 Leif is at the gate with 17, a number that isn't in the book. Mrs. Quist takes it: 200.

![At 7:20 Mrs. Quist says no 17. Marit sends 18, and at 8:00 Leif brings 17 after all: 200. Done better, Mrs. Quist writes that 17 isn't taken any more before she says no. At 8:00 she refuses it: 100](./figures/question.svg)
*Figure 5: "No" tells how things are now. "No, and never" is a promise, and only a promise lets Marit send an 18.*

So Mrs. Quist first writes into her book "17: not taken any more", and says "no" after that. When Leif turns up with it, she sends him home.

**Sunday.** Once a week the two women lay their books side by side. Whatever slipped through, a number that's in only one book or an amount that differs, comes to light there.

<a id="id-04"></a>
## `ID-04` From Hallway to Computers
<!-- The Idea |  | Why a power cut in your own kitchen is the easy case -->
When the power fails in Marit's kitchen, the light, the oven and the radio stop together, and she knows it at once. That's a total failure, and it's the easy kind. A single computer mostly fails like that: a power cut stops the whole machine, with everything that ran on it.

Now you pay in a web shop. The shop's computer sends your payment to the bank's computer. They stand in different buildings, with cables and other machines in between, and any one of them can stop while the others go on. That's a **partial failure**: one part is gone, and the rest has to decide what to do without being told what happened.

![Above, Marit's kitchen: light, oven and radio are all off. Below, two computers: the shop has asked the bank to pay 100, the bank is silent, and the shop doesn't know whether it's paid](./figures/kinds.svg)
*Figure 6: Above, everything is off, and one look tells it. Below, the shop's computer stands where Marit stands: awake, with a question that nobody answers.*

| Word | In the scene | In plain words |
|---|---|---|
| **Client** | Marit | the program that asks for something |
| **Server** | Mrs. Quist | the program that does it and answers |
| **Request** | Leif's way there | the message that asks |
| **Reply** | the receipt | the message that says how it went |
| **Time limit** | back by seven | how long the client is willing to wait |
| **Unknown** | the empty hallway | the third result, next to "done" and "refused" |
| **Request number** | 17 | the same for every try of the same thing, never used for another one |
| **Partial failure** | Leif is missing, the town goes on | one part stops, the others don't, and nobody announces it |

**Where the picture stops being true.** Marit's envelope holds real money. A computer's message holds only the order to move money, so if it's lost on the way, nothing is lost with it. And a boy needs a good part of the hour for his walk, while the computer on this page waits about eighty times as long as an answer usually takes. So silence is a much stronger sign of trouble there. It's still no proof of anything.

**Where you've met it.** "Please don't press the button twice", next to the pay button, is written by somebody whose program can't tell a second try from a second purchase. A chat message that still shows a little clock is Marit's hallway: your phone has heard nothing back yet, and can't say whether it got through.

**In one breath**: when an answer doesn't come, the work may be undone, done, or still on its way, and from outside these look the same. So a good program doesn't guess: it numbers each request, writes the number down first, and repeats with the same number, while the other side notes every number and does each one only once. Then a repeat does no harm.

How does a program say "I don't know", and what does it do next?

# Level 2: How it works
The hallway is a program now. Marit pays Mrs. Quist with the app of her bank, and the bank's computers carry out a million such transfers a day. Hers is number 17. Its first step takes 100.00 from her account, number 7.

These words come up from here on:

- A **service** is a program that runs all the time on one or more servers and does one job. Here the **transfer service** plays Marit's part: it sends, waits and wonders. The **bank service**, which keeps the accounts, plays the part of Mrs. Quist at her door.
- A **call** is one request and its reply. **ms** is a thousandth of a second.
- To **debit** an account is to take money out of it. The **ledger** is the bank's list of accounts and of everything that moved.
- A **timeout** is what the client gets when its time limit is over. It comes from the client's own clock. Nobody sent it.
- A **crash** is a program that stops in the middle, for whatever reason.
- A **database** is a program that keeps records safely on disk and finds them again. A **transaction** is a group of changes in one database that happen together or not at all.
- The **operating system** (Windows, macOS, Linux) runs the programs of a computer and looks after its network connections. A **library** is code that others wrote and that your program uses.
- An operation is **idempotent** if doing it twice leaves the same as doing it once. "Set the light to on" is. "Press the switch" isn't.

![The transfer service, which is the client, first writes 17 open into its own book. Then it sends debit 17 to the bank service. The bank service writes balance and number into its ledger and answers. At the end the transfer service closes the line in its book](./figures/parts.svg)
*Figure 7: Two programs and two books. The numbers are the steps below. Between the two sides there's only the message, and either side can stop at any point.*

This is the way of transfer 17 when all is well:

1. The transfer service writes into its own book: 17, account 7, 100.00, open.
2. It sends `debit 17` and starts its clock: 1,000 ms.
3. The bank service checks whether it knows 17. It doesn't, so it takes 100.00 from the balance and notes 17, both in one transaction, and answers "receipt". That takes 12 ms, there and back.
4. The transfer service turns "open" into "receipt" in its book.

## Reference call
| Parameter | Value | Origin |
|---|---|---|
| Request | debit 17: account 7, 100.00 | set |
| Balance before, after, and after a second debit | 500.00, 400.00, 300.00 | set |
| Usual answer | 12 ms: 1 there, 10 of work, 1 back | set |
| Time limit of the client | 1,000 ms, the "back by seven" | set |
| Calls without an answer | 1 in 10,000 | set |
| Of these, the work was done | half | set |
| Transfers | 1,000,000 a day | set |
| So without an answer | 1,000,000 / 10,000 = 100 a day, 50 of them done | calc |
| How long the bank keeps a number | 7 days, 100 bytes each | set |
| So its book of numbers | 1,000,000 x 7 x 100 bytes = 700 MB | calc |
| Calls behind one page of the app | 100 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

A hundred times a day is the reason why this can't be left to chance. If the client sent each of these again without a number, about 50 customers a day would pay twice, 5,000.00 in all. If it never sent again, about 50 transfers a day would silently be missing.

<a id="ao-05"></a>
## `AO-05` Three Outcomes
<!-- Ambiguous Outcomes | What silence means | Which errors are a clear no, and which only sound like one -->
Marit's hallway has three states: a receipt, Mrs. Quist's "no, thank you", or nothing. Most functions know only two, a result or an error, and that's where the trouble starts: "refused" and "I don't know" both arrive as an error.

The question that separates them is: **can the server have started the work?** If the server says itself that it didn't do it, that's a clear no. If the request never left, nothing was done in this try. In every other case it's unknown.

This program tries five banks and sorts what it sees. The function `debit` is the part to copy. If the network commands in it are new to you, read only the comments and the words after `return`. (A **socket** is one end of a connection, here called `road`. A **port** is the number of a door on a computer, so that several programs can listen on one machine.)

```python
import socket
import threading

LIMIT = 1.0

def debit(port, line):
    try:
        road = socket.create_connection(("127.0.0.1", port), timeout=LIMIT)
    except OSError:                          # nobody opened. Says nothing about earlier tries
        return "not sent", "no connection"
    with road:
        try:
            road.sendall(line)
            answer = road.recv(100).decode(errors="replace").strip()
        except OSError as error:             # it was sent. Whether it was done, nobody says
            return "unknown", "silence" if isinstance(error, socket.timeout) else "connection reset"
    if answer.startswith("done"):
        return "done", answer
    if answer.startswith("refused"):
        return "refused", answer
    return "unknown", answer or "closed without an answer"
```

```text
$ python3 outcome.py
the bank                    the client sees               outcome
does it                     done 17                       done
says no                     refused: balance too low      refused
has its door shut           no connection                 not sent
hangs up after the request  closed without an answer      unknown
says nothing                silence                       unknown
```

The whole program is [`outcome.py`](outcome.py). A closed door has a word of its own, "not sent". On the first try it means that nothing has happened. On the second it says nothing about the first, so 17 stays open. Only the bank's own no may end it. A bank that hangs up after the request leaves you with "unknown". It may have crashed, and whether before or after the work, that isn't said.

Programs that talk over the web (HTTP) get a three-digit number with each answer, the **status code**. The same question sorts them:

| What comes back | Outcome | Why |
|---|---|---|
| 200, 201 | done | the server says so |
| 400, 401, 403, 422, 429, or a "no" of the bank such as "balance too low" | refused | the server has looked at the request and turned it down |
| no connection: the name isn't found (DNS), "connection refused", or the time ran out while connecting | not sent | in this try. An earlier one may have worked |
| 409, "this number is still being processed" | unknown | the first try is running right now. Wait, and ask again with the same number. A new one can pay twice [[15]](#r15) |
| 500 | unknown | something broke on the way, perhaps after the work. Stripe, a payment company, tells its customers to treat a 500 as "indeterminate" [[15]](#r15) |
| 502, 504 | unknown | a server in between got a broken answer from the one behind it, or none in time [[18]](#r18). 504 is the timeout of somebody else |
| 503, "not available" | unknown | the standard promises only that it's overloaded or being serviced [[18]](#r18), and a server in between may have written it after the work ([5xx Server Errors](../../../apis-backend/http-status-codes/5xx-server-errors/README.md)). It's a no only if the bank wrote it itself, before the work |
| connection closed or reset after sending, or silence | unknown | nobody said what became of the work |

- **"In this try" matters.** Your own second try is one case. The library is another: if the one you use tries again by itself, the last error may be a clear no, and the first try may have worked. [jetcd, 2021 to 2025](#rc-20) is about exactly that.
- **"Timeout" is two different things.** While connecting, nothing was sent. After sending, it's unknown. If your library only says "timeout" and not which, take it for unknown.
- **Give the third outcome a name of its own** in your code, `unknown` next to `done` and `refused`. Then whoever calls your function has to think about it. If it's folded into "error", the next person writes "payment failed" on the screen.

<a id="ao-06"></a>
## `AO-06` Total vs Partial Failure
<!-- Ambiguous Outcomes |  | What a single computer gives you for free, and a second one takes away -->
The power cut in Marit's kitchen was easy, because everything stopped together. Inside one computer a function that you call can't get lost on the way. If the computer dies, the caller dies too, and nobody is left to wonder.

| | One computer | Two computers |
|---|---|---|
| The called part dies | mostly the caller dies with it, or the operating system tells it | the caller lives on and hears nothing |
| Who knows what happened | the operating system sees both | nobody sees both |
| Typical reaction | start again from the file or database | decide with an open question |

In 1994 four engineers at Sun wrote this down in a paper that's still worth reading. In a distributed system, they say, there's "no common agent that is able to determine what component has failed", and a broken network link can't be told apart from a broken computer behind it. [[8]](#r8) Their conclusion: a call to another machine must not look like a call to a function next door, because the caller has to do something else when it fails.

It isn't quite black and white. A program can also ask another program on the same machine, and that one can crash alone. But there the operating system still sees both and reports the end within milliseconds. [Killed, Frozen & Cut Off](#sm-12) measures that.

<a id="ch-07"></a>
## `CH-07` Retries With a Number
<!-- Client Handling | After the silence | Which operations may simply be repeated, and what makes the others so -->
Runa's second envelope was harmless because it carried the same 17. That's the most useful cure, because it needs no answer to the question what happened.

| Operation | Twice is like once? | What makes it safe |
|---|---|---|
| read the balance | yes | nothing needed |
| "set the address to Main Street 5" | only if nobody changes it in between: a late second copy would bring back the old address | a counter that goes up with each change, the version: "only if it's still version 3" |
| "take 100.00 from account 7" | no, it takes 100.00 each time | the number: "17: take 100.00 from account 7" |

The version has a trap. If the first try worked, it raised the version itself, and the repeat hears "the version has changed". That's not a no. Read the address again: perhaps it's yours already.

The number has three rules, and each protects against something that happens:

1. **The client makes it, before the first try**, and every try uses the same one. A new number per try is the same as no number. You'll see it fail in [Break It](#by-23).
2. **The bank notes number and debit in one transaction.** If it wrote one after the other and crashed in between, either the debit or the number would be missing.
3. **The bank answers a known number with the old answer**, and refuses a known number with a different amount. If the first try is still running, it says "still working", and the client waits and repeats.

How long the bank keeps its numbers, what happens when two tries arrive at the same moment, and how the key travels on the web, all that is in [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md). How long to wait between tries, and how often, is in [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

**Where it loses.** The other side has to play along. An e-mail, a call to a door opener or an old bank interface knows no number. And the number helps only as long as the bank remembers it, here for 7 days.

<a id="ch-08"></a>
## `CH-08` Status Queries & Cancels
<!-- Client Handling |  | Asking what became of 17, and making a no stay a no -->
Sometimes you don't want to send again. The customer has paid in another way, or you have to tell them something now. Then the client asks for number 17, and there are two ways to ask.

| | `ask(17)` | `cancel(17)` |
|---|---|---|
| 17 was done | "receipt" | "receipt" |
| 17 isn't known | "never seen" | "refused from now on", and the bank notes that first |
| May I send an 18 now? | no: 17 may still be on its way | only after "refused" |
| 17 is older than the bank's memory | "unknown: too old" | "unknown: too old", and no 18. Look into the ledger, which keeps its entries for years |
| If the question itself gets no answer | ask again | cancel again, with the same number |

"Never seen" describes a moment, and Leif was still on the bus. The cancel takes its place in the bank's book *before* the answer goes out, so a late 17 finds it. [Status Query Race](#ra-15) shows it in ms. [Design a Payment System](../../../system-design/hard-system-problems/design-a-payment-system/README.md) has the whole order of steps for card payments, where a bank may know neither.

**Where it loses.** If you still want the same transfer, all this is a detour. Sending 17 again is one call instead of two, and just as safe.

<a id="ch-09"></a>
## `CH-09` Intent Log
<!-- Client Handling |  | Why the note comes before the call, and what finds the rest at night -->
The client can crash as well. If number 17 was only in its memory, it's gone, and with it the chance to ask or to repeat. So the first step is Marit's note: **write what you're about to do, then do it, then tick it off.** Such a note is called an intent, and the list an intent log.

```mermaid
stateDiagram-v2
    [*] --> open: note 17, then send
    open --> silence: no answer in time
    silence --> open: send 17 again
    open --> receipt: the bank says done
    open --> refused: the bank says no
    receipt --> [*]
    refused --> [*]
```
*Figure 8: Silence leads back to "open" and never to an end. Only an answer from the bank ends a transfer.*

- **After a restart** the client reads its list and sends every open line again, under its old number. It doesn't matter whether the first try got through, as long as the line is younger than the bank's memory, here 7 days. An older one isn't sent any more. It goes to the comparison of the books.
- **The note and your own data belong in one transaction.** If "Marit's invoice is being paid" and "17 is open" are written separately, a crash in between leaves an invoice without a payment, or the other way round.
- **Watch the age of the oldest open line**, not only the number of errors. A line that's been open for an hour is a question that nobody is asking any more.

**And on Sunday, both books.** A comparison of the client's list with the bank's finds what all of this missed: a bug, a lost file, a number that was typed in by hand. In the world of payments it runs every night. [Reconciliation](../../../apis-backend/correctness-patterns/reconciliation/README.md) is the page about it. It repairs late, so it's the net under the others and doesn't replace them.

If one job has several steps at several services, each step has its four stories. How to undo the first two when the third refuses is the subject of [Sagas](../../transaction-protocols/sagas/README.md).

<a id="ch-10"></a>
## `CH-10` Decision Table
<!-- Client Handling |  | What to do after a timeout, by kind of operation -->
Marit's choice depends on what was in the envelope, and on what Mrs. Quist can do with a number.

| After silence, if the operation ... | do this | It goes wrong if |
|---|---|---|
| only reads | send it again | you repeat so often that you finish off a slow server |
| sets a fixed value | send it again, with the version you saw. If the version has changed, read the value | there's no version, and somebody changed it meanwhile. Or you take "version changed" for a no, and it was your own first try |
| carries a number that the server knows | send it again, same number | the server has forgotten the number, or you make a new one for each try |
| carries a number, and you don't want it any more | cancel the number, then go another way | you ask instead of canceling |
| knows no number, but the server can be asked | wait, ask, and leave the "never seen" to a person or the nightly comparison | you take "never seen" for a no |
| knows neither | choose the smaller harm: twice, or perhaps never | nobody has chosen, and the library does it for you |

For the last row, think in examples. A reminder by mail may come twice. A "launch the fireworks" may not. In both cases somebody has decided, and has written it down.

And what does the customer see meanwhile? "We're confirming your payment", because that's true. "Payment failed" is a guess, and it invites them to pay again.

All of this treats the four stories as equal. How does it look inside, in milliseconds and bytes, when a real server dies at the wrong moment, and does a real database know what it did?

# Level 3: Under the hood
From here on it's about real processes, real bytes and other people's bad days. New words:

- A **process** is a running program. The **kernel** is the innermost part of the operating system. It starts and ends processes and owns their network connections.
- **SIGKILL** and **SIGSTOP** are orders to the kernel: end this process at once, or freeze it. **SIGCONT** lets a frozen one go on.
- **TCP** is the protocol that carries most connections. It numbers bytes, and the sender's kernel repeats lost ones until they're confirmed or it gives up.
- To **commit** is to make a transaction final.

<a id="sm-11"></a>
## `SM-11` Four Worlds in Slow Motion
<!-- Slow Motion | One debit, four times | What each side knows at each moment, in ms -->
The four stories of the evening once more, with the values of the reference call. An hour of Marit's is a second here, so 7:00 is 1,000 ms and 7:18 is 1,300 ms. Only the walk isn't to scale: Leif needs minutes of his hour, and a message needs one ms. That's why 7:08 and 7:18 nearly fall together here, at 1,299 and 1,300 ms.

![Four rows, one per world, each with the client, the server and the balance. The request leaves in all four. In A it's lost. In B the machine loses power before the work. In C it books the debit and then loses power. In D the request waits and is booked at 1,299 ms. At 1,000 ms all four clients have seen nothing](./figures/fourworlds.svg)
*Figure 9: Watch the left column. At 1,000 ms it reads the same four times, while the balances on the right differ.*

```text
$ python3 timeline.py
    ms  what happens                                request lost    off before     off after   answer late
     0  four times the same request leaves                   500           500           500           500
     1  one is lost on the way, three arrive                 500           500           500           500
     2  the second machine loses power, work undone           500           500           500           500
    11  the third server books the debit                     500           500           400           500
    12  it has lost power, no answer ever left               500           500           400           500
 1,000  the client's limit is over                           500           500           400           500
 1,299  the fourth server books the debit                    500           500           400           400
 1,300  its answer finds nobody                              500           500           400           400
```

Read the line at 1,000 ms. Three balances say 500, and they don't mean the same. In A and B it stays 500. In D it's 500 *now*, and 400 a third of a second later. So not even a look into the bank's ledger tells the client that nothing will happen. It only tells what has happened so far.

- **The time limit is the client's.** The server in D doesn't notice that it's over. Nobody told it, so it books the debit at 1,299 ms.
- **In B and C the whole machine goes dark.** If only the program on it dies, the client hears of it within milliseconds. It still doesn't hear whether the work was done. The next topic measures that.
- **C has a second way in.** The server can also live on, and only its answer gets lost. Client and balance look the same, and [COMMIT Without an Answer](#ue-14) plays it with a real database. If it's a "no" that gets lost, nothing was done, so that evening ends like B.
- **"Lost" is only known afterward.** TCP repeats what gets lost, also after your program has given up and closed the connection. If the way is repaired soon enough, A turns into D: the debit arrives late. So a client never knows that it's in A.
- **A longer limit moves cases out of D**, and a short interruption may be over before it ends. It does nothing for B and C. How to choose it is in [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).
- **The late answer has to go nowhere.** If the client reuses the connection, the next question may get the answer to the last one. In March 2023 this showed some users of ChatGPT other people's data: [ChatGPT Data Leak, 2023](../../../system-design/cache-operations/distributed-caches/README.md#rc-31). After a timeout, close the connection.

<a id="sm-12"></a>
## `SM-12` Killed, Frozen & Cut Off
<!-- Slow Motion |  | What a client sees when a real server dies, freezes or never hears it -->
The slow motion was a drawing with set values. This program does it with two real processes: a client, and a server that keeps account 7 in a SQLite file. The server kills or freezes itself at the chosen point. The expected result: a dead process should be noticed within milliseconds, because the kernel lives on and closes its connections. A frozen one should look like a lost request.

```text
$ python3 worlds.py
world                    the client sees         after   ledger then   later
all is well              done 17                  4 ms        400.00  400.00
request lost             nothing              1,001 ms        500.00  500.00
killed before the work   connection closed        1 ms        500.00  500.00
killed after the work    connection closed        2 ms        400.00  400.00
frozen before the work   nothing              1,001 ms        500.00  400.00
frozen after the work    nothing              1,001 ms        400.00  400.00
```

The program is [`worlds.py`](worlds.py). Measured on an Apple M1 Max with macOS, client and server on the same machine. The column "ledger then" is a look into the file at the moment when the client gives up, "later" is after the server has ended.

- **The two killed servers send the same news**, "connection closed", and one has done the work and the other hasn't. A quick error says that somebody died, not when.
- **The frozen ones and the lost request are silent.** Nothing distinguishes them before the limit. ("Request lost" is played here: the server reads the request and ignores it.)
- **"Frozen before the work" is Leif at the gate**: 500.00 then, 400.00 later, with a client that has long gone.

**What this run hides**: the server's kernel survived. If the whole machine loses power or a cable is cut, nobody is left to close anything. Then "killed" turns into silence too, and the first message that tells of it comes from your own time limit. A connection that only waits and has no limit can wait very long: on Linux, TCP's own check for a dead partner (keep-alive) is off unless the program turns it on, and then starts after 7,200 s and gives up after 9 tries, 75 s apart. [[17]](#r17) That's 7,200 + 9 x 75 = 7,875 s, or 2 h 11 min (**calc**).

<a id="ue-13"></a>
## `UE-13` Error Codes for "Unknown"
<!-- Unknown on the Wire | How systems say it | The names that real interfaces give to the empty hallway -->
The people who build databases and call libraries know the empty hallway well, and some gave it a code of its own. These are the lines to look for in your logs:

| System | Code | What its text says |
|---|---|---|
| gRPC, a widely used library for calls between services | 4 `DEADLINE_EXCEEDED` | may come "even if the operation has completed successfully" [[10]](#r10) |
| gRPC | 14 `UNAVAILABLE` | try again later, but it's "not always safe to retry non-idempotent operations" [[10]](#r10) |
| PostgreSQL's list of codes | 08007 `transaction_resolution_unknown`, 40003 `statement_completion_unknown` | the names say it [[11]](#r11). Don't wait for them: in the run of the next topic a lost `COMMIT` shows up as a broken connection, without any code |
| CockroachDB | 40003, "result is ambiguous" | after a connection error during `COMMIT` you can't tell whether it was committed [[14]](#r14) |
| FoundationDB | 1021 `commit_unknown_result` | "Transaction may or may not have committed" [[12]](#r12) |

- **A code for "unknown" is worth little if the library swallows it.** FoundationDB's manual warns that its ready-made retry loops treat 1021 as "try again", so a transaction can be executed twice. Its advice is Marit's: make the ID outside the loop, and look for it before you do the work again. [[13]](#r13)
- **40001 isn't 40003.** 40001 is `serialization_failure`: the database has refused the transaction and says so. That's a clear no, and running it again is right. The two stand a few lines apart in the same list. [[11]](#r11)
- **Search your own code for the place where these are caught.** If one `except` treats 40001 and 40003 alike, you've found a second envelope.

<a id="ue-14"></a>
## `UE-14` COMMIT Without an Answer
<!-- Unknown on the Wire |  | Thirteen bytes, a lost yes, and a database that can be asked -->
What does the lost receipt look like in a real database? Here PostgreSQL 17 is the bank, and its own command-line client `psql` plays the transfer service. Between them sits a small relay, which can lose a message in either direction. First the good case. When Marit's transaction ends, 13 bytes go to the server and 18 come back:

![Two rows of bytes. The request: Q, length 12, the text COMMIT and a semicolon. The answer: C, length 11, the text COMMIT, then Z, length 5, I](./figures/commit.svg)
*Figure 10: The question and the "yes" carry the same word. Q, hex 51, means query. C, hex 43, means that the command is complete. Then Z says that the server is ready for the next one, and I that no transaction is open. Captured by commit.py.*

Everything hangs on the second row. If those 18 bytes don't arrive, the money has moved and nobody has said so. The relay now loses the request, then the answer, and then it holds the request back until somebody has asked:

```text
$ python3 commit.py
--- none
the request: 51 00 00 00 0c 43 4f 4d 4d 49 54 3b 00
the answer:  43 00 00 00 0b 43 4f 4d 4d 49 54 00 5a 00 00 00 05 49
psql says: (no error)
status of 741: committed | balance 400
--- request lost
psql says: server closed the connection unexpectedly
	This probably means the server terminated abnormally
	before or while processing the request.
connection to server was lost
status of 743: aborted | balance 500
--- answer lost
psql says: server closed the connection unexpectedly
	This probably means the server terminated abnormally
	before or while processing the request.
connection to server was lost
status of 745: committed | balance 400
--- request late
psql says: server closed the connection unexpectedly
	This probably means the server terminated abnormally
	before or while processing the request.
connection to server was lost
status of 747: in progress (asked at once)
status of 747: committed | balance 400
```

The program is [`commit.py`](commit.py), and it needs an installed PostgreSQL. It makes a throwaway database and removes it at the end.

- **`psql` says the same three times.** It guesses that the server "terminated abnormally before or while processing the request". The server was fine all along. When the answer was lost it had finished the work. The third possibility, "after", isn't in the sentence.
- **PostgreSQL can be asked.** Each writing transaction has a number, and the client can read it before it commits: `pg_current_xact_id()`. Later, on a new connection, `pg_xact_status` says what became of it. The manual names exactly this use. [[16]](#r16)
- **`in progress` is the honest answer to a late request.** It isn't a no. The last block shows why: asked at once it's `in progress`, and a moment later it's `committed`.
- **`aborted` is a no that stays.** The session that held the transaction is gone, so a late `COMMIT` has nothing left to commit. That's the difference to "never seen". (It came so fast because the relay also hung up on the server. If the network just goes dead, the server waits, and the status stays `in progress`.)

Three limits. The number has to be kept outside of the connection, in Marit's book. It's good only as long as the same server answers: [Status Query Race](#ra-15) shows what a copy says. And after some time the status is thrown away, then the answer is `NULL` [[16]](#r16). [Atomicity](../../../data-storage/acid/atomicity/README.md#li-11) has the steps.

**What an operator meets.** If the client's machine vanishes without closing its connection, the server knows nothing about it. The transaction stays `in progress`, and it still holds its lock on account 7: the next debit of hers waits behind a ghost. With the TCP values above that can be hours. The setting `idle_in_transaction_session_timeout` ends such sessions, and by default it's 0, which means never [[20]](#r20).

<a id="ra-15"></a>
## `RA-15` Status Query Race
<!-- Races & Crashes | When messages overtake each other | Why "never seen" and an 18 make two debits -->
Leif is on the bus with 17, and Runa asks faster than he travels. In a network that's nothing special. The request sits in a queue, a waiting line in front of a busy server, or in the memory of a machine that's frozen for a second. The question takes another connection and arrives first.

![Three lines: client, queue, bank. Debit 17 leaves at 0 ms and waits in the queue. At 1,000 ms the client sends cancel 17, and at 1,002 ms it has the answer: refused from now on. Debit 18 is done. At 2,000 ms debit 17 reaches the bank and is refused](./figures/race.svg)
*Figure 11: The good way. The cancel reaches the bank a second before the request that it cancels. The distances aren't to scale.*

[`step5.py`](build/step5.py) from Build your own plays both ways. The client that trusts "never seen":

```text
$ python3 step5.py trusting
     0 ms  17 leaves the client and gets stuck in a queue  balance 500
 1,000 ms  the limit is over: silence                      balance 500
 1,002 ms  ask(17): never seen                             balance 500
 1,014 ms  sent anew as 18: receipt                        balance 400
 2,000 ms  17 leaves the queue: receipt                    balance 300
```

And the one that cancels:

```text
$ python3 step5.py careful
     0 ms  17 leaves the client and gets stuck in a queue  balance 500
 1,000 ms  the limit is over: silence                      balance 500
 1,002 ms  cancel(17): refused from now on                 balance 500
 1,014 ms  sent anew as 18: receipt                        balance 400
 2,000 ms  17 leaves the queue: refused                    balance 400
```

Both got a true answer. The second one also got a promise. The note "refused from now on" for something that the bank has never seen is called a **tombstone**, and it has its own rules:

- **The tombstone stands in the same book as the debits**, one line per number. Whoever writes that line first wins, the debit or the cancel. If they were kept in two tables, a debit and a cancel at the same moment could both succeed.
- **It has to live as long as a request can be late.** That's the longest time that a queue, a retry or a frozen machine can hold one, and nobody can promise a maximum. So the bank also stops carrying out requests that are older than its memory. It says "unknown" to them and not "refused", because the number may have been done and forgotten. [Exercise 3](#by-24) does that.
- **A cancel for a number older than the bank's memory** must not write a tombstone. The number may have been done and forgotten, so the answer is "unknown: too old". (The toy keeps its book for ever and has no such case.)
- **The book has to survive the bank's server.** If a copy of the database takes over ([Failover & Promotion](../../replication-mechanics/failover-promotion/README.md)) and was a moment behind, the last lines are missing. PostgreSQL's copies are a moment behind unless you set them otherwise [[23]](#r23). A lost debit takes its number with it, so sending 17 again is still right. Two things go wrong. Whoever already has the receipt never sends again, and that debit is gone. And a lost tombstone lets the late 17 in, next to the 18. So either the copy confirms each commit before the client hears of it, or the last moments before the switch go to the comparison of the books.
- **A cancel that comes after the debit** gets "receipt". Then the money has moved, and taking it back is a new transfer with a number of its own.

**After such a switch even "committed" can be wrong.** [`failover.py`](failover.py) cuts a copy of PostgreSQL off, commits a debit, ends the server and lets the copy take over. Then it asks the copy with `pg_xact_status`:

```text
$ python3 failover.py
old server:  740 is committed, balance of account 7: 400
the copy:    ERROR:  transaction ID 740 is in the future, balance 500
then somebody debits account 8, and that transaction gets the number 740
the copy:    740 is committed, balance of account 7: 500
```

At first the copy has never heard of the number and says so. Then it goes on counting where its own knowledge ended, and gives the same number to somebody else's debit. From then on it answers "committed", and means that one. Marit's debit is gone, and her client closes the line. So a transaction number is worth something only on the server that gave it out. The 17 in a table of your own can't be confused like that: its line is simply missing.

<a id="ra-16"></a>
## `RA-16` Client Crash Points
<!-- Races & Crashes |  | A client that dies before the note, after it, and after sending -->
Now Marit falls asleep instead of Leif coming late. The client dies at one of three points, or not at all. After its restart it reads its book and repeats what's open. If it dies before the note, there's never a call. In the other three cases the first call goes one of five ways: well, or as in A to D. [`step4.py`](build/step4.py) runs all 1 + 3 x 5 = 16 combinations and prints the first one and the 6 with a server that dies:

```text
$ python3 step4.py
the client dies   the call              its book  balance
before the note   none                  no line   500
after the note    died before the work  receipt   400
after the note    died after the work   receipt   400
after sending     died before the work  receipt   400
after sending     died after the work   receipt   400
never             died before the work  receipt   400
never             died after the work   receipt   400
```

| It dies | What's in the book | What happens after the restart |
|---|---|---|
| before the note | nothing | no money has moved, because the call comes after the note. Whoever asked for the transfer has no "accepted" yet, and asks again |
| after the note, before the call | 17 open | 17 is sent for the first time |
| after the call, before the tick | 17 open, whatever the bank did | 17 is sent again. The bank does it or finds it in its book |

There's no row in which the client has to know what happened. That's the test for a design like this: **the restart does the same in every case.** As soon as it needs a special case for "it probably went through", the four stories are back.

Three things that the toy leaves out:

- **The one who asks needs a number too.** If Marit presses "send" again after the crash, the transfer service must see that it's the same transfer. So the app makes the number, and the first service looks it up before it makes a note. Every hop has the same problem, and the same cure.
- **The restart must not run beside the original.** If two copies read "17 open", both send 17. That does no harm, thanks to the bank's book. It would with a server that knows no numbers.
- **After a restart, all open lines go out at once.** After an outage of an hour that can be thousands. Send them slowly, or the bank that has just come back goes down again.

<a id="fs-17"></a>
## `FS-17` Fan-Out
<!-- Failures at Scale | From one call to many | How 1 in 10,000 becomes 1 in 100 -->
One silent evening in 10,000 sounds like nothing. Marit would have to live for 27 years to see one. But a page of the app asks many services: balance, last transfers, exchange rates, pictures. If it needs 100 answers, and each stays out once in 10,000 times, independently of the others:

chance that all 100 come = 0.9999^100 = 0.99005, so at least one is missing in **0.995 %**, about one page in 100 (**calc**).

![A line that rises evenly on two log scales. 10 calls: 0.1 %. 100 calls: 1 %. 1,000 calls: 9.5 %. At 6,931 calls every second page has a hole. Near 100 % it bends](./figures/fanout.svg)
*Figure 12: As long as the numbers are small, ten times the calls mean ten times the pages with a hole. Computed by fleet.py.*

- **Repeating reads helps a lot, if the failures are independent.** Both tries are silent once in 10,000 x 10,000. With 100 calls that's one page in a million. If the server behind them is dead, the second try is as silent as the first, and this sum doesn't hold.
- **Often a page with a hole is better than no page.** If the exchange rates are missing, show the page without them. A search over 16 parts (shards) with one of them dead still sees 15 / 16 = 93.75 % of the documents (**calc**), and may say so.
- **A sum may not have a hole.** A balance that leaves out one shard is wrong, and doesn't look it. There the honest answer is an error. Who decides this, and how, is in [Graceful Degradation](../../../reliability-performance/resilience-patterns/graceful-degradation/README.md).

<a id="fs-18"></a>
## `FS-18` Expected Failures in a Fleet
<!-- Failures at Scale |  | How many of 10,000 servers and their disks break today -->
Marit's evening is an accident. For a company with 10,000 servers it's Tuesday. This is what one of those machines looks like inside:

![An opened server seen from above. On the right two hard disks, in the middle two black covers over processors, above and below them rows for memory modules, on the left small circuit boards and cables](./figures/blade.jpg)
*Figure 13: The two silver boxes on the right are hard disks, with the server's memory above and below. Each part can fail alone and leave the rest running. An HP ProLiant BL685c G7. Photo: Seeweb from Itay, [CC BY-SA 2.0](https://creativecommons.org/licenses/by-sa/2.0), [source](https://commons.wikimedia.org/wiki/File:HP_ProLiant_BL685c_G7_Blade_server.jpg).*

Take 5 % of all servers crashing in a year, the upper end of what Google reports for mature servers ([Warehouse-Scale Computers](../../../cloud/cloud-internals/warehouse-scale-computers/README.md)), and 1.30 % of all [hard disks](../../../hardware-silicon/storage-hardware/hard-disks/README.md) failing, which is what Backblaze counted for its 369,682 disks in the third quarter of 2026, as a yearly rate [[19]](#r19). By hand: 10,000 x 0.05 = 500 servers a year, / 365 = 1.37 a day. 20,000 x 0.013 = 260 disks a year, 0.71 a day.

```text
$ python3 fleet.py
calls  at least one is silent
     1      0.01 %
    10      0.10 %
   100      1.00 %
 1,000      9.52 %
10,000     63.21 %
even odds at 6,931 calls

10,000 servers x 5.00 % = 500 a year = 1.37 a day, a quiet day in 3.9
20,000 disks x 1.30 % = 260 a year = 0.71 a day, a quiet day in 2.0
together 2.08 a day, so 12 % of all days are quiet

servers  days on which something breaks
    100    2.1 %
  1,000   18.8 %
 10,000   87.5 %
```

![A curve over the number of servers on a log scale. 100 servers: 2 % of all days. 1,000: 19 %. 10,000: 88 %](./figures/days.svg)
*Figure 14: With 100 servers a broken part is an event. With 10,000 a day without one is. Computed by fleet.py, for failures that are independent and spread evenly over the year.*

**What this leaves out is worse.** Real failures come in groups. In a talk about Google's early clusters, Jeff Dean listed what the first year of a new one brings: about 1,000 single machines that fail, thousands of disks, and besides them some 20 racks that vanish at once with 40 to 80 machines each, and 5 racks that go "wonky" and lose half of their packets. [[21]](#r21) A rack that loses half of its packets is Leif at his worst: sometimes there, sometimes not. Such half-failures have a page of their own, [Gray Failures](../../../reliability-performance/failure-modes/gray-failures/README.md).

So at this size nobody asks whether a call may stay unanswered. The code after it runs every day, and that's good: code that runs every day gets tested.

<a id="rc-19"></a>
## `RC-19` Facebook's IPO, 2012
<!-- Real Cases | What happened to others | Orders sent again, because the confirmations were missing -->
**What people saw.** On Friday, 18 May 2012, the shares of Facebook were traded for the first time, on the Nasdaq exchange. Brokers had sent their orders before the opening. At 11:30:09 the opening auction was done and trading began. Then nothing came: members whose orders were in the auction got no confirmation, and "did not know what position they held". [[1]](#r1) So they didn't know how many shares they now owned.

| Time | What happened [[1]](#r1) |
|---|---|
| 11:05:10 | Nasdaq tries to run the opening auction. A check fails again and again, because new cancellations keep arriving during each calculation |
| about 11:25 | the decision: switch to a second system, from which this check has been removed |
| 11:30:09 | the auction is done, with the orders as they stood at 11:11. Trading begins |
| seconds later | members phone: no confirmations |
| 11:35 | Nasdaq decides not to halt trading. The people in the call think that it'll be repaired within minutes |
| 1:49:49 p.m. | all confirmations go out. More than 30,000 orders were stuck, neither in the auction nor in the trading after it, and only now does anybody learn it. About 13,000 of them go into trading now, the others are canceled |

**What happened inside.** The program that sends the confirmations compares the auction with its own count first. It had seen all orders up to 11:30:09, the auction only those up to 11:11. The two didn't agree, so it held everything back. The silence lasted 2 h 19 min 40 s (**calc**), and it covered two stories at once: orders that were done, and orders that were stuck.

**What one client did.** The bank UBS traded for many customers that day. It writes that its orders weren't confirmed "for several hours", and that because of the way its systems were designed, "orders were entered multiple times before the necessary confirmations from NASDAQ were received". Nasdaq carried out all of them, it says. UBS sat on far more shares than its customers had ordered, and booked a loss of 349 million Swiss francs. [[2]](#r2) That's its own account, in which it puts the blame on Nasdaq. How many orders were sent how often isn't in the report.

**What was changed.** The SEC, the authority that oversees US exchanges, fined Nasdaq 10 million dollars. Nasdaq undertook to close the entrance for new orders and cancellations once the calculation of an opening auction has begun. [[1]](#r1) What UBS changed in its systems isn't in the two reports.

**In the language of the scene**: Leif was missing for more than two hours, Marit sent envelope after envelope, and Mrs. Quist took each for a new one. Whether the repeated orders carried anything that marked them as repeats isn't in the two reports. **The rule** that prevents this kind of failure is [Retries With a Number](#ch-07). The story of the auction itself belongs to [Design a Stock Exchange](../../../system-design/hard-system-problems/design-a-stock-exchange/README.md).

<a id="rc-20"></a>
## `RC-20` jetcd, 2021 to 2025
<!-- Real Cases |  | A library that sent transactions twice and reported the second answer -->
**What people saw.** etcd is a small, careful database that other systems use to store what must not be wrong. Kyle Kingsbury tests such databases for a living, under the name Jepsen. When he crashed etcd's processes, some transactions seemed to vanish, and others seemed to have failed while their changes were there for all to see. He reported it in 2022. The issue for the library was closed automatically because nobody followed up. Of those for etcd, one was closed as a fault of the library, and another was put down to a mistake in the test. [[3]](#r3)

**What happened inside.** In 2024 he recorded the network traffic. The database was right. The program had called `commit()` once, and two requests left the machine, 29.10 s and 31.94 s into the test, with the same content. The second came from jetcd, the official library for Java. [[3]](#r3)

```mermaid
sequenceDiagram
    autonumber
    participant P as Program
    participant J as jetcd
    participant E as etcd
    P->>J: commit: set 3731 to 11
    J->>E: set 3731 to 11
    Note over E: done, but<br/>no answer arrives
    Note over E: somebody else<br/>reads 11, writes 20
    J->>E: set 3731 to 11, again
    Note over E: done twice.<br/>The 20 is gone
    E-->>J: ok
    J-->>P: ok
```
*Figure 15: Key 3731 from the report. The program asked once and heard "ok" once. The 20 of somebody else was overwritten without a trace.*

**A guard isn't enough.** Careful programs write "only if nobody has changed it since". Then the second copy finds a change, the one that the first copy made, and answers "failed". jetcd handed that on. The program heard a clear no for something that was done. In Jepsen's words, it represented "an indefinite failure as if it were definite". [[3]](#r3)

**The cause** is one line. In version 0.8.2 one rule decided for all operations whether to send again [[4]](#r4):

```java
return Status.UNAVAILABLE.getCode().equals(status.getCode()) || isInvalidTokenError(status)
    || isAuthStoreExpired(status);
```

`UNAVAILABLE` is code 14 from [Error Codes for "Unknown"](#ue-13), the one with the warning. The other two are clear refusals by the server. So one unknown stood in a list with two clear noes.

**What was changed.** The report found the fault in versions 0.6.0 to 0.8.2, the newest one then, and advised switching the retries off with `retryMaxAttempts(0)`. [[3]](#r3) Version 0.8.3 still has the old rule [[22]](#r22). Version 0.8.5 of March 2025 has two rules, `isRetryableForSafeRedoOp` and `isRetryableForNoSafeRedoOp`, and only the first contains `UNAVAILABLE` [[5]](#r5). Its release notes say: "Only retry idempotent operations by default". [[6]](#r6)

**In the language of the scene**: Marit sent Leif once. Leif, without telling her, went a second time, and told her only about his second visit. **The rule**: whoever repeats needs the number, also if it's a library. So ask of each library whether it repeats by itself, and which errors it takes for a no.

<a id="rc-21"></a>
## `RC-21` NFS Soft Mounts
<!-- Real Cases |  | A file system that must call silence an error, or wait for ever -->
**What people saw.** NFS makes the disk of another computer look like a folder of your own. It came from Sun in the 1980s. When its server went silent, users saw one of two things, depending on a word in the settings. With `soft`, programs got errors where a disk never gives any, and files were damaged. With `hard`, programs stood still, and the paper of 1994 describes the result: one server crashes, and many workstations freeze, also some that seem to have nothing to do with it. [[8]](#r8)

**What happened inside.** A program that writes a file knows two outcomes: written, or a real error of the disk. The empty hallway is a third, and there's no place for it in `write()`. So NFS has to turn silence into one of the two others:

![A program writes, the page cache says yes at once and sends the data on to a silent NFS server. With hard, fsync and close hang. With soft they return the error EIO](./figures/nfs.svg)
*Figure 16: Both ways out are wrong in some of the four worlds. Hard is wrong if the server never comes back, soft if somebody relies on the file.*

| | `hard` | `soft` |
|---|---|---|
| Silence becomes | "ask again", without end | an error (`EIO`) after some repeats |
| Where the program notices | `fsync` or `close` doesn't come back | a later `write`, `fsync` or `close` returns the error |
| It goes wrong when | the server stays away | the program doesn't expect or doesn't check the error |
| What it costs | programs that stand still | "silent data corruption in certain cases", says the manual itself [[7]](#r7) |
| Default on Linux today | yes [[7]](#r7) | no |

Why silent? Linux collects writes in memory, answers "written", and sends them later. If that fails, the error is reported at a later call, perhaps only when the file is closed. The manual of `close` warns that not checking it "may lead to silent loss of data", and names NFS as an example. [[9]](#r9) Few programs check it.

**The cause**, say the authors of 1994, isn't a weak implementation. It's the interface: `write()` was made for a disk in the same box, and nobody was willing to change it. [[8]](#r8)

**What to do with it today**: keep `hard` for everything that's written to. The manual allows `soft` only if a quick answer is worth more to you than intact data. [[7]](#r7) And a program that writes something important calls `fsync`, checks its answer and that of `close`, and writes into a new file that it renames at the end. Then a half-written file never carries the real name.

**In the language of the scene**: Marit has only two boxes to tick, "paid" and "not paid". With `soft` she ticks "not paid" when it gets dark. With `hard` she stands in the hallway until Leif comes, if it takes a week. **The rule** is [Three Outcomes](#ao-05): what the interface can't say, the caller can't handle.

# Build your own
The four worlds, a bank with a book, and a client that may die, in five short programs. You need Python 3.9 or later and nothing else. Make a folder, save each program there under the name in its `$` line, open a terminal, go to the folder with `cd`, and type what stands after the `$`. The programs use each other, so they all have to lie in the same folder.

<a id="by-22"></a>
## `BY-22` Four Worlds & a Number
<!-- Build Your Own | Five steps | From one silent call to a client that survives everything -->
**Step 1: silence.** `call` is Leif. It returns the bank's answer or `None`, and `None` is the empty hallway. Amounts are whole numbers, so 100 stands for 100.00.

```python
# Step 1: one call and four worlds. The client sees an answer, or nothing when its second is over.
WORLDS = {"lost": "request lost", "before": "died before the work", "after": "died after the work", "late": "answer too late"}

class Bank:                                  # Mrs. Quist: keeps the balance of account 7
    def __init__(self):
        self.balance = 500

    def debit(self, amount):
        if not 0 < amount <= self.balance:
            return "refused"                 # a clear no: nothing was booked
        self.balance -= amount
        return "receipt"                     # a clear yes

def call(bank, world, *request):             # the way there and back. None means silence
    if world in ("lost", "before"):
        return None                          # nobody did the work
    answer = bank.debit(*request)            # the work is done
    if world in ("after", "late"):
        return None                          # but the client doesn't hear of it in time
    return answer

if __name__ == "__main__":
    print(f"{'world':22}{'the client sees':18}balance")
    for world, name in {"fine": "all is well", **WORLDS}.items():
        bank = Bank()
        print(f"{name:22}{call(bank, world, 100) or 'nothing':18}{bank.balance}")
```

```text
$ python3 step1.py
world                 the client sees   balance
all is well           receipt           400
request lost          nothing           500
died before the work  nothing           500
died after the work   nothing           400
answer too late       nothing           400
```

Four times "nothing", and two different balances. (In "answer too late" the work is done by the time you look at the balance.)

**Step 2: the second envelope.** The client takes silence for a no.

```python
# Step 2: silence is taken for a no, so the client sends the debit again.
from step1 import Bank, WORLDS, call

if __name__ == "__main__":
    print(f"{'first try':22}{'second try':12}balance")
    for world, name in WORLDS.items():
        bank = Bank()
        call(bank, world, 100)               # silence
        print(f"{name:22}{call(bank, 'fine', 100):12}{bank.balance}")
```

```text
$ python3 step2.py
first try             second try  balance
request lost          receipt     400
died before the work  receipt     400
died after the work   receipt     300
answer too late       receipt     300
```

The client has a receipt in all four rows, and in two of them 200 is gone. It has no way to notice.

**Step 3: the number.** The bank keeps a book. A number that it knows gets the old answer, and one with another amount is refused.

```python
# Step 3: the request carries a number, and the bank keeps a book of the numbers it has answered.
from step1 import Bank, WORLDS, call

class NumberedBank(Bank):
    def __init__(self):
        super().__init__()
        self.book = {}                       # number -> (amount, the answer it got)

    def debit(self, amount, number):
        if number not in self.book:          # a real bank writes both in one transaction
            self.book[number] = (amount, super().debit(amount))
        booked, answer = self.book[number]
        return answer if booked == amount else "refused"

if __name__ == "__main__":
    print(f"{'first try':22}{'second try':12}balance")
    for world, name in WORLDS.items():
        bank = NumberedBank()
        call(bank, world, 100, 17)           # silence
        print(f"{name:22}{call(bank, 'fine', 100, 17):12}{bank.balance}")
```

```text
$ python3 step3.py
first try             second try  balance
request lost          receipt     400
died before the work  receipt     400
died after the work   receipt     400
answer too late       receipt     400
```

The client does the same as in step 2, and now it's right in all four worlds.

**Step 4: the client's book.** Now the client can die too. Its book is a small database in a file, which outlives the program. The module `sqlite3` comes with Python. `cut` says at which point the power fails.

```python
# Step 4: the client can die too. It writes "17 is open" into its own book before it sends anything.
import os
import sqlite3
import tempfile
from step1 import WORLDS, call
from step3 import NumberedBank

class PowerCut(Exception):
    pass

class Client:
    def __init__(self, path):                # the file outlives the program
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.execute("CREATE TABLE IF NOT EXISTS book (number INTEGER PRIMARY KEY, amount INTEGER, state TEXT)")

    def pay(self, bank, number, amount, world="fine", cut=None):
        if cut == "before the note":
            raise PowerCut
        self.db.execute("INSERT INTO book VALUES (?, ?, 'open')", (number, amount))
        if cut == "after the note":
            raise PowerCut
        self.send(bank, number, amount, world, cut)

    def send(self, bank, number, amount, world="fine", cut=None):
        answer = call(bank, world, amount, number)
        if cut == "after sending":
            raise PowerCut
        if answer is not None:               # silence leaves the line open
            self.db.execute("UPDATE book SET state = ? WHERE number = ?", (answer, number))

    def restart(self, bank, world="fine"):   # every open line is sent again, under its old number
        for number, amount in self.db.execute("SELECT number, amount FROM book WHERE state = 'open'").fetchall():
            self.send(bank, number, amount, world)

def run(folder, world, cut):
    path = os.path.join(folder, f"{world}-{cut}.db")
    bank, client = NumberedBank(), Client(path)
    try:
        client.pay(bank, 17, 100, world, cut)
    except PowerCut:
        pass
    client.db.close()                        # the program is gone, its file stays
    client = Client(path)
    client.restart(bank, world if cut == "after the note" else "fine")
    client.restart(bank)                     # its first call came after a restart, so that one may fail too
    line = client.db.execute("SELECT state FROM book WHERE number = 17").fetchone()
    client.db.close()
    return line[0] if line else "no line", bank.balance

if __name__ == "__main__":
    print(f"{'the client dies':18}{'the call':22}{'its book':10}balance")
    with tempfile.TemporaryDirectory() as folder:
        state, balance = run(folder, "fine", "before the note")
        print(f"{'before the note':18}{'none':22}{state:10}{balance}")
        assert (state, balance) == ("no line", 500)
        for cut in ("after the note", "after sending", "never"):
            for world, name in {"fine": "all is well", **WORLDS}.items():
                state, balance = run(folder, world, cut)
                assert (state, balance) == ("receipt", 400)
                if world in ("before", "after"):
                    print(f"{cut:18}{name:22}{state:10}{balance}")
```

```text
$ python3 step4.py
the client dies   the call              its book  balance
before the note   none                  no line   500
after the note    died before the work  receipt   400
after the note    died after the work   receipt   400
after sending     died before the work  receipt   400
after sending     died after the work   receipt   400
never             died before the work  receipt   400
never             died after the work   receipt   400
```

Each combination must end with a receipt and a balance of 400, or with neither line nor debit. The two `assert` lines check all 16.

**Step 5: ask and cancel.** The bank learns two kinds of question.

```python
# Step 5: ask instead of sending again. 17 sits in a queue when the question overtakes it.
# It takes one word, trusting or careful.
import sys
from step3 import NumberedBank

class AskableBank(NumberedBank):
    def ask(self, number):                   # says what is true now, and promises nothing
        return self.book[number][1] if number in self.book else "never seen"

    def cancel(self, number):                # makes the no true for ever, then says it
        self.book.setdefault(number, (None, "refused from now on"))
        return self.ask(number)              # a late debit finds the line, and its amount doesn't fit

def play(way):
    bank = AskableBank()

    def say(ms, words):
        print(f"{ms:>6,} ms  {words:48}balance {bank.balance}")

    say(0, "17 leaves the client and gets stuck in a queue")
    say(1_000, "the limit is over: silence")
    question = bank.ask if way == "trusting" else bank.cancel
    answer = question(17)
    say(1_002, f"{question.__name__}(17): {answer}")
    if answer != "receipt":
        answer = bank.debit(100, 18)
        say(1_014, f"sent anew as 18: {answer}")
    answer = bank.debit(100, 17)
    say(2_000, f"17 leaves the queue: {answer}")
    return bank.balance

if __name__ == "__main__":
    way = sys.argv[1] if len(sys.argv) > 1 else "careful"
    if way not in ("trusting", "careful"):
        sys.exit("say trusting or careful")
    assert play(way) == {"trusting": 300, "careful": 400}[way]
```

```text
$ python3 step5.py trusting
     0 ms  17 leaves the client and gets stuck in a queue  balance 500
 1,000 ms  the limit is over: silence                      balance 500
 1,002 ms  ask(17): never seen                             balance 500
 1,014 ms  sent anew as 18: receipt                        balance 400
 2,000 ms  17 leaves the queue: receipt                    balance 300
```

```text
$ python3 step5.py careful
     0 ms  17 leaves the client and gets stuck in a queue  balance 500
 1,000 ms  the limit is over: silence                      balance 500
 1,002 ms  cancel(17): refused from now on                 balance 500
 1,014 ms  sent anew as 18: receipt                        balance 400
 2,000 ms  17 leaves the queue: refused                    balance 400
```

The two clients differ in one word, `ask` or `cancel`. The bank in one line: `cancel` writes 17 into the book, so that the late debit finds it.

**The checker** trusts nobody. It lets the first and the second try go through all five cases each, "all is well" and A to D, and the third try gets through.

```python
# The checker: every world for the first try, every world for the second, and a third try that gets through.
from collections import Counter
from itertools import product
from step1 import Bank, WORLDS, call
from step3 import NumberedBank

ALL = ["fine", *WORLDS]

def count(make_bank, request, runs):
    paid = Counter()
    for tries in runs:
        bank = make_bank()
        for world in tries:                  # until an answer comes
            if call(bank, world, *request):
                break
        paid[(500 - bank.balance) // 100] += 1
    return paid

if __name__ == "__main__":
    three = [(a, b, "fine") for a, b in product(ALL, ALL)]
    rows = {"never again": count(Bank, (100,), [(a,) for a in ALL]),
            "again, without a number": count(Bank, (100,), three),
            "again, with number 17": count(NumberedBank, (100, 17), three)}
    print(f"{'after silence':26}{'runs':>5}{'not paid':>10}{'once':>6}{'twice':>7}{'3 times':>9}")
    for name, paid in rows.items():
        print(f"{name:26}{sum(paid.values()):5}{paid[0]:10}{paid[1]:6}{paid[2]:7}{paid[3]:9}")
    assert rows["again, with number 17"] == {1: 25}, "the number doesn't keep its promise"
```

```text
$ python3 check.py
after silence              runs  not paid  once  twice  3 times
never again                   5         2     3      0        0
again, without a number      25         0    11     10        4
again, with number 17        25         0    25      0        0
```

The middle row by hand. If the first try is fine, the client stops: 5 runs, paid once. If the first try did nothing (A, B), it's paid once if the second is fine or also did nothing, 2 x 3 = 6 runs, and twice if the second is C or D, 2 x 2 = 4. If the first one paid (C, D), it's twice in 2 x 3 = 6 runs and three times in 2 x 2 = 4. Together 5 + 6 = 11 once, 4 + 6 = 10 twice, 4 three times. The counts say what's possible, not how often it happens: in real life "all is well" is by far the most frequent.

The page's other programs are [`outcome.py`](outcome.py), [`timeline.py`](timeline.py), [`worlds.py`](worlds.py), [`commit.py`](commit.py), [`failover.py`](failover.py), which needs `commit.py` beside it, and [`fleet.py`](fleet.py). They print the tables of Level 2 and 3.

<a id="by-23"></a>
## `BY-23` Break It
<!-- Build Your Own |  | A number that's new for each try -->
This is the most frequent way to get it wrong, and it looks right in a code review: there's a number, the bank keeps a book, and the number is made inside the loop that repeats.

```python
# Break it: the client makes a new number for each try. It takes one word, fresh or same.
import sys
from itertools import count
from step1 import WORLDS, call
from step3 import NumberedBank

way = sys.argv[1] if len(sys.argv) > 1 else "fresh"
if way not in ("fresh", "same"):
    sys.exit("say fresh or same")
for world, name in WORLDS.items():
    bank, new = NumberedBank(), count(17)
    number = next(new)
    call(bank, world, 100, number)
    if way == "fresh":
        number = next(new)
    call(bank, "fine", 100, number)
    print(f"{name:22}book of the bank: {sorted(bank.book)}  balance {bank.balance}")
```

```text
$ python3 breakit.py fresh
request lost          book of the bank: [18]  balance 400
died before the work  book of the bank: [18]  balance 400
died after the work   book of the bank: [17, 18]  balance 300
answer too late       book of the bank: [17, 18]  balance 300
```

```text
$ python3 breakit.py same
request lost          book of the bank: [17]  balance 400
died before the work  book of the bank: [17]  balance 400
died after the work   book of the bank: [17]  balance 400
answer too late       book of the bank: [17]  balance 400
```

In the last two rows of the first run the bank has two lines in its book, 17 and 18. It did everything right. For the bank these are two transfers. Libraries that add a key by themselves can do this to you too, if your own code repeats the whole call around them.

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | From a sum to the comparison on Sunday -->
**1.** The bank of the reference table gets worse, and 1 call in 1,000 stays without an answer. Of those, 80 % have done the work, because the time limit was set too short. How many customers a day pay twice if silence is taken for a no and the client sends once more, without a number?

<details><summary>Answer</summary>

1,000,000 / 1,000 = 1,000 silent calls a day. 80 % of them have paid already, so the second envelope is one too many in **800** cases, 80,000.00 a day. Before it was 50. The rate of silence went up ten times, the damage sixteen times, because a short limit cuts off mostly calls that are about to succeed. (Of the second tries one in 1,000 is silent again. That changes the result by less than one customer.)
</details>

**2.** The bank writes the balance and its book one after the other, not in one transaction, and dies in between. What does the client's second try find, with the balance written first, and with the book written first?

<details><summary>Answer</summary>

```python
# Exercise 2: the bank writes balance and book one after the other, and dies in between.
from step3 import NumberedBank

class HastyBank(NumberedBank):
    def debit(self, amount, number, order="", dies=False):
        if number in self.book:
            return self.book[number]
        steps = [lambda: setattr(self, "balance", self.balance - amount),
                 lambda: self.book.__setitem__(number, "receipt")]
        if order == "book first":
            steps.reverse()
        steps[0]()
        if dies:
            return None                      # the second step never happens
        steps[1]()
        return "receipt"

for order in ("balance first", "book first"):
    bank = HastyBank()
    bank.debit(100, 17, order, dies=True)
    print(f"{order:14} dies in between, second try: {bank.debit(100, 17, order)}, balance {bank.balance}")
```

```text
$ python3 answer2.py
balance first  dies in between, second try: receipt, balance 300
book first     dies in between, second try: receipt, balance 500
```

Balance first: the number is missing, and the second try debits again. Book first is worse to find: the client gets a receipt for a debit that never happened. No order is right. Both have to be in one transaction.
</details>

**3.** The bank forgets numbers after 7 days. On day 8 an old request turns up, from a queue that was repaired. What happens, and what can the bank do?

<details><summary>Answer</summary>

```python
# Exercise 3: the bank forgets numbers after 7 days. An old request turns up on day 8.
from step3 import NumberedBank

KEEP = 7

class ForgetfulBank(NumberedBank):
    def __init__(self, strict):
        super().__init__()
        self.strict, self.born = strict, {}

    def take(self, today, sent_on, amount, number):
        for old in [n for n, day in self.born.items() if today - day > KEEP]:
            del self.book[old], self.born[old]
        if self.strict and not 0 <= today - sent_on <= KEEP:
            return "unknown: too old"        # older than the memory, so nobody can tell
        self.born.setdefault(number, sent_on)
        return self.debit(amount, number)

for strict in (False, True):
    bank = ForgetfulBank(strict)
    first = bank.take(0, 0, 100, 17)
    again = bank.take(8, 0, 100, 17)
    print(f"looks at the date: {strict!s:6} day 0: {first}, day 8: {again}, balance {bank.balance}")
```

```text
$ python3 answer3.py
looks at the date: False  day 0: receipt, day 8: receipt, balance 300
looks at the date: True   day 0: receipt, day 8: unknown: too old, balance 400
```

Without a look at the date, 17 is new again: 300. The cure is not to carry out what's older than the memory. The answer has to be "unknown", not "refused": 17 *was* done, and the bank has only forgotten it. A client that heard "refused" would pay again under a new number, which is jetcd's mistake. It leaves the line to the comparison of the books. The date has to be the day on which the client made the number, and it must stay the same for every try. If each try carries its own date, the old request looks young.
</details>

**4.** It's Sunday. Write the comparison of the two books. Which kinds of difference are there, and which may the program settle alone?

<details><summary>Answer</summary>

```python
# Exercise 4: the comparison of the two books on Sunday. Ours: number -> (amount, state, days old). Theirs: number -> amount.
MEMORY = 7                                   # older requests aren't carried out by the bank any more
ours = {17: (100, "open", 2), 18: (40, "receipt", 5), 19: (60, "open", 1), 20: (25, "receipt", 3),
        21: (80, "receipt", 4), 23: (70, "refused", 6), 24: (30, "open", 9)}
theirs = {17: 100, 18: 40, 21: 90, 22: 15, 23: 70}

def compare(ours, theirs):
    for number in sorted(ours.keys() | theirs.keys()):
        amount, state, days = ours.get(number, (None, "no line", 0))
        booked = theirs.get(number)
        if state == "no line":
            yield number, "they have it, we never noted it: call them"
        elif state == "refused":
            if booked is not None:
                yield number, "we say refused, they booked it: call them"
        elif booked is None:
            if state != "open":
                yield number, "our receipt, but no line there: call them"
            elif days > MEMORY:
                yield number, "never done, and too old to come: decide"
            else:
                yield number, f"not there yet: cancel {number}, then decide"
        elif booked != amount:
            yield number, f"we say {amount}, they say {booked}: call them"
        elif state == "open":
            yield number, "it was done: close the line"

for number, what in compare(ours, theirs):
    print(number, what)
```

```text
$ python3 answer4.py
17 it was done: close the line
19 not there yet: cancel 19, then decide
20 our receipt, but no line there: call them
21 we say 80, they say 90: call them
22 they have it, we never noted it: call them
23 we say refused, they booked it: call them
24 never done, and too old to come: decide
```

Their side is the ledger, which keeps the number of each debit for years, and not the bank's short memory of 7 days. The program may settle three kinds, all of them open lines. If the ledger has it, with the same amount, it was done, and the line can be closed. If the ledger doesn't have it and it's young, the program cancels the number first and only then decides, because it may still be on its way. If it's older than 7 days, it can't come any more, provided that the bank checks the date as in exercise 3. The other four are contradictions between two books. There a person has to look, because the program can't know which book is wrong. And number 18, where both agree, isn't printed.
</details>

# Reference
To look up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| Sentence | What's true |
|---|---|
| "It timed out, so it failed" | A timeout is a message from your own clock. The work may be undone, done or still running |
| "We got an error at once, so the server didn't do it" | A process that dies right after the work closes the connection just as fast. Only the server's own no is a clear one |
| "A longer limit solves it" | It helps if the answer is late. A dead server stays silent |
| "We use a number for each request" | The number has to be the same for each *try*. A new one per try is no number |
| "We ask for the status first, so we're safe" | "Never seen" is true for that moment. Before you send something new, the old number has to be canceled |
| "TCP delivers reliably, so the request arrived" | TCP can say that bytes reached the other kernel. Whether the program read them and did the work, it doesn't know |
| "The database said the connection broke, so the transaction is rolled back" | Not if the connection broke during `COMMIT`. Ask with `pg_xact_status`, or repeat with a key |
| "This happens once in a blue moon" | At 1,000,000 calls a day, 1 in 10,000 is a hundred times a day |

<a id="rf-26"></a>
## `RF-26` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Word | In the scene | Meaning |
|---|---|---|
| Ambiguous result, unknown | the empty hallway | the client can't tell whether the work was done |
| Cancel, tombstone | "17: not taken any more" | a note that refuses a number, also one that hasn't been seen yet |
| Fan-out | asking 100 people at once | one request that causes many calls |
| Idempotent | envelope 17, twice | doing it again changes nothing more |
| Intent log | "17: sent", before Leif leaves | a list of what the client is about to do, written first |
| Partial failure | Leif is missing, the town goes on | one part fails, the others go on and aren't told |
| Reconciliation | both books on Sunday | comparing two lists of the same events |
| Request number, idempotency key | 17 | names one piece of work, the same for every try |
| Status query | "Do you have 17?" | asks what became of a number, now |
| Timeout | it's seven | the client's limit is over |
| Total failure | the power cut in the kitchen | everything stops together |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | SEC, Release No. 34-69655, "In the Matter of The NASDAQ Stock Market, LLC and NASDAQ Execution Services, LLC", May 29, 2013 [link](https://www.sec.gov/files/litigation/admin/2013/34-69655.pdf) | `read` |
| <a id="r2"></a>2 | UBS AG, Form 6-K with the report for the second quarter of 2012 [link](https://www.sec.gov/Archives/edgar/data/1114446/000119312512323940/d385027d6k.htm) | `read` |
| <a id="r3"></a>3 | Kyle Kingsbury, "Jepsen: jetcd 0.8.2", August 8, 2024 [link](https://jepsen.io/analyses/jetcd-0.8.2) | `read` |
| <a id="r4"></a>4 | jetcd 0.8.2, `Errors.java` [link](https://raw.githubusercontent.com/etcd-io/jetcd/jetcd-0.8.2/jetcd-core/src/main/java/io/etcd/jetcd/support/Errors.java) | `read` |
| <a id="r5"></a>5 | jetcd 0.8.5, `Errors.java` [link](https://raw.githubusercontent.com/etcd-io/jetcd/jetcd-0.8.5/jetcd-core/src/main/java/io/etcd/jetcd/support/Errors.java) | `read` |
| <a id="r6"></a>6 | jetcd 0.8.5, release notes, March 3, 2025 [link](https://api.github.com/repos/etcd-io/jetcd/releases/tags/jetcd-0.8.5) | `read` |
| <a id="r7"></a>7 | Linux manual, nfs(5) [link](https://man7.org/linux/man-pages/man5/nfs.5.html) | `read` |
| <a id="r8"></a>8 | Waldo, Wyant, Wollrath, Kendall, "A Note on Distributed Computing", Sun Microsystems Laboratories, TR-94-29, November 1994 [link](https://scholar.harvard.edu/files/waldo/files/waldo-94.pdf) | `read` |
| <a id="r9"></a>9 | Linux manual, close(2) [link](https://man7.org/linux/man-pages/man2/close.2.html) | `read` |
| <a id="r10"></a>10 | gRPC, "Status Codes" [link](https://grpc.io/docs/guides/status-codes/) | `read` |
| <a id="r11"></a>11 | PostgreSQL 17.0, `errcodes.txt` [link](https://raw.githubusercontent.com/postgres/postgres/REL_17_0/src/backend/utils/errcodes.txt) | `read` |
| <a id="r12"></a>12 | FoundationDB 7.3.0, `error_definitions.h` [link](https://raw.githubusercontent.com/apple/foundationdb/7.3.0/flow/include/flow/error_definitions.h) | `read` |
| <a id="r13"></a>13 | FoundationDB 8.0.1, Developer Guide, "Transactions with unknown results" [link](https://apple.github.io/foundationdb/developer-guide.html) | `read` |
| <a id="r14"></a>14 | CockroachDB, "Common Errors and Solutions" [link](https://www.cockroachlabs.com/docs/stable/common-errors) | `read` |
| <a id="r15"></a>15 | Stripe, "Advanced error handling", section "Server errors" [link](https://docs.stripe.com/error-low-level?locale=en-GB) | `read` |
| <a id="r16"></a>16 | PostgreSQL 17, "System Information Functions and Operators" [link](https://www.postgresql.org/docs/17/functions-info.html) | `read` |
| <a id="r17"></a>17 | Linux manual, tcp(7) [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r18"></a>18 | RFC 9110, "HTTP Semantics", sections 15.6.3 to 15.6.5 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r19"></a>19 | Backblaze, "Backblaze Drive Stats for Q3 2026" [link](https://www.backblaze.com/blog/backblaze-drive-stats-for-q3-2026/) | `read` |
| <a id="r20"></a>20 | PostgreSQL 17, "Client Connection Defaults" [link](https://www.postgresql.org/docs/17/runtime-config-client.html) | `read` |
| <a id="r21"></a>21 | Jeff Dean, "Software Engineering Advice from Building Large-Scale Distributed Systems", slides of a talk at Stanford [link](https://static.googleusercontent.com/media/research.google.com/en//people/jeff/stanford-295-talk.pdf) | `read` |
| <a id="r22"></a>22 | jetcd 0.8.3, `Errors.java` [link](https://raw.githubusercontent.com/etcd-io/jetcd/jetcd-0.8.3/jetcd-core/src/main/java/io/etcd/jetcd/support/Errors.java) | `read` |
| <a id="r23"></a>23 | PostgreSQL 17, "Log-Shipping Standby Servers", section 26.2.8 [link](https://www.postgresql.org/docs/17/warm-standby.html) | `read` |
