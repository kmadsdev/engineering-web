<!-- HP-05.101 | deep | L -->
# Thread Pool Pattern
`HP-05.101` [Low-Level Design](../../README.md) › Concurrency & Multithreading › Concurrency Patterns · about 74 minutes

A thread pool is a small, fixed crew of workers inside a program. Jobs come in, wait in line if they must, and the next free worker takes one. Nearly every web server, database and phone app has several of them. After this page you can explain at dinner why eighty people are the right number for an office with eight booths, say what a pool does with the job that doesn't fit, build one yourself that passes a test in 72 settings, and recognize the pool that has stopped without any error.

**Needs**: nothing for Level 1. For Level 2, [Condition Variables](../../synchronization-primitives/condition-variables/README.md) help. **Leads to**: [Producer-Consumer Pattern](../producer-consumer-pattern/README.md), [Virtual Threads & Coroutines](../../execution-models/virtual-threads-coroutines/README.md), [Bulkheads](../../../reliability-performance/resilience-patterns/bulkheads/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 12 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Eight Clerks on Hold</a></td><td>Why an office can be fully busy while nearly nobody works</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">A Tray for a Hundred</a></td><td>Why number 109 can be served before number 9, and why number 181 gets a no</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Everybody Calls the Office</a></td><td>How eight people who all do their job can bring an office to a standstill</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Thread Pool</a></td><td>The same office inside a computer, and the eight words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 22 minutes</td></tr>
    <!-- One Worker -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>One Worker</h3>
    <h8>Take, run, repeat</h8></td>
    <td nowrap><code>OW-05</code></td><td><a href="#ow-05">Worker Loop</a></td><td>What a thread of a pool does all day</td></tr>
    <tr><td nowrap><code>OW-06</code></td><td><a href="#ow-06">Thread per Task</a></td><td>Why the crew stays, although a new thread is nearly free</td></tr>
    <tr><td nowrap><code>OW-07</code></td><td><a href="#ow-07">execute & submit</a></td><td>How to hand over a task, and why one of the two ways hides its errors</td></tr>
    <!-- How Many -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>How Many</h3>
    <h8>From one booth to eighty clerks</h8></td>
    <td nowrap><code>HM-08</code></td><td><a href="#hm-08">Pool Size Formula</a></td><td>How to get from cores and waiting time to a number of threads</td></tr>
    <tr><td nowrap><code>HM-09</code></td><td><a href="#hm-09">CPU Pools & I/O Pools</a></td><td>Why work that computes and work that waits don't belong in the same pool</td></tr>
    <tr><td nowrap><code>HM-10</code></td><td><a href="#hm-10">What Stands Behind the Pool</a></td><td>When eighty threads are too many, although the cores want them</td></tr>
    <!-- When All Are Busy -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>When All Are Busy</h3>
    <h8>The three rules on the wall</h8></td>
    <td nowrap><code>FU-11</code></td><td><a href="#fu-11">corePoolSize & maximumPoolSize</a></td><td>Why a pool with a maximum of 80 can work with 8 threads all day</td></tr>
    <tr><td nowrap><code>FU-12</code></td><td><a href="#fu-12">Rejection Policies</a></td><td>Four ways to say no, and which of them lies</td></tr>
    <tr><td nowrap><code>FU-13</code></td><td><a href="#fu-13">Tasks Nobody Waits For</a></td><td>How a pool can work at full speed and be of no use to anybody</td></tr>
    <!-- Starting and Ending -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Starting and Ending</h3>
    <h8>At six in the evening</h8></td>
    <td nowrap><code>GO-14</code></td><td><a href="#go-14">Shutdown</a></td><td>What happens to work in hand, work in the tray and work at the door</td></tr>
    <tr><td nowrap><code>GO-15</code></td><td><a href="#go-15">Default Pools</a></td><td>Which numbers you get when you choose none, and who shares them with you</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 27 minutes</td></tr>
    <!-- Inside the Pool -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Inside the Pool</h3>
    <h8>Wednesday, step by step</h8></td>
    <td nowrap><code>SM-16</code></td><td><a href="#sm-16">Task 109 in Slow Motion</a></td><td>How Zdenka's task gets a thread 50 ms before Wendelin's</td></tr>
    <tr><td nowrap><code>SM-17</code></td><td><a href="#sm-17">ctl: State & Count in One Word</a></td><td>How a pool counts its threads and closes its door in the same step</td></tr>
    <tr><td nowrap><code>SM-18</code></td><td><a href="#sm-18">144 Small Settings</a></td><td>What Java answers when you ask it every small case</td></tr>
    <!-- Measured -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Measured</h3>
    <h8>The formula meets a machine</h8></td>
    <td nowrap><code>MT-19</code></td><td><a href="#mt-19">1 to 400 Threads</a></td><td>What eighty threads do on a computer that hasn't read the formula</td></tr>
    <tr><td nowrap><code>MT-20</code></td><td><a href="#mt-20">What a Thread Costs</a></td><td>What you really save when you keep a thread, and what one costs that only waits</td></tr>
    <!-- Getting Stuck -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Getting Stuck</h3>
    <h8>Thursday, step by step</h8></td>
    <td nowrap><code>ST-21</code></td><td><a href="#st-21">Thread Starvation Deadlock</a></td><td>Why eight threads hang and nine don't</td></tr>
    <tr><td nowrap><code>ST-22</code></td><td><a href="#st-22">A Stuck Pool in a Thread Dump</a></td><td>How to recognize Thursday from the outside, with a tool that every JDK has</td></tr>
    <tr><td nowrap><code>ST-23</code></td><td><a href="#st-23">Five Ways Out</a></td><td>Which cure fits which office, and where each of them loses</td></tr>
    <!-- What Goes Wrong Quietly -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>What Goes Wrong Quietly</h3>
    <h8>Lost, left behind, unseen</h8></td>
    <td nowrap><code>LB-24</code></td><td><a href="#lb-24">Errors That Vanish</a></td><td>Why a job can fail every night and nobody knows</td></tr>
    <tr><td nowrap><code>LB-25</code></td><td><a href="#lb-25">What a Task Leaves Behind</a></td><td>How the next customer finds Zdenka's name on the desk</td></tr>
    <tr><td nowrap><code>LB-26</code></td><td><a href="#lb-26">Numbers to Watch</a></td><td>Five numbers that tell a busy pool from a stuck one</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What it cost others</h8></td>
    <td nowrap><code>RC-27</code></td><td><a href="#rc-27">Oracle: 2,048 Connections, Then 96</a></td><td>How a program got 50 times faster because somebody took workers away</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">Woowa Brothers: Each Needs Two (2020)</a></td><td>How sixteen threads and ten connections stopped a message service</td></tr>
    <tr><td nowrap><code>RC-29</code></td><td><a href="#rc-29">Java in a Container: How Many Cores?</a></td><td>How the same program counted 1, 32 and 2 processors on the same computer</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 11 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one clerk to an office</h8></td>
    <td nowrap><code>BY-30</code></td><td><a href="#by-30">Pool in Five Steps</a></td><td>Queue, limit, tickets, and the call to the own office</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Test Against a Plain List</a></td><td>How to test a program with threads without hoping for luck</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Break It</a></td><td>Four accidents to cause on purpose</td></tr>
    <tr><td nowrap><code>BY-33</code></td><td><a href="#by-33">Exercises</a></td><td>From a sum to a clerk who helps</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-34</code></td><td><a href="#rf-34">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Formulas & Glossary</a></td><td>The sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-36</code></td><td><a href="#rf-36">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An office with eight quiet booths, eight clerks, and a lot of music on the line. No computer needed.

<a id="id-01"></a>
## `ID-01` Eight Clerks on Hold
<!-- The Idea | A scene | Why an office can be fully busy while nearly nobody works -->
Leocadia runs an office that does one thing: it gets people an appointment with the authorities. A customer leaves a file. A clerk goes into one of the eight quiet booths, dials, and explains the case. That takes five minutes, and it takes a booth, because nobody can explain anything in a noisy room. Then comes the music. "All our lines are busy, please hold." It plays for forty-five minutes, until a voice names a date. A clerk can listen to music anywhere, on the bench in the corridor too, but the receiver has to stay at that clerk's ear.

![A low brick shelter with seven narrow booths side by side. In the first hangs a blue telephone, the others are empty](./figures/booths.jpg)
*Figure 1: Seven booths, and nobody in them. This row stands opposite the prison in Broome, Australia, and only one booth still had its telephone in 2019. In Leocadia's office all eight work, and they're just as empty. Photo: Bahnfrend, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Telephone_booths,_Broome,_2019_%2801%29.jpg). Scaled down.*

On Monday at a quarter past eight Leocadia comes in. A hundred files lie in the tray. Eight clerks sit on the bench, a receiver at their ear, and look at the ceiling. All eight booths are empty.

"We need faster clerks!" she says.

![Eight empty booths in a row. Below them eight clerks sit with a receiver and listen to music. Leocadia stands beside a tray with files and asks for faster clerks](./figures/monday.svg)
*Figure 2: Everybody is busy, and nothing is being done. The clerks aren't slow. They're waiting.*

Let's see what faster clerks would do. Each file takes 5 minutes of talking and 45 of music, 50 in all. Eight clerks do eight files at a time, so a hundred files need thirteen rounds: 13 × 50 = 650 minutes, nearly eleven hours. If every clerk talked twice as fast, a file would take 47.5 minutes, and the pile would be gone after ten hours and a quarter. Half an hour saved, and everybody is hoarse.

What's missing is **more ears for the music**. Somebody who talks for 5 minutes out of 50 needs a booth for a tenth of the time. So ten clerks can share one booth, and eighty can share eight.

![Three bars. With 8 clerks a hundred files take 650 minutes, with 80 clerks 110, and with 300 clerks also 110](./figures/hundred.svg)
*Figure 3: Ten times as many clerks finish the same pile in a sixth of the time. Another 220 change nothing. Computed by office.py.*

With eighty clerks the hundred files are done in under two hours. And with three hundred? Also in under two hours. The booths are never empty now, and whoever has no booth stands in the corridor with a file in hand. From here on another clerk is only one more person in the corridor.

<a id="id-02"></a>
## `ID-02` A Tray for a Hundred
<!-- The Idea |  | Why number 109 can be served before number 9, and why number 181 gets a no -->
Leocadia is thrifty. Her eight clerks come every morning. Seventy-two helpers sit in the café across the street, and they're paid from the moment they're called. The tray holds a hundred files. So she writes three rules on the wall:

1. A file comes: one of the eight takes it.
2. All eight have one: the file goes into the tray.
3. The tray is full: call a helper. Only then, because helpers cost money.

It sounds sensible. On Wednesday at eight o'clock 181 people stand at the door.

![Four pictures. Wendelin is number 9 and his file goes into the tray. The tray fills up to a hundred. Zdenka is number 109, the tray is full, a helper is called and takes her file at once. Florian is number 181, and Ismet tells him no](./figures/wednesday.svg)
*Figure 4: One rule at a time, each one sensible. Together they serve the last ones first.*

The first eight files are taken at once. Wendelin is number 9, and his file goes into the tray, and the next ninety-nine line up behind it. Zdenka is number 109. The tray is full, so a helper is called from the café. And the helper takes the file that caused the call: Zdenka's. Her clerk is in a booth at five past eight. Wendelin's file is taken out at ten to nine, when the first of the eight clerks has finished. He came a hundred places before her, and he gets his date 45 minutes later.

When Florian comes, as number 181, all eighty have a file and a hundred lie in the tray. Ismet, one of the eight, shakes his head. "Sorry. Not today."

"Can't you get a second tray?" asks Florian.

They could. If this were one bad morning, it would even help. But eighty clerks and eight booths finish 96 files an hour, and not one more. If 120 come every hour, then 24 more lie there after each hour, in however many trays. A bigger tray finishes nothing. It turns a no at the door into a no in the evening, and all day long Florian believes that somebody is at work on his file. The quick no is unfriendly, and it's true. He can try the office next door.

**What helps Wendelin** is a different rule: call all eighty right away, and use the tray only when all of them have a file.

![Two pictures. All eighty clerks are called at eight o'clock. Wendelin's clerk is in a booth at 8:05, Zdenka's file waits in the tray until a clerk is free and is explained at 9:05](./figures/eighty.svg)
*Figure 5: The same people, the same booths, the same end at 10:40. But now whoever comes first is served first. Computed by office.py.*

<a id="id-03"></a>
## `ID-03` Everybody Calls the Office
<!-- The Idea |  | How eight people who all do their job can bring an office to a standstill -->
On Thursday at seven there's only the early shift: the eight clerks. The helpers sit in the café and wait for a call. Eight files are in work, and each of them needs something new, a reference number. Who gives out these numbers? Leocadia's own office does.

Ismet knows what to do. He dials the number of the office. Every call to the office becomes a slip in the tray, like everything else. "All our clerks are busy, please hold." He knows the music. The other seven have the same question, and they call the same number.

![Ismet and the seven other clerks sit on the bench. An arrow leads from each of them to their own office, which says that all clerks are busy. In the tray lie eight slips with room for ninety-two more, and in the café seventy-two helpers wait for a call](./figures/thursday.svg)
*Figure 6: Each of the eight waits for a free clerk. The only clerks who could be free are the eight who wait.*

Nobody does anything wrong. Nobody is lazy. And nothing moves in this office any more. The music plays, eight slips lie in the tray, and the tray holds a hundred. It isn't full, so rule 3 doesn't call a helper. For that, ninety-three more customers would have to come, and at seven in the morning there's nobody at the door.

From the outside it looks like any busy day. That's what makes it so hard to find.

![Two pictures. A clerk at a desk of her own gives out numbers and never calls the office herself. Ismet gets his number and goes on](./figures/numbers.svg)
*Figure 7: One desk that gives out numbers, has its own tray, and never calls anybody. That's enough.*

**The cure** is one clerk who only gives out numbers, at a desk with its own tray, and who never calls the office. There's a cheaper one as well: Ismet hangs up, stands, and writes the number himself.

<a id="id-04"></a>
## `ID-04` Thread Pool
<!-- The Idea |  | The same office inside a computer, and the eight words for it -->
A computer that serves a web page has the same problem. Its processor has a few **cores**, the parts that calculate. These are the booths. For each request the program calculates for a moment, asks another computer, and then waits for the answer, usually far longer than it has calculated.

![On the left tasks arrive at a queue with a hundred places. In the middle a pool of threads takes them out. On the right eight cores, and another computer that takes its time to answer](./figures/computer.svg)
*Figure 8: The office as a program. The tasks come from the left. What limits it can be the threads, the cores, or the computer behind it.*

| Word | In the office | What it means |
|---|---|---|
| Task | a file | one piece of work, with a beginning and an end |
| Thread | a clerk | one line of work in a program, which does one thing after the other |
| Core | a quiet booth | the part of the processor that calculates, for one thread at a time |
| Waiting | the music | the thread has asked somebody and can't go on without the answer |
| Thread pool | the staff of the office | threads that stay, and take one task after the other |
| Queue | the tray | tasks that nobody has begun yet |
| Rejection | "Sorry. Not today" | the program says no at once, because there's no place left |
| Starvation deadlock | Thursday | all threads wait for a task that only one of them could do |

**Where the picture stops being true.** In the office one clerk goes into a booth and stays there for five minutes. A computer changes who's in the booth many times a second, so eighty threads all get on a little, and none has to stand in the corridor for long. A clerk costs a salary. A thread that waits costs mostly a bit of memory, and that's why eighty of them are cheap, as long as whoever is at the other end of the line can take eighty calls. A clerk who has waited for an hour hangs up, or looks around and laughs. A thread doesn't look around. And a new clerk has to learn the job, which takes weeks. A new thread is ready in a moment.

You may have thought of something else: why not give each clerk ten receivers? That works, and it's another kind of office, with one very quick clerk. It's told in [Event Loop](../../execution-models/event-loop/README.md).

**Where you've met it.** "We're very busy right now, please try again in a few minutes": that was Florian's no, and somebody chose it over a page that loads forever. A photo app that turns two hundred pictures into small previews often does a handful at a time, because the phone has only a handful of cores.

**In one breath.** A thread pool is a fixed crew that takes one job after the other from a tray. How many people it needs depends on how much of a job is waiting, and a tray without a limit doesn't finish anything. If everybody in the crew waits for something that only the crew itself can do, it stands still forever.

How do you compute the eighty for a real program? And who, in a real program, wrote Leocadia's three rules on the wall?

# Level 2: How it works
The office has become a server, a program that answers requests of other programs. One minute of the scene is now one **millisecond** (ms), a thousandth of a second. A file is now a **task**: 5 ms of computing on a core, then 45 ms of waiting for another computer. The tray is a **queue**, first in, first out. "Per second" is written /s.

```mermaid
flowchart LR
    C["Caller<br/>brings a task"] --> P{"Pool:<br/>a place free?"}
    P -->|"a thread is free,<br/>or may be started"| T["Thread<br/>runs the task"]
    P -->|"all busy"| Q["Queue<br/>up to 100"]
    P -->|"queue full, too"| N["No, at once"]
    Q -->|"oldest first"| T
    T -->|"done: takes the next"| Q
    T --> R["Result, or error"]
```
*Figure 9: The way of one task. In which order the pool asks its three questions isn't the same everywhere, and that's what [FU-11](#fu-11) is about.*

1. The caller hands the pool a function to run, and goes on with its own work.
2. If a thread is free, it takes the task at once.
3. If not, the task waits in the queue. If the queue is full as well, the caller hears a no.
4. The thread runs the function from its first line to its last. While the function waits for the other computer, the thread waits with it, and no core is used.
5. The result, or the error, goes where the caller can fetch it.
6. The thread doesn't end. It takes the next task.

## Reference pool
| Parameter | Value | Origin |
|---|---|---|
| Cores | 8 (the booths) | set |
| Task | 5 ms of computing, then 45 ms of waiting | set |
| Threads | 8 that stay, up to 80 | set |
| Queue | 100 places | set |
| Most that 8 cores can finish | 8 / 0.005 s = 1,600 tasks/s (96 files an hour) | calc |
| Most that 8 threads can finish | 8 / 0.050 s = 160 tasks/s | calc |
| Flood | 2,000 tasks/s for 10 seconds (120 files an hour) | set |
| The caller goes away | 1,000 ms after asking | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ow-05"></a>
## `OW-05` Worker Loop
<!-- One Worker | Take, run, repeat | What a thread of a pool does all day -->
A clerk of the pool knows only one routine: take the next file, do it, come back. In a program that's a loop that never ends by itself. Four tools of Python are enough for it:

| Tool | In the office | What it does |
|---|---|---|
| Lock | only one hand in the tray at a time | `with news:` takes it, and every other thread that wants it waits until it's given back. Without it two clerks could grab the same file |
| `Condition` | a lock with a bell | `wait()` gives the lock back and sleeps until somebody rings with `notify()`, then takes the lock again |
| `Semaphore` | a counter | `release()` adds one, `acquire()` takes one away, or waits until there is one |
| `daemon=True` | a clerk who doesn't keep the building open | the program may end although this thread is still there |

One worker with one queue, complete:

```python
# Step 1: one clerk and one tray. Run: python3 step1.py
import threading
from collections import deque

tray = deque()                          # the files that wait
news = threading.Condition()            # its lock guards the tray, its bell says "there's a new file"
done = threading.Semaphore(0)


def clerk():
    while True:                         # the clerk stays when a file is finished
        with news:
            while not tray:
                news.wait()
            file = tray.popleft()
        file()                          # the work happens outside the lock
        done.release()


threading.Thread(target=clerk, name="Ismet", daemon=True).start()
for number in 1, 2, 3:
    with news:
        tray.append(lambda n=number: print(f"file {n} done by {threading.current_thread().name}"))
        news.notify()
for number in 1, 2, 3:
    done.acquire()
```

```text
$ python3 step1.py
file 1 done by Ismet
file 2 done by Ismet
file 3 done by Ismet
```

Three things in it are in every pool of the world:

- **The thread sleeps when there's nothing to do.** It has to give back the lock before it sleeps, or nobody could put a file into the tray to wake it. Why the `while` around it can't be an `if` is told in [Condition Variables](../../synchronization-primitives/condition-variables/README.md).
- **The work happens outside the lock.** If `file()` stood inside the `with`, no other worker could reach the tray for 50 ms, and a pool of eighty would work like a pool of one.
- **The loop has to survive a bad task.** This one doesn't: an error in `file()` ends the loop and with it the thread, and then nobody is left. Step 2 of [Build your own](#by-30) repairs it.

<a id="ow-06"></a>
## `OW-06` Thread per Task
<!-- One Worker |  | Why the crew stays, although a new thread is nearly free -->
Why keep threads at all? Each task could get a fresh one and let it end afterwards. The usual answer is that starting a thread is expensive. It's a small part of the truth.

On our machine a thread that's started, does nothing and ends takes 42 to 44 µs (millionths of a second). Handing nothing to a thread that's already there takes 11 to 12 µs ([MT-20](#mt-20)). Against a task of 50 ms both are nothing. Only if the tasks themselves are tiny does the start become the largest part of the work.

The better reason is **the limit**. In the flood 2,000 tasks/s arrive and 1,600 get done. With a thread for each task, 400 more threads stand around after every second, 4,000 after ten. All of them hold memory, all of them want a core, and all of them have already opened a line to the other computer, a **connection**. So everybody gets slower, the ones who were nearly done as well. A pool says how much may be going on at once. The rest waits outside, where it costs one entry in a list, or hears a no.

What a pool costs you: whatever a task leaves behind in its thread is still there for the next one ([LB-25](#lb-25)).

A thread per task isn't always wrong. Java's **virtual threads** are entries in Java's own memory, and only the few that compute at the moment borrow a real thread. They're so light that each task gets its own again. The limit is still needed, only as a separate counter: see [Virtual Threads & Coroutines, RL-13](../../execution-models/virtual-threads-coroutines/README.md#rl-13).

<a id="ow-07"></a>
## `OW-07` execute & submit
<!-- One Worker |  | How to hand over a task, and why one of the two ways hides its errors -->
There are two ways to give a clerk a file: "do this", and "do this and give me a ticket for the result".

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=80, thread_name_prefix="dates") as pool:
    tickets = [pool.submit(get_date, file) for file in files]     # hands over, doesn't wait
    dates = [ticket.result(timeout=5) for ticket in tickets]      # waits, and raises the error of the task
```

This pool takes any number of tasks. Under a flood it needs a limit, and Python makes you count yourself ([FU-12](#fu-12)).

The ticket is a **future**, and [Futures & Async/Await](../../execution-models/futures-async-await/README.md) tells its whole story. The `with` closes the pool at the end and waits until everything is done. In Java the same pool shows all its numbers:

```java
var pool = new ThreadPoolExecutor(
    80, 80,                              // threads that stay, and the most there may be
    60, TimeUnit.SECONDS,                // how long an extra thread may do nothing
    new ArrayBlockingQueue<>(100),       // the tray, with a limit
    Thread.ofPlatform().name("dates-", 1).factory(),
    new ThreadPoolExecutor.AbortPolicy());   // the answer when it's full: an exception

pool.execute(() -> getDate(file));                      // "do this"
Future<Date> ticket = pool.submit(() -> getDate(file)); // "do this, and a ticket please"
```

- **`execute`** gives nothing back. If the task fails, the error is printed by the thread, and the thread dies and is replaced.
- **`submit`** puts the error into the ticket. If nobody ever asks the ticket, nobody ever hears of the error ([LB-24](#lb-24)).
- **Give the pool a name.** `pool-7-thread-3` in a log tells nobody anything, `dates-3` does.

<a id="hm-08"></a>
## `HM-08` Pool Size Formula
<!-- How Many | From one booth to eighty clerks | How to get from cores and waiting time to a number of threads -->
How many ears does a booth need? A task uses its core for 5 ms and then leaves it alone for 45. In that gap nine others can have their 5 ms. So one core keeps ten threads busy, the one that computes and the nine that wait, and eight cores keep eighty.

![Ten rows, one for each thread. Each has a short block of computing and a long gray stretch of waiting. The blocks lie one after the other like steps, so that the core below is busy all the time](./figures/ten.svg)
*Figure 10: Ten threads on one core. While one of them waits for 45 ms, the nine others compute for 5 ms each: 9 × 5 = 45.*

As a formula, which goes back to Brian Goetz's book on Java [[1]](#r1):

**threads = cores × (1 + waiting time / computing time)**

The 1 is the thread that computes, and the fraction, 45 / 5 = 9, counts those that wait meanwhile.

Here: 8 × (1 + 45 / 5) = 8 × 10 = 80. If you want to keep the cores only 70 % busy, so that there's room for other work, multiply with 0.7: 56 threads.

Where do the two times come from? From a measurement, not from a feeling. The computing time is the **CPU time** of the task, the time that it really spent on a core. Programs can ask for it (`time.thread_time()` in Python, `ThreadMXBean.getCurrentThreadCpuTime()` in Java). The waiting time is the rest of the time on the clock, measured with **few** threads: in a crowded pool a task also waits for its core, and that isn't waiting time in this sense.

How wrong is the answer if the waiting time is wrong? Exactly as wrong. If the other computer needs 95 ms instead of 45, then 160 threads keep the cores busy, and 80 threads finish 80 / 0.100 = 800/s, half as many as before. So the number is a starting point, and [MT-19](#mt-19) shows how it does against a real machine.

The formula asks: how many threads until the **cores** are full? There's a second way, which asks how many are needed for the tasks that **arrive**: arrivals per second × time inside. For 1,000 tasks/s that's 1,000 × 0.050 = 50 threads, on average. This sum, with its surcharge for chance and for slow days, stands in [Little's Law, AP-07](../../../reliability-performance/performance-laws/littles-law/README.md#ap-07). Take the second number if it's the smaller one. The first one is the most that makes sense.

Sources: [[1]](#r1)

<a id="hm-09"></a>
## `HM-09` CPU Pools & I/O Pools
<!-- How Many |  | Why work that computes and work that waits don't belong in the same pool -->
Some files need no phone call at all, only a long calculation. For them the music is 0 minutes long, and the formula gives 8 × (1 + 0) = 8: one clerk per booth, and nobody on the bench.

| Kind of work | Example | Threads on 8 cores |
|---|---|---|
| Only computing | shrink a picture, compress a file | 8 |
| Half and half | 5 ms of computing, 5 ms of reading | 16 |
| Mostly waiting (**I/O**, input and output) | ask a database or another service | 80, or as many as the other side can take |
| Computing in ordinary Python | the same picture, in pure Python code | 1: threads don't help |

**The last row** surprises people who come from another language. In the usual build of Python only one thread at a time runs Python code, because there's one lock for the whole program, called the GIL, and a thread must hold it to run Python code. It gives it back while it waits. [[2]](#r2) For such work the office has one booth, however many cores the computer has. Threads still help with waiting: 1 × (1 + 45 / 5) = 10 of them. For computing take `ProcessPoolExecutor`, whose workers are processes of their own. (There's also a build of Python without this lock.)

**Don't mix the two.** Suppose that the pool of eighty also gets picture tasks of 2 seconds. Eighty of them are enough to fill it, and then every small task waits, although it only wanted to ask a question. With two pools the pictures can't take the threads of the questions any more. **They still share the cores**, though: 8 picture threads that never rest want all 8, and every question gets slower. So give the pictures fewer, say 2, which leaves about 6 cores for the questions, or a computer of their own. The same idea with one pool per partner is called [Bulkheads](../../../reliability-performance/resilience-patterns/bulkheads/README.md). It has a price: threads that are idle in one pool can't help in the other.

Sources: [[2]](#r2)

<a id="hm-10"></a>
## `HM-10` What Stands Behind the Pool
<!-- How Many |  | When eighty threads are too many, although the cores want them -->
The formula knows the booths. It doesn't know the authority at the other end of the line. Suppose that it has only 40 lines. Then the forty-first clerk doesn't get music but a busy signal.

If the computer behind us does 40 tasks at a time and each stays there for 50 ms, then 40 / 0.050 = 800 tasks/s is the end, and our cores are only half busy. (To keep the sum simple, the 5 ms count as well.) With 80 threads, 40 stand in front of its door, and they stand there with a task that has begun.

![Two lines that rise together up to 40 threads. One bends there and stays at 800 tasks per second, the other goes on to 1,600 at 80 threads and then stays flat](./figures/behind.svg)
*Figure 11: The smallest limit on the way decides. More threads than that are only a second queue in a worse place. Computed from the reference pool: the smaller of threads / 0.050 s and the limit.*

- **The right size is the smaller one** of the two: what fills the cores, and what the other side can take.
- **Count all servers.** Ten servers with 80 threads each are 800 callers at the other end. Whoever doubles the number of servers doubles that too. This is the usual way in which a database that was fine on Friday is flooded on Monday.
- **A connection pool is a pool as well.** Its workers are open lines to a database, which threads borrow and give back. With 80 threads and 10 connections to the database, 70 threads wait for a connection, and that queue often has no limit but its time limit. [Oracle's demonstration](#rc-27) shows what fewer connections can do.
- **The limit can be found while the program runs**: let in one more as long as the answers stay quick, and fewer when they get slower. Netflix has published a library for it, `concurrency-limits`. [[3]](#r3)

Sources: [[3]](#r3)

<a id="fu-11"></a>
## `FU-11` corePoolSize & maximumPoolSize
<!-- When All Are Busy | The three rules on the wall | Why a pool with a maximum of 80 can work with 8 threads all day -->
Leocadia's three rules on the wall aren't invented. They're the rules of `ThreadPoolExecutor`, the pool that comes with Java. It has two sizes, and nearly everybody guesses wrong what they do.

```mermaid
flowchart TB
    A["A task arrives"] --> B{"fewer threads than<br/>corePoolSize (8)?"}
    B -->|yes| C["Start a thread<br/>for this task"]
    B -->|no| D{"room in the<br/>queue (100)?"}
    D -->|yes| E["Into the queue"]
    D -->|no| F{"fewer threads than<br/>maximumPoolSize (80)?"}
    F -->|yes| G["Start a thread<br/>for THIS task"]
    F -->|no| H["Rejected"]
```
*Figure 12: The queue comes second and the maximum third. Read from the source code of Java 26 and confirmed by 144 runs in [SM-18](#sm-18).*

The common guess is "8 threads, up to 80 under load, and then the queue". It's the other way round: 8 threads, **then the queue**, and more threads only when the queue is full. Three things follow:

1. **A queue without a limit makes the maximum useless.** It's never full, so thread 9 never comes ([SM-16](#sm-16) has the run). Spring Boot, a framework for Java servers, sets up its pool for background work with 8 threads, and its manual says that the pool can grow to a larger `max-size` once the queue has a limit. [[4]](#r4) Whoever sets only `max-size=80` has written down a wish.
2. **Late tasks overtake.** The new thread gets the task that didn't fit, and not the oldest one in the queue.
3. **The first queue is long before the first helper comes.** At 160/s, which is all that 8 threads can do, the hundredth task in the queue waits for 100 / 160 = 0.6 s, while 90 % of the cores have nothing to do.

What to do instead:

| You want | Set | What it costs |
|---|---|---|
| all threads first, then the queue | core = maximum = 80, and `allowCoreThreadTimeOut(true)` so that they go home when it's quiet | after a quiet time, threads are started again |
| never wait, rather refuse | core 8, maximum 80, `SynchronousQueue`, a queue with no places at all | no buffer: task 81 is refused at once |
| the rule that everybody expects, with a small core | a queue that says "full" while threads may still be started. Tomcat, a web server in Java, does it like that [[5]](#r5) | code of your own that needs its own tests |

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)

<a id="fu-12"></a>
## `FU-12` Rejection Policies
<!-- When All Are Busy |  | Four ways to say no, and which of them lies -->
Florian is number 181. Every pool needs an answer for him, and a pool without a limit has one too: it lets him wait until the memory is full. What to do about the queue itself, how long it may be and what its length tells you, is told in [Producer-Consumer Pattern, FQ-08](../producer-consumer-pattern/README.md#fq-08). Here is what the pool can say. Our own pool from [step 3](#by-30) has 2 threads and 2 places, and six tasks come:

```text
$ python3 step3.py
refuse       at the door: 5 refused, 6 refused                   done by clerks: 1, 2, 3, 4
caller_runs  at the door: 5 by the customer, 6 by the customer   done by clerks: 1, 2, 3, 4
drop_new     at the door: nothing                                done by clerks: 1, 2, 3, 4
drop_old     at the door: nothing                                done by clerks: 1, 2, 5, 6
```

| Answer | Name in Java | Who notices | Good for | Bad for |
|---|---|---|---|---|
| **Refuse** | `AbortPolicy`, the default | the caller, at once, by an exception | nearly everything: the caller can try elsewhere, or answer "503, try later" | callers who don't catch it |
| **The caller does it** | `CallerRunsPolicy` | the caller gets slower, and so brings less | a program that reads a long list and feeds its own pool | a caller who may not be held up, such as the thread that accepts all requests |
| **Drop the new one** | `DiscardPolicy` | nobody | measurements of which one more or less doesn't matter | everything else |
| **Drop the oldest** | `DiscardOldestPolicy` | nobody | news that replaces itself, such as the newest position of a car | everything else |

**The two silent ones lie to whoever holds a ticket.** In Java the ticket of a dropped task is never settled: it gets neither a result nor an error. The pool has ended, and the ticket still says `RUNNING`. Whoever calls `get()` on it without a time limit waits forever ([LB-24](#lb-24) shows the run). Our own pool tells the ticket of a task that's thrown out of the tray, which takes one line. Once a pool is shut down, `CallerRunsPolicy` and `DiscardOldestPolicy` drop new tasks in silence as well.

**Python's own pool never says no.** `ThreadPoolExecutor` there knows only one size, the maximum. It starts a thread for a new task as long as none is idle and the maximum isn't reached, and everything else goes into a queue without a limit. So with 80 workers nobody overtakes, and file 181 is the 101st in the queue. You have to count the places yourself. This is the core of `limited.py`, which accepts 180 of 181 tasks:

```python
    def __init__(self, workers, waiting):
        self.pool = ThreadPoolExecutor(workers)
        self.places = threading.BoundedSemaphore(workers + waiting)

    def submit(self, work, *args):
        if not self.places.acquire(blocking=False):
            raise RuntimeError("full")
        try:
            ticket = self.pool.submit(work, *args)
        except BaseException:
            self.places.release()                       # the pool was closed: give the place back
            raise
        ticket.add_done_callback(lambda _: self.places.release())
        return ticket

```

**"The caller does it" has a trap as well.** While the caller is busy with one task, it can't hand over any others, so the pool can run empty behind its back. That's fine if tasks are short. And the task now runs on a thread that isn't in the pool, with that thread's name and leftovers.

Sources: [[6]](#r6)

<a id="fu-13"></a>
## `FU-13` Tasks Nobody Waits For
<!-- When All Are Busy |  | How a pool can work at full speed and be of no use to anybody -->
On a day with too many files the clerks work without a break, and in the evening every date that they get is for somebody who has long given up. A program can do that to perfection.

In the flood 2,000 tasks/s arrive for ten seconds, 1,600 get done, and whoever has waited for 1,000 ms closes the page. By hand, for a queue without a limit: it grows by 400 each second. A new task is in time as long as the queue in front of it takes no more than 1,000 − 50 = 950 ms, and that's 0.95 × 1,600 = 1,520 tasks. This length is reached after 1,520 / 400 = 3.8 s. **From then on no answer is in time any more**, although all eight cores are busy.

![Three lines over the ten seconds in which tasks arrive. Without a limit all 2,000 of a second get an answer in time at first, and from the fifth second on none. With a limit of 100 it's 1,600 of each 2,000](./figures/overload.svg)
*Figure 13: Of the 2,000 tasks that arrive in each second, how many get an answer in time. Without a limit it's none from the fifth second on, though the pool is as busy as before. From then on the two other lines lie on top of each other. Skipping whoever is gone gives the same line as no limit. Computed by overload.py, for tasks that arrive evenly.*

```text
$ python3 overload.py
of 20,000 tasks                               in time   too late  refused  skipped   longest queue   last second: one answer takes
no limit                                        7,608    12,392        0        0       4,000             2,425 ms
limit 100                                      16,100         0    3,900        0         100               113 ms
no limit, skips whoever is gone                 7,608     9,992        0    2,400       2,002             1,050 ms
no limit, skips who can't be served in time    17,520         0        0    2,480       1,902             1,000 ms
without a limit, the first answer that's too late belongs to a task that came at 3.80 s
```

- **A limit of 100** refuses 3,900 of 20,000 and serves all others within 113 ms. 100 places are 100 / 1,600 = 63 ms of waiting, and 50 for the task itself.
- **"Skip those who are gone"** sounds like the cure, and it saves nobody. Always the oldest task that hasn't quite given up is taken, it's 999 ms old, and it's finished at 1,050.
- **"Skip those whom we can't serve in time any more"** works. It needs the deadline in the task, and an idea of how long the task takes. It serves the most, because it uses all of the queue. But everybody waits for a whole second, and a bit of bad luck makes them all late.

So: a short queue first, and a deadline in the task as the second line of defense. When to refuse long before anything is full is a subject of its own: [Load Shedding](../../../reliability-performance/resilience-patterns/load-shedding/README.md).

<a id="go-14"></a>
## `GO-14` Shutdown
<!-- Starting and Ending | At six in the evening | What happens to work in hand, work in the tray and work at the door -->
It's six o'clock, two clerks are on the phone, three files lie in the tray, and somebody comes through the door. There are three questions, and "close the office" answers none of them. In Java there are two buttons, and we pressed both:

```text
$ python3 jrun.py End.java
shutdown()   tasks that listen: 1 finished, 2 finished, 3 finished, 4 finished, 5 finished
   handed back 0, task 6 refused, over before the work was done: no, ticket 3 in the end: SUCCESS
shutdownNow() tasks that listen: 1 broken off, 2 broken off
   handed back 3, task 6 refused, over before the work was done: yes, ticket 3 in the end: RUNNING
shutdownNow() tasks that are deaf: 1 finished, 2 finished
   handed back 3, task 6 refused, over before the work was done: no, ticket 3 in the end: RUNNING
```

- **`shutdown()`** is closing time: nobody new, but everything that's here gets done.
- **`shutdownNow()`** gives the waiting tasks back as a list and rings at the ones that run (an **interrupt**). It's a request. A task that waits in the usual way hears it: its waiting ends at once with an `InterruptedException`, and it can tidy up and stop. A task that ignores it goes on until it's done, and there's nothing that would stop it by force.
- **The tickets of the tasks that are handed back never settle.** Ticket 3 stays at `RUNNING`, and whoever waits for it waits forever. So cancel them: `for (Runnable r : pool.shutdownNow()) if (r instanceof Future<?> f) f.cancel(false);`.
- **Neither of them waits.** `awaitTermination(time)` does. The usual end is all three: `shutdown()`, wait for a while, `shutdownNow()`, wait again, and then report what's still alive. Since Java 19 a pool also has `close()`, which is `shutdown()` and waiting without a time limit: one deaf task and the program never ends.

Python's `pool.shutdown(wait=True, cancel_futures=True)` drops what waits. There's nothing for what runs, and Python waits for these threads even at the end of the program. [[7]](#r7) If a task there can hang, only a time limit inside the task helps.

A server has a step before all this: tell the load balancer, the machine that spreads the requests over all servers, that it's leaving. Otherwise new requests hit a closed door. In which order several pools and queues end is told in [Producer-Consumer Pattern, SD-18](../producer-consumer-pattern/README.md#sd-18), and the way of a whole server in [Graceful Shutdown](../../../reliability-performance/resilience-patterns/graceful-shutdown/README.md).

Sources: [[6]](#r6)[[7]](#r7)

<a id="go-15"></a>
## `GO-15` Default Pools
<!-- Starting and Ending |  | Which numbers you get when you choose none, and who shares them with you -->
If you don't write rules on the wall, somebody else already has. These are the numbers that you get for free:

| Pool | Threads | Queue | What to know |
|---|---|---|---|
| Python `ThreadPoolExecutor()` | CPUs + 4, at most 32 [[7]](#r7) | no limit | on 8 cores 12 threads, and never a no |
| Java `newFixedThreadPool(80)` | 80 | no limit [[6]](#r6) | the maximum of the memory is the limit |
| Java `newCachedThreadPool()` | 0 to 2 billion | no places [[6]](#r6) | a thread per task under a flood |
| Java common pool (`parallelStream`, `supplyAsync`) | cores − 1, at least 1 [[6]](#r6) | no limit that you'd meet | shared by the whole program |
| Spring Boot background tasks | 8 that stay [[4]](#r4) | no limit unless you set one | `max-size` alone changes nothing |
| Tomcat, requests | up to 200 [[8]](#r8) | up to 8,192 connections are accepted, more wait at the operating system | threads first, then the queue |
| Node.js, files and name lookups | 4 [[9]](#r9) | no limit | shared by the whole program, see [Event Loop, HI-17](../../execution-models/event-loop/README.md#hi-17) |

**Two patterns are worth remembering.** Most defaults have no limit on the queue, because a library can't know what a no would mean for you. And the shared ones have hidden users: if one library sends slow questions through Java's common pool, then every `parallelStream` in the program stands behind them. Whatever waits gets a pool of its own.

Two of these numbers, Python's and that of Java's common pool, come from one question to the operating system: how many cores do I have? Many programs size their own pools with it, too. In a container, a box that gets only a part of a computer, the answer has been wrong in two different ways. That's [one of the real cases](#rc-29).

What does Zdenka's overtaking look like inside the real `ThreadPoolExecutor`? What does the formula's eighty do on a real machine? And how do you find a pool that stands still and says nothing?

# Level 3: Under the hood
Wednesday once more, now with threads and milliseconds, and then with a real machine. One minute in the office is one millisecond here.

## Reference machine
| What | Value |
|---|---|
| Computer | Apple M1 Max, 8 fast and 2 slow cores, macOS 27.3, in the energy-saving mode: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns |
| Java | OpenJDK 26.0.1. Quoted source lines are from the tag `jdk-26-ga` |
| Python | 3.9 or newer for every program in `build/` |
| Not run here | Linux, containers, C#, Node. What the page says about them comes from their manuals and source code |

<a id="sm-16"></a>
## `SM-16` Task 109 in Slow Motion
<!-- Inside the Pool | Wednesday, step by step | How Zdenka's task gets a thread 50 ms before Wendelin's -->
181 tasks arrive within a moment at a pool with core 8, maximum 80 and 100 places in its queue. Follow two of them: number 9, which is Wendelin's, and number 109, which is Zdenka's.

![The pool in ten steps. Eight threads take eight tasks, a hundred go into the queue, task 109 finds it full and gets a new thread, task 181 is refused, and only after 50 milliseconds task 9 leaves the queue](./figures/slow109.svg)
*Figure 14: The newest task gets the new thread. The times come from office.py, a model in which each task holds a core for 5 ms and waits for 45.*

| Time | What happens | Threads | Queue |
|---|---|---:|---:|
| 0 ms | Tasks 1 to 8: fewer than 8 threads, so each starts one | 8 | 0 |
| 0 ms | Task 9 (Wendelin): 8 threads are there, the queue has room, so it waits | 8 | 1 |
| 0 ms | Tasks 10 to 108 follow it. The queue is full | 8 | 100 |
| 0 ms | Task 109 (Zdenka): no room, but fewer than 80 threads. Thread 9 is started **with task 109 in its hand** | 9 | 100 |
| 0 ms | Tasks 110 to 180 do the same | 80 | 100 |
| 0 ms | Task 181 (Florian): no room, 80 threads. Rejected | 80 | 100 |
| 5 ms | The first eight are off their cores, and 109 to 116 compute | 80 | 100 |
| 50 ms | Threads 1 to 8 are done and take the oldest from the queue: 9 to 16 | 80 | 92 |
| 55 ms | Task 109 is done, and its thread takes the next one | 80 | 84 |
| 100 ms | Task 9 is done. Task 108 will be the last, at 160 ms | 80 | 12 |

The real pool agrees about the order. Here Java's `ThreadPoolExecutor` gets the 181 tasks in four settings: Leocadia's rule, all eighty from the start, a queue without a limit, and a `SynchronousQueue`, which has no places:

```text
$ python3 jrun.py Order.java
                             threads + tasks in the queue
core maximum   queue          after 108      after 181      refused      109 before 9?
   8      80   100 places     8 + 100        80 + 100       181          yes
  80      80   100 places     80 + 28        80 + 100       181          no
   8      80   no limit       8 + 100        8 + 173        nobody       no
   8      80   no places      80 + 0         80 + 0         81 to 181    109 refused
```

**Third row**: without a limit nobody is refused, and thread 9 never comes. The maximum of 80 is only decoration. **Fourth row**: without places nobody waits, and 101 hear a no.

The first two settings finish everything at 160 ms, because the eight cores decide that. What changes is **who** waits. With core 8 the ninth waits for 50 ms and the hundred-ninth for 5. With core 80 it's 5 ms and 65 ms. And on a quiet day with 9 tasks at the same time, the pool with core 8 lets the ninth wait for 50 ms, although 72 threads are allowed and all cores are free.

<a id="sm-17"></a>
## `SM-17` ctl: State & Count in One Word
<!-- Inside the Pool |  | How a pool counts its threads and closes its door in the same step -->
When a task arrives, the pool has to know two things at the same moment: is the office open, and how many clerks are there? If these were two variables, somebody could close the office between the two looks. So Java keeps both in a single number of 32 bits, called `ctl`.

![A field of 32 bits. The three on the left hold the state, the twenty-nine on the right the number of threads, here 80](./figures/ctl.svg)
*Figure 15: `E0000050` in hexadecimal, digits that go up to F for 15. The left three bits, 111, mean RUNNING. The rest is 50 in hexadecimal, and that's 5 × 16 = 80 threads.*

We looked into a real pool while Wednesday's tasks came in:

```text
$ python3 jrun.py Ctl.java
new                        E0000000   RUNNING     0 threads
after task 8               E0000008   RUNNING     8 threads
after task 108             E0000008   RUNNING     8 threads
after task 109             E0000009   RUNNING     9 threads
after task 180             E0000050   RUNNING    80 threads

the pool says about itself:
  java.util.concurrent.ThreadPoolExecutor[Running, pool size = 80, active threads = 80, queued tasks = 100, completed tasks = 0]
the oldest entry in the queue, task 9:
  java.util.concurrent.FutureTask[Not completed, task = Ctl$$Lambda]

shutdown()                 00000050   SHUTDOWN   80 threads
all tasks done             60000000   TERMINATED  0 threads
```

- **One look, two answers.** A single reading of `ctl` gives the state and the count of the same moment. A thread is added with one [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md): "change it from 8 to 9, but only if it's still what I read". If the office was closed in between, the number is different and the step fails.
- **After task 108 the count is still 8**, with a hundred tasks in the queue. After task 109 it's 9. That's Leocadia's rule in hexadecimal.
- **The states can be compared as numbers.** RUNNING is negative, because its first bit is set, then come SHUTDOWN = 0, STOP, TIDYING, TERMINATED. So "still open?" is the question `ctl < 0`.
- **29 bits are left for the count**: at most 536,870,911 threads. The comment in the source says that this may be changed "if this is ever an issue in the future". [[6]](#r6)

**The entry in the queue** is the task and nothing more: no time of arrival, no deadline, no name of whoever sent it. With `submit` it's a `FutureTask`, the ticket and the work in one object. If you want to know how long tasks wait, or skip those that are too late, you have to put the time in yourself: wrap the task in an object of your own before you hand it over.

**There is no core thread.** The pool doesn't mark the first eight in any way. When a thread looks for work, it asks: are there more of us than `corePoolSize`? If so, it waits at the queue for 60 seconds at most and then goes home (`poll` with a time). If not, it waits forever (`take`). Whoever is there when the count falls to eight stays.

Sources: [[6]](#r6)

<a id="sm-18"></a>
## `SM-18` 144 Small Settings
<!-- Inside the Pool |  | What Java answers when you ask it every small case -->
A rule that surprises everybody should be tested, and not believed. `rules.py` builds a real `ThreadPoolExecutor` for each setting with core and maximum from 1 to 3, a queue of 0 to 3 places, and 1 to 6 tasks. No task ends before all have arrived. The program writes down what happens to each task, lets them end one by one, and compares it all with two models of five lines each.

```text
$ python3 rules.py
settings tried                                144
'core, then queue, then more threads' is right 144 times
'all threads first, then the queue' is right   102 times

6 tasks, all still running      task 1  2  3  4  5  6   then from the queue
core 1, maximum 3, queue 2            T  q  q  T  T  x   2 3
core 3, maximum 3, queue 2            T  T  T  q  q  x   4 5
core 1, maximum 1, queue 2            T  q  q  x  x  x   2 3
core 1, maximum 3, queue 0            T  T  T  x  x  x   nobody
core 1, maximum 3, queue 3            T  q  q  q  T  T   2 3 4
T = gets a new thread at once, q = waits in the queue, x = refused
```

- **"Core, then queue, then more threads" is right in all 144.** The guess that most people make is right in 102, and that's the trap: with few tasks, with core = maximum or with no queue at all the two rules look the same. The tests on a quiet laptop pass.
- **The first line is Wednesday in small.** Tasks 2 and 3 wait, tasks 4 and 5 arrive later and run at once.
- **Core 1, maximum 3, queue 0** never lets anybody wait. For this the pool gets a `SynchronousQueue`, which has no place: it hands a task over only if a thread stands there with open hands.

<a id="mt-19"></a>
## `MT-19` 1 to 400 Threads
<!-- Measured | The formula meets a machine | What eighty threads do on a computer that hasn't read the formula -->
Limits like the eighty are much older than computers. At a telephone switchboard every call needed a pair of plugs, and the number of pairs was the number of calls that a house could have at the same time.

![A wooden telephone switchboard. Below the board with its sockets stand fourteen pairs of red plugs in a row, each pair with its two switches](./figures/switchboard.jpg)
*Figure 16: A pool from before computers. The red plugs stand in pairs, and one pair makes one call. With fourteen calls going on, the fifteenth has to wait, however many telephones the house has. Switchboard of a private exchange in the Telephone Museum, Waltham, Massachusetts. Photo: ArnoldReinhold, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Switchboard_1_TMW.agr.jpg). Scaled down.*

Does the formula hold on a real machine? `Rate.java` gives a pool of 1 to 400 threads as many tasks as it can take. Each computes a fixed amount, which takes 5 ms on a fast core alone, and then sleeps for 45 ms. The formula says 80 threads for the 8 fast cores, and 100 if the 2 slow ones were just as fast.

```text
$ python3 rate.py
this computer has 10 cores, 8 fast and 2 slow ones

control runs         threads   tasks/s   one task takes
only computing             1       200         5.0 ms
only computing             8      1526         5.2 ms
only computing            20      1560        12.7 ms
only computing           100      1883        50.0 ms
only waiting               8       156        52.2 ms
only waiting             400      7796        51.6 ms

5 ms + 45 ms         threads   tasks/s   one task takes   of it computing or in line   waiting
                           1        17        57.5 ms                   5.0 ms          52.5 ms
                           8       137        58.1 ms                   5.0 ms          53.1 ms
                          20       343        57.9 ms                   5.0 ms          52.9 ms
                          40       697        58.3 ms                   5.1 ms          53.3 ms
                          80      1374        58.1 ms                   5.3 ms          52.8 ms
                         100      1746        57.5 ms                   5.2 ms          52.3 ms
                         200      1807       110.4 ms                  23.1 ms          87.3 ms
                         400      1831       221.1 ms                  50.1 ms         171.1 ms

one task alone: 57.5 ms. The most that only computing reaches: 1883/s
in cores as fast as one fast core alone: 1883 / 200 = 9.4
threads that this needs: 1883/s x 0.0575 s = 108
with 80 threads it does 73% of that. 400 threads / 1831/s = 0.22 s per task
```

![Finished tasks per second against threads. The dots climb in a straight line to about 100 threads and then stay nearly flat up to 400](./figures/rate.svg)
*Figure 17: Up to about a hundred threads each one adds its share. After that the cores are full. Dots measured by rate.py. The line is threads / time of one task, up to the most that tasks reached which only compute.*

![Time of one task against threads. It stays a little under 60 milliseconds up to 100 threads, and then grows, up to nearly four times as much at 400](./figures/took.svg)
*Figure 18: What the extra threads really bring: longer times for everybody. Measured by rate.py.*

- **The climb is straight.** One task alone takes 57.5 ms and not 50, so each thread brings about 17 tasks/s and not 20. (The row for a single thread is rough. In so short a run it finishes six or seven tasks, which makes 17 or 20 a second.) The control run shows where the gap comes from: a task that only sleeps for "45 ms" is back after 52.2 ms, with 8 threads as well as with 400. The computer wakes sleepers late, and that has nothing to do with the pool.
- **The wall is where the cores end.** Tasks that only compute reach 1,883/s at best. The mixed tasks end up near it, in this run 1,831/s with 400 threads. From run to run both move by up to a tenth. The two slow cores add less than two fast ones would: all ten together do as much as 9.4 fast ones.
- **So this machine needs about 108 threads and not 80.** The formula isn't wrong. It was told 8 cores and 50 ms, and both were too small. With 80 threads we get 73 % of what's possible, which is a good place to start measuring.
- **Beyond the wall you pay with time.** With 400 threads hardly more gets done than with 200, and each task takes about four times as long as alone. The last line of the output has the sum by hand. The column "waiting" grows as well, because a thread whose sleep is over has to stand in line for a core before it can go on.

Nothing collapses at 400. If the tasks shared a lock, much memory or a database, it would look worse: for connections see [the Oracle case](#rc-27), for locks [Mutex](../../synchronization-primitives/mutex/README.md).

<a id="mt-20"></a>
## `MT-20` What a Thread Costs
<!-- Measured |  | What you really save when you keep a thread, and what one costs that only waits -->
A waiting clerk costs a salary. What does a waiting thread cost? Three numbers from the same machine:

```text
$ python3 cost.py
3 runs, the middle one of 3,000 tries each
start a thread, let it do nothing, wait for its end    42 to 44 us
hand nothing to a thread that's there, wait for it     11 to 12 us
memory in use for each of 2,000 threads that wait      69 KB
addresses set aside for each thread's stack            2,048 KB
```

- **Starting** a thread costs some tens of µs, several times as much as waking one that's there. For our task of 50 ms that's about a thousandth. For a task of 20 µs it's more than the task itself. Both numbers contain the waking of a sleeping thread, and they move from run to run.
- **Memory in use** is far less than the 2 MB that are often quoted. These are only addresses that are set aside for the stack, the thread's notes about the functions it's in. Real memory is used only for what the thread has touched, and a thread that sleeps in a shallow place has touched little. Another program, in [Virtual Threads & Coroutines](../../execution-models/virtual-threads-coroutines/README.md), got 54 KB, so remember "some tens of KB" and not the exact number.
- **So 80 waiting threads cost about 5 MB**, and 10,000 would cost more than half a gigabyte, plus work for the operating system, which puts a limit on their number. On that scale one uses [Virtual Threads & Coroutines](../../execution-models/virtual-threads-coroutines/README.md) or an [Event Loop](../../execution-models/event-loop/README.md).

<a id="st-21"></a>
## `ST-21` Thread Starvation Deadlock
<!-- Getting Stuck | Thursday, step by step | Why eight threads hang and nine don't -->
Ismet waits for a number that only a free clerk can give him, and all clerks are waiting like him. In a program it's one harmless line: a task hands another task to **its own pool** and waits for the result.

```java
pool.submit(() -> {
    var number = pool.submit(() -> nextNumber());   // goes into the queue of the same pool
    return book(file, number.get());                // and this thread waits for it
});
```

```mermaid
flowchart LR
    subgraph Pool["8 threads, all busy"]
        T["Files 1 to 8<br/>each waits for its number"]
    end
    subgraph Queue["Queue: 8 of 100 places"]
        N["Numbers 1 to 8<br/>each waits for a thread"]
    end
    T -->|"wait for"| N
    N -->|"wait for"| T
```
*Figure 19: A circle with two arrows. No lock is held anywhere, so no search for locks finds it.*

How many threads does it take? We let all tasks begin before the first of them asks, the worst moment, and tried it in Java for 1 to 8 tasks. A pool counts as stuck when for 0.1 seconds all its threads are busy, all inner tasks lie in the queue, and nothing changes:

```text
$ python3 jrun.py Nested.java
n tasks that wait, on n threads,     n = 1 to 8:  8 of 8 stuck
n tasks that wait, on n + 1 threads, n = 1 to 8:  8 of 8 done
8 tasks, core 8, queue 100, maximum 80:           stuck: 8 threads, 8 busy, 8 waiting
the same, and then 92 more customers:             stuck: 8 threads, 100 waiting
the same, and then 93 more customers:             all eight done
```

**n tasks that wait hang n threads, and one more thread saves them all.** The extra one gives out the first number, that task ends, and so on. In general, if a task holds one thread and waits for another below it, and so on, m threads deep, then it takes n × (m − 1) + 1 threads. That's the same sum that the authors of HikariCP, a pool of database connections for Java, give for a thread that needs several connections at once. [[10]](#r10)

**The last line is the nasty one.** 80 threads were allowed, 100 places are in the queue, and only 8 of them are taken. The queue isn't full, so nobody starts thread 9. Only more customers can free this pool: 92 of them fill the queue, the 93rd gets thread 9, its number gets thread 10, and these two find the old slips at the front of the queue. So the same fault is a standstill on a quiet morning and a hiccup of some minutes on a busy one. A generous maximum is no protection, only luck.

**Why the tests don't find it**: with 7 tasks at a time everything works, also on 8 threads. It takes a full pool, and that usually comes on the day with the most customers. Two pools can do it to each other as well: tasks of A wait for B, tasks of B wait for A.

[Deadlock, HD-20](../../concurrency-challenges/deadlock/README.md#hd-20) has the same circle with connections, and the page around it those with locks.

Sources: [[10]](#r10)

<a id="st-22"></a>
## `ST-22` A Stuck Pool in a Thread Dump
<!-- Getting Stuck |  | How to recognize Thursday from the outside, with a tool that every JDK has -->
The program is alive, uses no processor time, writes nothing into its log, and answers nobody. The question is then: **what is each thread waiting for?** A thread dump lists all threads with the functions that they're in. For Java `jstack` prints it, for Python `py-spy dump` or `faulthandler`. This is one of the eight threads:

```text
$ python3 dump.py
"pool-1-thread-1"  waiting on condition
   java.lang.Thread.State: WAITING (parking)
	at jdk.internal.misc.Unsafe.park(java.base/Native Method)
	- parking to wait for  (a java.util.concurrent.FutureTask)
	at java.util.concurrent.locks.LockSupport.park(java.base/LockSupport.java:223)
	at java.util.concurrent.FutureTask.awaitDone(java.base/FutureTask.java:513)
	at java.util.concurrent.FutureTask.get(java.base/FutureTask.java:192)
	at Nested.lambda$main$0(Nested.java:39)
	at Nested$$Lambda.call(Unknown Source)
	at java.util.concurrent.FutureTask.run(java.base/FutureTask.java:330)
	at java.util.concurrent.ThreadPoolExecutor.runWorker(java.base/ThreadPoolExecutor.java:1090)
	at java.util.concurrent.ThreadPoolExecutor$Worker.run(java.base/ThreadPoolExecutor.java:614)
	at java.lang.Thread.runWith(java.base/Thread.java:1529)
	at java.lang.Thread.run(java.base/Thread.java:1516)

threads of the pool: 8, of them waiting in FutureTask.get called by a task: 8
deadlocks that jstack reports: 0
```

Read it from the bottom up. `ThreadPoolExecutor.runWorker`: a thread of a pool. `Nested.lambda`: a task of ours. `FutureTask.get`: it waits for a ticket. And all eight look the same. A healthy pool with nothing to do looks different: its threads wait in `ThreadPoolExecutor.getTask`, which means at the tray and not at the telephone.

**The last line matters.** `jstack` searches for deadlocks by itself, and here it finds none. It knows circles of locks. A thread that waits for a ticket holds no lock and could, as far as the tool knows, be freed by anybody.

Two numbers tell the same without a dump: all threads that exist are busy (8, although 80 are allowed), and the count of finished tasks has stopped moving ([LB-26](#lb-26)).

<a id="st-23"></a>
## `ST-23` Five Ways Out
<!-- Getting Stuck |  | Which cure fits which office, and where each of them loses -->
| Cure | In the office | Helps because | Where it loses |
|---|---|---|---|
| **Call the function directly** | Ismet stands up and writes the number himself | there's no second task to wait for | the parts no longer run at the same time. Often they never needed to |
| **Don't wait in the thread**: `thenCompose`, `await` | "Call me back when you have it" | the thread is free while the answer is on its way | the code has to be written that way from top to bottom |
| **A second pool** for the inner tasks | the desk for numbers | the two waits can't form a circle | only as long as the second pool never waits for the first |
| **Fewer waiting tasks than threads**: a counter lets in at most n − 1 | at most seven may call at once | one thread is always free for the inner work | the counter must cover every place that waits. And with one free thread the inner work goes one by one |
| **Do it yourself if nobody has begun** | Ismet takes his own slip out of the tray again and does it | a thread never waits for a task that nobody has | the pool has to know which slip belongs to which wait. Pools for [Fork-Join & Work Stealing](../../execution-models/fork-join-work-stealing/README.md) are built for it, and exercise 3 is one |

**What isn't a cure**: a time limit on `get()`. It ends the standstill, after the full wait, and with errors instead of results. Set one all the same, since it turns a program that hangs forever into one that complains. **More threads** help only if you can count the waiting tasks, and that count grows with your success.

**Let the program check it.** The rule "never wait for your own pool" can be tested at run time, as our pool does in [step 5](#by-30). Elasticsearch, a search engine in Java, added such a check in May 2024: an assertion that the thread which completes a future isn't from the same pool as the one that waits for it. The places that broke the rule at that time got a class with "Unsafe" in its name. [[11]](#r11)

Sources: [[11]](#r11)

<a id="lb-24"></a>
## `LB-24` Errors That Vanish
<!-- What Goes Wrong Quietly | Lost, left behind, unseen | Why a job can fail every night and nobody knows -->
A clerk gets a file that can't be done. They write "impossible" on the ticket, put it into the drawer, and take the next file. Nobody ever opens the drawer. That's `submit` without `get`, and it's the most common way in which a program loses errors. Four small runs in Java:

```text
$ python3 jrun.py Vanish.java
execute(bad), then a good one
   printed by pool-1-thread-1: form 12 is missing
   the next task runs on pool-1-thread-2
submit(bad), and nobody asks
   ticket: FAILED, printed: nothing
   get(): form 12 is missing
scheduleAtFixedRate, every 10 ms, the third run fails
   runs: 3, ticket: FAILED, printed: nothing
submit() on a full pool that throws old or new tasks away in silence
   DiscardPolicy        pool ended, ticket 2: SUCCESS, ticket 3: RUNNING
   DiscardOldestPolicy  pool ended, ticket 2: RUNNING, ticket 3: SUCCESS
```

- **`execute`** prints the error, and the thread dies of it. The next task runs on `pool-1-thread-2`. A pool whose tasks fail all the time is a pool that starts a thread for each task.
- **`submit`** says nothing at all. The error is in the ticket and waits there.
- **`scheduleAtFixedRate`** is the worst. After the first run that fails the job is **never started again**, and nobody is told. The manual says so: all later runs are suppressed. [[12]](#r12) A cleaning job that has run every night for a year stops on the day on which one row is odd, and it's found when the disk is full.
- **Thrown-away tasks** leave tickets that never settle. The pool has ended, and the ticket says `RUNNING`.

What to do: ask every ticket (`get`, `result()`), or catch and log everything **inside** the task, as its outermost line. For a scheduled job the `try` around the whole body is what keeps it alive. In Python `concurrent.futures` is as silent as `submit` in Java.

Sources: [[12]](#r12)

<a id="lb-25"></a>
## `LB-25` What a Task Leaves Behind
<!-- What Goes Wrong Quietly |  | How the next customer finds Zdenka's name on the desk -->
Clerks stay, and that's the point of a pool. So whatever a clerk leaves on the desk is still there when the next file comes. Programs like to put things "on the desk": who's logged in, which language, which transaction. Java calls such a place a `ThreadLocal`, Python `threading.local()`: a variable of which each thread has its own.

```text
$ python3 jrun.py Leftover.java
nobody tidies up
  file 109     finds: customer null, thread name pool-1-thread-1, interrupt flag false
  file 110     finds: customer Zdenka, thread name clerk for Zdenka, interrupt flag false
with remove() in a finally
  file 109     finds: customer null, thread name pool-2-thread-1, interrupt flag false
  file 110     finds: customer null, thread name pool-2-thread-1, interrupt flag false
```

**File 110 finds Zdenka.** If the program asks the desk "who's the customer?" and shows the page, then a stranger sees her appointments. The fault is there all the time and shows only when a task forgets to write its own name, for example because it failed before that line.

The pool tidies up one thing, the interrupt flag: before each task it's cleared, unless the pool is being stopped. [[6]](#r6) Everything else is yours. **Whoever sets it takes it away again, in a `finally`**, or in the pool's hook `afterExecute`, which sees every task. The forgotten value also keeps its memory for as long as the thread lives, and in a pool that's as long as the program.

The opposite happens as well: a value that you count on **isn't** there, because the task runs on another thread than the one which handed it over. Trace numbers in logs get lost like that. Take what the task needs into the task, as an argument.

Sources: [[6]](#r6)

<a id="lb-26"></a>
## `LB-26` Numbers to Watch
<!-- What Goes Wrong Quietly |  | Five numbers that tell a busy pool from a stuck one -->
From outside, all bad days look alike: slow. Java's pool prints its own state in one line, and you've seen it above: `Running, pool size = 80, active threads = 80, queued tasks = 100, completed tasks = 0`. Add two that it doesn't have, the refusals and the time that tasks wait in the queue, and the picture is complete:

| Threads busy | Queue | Finished tasks | Cores | What it is |
|---|---|---|---|---|
| 8 of 80 | grows | go on, 160/s | nearly idle | the queue comes before the maximum ([FU-11](#fu-11)) |
| all | full | go on, but slowly | nearly idle | the other computer has become slow. Look there, not here |
| all | grows | go on at full speed | full | more work than the cores can do. More threads won't help |
| all that exist, which may be 8 of 80 | anything above 0 | **stand still** | idle | waiting for its own pool, or for somebody without a time limit: take a dump |
| 0 | grows | stand still | idle | nobody takes tasks any more: the threads have died, or the job that starts them has |

- **What tells the first row from the fourth is the count of finished tasks.** Thursday shows 8 of 80 threads as well, and nothing moves.
- **The age of the oldest waiting task says more than the length of the queue.** 100 tasks are 63 ms at 1,600/s and 625 ms at 160/s.
- **Watch the refusals as a rate.** A pool without a limit always shows 0 there, and that isn't good news.
- **An average of "threads busy" hides the peaks.** A pool that's full for 5 seconds of each minute and nearly empty for the rest shows about 10 %, and refuses people every minute.

<a id="rc-27"></a>
## `RC-27` Oracle: 2,048 Connections, Then 96
<!-- Real Cases | What it cost others | How a program got 50 times faster because somebody took workers away -->
**What people saw.** The group for real-world performance at Oracle filmed a demonstration with a web application and its database. The answers took about 100 ms. Then they changed one single setting, the size of the connection pool, and the answers took about 2 ms. The authors of HikariCP retell it on their page "About Pool Sizing". [[10]](#r10)

**What happened inside.** The setting went from 2,048 connections **down** to 96. Each connection is a worker at the database: it has a query in hand, and wants a core or the disk for it. 2,048 workers don't make more cores. They take turns on the same ones and stand in line for the same disks, and each change from one to the next takes time as well. That's the explanation in HikariCP's text. What was measured inside the database isn't in it. It's the corridor in front of the booths.

**The cause** was the idea that whoever wants to serve more people needs more connections. The page works it out for a small server with 4 cores and a hard disk: connections = cores × 2 + disks = 4 × 2 + 1 = 9. The formula comes from the PostgreSQL project, and it's meant as a place to start, before you measure. How well it fits databases on fast solid-state drives hasn't been analyzed, says the text from PostgreSQL that the page quotes. Its authors would call even 96 too many, unless the server has 16 or 32 cores.

**What to take from it.** The other requests didn't disappear. They waited **in front** of the pool, where a waiting request holds nothing in the database, and not inside, where everybody who waits is in the way. Their callers' time runs all the same. The page puts it as an axiom: a small pool, and threads that wait for its connections. The numbers belong to that demonstration. We read them in HikariCP's text and haven't checked them in the film.

**In the language of the scene**: Leocadia sent 220 of the three hundred home, and the eight booths did the same work without a crowd in the corridor.

Sources: [[10]](#r10)

<a id="rc-28"></a>
## `RC-28` Woowa Brothers: Each Needs Two (2020)
<!-- Real Cases |  | How sixteen threads and ten connections stopped a message service -->
**What people saw.** Woowa Brothers run Baemin, a large service for food delivery in South Korea. Their platform for messages had an outage. Threads that wanted to write a message into the database got no connection for 30 seconds and then an error, `SQLTransientConnectionException`. Now and then one got through. The engineer Lee Jae-hun told the case on the company's blog in February 2020, in two parts. The date of the outage isn't in them. [[13]](#r13)[[14]](#r14)

**What happened inside.** The service had 4 cores, 16 threads and a pool of 10 connections. Everybody thought that a thread needs one connection to save one message. It needed two:

```mermaid
sequenceDiagram
    participant T as 10 of 16 threads
    participant P as Pool (10 connections)
    T->>P: one connection each, please
    P-->>T: here you are (0 left)
    Note over T: begin a transaction,<br/>need a number for<br/>the new message
    T->>P: a second one each, please
    Note over T,P: nobody gives one back,<br/>because all of them<br/>are waiting for one
    P-->>T: error after 30 s
```
*Figure 20: Thursday with connections in place of clerks. The six other threads wait as well.*

**The cause** was one annotation in the code: `@GeneratedValue(strategy = GenerationType.AUTO)`. It leaves it to the library Hibernate how a new row gets its number. With MySQL it kept the next number in a table of its own, `hibernate_sequence`, and fetched it in a **second transaction on a second connection**, while the first was held. On ordinary days not all threads save at the same time, and then it works. Under load it stopped.

**What was changed.** The authors had the formula from HikariCP's page: 16 × (2 − 1) + 1 = 17 connections are the least with which it can't hang. They took 16 × (2 − 1) + 16 / 2 = 24, for speed, and wrote that they still had to test further. And they set the library so that it fetches numbers in blocks (its "pooled-lotl" way), which makes the second connection rare.

**In the language of the scene**: ten clerks each held one telephone and waited for a second one, and there were only ten telephones.

Sources: [[13]](#r13)[[14]](#r14)

<a id="rc-29"></a>
## `RC-29` Java in a Container: How Many Cores?
<!-- Real Cases |  | How the same program counted 1, 32 and 2 processors on the same computer -->
**What people saw.** Many pools take their size from one question: `Runtime.availableProcessors()`. In a container the answer was odd. The JDK's developers wrote down three starts of the same program on the same computer with 32 processors, with a different share of the computer each time: [[15]](#r15)

| Start | Processors that Java counted | Threads in its common pool (cores − 1, at least 1) |
|---|---:|---:|
| `docker run --cpu-shares=512` | 1 | 1 |
| `docker run --cpu-shares=1024` | 32 | 31 |
| `docker run --cpu-shares=2048` | 2 | 1 |

Twice the share, and sixteen times fewer processors.

**What happened inside.** This is the second half of a longer story:

1. **At first Java didn't know about containers.** It asked the operating system and got the processors of the whole computer. A program that was allowed 2 of 64 cores built its pools for 64.
2. **JDK 10 learned to look** (also Java 8 since update 191, in October 2018). It worked out the count from the container's cpu sets, its quota and its shares. [[16]](#r16)
3. **The shares were a misunderstanding.** A quota is a ceiling: "no more than 1.5 cores". A share is a weight, "twice as much as one with half the number", and it counts only when the computer is full. Kubernetes, a system that spreads containers over many computers, uses it for the **least** that a container is promised. Java read it as the **most** that it may have, divided by 1,024. And it took exactly 1,024 for "nothing set", since that's Docker's default.
4. **JDK 19 stopped looking at shares**, in September 2022. The change was also brought to the older lines, to 11.0.17 for example. [[17]](#r17)[[18]](#r18)

**The cause** was a number whose meaning wasn't in the number. A lower limit was read as an upper one.

**What was changed, and what it means for you.** Today only the sets and the quota count, and a quota is rounded up: 1.5 cores are counted as 2. [[19]](#r19) A container with a share and **no quota** now sees all processors of its host, so its default pools can have grown with an update that nobody connected with pools. If you know the right number, say it: `-XX:ActiveProcessorCount=2` for the whole program, or the size of each pool by hand. And print the count into the log at the start.

**In the language of the scene**: Leocadia hired clerks for the number of booths in the building. Then for the number on her lease. And one word in the lease meant "at least", and she'd read "at most".

Sources: [[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)[[19]](#r19)

# Build your own
A pool in five steps, about 150 lines of Python 3.9 or newer, nothing to install. You need one folder for all files.

<a id="by-30"></a>
## `BY-30` Pool in Five Steps
<!-- Build Your Own | From one clerk to an office | Queue, limit, tickets, and the call to the own office -->
**Step 1: one clerk.** You've seen it in [OW-05](#ow-05): a loop, a tray and a bell. Save it as `step1.py`.

**Step 2: a crew, and an end.** The loop moves into a class. New are any number of clerks, `busy`, which counts those at work, and `close()`. A clerk goes home when the office is closed **and** the tray is empty. And a bad file doesn't end the loop any more: the error is printed, and the clerk goes on.

```python
# Step 2: a pool with any number of clerks, and an end. Run: python3 step2.py
import sys
import threading
import time
from collections import deque


class Pool:
    def __init__(self, clerks):
        if clerks < 1:
            raise ValueError("an office needs at least one clerk")
        self.tray, self.busy, self.open = deque(), 0, True
        self.news = threading.Condition()
        self.clerks = [threading.Thread(target=self.work, name=f"clerk-{i + 1}", daemon=True) for i in range(clerks)]
        for clerk in self.clerks:
            clerk.start()

    def submit(self, job):
        with self.news:
            if not self.open:
                raise RuntimeError("the office is closed")
            self.tray.append(job)
            self.news.notify()

    def work(self):
        while True:
            with self.news:
                while not self.tray and self.open:
                    self.news.wait()
                if not self.tray:
                    return                      # closed, and nothing is left: go home
                job = self.tray.popleft()
                self.busy += 1
            try:
                job()
            except BaseException as error:      # a bad file doesn't send the clerk home
                print(f"{threading.current_thread().name}: {error!r}", file=sys.stderr)
            finally:
                with self.news:
                    self.busy -= 1

    def close(self):
        with self.news:
            self.open = False                   # nothing new ...
            self.news.notify_all()
        for clerk in self.clerks:
            clerk.join()                        # ... and we wait until all that's here is done


if __name__ == "__main__":
    pool, count, seen = Pool(8), threading.Lock(), []
    now = most = 0

    def file():
        global now, most
        with count:
            now += 1
            most = max(most, now)
            seen.append(threading.current_thread().name)
        time.sleep(0.05)                        # 5 ms of talking and 45 of music, here all of it asleep
        with count:
            now -= 1

    for _ in range(100):
        pool.submit(file)
    pool.close()
    print(f"{len(seen)} files, {len(set(seen))} clerks, never more than {most} files at once")
    try:
        pool.submit(file)
    except RuntimeError as error:
        print("file 101:", error)
```

```text
$ python3 step2.py
100 files, 8 clerks, never more than 8 files at once
file 101: the office is closed
```

**Step 3: a limit and four answers.** `Office` replaces only `submit`. The line that's easy to get wrong is the one with `free`. In this office every file goes through the tray, also when a clerk is free: it lies there for a moment until the clerk has heard the bell and takes it. Such a file isn't really waiting. So the tray may hold as many files as the limit says **plus one for each free clerk**. Whoever forgets that refuses files while clerks yawn.

```python
# Step 3: a tray with a limit, and four answers when it's full. Run: python3 step3.py
import threading
from step2 import Pool


class Full(Exception):
    pass


class Office(Pool):
    ANSWERS = "refuse", "caller_runs", "drop_new", "drop_old"

    def __init__(self, clerks, limit, when_full="refuse"):
        if limit < 0 or when_full not in self.ANSWERS:
            raise ValueError("the limit is 0 or more, the answer one of " + ", ".join(self.ANSWERS))
        self.limit, self.when_full = limit, when_full
        super().__init__(clerks)

    def submit(self, job):
        with self.news:
            if not self.open:
                raise RuntimeError("the office is closed")
            free = len(self.clerks) - self.busy             # a free clerk is a place, too
            full = len(self.tray) >= self.limit + free
            out = None
            if full and self.when_full == "drop_old" and self.tray:
                out, full = self.tray.popleft(), False
            if not full:
                self.tray.append(job)
                self.news.notify()
        if full and self.when_full == "caller_runs":
            job()                                           # whoever brings the file does it, outside the lock
        elif full and self.when_full == "drop_new":
            out = job
        elif full:
            raise Full(f"{len(self.clerks)} at work, {self.limit} waiting")
        if out is not None and hasattr(out, "dropped"):
            out.dropped()                                   # step 4 uses this


def day(when_full):
    office, gate, all_in, log = Office(2, 2, when_full), threading.Event(), threading.Semaphore(0), []

    def file(number):
        if threading.current_thread() is threading.main_thread():
            log.append(f"{number} by the customer")
            return
        all_in.release()
        gate.wait()
        log.append(str(number))

    for number in range(1, 7):                              # 2 clerks, a tray for 2, and 6 files
        try:
            office.submit(lambda n=number: file(n))
        except Full as error:
            log.append(f"{number} refused")
        if number <= 2:
            all_in.acquire()                                # wait until the clerk has it on the desk
    before = len(log)
    gate.set()
    office.close()
    print(f"{when_full:12} at the door: {', '.join(log[:before]) or 'nothing':38} done by clerks: {', '.join(sorted(log[before:]))}")


if __name__ == "__main__":
    for answer in Office.ANSWERS:
        day(answer)
```

`python3 step3.py` prints the four lines that you've seen in [FU-12](#fu-12): six files come to an office with room for four.

**Step 4: a ticket.** Now nothing gets lost: a result, an error and a file that's thrown out of the tray all land in the ticket.

```python
# Step 4: a ticket for every file, so that no error gets lost. Run: python3 step4.py
import threading
from step3 import Full, Office


class Ticket:
    def __init__(self):
        self.settled, self.value, self.error = threading.Event(), None, None

    def settle(self, value=None, error=None):
        self.value, self.error = value, error
        self.settled.set()

    def wait(self, limit=None):
        if not self.settled.wait(limit):
            raise TimeoutError(f"nothing after {limit} s")
        if self.error is not None:
            raise self.error
        return self.value


class TicketOffice(Office):
    def ask(self, work, *args):
        ticket = Ticket()

        def job():
            try:
                ticket.settle(work(*args))
            except BaseException as error:
                ticket.settle(error=error)      # not printed, not swallowed: it waits for whoever asks

        job.dropped = lambda: ticket.settle(error=Full("thrown out of the tray"))
        ticket.job = job                        # exercise 3 uses this
        self.submit(job)
        return ticket


if __name__ == "__main__":
    office = TicketOffice(clerks=2, limit=10)
    good, bad = office.ask(divmod, 50, 8), office.ask(divmod, 50, 0)
    print("good:", good.wait())
    try:
        bad.wait()
    except ZeroDivisionError as error:
        print("bad: ", type(error).__name__)
    office.close()
```

```text
$ python3 step4.py
good: (6, 2)
bad:  ZeroDivisionError
```

**Step 5: the call to the own office.** `morning` builds Thursday: all files have begun before the first of them calls. The guard is the new idea. A ticket that knows its office refuses to be waited for by one of its own clerks.

```python
# Step 5: a clerk who calls the own office. Run: python3 step5.py CLERKS FILES [guard]
import sys
import threading
from step4 import Ticket, TicketOffice


class GuardedTicket(Ticket):
    office = None

    def wait(self, limit=None):
        if threading.current_thread() in self.office.clerks and not self.settled.is_set():
            raise RuntimeError("a clerk would wait for the own office")
        return super().wait(limit)


def morning(clerks, files, guard=False):
    office, gate = TicketOffice(clerks, limit=100), threading.Barrier(files)

    def question():
        gate.wait(5)                                    # the bad moment: all have begun before anybody calls
        call = office.ask(lambda: "stamp")
        if guard:
            call.__class__, call.office = GuardedTicket, office
        return call.wait()

    tickets = [office.ask(question) for _ in range(files)]
    try:
        answers = [ticket.wait(2) for ticket in tickets]
        return f"{len(answers)} files done"
    except TimeoutError:
        done = sum(ticket.settled.is_set() for ticket in tickets)
        return f"STUCK: {office.busy} clerks at work, {len(office.tray)} calls in the tray, {done} files done"
    except RuntimeError as error:
        return f"refused: {error}"


if __name__ == "__main__":
    words = sys.argv[1:]
    if len(words) not in (2, 3) or not all(w in map(str, range(1, 51)) for w in words[:2]) or words[2:] not in ([], ["guard"]) or int(words[0]) < int(words[1]):
        sys.exit("usage: python3 step5.py CLERKS FILES [guard], with 1 to 50 clerks and at most as many files")
    print(f"{words[0]} clerks, {words[1]} files with a question: {morning(int(words[0]), int(words[1]), len(words) == 3)}")
```

Eight clerks and eight files, then nine clerks, then eight again with the guard:

```text
$ python3 step5.py 8 8
8 clerks, 8 files with a question: STUCK: 8 clerks at work, 8 calls in the tray, 0 files done
```

```text
$ python3 step5.py 9 8
9 clerks, 8 files with a question: 8 files done
```

```text
$ python3 step5.py 8 8 guard
8 clerks, 8 files with a question: refused: a clerk would wait for the own office
```

The guard doesn't make the office work. It turns a standstill into an error with a line number, on the first day on which somebody writes such a call, and not on the day with the most customers.

<a id="by-31"></a>
## `BY-31` Test Against a Plain List
<!-- Build Your Own |  | How to test a program with threads without hoping for luck -->
A pool that works on your laptop has shown very little. `check.py` compares it with something so simple that you can check it by reading: a list, without any thread.

```python
def plain(clerks, limit, files):
    """What should happen, without any thread: files in hand, files in the tray, files refused, order of starts."""
    hand, tray, refused = [], [], []
    for file in range(1, files + 1):
        (hand if len(hand) < clerks else tray if len(tray) < limit else refused).append(file)
    first, waiting, starts = list(hand), list(tray), []
    while hand:
        hand.remove(min(hand))                  # the clerk with the lowest number is finished first ...
        if tray:
            starts.append(tray[0])              # ... and takes the file that has waited longest
            hand.append(tray.pop(0))
    return first, waiting, refused, starts
```

The other half gives a real `Office` the same files, and each file waits for its own signal. So the program decides which clerk is finished next, and no luck is involved. It tries 1 to 3 clerks, a limit of 0 to 3 and 1 to 6 files:

```text
$ python3 check.py
72 settings tried, 0 differ from the plain list
closing time after a bad file, with 1, 2 and 3 clerks: 4 of 4 files done, 5 of 5 files done, 6 of 6 files done
```

Would the test notice anything? Give it the mistake from step 3, an office that counts only the tray:

```text
$ python3 check.py mistake
72 settings tried, 18 differ from the plain list
first: 1 clerk, limit 0, 1 file: should refuse [], refused [1]
```

All 18 are settings with a limit of 0: then this office never takes a file, although its clerks have nothing to do. With a limit of 1 the mistake hides here, because the test waits until a clerk has begun before it brings the next file. A test only finds what it lets happen.

That goes for the 72 settings, too: none of them has a bad file, and none closes the office while something lies in the tray. So the last line of the first run does both. Take the `except` out of step 2, or let the clerks go home without a look into the tray, and the 72 settings still pass. Only the evening finds it.

<a id="by-32"></a>
## `BY-32` Break It
<!-- Build Your Own |  | Four accidents to cause on purpose -->
- **Thursday**: STUCK above. Try `python3 step5.py 8 7`: with one file less, everything works. That's your test environment.
- **The flood**: `python3 overload.py 5000`, next to this page, for callers who wait five seconds. Now the pool without a limit serves all 20,000, and the limit of 100 has turned away 3,900 people for nothing. A limit is worth what your callers' patience is worth.
- **The lost clerk**: [lost.py](./build/lost.py) gives a bad and a good file to an office with one clerk, first without the `except` of step 2 and then with it. Without it `close()` comes back as if all were well, and the good file was never done:

```text
$ python3 lost.py
clerk-1 is gone: ZeroDivisionError('division by zero')
Fragile: closed, files left in the tray: 1
clerk-1: ZeroDivisionError('division by zero')
the good file is done
Pool: closed, files left in the tray: 0
```

- **The silent drop**: [drop.py](./build/drop.py) takes away the line with `job.dropped` in step 4. Without a time limit the owner would wait forever, as with Java's `DiscardOldestPolicy`:

```text
$ python3 drop.py
Silent: the owner of the old file hears: nothing after 0.5 s
TicketOffice: the owner of the old file hears: thrown out of the tray
```

<a id="by-33"></a>
## `BY-33` Exercises
<!-- Build Your Own |  | From a sum to a clerk who helps -->
**1. (easy)** A server has 4 cores. A task computes for 2 ms and waits for 18. How many threads fill the cores, and how many tasks/s is that? The service behind it takes only 25 tasks at a time. What now?

<details><summary>Answer</summary>

4 × (1 + 18 / 2) = 40 threads, and 4 / 0.002 = 2,000 tasks/s. Check: 40 threads / 0.020 s = 2,000/s as well.

With 25 at a time the service ends it at 25 / 0.020 = 1,250/s. So 25 threads are enough, and the cores are busy for 1,250 × 0.002 / 4 = 62.5 %. If two servers share the service, each gets 12 or 13.

</details>

**2. (medium)** Java, core 2, maximum 5, a queue with 3 places, 9 tasks at once, none of them ends. What happens to each? Write it down first, and then let the program answer.

<details><summary>Answer</summary>

```text
$ python3 ex2.py 2 5 3 9
task 1: new thread, runs at once
task 2: new thread, runs at once
task 3: waits in the queue
task 4: waits in the queue
task 5: waits in the queue
task 6: new thread, runs at once
task 7: new thread, runs at once
task 8: new thread, runs at once
task 9: refused
```

Tasks 3, 4 and 5 are the oldest that aren't running, and they're the last to run. The program is [ex2.py](./build/ex2.py), and it takes other numbers too.

</details>

**3. (hard)** Write an office in which a clerk who waits for the own office does that call himself if nobody has begun it. It has to work with a single clerk, too, and with files that wait for files that wait for files.

<details><summary>Answer</summary>

```python
class HelpfulOffice(TicketOffice):
    def wait_for(self, ticket):
        if threading.current_thread() in self.clerks:
            with self.news:
                mine = ticket.job in self.tray
                if mine:
                    self.tray.remove(ticket.job)
            if mine:                            # nobody had begun it, so I do it myself
                ticket.job()
        return ticket.wait()                    # done already, or in somebody's hands
```

```text
$ python3 ex3.py
clerks: 1, 50 rounds of 63 files that wait for each other, all done
clerks: 2, 50 rounds of 63 files that wait for each other, all done
clerks: 3, 50 rounds of 63 files that wait for each other, all done
clerks: 8, 50 rounds of 63 files that wait for each other, all done
clerks: 1, 3,000 files with two calls each: 9000 done
```

Why it can't hang: a slip that isn't in the tray any more is in somebody's hands, and that somebody follows the same rule. It holds as long as everybody waits only for calls of their own. It's tempting to do **any** slip from the tray while waiting. Then the half-finished files pile up on one desk as high as the tray is long, and a few thousand of them are more than Python's stack can carry. The price here is the search through the tray, which gets slow if it's long. The whole file is [ex3.py](./build/ex3.py).

</details>

**4. (hard)** Give `close()` a time limit. When it's over, nobody may wait forever for a ticket, and the caller learns how many clerks are still at work.

<details><summary>Answer</summary>

```python
class PunctualOffice(TicketOffice):
    def close(self, limit=None):
        """Finish for `limit` seconds. Then empty the tray, tell the tickets, and return how many clerks still work."""
        with self.news:
            self.open = False
            self.news.notify_all()
        end = None if limit is None else time.monotonic() + limit
        for clerk in self.clerks:
            clerk.join(None if end is None else max(0, end - time.monotonic()))
        with self.news:
            left = list(self.tray)
            self.tray.clear()
        for job in left:
            job.dropped()
        return sum(clerk.is_alive() for clerk in self.clerks)
```

```text
$ python3 ex4.py
clerks still at work after closing time: 2
slip: thrown out of the tray
slip: thrown out of the tray
slip: thrown out of the tray
and once the calls are over: 0
```

One time limit for all clerks together, not one for each: otherwise eighty deaf tasks take eighty times as long. The clerks are daemon threads, so the program can end although one of them hangs. What it held in its hands is then lost. The whole file is [ex4.py](./build/ex4.py).

</details>

The page's other programs are in the same folder as this text: `office.py monday` and `office.py wednesday` (the times of the scene), `rules.py`, `overload.py`, `limited.py`, `rate.py`, `cost.py`, `dump.py`, and `jrun.py`, which starts the Java files.

# Reference
What people get wrong, the formulas, the words, and the sources.

<a id="rf-34"></a>
## `RF-34` What People Get Wrong
<!-- Reference | To look up | Nine sentences that sound right -->
| People say | It's rather like this |
|---|---|
| "More threads, more speed." | Up to the point at which the cores or the partner are full. After that each task gets slower, and nothing more gets done ([MT-19](#mt-19)). |
| "`maximumPoolSize=80` gives me up to 80 threads." | Only once the queue is full. If it has no limit, never ([FU-11](#fu-11)). |
| "First come, first served." | In the queue, yes. The task that finds it full overtakes everybody in it ([SM-16](#sm-16)). |
| "A pool saves the cost of starting threads." | Some tens of µs per task. What it really gives you is a limit ([OW-06](#ow-06)). |
| "A longer queue makes us safer." | It helps against a short rush. Against a lasting one it makes every answer late ([FU-13](#fu-13)). |
| "It can't be a deadlock, we have no locks." | A task that waits for its own pool needs none, and `jstack` doesn't report it ([ST-22](#st-22)). |
| "If a task fails, I'll see it in the log." | With `execute`, yes. With `submit` only if somebody asks the ticket ([LB-24](#lb-24)). |
| "`shutdownNow()` stops everything now." | It asks. A task that doesn't listen goes on ([GO-14](#go-14)). |
| "The default size will be fine." | It was chosen by somebody who doesn't know your tasks, and it may count the wrong cores ([GO-15](#go-15), [RC-29](#rc-29)). |

<a id="rf-35"></a>
## `RF-35` Formulas & Glossary
<!-- Reference |  | The sums of this page and its words -->
| Sum | Formula | Here |
|---|---|---|
| Threads that fill the cores | cores × (1 + waiting / computing) | 8 × (1 + 45 / 5) = 80 |
| Threads for the tasks that arrive | arrivals/s × time of a task | 1,000 × 0.050 = 50 |
| Most that the cores can do | cores / computing time | 8 / 0.005 = 1,600/s |
| Most that the threads can do | threads / time of a task | 8 / 0.050 = 160/s |
| Longest wait in the queue | places / tasks finished per second | 100 / 1,600 = 63 ms |
| Until a queue without a limit makes all answers late | (patience − time of a task) × rate / (arrivals − rate) | 0.95 × 1,600 / 400 = 3.8 s |
| Threads that can't hang | waiting tasks × (depth − 1) + 1 | 8 × (2 − 1) + 1 = 9 |

| Word | Meaning |
|---|---|
| Bounded queue | a queue with a limit |
| Common pool | the pool that a whole Java program shares by default |
| Core size | how many threads a Java pool keeps even when there's nothing to do |
| CPU-bound, I/O-bound | limited by computing, limited by waiting for others |
| Daemon thread | a thread that doesn't keep the program alive |
| Interrupt | the request to a running thread to stop |
| Saturated | all threads are busy and the queue is full |

<a id="rf-36"></a>
## `RF-36` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Brian Goetz and others, *Java Concurrency in Practice*, Addison-Wesley 2006, section 8.2, the formula for the size of a pool. Section 8.1.1 names the thread starvation deadlock | `lit` |
| <a id="r2"></a>2 | Python 3 documentation, Glossary, "global interpreter lock" [link](https://docs.python.org/3/glossary.html) | `read` |
| <a id="r3"></a>3 | Netflix, `concurrency-limits`, README [link](https://raw.githubusercontent.com/Netflix/concurrency-limits/78a74b9878d38c4c048b0304ce12a162ab7b7222/README.md) | `read` |
| <a id="r4"></a>4 | Spring Boot Reference, "Task Execution and Scheduling" [link](https://docs.spring.io/spring-boot/reference/features/task-execution-and-scheduling.html) | `read` |
| <a id="r5"></a>5 | Apache Tomcat 11.0.0, `TaskQueue.java` [link](https://raw.githubusercontent.com/apache/tomcat/11.0.0/java/org/apache/tomcat/util/threads/TaskQueue.java) | `read` |
| <a id="r6"></a>6 | OpenJDK 26, `ThreadPoolExecutor.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/concurrent/ThreadPoolExecutor.java). `Executors.java` and `ForkJoinPool.java` of the same version were read in the installed JDK | `read` |
| <a id="r7"></a>7 | Python 3 documentation, `concurrent.futures` [link](https://docs.python.org/3/library/concurrent.futures.html), and its source at 3.15.0 [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/concurrent/futures/thread.py) | `read` |
| <a id="r8"></a>8 | Apache Tomcat 11, "The HTTP Connector" [link](https://tomcat.apache.org/tomcat-11.0-doc/config/http.html) | `read` |
| <a id="r9"></a>9 | libuv documentation, "Thread pool work scheduling" [link](https://docs.libuv.org/en/v1.x/threadpool.html) | `read` |
| <a id="r10"></a>10 | HikariCP wiki, "About Pool Sizing" [link](https://raw.githubusercontent.com/wiki/brettwooldridge/HikariCP/About-Pool-Sizing.md) | `read` |
| <a id="r11"></a>11 | Elasticsearch, pull request 108934, May 2024 [link](https://api.github.com/repos/elastic/elasticsearch/pulls/108934) | `read` |
| <a id="r12"></a>12 | Java SE 26 API, `ScheduledExecutorService` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/concurrent/ScheduledExecutorService.html) | `read` |
| <a id="r13"></a>13 | Lee Jae-hun, Woowa Brothers tech blog, "Escaping from the HikariCP dead lock", part 1 (in Korean), 6 February 2020 [link](https://techblog.woowahan.com/2664/) | `read` |
| <a id="r14"></a>14 | The same, part 2, "In practice" (in Korean), 6 February 2020 [link](https://techblog.woowahan.com/2663/) | `read` |
| <a id="r15"></a>15 | OpenJDK, JDK-8281571, "Do not use CPU Shares to compute active processor count", the request that explains the change [link](https://bugs.openjdk.org/browse/JDK-8281571) | `read` |
| <a id="r16"></a>16 | Oracle, Java SE 8 Update 191 Release Notes, "Java Improvements for Docker Containers" [link](https://www.oracle.com/java/technologies/javase/8u191-relnotes.html) | `read` |
| <a id="r17"></a>17 | Oracle, JDK 19 Release Notes, "CPU Shares Ignored When Computing Active Processor Count" [link](https://www.oracle.com/java/technologies/javase/19all-relnotes.html). The day of its release, 20 September 2022, is on OpenJDK's page [link](https://openjdk.org/projects/jdk/19/) | `read` |
| <a id="r18"></a>18 | OpenJDK, JDK-8281181, with the list of versions that got the change [link](https://bugs.openjdk.org/browse/JDK-8281181) | `read` |
| <a id="r19"></a>19 | OpenJDK 26, `cgroupUtil_linux.cpp` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/os/linux/cgroupUtil_linux.cpp) | `read` |
