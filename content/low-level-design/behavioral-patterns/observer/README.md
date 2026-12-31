<!-- HP-05.52 | deep | M -->
# Observer
`HP-05.52` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns · about 68 minutes

Observer is a list of people who want to be called when something changes. Nearly every button, every live chart and every form that checks itself while you type works this way. After this page you can explain at dinner why one talkative person makes everybody else wait, say which listeners a loop skips and why, find windows that were closed long ago and still work, and build a subject that survives its listeners.

**Needs**: nothing for Level 1. For Level 2, [Interfaces](../../building-blocks/interfaces/README.md) helps. **Leads to**: [Publish/Subscribe](../../../distributed-systems/messaging-models/publish-subscribe/README.md), [Event Loop](../../execution-models/event-loop/README.md), [Mediator](../mediator/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 11 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Ice Warden's Sheet</a></td><td>Why Halvor calls six people instead of answering forty-two calls</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">First Good Morning</a></td><td>How one man is never called, although his name is on the sheet</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Van on the Ice</a></td><td>How the last call of the day can be the oldest news</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">Observer</a></td><td>The same sheet inside a computer, and the eight words for it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 11 minutes</td></tr>
    <!-- Subject & Listeners -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Subject & Listeners</h3>
    <h8>From paper to code</h8></td>
    <td nowrap><code>SN-05</code></td><td><a href="#sn-05">Subscribe & Notify</a></td><td>How the whole pattern fits into one loop</td></tr>
    <tr><td nowrap><code>SN-06</code></td><td><a href="#sn-06">Push, Pull & Latest Value</a></td><td>What to say in the call: the value, the change, or only that there is one</td></tr>
    <tr><td nowrap><code>SN-07</code></td><td><a href="#sn-07">Slow Listeners</a></td><td>Who pays for Agda's knee, and three ways to make it cheaper</td></tr>
    <tr><td nowrap><code>SN-08</code></td><td><a href="#sn-08">Subscription Handles</a></td><td>Three ways to leave, and the one that quietly does nothing</td></tr>
    <tr><td nowrap><code>SN-09</code></td><td><a href="#sn-09">Direct Call, Observer or Broker</a></td><td>When the sheet is right, when it's too much, and when it's too little</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 34 minutes</td></tr>
    <!-- One Round -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>One Round</h3>
    <h8>Seventeen milliseconds</h8></td>
    <td nowrap><code>CL-10</code></td><td><a href="#cl-10">A Round in Slow Motion</a></td><td>How Imre slips under the finger of a for loop</td></tr>
    <tr><td nowrap><code>CL-11</code></td><td><a href="#cl-11">All 55 Rounds</a></td><td>Who is skipped, who is called too late, and which loop has no fault at all</td></tr>
    <tr><td nowrap><code>CL-12</code></td><td><a href="#cl-12">EventEmitter, EventTarget & ArrayList</a></td><td>What three real libraries do in the same 55 rounds</td></tr>
    <tr><td nowrap><code>CL-13</code></td><td><a href="#cl-13">Listener Exceptions</a></td><td>What the others hear when Spain shouts, and who should decide it</td></tr>
    <tr><td nowrap><code>CL-14</code></td><td><a href="#cl-14">Nested Notifications</a></td><td>Why Tordis hears the old news last, and three ways to order two rounds</td></tr>
    <tr><td nowrap><code>CL-15</code></td><td><a href="#cl-15">Callbacks Under Locks</a></td><td>How a call to a stranger stops a program forever</td></tr>
    <!-- Life & Death -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Life & Death</h3>
    <h8>500 closed windows</h8></td>
    <td nowrap><code>LT-16</code></td><td><a href="#lt-16">Lapsed Listener Leak</a></td><td>What a number in Spain weighs, and what it costs at each change</td></tr>
    <tr><td nowrap><code>LT-17</code></td><td><a href="#lt-17">Weak Listeners</a></td><td>A cure that sounds perfect, and dies at once if you use it wrongly</td></tr>
    <tr><td nowrap><code>LT-18</code></td><td><a href="#lt-18">Finding Forgotten Listeners</a></td><td>How a program can say by itself that too many are on the sheet</td></tr>
    <!-- Values of Values -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Values of Values</h3>
    <h8>A sign that depends on two values</h8></td>
    <td nowrap><code>DG-19</code></td><td><a href="#dg-19">Glitches in Diamonds</a></td><td>How a sign shows something that was never true</td></tr>
    <tr><td nowrap><code>DG-20</code></td><td><a href="#dg-20">Signals</a></td><td>How reading a value subscribes to it, and why frameworks came back to it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A page that could hardly be scrolled</h8></td>
    <td nowrap><code>RC-21</code></td><td><a href="#rc-21">Twitter: A Listener at Every Scroll (2011)</a></td><td>How a small change elsewhere made a busy listener unbearable</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">VS Code: 197 Slips (2024)</a></td><td>How the handle itself kept the closed window alive</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From a loop to a subject you can trust</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Subject in Three Steps</a></td><td>What to type, and what each step can do</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It: Imre Comes Back</a></td><td>What an argument without an end does to each of the three subjects</td></tr>
    <tr><td nowrap><code>BY-25</code></td><td><a href="#by-25">Exercises</a></td><td>Three small extensions with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-26</code></td><td><a href="#rf-26">What People Get Wrong</a></td><td>Eleven sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Formulas & Glossary</a></td><td>The four sums of this page and its words</td></tr>
    <tr><td nowrap><code>RF-28</code></td><td><a href="#rf-28">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A frozen lake, a telephone and a sheet of paper. No computer needed.

<a id="id-01"></a>
## `ID-01` Ice Warden's Sheet
<!-- The Idea | A scene | Why Halvor calls six people instead of answering forty-two calls -->
Halvor is the ice warden of a small lake. Every morning in winter he walks out, drills a hole and measures how thick the ice is.

![Two people in winter clothes hold a motor drill upright on a frozen lake. Its spiral stands in a small heap of crushed ice, with snow and a dark forest behind](./figures/ice-drill.jpg)
*Figure 1: Nobody can see from the shore how thick the ice is. Somebody has to drill. Here two people do it for a mining company at Val-d'Or in Quebec. Photo: KevinSpiro, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Drilling_testing_ice_thickness_val-d%27or_quebec.jpg).*

Six people want to know the result. Carlotta wants to skate. Tordis is a teacher and wants to bring her class. Imre has a sausage stand in a van. Agda, Nadja and a neighbor who'll move to Spain one day are simply curious. Each of the six calls about seven times a day: "Does it carry?" That's 6 × 7 = 42 calls a day, and for weeks the answer to all of them is "not yet".

So Halvor hangs a sheet on his shed: **"Write down your number, and I'll call you when something changes."** Now the telephone is silent for weeks. On the day when something changes he writes the news on the board beside his shed, "carries" or "closed", and makes six calls.

![On the left three people ask Halvor whether the ice carries, and he says not yet. On the right he has a sheet with names on his shed and a board with the news, and calls the people himself](./figures/sheet.svg)
*Figure 2: On the left everybody asks all the time. On the right they've written down a number once, and the news comes to them.*

One thing about the sheet is easy to miss. Halvor asks for a number, and for nothing else. He doesn't know who skates and who sells sausages, and he doesn't need to. If a photographer writes a seventh number on the sheet tomorrow, Halvor does nothing differently. That's the whole gain. **And all the trouble on this page comes from the same sentence: he doesn't know who's listening.**

<a id="id-02"></a>
## `ID-02` First Good Morning
<!-- The Idea |  | How one man is never called, although his name is on the sheet -->
A few winters have gone by, and the sheet still hangs there with its six lines. At seven o'clock on a cold Monday the ice is 15 centimeters thick. In this story people may walk on the ice from 10 centimeters on, and a van needs 40. These two numbers are invented and are no advice: whether real ice carries you is something that only the local authority can tell you. Halvor takes the telephone and goes down the sheet. A normal call takes one minute: "It carries!" "Thank you!"

| Line | Who | What happens |
|---:|---|---|
| 1 | Carlotta | says thank you and hangs up |
| 2 | Agda | tells him about her knee, for eleven minutes |
| 3 | a number in Spain | rings for two minutes. The curious neighbor moved there three winters ago, and nobody picks up any more |
| 4 | Nadja | "Cross me out, please, and write down my brother instead" |
| 5 | Imre | |
| 6 | Tordis | says thank you |

What about line 5? Look at the last picture:

![Four pictures. Agda talks for eleven minutes. In Spain nobody picks up. Nadja wants to be crossed out, and the names below her move up. Halvor goes on with line 5, which is Tordis now. Imre has moved to line 4 and is never called](./figures/morning.svg)
*Figure 3: Halvor changes the sheet while he's reading it. That's how Imre slips under his finger.*

Halvor has just done line 4. He erases Nadja, moves the names below her up by one line so that there's no gap, and writes her brother at the end. Then he goes on with line 5. But on line 5 stands Tordis now. Imre has moved up to line 4, and Halvor is done with line 4. **Nobody has made a mistake that they could notice, and Imre isn't called.**

There were three troubles in 17 minutes, and each has a cure:

- **Agda is slow**, and four people below her wait. Halvor could say: "I'll call you back tonight, then tell me about the knee." Then she costs him one minute now.
- **The number in Spain is forgotten.** Halvor can't cure that alone. A telephone that nobody picks up can also belong to somebody who's asleep. Only the one who leaves knows it, so leaving has to be made easy: with the entry everybody gets a slip that says "to cross yourself out, hand this in".
- **Nadja changes the sheet** during the round. For that Halvor needs a copy:

![Three pictures. Halvor copies the sheet before the round. Nadja is erased on the sheet, but the copy stays as it was, so Imre comes next. In the third picture Tordis has been crossed out in the meantime, and he doesn't call her](./figures/morning-cure.svg)
*Figure 4: He walks down a copy, so nothing moves under his finger. And before each call he looks whether the name is still on the sheet. The third picture shows the case that nobody had this morning.*

The look before each call matters too. Suppose Nadja had also said, "and cross out Tordis, she's ill". The copy alone would still send him to Tordis.

<a id="id-03"></a>
## `ID-03` Van on the Ice
<!-- The Idea |  | How the last call of the day can be the oldest news -->
Two weeks later, after a thaw and a new frost, the ice is good again. Halvor uses a copy now, with the news of the morning written on top, and this time Imre gets his call: "It carries!"

It carries people. Imre's van is another matter. But Halvor didn't know that there was a van, and Imre hears what he wants to hear. He's already sitting in it at the shore. With the telephone at his ear he drives onto the ice, and Halvor hears it crack. The van gets out, but the ice is broken. All this happens in the middle of the round: Tordis hasn't been called yet.

Now there's bigger news. Halvor wipes the board, writes "closed" and starts again from the top: "It's closed! It's closed!" He calls everybody, Tordis too. Then he looks at his copy from the morning. Where was he? Ah yes, he'd got as far as Imre. After Imre comes Tordis. And Halvor, who finishes what he starts, calls her and reads from the copy: "It carries!"

![Four pictures. Halvor tells Imre that the ice carries. The van breaks it. Halvor tells everybody that it's closed, Tordis too. Then he goes on with the first round where he had stopped, and tells Tordis that it carries](./figures/van.svg)
*Figure 5: Tordis has got both pieces of news, in the wrong order. The last thing she heard is false. (Agda, Spain and the brother are left out here.)*

The cure is one round at a time. As soon as the board says something newer, the old round is over:

![Three pictures. Halvor changes the board from carries to closed and tears up the copy of the first round. He starts a new round with what the board says. Tordis gets one call: closed](./figures/van-cure.svg)
*Figure 6: He says what the board says now, and not what he had copied in the morning.*

One trouble is left. In March the number in Spain gets a new owner. That man has been woken up at seven once too often, and he shouts so loudly that Halvor puts the telephone down and goes home. Everybody below line 3 hears nothing that day. The rule against it is: **whoever shouts costs himself his call, and nobody else theirs.** Halvor notes it down and goes on with line 4.

<a id="id-04"></a>
## `ID-04` Observer
<!-- The Idea |  | The same sheet inside a computer, and the eight words for it -->
Now let a sensor measure the ice, and let a small program take Halvor's place. The sign at the shore, the diary, the gate for vans: each of them is a piece of program too, and each has to do something when the news changes. Nadja's piece shows a message once: during its call it leaves, and enters another one, her brother's. The program could know them all by name. Then somebody would have to change it whenever a new sign is put up. Or it keeps a sheet.

![A sensor sets the news of the subject, called ice. The subject has a sheet with its listeners and calls each of them: the sign at the shore for Carlotta, the diary for Agda, a closed window for Spain, a message that's shown once for Nadja, the gate for vans for Imre and the loudspeaker of the school for Tordis](./figures/computer.svg)
*Figure 7: The sensor doesn't know the sign, and the sign doesn't know the sensor. Both know only the subject in the middle.*

| Word | At the lake | What it means |
|---|---|---|
| Subject | Halvor with his sheet | the thing that changes and tells others |
| Listener, or observer | Carlotta, Imre | a piece of program that wants to be called |
| Subscribe | writing down a number | getting onto the list |
| Unsubscribe | being crossed out | getting off the list |
| Notify | one round of calls | calling all listeners, one after the other |
| Callback | "I'll call you" | the piece of program that a listener hands over, so that it can be called |
| Handle | the slip | what you get when you subscribe, and what you need for leaving |
| Leak | the number in Spain | something that nobody needs any more and that's still kept and served |

**Where the picture stops being true.** Halvor gets tired. If Imre's van went onto the ice and back again all day, Halvor would stop calling at some point. A program doesn't get tired. For each call that isn't finished yet it keeps a note, "go on here afterwards". If every round starts another round before it has ended, these notes pile up until there's no room for more, and then the program breaks down. Halvor's telephone also rings in the houses of others, while they do something else. In a program there's usually only one worker: while Agda's piece runs, *nothing else* in that part of the program moves. And Halvor's sheet weighs nothing. A program's sheet holds on to everybody whose name is on it: a closed window that's still on the sheet can't be cleared away.

**Where you've met it.** You type into a form, and the word "too short" appears and disappears by itself. You change one number in a spreadsheet, and the chart next to it moves. Both had written their name on somebody's sheet. And if a program gets slower from hour to hour until you restart it, one possible reason is a sheet full of numbers in Spain.

**In one breath.** Instead of asking again and again, you leave your number, and you're called when something changes. The one who calls doesn't know who's listening, so anybody can join, but anybody can also spoil the round for the others. So keep the calls short, make one careful round at a time, and cross yourself out when you leave.

How do you write such a sheet in a program? And what exactly does the caller say: "it carries", or only "something has changed"?

# Level 2: How it works
The lake gets a program. The news comes from a sensor, the six on the sheet are functions, and one minute of Halvor's time becomes one millisecond.

**Words of this level.** A **function** is a piece of program with a name that can be called. An **object** is a bundle of values with the functions that work on them, and such a function is called a **method**. A **reference** is the address of an object: whoever holds it can find the object, and as long as somebody holds one, the object stays in memory. An **exception** is an error that breaks off the running function and everything that called it, until somebody catches it. A **thread** is one worker inside a program. A **queue** is a line in which whoever comes first is served first. A **lock** is a sign "occupied" that lets one thread through at a time. A **browser** is the program that shows web pages, and **Node** runs the browser's language, JavaScript, without a browser. In Python `lambda news: ...` is a function without a name, written right where it's needed.

The way of one piece of news:

1. Each listener calls `ice.subscribe(f)` once and hands over a function `f`.
2. The subject puts `f` at the end of its list and returns a handle.
3. The sensor calls `ice.set("carries")`.
4. The subject stores the new value.
5. It goes through the list and calls each function with the news, one after the other.
6. When the last one is done, `set` returns to the sensor.
7. Whoever doesn't want any more news uses the handle, and is off the list.

## Reference lake
| Parameter | Value | Origin |
|---|---|---|
| News | `"carries"`, later `"closed"` | set |
| Carlotta: the sign at the shore | 1 ms per call | set |
| Agda: the diary, written to a slow disk | 11 ms | set |
| Spain: a window that somebody has closed | 2 ms, for a picture that nobody sees | set |
| Nadja: wants the news once, then her brother takes over | 1 ms, he too | set |
| Imre: the gate for vans, which can change the ice | 1 ms | set |
| Tordis: the loudspeaker of the school | 1 ms | set |
| One whole round with these six | 1 + 11 + 2 + 1 + 1 + 1 = 17 ms | calc |

**set** is a value chosen for this page, **calc** is computed here, and measured values name their program.

<a id="sn-05"></a>
## `SN-05` Subscribe & Notify
<!-- Subject & Listeners | From paper to code | How the whole pattern fits into one loop -->
The sheet is a list, and Halvor's round is a loop. This is the whole pattern:

```python
class Ice:
    def __init__(self):
        self.news, self.sheet = None, []
    def subscribe(self, call):
        self.sheet.append(call)
    def set(self, news):
        self.news = news
        for call in self.sheet:
            call(news)

ice = Ice()
ice.subscribe(lambda news: print("the sign at the shore shows:", news))
ice.set("carries")
```

What's remarkable is what `Ice` doesn't contain: no sign, no diary, no gate. Without the pattern `set` would name each of them, and whoever adds a loudspeaker would have to change the class that measures ice. With it the arrow turns around. The loudspeaker knows the ice, and the ice knows only "something that can be called with news". Such a promise between two pieces of program, "I can be called like this", is an [interface](../../building-blocks/interfaces/README.md). Here it's as small as an interface can be: one function with one value.

```mermaid
sequenceDiagram
    participant S as sensor
    participant I as ice
    participant C as sign (Carlotta)
    participant A as diary (Agda)
    C->>I: subscribe(f)
    A->>I: subscribe(g)
    S->>I: set("carries")
    I->>C: f("carries"), 1 ms
    C-->>I: done
    I->>A: g("carries"), 11 ms
    A-->>I: done
    I-->>S: returns after 12 ms
```
*Figure 8: The calls are ordinary function calls. The sensor waits until the last listener is done, although it has never heard of any of them.*

Three properties follow from the loop, and people often take them for granted or for the opposite:

- **It's synchronous.** When `set` returns, everybody has been called. Nothing happens "in the background". That holds for ordinary functions. Some languages also have functions that may pause in the middle, for example until an answer comes over the network. They're marked `async`, and the word `await` marks the place of the pause. Such a function only *begins* inside the round: in JavaScript `set` goes on at its first `await`, and none of its errors reaches the loop, not even one from before the `await`. In Python nothing of it runs at all, only a warning appears. Such a listener has to hand its work to a queue or a task that also catches its errors.
- **The order is the order of subscribing**, in this code. That isn't part of the pattern. Java's old class `Observable` states that its order is unspecified, and this is one of the reasons it gives for being deprecated since Java 9, which means that new programs shouldn't use it any more [[1]](#r1). If Imre's gate has to close before Tordis's loudspeaker speaks, call the two in that order from one listener.
- **Who comes late hears nothing.** The sheet knows who wants news, not who has missed some. A listener that needs today's state reads `ice.news` right after subscribing.

<a id="sn-06"></a>
## `SN-06` Push, Pull & Latest Value
<!-- Subject & Listeners |  | What to say in the call: the value, the change, or only that there is one -->
"It carries" was the wrong sentence for Imre. "15 centimeters" would have told him that his van, which needs 40, had to wait. What the caller says is the only thing the two sides have to agree on, so it deserves a decision.

| The call says | Example | Good | Bad |
|---|---|---|---|
| the new value (**push**) | `call(15)` | the listener needs nothing else | large values are built for listeners that don't want them |
| old and new value | `call(8, 15)` | the listener can react to the step: "it has just begun to carry" | wrong as soon as one round is left out |
| nothing (**pull**) | `call()`, and the listener reads `ice.cm` | always the newest value, only for those who need it | the listener has to know the subject, and can miss a value in between |

The difference between the last two becomes important when the news changes quickly. Between the call and the look the value can change again. With pull that's harmless for a **state**: the thickness of the ice, where only the newest value counts. For an **event** it's a loss: "Tordis's class has gone onto the ice" and "has left it" are two facts, and nobody may drop the first because the second came. Decide which of the two you have before you choose. Level 3 needs the answer again.

A rule that has proved itself: tell what's true at the lake ("15 cm"), not what somebody should conclude from it ("you can come"). The subject doesn't know its listeners, so it can't know their conclusions either.

<a id="sn-07"></a>
## `SN-07` Slow Listeners
<!-- Subject & Listeners |  | Who pays for Agda's knee, and three ways to make it cheaper -->
Agda's 11 ms are paid by everybody except Agda: by those below her, who hear the news later, and by the sensor, which waits in `set`. On a screen that's drawn 60 times a second there are 1,000 / 60 = 16.7 ms for each picture. One round of 17 ms, and a picture is late.

| Way | What the round costs then | What it costs elsewhere |
|---|---|---|
| **Put slow ones last** | still 17 ms, but all others have been called within the first 6 | depends on an order that nobody promised |
| **Only make a note**, work later | 17 − 11 = 6 ms, plus the note | `set` returns before the diary has been written. If the program ends in between, the entry is missing |
| **Only make a note, and work once for many notes** (batching) | the same | the listener sees the last value, not each one |
| **Give the work to another thread** | the same | the diary now runs beside the others, so shared values need [a lock](../../synchronization-primitives/mutex/README.md) |

A note needs a place, and that's where the next trouble grows. Suppose the diary has a thread of its own, the sensor reports 100 times a second, and an entry takes 11 ms. It manages 1,000 / 11 = 90.9 entries a second, so 9.1 notes a second are left over. After an hour 9.09 × 3,600 = 32,700 notes are waiting, and a note that's made now is written only in six minutes (32,700 / 90.9 = 360 s). Either the listener keeps only the newest note, which is right for a state, or the queue has a limit and somebody has decided what happens at the limit.

Who runs the notes later? In a browser and in Node it's the [event loop](../../execution-models/event-loop/README.md): a loop that takes the next waiting piece of work from a queue, runs it to its end, and takes the next. There "later" means "when the current piece is done", and a listener that computes for long still stops everybody.

<a id="sn-08"></a>
## `SN-08` Subscription Handles
<!-- Subject & Listeners |  | Three ways to leave, and the one that quietly does nothing -->
The window in Spain is a listener that forgot to leave. Usually nobody forgets it on purpose. The way out is just hard to find. There are three common ones:

| Way out | How | Where it goes wrong |
|---|---|---|
| show the same function again | `removeEventListener("news", f)` | needs exactly the same function. One that only looks the same removes nothing, without an error |
| **a handle** | `leave = ice.subscribe(f)`, later `leave()` | whoever drops the handle can't leave |
| **a shared end** | in the browser each `addEventListener` can be given the same `signal`, a kind of cord that's tied to all of them. One `abort()` pulls it, and the browser takes all these listeners off their lists [[2]](#r2) | the end has to belong to the right object, not to one that lives longer |

The first row catches nearly everybody once. `EventTarget` is the sheet that's built into every browser, and Node has it too. `EventEmitter` is Node's own, older one. Here somebody subscribes to an `EventTarget` and tries to leave:

```javascript
ice.addEventListener("news", () => calls++);
ice.removeEventListener("news", () => calls++);          // looks the same, is another function
```

```text
$ python3 libs.py same
removed with a second arrow function: called 1 time
left through the signal: called 0 times
the same function entered twice, EventTarget: called 1 time
the same function entered twice, EventEmitter: called 2 times, after one off() still 1
```

The first line is the code above, the second is the way with the signal. The last two show the same trap from the other side: a function that was entered **twice**. The browser's rule keeps it once, `EventEmitter` and our own list keep it twice, and one `off` removes only one of them. A handle per subscription has neither problem, because it ends exactly its own.

The habit that works: **whoever opens the window writes down in the same line how the subscription ends.** Many languages have words for "do this at the end, whatever happens". In Python that's `try: ... finally: leave()`, and the call of the handle belongs there. Where a screen has a function for being closed, all handles of the screen are called there. "I'll take care of it later" is how the numbers in Spain come about.

<a id="sn-09"></a>
## `SN-09` Direct Call, Observer or Broker
<!-- Subject & Listeners |  | When the sheet is right, when it's too much, and when it's too little -->
The sheet has a price: from the code of `set` nobody can read any more what happens after it. Someone looking for the reason why the gate opened has to ask who had subscribed at that moment. So take it only if you need what it gives.

```mermaid
flowchart TB
    A{"Does the caller need<br/>an answer?"} -->|yes| B["direct call"]
    A -->|no| C{"Is there one receiver,<br/>known today?"}
    C -->|yes| B
    C -->|no| D{"Do all of them live<br/>in this program?"}
    D -->|no| F["broker:<br/>Publish/Subscribe"]
    D -->|yes| G{"Must the news<br/>survive a crash?"}
    G -->|yes| F
    G -->|no| E["Observer"]
```
*Figure 9: The sheet is for several receivers who may change, in one program, who don't have to answer.*

| | Direct call | Observer | Broker |
|---|---|---|---|
| The caller knows | the receiver | that somebody may listen | an address at the broker |
| When `set` returns | the work is done | all listeners are done (those without `async`) | the broker has the message, nobody else has to |
| A receiver fails | the caller notices | depends on the loop, Level 3 | the broker can deliver again |
| The program crashes in the middle of the round | the rest is lost | the rest of the round is lost | what the broker has stored stays |
| Costs | a function call | a function call per listener | a way over the network, and a system to run |

A broker is a program of its own that takes messages and passes them on, also to other machines. That world has other troubles: who keeps the copy, slow readers, full boxes. They're in [Publish/Subscribe](../../../distributed-systems/messaging-models/publish-subscribe/README.md). If a program stores something and also sends news about it, a crash can come between the two. For that there's the [outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md): the news is stored together with the change, and sent from there.

Web pages have a special form of the sheet. A click on a button is also told to the listeners of everything around the button: the row, the table, the page. So one listener on the table can serve a thousand rows, and rows that come later are included [[2]](#r2).

Until now the loop had five lines. What does it really do when somebody leaves in the middle, when one listener throws, and when another one changes the ice?

# Level 3: Under the hood
Monday morning again, this time in memory. Then all the mornings that are possible, the rules of real libraries, a lock that waits for itself, 500 closed windows, and one change that costs four million calculations.

**Words of this level.** **Index**: the number of a place in a list, starting at 0. **Bound method**: Python's name for "the function `show`, together with the window `w`", a small object of its own. **Garbage collector**: the part of a language that finds objects that nobody can reach any more and clears them away. **Weak reference**: an address that doesn't keep its object in memory. **Recursion**: a function that's called again before its first call has ended. **Call stack**: the memory for calls that haven't ended yet. **Lock**: a sign "occupied" that lets one thread through at a time.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Python | 3.9 and newer | the version used, a measurement prints its own |
| Node.js, Java | 26.14.0 and 26.0.1 | the versions used |
| Sources read | Node 26.15.1, OpenJDK 26, Linux 7.4, VS Code 1.151.1 | tags in the list of sources |
| Closed windows | 500, each with a picture of 100,000 bytes | set |

<a id="cl-10"></a>
## `CL-10` A Round in Slow Motion
<!-- One Round | Seventeen milliseconds | How Imre slips under the finger of a for loop -->
The people of Level 1 are functions now, and the clock counts milliseconds instead of minutes. Everything else is the same, also Nadja: inside her call she leaves and enters her brother.

![Slow motion of the plain loop over a list of six listeners. Nadja leaves during her call, the later ones move up by one place, and the loop goes on with the next number. Imre is skipped](./figures/round.svg)
*Figure 10: Watch place 3 after 14 ms. Imre arrives there just when the loop has finished with this place. Times from `build/step1.py morning`.*

| Time | At the lake | In the list |
|---:|---|---|
| 0 ms | Carlotta says thank you | place 0 is called |
| 1 to 12 ms | Agda's knee | place 1, and the sensor waits in `set` |
| 12 to 14 ms | it rings in Spain | place 2, the closed window draws its picture |
| 14 ms | "Cross me out" | place 3. `remove` moves the later entries down: Imre from 4 to 3, Tordis from 5 to 4 |
| 14 ms | "and take my brother" | `append` puts him at place 5 |
| 15 ms | "Line 5 is next" | the loop adds 1 to its 3 and calls place 4: Tordis |
| 16 ms | the brother gets his first call | place 5, in the round in which he was entered |
| 17 ms | Halvor hangs up | there's no place 6, `set` returns |

The program says the same, with minutes for milliseconds:

```text
$ python3 step1.py morning
  7:00  Carlotta  hears: carries
  7:01  Agda      hears: carries
  7:12  Spain     hears: carries
  7:14  Nadja     hears: carries
  7:15  Tordis    hears: carries
  7:16  brother   hears: carries
never called: Imre
```

A `for` loop over a Python list doesn't remember the listeners. It remembers one number and compares it with the length of the list, again at each step. That's why the brother is called, too: when the loop asks whether there's a place 5, there is one. If every new listener enters another one while it's being called, this loop never ends.

<a id="cl-11"></a>
## `CL-11` All 55 Rounds
<!-- One Round |  | Who is skipped, who is called too late, and which loop has no fault at all -->
Was that bad luck, or a rule? We let a program try everything: lists of one to five listeners, and in each list every pair "listener *i* throws out listener *j* while *i* is being called". With *n* listeners that's *n* × *n* pairs, so 1 + 4 + 9 + 16 + 25 = 55. It counts three faults: somebody who's still on the list is skipped, somebody is called twice, somebody is called after they have left.

```text
$ python3 rules.py
pairs with a fault, of 55   skipped  twice  called after leaving
plain loop                       20      0                     0
from the end                      0     20                     0
copy                              0      0                    20
copy and mark                     0      0                     0
chain, next read first            0      0                    10
```

![Three tables of 5 by 5 fields, one for each loop. The plain loop skips somebody in ten fields, the copy calls somebody who has left in ten others, copy and mark has no fault](./figures/pairs.svg)
*Figure 11: The 25 pairs in a list of five. The two simple loops have their faults on opposite sides of the diagonal. Computed by `rules.py`.*

**One field by hand**, the plain loop with three listeners A, B, C, and B throws out A. B stands at place 1. When A goes, B moves to 0 and C to 1. The loop goes on with place 2, which no longer exists. C is skipped. The same happens whenever somebody at or before the current place leaves, and somebody still follows. In a list of *n* that's *n*(*n* − 1) / 2 pairs, together 0 + 1 + 3 + 6 + 10 = 20.

- **From the end** is an old trick, and for listeners that remove only *themselves* it works. If one removes somebody who hasn't been called yet, the loop meets itself again: 20 pairs with a double call.
- **A copy** skips nobody. But it calls somebody who has already left, and this one may have closed its files by then.
- **Copy and mark**: each entry gets a field `left`. The loop walks over the copy and looks at the mark before each call. No fault in 55 pairs.
- **A chain** (each entry knows the next one) that reads "next" before the call is good against a listener that leaves by itself. If the *next* one is thrown out, it's called all the same: 1 + 2 + 3 + 4 = 10 pairs.

The other question is what happens to somebody who's *entered* during the round:

```text
$ python3 rules.py added
plain loop              new one heard in the same round: yes
from the end            new one heard in the same round: no
copy                    new one heard in the same round: no
copy and mark           new one heard in the same round: no
chain, next read first  new one heard in the same round: yes
```

Both answers can be right. But "yes" needs care, because a round that can grow may never end.

<a id="cl-12"></a>
## `CL-12` EventEmitter, EventTarget & ArrayList
<!-- One Round |  | What three real libraries do in the same 55 rounds -->
The same 55 pairs again, this time with the lists that real programs use.

```text
$ python3 libs.py
pairs, of 55            throws  skipped in silence  called after leaving  right
EventEmitter                 0                   0                    20     35
EventTarget                  0                   0                     0     55
ArrayList                   41                  10                     0      4
CopyOnWriteArrayList         0                   0                    20     35
ArrayList skips in silence exactly when the last but one is being called: [(2, 1), (3, 2), (4, 3), (5, 4)]
ArrayList throws although everybody was called: 15 times
```

**Node's `EventEmitter` behaves like a copy.** In version 24.0 it still copied its list [at each `emit`](https://raw.githubusercontent.com/nodejs/node/v24.0.0/lib/events.js). The version read here is cleverer: `emit` only counts up a number, "somebody is walking here", and whoever wants to change the list at that time makes the copy [[3]](#r3):

```javascript
function ensureMutableListenerArray(events, type, handler) {
  if (handler[kEmitting] > 0) {
    const copy = cloneEventListenerArray(handler);
    events[type] = copy;
    return copy;
  }
  return handler;
}
```

So the usual round costs no copy at all. The behavior stays: in 20 of 55 pairs a listener is called after `off` has returned.

**The browser's rule is copy and mark.** The DOM standard says it in two places: before the round the list is cloned, and an entry whose `removed` field is true isn't called [[2]](#r2). Node has rebuilt this `EventTarget` with a chain and a mark [[4]](#r4), and all 55 pairs are right. For new listeners the two differ:

```text
$ python3 libs.py added
EventEmitter  the first of three adds a new one: not heard in this round
EventEmitter  the last of three adds a new one: not heard in this round
EventTarget   the first of three adds a new one: heard in the same round
EventTarget   the last of three adds a new one: not heard in this round
```

In the standard, the clone makes sure that nobody who was added during the round is called in it. Node's chain has no clone, so a new listener is heard in the same round, unless the last one adds it. Code that counts on either answer works in one place and fails in the other.

**Java's `ArrayList` complains.** Its iterator compares a counter of changes at each step, and throws a `ConcurrentModificationException` if somebody else has changed the list. That sounds safe, but only `next()` compares. `hasNext()` asks something simpler [[5]](#r5):

```java
public boolean hasNext() {
    return cursor != size;
}
```

**One case by hand.** Five listeners, the fourth is being called and leaves. The cursor stands at 4, and the size has just gone from 5 to 4. `hasNext()` says that this was the end. No exception, and the fifth isn't called. In our pairs it happens exactly when the last but one is being called: 2 + 3 + 4 + 5 = 14 pairs. In 4 of them it's the last one who leaves, and the result is right by luck. In the other 10 somebody is skipped in silence.

The opposite exists as well. If the *last* one removes somebody, everybody has been called, and still the exception comes: 1 + 2 + 3 + 4 + 5 = 15 times. The rule behind both: no exception comes if the cursor equals the new size at that moment. So if the last one leaves and enters somebody else, like Nadja, the size is what it was, and the round ends in silence too. The documentation warns that the exception should be used only to detect bugs [[5]](#r5). `CopyOnWriteArrayList` makes a new array for every change and lets running rounds finish on the old one. It never throws here, and has the 20 late calls of every copy.

<a id="cl-13"></a>
## `CL-13` Listener Exceptions
<!-- One Round |  | What the others hear when Spain shouts, and who should decide it -->
Now somebody picks up in Spain and shouts. In the program that's a closed window whose drawing surface is gone: its function throws an exception. We take the first morning once more:

```text
$ python3 morning.py
                       Carlotta     Agda    Spain    Nadja     Imre   Tordis  brother   set()
plain, nobody shouts       7:00     7:01     7:12     7:14        -     7:15     7:16   returns
plain                      7:00     7:01     7:12        -        -        -        -   raises
copy                       7:00     7:01     7:12        -        -        -        -   raises
copy, mark, try            7:00     7:01     7:12     7:14     7:15     7:16        -   returns
```

In the plain loop the exception goes through `set` to the sensor. Two things are wrong with that. Nadja, Imre and Tordis hear nothing, although they've done nothing. And the *sensor* gets an error about a window that it has never heard of. A copy of the list doesn't help at all: Nadja isn't even reached. The last row does it with a `try` around **each** call, and with the copy that keeps Imre from being skipped. (The mark isn't needed on this morning. It's there for the pairs of `CL-11`.) A single `try` around the whole loop saves the sensor and not the others.

What do you do with the caught error? Swallowing it is the worst answer, because then a gate may stay open for months and nobody knows. Real systems choose differently:

| System | After an exception in one listener |
|---|---|
| Node, `EventEmitter` | the round ends, the exception goes to the caller of `emit` [[3]](#r3) |
| Browser, `EventTarget` | it's reported like any uncaught error, and the round goes on [[2]](#r2) |
| Node, `EventTarget` | the round goes on, and afterwards the error is thrown again where nobody catches it, which by default ends the program [[4]](#r4) |
| VS Code | each call has its own `try`, errors go to a common place, and the round goes on [[6]](#r6) |
| Linux | there are no exceptions. A listener returns a number, and one bit of it means "don't call further" [[7]](#r7) |

The last row shows a case in which stopping is *right*. Some rounds are questions: "The computer wants to go to sleep, does anybody object?" There one no is enough. Linux even has a variant that then makes a second round and tells those who had already agreed that nothing will come of it [[7]](#r7). So decide which kind of round you have. **News can't be refused, a question can**, and the two deserve different names.

<a id="cl-14"></a>
## `CL-14` Nested Notifications
<!-- One Round |  | Why Tordis hears the old news last, and three ways to order two rounds -->
Imre's gate is a listener that changes the ice. Its call to `set("closed")` runs *inside* the first round, so a whole second round takes place between Imre and Tordis. Nothing is broken, no thread is involved, and no exception flies. Only the order is wrong.

```text
$ python3 step3.py
round within a round
  7:00  Carlotta  hears: carries
  7:01  Imre      hears: carries
  7:02  Carlotta  hears: closed
  7:03  Imre      hears: closed
  7:04  Tordis    hears: closed
  7:05  Tordis    hears: carries
  Tordis's last news: carries
...
```

![Three rows of calls in time. In the first row Tordis hears closed and then carries. In the second she hears carries and then closed. In the third she hears only closed](./figures/order.svg)
*Figure 12: The strong fields are Tordis. In the first row her loudspeaker ends with the wrong news, and stays there until the next change. Computed by `build/step3.py`, which prints all three rows.*

Why does this stay hidden so long? Carlotta has the right news, because she stands *above* Imre, who makes the change. Only listeners below him end up wrong. Whether you see the fault depends on who subscribed first.

Here the choice between push and pull (`SN-06`) comes back. A listener that ignores the value in the call and reads `ice.news` ends with "closed" even in a round within a round. It hears it twice and never sees "carries": fine for a state, a loss for events. For everybody else the subject has to put its rounds in order, and there are two ways:

- **Each news, in order**: finish the old round, then begin the new one. Right for **events**. The price is a moment in which Tordis hears something that the subject already knows to be old.
- **Only the newest**: break off the old round. Right for a **state**. The price is that some never hear of the value in between.

![A brass machine under a glass dome on a round black base, with a wheel at the top](./figures/ticker.jpg)
*Figure 13: A stock ticker with "Gold & Stock Telegraph Co." and "Edison's patent" on its front. Such machines stood with the subscribers and printed the prices on a strip of paper as they arrived, one after the other, and none left out: "each news, in order". What the sender sends too late stands there too late. Photo: Jaclyn Nash, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Thomas_Edison_stock_ticker_NMAH-JN2014-3625.jpg). Scaled down.*

VS Code has built the first way into its `Emitter`, the class behind its events. If `fire` is called while a round is running, it first finishes the rest of the old round itself [[6]](#r6):

```typescript
fire(event: T): void {
    if (this._deliveryQueue?.current) {
        this._deliverQueue(this._deliveryQueue);
        ...
    }
    ...
```

It's an elegant variant: no waiting line, and when `fire` returns, everybody has heard the new value, also for the caller in the middle of the old round. With a waiting line, as in our `step3.py`, `set` returns inside a round before anybody has been told.

What if the news never settles? Imre drives off, the ice looks good, Halvor calls, Imre comes back. Then each round causes the next. A round within a round fills the call stack, and with a waiting line the loop simply never ends. So a subject needs a limit, and two rules make it rare: **an equal value is no news**, and a listener that changes the same subject has to be able to say why this comes to an end. What happens with a state in the middle of its own step is also a topic of [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md) (`UH-15`).

<a id="cl-15"></a>
## `CL-15` Callbacks Under Locks
<!-- One Round |  | How a call to a stranger stops a program forever -->
With several threads the list needs a [lock](../../synchronization-primitives/mutex/README.md). The obvious way is to take it, call everybody, and let it go. Then the subject calls strangers while it holds the lock, and it can't know what they'll ask for.

```mermaid
sequenceDiagram
    participant T as thread 1
    participant L as lock of ice
    participant H as thread 2
    T->>L: take it
    Note over T: set("carries") calls<br/>a listener
    T->>H: "please fetch this for me"
    H->>L: read ice.news, take it
    Note over H: waits for thread 1
    Note over T: waits for thread 2
```
*Figure 14: Each one waits for the other. No error, no load on the processor, and a program that stands still.*

```text
$ python3 lock.py
                                      reads itself  waits for a helper
Lock, called inside                   stands still        stands still
RLock, called inside                          fine        stands still
Lock, copied inside, called after             fine                fine
```

`Lock` can't be taken twice, not even by the thread that holds it. `RLock` (Python's lock that lets its own thread in again) repairs only the left column. The picture above has two threads, and there it stands still as well. What helps is to **copy the list under the lock and to call after letting it go.** In real programs the fault can take hours to appear, because it needs a listener that asks for this lock, on the right thread, at the right moment. (The program waits half a second for the lock and then calls it standing still.)

This cure has a price. Between the copy and the call another thread can leave. Its `leave()` returns, it clears away its things, and *then* it's called. The mark makes the gap small, and only a wait can close it: leaving returns when no round is running any more that might still call. Linux does exactly that. Removing an entry from an "atomic" chain ends with `synchronize_rcu()`, which waits for all running walks, and a "blocking" chain holds a lock for reading during the round that the one who leaves needs for writing [[8]](#r8). The other side of the coin stands in the header, underlined: for three of its four types of chain, unregistering "_must not_ be called from within the call chain" [[7]](#r7). Nadja would wait for the end of a round that waits for her.

So a library should say which promise about leaving it gives:

- "You may leave during your own call, but one last call can still arrive", as with copy and mark.
- "After leaving no call comes, but don't leave from inside", as in Linux.
- "After leaving no call comes, and from inside your own call it doesn't wait." For that each entry has a lock of its own that lets its own thread in again. It's held during the call, and leaving takes it. The rest of the danger stays: two listeners on two threads that throw out each other at the same time wait forever.

The third promise in a run. Its last line gives up after 1.5 seconds, where a real program would wait on:

```text
$ python3 own_lock.py
another thread leaves:    call begins, call ends, leaving returns
the listener leaves:      call begins, leaving returns, call ends
two throw out each other: stands still
```

The cure has a second price, and it's Tordis's again. Thread 1 has copied the list for "carries" and is just about to call. Thread 2 sets "closed" and calls everybody. Then thread 1 goes on:

```text
$ python3 shared.py
copy, then call        the ice is closed, Tordis heard: closed, then carries
one caller at a time   the ice is closed, Tordis heard: carries, then closed
4,000 changes from 8 threads: each one heard once, and the last one last
```

The second row is the waiting line of `CL-14`, now under the lock. Whoever finds a round running only leaves the news there. The heart is that "nothing left" and "nobody is calling any more" are decided while holding the lock, in one go:

```python
class OneCaller(CopyThenCall):
    """News goes into a waiting line under the lock. Only one thread at a time makes the rounds."""
    def __init__(self):
        super().__init__()
        self.waiting, self.busy = deque(), False
    def set(self, news):
        with self.lock:
            self.news = news
            self.waiting.append(news)
            if self.busy: return             # another thread is on its round and will take this along
            self.busy = True
        try:
            while True:
                with self.lock:              # "nothing left" and "not busy" are decided in one go
                    if not self.waiting:
                        self.busy = False
                        return
                    news, calls = self.waiting.popleft(), list(self.sheet)
                self.pause(news)             # only for the test
                for call in calls:
                    try: call(news)
                    except Exception as error: print("a listener failed:", error)
        except BaseException:                # Ctrl-C: without this, "busy" would stay forever
            with self.lock: self.busy = False
            raise
```

The order also holds if a listener answers back: Imre's `set("closed")` finds `busy` and only leaves its news, and Tordis hears "carries", then "closed". After a Ctrl-C in the middle of a round `busy` is taken back, or nobody would ever be called again. What was still waiting is told with the next `set`, before its own news. But whoever hadn't been called in the broken round never hears that one. (`shared.py` tests all of this.)

This shows only the order. For a complete subject, subscribing, leaving and the mark of step 2 come in as well, under the same lock. And it costs something: for the thread that only left its news, `set` returns before anybody has heard it.

The entry of such a chain in Linux is as small as it gets, 8 + 8 + 4 bytes and 4 to fill up, so 24 on a 64-bit machine:

```c
struct notifier_block {
	notifier_fn_t notifier_call;           /* whom to call */
	struct notifier_block __rcu *next;     /* the next line of the sheet */
	int priority;                          /* higher ones are called first */
};
```

The kernel has an answer to the question of order as well: the order is a number that the listener brings along, and not the accident of who came first.

<a id="lt-16"></a>
## `LT-16` Lapsed Listener Leak
<!-- Life & Death | 500 closed windows | What a number in Spain weighs, and what it costs at each change -->
A window is closed. The program forgets it, the user forgets it, and the subject doesn't. This fault has a name of its own, *lapsed listener*, and it's hard to notice because everything still works.

![A chain of arrows: the subject ice points to the table of its list, the table to a bound method, this to the closed window, and the window to its picture of 100,000 bytes](./figures/chain.svg)
*Figure 15: One line on the sheet keeps everything alive that hangs on it. The garbage collector clears away only what nobody can reach, and this window can be reached.*

The program follows these arrows in memory, address by address:

```text
$ python3 leak.py path
the sheet, a list           56 bytes   + 24: address of its table
the table                   32 bytes   +  0: address of entry 0, a bound method
the bound method            64 bytes   + 16: the function Window.show    + 24: the window
the window's picture   100,000 bytes
```

So 8 bytes in the table hold 64 bytes, and those hold 100,000. The function `Window.show` exists once for all windows. The window itself hangs on the address at + 24. Now an evening on which 500 windows are opened and closed, while one stays open:

```text
$ python3 leak.py
                                   windows alive      memory  drawn per news  lines
nobody leaves                                500     50.3 MB             501    501
each window leaves                             0      0.1 MB               1      1
weakref.WeakMethod, nobody leaves              0      0.8 MB               1      1
weakref.ref, nobody leaves                     0      0.5 MB               0      0
```

The first row is the leak: 500 × 100,000 bytes = 50 MB for windows that nobody sees, and 501 pictures are drawn at every change, for one viewer. That's the part people forget. **A lapsed listener costs not only memory. It keeps working.**

```text
$ python3 leak_time.py
Python 3.15
closed windows   each one left   nobody left
             0          3.6 us          4 us
           100          3.6 us        352 us
           200          3.6 us        699 us
           300          3.6 us       1045 us
           400          3.6 us       1394 us
           500          3.6 us       1743 us
each forgotten window adds 3.5 us to every change
```

![A line that rises evenly with the number of closed windows, and a flat line at the bottom for windows that left](./figures/leak-time.svg)
*Figure 16: The time of one change grows with every window that was ever open. Measured by `leak_time.py` on the computer of the reference table. Each window computes the mean of 1,000 numbers.*

Every closed window adds 3.5 µs, and after 500 of them a change takes 1,743 µs instead of 3.6. In the morning nobody notices. A program that runs for weeks gets slower and slower, and after a restart it's fast again.

<a id="lt-17"></a>
## `LT-17` Weak Listeners
<!-- Life & Death |  | A cure that sounds perfect, and dies at once if you use it wrongly -->
Couldn't the subject hold its listeners more loosely? A **weak reference** knows the address of an object without keeping it alive. When the window dies, its line can be crossed out. In the table above, `WeakMethod` does this: no closed window alive, one picture drawn. The remaining 0.8 MB are the 500 small functions around the weak references, which are only crossed out at the next news.

The last row of the same table is the trap. With an ordinary `weakref.ref` **zero** pictures are drawn, also for the window that's still open. In Python `w.show` makes a new bound method each time you write it. The subject holds it weakly, nobody else holds it at all, and so it's dead before `subscribe` returns. Python's documentation says so and offers `WeakMethod` for this purpose [[9]](#r9). The same happens in Python to every `lambda` that's written directly into the call: whoever subscribes it weakly has subscribed nothing. In languages in which every object waits for a collector it's worse to find: such a listener works for a while and then falls silent. In Java it even depends on what the lambda uses. Here each one is held only weakly, and the collector is called five times:

```text
$ python3 libs.py weak
a lambda that uses nothing from outside: still there
a lambda that uses its window:           gone
```

That's how Java 26 behaves here, and no promise of the language. You can't rely on either.

And a weak reference tells you nothing about *when*. Let the window know its button and the button its window, as in any real interface. Then the two hold each other, and only the garbage collector finds out that nobody else needs them:

```text
$ python3 leak.py circle
closed, before the garbage collector     drawn 1 time
after it                                 drawn 0 times
```

Until the collector comes, the closed window is still drawn. In Java and JavaScript every object waits for a collector, not only those in circles. So weak references are a net under the rope: good against memory that grows forever, and no substitute for leaving. Work that must not happen after closing needs the handle.

<a id="lt-18"></a>
## `LT-18` Finding Forgotten Listeners
<!-- Life & Death |  | How a program can say by itself that too many are on the sheet -->
From outside a leak looks like many other things. From inside it's easy to see: the sheet gets longer and never shorter. Node looks at the length each time somebody subscribes. Eleven listeners for one event on one object, and it says:

```text
$ python3 libs.py warn
MaxListenersExceededWarning: Possible EventEmitter memory leak detected. 11 news listeners added to [EventEmitter]. MaxListeners is 10. Use emitter.setMaxListeners() to increase limit
```

Ten is only a default [[3]](#r3), and a warning is no proof: eleven parts of a program may all want the same news. The dangerous reaction is the one that the message itself offers, to raise the limit until it's quiet. The question is whether the number goes down again.

VS Code asks a better question. Above a limit it groups the listeners by the place in the code where they subscribed, and names the most frequent place: "potential listener LEAK detected, having ... listeners already. MOST frequent listener ..." [[6]](#r6). If most of them come from the same line, that line has forgotten something.

The most reliable way is a test that counts: open and close a window a hundred times, and the sheet has to be as long as before. That's exercise 3, and it's how the case `RC-22` was found. For the other question of this topic, "who has opened the gate?", let the subject write down each round while you're searching: the news, who set it, and the names of the listeners in their order. Without such a list a program full of listeners can only be understood by running it.

<a id="dg-19"></a>
## `DG-19` Glitches in Diamonds
<!-- Values of Values | A sign that depends on two values | How a sign shows something that was never true -->
At the shore there's a sign that depends on two other values: "people may walk" (10 centimeters and more) and "stop" (less than 10). Exactly one of the two is always true. A thaw comes, and the ice goes from 15 to 8 centimeters. What does the sign show?

```text
$ python3 diamond.py one
call on  15 cm -> 8 cm   the sign shows: neither open nor closed, then CLOSED
sorted   15 cm -> 8 cm   the sign shows: CLOSED
```

![Two drawings of the same four values: ice, people, stop and sign. When everybody calls on at once, the sign is calculated twice, the first time from one new and one old value. Sorted, it's calculated once from two new values](./figures/diamond.svg)
*Figure 17: The numbers are the order of the calls. On the left the sign is calculated at step 2, when `stop` still holds the old value.*

The four values form a diamond, and each one is a listener of the one before. When everybody passes the news on at once, the sign hears it over the upper way first. For a moment it's calculated from a new and an old value. That's called a **glitch**. On a sign it's a flicker. If the sign were a rule that orders or deletes something, the moment would be enough.

The second damage is the number of calculations. Two ways lead to the sign, so it's calculated twice. If the next diamond hangs on it, each of its values runs twice and its end four times:

```text
$ python3 diamond.py
diamonds   everybody calls on   sorted   marked, then read
       1                    4        3                   3
       2                   12        6                   6
       3                   28        9                   9
       5                  124       15                  15
      10                4,092       30                  30
      15              131,068       45                  45
      20            4,194,300       60                  60
```

![Two curves over the number of diamonds. The one for calling on at once rises on a straight line up to four million on a scale of tens, the sorted one stays at 60](./figures/doubling.svg)
*Figure 18: Each further diamond doubles the work of the first design and adds 3 to the others. Computed by `diamond.py`.*

By hand for one diamond: people, sign, stop, sign, so 4 calculations instead of 3. In diamond number *i* the two middle values run 2^(*i* − 1) times each and the end 2^*i* times, together 2 × 2^*i*. The sum over *k* diamonds is **4 × (2^*k* − 1)**, and for 10 it's 4 × 1,023 = 4,092.

There are two cures. **Sort first**: calculate each value only after all those it depends on. Such an order exists exactly when the dependencies have no circle, which [Directed Acyclic Graphs](../../../data-structures-algorithms/graphs/directed-acyclic-graphs/README.md) explains. A spreadsheet has the same task. **Or mark first and calculate later**, which is the next topic.

<a id="dg-20"></a>
## `DG-20` Signals
<!-- Values of Values |  | How reading a value subscribes to it, and why frameworks came back to it -->
Halvor's sheet has one more weakness: people have to write their names down, and cross them out. What if he only noticed who looks at the board? That's a **signal**. While a value is being calculated, it stands on a small stack, "I'm calculating". Each value that's read in the meantime writes it down as its listener.

```python
# Signals in 40 lines: reading a value subscribes to it.
# Run: python3 signals.py
reader = []                                  # who is calculating at the moment

class State:
    def __init__(self, value): self.value, self.users = value, set()
    def get(self):
        if reader:                           # somebody reads me while calculating: I write that down
            self.users.add(reader[-1]); reader[-1].uses.add(self)
        return self.value
    def set(self, value):
        if value != self.value:
            self.value = value
            for user in list(self.users): user.mark()

class Computed(State):
    def __init__(self, rule):
        super().__init__(None)
        self.rule, self.uses, self.stale, self.runs = rule, set(), True, 0
    def mark(self):                          # pushed at once: only the word "stale", no value
        if not self.stale:
            self.stale = True
            for user in list(self.users): user.mark()
    def get(self):                           # pulled later: the value, when somebody wants it
        if self.stale:
            for source in self.uses: source.users.discard(self)
            self.uses = set()                # the subscriptions of last time end here
            reader.append(self)
            try: self.value, self.runs, self.stale = self.rule(), self.runs + 1, False
            finally: reader.pop()
        return super().get()

if __name__ == "__main__":
    cm, van = State(15), State("on the shore")
    people = Computed(lambda: cm.get() >= 10)
    stop = Computed(lambda: cm.get() < 10)
    sign = Computed(lambda: "CLOSED" if stop.get() else "WELCOME" if people.get() else "??")
    imre = Computed(lambda: f"van {van.get()}" if people.get() else "stays at home")
    print(sign.get(), "|", imre.get(), "| van has", len(van.users), "listener")
    cm.set(8)
    print("after cm.set(8), before anybody reads:", sign.runs, "calculation of the sign")
    print(sign.get(), "|", imre.get(), "| van has", len(van.users), "listeners |", sign.runs, "calculations of the sign")
```

```text
$ python3 signals.py
WELCOME | van on the shore | van has 1 listener
after cm.set(8), before anybody reads: 1 calculation of the sign
CLOSED | stays at home | van has 0 listeners | 2 calculations of the sign
```

Three ideas are in these lines:

- **Subscribing by reading.** Imre's value reads `van` only if people may walk on the ice. After the change to 8 centimeters it doesn't read it any more, and `van` has no listener left. Nobody has called `leave`.
- **Push the mark, pull the value.** `set` sends only the word "stale" along the arrows, and stops where it already stands. After `cm.set(8)` nothing has been calculated yet. When somebody reads the sign, it first brings its sources up to date. So there's no glitch, and each value is calculated once: the last column of the table in `DG-19`.
- **What's never read is never calculated.**

What this small version lacks: a calculated value leaves its sources only when it's calculated *again*. A closed window whose value nobody reads any more stays on the list of `cm`, and 500 such windows are 500 entries. So the number in Spain is still there. Most frameworks therefore want to be told when a calculated value is no longer needed [[10]](#r10). And if a source is recalculated and comes out the same as before, everything after it is calculated all the same. Going from 15 to 14 centimeters recalculates the sign, although "people may walk" is still true. Real libraries compare and stop there. It also knows only values. A real interface also needs "do something when it changes", an *effect*, and an effect has an end again, that somebody has to declare. The slip comes back through the back door.

The idea is older than its name. The proposal to put signals into the JavaScript language names Knockout, in 2010, as its first popular appearance in open JavaScript frameworks [[10]](#r10). It lists what happens without it, with a counter as its example: the drawing function has to know which value to subscribe to, unsubscribing is "especially complicated", and work is done although the result hasn't changed. The draft was made with input from the authors of frameworks such as Angular, Ember, MobX and Preact. Its state: Stage 1 of the committee's process since April 2024 [[11]](#r11), and still there when this page was written at the end of December 2026. Stage 1 means that the committee looks at the problem. It's no promise. The text itself says that the authors want to test it in several frameworks before it goes any further [[10]](#r10).

<a id="rc-21"></a>
## `RC-21` Twitter: A Listener at Every Scroll (2011)
<!-- Real Cases | A page that could hardly be scrolled | How a small change elsewhere made a busy listener unbearable -->
**What people saw.** In January 2011 Twitter's website was "generally unusable for many users", writes John Resig, the author of the library jQuery, on which the site was built. Attempts to scroll were unbearably slow [[12]](#r12).

**What happened inside.** Twitter had subscribed to the event `scroll` of the window. Depending on the browser this event comes very often. At each one the listener searched the page again for the same element, with `$details.find(".details-pane-outer")`.

**The cause had two parts**, and that's what makes the case worth telling. The listener wasn't new. New was the version of jQuery. Since 1.4.3 it did such searches in another way, which is faster for complicated ones and slower for just this simple kind. Twitter's team went back from 1.4.4 to 1.4.2, and the site could be used again. Resig calls the change of version the straw that broke the camel's back: the actual mistake was real work inside a listener that's called so often, plus searching for something each time that could have been remembered.

**What Twitter changed besides that.** Dustin Diaz, an engineer at Twitter, answered below the article. They had missed keeping the result of the search, and with the older version they also changed over from listening to asking: a timer that looks every 1,000 ms [[12]](#r12).

**What Resig advises** has two halves: search once and keep the result, and let the listener only make a note, as in `SN-07`:

```javascript
var outerPane = $details.find(".details-pane-outer"),
    didScroll = false;

$(window).scroll(function() {
    didScroll = true;
});

setInterval(function() {
    if ( didScroll ) {
        didScroll = false;
        // Check your page position and then
        // Load in more results
    }
}, 250);
```

![Two timelines of one second with 60 scroll events. Above, each event starts a search. Below, each event only leaves a note, and a timer looks at the position four times](./figures/twitter.svg)
*Figure 19: The same second with 60 events, a number chosen for this drawing. 1,000 / 250 = 4 looks at the position instead of 60 searches, because the element was searched once, beforehand. How often the event really came isn't in the report.*

In the language of the lake: Agda had always told of her knee, at every one of very many calls. Then the story became a little longer, and the whole morning stood still. **The rule:** the subject decides how often it calls, and the listener knows nothing about it. So a listener has to be cheap at every possible frequency.

<a id="rc-22"></a>
## `RC-22` VS Code: 197 Slips (2024)
<!-- Real Cases |  | How the handle itself kept the closed window alive -->
**What was seen.** In VS Code, the editor of Microsoft, a contributor ran a script that opened and closed the settings 197 times. Afterwards 197 objects of the kind `SettingsEditor2Input` were in memory [[13]](#r13).

**What happened inside.** The settings consist of two objects. The *editor* is the visible surface, and according to the report the last one that was opened always remains, even when all editors are closed. The *input* is what's being shown, and a new one comes at each opening. The editor wanted to know when its input ends, so it subscribed to it. The handle went into the editor's list of "things to clear away when I end":

```typescript
this._register(input.onWillDispose(() => {
    this.searchWidget.setValue('');
}));
```

This looks exemplary. There's a handle, and somebody takes care of it. But that somebody never ends. At each opening a further handle came into the list.

![One settings editor holds 197 slips, and each slip points to one input. All but the last of these inputs are closed](./figures/vscode.svg)
*Figure 20: A handle has to know what it's a handle for. Whoever keeps the slip keeps the sheet too. Our reading of the report, which calls the cause "possible" itself.*

**What was changed.** The editor got one place for this handle instead of a list, a `MutableDisposable`: `this.inputChangeListener.value = input.onWillDispose(...)`. Putting in a new handle ends the old one. In the same test 2 inputs remained instead of 197. The change was merged on June 21, 2024 [[13]](#r13).

Eleven days later the same person repaired the tabs of the extensions view. There the number of listeners had grown to more than 20,000 while the test switched tabs, and stayed at 2,723 afterwards [[14]](#r14).

In the language of the lake: somebody signs a new sheet on a new shed every morning, puts each slip into a drawer, and means to hand them all in on the day of moving away. That day never comes, and the full drawer keeps all the old sheds standing. **The rule:** a handle belongs to whichever of the two ends *first*. "Somebody calls dispose" isn't enough. Ask when.

# Build your own
A subject in three steps, about 100 lines without the test people. Python 3.9 or newer, nothing to install. Save each block under the name that stands in its "Run" line, all in one folder, because step 2 uses step 1 and step 3 uses both.

<a id="by-23"></a>
## `BY-23` Subject in Three Steps
<!-- Build Your Own | From a loop to a subject you can trust | What to type, and what each step can do -->
**Step 1: the loop.** The class `Ice` is all of it. The rest of the file are the six people, whom we need for every test: each call notes the minute, the name and the news.

```python
# Step 1: a subject and its listeners. The plain loop.
# Run: python3 step1.py     or: python3 step1.py morning
import sys

class Ice:
    def __init__(self):
        self.news, self.sheet = None, []

    def subscribe(self, call):
        self.sheet.append(call)

    def leave(self, call):
        self.sheet.remove(call)

    def set(self, news):
        self.news = news
        for call in self.sheet:             # the whole pattern is this loop
            call(news)

class People:
    """The six of the scene. A call costs minutes, and somebody writes down who heard what, and when."""
    def __init__(self, ice):
        self.ice, self.minute, self.heard = ice, 0, []

    def person(self, name, minutes, and_then=None):
        def call(news):
            self.heard.append((self.minute, name, news))
            self.minute += minutes
            if and_then:
                and_then(news)
        call.__name__ = name                # so that a report can say who it was
        return call

    def table(self):
        for minute, name, news in self.heard:
            print(f"  7:{minute:02}  {name:9} hears: {news}")

def on_the_sheet(ice, spain=None):
    """Six people subscribe. Nadja leaves while she's being called, and enters her brother."""
    p = People(ice)
    def cross_out(news):
        ice.leave(nadja)
        ice.subscribe(p.person("brother", 1))
    nadja = p.person("Nadja", 1, cross_out)
    for call in (p.person("Carlotta", 1), p.person("Agda", 11), p.person("Spain", 2, spain), nadja,
                 p.person("Imre", 1), p.person("Tordis", 1)):
        ice.subscribe(call)
    return p

if __name__ == "__main__":
    ice = Ice()
    if sys.argv[1:] == ["morning"]:
        people = on_the_sheet(ice)
        ice.set("carries")
        people.table()
        names = {name for _, name, _ in people.heard}
        print("never called:", ", ".join(c.__name__ for c in ice.sheet if c.__name__ not in names) or "nobody")
    elif not sys.argv[1:]:
        ice.subscribe(lambda news: print("the sign at the shore shows:", news))
        ice.subscribe(lambda news: print("the diary notes:", news))
        ice.set("carries")
        ice.set("closed")
    else:
        sys.exit("Run: python3 step1.py     or: python3 step1.py morning")
```

```text
$ python3 step1.py
the sign at the shore shows: carries
the diary notes: carries
the sign at the shore shows: closed
the diary notes: closed
```

`python3 step1.py morning` shows the morning on which Imre is skipped.

**Step 2: a round that survives its listeners.** Each line of the sheet becomes an entry with a mark. `subscribe` returns the handle. The loop walks over a copy, looks at the mark, and puts a `try` around each call. On this morning somebody in Spain shouts:

```python
# Step 2: a round that survives its listeners. Copy, mark, try, and a handle for leaving.
# Run: python3 step2.py
import sys
from step1 import on_the_sheet

class Entry:
    __slots__ = ("call", "left")            # one line of the sheet: whom to call, and "has left"
    def __init__(self, call):
        self.call, self.left = call, False

class SafeIce:
    def __init__(self, report=None):
        self.news, self.sheet = None, []
        self.report = report or (lambda name, error: print(f"  {name} failed: {error}", file=sys.stderr))

    def subscribe(self, call):
        entry = Entry(call)
        self.sheet.append(entry)
        def leave():                        # the handle. Calling it twice does no harm
            if not entry.left:
                entry.left = True
                self.sheet.remove(entry)
                entry.call = None           # a forgotten handle keeps nobody alive
        return leave

    def leave(self, call):                  # the old way still works: look for the call
        for entry in self.sheet:
            if entry.call == call:
                entry.left, entry.call = True, None
                self.sheet.remove(entry)
                return

    def set(self, news):
        self.news = news
        self.round(news)

    def round(self, news, stop=lambda: False):
        for entry in list(self.sheet):      # a copy: the original may change now
            if stop():
                return
            if entry.left:                  # it left after the copy was made
                continue
            name = getattr(entry.call, "__name__", "somebody")
            try:
                entry.call(news)
            except Exception as error:      # one bad call costs only itself
                self.report(name, error)

if __name__ == "__main__":
    def shout(news):
        raise RuntimeError("never call this number again!")
    ice = SafeIce(report=lambda name, error: print(f"  report: {name} failed: {error}"))
    people = on_the_sheet(ice, spain=shout)
    ice.set("carries")
    people.table()
    print("on the sheet now:", ", ".join(e.call.__name__ for e in ice.sheet))
```

```text
$ python3 step2.py
  report: Spain failed: never call this number again!
  7:00  Carlotta  hears: carries
  7:01  Agda      hears: carries
  7:12  Spain     hears: carries
  7:14  Nadja     hears: carries
  7:15  Imre      hears: carries
  7:16  Tordis    hears: carries
on the sheet now: Carlotta, Agda, Spain, Imre, Tordis, brother
```

Imre is called, Nadja's brother has to wait for the next news, and the shout stands in a report. Note `entry.call = None` in the handle. The handle knows the entry, the entry knows the function, and the function knows the window. If somebody keeps the handle after leaving, this line cuts the chain, and the window can go. (`__slots__` only says that an entry has these two fields and no others, which saves memory.) And `except Exception` lets Ctrl-C through, which isn't a fault of a listener.

**Step 3: one round at a time.** `set` puts the news into a waiting line. If a round is already running, that's all. Otherwise it does rounds until the line is empty.

```python
# Step 3: one round at a time. A listener may change the subject, and nobody ends up with old news.
# Run: python3 step3.py     or: python3 step3.py forever
import sys
from collections import deque
from step1 import Ice, People
from step2 import SafeIce

class OneRound(SafeIce):
    """latest=True is for a state: only the newest news counts. latest=False is for events: each one is told, in order."""
    def __init__(self, latest=True, limit=100, report=None):
        super().__init__(report)
        self.latest, self.limit, self.waiting, self.busy = latest, limit, deque(), False
        self.whole = True                   # False: a round was broken off by an error

    def set(self, news):
        if self.latest and news == self.news and (self.whole or self.busy):
            return                          # no change, no round
        self.news = news
        self.waiting.append(news)
        if self.busy:
            return                          # a round is running: whoever runs it will see the news
        self.busy, self.whole, rounds = True, False, 0
        try:
            while self.waiting:
                rounds += 1
                if rounds > self.limit:
                    raise RuntimeError(f"{self.limit} rounds and no end: two listeners answer each other")
                news = self.waiting.popleft()
                if self.latest and self.waiting:
                    continue                # already old before anybody heard it
                self.round(news, stop=lambda: self.latest and bool(self.waiting))
            self.whole = True
        finally:
            self.busy = False
            self.waiting.clear()

def van(ice, comes_back=False):
    """Imre hears "carries" and drives onto the ice, which cracks. He leaves it at "closed"."""
    p = People(ice)
    def drive(news):
        if news == "carries":
            ice.set("closed")
        elif comes_back:
            ice.set("carries")              # the van is gone, the ice looks good again
    ice.subscribe(p.person("Carlotta", 1))
    ice.subscribe(p.person("Imre", 1, drive))
    ice.subscribe(p.person("Tordis", 1))
    return p

if __name__ == "__main__":
    if sys.argv[1:] not in ([], ["forever"]):
        sys.exit("Run: python3 step3.py     or: python3 step3.py forever")
    subjects = {"round within a round": Ice(), "each news, in order": OneRound(latest=False), "only the newest": OneRound()}
    if not sys.argv[1:]:
        for name, ice in subjects.items():
            people = van(ice)
            ice.set("carries")
            print(name)
            people.table()
            print("  Tordis's last news:", [news for _, who, news in people.heard if who == "Tordis"][-1])
    else:
        for name, ice in subjects.items():
            people = van(ice, comes_back=True)
            try:
                ice.set("carries")
            except RuntimeError as error:   # RecursionError is one of them
                end = "RecursionError" if isinstance(error, RecursionError) else f"RuntimeError: {error}"
            calls = sum(who == "Imre" for _, who, _ in people.heard)
            print(f"{name}\n  Imre was called {'more than 100' if calls > 100 else calls} times, then {end}")
```

The first part of the output stands in `CL-14`. The last part is the one we wanted, Tordis ends with "closed":

```text
$ python3 step3.py
...
only the newest
  7:00  Carlotta  hears: carries
  7:01  Imre      hears: carries
  7:02  Carlotta  hears: closed
  7:03  Imre      hears: closed
  7:04  Tordis    hears: closed
  Tordis's last news: closed
```

For a state, `stop` breaks off the old round as soon as something newer is waiting. The equality check in `set` compares with the newest value, also if nobody has heard it yet. `whole` is the way back after an error: if a round was broken off, some haven't heard the newest value, so the same value may be set once more and starts a new round.

What this subject still can't do: it isn't made for several threads. For that, the list, `waiting` and `busy` need a lock, and the calls have to happen outside of it. `shared.py` in `CL-15` shows how.

<a id="by-24"></a>
## `BY-24` Break It: Imre Comes Back
<!-- Build Your Own |  | What an argument without an end does to each of the three subjects -->
Now the van leaves the ice, the ice looks good again, and Imre sees it. Each call to him changes the ice once more:

```text
$ python3 step3.py forever
round within a round
  Imre was called more than 100 times, then RecursionError
each news, in order
  Imre was called 100 times, then RuntimeError: 100 rounds and no end: two listeners answer each other
only the newest
  Imre was called 100 times, then RuntimeError: 100 rounds and no end: two listeners answer each other
```

The plain loop goes one round deeper each time, until Python gives up with a `RecursionError`: too many calls within calls. Step 3 stays at the same depth, and would run forever without the limit. The error comes to whoever called `set` first, the sensor, which is innocent. But it comes, it's always the same, and it says what's going on.

A fourth variant is step 2 with rounds within rounds. **It crashes Python 3.9 on purpose.** Nothing is lost, but on a Mac a window with a report opens, which you can close:

```bash
python3 -c 'from step3 import *; ice = SafeIce(); van(ice, comes_back=True); ice.set("carries")'
```

Here the `try` around each call catches even the error "too many calls within calls". When we tried it, Python 3.9.6 ended the whole program with `Cannot recover from stack overflow`. Python 3.15 printed one line, `Imre failed: maximum recursion depth exceeded`, and `set` returned to the sensor as if the morning had gone well. A protection that's added alone can make things worse.

The other programs of this page: `morning.py`, `rules.py`, `libs.py` (needs Node and Java), `lock.py`, `own_lock.py`, `shared.py`, `leak.py`, `leak_time.py`, `diamond.py` and `signals.py`.

<a id="by-25"></a>
## `BY-25` Exercises
<!-- Build Your Own |  | Three small extensions with answers that run -->
**1. Once (easy).** Nadja wants to hear one piece of news and then leave by herself. Write `once(ice, call)`. It returns a handle too, for those who want to leave before that.

<details><summary>Answer</summary>

```python
# Exercise 1: once(). The listener hears one piece of news and leaves.
# Run: python3 ex1.py
from step3 import OneRound

def once(ice, call):
    def first(news):
        leave()                              # first leave, then work: if call fails, it's gone all the same
        call(news)
    leave = ice.subscribe(first)
    return leave                             # who wants to leave before the first news can do so

ice, heard = OneRound(), []
once(ice, lambda news: heard.append(("Nadja", news)))
ice.subscribe(lambda news: heard.append(("Imre", news)))
early = once(ice, lambda news: heard.append(("Agda", news)))
early(); early()
ice.set("carries"); ice.set("closed")
print(heard)
assert heard == [("Nadja", "carries"), ("Imre", "carries"), ("Imre", "closed")]
```

```text
$ python3 ex1.py
[('Nadja', 'carries'), ('Imre', 'carries'), ('Imre', 'closed')]
```

Agda left before the first news, twice, and the second time did no harm. Why does `first` leave before it calls? If `call` fails, Nadja is gone all the same. And if `call` changes the ice, a subject with rounds within rounds (steps 1 and 2) would call `first` a second time. With step 3 that can't happen, because the next round starts only after this one.
</details>

**2. Two fields (medium).** One field shows centimeters, the other inches. Whoever changes one changes the other. Connect two subjects like this, and find out why it ends with step 3 and not with step 1. Then type 15.1.

<details><summary>Answer</summary>

```python
# Exercise 2: two fields that follow each other, centimeters and inches.
# Run: python3 ex2.py
from step1 import Ice
from step3 import OneRound

def follow(make, start):
    cm, inch, calls = make(), make(), []
    cm.subscribe(lambda v: (calls.append("cm"), inch.set(round(v / 2.54, 1))))
    inch.subscribe(lambda v: (calls.append("inch"), cm.set(round(v * 2.54, 1))))
    try:
        cm.set(start)
        return f"{len(calls)} calls, {cm.news} cm = {inch.news} in"
    except RecursionError:
        return "RecursionError"

print("plain loop:            ", follow(Ice, 15.0))
print("equal value, no news:  ", follow(OneRound, 15.0))
print("somebody types 15.1:   ", follow(OneRound, 15.1))
```

```text
$ python3 ex2.py
plain loop:             RecursionError
equal value, no news:   2 calls, 15.0 cm = 5.9 in
somebody types 15.1:    3 calls, 15.0 cm = 5.9 in
```

15.0 cm are 5.9 inches, and 5.9 inches are 15.0 cm (14.986, rounded). An equal value is no news, so it ends. But 15.1 cm are also 5.9 inches, and on the way back they become 15.0: the program overwrites what somebody has just typed. The check for equality stops the circle, and it doesn't make the circle right. Better: keep one value, the centimeters, and let both fields only show it.
</details>

**3. The leak test (hard to think of, easy to write).** Write a function that opens and closes a window a hundred times and says how many listeners each time leaves behind.

<details><summary>Answer</summary>

```python
# Exercise 3: a test that finds forgotten listeners.
# Run: python3 ex3.py
from step3 import OneRound

def leaks(ice, open_window, times=100):
    """Opens and closes a window. Whoever forgets to leave makes the sheet longer."""
    open_window(ice)()                       # once before counting: some things are only set up the first time
    before = len(ice.sheet)
    for _ in range(times):
        open_window(ice)()
    return (len(ice.sheet) - before) / times

def careful(ice):
    leaves = [ice.subscribe(lambda news: None), ice.subscribe(lambda news: None)]
    return lambda: [leave() for leave in leaves]

def forgetful(ice):
    leaves = [ice.subscribe(lambda news: None), ice.subscribe(lambda news: None)]
    return leaves[0]                         # the second handle is lost

for window in (careful, forgetful):
    print(f"{window.__name__:10} leaves {leaks(OneRound(), window):.0f} listeners behind each time")
```

```text
$ python3 ex3.py
careful    leaves 0 listeners behind each time
forgetful  leaves 1 listeners behind each time
```

The one call before counting is important: many programs set something up the first time and keep it on purpose. Only growth is a leak.
</details>

# Reference
Mistakes, formulas, words and sources.

<a id="rf-26"></a>
## `RF-26` What People Get Wrong
<!-- Reference | Look it up | Eleven sentences that sound right -->
| What people say | What's true |
|---|---|
| "Listeners run in the background" | They run one after the other inside `set`, on the caller's thread. Only what an `async` listener does after its first `await` comes later (`SN-05`) |
| "A copy of the list solves it" | It skips nobody, but in 20 of 55 pairs it calls somebody who has left. It needs the mark (`CL-11`) |
| "Java would throw an exception" | Not if the last but one is being called. In 10 of 55 pairs `ArrayList` skips somebody in silence (`CL-12`) |
| "The one who changes something last wins" | With rounds within rounds, those further down hear the old news last (`CL-14`) |
| "A lock that lets its own thread in again is safe" | Not if the listener waits for another thread (`CL-15`) |
| "Closed means gone" | A closed window on a sheet stays in memory and is called at every change (`LT-16`) |
| "Weak references make leaving unnecessary" | They act when the collector comes. In Python a function written directly into the call is even gone at once (`LT-17`) |
| "`removeEventListener` with the same code removes it" | It needs the same function, not one that looks the same (`SN-08`) |
| "Entered twice, removed once, and it's gone" | The browser's rule keeps one entry. Node's `EventEmitter` keeps two, and one is left (`SN-08`) |
| "We call `dispose`, so there's no leak" | It depends on *when*. 197 handles waited for the end of an editor that never came (`RC-22`) |
| "Observer and Publish/Subscribe are the same" | Here nobody stands in between and nothing is stored. If the program ends, the rest of the round is lost (`SN-09`) |

<a id="rf-27"></a>
## `RF-27` Formulas & Glossary
<!-- Reference |  | The four sums of this page and its words -->
| Question | Formula | Example |
|---|---|---|
| How long does `set` take? | sum of all listeners | 1 + 11 + 2 + 1 + 1 + 1 = 17 ms |
| How fast does a line of notes grow? | arrivals − 1,000 / (ms per note), per second | 100 − 90.9 = 9.1 |
| How many pairs go wrong in a plain loop over *n*? | *n*(*n* − 1) / 2 of *n*² | 10 of 25 |
| Calculations in *k* diamonds, everybody calls on | 4 × (2^*k* − 1), sorted 3 × *k* | 4,092 and 30 |

The words of the lake stand in `ID-04`. These came later:

| Word | Meaning | Picture |
|---|---|---|
| Push, pull | the call brings the value, or the listener fetches it | "15 centimeters", or "come and look" |
| State, event | only the newest counts, or each one counts | what's on the board, or what has happened |
| Batching | several changes, one round | calling only in the evening |
| Nested notification | a round that starts inside another one | "closed" in the middle of "it carries" |
| Lapsed listener | subscribed, and no longer needed | the number in Spain |
| Weak reference | address that keeps nothing alive | a number in pencil that fades when its owner goes |
| Glitch | a result out of new and old values | a sign that's neither open nor closed |
| Signal | value that notes who reads it | a board that remembers who looked at it |

<a id="rf-28"></a>
## `RF-28` Sources
<!-- Reference |  | Where every number comes from -->
The pattern was given its name and form in the book "Design Patterns" by Gamma, Helm, Johnson and Vlissides (1994) [[15]](#r15).

| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | OpenJDK 26, `java/util/Observable.java`, note on its deprecation [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/Observable.java) | `read` |
| <a id="r2"></a>2 | WHATWG, DOM Standard, chapter 2 "Events", as read on December 31, 2026 [link](https://dom.spec.whatwg.org/) | `read` |
| <a id="r3"></a>3 | Node.js 26.15.1, `lib/events.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/lib/events.js) | `read` |
| <a id="r4"></a>4 | Node.js 26.15.1, `lib/internal/event_target.js` [link](https://raw.githubusercontent.com/nodejs/node/v26.15.1/lib/internal/event_target.js) | `read` |
| <a id="r5"></a>5 | OpenJDK 26, `java/util/ArrayList.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/ArrayList.java) | `read` |
| <a id="r6"></a>6 | VS Code 1.151.1, `src/vs/base/common/event.ts` [link](https://raw.githubusercontent.com/microsoft/vscode/1.151.1/src/vs/base/common/event.ts) | `read` |
| <a id="r7"></a>7 | Linux 7.4, `include/linux/notifier.h` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/notifier.h) | `read` |
| <a id="r8"></a>8 | Linux 7.4, `kernel/notifier.c` [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/kernel/notifier.c) | `read` |
| <a id="r9"></a>9 | Python 3.15 documentation, "weakref: Weak references" [link](https://docs.python.org/3/library/weakref.html) | `read` |
| <a id="r10"></a>10 | TC39, "JavaScript Signals standard proposal", README at commit 9124ed9 [link](https://raw.githubusercontent.com/tc39/proposal-signals/9124ed91b24bb02ff7408b2fcf5abb6e18b095d7/README.md) | `read` |
| <a id="r11"></a>11 | TC39, "Stage 1 Proposals", with the meetings of April and June 2024 [link](https://raw.githubusercontent.com/tc39/proposals/442c38c9d02aafadd1e2cb43416c777427adf121/stage-1-proposals.md) | `read` |
| <a id="r12"></a>12 | John Resig, "Learning from Twitter", January 20, 2011 [link](https://johnresig.com/blog/learning-from-twitter/) | `read` |
| <a id="r13"></a>13 | VS Code, pull request 216763, "fix settings editor memory leak", June 2024 [link](https://github.com/microsoft/vscode/pull/216763) | `read` |
| <a id="r14"></a>14 | VS Code, pull request 219726, "fix: memory leak in extension tabs", July 2, 2024 [link](https://github.com/microsoft/vscode/pull/219726) | `read` |
| <a id="r15"></a>15 | Gamma, Helm, Johnson, Vlissides, "Design Patterns", Addison-Wesley 1994 | `lit` |
