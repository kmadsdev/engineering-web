<!-- HP-05.55 | deep | M -->
# State
`HP-05.55` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns · about 56 minutes

The same button does different things, depending on the moment in which you press it. The State pattern is one of four ways to write that down so that no moment is forgotten. Phone calls, orders in a shop and music players are built like this. After this page you can explain at dinner why a letter hides a gap that a table shows at once, write the same machine in four ways, and say for each of them who finds a forgotten case, and when.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Enums](../../building-blocks/enums/README.md). **Leads to**: [Strategy](../strategy/README.md), [Design a Vending Machine](../../easy-problems/design-a-vending-machine/README.md), [Futures & Async/Await](../../execution-models/futures-async-await/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Four-Page Letter</a></td><td>How a careful letter can hide a gap from everybody who reads it</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Table on the Fridge</a></td><td>How the same words show their gap from across the room</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">Four Cards</a></td><td>Why Zeno needs to read only six lines, whatever happens</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Bathroom to the Program</a></td><td>The same gap in a phone, seven words, and where you met them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 16 minutes</td></tr>
    <!-- Four Ways -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Four Ways</h3>
    <h8>The same 30 squares</h8></td>
    <td nowrap><code>FW-05</code></td><td><a href="#fw-05">Nested Conditions</a></td><td>The letter as a program, and where its gaps disappear</td></tr>
    <tr><td nowrap><code>FW-06</code></td><td><a href="#fw-06">Transition Tables</a></td><td>The machine as data that can be printed, counted and checked</td></tr>
    <tr><td nowrap><code>FW-07</code></td><td><a href="#fw-07">State Objects</a></td><td>One class per state, and only the card on top is asked</td></tr>
    <tr><td nowrap><code>FW-08</code></td><td><a href="#fw-08">Sealed Types</a></td><td>When the compiler counts the squares</td></tr>
    <tr><td nowrap><code>FW-09</code></td><td><a href="#fw-09">Who Finds the Hole</a></td><td>The same square is forgotten in all versions: compiler, start, test or never</td></tr>
    <tr><td nowrap><code>FW-10</code></td><td><a href="#fw-10">One State More</a></td><td>Where each version has to be changed when the machine grows</td></tr>
    <tr><td nowrap><code>FW-11</code></td><td><a href="#fw-11">Choosing a Form</a></td><td>Which form for which machine, and when none of them</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 21 minutes</td></tr>
    <!-- Under the Hood -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Under the Hood</h3>
    <h8>A few hundred milliseconds</h8></td>
    <td nowrap><code>UH-12</code></td><td><a href="#uh-12">A Close Too Early, in Slow Motion</a></td><td>What the two programs do between the tap and the answer</td></tr>
    <tr><td nowrap><code>UH-13</code></td><td><a href="#uh-13">Thirty Squares Aren't Enough</a></td><td>A fault that no single square shows, and that four evenings of 9,330 do</td></tr>
    <tr><td nowrap><code>UH-14</code></td><td><a href="#uh-14">Data of One State</a></td><td>Why the count of failed tries should exist only where it means something</td></tr>
    <tr><td nowrap><code>UH-15</code></td><td><a href="#uh-15">Who May Change the State</a></td><td>One place that writes, and a shaft with seven switches</td></tr>
    <tr><td nowrap><code>UH-16</code></td><td><a href="#uh-16">An Event During an Action</a></td><td>How one tap sets the state twice, and leaves the wrong one</td></tr>
    <tr><td nowrap><code>UH-17</code></td><td><a href="#uh-17">Typestate</a></td><td>A call that doesn't exist in the wrong state, and the hole in this idea in Java</td></tr>
    <tr><td nowrap><code>UH-18</code></td><td><a href="#uh-18">TCP: Letter, Switch and Table</a></td><td>One famous machine, written down in three of the four forms</td></tr>
    <tr><td nowrap><code>UH-19</code></td><td><a href="#uh-19">async Functions</a></td><td>The state machine that a compiler writes for you</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From their own texts</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">curl, 2020 to 2023: A Decision Forgotten Between Two Calls</a></td><td>A function became a state machine, and one variable didn't</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Node.js, 2019: A Parser Becomes a Drawing</a></td><td>What was gained when a hand-written machine was described instead of coded</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>The same evening each time</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">One Machine, Four Notations</a></td><td>From the letter to a program that the compiler checks</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Exercises</a></td><td>Four questions, from one line to a machine of your own</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">What People Get Wrong</a></td><td>Eight sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The words of this page once more, each in one line</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
An evening with a small child, and a letter of four pages. No computer needed.

<a id="id-01"></a>
## `ID-01` The Four-Page Letter
<!-- The Idea | A scene | How a careful letter can hide a gap from everybody who reads it -->
Zeno looks after little Maite for the first time. Her mother Oihana has thought of everything and left him a letter, four pages long. It's sorted by what can happen. "If she cries: when she's eating, find the spoon. When she's asleep, wait two minutes. When she's in the bath, hand her a duck ..." Then comes "If the phone rings", then the door, and so on, with six headings in all.

![A small white plastic bathtub on a frame that rests on the rim of a big bathtub. There's water in it, and yellow rubber ducks](./figures/baby-bath.jpg)
*Figure 1: A baby bath from the 1950s, with water and ducks. Whoever stands beside one has no hand free for four pages of text. Photo: Batternut, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:%27The_Poppet%27_-_1950s_baby_bath.jpg). Scaled down.*

At a quarter past seven Maite sits in her bath, the tap is running, and the phone rings. Zeno finds the right heading. Asleep: answer quickly. Eating: call back later. Playing: answer. The bath isn't there. Perhaps it's further down? He lifts Maite out, wraps her in a towel and reads on, page three, page four. When he's sure that the letter has no answer, the phone has long stopped, and he's standing in water.

![Three pictures. Zeno holds a letter of four pages while the phone rings. He looks for the bath under the heading phone, then on the other pages, and finds nothing. Meanwhile the tub runs over](./figures/letter.svg)
*Figure 2: The letter isn't wrong in any line. What's missing is a line, and a missing line can't be seen.*

Oihana had read her letter twice before she left. Everything in it was right. Nobody reads a text and stops at the sentence that isn't there.

<a id="id-02"></a>
## `ID-02` The Table on the Fridge
<!-- The Idea |  | How the same words show their gap from across the room -->
The next morning Oihana writes the same letter once more, but as a table. Four rows for what Maite is doing: eating, bath, asleep, playing. Six columns for what can happen. That makes 4 × 6 = 24 squares. The answers of her letter fill 21 of them. Two more belong to a child who's asleep and rubs her eyes, or smells. The letter said nothing there, because nothing is to be done. Now that needs words as well, and she writes "leave her".

![A table with four rows, eating, bath, asleep and playing, and six columns. 23 squares are filled in. The square bath and phone is empty and has a red frame](./figures/fridge.svg)
*Figure 3: 21 answers come from the letter, and "leave her" stands twice where it was silent on purpose. The table gives every case a place, also the one without an answer.*

And one square is still empty. She sees it from the door: bath and phone. The letter had the same gap. It just had no spot where the gap could have been. Now she fills it in: let it ring.

"Leave her" is an answer too. It means that somebody has thought about this case. An empty square means that nobody has. In the letter the two looked the same, because both were silence.

<a id="id-03"></a>
## `ID-03` Four Cards
<!-- The Idea |  | Why Zeno needs to read only six lines, whatever happens -->
A table on the fridge is of little use to somebody who's kneeling beside a bathtub. So Oihana cuts it into its four rows, and each row becomes a card. The next time four cards lie on the shelf in the bathroom, one on top of the other. **Only the card on top counts.**

![Three pictures. The card Bath lies on top and says let it ring. When Maite has had enough, the card names the next one, Asleep. The phone rings again, and the new card says answer quickly](./figures/cards.svg)
*Figure 4: The phone rings twice, and twice Zeno does something else, without a single "it depends". The top card has already decided that.*

In the bath the phone rings. The top card says: let it ring. When Maite has had enough, the same card says: Asleep. So Zeno dries her, puts her to bed, and puts the card Asleep on top. The phone rings again, and now the answer is "answer quickly", before it wakes her.

Zeno never asks "what is she doing right now, and which line fits?" The card on top is the answer to the first half of the question. And the change is written on the card as well: from "bath", "had enough" leads to "asleep".

<a id="id-04"></a>
## `ID-04` From the Bathroom to the Program
<!-- The Idea |  | The same gap in a phone, seven words, and where you met them today -->
At the restaurant Oihana takes out her phone and wants to see Maite sleeping. She taps "open", and the phone calls the camera in Maite's room. That takes a moment. In this moment the waiter comes, and she taps "close".

The program knows what "close" means when the picture is there. It knows what it means when nothing is open. For the short time in between, nobody wrote a line. So the tap does nothing, the camera answers, and the picture runs in her pocket for the whole evening. It's Zeno's evening once more. The bath is the moment of calling, and the ringing phone is her tap on "close": a thing that everybody knows, in a moment that nobody thought of.

![Two rows with three moments each: nothing open, calling, picture running. In the upper row the tap close has an answer in the first and the third moment and a red question mark in the second, and behind it the picture runs in a pocket. In the lower row the second moment says: say goodbye](./figures/moments.svg)
*Figure 5: Above the program with the gap, below the one without. One square makes the difference between a quiet phone and a picture that runs all evening.*

| Word | In the scene | In plain words |
|---|---|---|
| **State** | what Maite is doing: the card on top | the situation that decides what an event means. There's always exactly one |
| **Event** | the phone rings, she cries | something that happens, and that needs an answer |
| **Square** | bath and phone | one state together with one event |
| **Action** | hand her a duck | what's done as an answer |
| **Transition** | "had enough" leads to the card Asleep | the change from one state to the next |
| **Stay** | "leave her" | heard, and nothing changes. Somebody decided that |
| **Hole** | the empty square | a case that nobody thought of |

**Where the picture stops being true.** Zeno has common sense. Without an answer he does something sensible, or at least he notices that he has none. A program has only what somebody built into it, its author or the makers of its language. If none of them made it complain about a hole, it goes on as if nothing had happened, and the harm shows later and somewhere else. And a child can be half asleep on the carpet, between two rows of the table. A program is always in exactly one state.

**Where you've met it.** The one button of your headphones: it starts, stops, or takes a call. A washing machine that won't open its door while there's water in the drum. "You've already sent this form."

**In one breath**: What an event means depends on the state in which it arrives, so every state needs an answer to every event. Whether you write that as a letter, as a table or as cards, the number of cases is the same. The difference is who notices the one that's missing.

How does each of these forms look in a program, and who notices?

# Level 2: How it works
Oihana's app has more moments than Maite's evening. The call to the camera (in shops it's called a baby monitor) can fail, the line can break, and the camera can refuse because another phone is watching. This page writes the part of the app that keeps track of all that, and nothing else.

The five **states** are `OFF`, `OPENING` (it's calling), `OPEN` (the picture runs), `CLOSING` (it has said goodbye and waits for the confirmation) and `WAITING` (the call failed, and it will try again soon). The six **events** come from three sides: from Oihana, from the monitor and the network, and from the phone's own clock.

![Oihana sends open and close to the machine. The monitor sends ready, bye and lost through the network. The clock sends timer. The machine sends actions back to the screen and to the monitor](./figures/parts.svg)
*Figure 6: The machine sits in the middle. It gets events, one at a time, and answers each with an action. This page builds only the box in the middle.*

| Event | It means | Action | It means |
|---|---|---|---|
| `open`, `close` | Oihana taps | `dial` | call the monitor |
| `ready` | the monitor has answered, the picture is coming | `show`, `hide` | picture on the screen, or off |
| `bye` | the monitor hangs up: it refuses, it ends, or it confirms our goodbye | `say bye` | tell the monitor that we're hanging up |
| `lost` | the line is broken | `wait 2 s` | drop the line, try again after this pause |
| `timer` | the clock says: that was long enough | `stop`, `show busy` | drop the planned try, or tell her that another phone is watching |


```mermaid
stateDiagram-v2
    [*] --> OFF
    OFF --> OPENING: open
    OPENING --> OPEN: ready
    OPENING --> CLOSING: close
    OPENING --> WAITING: lost, timer
    OPENING --> OFF: bye
    OPEN --> CLOSING: close
    OPEN --> WAITING: lost
    OPEN --> OFF: bye
    CLOSING --> OFF: lost, bye, timer
    WAITING --> OPENING: open, timer
    WAITING --> OFF: close
```
*Figure 7: The whole machine, with 11 arrows for 15 squares in which something changes. The other 15 squares aren't in the drawing: there the state stays.*

How to find the states and draw them is the subject of [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md). Here the drawing is finished, and the question is how it becomes a program. The normal way through:

1. Oihana taps. The app calls `handle("open")`: it starts the **function** `handle`, a piece of the program with a name of its own, and hands it the word `open`.
2. The machine looks up its state, `OFF`, and the event. It finds the next state, `OPENING`, and the action, `dial`.
3. It stores the next state and returns the action as a text. The app around it carries the action out.
4. Later `ready` comes in. Now the state is `OPENING`, the answer is `OPEN` and `show`, and so on.

The machine itself never touches the network, the screen or the clock. That's why every program on this page can try thousands of evenings in a second.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| States × events | 5 × 6 = 30 squares | set, calc |
| Squares in which the state changes, and in which it stays | 15 and 15 | calc, counted in the table below |
| Way from the phone to the monitor | 300 ms (thousandths of a second) in each direction | set |
| Oihana taps "close" | 400 ms after "open" | set |
| Patience in `OPENING`, and in `CLOSING` | 5 s, and 2 s, then `timer` comes | set |
| Pause in `WAITING` | 1, 2, 4, then always 8 s, by the number of failed tries in a row | set |
| The picture | 1 Mbit/s (a million bits a second, 8 bits are one byte), for an evening of 3 hours | set |
| Data of a forgotten evening | 1,000,000 ÷ 8 × 10,800 s = 1.35 GB | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude. The programs were written in Python and Java. What the page says about other languages rests on their documents.

<a id="fw-05"></a>
## `FW-05` Nested Conditions
<!-- Four Ways | The same 30 squares | The letter as a program, and where its gaps disappear -->
The first form is Oihana's letter: `if` inside `if`. The outer one asks what happened, the inner one asks for the state. This is the paragraph "if `close` arrives":

```python
        elif event == "close":
            if self.state == "OPENING":
                self.state = "CLOSING"
                return "say bye"
            elif self.state == "OPEN":
                self.state = "CLOSING"
                return "hide, say bye"
            elif self.state == "WAITING":
                self.state = "OFF"
                return "stop"
```

Three states are named. What about `OFF` and `CLOSING`? In them, no question fits. The program runs past all of them (it "falls through") to the last line of the function, `return ""`, and nothing changes. That's intended here. But the program doesn't say so. Remove the two lines for `OPENING`, and it falls through in exactly the same way, without any message.

- **What it shows well**: everything about one event in one place, and special cases with a condition of their own.
- **What it hides**: which of the silent squares were meant to be silent. Of the 30, this program names 15.
- **Turned around**: it can also ask for the state first and then for the event, mostly with `switch`, which jumps to one of several cases by a value. Then it's sorted like the cards. The silence stays the same.

<a id="fw-06"></a>
## `FW-06` Transition Tables
<!-- Four Ways |  | The machine as data that can be printed, counted and checked -->
The second form is the table on the fridge. The rule leaves the program and becomes data, and the program shrinks to "look up the square and do what it says".

```python
GRID = """
         open          ready      close             lost               bye           timer
OFF      OPENING/dial  .          .                 .                  .             .
OPENING  .             OPEN/show  CLOSING/bye       WAITING/wait       OFF/busy      WAITING/wait
OPEN     .             .          CLOSING/hide+bye  WAITING/hide+wait  OFF/hide      .
CLOSING  .             .          .                 OFF                OFF           OFF
WAITING  OPENING/dial  .          OFF/stop          .                  .             OPENING/dial
"""
```

A dot means: stays, on purpose. `CLOSING/hide+bye` means: next state `CLOSING`, and the actions are "hide the picture" and "say bye". When the program starts, a function reads the text and counts. A row with five squares instead of six stops it at once.

- **What it shows well**: everything. You see all 30 squares, you can print them, count them, compare them with a drawing, and check them in one loop.
- **What it costs**: the squares hold only names of actions. As soon as an action needs a value of its own, such as the length of the pause, the program around the table has to know about it. A condition ("only if fewer than three tries") doesn't fit into a square either. It needs a new sort of entry or a state of its own.
- **Where it's weak**: a dot typed by mistake looks like a decision. And `load` checks only what it was told to check. A misspelled action passes, and so does a second row `OPEN`, which silently replaces the first. An event that's missing in the head line stops the program only when it arrives.

The state machine page has the same form with [refusals instead of dots](../../uml-diagrams/state-machine-diagrams/README.md#sm-06). What should happen with events that make no sense is told there: a wish of a person can be refused, news from outside can only be ignored or reported.

<a id="fw-07"></a>
## `FW-07` State Objects
<!-- Four Ways |  | One class per state, and only the card on top is asked -->
The third form is the stack of cards, and it's the one that's called the **State pattern**, after the book "Design Patterns" of 1994 [[17]](#r17). Each state is a **class**, the plan for things of one kind, and each class has one **method** per event, a function that belongs to such a thing. A thing made from a plan is an **object**. The machine holds one, the card on top, and hands every event to it. This is the card `OPENING`:

```python
class Opening(Card):
    def __init__(self, failed): self.failed = failed
    open = stay
    def ready(self): return Open(), "show"
    def close(self): return Closing(), "say bye"
    def lost(self):  return Waiting(self.failed + 1), wait_text(self.failed + 1)
    def bye(self):   return Off(), "show busy"
    timer = lost
```

Each method returns two things: the card that's on top from now on, and the action. `open = stay` says that a second tap on "open" changes nothing, and it says so aloud. The machine contains no `if` about states any more. Its whole work is one line: `self.top, action = getattr(self.top, event)()`. In words: take the card on top, find its method with the name of the event (`getattr` does that in Python), call it, and put the card that comes back on top. That the same call runs different code depending on the object is [Polymorphism](../../four-pillars/polymorphism/README.md).

**The parent class decides whether holes are seen.** All five cards are children of one class, `Card`, and a child inherits what its parent has. Here the parent only demands: six methods without content, marked as `@abstractmethod`, which means "every child has to write this one itself". In Java and C# the **compiler**, the program that translates source code before it runs, refuses a card that lacks one [[18]](#r18), just as early as in the next form. Python complains only when such a card is first put on top, so at Oihana's first tap. That's why `step3.py` has a small loop that looks at all direct children of `Card` once at the start. (A card made from another card would slip past it.) Often you'll see a parent that already answers everything with "nothing changes", so that each card only writes down what's special. That saves lines, and it turns every forgotten square back into silence.

- **What it shows well**: everything that's true in one state, with the data of this state (more in [Data of One State](#uh-14)).
- **What it costs**: more lines, and the way through the machine is spread over five classes. The question "from where can I get to `OFF`?" means reading all of them.

Sources: [[17]](#r17)[[18]](#r18)

<a id="fw-08"></a>
## `FW-08` Sealed Types
<!-- Four Ways |  | When the compiler counts the squares -->
The fourth form lets the compiler do what Oihana did at the fridge: count the squares, and refuse to go on when one is empty. In Java it needs two things. A `sealed` interface is a type that lists all its kinds. And a `switch` picks one case by a value and gives a result back, here the next step. It must have no `default`, the case for "everything else". This is the part for the state `OPENING`, and you can read each line as "in this case, that". `new Step(...)` holds the next state and the action, `s.failed()` is the count in the state:

```java
            case Opening s -> switch (event) {
                case READY -> new Step(new Open(), "show");
                case CLOSE -> new Step(new Closing(), "say bye");
                case LOST, TIMER -> waiting(s.failed() + 1, "");
                case BYE -> new Step(new Off(), "show busy");
                case OPEN -> stay(s);
            };
```

`sealed interface State permits Off, Opening, Open, Closing, Waiting` tells the compiler: a `State` is one of these five, and there are no others. A `switch` that has to give a value must then cover all of them, and inside each state all six events. Leave one out, and there's no program. Sealed types came with Java 17, `switch` over them with Java 21 [[1]](#r1)[[2]](#r2). Rust refuses as well [[19]](#r19), and so does Swift for lists of your own program [[20]](#r20). Scala only warns [[21]](#r21), and so does GHC, the usual compiler for Haskell, once its option `-W` is on [[22]](#r22). What it means for lists of names in general is in [Switch & Exhaustiveness Checking](../../building-blocks/enums/README.md#en-05).

- **What it shows well**: holes, at the earliest moment there is.
- **The word that switches it off**: `default -> stay(s)`. It makes the program compile today, and also on the day when a sixth state is forgotten in it.
- **What it doesn't show**: a wrong answer. `case CLOSE -> stay(s)` compiles without a word.

Sources: [[1]](#r1)[[2]](#r2)[[19]](#r19)[[20]](#r20)[[21]](#r21)[[22]](#r22)

<a id="fw-09"></a>
## `FW-09` Who Finds the Hole
<!-- Four Ways |  | The same square is forgotten in all versions: compiler, start, test or never -->
All four forms have 30 cases. They cut them differently, and that's the whole difference between them.

![The same table of 5 by 6 squares four times. The letter cuts it into six columns, the table leaves it whole, the cards cut it into five rows, and the types cut it into rows too, with a thick frame](./figures/cuts.svg)
*Figure 8: Letter: one paragraph per event. Cards and types: one piece per state. A letter only mentions the strong squares. The pale ones exist in it as well, but nobody can point at them.*

Now one square is taken out of each version, always the same: `OPENING` and `close`. The program `hole.py` changes the source text, starts it and writes down who complains:

```text
$ python3 hole.py
letter                     only in a test  got 'OPENING' instead of 'CLOSING say bye'
table, square empty        at the start    OPENING: 5 squares filled in, 6 needed
table, a dot by mistake    only in a test  got 'OPENING' instead of 'CLOSING say bye'
cards, checked at start    at the start    Opening has no answer to: close
cards, the parent answers  only in a test  got 'OPENING' instead of 'CLOSING say bye'
types                      by the compiler
Connection.java:21: error: the switch expression does not cover all possible input values
            case Opening s -> switch (event) {
                              ^
1 error
```

![Four moments from left to right: compiler, start, test, the event itself. Types are caught by the compiler. An empty square in the table and a missing method in a card are caught at the start. A dot by mistake, an inherited answer and the letter are found only by the test. Python's match stops at the event itself](./figures/notice.svg)
*Figure 9: Three of the seven holes show up before the first event. Three need somebody who has written down what's expected, or they stay silent for good. The last one stops the program when it happens. From hole.py, and quiet_match.py below.*

The three silent ones have one thing in common: they have a way to answer without anybody having decided. The end of the function, a dot, a parent's method. **It isn't the pattern that finds holes, it's the lack of a silent answer.** Cards with a generous parent are no better than the letter.

And the types are only as good as their compiler. Python has `match`, its own form of `switch`, and `assert_never` for the place that should never be reached [[3]](#r3). A separate type checker reads that before the program runs. Python itself doesn't:

```text
$ python3 quiet_match.py
OPEN     ('CLOSING', 'hide, say bye')
WAITING  ('OFF', 'stop')
OPENING  Expected code to be unreachable, but got: 'OPENING'
```

The program starts and works. Only when `close` meets `OPENING` does it stop with an error. That's later than the start and still much better than silence. (This one needs Python 3.11 or later.)

Sources: [[3]](#r3)

<a id="fw-10"></a>
## `FW-10` One State More
<!-- Four Ways |  | Where each version has to be changed when the machine grows -->
Two wishes arrive. First, the app should look up the monitor's address before it calls: a sixth state, `FINDING`. Second, when the phone goes into the pocket, only the sound should go on: a seventh event, `away`. The program `grow.py` builds both into all four versions, checks on thousands of rows of events that the four still agree, and then compares old and new files.

![Two bar charts of the edits. For the sixth state the letter needs 9, the table 4, the cards 3, the types 5. For the seventh event the letter needs 2, the table 7, the cards and the types 6](./figures/grow.svg)
*Figure 10: The letter is cut by event, so a new event is one new paragraph and a new state goes everywhere. Cards are the other way round. Counted by grow.py from the difference between the files.*

An **edit** is an old line that has to change, or a new block that has to be put in. Each one can be forgotten.

- **A new state** costs the cards 3 edits: the new class, and the two arrows that now lead to it, in `OFF` and in `WAITING`. The letter needs 9, in five of its six paragraphs.
- **A new event** costs the letter 2: its name and one paragraph. The cards need a method in the parent and an answer in each of five classes, and the table a square in each row.
- **Counting lines hides this**: for the event it's 6 or 7 in all four versions, with 2 edits or with 7.
- **The types** need as many edits as the cards or more, and get help with some of them. After nothing but the name `AWAY` was added, `javac`, Java's compiler, reported 5 unfinished `switch`es, one per state. After nothing but `FINDING` it reported 1, the missing case. The two arrows that must now lead to `FINDING` still compile and still lead to `OPENING`. Only a test finds those.

These are the numbers of one small machine and one way of setting lines. What carries over is the direction: whoever is cut by state takes new states easily, whoever is cut by event takes new events easily. This dilemma has a name, the [expression problem](../../four-pillars/polymorphism/README.md#nk-10): kinds and operations can both grow, and each way of cutting favors one of them.

<a id="fw-11"></a>
## `FW-11` Choosing a Form
<!-- Four Ways |  | Which form for which machine, and when none of them -->
Start with the smallest form in which a hole can't stay silent.

| You have | Take | It loses when |
|---|---|---|
| two states and one or two events | an `if`, or a yes-or-no field | a second field joins it. [Two such fields have four combinations](../../uml-diagrams/state-machine-diagrams/README.md#sm-07) |
| many squares, simple actions, or people who want to read the rule | the table | squares need conditions and values of their own |
| states with much code and data of their own | cards, with a parent that demands | new events come often, new states rarely |
| a language whose compiler counts | types, without `default` | the machine comes from a file or changes while the program runs |
| a few states, and mostly special conditions | the letter, plus a test over all squares | the machine grows |

The test over all squares belongs to every row. It's short, and it's the only thing that also finds a wrong answer.

**State or Strategy?** On paper the two patterns look the same: an object holds another object and passes calls on to it. The difference is who exchanges it. A [Strategy](../strategy/README.md) is chosen from outside, for example the way in which a price is computed, and it knows nothing of the other strategies. A state names its own successor, and it changes while the thing lives. Oihana never says "put the card OPENING on top". She taps, and the card decides.

The table finds an empty square, and the compiler finds a missing line. But does a machine that's right in every square also do the right thing in every evening?

# Level 3: Under the hood
The same phone, the same monitor, now with a clock, with data in the states, and with events that come at the wrong moment.

| Parameter | Value | Origin |
|---|---|---|
| Python | 3.9 and later. The outputs of `coro.py` and `quiet_match.py` come from 3.15 | run here |
| Java | 26. The source needs 21 or later | run here |
| Rust, Linux, curl, llhttp | from their documents and sources | read, not run |

<a id="uh-12"></a>
## `UH-12` A Close Too Early, in Slow Motion
<!-- Under the Hood | A few hundred milliseconds | What the two programs do between the tap and the answer -->
Oihana taps "open" and, 400 ms later, "close". The monitor needs 600 ms for its answer. So `close` falls into a gap of 200 ms in which nothing is open yet, and nothing is closed any more. On top runs the letter with the hole of [Who Finds the Hole](#fw-09), below it the cards.

![Two rows, the letter with a hole and the cards. Both dial. Close comes at 400 ms: the letter finds no line for OPENING and stays, the card says bye. At 600 ms the letter shows a picture that nobody wants](./figures/close-too-early.svg)
*Figure 11: The harm doesn't happen at 400 ms, when the line is missing. It happens at 600 ms, in a line that's right. The times come from slow.py.*

| Time | Letter with a hole | Cards |
|---:|---|---|
| 0 ms | `open` in `OFF`: dial, next `OPENING` | the same |
| 300 ms | the call reaches the monitor | the same |
| 400 ms | `close`: is it `OPEN`? No. `WAITING`? No. The end, stays `OPENING` | card `OPENING`, line `close`: say bye, next `CLOSING` |
| 600 ms | `ready` in `OPENING`: show, next `OPEN` | card `CLOSING`, line `ready`: stay |
| 700 ms | | the goodbye reaches the monitor |
| 1,000 ms | | `bye` in `CLOSING`: next `OFF` |
| 3 hours | `OPEN`, 1.35 GB sent | `OFF` |

Two things are worth a second look. The cards also needed the square `CLOSING` and `ready`: the answer was already on its way when the goodbye was said, so it arrives in a state that no longer wants it. **Every wish that can be withdrawn makes such a square**, and it's the one that's missing most often after `OPENING` and `close`.

**One dot stays doubtful: `open` in `CLOSING`.** Oihana closes and wants to look once more within the same second. Her tap vanishes, and after `bye` the phone is `OFF`. On this page that was decided, but it's the same feeling as the hole: she tapped, and nothing happened. A real app shows a gray button, or remembers the wish in a state of its own, `CLOSING_THEN_OPEN`. The table can't tell you that a decision was a poor one. It makes you see that you've made it.

Whoever searches for the fault of the letter finds the picture running because of the line for `ready`, which is right. The log shows nothing for the tap. A machine that writes a line for every event it receives, with the state before and after, makes this fault a matter of minutes.

**Real connections had to fill the same square.** The standard for TCP, the protocol under most connections of the internet, says what a "close" does in its state SYN-SENT, which is our `OPENING`: delete the connection, and return "error: closing" to everything that still waits [[4]](#r4). A browser's WebSocket goes to CLOSING and drops the attempt [[5]](#r5). Both have written it down as a case of its own.

Sources: [[4]](#r4)[[5]](#r5)

<a id="uh-13"></a>
## `UH-13` Thirty Squares Aren't Enough
<!-- Under the Hood |  | A fault that no single square shows, and that four evenings of 9,330 do -->
The test of this page first brings the machine into each state, sends each event, and compares the answer with a table that was typed by hand from the drawing. That's 30 checks. Then it plays every possible row of up to five events: 6 + 36 + 216 + 1,296 + 7,776 = 9,330 evenings, in all four versions.

```text
$ python3 check_all.py
letter  30 of 30 squares right, 9,330 of 9,330 rows as in the letter
table   30 of 30 squares right, 9,330 of 9,330 rows as in the letter
cards   30 of 30 squares right, 9,330 of 9,330 rows as in the letter
types   30 of 30 squares right, 9,330 of 9,330 rows as in the letter
```

Why the second part, if all squares are right? Because the squares only cover the state, and the machine remembers one thing more: `failed`, the number of failed tries in a row. The pause gets longer with it. As soon as a picture has come, the count has to go back to 0. Here is the letter without this one instruction, `self.failed = 0` when `ready` arrives:

```text
$ python3 hole.py reset
squares wrong: 0 of 30
rows wrong: 4 of 9,330
  open lost open ready lost: WAITING hide, wait 2 s
  open lost timer ready lost: WAITING hide, wait 2 s
  open timer open ready lost: WAITING hide, wait 2 s
  open timer timer ready lost: WAITING hide, wait 2 s
```

All 30 squares are right, and 4 of 9,330 evenings are wrong. Each has five events: open, a failure (`lost` or `timer`), the next try (`open` or `timer`), `ready`, and the line breaks again. That's 2 × 2 = 4 rows. Oihana waits 2 s instead of 1. After a long evening with a weak network it's always 8 s, and nobody can say since when.

**A value beside the state is a second state that nobody has drawn.** Either the test covers rows of events, or the value moves to where it can't be left over. That's the next topic. How to test all arrows of a machine, and why three good tests miss so many, is told in [Arrow Coverage](../../uml-diagrams/state-machine-diagrams/README.md#uh-19).

<a id="uh-14"></a>
## `UH-14` Data of One State
<!-- Under the Hood |  | Why the count of failed tries should exist only where it means something -->
Three things have to be remembered: the count of failed tries, the line to the monitor, and the picture. None of them means something in every state. In `OFF` there's no line, and in `OPEN` there are no failed tries.

![A table of five states and three fields. OFF has none, OPENING has failed tries and a line, OPEN a line and a picture, CLOSING a line, WAITING the failed tries. One big object can take 40 shapes, five mean something](./figures/data.svg)
*Figure 12: One big object has a place for everything in every state. Each white square is a value that's left over from earlier, and that somebody can use by mistake.*

If one object holds the state and all three fields, each field is there or not: 2 × 2 × 2 = 8 combinations in each of 5 states, 40 shapes in all. Five of them mean something. The other 35 shouldn't exist, and the program has to clean up at every arrow so that they don't.

Cards and types turn it round. `Opening(failed)` and `Waiting(failed)` carry the count, `Open` doesn't have it at all. The way from `OPENING` to `OPEN` drops it, because the new card has no place for it:

```python
def ready(self): return Open(), "show"        # the count ends here, nobody has to reset it
def lost(self):  return Waiting(1), ...       # in the card Open: the line broke, so this is failure number 1
```

The fault of the last topic can't be written in this form. There's no line that one could forget. The letter and the table needed one, and in the table it's an `if` outside of the grid.

**The timer belongs to one state too.** Whoever enters `OPENING`, `CLOSING` or `WAITING` winds the clock, whoever leaves it stops the clock. Such work at the door is called an entry or exit action, and it's the same for every arrow that leads in or out. This page leaves the clock to the app around the machine. That a stopped clock can ring all the same is the subject of [exercise 3](#by-23).

**One object per state for all connections, or a new one each time?** In `step3.py` no card ever changes. A new failure returns another card with a higher count. Such cards can be shared, with data or without. Sharing goes wrong when a card counts in place, `self.failed += 1`: then one phone's failures lengthen another one's pause. Java's records rule that out, `new Waiting(2)` can't be changed afterwards. What's gained by things that never change is told in [Immutability](../../building-blocks/immutable-objects/README.md).

<a id="uh-15"></a>
## `UH-15` Who May Change the State
<!-- Under the Hood |  | One place that writes, and a shaft with seven switches -->
Three parts can decide what comes next: the state (the card names its successor), the machine around it (the letter), or a table. Each works. What doesn't work is a fourth one: any code in the app that writes `connection.state = "OPEN"` because it seems right at the moment. After that, no table and no compiler says anything about the machine, because it's gone round them.

So there's **one line that writes**, and everybody else sends events. In `step3.py` it's the assignment in `handle`. Nobody outside gets a method such as `set_state`.

![A small motor drives a shaft with red and white plastic discs. Switches with the numbers 1 to 7 sit along both sides, and a dial with a scale of numbers is fixed to the end of the shaft](./figures/cam-timer.jpg)
*Figure 13: A cam timer: seven cams for seven switches. The motor makes 600 turns a minute, the cams one in 6 minutes. Photo: Fylip22, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0), [source](https://commons.wikimedia.org/wiki/File:Sequenceur_a_cames_001.jpg). Scaled down.*

The photo shows the idea in plastic. A cam is a disc with bumps, and its bumps press a switch. All seven discs sit on one shaft, so there's one state, the angle of the shaft, which you can read on the dial. The seven switches aren't seven facts that somebody has to keep in step. They all follow from the angle. For each angle every disc is either high or low: there's no third thing, and no empty square. (The gear between motor and cams makes 600 × 6 = 3,600 turns of the motor into one.) What it can't do is answer an event. It only knows time.

The same rule holds in a program: store the state once, and compute from it what the screen shows, which buttons are gray and whether the clock runs. `picture_visible` as a second field would be a second shaft.

**If two threads send events at once**, both can read the same card and both can act on it: two goodbyes, or a goodbye and a picture. Either all events pass through one queue, which is the next topic, or `handle` runs under a [mutex](../../synchronization-primitives/mutex/README.md), or the new card is put on top with a [compare-and-swap](../../synchronization-primitives/compare-and-swap/README.md), which fails if another card lies there by now. For a state in a database it's an [`UPDATE` with a condition](../../uml-diagrams/state-machine-diagrams/README.md#uh-13).

<a id="uh-16"></a>
## `UH-16` An Event During an Action
<!-- Under the Hood |  | How one tap sets the state twice, and leaves the wrong one -->
An action can bring back an event before it has ended. "Show the picture" calls the screen, the screen reports that the person is already leaving, and `close` is there while the machine is still busy with `ready`. No second thread is needed for that. The machine calls itself, through three other parts.

```mermaid
sequenceDiagram
    autonumber
    participant N as Network
    participant M as Machine
    participant S as Screen
    N->>M: ready
    Note over M: next card: OPEN<br/>(not on top yet)
    M->>S: show
    S->>M: close
    Note over M: top is still OPENING:<br/>say bye, next CLOSING
    M-->>S: done
    S-->>M: done
    Note over M: now puts OPEN on top,<br/>CLOSING is lost
```
*Figure 14: "First the action, then the state": the inner event finishes first, and then the outer one overwrites its result.*

`during.py` plays this in three orders, and a second case in which the line breaks just while the picture is being hidden:

```text
$ python3 during.py
close arrives during 'show'
  action first  OPEN     picture on   dial | show | say bye
  state first   CLOSING  picture off  dial | show | hide | say bye
  queue         CLOSING  picture off  dial | show | hide | say bye
lost arrives during 'hide'
  action first  CLOSING  picture off  dial | show | hide | hide | wait 1 s | say bye (no line!)
  state first   OFF      picture off  dial | show | hide | say bye (no line!)
  queue         OFF      picture off  dial | show | hide | say bye
```

- **Action first**: in the first case the phone has said goodbye, and its own state says `OPEN`, with the picture on. If the monitor confirms the goodbye, `bye` repairs it 600 ms later, and nobody can ever reproduce the flicker. If the confirmation gets lost, the picture stands still on the screen, and the machine takes it for a running one. That's the sort of fault that takes hours: both events were handled, and both squares are right. In the second case it hides the picture twice, and orders a new try in 1 s for a connection that's being closed.
- **State first**: right in the first case. In the second the inner event ends the connection, and then the outer one goes on with the rest of its action, a goodbye on a line that the machine has already given up.
- **A queue**: an event that arrives during a step waits until the step is over, with its state and its whole action. Then each square is handled for itself, as in the drawing. The goodbye still goes out on a line that has just broken, but nothing depends on it any more.

The queue is this method. `step` handles one event completely, with its new state and its action:

```python
    def event(self, event):
        if self.order != "queue":
            return self.step(event)
        self.waiting.append(event)
        if not self.busy:
            self.busy = True
            try:
                while self.waiting:
                    self.step(self.waiting.popleft())
            finally:
                self.busy = False
```

The `finally` is easy to forget. Without it, `busy` stays `True` after an error in an action, and the machine is silent for good. The rule has a name, run to completion, and [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md#uh-15) shows where it comes from. And the state is stored before the action runs. If the action then fails, that's an event as well (`lost`), with a square of its own.

<a id="uh-17"></a>
## `UH-17` Typestate
<!-- Under the Hood |  | A call that doesn't exist in the wrong state, and the hole in this idea in Java -->
So far each event was allowed in each state, and the machine gave an answer. For things that a programmer calls, one can go further: in the wrong state the method doesn't exist. `picture()` is a method of `Open` only. The idea is from 1986 and is called **typestate**: the type of a thing says what you may do with it now [[6]](#r6).

```text
$ python3 typestate.py early
Typestate.java:10: error: cannot find symbol
        System.out.println(opening.picture());
                                  ^
  symbol:   method picture()
  location: variable opening of type Opening
1 error
```

`Opening` has no picture, so the mistake is found while it's being typed. Now the other mistake: asking for the picture after the connection was closed.

```text
$ python3 typestate.py late
after close: picture
```

It compiles and runs. `open.close()` returned a new object of the type `Closing`, but the variable `open` still exists, and with it the old promise. Java can't take it away. Rust can: there, `fn close(self)` takes the object over, and the compiler refuses every later use of the old variable. The Rust book builds a blog post this way, with one type for each state and methods that consume one and return the next [[7]](#r7).

**Where it fits**: things that go through few states in the order of the source code, such as a builder, a file or a transaction. **Where it doesn't**: our connection. Nobody knows while writing the program whether `ready` or `lost` comes first. As soon as the state is decided by the outside world, one variable has to be able to hold all of them. Then it's a sealed type and a `switch` again.

Sources: [[6]](#r6)[[7]](#r7)

<a id="uh-18"></a>
## `UH-18` TCP: Letter, Switch and Table
<!-- Under the Hood |  | One famous machine, written down in three of the four forms -->
TCP has 11 states, and its standard describes them exactly like Oihana's letter. Section 3.10 has eight headings: six calls (`OPEN`, `SEND`, `RECEIVE`, `CLOSE`, `ABORT`, `STATUS`), an arriving segment, and the timeouts. Under each heading the text goes through the states one by one. That's 8 × 11 = 88 pairs to find a place for, on many pages [[4]](#r4).

Linux writes parts of the same machine in two other forms. For arriving segments, the function `tcp_rcv_state_process` has a `switch` over the state [[8]](#r8). And for closing there's a table with one row, from `net/ipv4/tcp.c` [[9]](#r9):

```c
static const unsigned char new_state[16] = {
  /* current state:        new state:      action:	*/
  [0 /* (Invalid) */]	= TCP_CLOSE,
  [TCP_ESTABLISHED]	= TCP_FIN_WAIT1 | TCP_ACTION_FIN,
  [TCP_SYN_SENT]	= TCP_CLOSE,
  [TCP_SYN_RECV]	= TCP_FIN_WAIT1 | TCP_ACTION_FIN,
  ...
  [TCP_NEW_SYN_RECV]	= TCP_CLOSE,	/* should not happen ! */
};
```

That's a column of our table, `close`, in 16 bytes. Each byte holds two things: the next state in its lower half, and the action "send a FIN" (TCP's goodbye) in its highest bit. `linux_row.py` computes the bytes from the source:

```text
$ python3 linux_row.py
new_state = 07 84 07 84 04 05 07 07 89 09 07 0b 07 00 00 00
ESTABLISHED    byte  1 = 0x84: next FIN_WAIT1, send a FIN
SYN_SENT       byte  2 = 0x07: next CLOSE
BOUND_INACTIVE byte 13 = 0x00: next (invalid)
```

- **`84`** is `80` + `04`: send a FIN, next state 4, FIN_WAIT1.
- **`07` at SYN_SENT** is our square `OPENING` and `close`: straight to CLOSE, and no FIN. The other side hasn't agreed to a connection yet, so there's nobody to say goodbye to in this way. Our app does say goodbye, because its monitor starts to send as soon as it's called.
- **The last three `00`** are squares that nobody wrote. C fills what's missing in such a list with 0, and 0 isn't a state of TCP. Slots 14 and 15 are spare. Slot 13 has a name, `TCP_BOUND_INACTIVE`, and a comment in the source calls it a pseudo-state that only a diagnosis tool gets to see [[10]](#r10). So here the hole seems intended. But the table itself doesn't say it, and the compiler didn't ask.

Sources: [[4]](#r4)[[8]](#r8)[[9]](#r9)[[10]](#r10)

<a id="uh-19"></a>
## `UH-19` async Functions
<!-- Under the Hood |  | The state machine that a compiler writes for you -->
A function with `await` in it stops in the middle, gives the processor back, and goes on later at the same place. For that somebody has to remember two things: where it stopped, and its local variables. Those are a state and its data. So **an `async` function is a state machine, and its states are the places where it waits.**

Here is the way into the connection, without a single name of a state:

```python
async def watch():
    failed = 0
    while True:
        event = await Wait("ready, lost or timer")          # OPENING
        if event == "ready":
            break
        failed += 1
        await Wait("the timer")                             # WAITING
    event = await Wait("close or lost")                     # OPEN
    return failed
```

The program sends events into it by hand and looks each time at what Python has kept:

```text
$ python3 coro.py
None   -> line 9, instruction  46, keeps {'failed': 0}, waits for ready, lost or timer
lost   -> line 13, instruction 122, keeps {'failed': 1, 'event': 'lost'}, waits for the timer
timer  -> line 9, instruction  46, keeps {'failed': 1, 'event': 'lost'}, waits for ready, lost or timer
ready  -> line 14, instruction 168, keeps {'failed': 1, 'event': 'ready'}, waits for close or lost
```

The number of the instruction is the state. 46 is `OPENING`, 122 is `WAITING`, 168 is `OPEN`. (In other versions of Python the numbers differ.) `failed` survives, because the whole set of local variables is stored with it. After `timer` the function is back at 46, as the arrow in the drawing goes back.

The C# compiler rewrites an `async` method into a type with such a state, and a comment in its source says it in these words: "Rewrite an async method into a state machine type" [[11]](#r11). Rust builds something like an `enum` in which each waiting place has only the data that's still needed, so its size follows the largest state and not the sum of all [[12]](#r12). That's the cards with their own data once more, written by a program.

**What it's good at**: a way with a clear beginning and end. **What it hides again**: the squares. In its first `await` the function waits for "ready, lost or timer". And if `close` comes? The code above treats everything that isn't `ready` as a failure and would try again. Canceling in the middle of an `await` is the hole of our evening, in a new place.

Sources: [[11]](#r11)[[12]](#r12)

<a id="rc-20"></a>
## `RC-20` curl, 2020 to 2023: A Decision Forgotten Between Two Calls
<!-- Real Cases | From their own texts | A function became a state machine, and one variable didn't -->
curl fetches things from the network, as a command and as a library inside other programs. In early 2020 its author, Daniel Stenberg, rewrote the function that connects through a SOCKS5 proxy, a computer that passes connections on. Until then it had blocked: while it waited, nothing else could run. Afterwards it was a state machine that's called again whenever data arrives. It shipped in version 7.69.0 [[13]](#r13).

**What happened.** SOCKS5 has one byte for the length of a name, so 255 is the longest. If the proxy was meant to look up the address and the name was longer, the function noticed it in its state `INIT` and decided: then curl looks up the address itself, and sends that. The decision went into a local variable, `socks5_resolve_local = TRUE`.

![Two boxes. In the first call the local variable is set to TRUE because the name is too long, then the function returns. In the second call it is FALSE again, and the whole name is copied](./figures/curl.svg)
*Figure 15: The state number was kept, the decision wasn't. If the proxy answers fast enough, there's no second call, and the decision holds.*

If the proxy's answer wasn't there yet, the function returned. At the next call the variable got its first value again at the top of the function. `INIT` was over, so nobody corrected it. The program went on to the step that copies the name for the proxy, with a name that was too long, into a buffer that could be too small [[13]](#r13). `resume.py` replays the mistake without the buffer:

```text
$ python3 resume.py
fast proxy: its answer is there at the first call
  ByHand     sends the address (4 bytes)
  Kept       sends the address (4 bytes)
  Coroutine  sends the address (4 bytes)
slow proxy: the first call finds nothing
  ByHand     sends the name (300 bytes)
  Kept       sends the address (4 bytes)
  Coroutine  sends the address (4 bytes)
```

**The cause** is the topic [Data of One State](#uh-14) from the other side: a value that belongs to the machine was stored in the function. As long as the function ran in one piece, the two were the same. The third row is the same local variable in an `async` function. There the compiler moves it into the state.

**What followed.** The mistake was in versions 7.69.0 to 8.3.0 and became CVE-2023-38545, reported by Jay Satiro. The bug bounty of 4,660 dollars was the largest that curl had paid until then [[13]](#r13)[[14]](#r14). Since 8.4.0 the function doesn't switch any more: a name that's too long is an error, and the case has a test of its own. Stenberg calls the switch itself wrong: whoever asks the proxy to look up a name should get that, or an error. Stenberg also writes that a memory-safe language would have made this family of flaws impossible. It would have stopped the overflow. The forgotten decision would still have sent a wrong request.

**In the language of the scene**: Zeno has decided something at the bathtub, then something else needs him for a moment, and when he goes on he only has the card on top to tell him where he was. What he had decided wasn't written on it.

Sources: [[13]](#r13)[[14]](#r14)

<a id="rc-21"></a>
## `RC-21` Node.js, 2019: A Parser Becomes a Drawing
<!-- Real Cases |  | What was gained when a hand-written machine was described instead of coded -->
Node.js runs JavaScript on servers, and each request that arrives passes through a parser for HTTP. It reads byte by byte and is a state machine through and through: in the method, in the address, after the first line break. For years it was `http_parser`, written in C by hand.

**What people saw.** The project that replaced it says why, in its own description: the old parser was "practically unmaintainable", and even a single new method led to changes in many places. Several other attempts to improve it had failed, because each of them made it a lot slower [[15]](#r15).

**What was changed.** Fedor Indutny described the machine anew, in TypeScript: these are the states, and this byte leads there. A second program, `llparse`, produces the C code from that. The fast tricks, such as comparing several bytes at once, which had been written by hand before, are now the generator's work.

| | `http_parser`, by hand | `llhttp`, described |
|---|---:|---:|
| Lines, about | 2,500 of C and 436 of headers | 1,400 of TypeScript and 450 of C and headers |
| Data read, by the project's own test | 694.66 MB/s | 1,777.24 MB/s |

1,777.24 ÷ 694.66 = 2.56, so it's 156 % faster, as the project says. The lines went from 2,936 to about 1,850, by 37 %. The test was made by the project itself, and the page doesn't name the computer [[15]](#r15). Node made it the standard parser in version 12.0.0, of April 2019 [[16]](#r16).

**The part that belongs to this page**: because the machine is data now, a program can check it. `llparse` checks the graph for loops, and whether the ranges that it reports, for example of a header's name, are right [[15]](#r15). Nobody could have asked 2,500 lines of `switch` for that.

A generated machine isn't safe by itself. Cloudflare's parser for HTML was generated too, and one of its rules for the case "the text ends in the middle of an attribute" was missing a step back. That's [Cloudbleed](../../../data-structures-algorithms/linear-structures/arrays-dynamic-arrays/README.md#rc-20), told on another page. The generator can't know what a square should say.

**In the language of the scene**: Oihana doesn't write a better letter. She fills in the table, and somebody else cuts the cards from it.

Sources: [[15]](#r15)[[16]](#r16)

# Build your own
You write the connection three times, each time from the same drawing, then let Java count the squares, and one test compares all four.

<a id="by-22"></a>
## `BY-22` One Machine, Four Notations
<!-- Build Your Own | The same evening each time | From the letter to a program that the compiler checks -->
You need Python 3.9 or later. Step 4 needs Java 21 or later too (a "JDK", for example from [adoptium.net](https://adoptium.net), so that `javac -version` answers), the other steps run without it. Put all files into one folder.

**Step 1: the letter.** One class, one state, one count, and a function `play` that sends in the events of the command line. All later steps use it as well.

```python
# step1.py: the letter. First it asks what happened, then in which state we are.
import sys

EVENTS = ("open", "ready", "close", "lost", "bye", "timer")

class Letter:
    def __init__(self):
        self.state, self.failed = "OFF", 0

    def handle(self, event):
        if event == "open":
            if self.state == "OFF":
                self.state, self.failed = "OPENING", 0
                return "dial"
            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
        elif event == "ready":
            if self.state == "OPENING":
                self.state, self.failed = "OPEN", 0
                return "show"
        elif event == "close":
            if self.state == "OPENING":
                self.state = "CLOSING"
                return "say bye"
            elif self.state == "OPEN":
                self.state = "CLOSING"
                return "hide, say bye"
            elif self.state == "WAITING":
                self.state = "OFF"
                return "stop"
        elif event == "lost":
            if self.state == "OPENING":
                return self.wait()
            elif self.state == "OPEN":
                return "hide, " + self.wait()
            elif self.state == "CLOSING":
                self.state = "OFF"
        elif event == "bye":
            if self.state == "OPENING":
                self.state = "OFF"
                return "show busy"
            elif self.state == "OPEN":
                self.state = "OFF"
                return "hide"
            elif self.state == "CLOSING":
                self.state = "OFF"
        elif event == "timer":
            if self.state == "OPENING":
                return self.wait()
            elif self.state == "WAITING":
                self.state = "OPENING"
                return "dial"
            elif self.state == "CLOSING":
                self.state = "OFF"
        return ""

    def wait(self):
        self.state, self.failed = "WAITING", self.failed + 1
        return wait_text(self.failed)

def wait_text(failed):
    return f"wait {min(8, 2 ** (failed - 1))} s"        # 1, 2, 4, 8, 8, ...

def play(machine, events):
    wrong = [e for e in events if e not in EVENTS]
    if wrong:
        sys.exit(f"unknown event {wrong[0]!r}, I know: {' '.join(EVENTS)}")
    for event in events:
        action = machine.handle(event)
        print(f"{event:6} -> {machine.state:8} {action}")

if __name__ == "__main__":
    play(Letter(), sys.argv[1:] or ["open", "ready", "close", "bye"])
```

```text
$ python3 step1.py
open   -> OPENING  dial
ready  -> OPEN     show
close  -> CLOSING  hide, say bye
bye    -> OFF
```

New: nothing but `if`. Try `python3 step1.py open close ready bye`, the evening from Level 3. This letter has no hole.

**Step 2: the table.** The rule becomes a text, and `load` reads it and refuses what doesn't fit.

```python
# step2.py: the table on the fridge. The machine is a text that you can see as a whole.
import sys
from step1 import EVENTS, play, wait_text

GRID = """
         open          ready      close             lost               bye           timer
OFF      OPENING/dial  .          .                 .                  .             .
OPENING  .             OPEN/show  CLOSING/bye       WAITING/wait       OFF/busy      WAITING/wait
OPEN     .             .          CLOSING/hide+bye  WAITING/hide+wait  OFF/hide      .
CLOSING  .             .          .                 OFF                OFF           OFF
WAITING  OPENING/dial  .          OFF/stop          .                  .             OPENING/dial
"""
WORDS = {"bye": "say bye", "busy": "show busy"}

def load(grid):
    head, *rows = [line.split() for line in grid.strip().splitlines()]
    states, table = [row[0] for row in rows], {}
    for state, *cells in rows:
        if len(cells) != len(head):
            raise ValueError(f"{state}: {len(cells)} squares filled in, {len(head)} needed")
        for event, cell in zip(head, cells):
            new, _, actions = cell.partition("/")
            if new != "." and new not in states:
                raise ValueError(f"{state} + {event}: nobody knows the state {new!r}")
            table[state, event] = (state if new == "." else new, actions.split("+") if actions else [])
    return table

class Fridge:
    def __init__(self, table):
        self.table, self.state, self.failed = table, "OFF", 0

    def handle(self, event):
        old, (self.state, actions) = self.state, self.table[self.state, event]
        if self.state == "OPEN" or old == "OFF":
            self.failed = 0
        if "wait" in actions:
            self.failed += 1
        return ", ".join(wait_text(self.failed) if a == "wait" else WORDS.get(a, a) for a in actions)

TABLE = load(GRID)

if __name__ == "__main__":
    play(Fridge(TABLE), sys.argv[1:] or ["open", "lost", "timer", "ready"])
```

```text
$ python3 step2.py
open   -> OPENING  dial
lost   -> WAITING  wait 1 s
timer  -> OPENING  dial
ready  -> OPEN     show
```

New: a program that checks its own rule before it starts. Note the four lines about `failed`: the count doesn't fit into the grid, so it stands beside it.

**Step 3: the cards.** One class per state. `Opening` and `Waiting` carry the count, the others have none.

```python
# step3.py: the cards. One class per state, and only the card on top is asked.
import sys
from abc import ABC, abstractmethod
from inspect import isabstract
from step1 import EVENTS, play, wait_text

class Card(ABC):                       # six questions that every card has to answer
    @abstractmethod
    def open(self): ...
    @abstractmethod
    def ready(self): ...
    @abstractmethod
    def close(self): ...
    @abstractmethod
    def lost(self): ...
    @abstractmethod
    def bye(self): ...
    @abstractmethod
    def timer(self): ...

def stay(self):                        # "I heard it, and nothing changes": written down, not forgotten
    return self, ""

class Off(Card):
    ready = close = lost = bye = timer = stay
    def open(self):  return Opening(0), "dial"

class Opening(Card):
    def __init__(self, failed): self.failed = failed
    open = stay
    def ready(self): return Open(), "show"
    def close(self): return Closing(), "say bye"
    def lost(self):  return Waiting(self.failed + 1), wait_text(self.failed + 1)
    def bye(self):   return Off(), "show busy"
    timer = lost

class Open(Card):
    open = ready = timer = stay
    def close(self): return Closing(), "hide, say bye"
    def lost(self):  return Waiting(1), "hide, " + wait_text(1)
    def bye(self):   return Off(), "hide"

class Closing(Card):
    open = ready = close = stay
    def lost(self):  return Off(), ""
    bye = timer = lost

class Waiting(Card):
    def __init__(self, failed): self.failed = failed
    ready = lost = bye = stay
    def open(self):  return Opening(self.failed), "dial"
    def close(self): return Off(), "stop"
    timer = open

for card in Card.__subclasses__():     # at the start of the program, not at night
    if isabstract(card):
        raise TypeError(f"{card.__name__} has no answer to: {', '.join(sorted(card.__abstractmethods__))}")

class Cards:
    def __init__(self):
        self.top = Off()

    @property
    def state(self):
        return type(self.top).__name__.upper()

    def handle(self, event):
        self.top, action = getattr(self.top, event)()
        return action

if __name__ == "__main__":
    play(Cards(), sys.argv[1:] or ["open", "close", "ready", "bye"])
```

```text
$ python3 step3.py
open   -> OPENING  dial
close  -> CLOSING  say bye
ready  -> CLOSING
bye    -> OFF
```

New: `handle` has no condition any more. The loop near the end asks each class for missing methods. Without it, Python would complain only when a card is used for the first time, so on the evening on which the state is reached.

**Step 4: the types, and one test for all.** [Connection.java](./build/Connection.java) holds five records and one `switch`, whose part for `Opening` stands in [Sealed Types](#fw-08). [java.py](./build/java.py) finds Java, translates the file and starts it (`echo "open close ready bye" | java Connection.java` works too):

```text
$ python3 java.py
open   -> OPENING  dial
close  -> CLOSING  say bye
ready  -> CLOSING
bye    -> OFF
```

The core of [check_all.py](./build/check_all.py) is a function that takes any of the four and returns the squares that are wrong:

```python
def wrong_squares(run):
    """run: a function from rows to answers"""
    got = run([f"{WAY[state]} {event}".strip() for state, event in SQUARES])
    return [(state, event, last(text)) for (state, event), text in zip(SQUARES, got)
            if last(text) != EXPECTED[state][EVENTS.index(event)]]
```

`EXPECTED` was typed by hand from the drawing. A test that takes its expectations from the table of step 2 would only find that step 2 agrees with itself, mistakes included. The output of `python3 check_all.py` stands in [Thirty Squares Aren't Enough](#uh-13).

**Break it.** `python3 hole.py` takes a square out of each version, `python3 hole.py reset` takes out the reset of the count, and `python3 during.py` sends an event into a running action. Then break it yourself: delete the line `def close` in the class `Opening` of `step3.py`, and start `python3 step3.py`.

The page's other programs: [grow.py](./build/grow.py) (the graph of Level 2), [slow.py](./build/slow.py) (the slow motion), [resume.py](./build/resume.py) (curl's case), [typestate.py](./build/typestate.py), [coro.py](./coro.py), [quiet_match.py](./quiet_match.py) and [linux_row.py](./linux_row.py).

<a id="by-23"></a>
## `BY-23` Exercises
<!-- Build Your Own |  | Four questions, from one line to a machine of your own -->
**1. Impatience.** The first call fails, Oihana taps "open" during the pause, and the second call fails too. How long is the next pause? Say it first, then let the program play it.

<details><summary>Answer</summary>

2 seconds. Her tap skips the rest of the pause, but it isn't a success, so the count goes on.

```text
$ python3 step1.py open lost open lost
open   -> OPENING  dial
lost   -> WAITING  wait 1 s
open   -> OPENING  dial
lost   -> WAITING  wait 2 s
```

If she taps again and again, there's no pause at all between the calls. Whether that's wanted is a decision, and the table shows where it's made: `WAITING` and `open`.

</details>

**2. The table draws itself.** Write a program that prints the diagram of Level 2 from `TABLE`, in Mermaid, a small language in which a line such as `OFF --> OPENING: open` becomes an arrow. This page draws Figure 7 with it.

<details><summary>Answer</summary>

```python
# mermaid.py: answer to exercise 2. The table draws its own diagram.
from step2 import TABLE

arrows = {}
for (state, event), (new, _) in TABLE.items():
    if new != state:
        arrows.setdefault((state, new), []).append(event)
print("stateDiagram-v2")
print("    [*] --> OFF")
for (state, new), events in arrows.items():
    print(f"    {state} --> {new}: {', '.join(events)}")
```

```text
$ python3 mermaid.py
stateDiagram-v2
    [*] --> OFF
    OFF --> OPENING: open
    OPENING --> OPEN: ready
    OPENING --> CLOSING: close
    OPENING --> WAITING: lost, timer
    OPENING --> OFF: bye
    OPEN --> CLOSING: close
    OPEN --> WAITING: lost
    OPEN --> OFF: bye
    CLOSING --> OFF: lost, bye, timer
    WAITING --> OPENING: open, timer
    WAITING --> OFF: close
```

It's the text of Figure 7, letter by letter. From the letter or the cards you couldn't get it so easily, because there the rule is code and not data.

</details>

**3. Old news.** The monitor doesn't answer for 5 seconds, so the phone gives up, waits and calls a second time. Now the network reports that the first call is `lost`. What does the machine do, and what's the cure?

<details><summary>Answer</summary>

It takes the news for the second call and throws a good call away. No square is wrong: `OPENING` and `lost` leads to `WAITING`. The event belongs to another call. So every call gets a number, every piece of news carries the number of its call, and old ones are dropped before the machine sees them.

A timer has the same problem: it may already have rung when it's stopped. The number of the call doesn't help there, because `OPENING` and `CLOSING` belong to the same call. So a timer carries the number of the state change that set it. The core of [numbered.py](./build/numbered.py):

```python
    def handle(self, event, number=None):
        """A tap has no number: it's always about now."""
        if number is not None and number != (self.change if event == "timer" else self.call):
            return "(old news)"
        before = self.machine.top
        action = self.machine.handle(event)
        self.call += "dial" in action
        self.change += self.machine.top is not before
        return action

```

```text
$ python3 numbered.py
lost belongs to the first call
  open  -   without numbers OPENING  with numbers OPENING  dial
  timer 1   without numbers WAITING  with numbers WAITING  wait 1 s
  timer 2   without numbers OPENING  with numbers OPENING  dial
  lost  1   without numbers WAITING  with numbers OPENING  (old news)
  ready 2   without numbers WAITING  with numbers OPEN     show
the timer of OPENING rings in CLOSING
  open  -   without numbers OPENING  with numbers OPENING  dial
  close -   without numbers CLOSING  with numbers CLOSING  say bye
  timer 1   without numbers OFF      with numbers CLOSING  (old news)
  bye   1   without numbers OFF      with numbers OFF
```

In the second evening the clock of `OPENING` rings just after the tap on "close". Without numbers it ends the goodbye before the monitor has confirmed it.

</details>

**4. A machine of your own.** Write the table of a hand dryer for `load`: it blows while a hand is there, cools down when it gets too hot, and starts again only after the hand was away. Then break the table in two ways.

<details><summary>Answer</summary>

The core of [lamp.py](./build/lamp.py):

```python
GOOD = """
        hand     no_hand  hot
IDLE    BLOW/on  .        .
BLOW    .        IDLE/off COOL/off
COOL    .        IDLE     .
"""
```

```text
$ python3 lamp.py
good: 9 squares
one square empty: BLOW: 2 squares filled in, 3 needed
a state that nobody wrote: BLOW + hot: nobody knows the state 'COOL'
```

9 squares are 3 states times 3 events. `load` finds the empty square and the state without a row. It doesn't find a wrong arrow: `COOL` and `hand` leading to `BLOW` would load without a word, and the dryer would never cool down.

</details>

# Reference
Sentences to check yourself with, the words, and where the facts come from.

<a id="rf-24"></a>
## `RF-24` What People Get Wrong
<!-- Reference | Look it up | Eight sentences that sound right -->
| People say | In fact |
|---|---|
| "With the State pattern no case can be forgotten" | only if the parent class demands all answers. With a parent that answers "nothing changes", the hole is as silent as in the letter ([Who Finds the Hole](#fw-09)) |
| "The pattern saves cases" | there are 30 in each form. It sorts them |
| "All squares are tested, so the machine is right" | only if it remembers nothing beside the state. 4 of 9,330 evenings were wrong with 30 right squares ([Thirty Squares Aren't Enough](#uh-13)) |
| "`default` makes the `switch` safe" | it makes it silent. The compiler stops counting |
| "An event that makes no sense in this state can't come" | it can: it was on its way before the state changed, like `ready` in `CLOSING` |
| "State and Strategy are the same picture, so the same pattern" | a state names its successor, a strategy is chosen from outside ([Choosing a Form](#fw-11)) |
| "`async` gets rid of the state machine" | the compiler writes it, and asks nobody about the squares ([async Functions](#uh-19)) |
| "A state class costs a new object each time" | only if the count in it is new. Cards that never change can be shared by all |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The words of this page once more, each in one line -->
| Word | Meaning | In the scene |
|---|---|---|
| Card, state object | an object that knows the answers of one state | the card Bath |
| Transition table | the rule as data: state and event lead to next state and action | the table on the fridge |
| Abstract method | a method that a parent demands and doesn't write | the empty line on a blank card |
| Sealed type | a type whose kinds are all listed, so that a compiler can count them | "there are these four cards and no others" |
| Exhaustive | every possible value has an answer | no empty square |
| Typestate | the type says what may be done with a thing now | a card without a line "phone", because the phone is in another house |
| Run to completion | an event waits until the step before it is over | first dry Maite, then the phone |
| [Coroutine](../../execution-models/virtual-threads-coroutines/README.md) | a function that can stop and go on later, with its variables | Zeno, who knows where he was |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | JEP 409, "Sealed Classes", Java 17 [link](https://openjdk.org/jeps/409) | `read` |
| <a id="r2"></a>2 | JEP 441, "Pattern Matching for switch", Java 21 [link](https://openjdk.org/jeps/441) | `read` |
| <a id="r3"></a>3 | Python 3.15 documentation, `typing.assert_never` [link](https://docs.python.org/3/library/typing.html) | `read` |
| <a id="r4"></a>4 | RFC 9293, "Transmission Control Protocol", 2022, sections 3.3.2 and 3.10 [link](https://www.rfc-editor.org/rfc/rfc9293.txt) | `read` |
| <a id="r5"></a>5 | WHATWG, WebSockets Standard, the method `close()` [link](https://websockets.spec.whatwg.org/) | `read` |
| <a id="r6"></a>6 | Strom, Yemini, "Typestate: A Programming Language Concept for Enhancing Software Reliability", IEEE Transactions on Software Engineering, 1986 [link](https://doi.org/10.1109/TSE.1986.6312929) | `lit` |
| <a id="r7"></a>7 | The Rust Programming Language, chapter 18.3, "Implementing an Object-Oriented Design Pattern" [link](https://doc.rust-lang.org/book/ch18-03-oo-design-patterns.html) | `read` |
| <a id="r8"></a>8 | Linux 6.18, `net/ipv4/tcp_input.c`, `tcp_rcv_state_process` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp_input.c) | `read` |
| <a id="r9"></a>9 | Linux 6.18, `net/ipv4/tcp.c`, `new_state`, the same in 7.4 [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/net/ipv4/tcp.c) | `read` |
| <a id="r10"></a>10 | Linux 6.18, `include/net/tcp_states.h` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp_states.h) | `read` |
| <a id="r11"></a>11 | .NET, C# compiler, `AsyncRewriter.cs` [link](https://raw.githubusercontent.com/dotnet/roslyn/3d56c95bad984d562e02812340f7f0b9c7d11723/src/Compilers/CSharp/Portable/Lowering/AsyncRewriter/AsyncRewriter.cs) | `read` |
| <a id="r12"></a>12 | Mandry, "How Rust optimizes async/await I", 2019 [link](https://tmandry.gitlab.io/blog/posts/optimizing-await-1/) | `read` |
| <a id="r13"></a>13 | Stenberg, "How I made a heap overflow in curl", October 11, 2023 [link](https://daniel.haxx.se/blog/2023/10/11/how-i-made-a-heap-overflow-in-curl/) | `read` |
| <a id="r14"></a>14 | curl project, CVE-2023-38545 [link](https://curl.se/docs/CVE-2023-38545.html) | `read` |
| <a id="r15"></a>15 | llhttp 9.5.0, README [link](https://raw.githubusercontent.com/nodejs/llhttp/v9.5.0/README.md) | `read` |
| <a id="r16"></a>16 | Node.js 12.0.0, release notes, April 23, 2019 [link](https://nodejs.org/en/blog/release/v12.0.0) | `read` |
| <a id="r17"></a>17 | Gamma, Helm, Johnson, Vlissides, "Design Patterns", 1994: State, Strategy | `lit` |
| <a id="r18"></a>18 | Microsoft, C# compiler error CS0534 [link](https://learn.microsoft.com/en-us/dotnet/csharp/misc/cs0534) | `read` |
| <a id="r19"></a>19 | The Rust Programming Language, chapter 6.2, "The match Control Flow Construct" [link](https://doc.rust-lang.org/book/ch06-02-match.html) | `read` |
| <a id="r20"></a>20 | The Swift Programming Language, "Enumerations" [link](https://raw.githubusercontent.com/swiftlang/swift-book/16a2a4caa408c86fc85bde1e1dfff4745b6e454c/TSPL.docc/LanguageGuide/Enumerations.md) | `read` |
| <a id="r21"></a>21 | Tour of Scala, "Pattern Matching", section on sealed types [link](https://docs.scala-lang.org/tour/pattern-matching.html) | `read` |
| <a id="r22"></a>22 | GHC 9.14.2 User's Guide, "Warnings and sanity-checking" [link](https://downloads.haskell.org/ghc/9.14.2/docs/users_guide/using-warnings.html) | `read` |
