<!-- AD-08.14 | deep | S -->
# Monotonic vs Wall Clocks
`AD-08.14` [Distributed Systems](../../README.md) › Theory › Time & Order · about 44 minutes

Every computer has two clocks. One shows the time of day and can be set. The other only counts up, and nobody can set it. This page shows which question belongs to which clock, and what happens to a program that asks the wrong one: a wait that takes too long, a duration below zero, a login that lives for 40 days. After this page you can pick the right clock in your language, hand a time limit to another computer, and read both clocks out of the raw bytes of a Go program.

The mean part: the wrong clock gives the right answer every day, until somebody sets it.

**Needs**: [Clock Skew & NTP](../clock-skew-ntp/README.md) for the reasons why clocks are set. **Leads to**: [Process Pauses](../../failure-models/process-pauses/README.md), [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md), [Leases](../../coordination-services/leases/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Forty Black Loaves</a></td><td>How a correct subtraction gives a wrong answer</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Hourglass</a></td><td>A clock that nobody can climb up to</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Three Things the Glass Can't Do</a></td><td>Why the village keeps its tower</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From Bakery to Computer</a></td><td>One counter feeds both clocks</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- Using Both Clocks -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Using Both Clocks</h3>
    <h8>Which one, and how</h8></td>
    <td nowrap><code>UC-05</code></td><td><a href="#uc-05">Choosing a Clock</a></td><td>Eight jobs, and the clock for each</td></tr>
    <tr><td nowrap><code>UC-06</code></td><td><a href="#uc-06">Clock Functions by Language</a></td><td>Two functions with similar names, in C, C++, Python, Java, Go, Rust and JavaScript</td></tr>
    <tr><td nowrap><code>UC-07</code></td><td><a href="#uc-07">Time Limits, Steps & Slews</a></td><td>What a wait does when the clock is moved under it</td></tr>
    <tr><td nowrap><code>UC-08</code></td><td><a href="#uc-08">Deadlines Between Machines</a></td><td>Send what's left, not when it ends</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 16 minutes</td></tr>
    <!-- Inside the Clocks -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Inside the Clocks</h3>
    <h8>From the counter to a value in memory</h8></td>
    <td nowrap><code>SM-09</code></td><td><a href="#sm-09">Step, Slew & Sleep in the Kernel</a></td><td>Which number changes when the hand is moved</td></tr>
    <tr><td nowrap><code>SM-10</code></td><td><a href="#sm-10">Clock Reads Without the Kernel (vDSO)</a></td><td>One multiplication, one addition, and a check that nobody changed the numbers</td></tr>
    <tr><td nowrap><code>SM-11</code></td><td><a href="#sm-11">Price & Smallest Step</a></td><td>What a look at the clock costs, and what is too short to be measured</td></tr>
    <tr><td nowrap><code>SM-12</code></td><td><a href="#sm-12">Suspend & Boot Time</a></td><td>The same name counts sleep on one system and not on the other</td></tr>
    <tr><td nowrap><code>SM-13</code></td><td><a href="#sm-13">Go's time.Time in Memory</a></td><td>Both readings in 128 bits, and which calls throw one away</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three pieces of software and their clock</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">Go, 2015 to 2017</a></td><td>Why a language repaired its programs instead of its programmers</td></tr>
    <tr><td nowrap><code>RC-15</code></td><td><a href="#rc-15">Linux 4.17, 2018</a></td><td>The clock that counted sleep in two test versions</td></tr>
    <tr><td nowrap><code>RC-16</code></td><td><a href="#rc-16">C++ Waits Before GCC 10</a></td><td>One second becomes an hour, inside a library that asked the right clock first</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Five steps</h8></td>
    <td nowrap><code>BY-17</code></td><td><a href="#by-17">Two Clocks from One Counter</a></td><td>From black loaves to a time limit for the bank</td></tr>
    <tr><td nowrap><code>BY-18</code></td><td><a href="#by-18">Break It</a></td><td>A login for half an hour that lives for 40 days</td></tr>
    <tr><td nowrap><code>BY-19</code></td><td><a href="#by-19">Exercises</a></td><td>Four questions, from a sum to an alarm</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-20</code></td><td><a href="#rf-20">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-21</code></td><td><a href="#rf-21">Glossary</a></td><td>The words of this page, with their picture</td></tr>
    <tr><td nowrap><code>RF-22</code></td><td><a href="#rf-22">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A bakery, a church tower and an hourglass. No computer needed.

<a id="id-01"></a>
## `ID-01` Forty Black Loaves
<!-- The Idea | A scene | How a correct subtraction gives a wrong answer -->
Hedwig bakes for the lower village. Nobody there owns a watch, so everybody goes by the clock on the church tower. Greta looks after it. Once in a while she sends Jonas to the railway station, where the right time hangs, and sets the tower by what he brings back.

The last time the tower was slow, so Greta let it run a little faster for a while. She let it do so for too long, and by now it's ahead.

One morning Hedwig puts forty loaves into the oven when the tower shows 5:00. They need 45 minutes. At 5:30 Jonas is back: the tower is 13 minutes fast. Greta climbs up and turns the hand back to 5:17. She does her job well. From now on the tower is right.

Hedwig looks up now and then, waits until it's 5:45, and opens the oven.

![Four pictures. Hedwig puts forty loaves in when the tower shows 5:00. Half an hour later Greta turns the tower from 5:30 back to 5:17. When the tower shows 5:45 the loaves are black. On Hedwig's slate stands 45 minutes, in truth it was 58](./figures/loaves.svg)
*Figure 1: 5:45 minus 5:00 is 45. The bread was in the oven for 58 minutes.*

She does the sum again. Out at 5:45, in at 5:00, that's 45 minutes. The sum is right, and the bread is black. Between the two looks at the tower somebody had moved the hand, and the subtraction can't see that. In truth it was 30 minutes before Greta climbed up and 28 after, so 58.

On another day the tower is 13 minutes slow, and Greta turns the hand forward. Now the loaves come out after 32 minutes, and they're raw inside.

<a id="id-02"></a>
## `ID-02` The Hourglass
<!-- The Idea |  | A clock that nobody can climb up to -->
Hedwig buys an hourglass. Its sand runs for a quarter of an hour, then she turns it, and with each turn she makes a chalk mark on the wall.

![A wooden hourglass with three turned posts. Part of the sand is still in the upper bulb, a thin stream falls into the lower one](./figures/hourglass.jpg)
*Figure 2: It shows no hour and no date. It only says how much has gone by since it was turned. Photo: S Sepp, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), [source](https://commons.wikimedia.org/wiki/File:Wooden_hourglass_3.jpg).*

The next time she bakes, she doesn't look at the tower at all. The bread goes in at turn 6, so it comes out at turn 9.

![Three pictures. Hedwig puts the loaves in and writes: in at turn 6, out at turn 9. At turn 8 Greta turns the tower from 5:30 back to 5:17. At turn 9 the tower shows 5:32 and the loaves are brown](./figures/glass.svg)
*Figure 3: The same morning, with the glass. Greta sets the tower as before, and it no longer matters.*

At turn 9 the tower shows 5:32. That's the right time of day, and it says nothing about the bread. **The tower answers "when?", and the glass answers "how long?".**

<a id="id-03"></a>
## `ID-03` Three Things the Glass Can't Do
<!-- The Idea |  | Why the village keeps its tower -->
Why not throw the tower's clock away? Because the glass has limits of its own.

![Three pictures. A customer reads: open at turn 11, and doesn't understand. The baker above reads: out at my turn 9, and is at turn 2 himself. Hedwig naps, the glass lies on its side, the oven is still hot](./figures/limits.svg)
*Figure 4: A turn is a number that only Hedwig understands, and only as long as the sand runs.*

- **It can't say when.** "We open at six" makes sense to every customer. "We open at turn 11" doesn't.
- **Its count means nothing elsewhere.** The baker of the upper village shall take his loaves out together with hers. "At my turn 9" is useless to him, because his own wall shows turn 2. She's at turn 7 now and hers come out at turn 9, so two quarters of an hour are left. "In 30 minutes" helps him, whatever his wall and his tower show. Only the walk comes on top: if Jonas needs nine minutes up the hill, Hedwig has to say 21. And every morning she wipes the wall and starts at 1, so yesterday's "turn 9" is worthless even to herself.
- **It can stand still.** Hedwig nods off, and her elbow tips the glass over. It lies on its side, and the sand rests. Twenty minutes later she sets it up again. By the glass no time has gone by. The oven was hot all the while.

<a id="id-04"></a>
## `ID-04` From Bakery to Computer
<!-- The Idea |  | One counter feeds both clocks -->
You pay in a web shop. The shop's computer asks the bank's, and it doesn't want to wait forever, so it says: 4.5 seconds, then I give up. That's the bread in the oven. While it waits, a helper program notices that the computer's clock is fast and sets it back. That's Greta. If the shop's program measures its 4.5 seconds on the clock that was just set, it waits too long. If the clock is set forward, it gives up too early, and you read "payment failed" although all was well.

So a computer has a second clock, as Hedwig has her glass. Both come from one small part, a **counter**. A sliver of quartz, a stone that trembles very evenly under electricity, gives it a push many millions of times a second, and with each push the counter goes up by one. That's the sand and the chalk marks in one. The second clock shows just this count. It's called the **monotonic clock**, because it only ever goes one way: up. The time of day is worked out from the same count. That one is called the **wall clock**, like a clock on a wall: it shows the count, plus a number called the **base**, which says what the time was when the count began.

![A quartz ticks into a counter. The monotonic clock is the counter alone and answers: how long? The wall clock is the counter plus a base that the time service can set, and answers: when?](./figures/clocks.svg)
*Figure 5: To set the clock means to change the base. The counter goes on as if nothing had happened.*

| Word | In the village | In plain words |
|---|---|---|
| **Wall clock** | the clock on the tower | the clock that shows date and time of day, and can be set |
| **Monotonic clock** | the hourglass and the chalk marks | a clock that only goes up, for measuring how long something takes |
| **Reading** | "turn 6" | what a clock shows at one moment |
| **Step** | Greta moves the hand | the wall clock is set at once, and jumps |
| **Time service** | Greta and Jonas | a helper program that compares the clock with better ones and corrects it |
| **Time limit** | out after 45 minutes | how long somebody is willing to wait |
| **Time left** | "in 30 minutes" | what's still open of a time limit. Everybody understands it |

**Where the picture stops being true.** Tower and glass are two machines, and either can break alone. In a computer both clocks are worked out from the same counter. So when the time service doesn't move the hand but lets the clock run a little slower for a while, the "glass" runs slower too, at least on Linux, the system that most servers use. And nobody has to turn or mark anything: the counter goes on by itself.

**Where you've met it.** A kitchen timer is an hourglass: it doesn't know what time of day it is, and doesn't need to. And on the night in autumn when the clocks go back by an hour, a train that leaves at 1:30 and arrives at 2:30 can be on its way for two hours. Whoever subtracts gets one.

**In one breath**: a clock that can be set is right for saying when something happened, and wrong for measuring how long it took, because somebody may set it in between. For "how long" computers keep a second clock that only counts up, like an hourglass. Its number means nothing to any other computer, so among each other they say how much time is left.

How does a program ask for the one or the other, and what does it cost to ask the wrong one?

# Level 2: How it works
The bakery is a web shop now, and the oven is a call to the bank. A minute of the bakery is a tenth of a second here: the 45 minutes are a time limit of 4.5 s, and Greta's 13 minutes are a step of 1.3 s.

These words come up from here on:

- A **server** is a computer that answers others over a network. The shop's server calls the bank's server.
- **Memory** is where a running program keeps its numbers. When the program ends or the computer is switched off, they're gone. A **file** and a **database** stay.
- **ms** is a thousandth of a second, **µs** a thousandth of that, and **ns** a thousandth of a µs.
- **Linux** is the operating system that most servers run. Its innermost part, which looks after the hardware and the clocks, is the **kernel**. In its language the wall clock is called `CLOCK_REALTIME` and the monotonic one `CLOCK_MONOTONIC`.
- **Unix time** is how most computers count the time of day: seconds since the start of 1970. It doesn't know time zones.
- To **step** a clock is to set it at once. To **slew** it is to let it run faster or slower until it's right. **ppm** means parts per million: 500 ppm slower is half a millisecond lost in each second.
- The **time service** on a Linux server is usually `chronyd` or `ntpd`. When each of them steps and when it slews is told in [Clock Skew & NTP](../clock-skew-ntp/README.md).
- A **deadline** is the end of a time limit, as a moment: "at 5:45" and not "45 minutes".

This is what happens during one call to the bank, when it's done right:

1. The shop's server reads its monotonic clock and adds 4.5 s. That's the deadline, and it stays in the memory of this program.
2. It sends the question to the bank, and with it the time left.
3. It goes to sleep until an answer comes or the monotonic clock reaches the deadline.
4. When the answer is there, it reads the monotonic clock once more. The difference is the duration.
5. It reads the wall clock and writes the date on the receipt.

![The time service sets the wall clock of the shop's server. The shop's program reads the monotonic clock for the time limit and the wall clock for the receipt. The question goes to the bank's server together with the time left, and the bank reads its own monotonic clock](./figures/parts.svg)
*Figure 6: Hedwig is the shop, and the bank is the baker up the hill. Each has a tower and a glass. The numbers are those of the five steps above. What goes from one to the other is the time left.*

## Reference server
| Parameter | Value | Origin |
|---|---|---|
| Shop's server | Linux on an Intel or AMD processor (x86-64), whose counter goes up 3 billion times a second (3 GHz) | set |
| Time limit of a call to the bank | 4,500 ms | set |
| Duration of a normal payment | 200 ms | set |
| Step of the wall clock | −1,300 ms, 3,000 ms after the start of the wait | set |
| Slewing speed | 500 ppm (`ntpd`), at most 83,333 ppm (`chronyd`) | [Clock Skew & NTP](../clock-skew-ntp/README.md) |
| Message to the bank | 5 ms one way | set |
| Counter at the start | shop 1,000 s, bank 88 s | set |
| Reading a clock | 10 to 20 ns | typ |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="uc-05"></a>
## `UC-05` Choosing a Clock
<!-- Using Both Clocks | Which one, and how | Eight jobs, and the clock for each -->
Ask what the number is for. "When?" goes to the wall clock, "how long?" to the monotonic one. The hard rows are those in which the number leaves the program.

| Job | Clock | Why |
|---|---|---|
| Date on a receipt, time in a log | wall | people and other computers have to understand it |
| How long did a payment take? | monotonic | a step in between would falsify it |
| Give up after 4.5 s, try again in 2 s | monotonic | the same |
| How many requests in the last second? | monotonic | the same, see [Token Bucket](../../../apis-backend/rate-limiting/token-bucket/README.md) |
| Time limit that another machine shall keep | send the time left | neither clock's reading holds there |
| A login that ends in 30 minutes and survives a restart | wall | the counter starts anew with the machine |
| "At six in the morning" | wall | it's a time of day, and shall move when the clock is set |
| An alarm in 8 hours, although the laptop sleeps | one that counts sleep | the usual monotonic clock may stand still |

The wall clock in the login's row is a compromise. If the clock is set back by an hour, the login lives an hour longer. That's still better than what a counter does to it after a restart, as `Break it` shows.

**What it looks like when it's wrong.** A payment takes 200 ms, and the step of −1,300 ms falls into it. The wall clock says -1,100 ms, because 200 − 1,300 = −1,100. The monotonic clock says 200. A graph of response times gets a dip below zero, or a program that never expected a negative number stops. That happened at Cloudflare in the first second of 2017, to the servers that look up the addresses of websites. A **leap second** had just been added, one extra second that keeps the clocks in step with the Earth's rotation, and many computers take it by setting their clock back. The whole case is told in [Clock Skew & NTP](../clock-skew-ntp/README.md).

Setting negative results to 0 hides only a part. A step of −100 ms makes 100 ms out of the 200, and a step of +1,300 ms makes 1,500. Both look honest.

<a id="uc-06"></a>
## `UC-06` Clock Functions by Language
<!-- Using Both Clocks |  | Two functions with similar names, in C, C++, Python, Java, Go, Rust and JavaScript -->
Every language has both clocks. Most of them give the better-known name to the wall clock, and so it ends up in many stopwatches.

| Language | When? | How long? | Trap |
|---|---|---|---|
| C on Linux | `clock_gettime(CLOCK_REALTIME, …)` | `clock_gettime(CLOCK_MONOTONIC, …)` | `gettimeofday` and `time` are wall clocks |
| C++ | `system_clock::now()` | `steady_clock::now()` | `high_resolution_clock` sounds like a stopwatch. In GCC's library it's the wall clock [[23]](#r23) |
| Python | `time.time()`, `datetime.now()` | `time.monotonic()`, `time.perf_counter()` | `datetime.now() - start` is a subtraction on the wall clock |
| Java | `System.currentTimeMillis()`, `Instant.now()` | `System.nanoTime()` | a value of `nanoTime` has a meaning only inside one running Java program |
| Go | `time.Now()` | `time.Since(start)` | one value carries both readings, and some calls drop the second one |
| Rust | `SystemTime::now()` | `Instant::now()` | an `Instant` can't be turned into a date, on purpose |
| JavaScript | `Date.now()` | `performance.now()` | `Date.now()` in a hand-written stopwatch |

Python tells you which clock is which. The last lines of the measurement in [`SM-11`](#sm-11) print it for each function: whether it can be set, and what it calls inside. [[1]](#r1)

Go took another way. There's only `time.Now()`, and its result holds both readings. Subtractions and comparisons use the monotonic one when both sides have it, and everything that prints a date uses the other. [[2]](#r2) Why it was built so is told in [`RC-14`](#rc-14).

<a id="uc-07"></a>
## `UC-07` Time Limits, Steps & Slews
<!-- Using Both Clocks |  | What a wait does when the clock is moved under it -->
A wait has an end, and the end stands on one of the two clocks. If it's the wall clock, Greta decides when the bread comes out.

![The time that each clock has gone on, against the time that really went by. The monotonic clock is a straight line and reaches 4.5 s after 4.5 s. The wall clock falls by 1.3 s after 3 s and reaches 4.5 s only after 5.8 s](./figures/limit.svg)
*Figure 7: The 4.5 s are over when a line reaches the dashed one. The wall clock's line drops by 1.3 s and gets there 1.3 s late. Computed by timeline.py.*

By hand: 3.0 s have gone by, the step takes 1.3 of them away again, so 4.5 − 1.7 = 2.8 s are missing. 3.0 + 2.8 = 5.8 s. The rule: **a wait whose end stands on the wall clock takes its limit minus the step.** With a step of +1.3 s that's 3.2 s. With an hour back, one second becomes 3,601.

If the step is larger than what's still open, a step forward ends the wait at once. It can never end before the step.

This goes for a wait until a moment: "until 05:00:04.500". If a program asks the system to sleep "for 4.5 s", Linux doesn't let a step touch it, whichever clock was named. [[3]](#r3) So the trap is in programs and libraries that turn "for" into "until" by themselves, as Hedwig did.

Does it help to slew instead? The wait no longer jumps, but on Linux it gets a little wrong on **both** clocks, because the speed of the counting is changed for both:

```text
$ python3 step3.py
   500 ppm slower   waiting on wall   in truth 4,502.5 ms
   500 ppm slower   waiting on mono   in truth 4,502.5 ms
             gone after 2,600.0 s
83,333 ppm slower   waiting on wall   in truth 4,909.5 ms
83,333 ppm slower   waiting on mono   in truth 4,909.5 ms
             gone after 15.6 s
```

| The clock is 1,300 ms fast, and is corrected by | Waiting on the wall clock | Waiting on the monotonic clock | Corrected after |
|---|---|---|---|
| a step after 3,000 ms | 5,800 ms | 4,500 ms | at once |
| slewing at 500 ppm | 4,502 ms | 4,502 ms | 2,600 s = 43 minutes |
| slewing at 83,333 ppm | 4,909 ms | 4,909 ms | 15.6 s |

By hand for the last row: the clock runs at 1 − 0.083333 = 0.916667 of its speed, and 4,500 / 0.916667 = 4,909 ms. (The program looks at its clocks every half millisecond, so it prints up to 0.5 more.) If the clock is slow and has to catch up, it's the other way round, and both waits end too early: 4,500 / 1.083333 = 4,154 ms. So "at least 4.5 s" is a promise by the machine's own clock, and not by a perfect watch.

So a monotonic clock is protected from jumps, and not from a change of speed. The manual of Linux says both. [[3]](#r3)

<a id="uc-08"></a>
## `UC-08` Deadlines Between Machines
<!-- Using Both Clocks |  | Send what's left, not when it ends -->
The shop has used up 1,500 of its 4,500 ms when it asks the bank. The bank shall stop working when the shop stops waiting. There are three ways to tell it: the time on the tower, the number of Hedwig's turn, and "in 30 minutes".

![Three rows. The end 05:00:04.500 minus the bank's wall clock 05:00:00.205 gives 4.295 s. The reading 1004.500 minus the bank's counter 89.505 gives 914.995 s. The time left is 3.000 s. Right would be 2.995 s](./figures/handover.svg)
*Figure 8: The message arrives 5 ms after it was sent, when 2.995 s are really left. Only the last row needs nothing from the other machine's clocks. Values from step5.py.*

```text
$ python3 step5.py
end on the wall clock   the bank believes     4,295 ms are left   wrong by    +1,300 ms
reading of the counter  the bank believes   914,995 ms are left   wrong by  +912,000 ms
time left               the bank believes     3,000 ms are left   wrong by        +5 ms
```

- **The end on the wall clock** is wrong by the distance between the two wall clocks, here 1,300 ms. With good clocks that's little. But nobody notices the day on which they aren't good.
- **The reading of the counter** is a number about one machine's start. The bank started 912 s later than the shop, so it believes that it has a quarter of an hour.
- **The time left** is wrong by the way of the message: 5 ms. The bank adds it to its own monotonic clock. It can't know how long the message was on the road, so with clocks of the same speed it ends a little too late. The shop gives up at its own deadline anyway. If the shop's clock is being slewed at `chronyd`'s full speed, its 3,000 ms last 3,000 / 0.916667 = 3,273 ms, and the bank ends 268 ms too early (**calc**).

[gRPC](../../../apis-backend/request-response-styles/grpc/README.md), a widely used way to call other servers, does it like this: a service that got 250 ms passes on the 230 that are left. How long limits should be is the subject of [Timeouts & Deadlines](../../../reliability-performance/resilience-patterns/timeouts-deadlines/README.md).

Sometimes a message isn't delivered at once but waits in a line of messages, a queue, until somebody has time for it. Then the time left gets stale: after a minute in the queue, "3 seconds left" is a lie. There the end on the wall clock is the better form, with the clocks' distance as its price.

What does the kernel really store, so that one of its clocks can jump and the other can't?

# Level 3: Under the hood
Inside the kernel, inside a Go value, and inside three pieces of software that asked the wrong clock.

| Object | Value | Origin |
|---|---|---|
| Kernel | Linux 6.18, names of `struct timekeeper` | [[4]](#r4) |
| Go | 1.27.5, `src/time/time.go` | [[5]](#r5) |
| C++ library | GCC 9.5.0 and 10.1.0, header `condition_variable` | [[6]](#r6)[[7]](#r7) |
| Machine of the measurements | Apple M1 Max, macOS 27.3, low-power mode | |

<a id="sm-09"></a>
## `SM-09` Step, Slew & Sleep in the Kernel
<!-- Inside the Clocks | From the counter to a value in memory | Which number changes when the hand is moved -->
Greta moves the hand, and the sand doesn't notice. In Linux the hand is one number, `offs_real`: what has to be added to the monotonic clock to get the wall clock. (The kernel keeps it a second time with the opposite sign, as `wall_to_monotonic`, and checks before each change that the two agree. [[8]](#r8) What it stores for the time of day are the seconds of the wall clock, `xtime_sec`, and it works out the monotonic clock as `xtime_sec` plus `wall_to_monotonic`. A step moves these two by the same amount in opposite directions, so their sum stays as it was. We draw it the other way round, because that's how the two clocks behave.) A second number, `offs_boot`, holds how long the machine has slept.

Here is the wait of 4.5 s, twice at once: one on each clock. The wall clock is 1.305 s fast at the start.

![Slow motion in eight steps. The step changes only offs_real, from 17000.000 to 16998.700. CLOCK_MONOTONIC reaches 1004.500 after 4.5 s, CLOCK_REALTIME reaches 05:00:04.500 only after 5.8 s. A slew slows both. Two seconds of sleep go into both offsets](./figures/kernel.svg)
*Figure 9: A step changes offs_real, and with it the wall clock, but never the box at the top. Computed by timeline.py.*

```text
$ python3 timeline.py
 truth                                  MONOTONIC  offs_real   REALTIME     BOOTTIME
   0.0  the wait begins                  1000.000  17000.000   05:00:00.000 1000.000
   3.0  just before the step             1003.000  17000.000   05:00:03.000 1003.000
   3.0  the step                         1003.000  16998.700   05:00:01.700 1003.000
   4.5  the wait on MONOTONIC ends       1004.500  16998.700   05:00:03.200 1004.500
   5.8  the wait on REALTIME ends        1005.800  16998.700   05:00:04.500 1005.800
   6.0  slewing begins, -500 ppm         1006.000  16998.700   05:00:04.700 1006.000
  16.0  slewing ends                     1015.995  16998.700   05:00:14.695 1015.995
  18.0  awake again after 2 s of sleep   1015.995  17000.700   05:00:16.695 1017.995
```

Read it from top to bottom:

- **The step** at 3.0 s takes 1.300 from `offs_real` and leaves MONOTONIC and BOOTTIME alone. REALTIME shows 05:00:01.700, a moment that was already there 1.3 s earlier. Every time between 01.700 and 03.000 comes twice.
- **The two waits** end at 4.5 and 5.8 s. That's Hedwig with the glass and Hedwig with the tower: 45 and 58 minutes.
- **The slew** from 6.0 to 16.0 s changes no offset. The counter's speed is lowered by 500 ppm, so in 10 s both clocks lose 10 × 0.0005 = 0.005 s.
- **The sleep** of 2 s: MONOTONIC wakes up with the same reading. The kernel adds the 2 s to `offs_real`, so that the wall clock is right again, and to `offs_boot`, so that a third clock, BOOTTIME, can count them. [[8]](#r8)

We wrote the wall clock as time of day. In the real kernel it's Unix time, so `offs_real` is the Unix time at which the machine started, plus all steps and sleeps since. The times between the events are short to fit the picture: a real time service would need minutes to find the last 5 ms.

**Who wakes the waiting program?** After a step the kernel runs `clock_was_set()`, which tells its timers that the wall clock has changed. [[8]](#r8) Those whose end now lies in the past fire at once. Timers on MONOTONIC don't have to be looked at.

<a id="sm-10"></a>
## `SM-10` Clock Reads Without the Kernel (vDSO)
<!-- Inside the Clocks |  | One multiplication, one addition, and a check that nobody changed the numbers -->
Programs read clocks all the time, so it has to be cheap. On x86-64 Linux puts a page of memory into every program, with the numbers of the clocks in it, and a bit of code that computes the time from them. No call into the kernel is needed. This is the [vDSO](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md).

```text
do {
    do { seq = page.seq } while (seq is odd)           odd: the kernel is writing, wait
    ticks  = read the processor's counter
    ns     = base[clock].ns + ((ticks - page.last) * page.mult >> page.shift)
    sec    = base[clock].sec
} while (page.seq != seq)                              something changed meanwhile, do it again
```

This is the function `do_hres` in short, with the helpers that it calls. [[9]](#r9) Two lines hold the whole subject:

- `base[clock]`: each clock has its own start value in the page. A step rewrites the one of REALTIME. The counter and the multiplication are the same for both.
- `page.mult`: how many nanoseconds a tick is worth, multiplied by 2 to the power of `shift` so that it's a whole number. **A slew changes only `mult`**, and so it reaches both clocks:

```text
$ python3 mult.py
normal  mult 1,398,101   3,000,000 ticks (1 ms) = 999,999 ns
slewed  mult 1,397,402   3,000,000 ticks (1 ms) = 999,499 ns
```

By hand: at 3 GHz a tick is 1/3 ns, and 2²² / 3 = 1,398,101, rounded down. That's why the program prints 999,999 and not 1,000,000. With 500 ppm less, a millisecond has 500 ns less. `CLOCK_MONOTONIC_RAW` has a set of numbers of its own that the time service doesn't touch.

`seq` guards against a mixture. If the kernel changed base and `mult` between two reads of a program, it would get a time that never was. An odd number means that a change is under way.

**When it gets slow.** If the kernel doesn't trust the processor's counter, it marks that in the shared memory, and each read becomes a real call into the kernel. [System Calls](../../../operating-systems-virtualization/processes-scheduling/system-calls/README.md) puts that at 10 to 20 times the price. Nothing in the program changes, only its bill.

<a id="sm-11"></a>
## `SM-11` Price & Smallest Step
<!-- Inside the Clocks |  | What a look at the clock costs, and what is too short to be measured -->
A look at the tower costs Hedwig a few steps to the window. What does it cost a program?

![A metal can, bent wires at its end, soldered to a small green circuit board with resistors](./figures/crystal.jpg)
*Figure 10: Where the ticks come from: a crystal oscillator for 27 MHz with its case opened. The quartz sits in the metal can. Photo: Mister rf, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:KSS_1-577-597-11_case_opened.jpg). Scaled down.*

```text
$ python3 bench.py
one tick = 125/3 ns = 41.7 ns
CLOCK_REALTIME        16.2 ns per read, smallest step 1000 ns
CLOCK_MONOTONIC       20.8 ns per read, smallest step 1000 ns
CLOCK_MONOTONIC_RAW   13.1 ns per read, smallest step   41 ns
CLOCK_UPTIME_RAW      13.1 ns per read, smallest step   41 ns

Python time.time()            46 ns   can be set: True   clock_gettime(CLOCK_REALTIME)
Python time.monotonic()       45 ns   can be set: False  mach_absolute_time()
Python time.perf_counter()    45 ns   can be set: False  mach_absolute_time()
```

Measured on an Apple M1 Max in low-power mode, with the fastest of five rounds. Three things to see:

- **All clocks cost about the same**, between 13 and 21 ns in C. In Python the call itself is the larger part. So the price is no reason to take the wrong one.
- **The smallest step differs.** The counter ticks every 41.7 ns. The first two clocks are handed out in whole microseconds on macOS. Something that's shorter measures as 0 or as 1,000 ns. The way out is to run it a thousand times and divide.
- **Only the wall clock can be set**, says Python, and names the function behind each of its own.

A server that answers 3,000 requests a second and reads a clock twice for each spends 6,000 × 20 ns = 0.12 ms of each second on it, 0.012 % of one core (**calc**).

<a id="sm-12"></a>
## `SM-12` Suspend & Boot Time
<!-- Inside the Clocks |  | The same name counts sleep on one system and not on the other -->
When a laptop is closed, the glass lies on its side. Does the monotonic clock count that time? There are two sensible answers. "How long did my program work?" wants no. "Is the 30-minute login over?" wants yes. So systems offer both, and don't agree on the names.

| Clock | Jumps with a step | Follows a slew | Counts sleep |
|---|---|---|---|
| Linux `CLOCK_REALTIME` | yes | yes | yes |
| Linux `CLOCK_MONOTONIC` | no | yes | **no** |
| Linux `CLOCK_BOOTTIME` | no | yes | yes |
| Linux `CLOCK_MONOTONIC_RAW` | no | no | no |
| macOS `CLOCK_MONOTONIC` | no | | **yes** |
| macOS `CLOCK_MONOTONIC_RAW` | no | no | yes |
| macOS `CLOCK_UPTIME_RAW` | no | no | no |

The Linux rows come from its manual, the macOS rows from the manual page on a Mac with macOS 27.3 (`man clock_gettime`). [[3]](#r3) That page says nothing about the speed of `CLOCK_MONOTONIC`, so the cell is empty. The two bold cells have the same name and opposite answers. And `mach_absolute_time`, which the next table names, is the same clock as `CLOCK_UPTIME_RAW`. So on a Mac the stopwatches of Go, Java, Python, Rust and C++ aren't slewed, while on Linux they are.

What the languages take for "how long?":

| Runtime | On Linux | On macOS | Counts sleep: Linux, macOS |
|---|---|---|---|
| Go 1.27.5 | `CLOCK_MONOTONIC` | `mach_absolute_time` | no, no |
| Java 25, `nanoTime` | `CLOCK_MONOTONIC` | `mach_absolute_time` | no, no |
| Python 3.14, `monotonic` | `CLOCK_MONOTONIC` | `mach_absolute_time` | no, no |
| Rust 1.100, `Instant` | `CLOCK_MONOTONIC` | `CLOCK_UPTIME_RAW` | no, no (not promised) |
| C++, `steady_clock` | `CLOCK_MONOTONIC` (GCC 10.1) | `CLOCK_MONOTONIC_RAW` (LLVM 21.1) | no, **yes** |
| Node 26, `performance.now` | `CLOCK_MONOTONIC` | `mach_continuous_time` | no, **yes** |

All from the source code of these versions. [[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[24]](#r24)[[25]](#r25) On servers this rarely matters, because they don't sleep. It matters on laptops and phones, and on virtual machines that are paused. A pause of the whole machine also has worse effects than a wrong duration, see [Process Pauses](../../failure-models/process-pauses/README.md).

How much has your own computer slept since its start? This program subtracts the two clocks:

```python
# How long has this computer run since its start, and how much of it asleep? Run: python3 asleep.py
import sys, time
if sys.platform == "darwin": all_time, awake = time.CLOCK_MONOTONIC, time.CLOCK_UPTIME_RAW
else: all_time, awake = time.CLOCK_BOOTTIME, time.CLOCK_MONOTONIC
total, up = time.clock_gettime(all_time), time.clock_gettime(awake)
print(f"since the start {total / 3600:.1f} h, awake {up / 3600:.1f} h, asleep {(total - up) / 3600:.1f} h")
```

On a laptop that was started 100 hours ago and spent 60 of them closed, it prints `since the start 100.0 h, awake 40.0 h, asleep 60.0 h`. (Example values.)

<a id="sm-13"></a>
## `SM-13` Go's time.Time in Memory
<!-- Inside the Clocks |  | Both readings in 128 bits, and which calls throw one away -->
Imagine that Hedwig writes both on every slip: "5:00, turn 6". Whoever wants to know when, reads the first number. Whoever wants to know how long, takes the second. That's what Go's `time.Now()` returns. In memory a `time.Time` has two words of 64 bits, `wall` and `ext`, and a pointer to its time zone. [[5]](#r5)

![Two forms of the same value. With both readings: flag 1, 33 bits of seconds since 1885, 30 bits of nanoseconds, and ext with the monotonic reading. After Round(0): flag 0, 33 empty bits, the same nanoseconds, and ext with the seconds since the year 1](./figures/gotime.svg)
*Figure 11: The flag decides what the rest means. To make room for the second reading, the seconds of the date moved from 64 bits into 33. Values from gotime.py.*

Go isn't installed on the machine that made this page. So a Python program builds the two words by the rules in Go's source, for a program that has run for 12.5 s when it's December 23, 2026, 05:00:00.25 UTC:

```text
$ python3 gotime.py
start          wall c2c2f3340ee6b280  ext 00000002e90edd00
               flag 1, 33 bits 4,480,290,000, 30 bits 250,000,000, ext 12,500,000,000
bytes in memory 80 b2 e6 0e 34 f3 c2 c2 00 dd 0e e9 02 00 00 00
start.Round(0) wall 000000000ee6b280  ext 0000000ee2bd4c50
               flag 0, 33 bits 0, 30 bits 250,000,000, ext 63,933,598,800
end.Sub(start)                200 ms
end.Sub(start.Round(0))    -1,100 ms
start == start.Round(0)  False
```

By hand: from January 1, 1885, to that moment 4,480,290,000 seconds went by. That's less than 2³³ = 8,589,934,592, so it fits, until the year 2157. The nanoseconds need 30 bits, because 2³⁰ = 1,073,741,824 is just above a billion. 1 + 33 + 30 = 64. The bytes in memory stand in reverse order, the lowest first, as x86-64 and ARM do it.

The last three lines are the trap. 200 ms went by, and a step of −1,300 ms fell in between:

- With both readings, `end.Sub(start)` is 200 ms. `ext` is subtracted, and the wall clock isn't even looked at.
- After `start.Round(0)` one side has no monotonic reading. Go falls back to the wall clock without a word, and gets −1,100 ms.
- `==` compares all the fields. The same moment with and without its second reading isn't "equal". Use `Equal`.

What drops the second reading: `Round`, `Truncate`, `AddDate`, `In`, `Local`, `UTC`, `Unix` and `UnixNano`, which return plain numbers of the wall clock, and every way out of the program, such as JSON or a database. `Add` keeps it. [[2]](#r2) So a start time that went through `UTC()` or a cache measures on the wall clock. That a trip to another machine drops the reading is a good thing: it would be Hedwig's turn 9 on the other baker's wall.

<a id="rc-14"></a>
## `RC-14` Go, 2015 to 2017
<!-- Real Cases | Three pieces of software and their clock | Why a language repaired its programs instead of its programmers -->
**What people saw.** Go had one function for the time, `time.Now()`, and it read the wall clock only. Whoever measured a duration with it could get a negative one. On October 13, 2015, somebody opened issue 12914 and asked for the monotonic clock. [[15]](#r15)

**What happened inside.** The runtime already used the monotonic clock for its own timers. But the public functions returned only the wall clock's time, and programs subtracted it. Go was first meant for Google's servers, where the clock is never set back while programs run, and leap seconds are spread over hours. Russ Cox, who wrote the design for the change, had hoped in 2011 that clocks would go on getting more reliable, so that the wall clock would do. The design says: "I was wrong." [[16]](#r16)

**How common was it?** The design counted. Among the 16,569 calls of `time.Now()` in a large collection of Go code, 6,982 couldn't be cleared by a simple search. Of these, 100 were drawn at random and read: 68 measured or compared times. So about 0.42 × 0.68 = 29 % of all calls would give a wrong result if the clock was set in between. [[16]](#r16)

| Date | What |
|---|---|
| October 13, 2015 | issue 12914 is opened |
| January 1, 2017 | the leap second stops Go programs at Cloudflare |
| January 26, 2017 | the design has its last version |
| February 3, 2017 | the issue is closed, the code is in |
| August 24, 2017 | Go 1.9 is released |

**What was changed.** Not a second function, as in other languages. The design gives the reason: two functions that agree 99 % of the time invite programmers to take the wrong one, and the mistake stays hidden until a clock is set. A leap second sets the clocks of all servers at the same moment, so all copies of a program fail together, and the spare ones don't help. So `time.Now()` got both readings, and programs that subtract or compare two of its values were right without a change in their code. Whoever subtracts two `UnixNano()` numbers still measures on the wall clock. The issue was closed a month after [Cloudflare's outage](../clock-skew-ntp/README.md), and Go 1.9 brought the change in August. [[15]](#r15)[[17]](#r17)[[26]](#r26)

In the bakery: Hedwig didn't have to learn anything. Somebody printed slips that ask for both numbers.

<a id="rc-15"></a>
## `RC-15` Linux 4.17, 2018
<!-- Real Cases |  | The clock that counted sleep in two test versions -->
**What was tried.** In March 2018 a kernel developer changed `CLOCK_MONOTONIC` so that it counts sleep, like `CLOCK_BOOTTIME`. The reason why it didn't was historical, says the change, and no longer held. [[18]](#r18) A new clock, `CLOCK_MONOTONIC_ACTIVE`, was to stand still during sleep instead. The first two test versions of Linux 4.17, rc1 and rc2, had it. [[19]](#r19)

**What people saw.** They opened their laptops, and things broke. The message of the commit (a recorded change to the code) that took it all back lists the reports: systemd, the program that starts and watches the others, killed services after waking up. systemd's journal called its file damaged. The network was gone after half of the wake-ups. A desktop dimmed the screen and started the screen saver at once. And Rafael Wysocki, the kernel developer who compiled the list, saw a whole system hang while it woke up. [[20]](#r20)

```mermaid
sequenceDiagram
    participant S as A service
    participant D as systemd
    participant C as CLOCK_MONOTONIC
    S->>D: I'm alive
    D->>C: remember the reading
    Note over S,C: the laptop sleeps for 8 hours
    Note over C: 4.17-rc1: jumps<br/>ahead by 8 hours
    D->>C: how long ago was that?
    C-->>D: 8 hours
    D->>S: too long without<br/>a sign: killed
```
*Figure 12: The service slept as well, so it couldn't send a sign. With the old clock only a moment would have gone by. The 8 hours are an example, the rest is from the report.*

**The cause.** Verified in the report for the first point only: systemd demands a sign of life within `WatchdogSec` seconds, measures them with `CLOCK_MONOTONIC`, and relies on sleep not being counted, as the manual says. For the broken network and the hanging machines the report only suspects it. For the journal and the screen saver it names no cause. [[20]](#r20)

**What was changed.** On April 25, 2018, all seven commits were reverted. The third test version no longer had the new clock, and Linux 4.17 came out with the old behavior. [[20]](#r20)[[21]](#r21) It's still so today: whoever wants sleep counted asks for `CLOCK_BOOTTIME`.

In the bakery: somebody gave Hedwig a glass that jumps ahead after a nap. She uses it to see how long her helper has been silent, and sends him away, although he has slept no longer than she has.

<a id="rc-16"></a>
## `RC-16` C++ Waits Before GCC 10
<!-- Real Cases |  | One second becomes an hour, inside a library that asked the right clock first -->
**What goes wrong.** This case is read from the library's code. We didn't run it, and we have no report of an outage that it caused. A C++ program waits with `wait_for(lock, 1s)`: one second at most. Somebody sets the clock back by an hour, and the wait takes an hour and a second.

| Really gone by | Monotonic clock | Wall clock | The program |
|---|---|---|---|
| 0 s | 1000.0 | 05:00:00.0 | end: 1001.0. Moved over to the wall clock: 05:00:01.0. Goes to sleep |
| 0.4 s | 1000.4 | 05:00:00.4, then 04:00:00.4 | asleep. Somebody sets the clock back by an hour |
| 1.0 s | 1001.0 | 04:00:01.0 | should wake up now, and sleeps on |
| 3,601 s | 4601.0 | 05:00:01.0 | wakes up, an hour late |

**What happened inside.** The library did ask the right clock. It's the second step that spoils it. This is the heart of it in GCC 9.5, slightly shortened: [[6]](#r6)

```cpp
// wait_for: the end stands on the monotonic clock (steady_clock) ...
return wait_until(lock, steady_clock::now() + reltime);

// ... wait_until: but the wait below only knows the wall clock (__clock_t = system_clock)
const auto delta   = atime - steady_clock::now();
const auto s_atime = __clock_t::now() + delta;
if (__wait_until_impl(lock, s_atime) == cv_status::no_timeout) return cv_status::no_timeout;
if (steady_clock::now() < atime) return cv_status::no_timeout;      // woken too early
return cv_status::timeout;
```

**The cause** is the line that computes `s_atime`: the end is moved over to the wall clock before the program goes to sleep. The check after waking up catches the clock that was set *forward*: the program notices that it's too early, and callers that wait in a loop go on waiting. Nothing catches the clock that was set *back*, because the program is asleep. Nobody looks at a clock while asleep.

**What was changed.** Linux's C library, glibc, could wait on the monotonic clock before, but the clock had to be fixed when the waiting object was created, and a C++ program may wait on the same object with either clock. In 2019 version 2.30 brought `pthread_cond_clockwait`, which takes the clock at each wait. [[22]](#r22) GCC 10 uses it where it exists, and `__clock_t` became `steady_clock` there. [[7]](#r7) The message of that change, from September 2019, names both faults: waits that end too early, and waits that may take much longer, if the system's clock is changed at the wrong moment. [[27]](#r27) With an older glibc the old way stays, also in GCC 10.

In the bakery: Hedwig looks at the glass, works out what the tower will show at the end, asks to be woken at that time, and lies down.

# Build your own
A tower clock, an hourglass and Greta, in five short programs. You need Python 3.9 or later. Your computer's own clock is never touched: the clock that jumps is one that the program invents. Make a folder, save each program there under the name in its `$` line, open a terminal, go to the folder with `cd`, and type what stands after the `$`.

<a id="by-17"></a>
## `BY-17` Two Clocks from One Counter
<!-- Build Your Own | Five steps | From black loaves to a time limit for the bank -->
**Step 1: the tower.** `truth` is a perfect watch that nobody in the village has. The wall clock is a counter plus a base, and the keeper can change the base.

```python
# Step 1: one counter, and a tower clock that a keeper can set. All times in ms, a minute of the bakery is 100.
class Machine:
    def __init__(self, wall=0, mono=0):
        self.truth = 0.0                  # what an outsider with a perfect watch would say
        self.count = float(mono)          # the counter. Nobody can set it
        self.base = wall - mono           # what has to be added to get the time of day
        self.speed = 1.0
    def run(self, ms):                    # time goes by
        self.truth += ms
        self.count += ms * self.speed
    def wall(self): return self.count + self.base
    def step(self, ms): self.base += ms   # the keeper turns the hand

def wait(m, clock, limit, events=()):     # wait until `clock` has gone on by `limit`
    events, start, begin = dict(events), m.truth, clock()
    end = begin + limit
    while clock() < end - 1e-6:
        m.run(0.5)
        due = events.pop(m.truth - start, None)
        if due: due()
    return m.truth - start, clock() - begin

if __name__ == "__main__":
    for turn in (0, -1300, +1300):
        m = Machine()
        true, shown = wait(m, m.wall, 4500, {3000: lambda: m.step(turn)})
        print(f"hand turned by {turn:+6,} ms   the tower says {shown:6,.0f} ms   in truth {true:6,.0f} ms")
```

```text
$ python3 step1.py
hand turned by     +0 ms   the tower says  4,500 ms   in truth  4,500 ms
hand turned by -1,300 ms   the tower says  4,500 ms   in truth  5,800 ms
hand turned by +1,300 ms   the tower says  4,500 ms   in truth  3,200 ms
```

The tower says 4,500 each time. It has no idea.

**Step 2: the hourglass.** One line: read the counter and leave out the base.

```python
# Step 2: the hourglass. The same counter, read without the base that the keeper can change.
from step1 import Machine as Tower, wait

class Machine(Tower):
    def mono(self): return self.count

if __name__ == "__main__":
    for turn in (0, -1300, +1300):
        for name in ("wall", "mono"):
            m = Machine()
            true, _ = wait(m, getattr(m, name), 4500, {3000: lambda: m.step(turn)})
            print(f"hand turned by {turn:+6,} ms   waiting on {name}   in truth {true:6,.0f} ms")
    m = Machine()                         # a payment that takes 200 ms, and the step falls into it
    w, g = m.wall(), m.mono()
    m.run(120); m.step(-1300); m.run(80)
    print(f"\npayment of 200 ms   wall says {m.wall() - w:,.0f} ms   mono says {m.mono() - g:,.0f} ms")
    assert m.mono() - g == 200
```

```text
$ python3 step2.py
hand turned by     +0 ms   waiting on wall   in truth  4,500 ms
hand turned by     +0 ms   waiting on mono   in truth  4,500 ms
hand turned by -1,300 ms   waiting on wall   in truth  5,800 ms
hand turned by -1,300 ms   waiting on mono   in truth  4,500 ms
hand turned by +1,300 ms   waiting on wall   in truth  3,200 ms
hand turned by +1,300 ms   waiting on mono   in truth  4,500 ms

payment of 200 ms   wall says -1,100 ms   mono says 200 ms
```

All three waits on `mono` take 4,500 ms. The payment at the end is the case with the negative duration.

**Step 3: slew instead of step.** Look at the pairs: here `mono` is as wrong as `wall`.

```python
# Step 3: the gentle way. The clock runs slower until 1,300 ms are gone. Both clocks hang on the same counter.
from step2 import Machine, wait

if __name__ == "__main__":
    for ppm in (500, 83_333):             # the fastest that ntpd and chronyd go
        for name in ("wall", "mono"):
            m = Machine()
            m.speed = 1 - ppm / 1e6
            true, _ = wait(m, getattr(m, name), 4500)
            print(f"{ppm:6,} ppm slower   waiting on {name}   in truth {true:7,.1f} ms")
        print(f"             gone after {1300 / ppm * 1000:,.1f} s")
```

```text
$ python3 step3.py
   500 ppm slower   waiting on wall   in truth 4,502.5 ms
   500 ppm slower   waiting on mono   in truth 4,502.5 ms
             gone after 2,600.0 s
83,333 ppm slower   waiting on wall   in truth 4,909.5 ms
83,333 ppm slower   waiting on mono   in truth 4,909.5 ms
             gone after 15.6 s
```

**Step 4: the nap.** While the machine sleeps, the truth goes on and the counter doesn't.

```python
# Step 4: the glass lies on its side. The machine sleeps for 2,000 ms, and so does its counter.
from step2 import Machine as Awake, wait

class Machine(Awake):
    slept = 0
    def sleep(self, ms):
        self.truth += ms                  # the world goes on, the counter doesn't
        self.slept += ms
        self.base += ms                   # on waking up, the time of day is put right
    def boot(self): return self.count + self.slept

if __name__ == "__main__":
    for name in ("wall", "mono", "boot"):
        m = Machine()
        true, _ = wait(m, getattr(m, name), 4500, {3000: lambda: m.sleep(2000)})
        print(f"asleep for 2,000 ms   waiting on {name}   in truth {true:6,.0f} ms")
```

```text
$ python3 step4.py
asleep for 2,000 ms   waiting on wall   in truth  5,000 ms
asleep for 2,000 ms   waiting on mono   in truth  6,500 ms
asleep for 2,000 ms   waiting on boot   in truth  5,000 ms
```

The wait on `mono` is 2,000 ms too long. The other two are over at 4,500, but the machine only wakes up at 5,000, so nobody can act earlier. For a login that's what you want. For "how long did my program compute?" `mono` is right.

**Step 5: over to the bank.** Three ways to hand over a time limit. (Each step uses the files before it, so all five have to lie in the same folder.)

```python
# Step 5: a time limit goes to a second machine, in three forms. 1,500 of 4,500 ms are used up.
from step4 import Machine

ROAD = 5                                  # ms on the way
shop = Machine(wall=18_000_000, mono=1_000_000)       # started 1,000 s ago, wall clock 1,300 ms fast
bank = Machine(wall=18_000_000 - 1300, mono=88_000)   # started 88 s ago, wall clock right

wall_end, mono_end = shop.wall() + 4500, shop.mono() + 4500
shop.run(1500); bank.run(1500)
left = mono_end - shop.mono()
shop.run(ROAD); bank.run(ROAD)            # the message travels

right = mono_end - shop.mono()
for form, believes in (("end on the wall clock", wall_end - bank.wall()),
                       ("reading of the counter", mono_end - bank.mono()),
                       ("time left", left)):
    print(f"{form:23s} the bank believes {believes:9,.0f} ms are left   wrong by {believes - right:+9,.0f} ms")
assert left - right == ROAD
```

```text
$ python3 step5.py
end on the wall clock   the bank believes     4,295 ms are left   wrong by    +1,300 ms
reading of the counter  the bank believes   914,995 ms are left   wrong by  +912,000 ms
time left               the bank believes     3,000 ms are left   wrong by        +5 ms
```

What the three lines mean stands in [`UC-08`](#uc-08).

<a id="by-18"></a>
## `BY-18` Break It
<!-- Build Your Own |  | A login for half an hour that lives for 40 days -->
Somebody has read that monotonic clocks are the safe ones, and stores the end of each login as a monotonic reading in a file. Then the machine is started anew.

```python
# Break it: a login that ends after 30 minutes is kept in a file, with its end as a reading of the counter.
import json, os, tempfile
from step4 import Machine

DAY, LIMIT = 86_400_000, 30 * 60_000
folder = tempfile.TemporaryDirectory()
path = os.path.join(folder.name, "login.json")

def left(form, m): return json.load(open(path))[form] - getattr(m, form)()

for old, new in ((40 * DAY, 60_000), (60_000, 40 * DAY)):
    m = Machine(wall=100 * DAY, mono=old)
    json.dump({"mono": m.mono() + LIMIT, "wall": m.wall() + LIMIT}, open(path, "w"))
    m = Machine(wall=m.wall() + 60_000, mono=new)         # a minute later another start, or another machine
    print(f"counter was at {old / DAY:7.4f} days, is at {new / DAY:7.4f}:  "
          f"login lives {left('mono', m) / 60_000:10,.0f} min by mono, {left('wall', m) / 60_000:3,.0f} min by wall")
```

```text
$ python3 break1.py
counter was at 40.0000 days, is at  0.0007:  login lives     57,629 min by mono,  29 min by wall
counter was at  0.0007 days, is at 40.0000:  login lives    -57,569 min by mono,  29 min by wall
```

By hand: the old counter stood at 40 days = 57,600 minutes. The end is 57,630. The new counter is at 1, so 57,629 minutes are missing, 40 days. A stolen login of that machine works for more than a month. The other way round, on a machine that has run for longer, everybody is logged out at once. That one you'd notice.

**A reading of the monotonic clock never goes into a file, a database or a message.** The date does, or the time left.

<a id="by-19"></a>
## `BY-19` Exercises
<!-- Build Your Own |  | Four questions, from a sum to an alarm -->
**1. An hour.** A program waits for one second on the wall clock. After 400 ms somebody sets the clock back by an hour, or forward by an hour. How long does each wait take?

<details><summary>Answer</summary>

```python
# Exercise 1: a wait of one second on the wall clock, and somebody corrects the clock by an hour after 400 ms.
from step2 import Machine, wait
HOUR = 3_600_000
for turn in (-HOUR, +HOUR):
    m = Machine()
    true, _ = wait(m, m.wall, 1000, {400: lambda: m.step(turn)})
    print(f"hand turned by {turn:+10,} ms   the wait takes {true:9,.0f} ms")
```

```text
$ python3 ex1.py
hand turned by -3,600,000 ms   the wait takes 3,601,000 ms
hand turned by +3,600,000 ms   the wait takes       400 ms
```

Limit minus step: 1,000 + 3,600,000 ms. Forward it would be negative, so the wait ends at the moment of the step, after 400 ms.

</details>

**2. Never below zero.** A colleague repairs the stopwatch with `max(0, end - start)`. Which steps does that catch?

<details><summary>Answer</summary>

```python
# Exercise 2: "a negative duration becomes 0". Is that a cure?
from step2 import Machine
for turn in (-1300, -100, +1300):
    m = Machine(); start = m.wall()
    m.run(120); m.step(turn); m.run(80)
    d = m.wall() - start
    print(f"hand turned by {turn:+6,} ms   raw {d:+6,.0f} ms   after max(0, d) {max(0, d):5,.0f} ms   truth 200 ms")
```

```text
$ python3 ex2.py
hand turned by -1,300 ms   raw -1,100 ms   after max(0, d)     0 ms   truth 200 ms
hand turned by   -100 ms   raw   +100 ms   after max(0, d)   100 ms   truth 200 ms
hand turned by +1,300 ms   raw +1,500 ms   after max(0, d) 1,500 ms   truth 200 ms
```

None of them is right. The first is at least suspicious. The second and third look like ordinary durations. The cure is the other clock.

</details>

**3. An alarm for Greta.** Write a program that notices when somebody sets the clock, without asking another machine.

<details><summary>Answer</summary>

The distance between the two clocks changes only if the base changes. So look at it once a second:

```python
# Exercise 3: notice that somebody set the clock, without asking anybody. Look at wall - mono once a second.
from step4 import Machine
m = Machine(wall=18_000_000)
plan = {3: ("step", -1300), 6: ("step", 40), 8: ("sleep", 2000)}
last = m.wall() - m.mono()
for second in range(1, 11):
    if second in plan: getattr(m, plan[second][0])(plan[second][1])
    m.run(1000)
    now = m.wall() - m.mono()
    if abs(now - last) > 1: print(f"second {second:2d}: wall - mono moved by {now - last:+7,.0f} ms")
    last = now
```

```text
$ python3 ex3.py
second  3: wall - mono moved by  -1,300 ms
second  6: wall - mono moved by     +40 ms
second  8: wall - mono moved by  +2,000 ms
```

The sleep in second 8 shows up too, as if the clock had been set forward. To tell them apart on Linux, look at `CLOCK_REALTIME` minus `CLOCK_BOOTTIME`: sleep doesn't change that. A slew never shows up on Linux, because it reaches both.

</details>

**4. Which clock?** (a) The time on a chat message. (b) "Try again in 30 seconds." (c) An hourly backup. (d) A certificate that's valid until March 1. (e) The time a function needs. (f) A permission to work on a file, given to another machine for 10 seconds.

<details><summary>Answer</summary>

(a) Wall. (b) Monotonic. (c) Wall if it shall run at the full hour, monotonic if only the distance counts. (d) Wall: it's a date. (e) Monotonic. (f) Monotonic on each side, and only the 10 seconds travel. The holder counts its 10 seconds from the moment it sent the request, not from the answer, and stops a little earlier still, because the two clocks may run at different speeds. This is called a lease, see [Leases](../../coordination-services/leases/README.md).

</details>

The page's other programs: `timeline.py` prints the slow motion, `gotime.py` the bytes of Go's value, `mult.py` the kernel's multiplication, `bench.py` measures the clocks (its first part needs a Mac, `clocks.c` next to it and Apple's command line tools, and is left out without them), and `asleep.py` shows how long your computer has slept.

# Reference
For looking things up.

<a id="rf-20"></a>
## `RF-20` What People Get Wrong
<!-- Reference | To look up | Eight sentences that sound right -->
| People say | It's like this |
|---|---|
| "End minus start is the duration" | Only on the monotonic clock. With a step of −1,300 ms, 200 ms became −1,100 |
| "Our clocks are synchronized, so it can't happen" | Synchronizing is what sets them |
| "The monotonic clock is exact" | It never jumps back. While the clock is slewed, Linux's runs up to 8 % too slow or too fast |
| "Monotonic is always the safe choice" | Not across a restart, not on another machine, and not if sleep has to count |
| "`CLOCK_MONOTONIC` is the same everywhere" | It counts sleep on macOS and doesn't on Linux |
| "Daylight saving time makes my time limit an hour longer" | Unix time doesn't know time zones. It happens to programs that subtract local times |
| "Negative durations are set to 0, so we're safe" | A step forward, or a small one back, gives a wrong number that looks right |
| "In Go I don't have to think about it" | Until a value goes through `UTC()`, `UnixNano()` or JSON |

<a id="rf-21"></a>
## `RF-21` Glossary
<!-- Reference |  | The words of this page, with their picture -->
| Word | Meaning | In the village |
|---|---|---|
| BOOTTIME | Linux's monotonic clock that counts sleep | a glass that nobody can tip over |
| Deadline | the end of a time limit, as a moment | out at turn 9 |
| Monotonic clock | only goes up, can't be set, has a meaning on one machine since its start | the hourglass and the chalk marks |
| `offs_real` | what Linux adds to the monotonic clock to get the wall clock | the position of the hand |
| Slew | correct a clock by its speed. On Linux it reaches both clocks | a shorter pendulum |
| Step | set the clock at once. Reaches only the wall clock | Greta moves the hand |
| Time left | the form in which a time limit travels | "in 30 minutes" |
| Unix time | seconds since the start of 1970, without time zones | |
| vDSO | code and numbers that Linux puts into each program, so that it can read clocks without calling the kernel | a window with a view of the tower |
| Wall clock | date and time of day, can be set | the tower |

<a id="rf-22"></a>
## `RF-22` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.14 documentation, `time` [link](https://docs.python.org/3.14/library/time.html) | `read` |
| <a id="r2"></a>2 | Go 1.27.5, package `time`, "Monotonic Clocks" [link](https://pkg.go.dev/time@go1.27.5) | `read` |
| <a id="r3"></a>3 | Linux manual, clock_gettime(2) [link](https://man7.org/linux/man-pages/man2/clock_gettime.2.html) | `read` |
| <a id="r4"></a>4 | Linux 6.18, `include/linux/timekeeper_internal.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/timekeeper_internal.h) | `read` |
| <a id="r5"></a>5 | Go 1.27.5, `src/time/time.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/time/time.go) | `read` |
| <a id="r6"></a>6 | GCC 9.5.0, libstdc++, `condition_variable` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-9.5.0/libstdc%2B%2B-v3/include/std/condition_variable) | `read` |
| <a id="r7"></a>7 | GCC 10.1.0, libstdc++, `condition_variable` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-10.1.0/libstdc%2B%2B-v3/include/std/condition_variable) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `kernel/time/timekeeping.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/kernel/time/timekeeping.c) | `read` |
| <a id="r9"></a>9 | Linux 6.18, `lib/vdso/gettimeofday.c` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/lib/vdso/gettimeofday.c) | `read` |
| <a id="r10"></a>10 | Go 1.27.5, `src/runtime/sys_linux_amd64.s` and `sys_darwin_arm64.s` [link](https://raw.githubusercontent.com/golang/go/go1.27.5/src/runtime/sys_darwin_arm64.s) | `read` |
| <a id="r11"></a>11 | OpenJDK 25, `os_posix.cpp` and `os_bsd.cpp` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-25%2B36/src/hotspot/os/bsd/os_bsd.cpp) | `read` |
| <a id="r12"></a>12 | CPython 3.14.11, `Python/pytime.c` [link](https://raw.githubusercontent.com/python/cpython/v3.14.11/Python/pytime.c) | `read` |
| <a id="r13"></a>13 | Rust 1.100.1, `library/std/src/sys/time/unix.rs` [link](https://raw.githubusercontent.com/rust-lang/rust/1.100.1/library/std/src/sys/time/unix.rs) | `read` |
| <a id="r14"></a>14 | Node 26.15.1, `deps/uv/src/unix/darwin.c` [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/deps/uv/src/unix/darwin.c) | `read` |
| <a id="r15"></a>15 | Go issue 12914, "time: use monotonic clock to measure elapsed time" [link](https://api.github.com/repos/golang/go/issues/12914) | `read` |
| <a id="r16"></a>16 | Russ Cox, "Proposal: Monotonic Elapsed Time Measurements in Go", January 26, 2017 [link](https://raw.githubusercontent.com/golang/proposal/83ee2aaf9fdcc1a1cf4bb4d20216fc979635cf04/design/12914-monotonic.md) | `read` |
| <a id="r17"></a>17 | Go 1.9 release notes, at the tag go1.9 [link](https://raw.githubusercontent.com/golang/go/go1.9/doc/go1.9.html) | `read` |
| <a id="r18"></a>18 | Thomas Gleixner, Linux commit d6ed449afdb3, March 1, 2018 [link](https://github.com/torvalds/linux/commit/d6ed449afdb38f89a7b38ec50e367559e1b8f71f.patch) | `read` |
| <a id="r19"></a>19 | Linux 4.17-rc1, `include/uapi/linux/time.h` [link](https://raw.githubusercontent.com/torvalds/linux/v4.17-rc1/include/uapi/linux/time.h) | `read` |
| <a id="r20"></a>20 | Thomas Gleixner, Linux commit a3ed0e4393d6, "Revert: Unify CLOCK_MONOTONIC and CLOCK_BOOTTIME", April 25, 2018 [link](https://github.com/torvalds/linux/commit/a3ed0e4393d6885b4af7ce84b437dc696490a530.patch) | `read` |
| <a id="r21"></a>21 | Linux 4.17, `include/uapi/linux/time.h` [link](https://raw.githubusercontent.com/torvalds/linux/v4.17/include/uapi/linux/time.h) | `read` |
| <a id="r22"></a>22 | glibc 2.30 announcement, 2019 [link](https://sourceware.org/legacy-ml/libc-announce/2019/msg00001.html) | `read` |
| <a id="r23"></a>23 | GCC 10.1.0, libstdc++, `include/std/chrono` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-10.1.0/libstdc%2B%2B-v3/include/std/chrono) | `read` |
| <a id="r24"></a>24 | GCC 10.1.0, libstdc++, `src/c++11/chrono.cc` [link](https://raw.githubusercontent.com/gcc-mirror/gcc/releases/gcc-10.1.0/libstdc%2B%2B-v3/src/c%2B%2B11/chrono.cc) | `read` |
| <a id="r25"></a>25 | LLVM 21.1.0, libc++, `src/chrono.cpp` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/src/chrono.cpp) | `read` |
| <a id="r26"></a>26 | Go website, `internal/history/release.go`, the list behind the Release History [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/internal/history/release.go) | `read` |
| <a id="r27"></a>27 | Mike Crowe, GCC commit ad4d1d21ad5c, "PR libstdc++/41861 Add full steady_clock support to condition_variable", September 4, 2019 [link](https://github.com/gcc-mirror/gcc/commit/ad4d1d21ad5c515ba90355d13b14cbb74262edd2.patch) | `read` |
