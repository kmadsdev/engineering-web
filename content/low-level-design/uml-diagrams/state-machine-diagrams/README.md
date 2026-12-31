<!-- HP-05.18 | deep | M -->
# State Machine Diagrams
`HP-05.18` [Low-Level Design](../../README.md) › Object-Oriented Design › UML Diagrams · about 62 minutes

A state machine diagram is a drawing of circles and arrows. Each circle is a situation in which something can be, and each arrow says what may happen next and where that leads. What it leaves out is the point: everything without an arrow must not happen. Orders, payments, network connections and washing machines are built this way. After this page you can draw such a machine for your own program, decide what it does with every event that comes at the wrong moment, let a program search the drawing for mistakes, and keep the rule true when two servers press a button in the same millisecond.

**Needs**: [Enums](../../building-blocks/enums/README.md). **Leads to**: [State](../../behavioral-patterns/state/README.md), [Design a Vending Machine](../../easy-problems/design-a-vending-machine/README.md), [Design an ATM](../../medium-problems/design-an-atm/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Buttons That Do Nothing</a></td><td>Why a dead button is the most important thing on the desk</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Four Lamps</a></td><td>How a sensible desk sends the same guests round twice</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">A Raised Finger</a></td><td>What happens when two wishes arrive in the same moment</td></tr>
    <tr><td nowrap><code>ID-04</code></td><td><a href="#id-04">From the Desk to State Machines</a></td><td>The same card in a computer, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- State Machines -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>State Machines</h3>
    <h8>From card to table</h8></td>
    <td nowrap><code>SM-05</code></td><td><a href="#sm-05">Transition Table</a></td><td>How eleven lines hold the whole rule</td></tr>
    <tr><td nowrap><code>SM-06</code></td><td><a href="#sm-06">The Empty Cells</a></td><td>What the program answers to the 52 pairs without an arrow</td></tr>
    <tr><td nowrap><code>SM-07</code></td><td><a href="#sm-07">Flags or States</a></td><td>What six yes-or-no columns allow that seven states don't</td></tr>
    <tr><td nowrap><code>SM-08</code></td><td><a href="#sm-08">Guards & Actions</a></td><td>Where "only if" and "then also" belong</td></tr>
    <tr><td nowrap><code>SM-09</code></td><td><a href="#sm-09">UML Notation</a></td><td>Eight signs, and how the last two save boxes and arrows</td></tr>
    <tr><td nowrap><code>SM-10</code></td><td><a href="#sm-10">Choosing a Form</a></td><td>When a flag is enough, and when a table is too little</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 25 minutes</td></tr>
    <!-- Under the Hood -->
    <tr><td rowspan="9" align="left" valign="middle">
    <h3>Under the Hood</h3>
    <h8>Two programs, one order</h8></td>
    <td nowrap><code>UH-11</code></td><td><a href="#uh-11">Cancel in Slow Motion</a></td><td>How a mug and its money leave the shop in the same second</td></tr>
    <tr><td nowrap><code>UH-12</code></td><td><a href="#uh-12">All Orders of Two Programs</a></td><td>How many of the possible sequences go wrong, counted and not guessed</td></tr>
    <tr><td nowrap><code>UH-13</code></td><td><a href="#uh-13">Conditional UPDATE</a></td><td>What PostgreSQL does with the second program, line by line</td></tr>
    <tr><td nowrap><code>UH-14</code></td><td><a href="#uh-14">One Statement for All Arrows</a></td><td>The table of transitions in the database, and a surprise with zero rows</td></tr>
    <tr><td nowrap><code>UH-15</code></td><td><a href="#uh-15">Run to Completion</a></td><td>Why an event that's born during a step has to wait</td></tr>
    <tr><td nowrap><code>UH-16</code></td><td><a href="#uh-16">A Rule in Bytes and in Steel</a></td><td>The whole machine in 63 bytes, and one that weighs a ton</td></tr>
    <tr><td nowrap><code>UH-17</code></td><td><a href="#uh-17">Stuck States & Timeouts</a></td><td>Why 212 orders have been paying since March, and no alarm rang</td></tr>
    <tr><td nowrap><code>UH-18</code></td><td><a href="#uh-18">Retiring a State</a></td><td>How to get rid of a state that 40,000 rows are still in</td></tr>
    <tr><td nowrap><code>UH-19</code></td><td><a href="#uh-19">Arrow Coverage</a></td><td>What three good tests never walked</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>From their own reports</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">libssh, 2018: "You're Logged In"</a></td><td>How a client told the server that it had been let in</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">TLS Libraries, 2015: Skipped Messages</a></td><td>What researchers found when they left messages out</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Stripe: Two Machines Become One</a></td><td>Why a payment has no state called failed</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the desk to the database</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">A Machine in Four Steps</a></td><td>A machine that refuses, searches itself and survives a race</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Exercises</a></td><td>Four changes to the machine, from easy to hard</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">Common Mistakes & Glossary</a></td><td>What people get wrong about state machines</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A roller coaster at a fair, and a desk full of buttons that do nothing. No computer needed.

<a id="id-01"></a>
## `ID-01` Buttons That Do Nothing
<!-- The Idea | A scene | Why a dead button is the most important thing on the desk -->
Goran runs a roller coaster at a fair, and this week Nilo is learning the job. The guests sit down, a padded bar is locked over their knees, the train goes round, and in the end the bars open again. For all this the desk has five buttons.

![An empty roller coaster car at a station. A black padded bar reaches over the brown seats](./figures/lap-bars.jpg)

*Figure 1: The bars that hold the guests of a roller coaster, here still over an empty car. The whole job of Goran's desk is that they never open at the wrong moment. Photo: Jeremy Thompson, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:GhostRider_%28Knott%27s_Berry_Farm%29_6.jpg). Scaled down.*

Nilo is disappointed. Most buttons do nothing most of the time. While the train is on the track, he presses "open" as often as he likes, and the bars stay shut.

"Is it broken?"

"No", says Goran. "That's the most important thing it can do."

He points to a card above the desk. It shows five circles, and a small lamp stands in one of them. Arrows run between the circles, and at each arrow stands the button that moves the lamp along it.

![Five circles joined by arrows: boarding, bars locked, on the track, back and leaving. Lock leads from boarding to bars locked, open leads back. Start leads to on the track, brake to back, open to leaving, next to boarding. Below them the five buttons lock, start, brake, open and next](./figures/card.svg)

*Figure 2: The card is the whole rule. A button works only if an arrow with its name starts in the circle where the lamp is. From "on the track" there's no arrow "open", so nothing happens.*

Count it. The lamp can be in 5 circles, and in each of them Nilo can press 5 buttons. That makes 25 cases, and the card has only 6 arrows. In the other 19 the button is dead, and nobody had to think of them one by one. **What has no arrow doesn't happen.**

Look at "open". It stands on the card twice. While the bars are locked before the ride, it lets everybody out again. After the ride it does the same, but the lamp goes to another circle, because these guests are done. The same button can mean two things. The circle says which.

<a id="id-02"></a>
## `ID-02` Four Lamps
<!-- The Idea |  | How a sensible desk sends the same guests round twice -->
Nilo thinks that he can do better than a card. He makes his own panel with four lamps, each with a simple question: Are the bars locked? Is the train moving? Is the ride over? Is the gate to the platform open?

Every lamp is right, and each one is easy to understand. The trouble is in the rule that Nilo writes next to the start button: "If the bars are locked, start works."

![Three pictures. Before the ride the lamp for locked bars is on, and Nilo says that start works. After the ride the bars are still locked, the lamp for ride over is on too, and Nilo says the same again. In the third picture a guest says: Again? My stomach!](./figures/lamps.svg)

*Figure 3: Nilo's rule is true before the ride and wrong after it. He looked at one lamp of four, because that's the one he always looks at.*

After the ride the bars are still locked, so the rule lets him start, and the same guests go round a second time. Goran's card couldn't do that. In the circle "back" there is no arrow "start".

There's a second thing that Nilo sees when he counts. Four lamps, each on or off, can show 2 x 2 x 2 x 2 = 16 pictures. Only 5 of them belong to a circle on the card. The other 11 make no sense, for example a moving train with open bars. **With lamps, every button has to rule out the senseless pictures again. With one lamp on a card they can't even be shown.**

<a id="id-03"></a>
## `ID-03` A Raised Finger
<!-- The Idea |  | What happens when two wishes arrive in the same moment -->
On Saturday evening Maelle sits in the first row. The bars are locked. At this very moment she changes her mind and raises her finger: she wants to get out. Nilo reaches for "open". And at the same moment Goran, who hasn't seen her, puts his thumb on "start".

Both buttons are allowed now. From "bars locked" one arrow leads back to "boarding", the other out to "on the track". So who wins?

![Two halves. On the left the finger comes first: the bars are open, Maelle stands next to the car, and start does nothing. On the right the thumb comes first: Maelle hangs upside down in the loop with her finger still raised, and open does nothing](./figures/maelle.svg)

*Figure 4: The desk takes the two wishes one after the other. The first one moves the lamp, and the second one finds it in another circle, where it has no arrow.*

- **If "open" comes first**, the lamp goes to "boarding". There "start" is dead. The train waits, and Maelle gets out.
- **If "start" comes first**, the lamp goes to "on the track". There "open" is dead. Maelle rides through the loop, her finger still in the air. She isn't happy, but she's safe.

Nobody can say beforehand which of the two it will be. But there's no third ending, with the train on its way and the bars open. That needs only two things: the desk takes one wish at a time, and it looks at the lamp again before the second one.

<a id="id-04"></a>
## `ID-04` From the Desk to State Machines
<!-- The Idea |  | The same card in a computer, its eight words, and where you used it today -->
The coaster has a camera in the loop. The fair prints Maelle's picture on a mug, upside down, finger in the air, and she orders one in the fair's web shop. Her order goes from one situation to the next, like the train: first it's placed, then paid, packed, shipped and delivered. She may cancel it, but not when it's already on the van. A program that knows this has a card with circles and arrows, and it keeps a lamp for each order.

But a web shop has no single desk. The website can move the lamp, and so can the computer in the packing room. If each of them looks first and writes a moment later, both wishes can win:

![Four pictures. The website sees packed and sends the money back. Meanwhile the packing room sees packed too and sends the mug. Then the website writes canceled over shipped. Maelle has the mug and her money](./figures/both.svg)

*Figure 5: The website looked and wrote a moment later. In between, the packing room did the same.*

Goran's desk doesn't have this problem, because it looks at the lamp and moves it in one go. The two programs can do the same:

![Two pictures. The website changes packed to canceled in one go. The packing room tries to change packed to shipped in one go, but the order isn't packed any more, so it keeps the mug](./figures/onego.svg)

*Figure 6: Whoever comes second finds the lamp in another circle, as Maelle did.*

| At the fair | In the computer | In one sentence |
|---|---|---|
| A circle | **State** | One of the few situations in which a thing can be. It's always in exactly one. |
| Pressing a button | **Event** | Something that happens and may change the state. |
| An arrow | **Transition** | "In this state this event leads to that state." |
| The lamp | **Current state** | Where the thing is now. |
| The card | **State machine** | All states and all transitions together. |
| A dead button | **Refused event** | An event for which this state has no arrow. |
| Nilo's four lamps | **Flags** | Several yes-or-no notes in place of one state. |
| Finger and thumb | **Race** | Two events at the same moment, and the order decides. |

- **Where the picture stops being true.** Goran stands next to the train and sees it. A program sees only the lamp, and the lamp can be wrong: a parcel may lie in the rain while its order still says "on the van". And a dead button is silent, while a program should tell the customer why nothing happened.
- **Where you've met it.** A traffic light, a washing machine that won't open its door during the wash, a parcel's way in an app, a phone that rings, talks and hangs up.

**In one breath**: A state machine lists the few situations in which something can be, and for each of them the events that may happen and where they lead. Everything that isn't on the list doesn't happen, so nobody has to think of every wrong moment. When two wishes come at once, the first one changes the situation, and the second one is judged by the new one.

What does such a card look like in a program, and what does the program say to an event that has no arrow?

# Level 2: How it works
That evening Maelle orders her mug in the fair's web shop for 12.00. Nilo packs the mugs. Goran hands the parcels to the courier at the counter of the packing room.

**Words of this level.** A **server** is a computer that works for many others, and a **database** is the program that keeps data on its disk, in tables with **rows** and columns. One row holds one order, and its column `state` is the lamp. The **website** and the **counter** (in Level 1 the computer in the packing room) are two programs that both work on these rows. A **request** is a message that asks a server for something, and the **answer** begins with a number, its status: 200 means done, 409 means "this doesn't fit the present state". A **bug** is a mistake in a program.

![Maelle sends a wish to the website, the bank sends news to it. Nilo and Goran send wishes to the counter program, the courier sends news to it. Website and counter both send events to the database, where order 5018 has the state packed](./figures/system.svg)

*Figure 7: Two programs, one lamp. The website and the counter don't know of each other. They only meet in the row of order 5018.*

The normal way of an order, step by step:

1. Maelle puts the mug in her basket and sends the order. It gets the number 5018 and the state `placed`.
2. She presses "pay". The website writes `paying` and asks the bank.
3. The bank says that the money has come: `confirmed`. The state is `paid`.
4. Nilo wraps the mug and presses `pack`. The state is `packed`.
5. The courier comes. Goran presses `hand_over`, and only when his screen says yes does he give the parcel away. The state is `shipped`.
6. The courier's computer reports `deliver`, and the state is `delivered`.

## Reference order
| Parameter | Value | Origin |
|---|---|---|
| Order | 5018, one mug, 12.00 | set |
| States | 1 `placed`, 2 `paying`, 3 `paid`, 4 `packed`, 5 `shipped`, 6 `delivered`, 7 `canceled` | set |
| Events | `pay`, `confirmed`, `declined`, `timeout`, `cancel`, `pack`, `hand_over`, `deliver`, `returned` | set |
| Pairs of state and event | 7 x 9 = 63 | calc |
| Transitions | 11, so 52 pairs have no arrow | calc |
| Start, ends | starts in `placed`, ends in `delivered` or `canceled` | set |
| Time that the bank needs for a refund | 0.4 s | set |
| Time that a packed parcel waits for the courier | 2 hours | set |
| Packed orders that customers cancel | 50 a day | set |

**set** is a value chosen for this page, and **calc** is computed here.

<a id="sm-05"></a>
## `SM-05` Transition Table
<!-- State Machines | From card to table | How eleven lines hold the whole rule -->
Goran's card fits in a text file. Each line is one arrow: in this state, this event, leads to that state.

```text
# state   event      next state
placed    pay        paying
paying    confirmed  paid
paying    declined   placed
paying    timeout    placed
paid      pack       packed
packed    hand_over  shipped
shipped   deliver    delivered
shipped   returned   canceled
placed    cancel     canceled
paid      cancel     canceled
packed    cancel     canceled
```

These eleven lines are the machine. The programs on this page read them, and the drawing below was made from them by a program too. So the drawing can't show an arrow that the shop doesn't have.

![Seven states joined by eleven arrows. The normal way runs from placed over paying, paid, packed and shipped to delivered. Declined and timeout lead from paying back to placed. Cancel leads from placed, paid and packed to canceled, and returned leads there from shipped](./figures/order.svg)

*Figure 8: Order 5018 as a state machine. The black dot marks the start, a dot in a ring an end. Cancel has three arrows, and none of them starts in shipped.*

Read three places in it:

- **From `paying` three arrows lead out.** The bank says yes, the bank says no, or it says nothing for too long. The last one is an event as well. A clock sends it.
- **`cancel` has no arrow in `paying`.** The bank is at work, and nobody knows yet whether the money will come. The customer gets the answer "one moment", and seconds later the state is another one.
- **`delivered` and `canceled` have no arrow out.** They're ends. A customer who sends the mug back a week later starts something new, a return with a machine of its own.

A state is a name from a fixed list. How to write such a list, and what an old program does with a name that it has never heard of, is in [Enums](../../building-blocks/enums/README.md). Here it's about which step is allowed. Lines in a file aren't the only way to write it down. Many programs have a long row of `if`s instead: if the state is this and the event is that, then. It does the same, but a list can be printed, drawn and searched by a program, and a row of `if`s can't.

<a id="sm-06"></a>
## `SM-06` The Empty Cells
<!-- State Machines |  | What the program answers to the 52 pairs without an arrow -->
At the desk a dead button is enough. A shop has to say something, and "nothing happens" is the right answer to only a few of the 52 empty pairs. UML, the standard for such drawings, throws an event without an arrow away, unless the state says that it may wait. [[3]](#r3) A shop had better ask first what kind of event it is.

- **A wish** can be refused. `pay`, `cancel`, `pack` and `hand_over` ask for something that hasn't happened yet.
- **News** can't be refused. If the bank says `confirmed`, the money has come, whether the order likes it or not. A program that answers "not allowed" and forgets the message has lost somebody's 12.00.
- **A clock** may ring too late. `timeout` in the state `paid` only means that the wait ended before the alarm. That's normal, and it's ignored.
- **A repeat** is an event that leads to where the order already is: `cancel` in `canceled`. Maybe Maelle pressed twice, or the network sent the message twice. She gets the same answer as the first time. With money the state alone can't decide that. If `confirmed` comes in `paid`, it may be the same message again, or a second payment after a `timeout`. So the shop stores the bank's payment number with the order: the same number is a repeat, another one is money that has to go back.

![A table with seven states and nine events. Eleven blue cells hold an arrow. Nine are marked again, 18 are refused, 20 say look, and five are ignored](./figures/cells.svg)

*Figure 9: Every pair has an answer. The table was drawn by asking the program of [step 2](#by-23) 63 times.*

The sum is 11 + 9 + 18 + 20 + 5 = 63. Three cells deserve a second look:

- **`confirmed` in `placed`.** The clock rang, the shop gave up waiting, and now the money comes after all. No arrow fits, and still somebody has to send the money back or go on with the order. The program keeps the message, and a person looks at it.
- **`cancel` in `paying`.** The shop refuses it, and Maelle can press again a few seconds later. It could also **defer** the wish: keep it and try it again in the next state. Then it has to be stored in the database, or a restart of the program forgets it.
- **`cancel` in `shipped`.** That's Maelle in the loop. The parcel is on the van, so the answer is no, with a reason. Above is what her browser sends, below what the website answers, in the language that browsers and servers speak (HTTP). `POST` means that the browser hands something in, here a wish for order 5018. The part in braces is JSON, a common way to write down names with their values:

```http
POST /orders/5018/cancel HTTP/1.1
Host: shop.example

HTTP/1.1 409 Conflict
Content-Type: application/json

{"error": "too_late_to_cancel", "order": 5018, "state": "shipped",
 "help": "Refuse the parcel at the door, then you get your money back."}
```

The status 409 is made for this. It says that the request doesn't fit the current state of the thing, and the standard asks for enough information to see where the conflict lies. [[1]](#r1) The answer names the state, so the app can show the right buttons from now on.

**Wish or news is a choice that you make.** Goran asks the screen before he gives the parcel away, so `hand_over` is a wish, and a canceled parcel stays on the shelf. If the courier only scanned the parcels in the van and sent the list in the evening, `hand_over` would be news, and a canceled mug would already be gone. Ask before the thing that can't be undone.

A program can't always tell a repeat from a second event of the same kind. For that each press of a button gets a number of its own, and the same number twice is a repeat. [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md) has the details.

<a id="sm-07"></a>
## `SM-07` Flags or States
<!-- State Machines |  | What six yes-or-no columns allow that seven states don't -->
Many shops don't begin with a machine. They begin with Nilo's lamps: a column `paid`, next month a column `shipped`, then `canceled`. The code looks harmless. Here `o` is the set of flags that are on, `add` switches one on and `discard` switches it off:

```python
def shop(o, event):
    """The usual code: each line looks right, and no line sees the whole."""
    if event == "pay" and "paid" not in o:           o.add("paying")
    if event == "confirmed":                         o.discard("paying"); o.add("paid")
    if event in ("declined", "timeout"):             o.discard("paying")
    if event == "cancel" and "shipped" not in o:     o.add("canceled")
    if event == "pack" and "paid" in o:              o.add("packed")
    if event == "hand_over" and "packed" in o:       o.add("shipped")
    if event == "deliver" and "shipped" in o:        o.add("delivered")
    if event == "returned" and "shipped" in o:       o.add("canceled")
    return o
```

Read it line by line, and each line makes sense. Can it go wrong? Don't think about it, search. Six flags have 2⁶ = 64 pictures. A small program starts with an empty order, tries every event in every picture that it has reached, and notes the shortest way there. A second search walks only the eleven arrows. Its pictures are the ones that are meant. (In the second line of the code `confirmed` switches `paid` on without asking whether anybody has pressed `pay`. So the shortest ways leave `pay` out.)

```text
$ python3 flags.py
meant  (none)
meant  canceled                                       cancel
meant  paid                                           confirmed
meant  paying                                         pay
WRONG  canceled + paying                              pay, cancel
meant  paid + canceled                                confirmed, cancel
meant  paid + packed                                  confirmed, pack
meant  paid + packed + canceled                       confirmed, cancel, pack
meant  paid + packed + shipped                        confirmed, pack, hand_over
meant  paid + packed + shipped + canceled             confirmed, cancel, pack, hand_over
meant  paid + packed + shipped + delivered            confirmed, pack, hand_over, deliver
WRONG  paid + packed + shipped + delivered + canceled confirmed, cancel, pack, hand_over, deliver
64 pictures are possible, the code gets into 12, and 10 are meant.
```

Ten are meant and not seven, because flags remember the past: `canceled` has four pictures, depending on how far the order had come. Two of the twelve are never meant. In the first, `canceled + paying`, a customer canceled while the bank was at work. The other mistake looks right until it's too late. Compare two orders:

```text
$ python3 flags.py pay confirmed pack hand_over returned / pay confirmed cancel pack hand_over
pay        paying                              | pay        paying
confirmed  paid                                | confirmed  paid
pack       paid + packed                       | cancel     paid + canceled
hand_over  paid + packed + shipped             | pack       paid + packed + canceled
returned   paid + packed + shipped + canceled  | hand_over  paid + packed + shipped + canceled
the table: canceled                            | the table: canceled
```

Both have the same four flags at the end. The left parcel came back. The right one was packed and sent although it had been canceled, because the line for `pack` asks only whether the order is paid. That's Nilo's start button. **Is this parcel coming back, or is it on its way to Maelle? The flags can't say.** They show it only when the courier reports `deliver`. Then `delivered` and `canceled` stand side by side, the last WRONG line, and mug and money are both gone.

![A graph over the number of flags. The possible pictures double with each flag, from 2 to 64. The pictures reached by the code and the meant ones stay near the bottom, at 12 and 10 for six flags](./figures/flags.svg)

*Figure 10: Counted with the first one, two, up to all six flags. The meant pictures grow by one or a few at a time, the possible ones double. Up to four flags the code reaches just the meant ones, so their two dots lie on each other. Computed by flags.py.*

Could the flags be repaired? Yes: every line has to ask for all six flags. Then the eight lines hold the same table, only that nobody can see it any more.

Flags are right for facts that don't depend on each other. Whether the mug is wrapped as a gift has nothing to do with the bank, so `gift` is a flag beside the state, and not a reason for fourteen states.

<a id="sm-08"></a>
## `SM-08` Guards & Actions
<!-- State Machines | Conditions and deeds | Where "only if" and "then also" belong -->
Some arrows have a condition, and most have a consequence. Goran's "brake" is an example of the first: the lamp moves to "back" only when the train really stands. Maelle's refund is an example of the second.

- A **guard** is a condition on an arrow, written in square brackets: `declined [third try]`. The arrow counts only if it's true.
- An **action** is what the program does on the way, written behind a slash: `cancel / send 12.00 back`.
- An **entry action** belongs to the state and runs on every way into it. That's handy and dangerous. Four arrows lead into `canceled`, but from `placed` no money has come yet, so there's nothing to send back. Here the refund belongs on three arrows and not into the state.

![Placed, paying, paid and canceled. The box paying holds two lines, entry / ask the bank and cancel / defer. Declined with the condition try 1 or 2 leads back to placed, with the condition try 3 to canceled. Cancel / send 12.00 back leads from paid to canceled, and from there an arrow to a dot in a ring](./figures/signs.svg)
*Figure 11: Conditions and deeds stand at the arrow or in the box. The third try and the waiting cancel aren't in our eleven arrows, they show what else can be said.*

In Figure 11 two arrows `declined` leave `paying`, so their conditions must never both be true. If the one to `placed` had no condition, it would always count. On the third try both arrows would fit, and nobody could say where the order goes.

**Data beside the state.** The shop allows three declined cards, then it cancels the order. You could draw `paying_1`, `paying_2` and `paying_3`, and `placed` three times as well. Better is one number `tries` next to the state and one guard. It's data as long as it only counts. As soon as other events are allowed because of it, it's a state in disguise. [Exercise 4](#by-24) has the program.

**First the state, then the deed.** The order of the two matters more than it seems.

- **Money first, then `canceled`**: somebody else can move the order in between. Level 3 shows how that ends.
- **`canceled` first, then the money**: if the program crashes between the two, the order is canceled, and Maelle never gets her 12.00.

So the program doesn't send the money itself. It writes two things into the database: the new state, and a note in a second table, `refund-5018: send 12.00 back`. Both go in one **transaction**, which means that either both are stored or neither is. A second program reads the open notes, sends each one to the bank and ticks it off. This is called a [Transactional Outbox](../../../distributed-systems/transaction-protocols/transactional-outbox/README.md), after the tray on a desk for letters that still have to go out.

The second program can crash too, after the bank has paid and before the note is ticked off. When it starts again, the note is still open, and it sends it a second time. That's what the number on the note is for: the bank remembers which numbers it has carried out, and doesn't pay `refund-5018` twice.

<a id="sm-09"></a>
## `SM-09` UML Notation
<!-- State Machines | The drawing | Eight signs, and how the last two save boxes and arrows -->
Everybody can read circles and arrows. UML, the common standard for drawings of software, adds a few signs, and about eight of them are enough for nearly every drawing:

| Sign | Means |
|---|---|
| Box with round corners | a state |
| Black dot with an arrow | here it starts |
| Dot in a ring | here it ends |
| `event [guard] / action` at an arrow | when, only if, and what's done. Each part can be missing |
| `entry /` and `exit /` in a box | done on every way in, on every way out |
| `event / defer` in a box | not now: the event waits for a later state |
| Box around several states | a **composite state**. An arrow from its edge counts for all states inside |
| Broken line through such a box | **regions**: two machines that run side by side |

The first six stand in the figures above. The last two are easiest to see at the coaster. Its station has a loudspeaker. Either it plays music, or Goran talks into the microphone. The loudspeaker doesn't care where the train is, and the train doesn't care what's playing.

Try to draw both with one lamp. Then each box has to name both things: "boarding, music", "boarding, talking", "locked, music" and so on. That makes 5 x 2 = 10 boxes. Now the power fails. It can fail in every one of the ten, so ten more arrows lead to "dark".

![Left: ten boxes such as boarding, music and boarding, talking, and from each a red line to the box dark. Right: a large box called power on, divided by a broken line. Its left half holds the five states of the train, its right half the two of the loudspeaker. One red arrow leads from its edge to dark](./figures/nested.svg)

*Figure 12: The same station twice. The train's arrows are those of Goran's card, on the left they're left out.*

The right side needs two ideas for that:

- **Two lamps.** The broken line divides the box into two **regions**. Each region has a lamp of its own, and both are lit at the same time, for example in "on the track" and in "music". Now 5 + 2 = 7 boxes are enough, because nobody has to draw the pairs.
- **A box around them.** "Power on" is a **composite state**, a state with states inside. The arrow "power cut" starts at its edge. That means: wherever the lamps are in there, this arrow counts. One arrow does the work of ten.

David Harel worked this out in the 1980s with the engineers of a fighter plane, who were looking for a way to write down how its electronics behave, and called the result statecharts. [[2]](#r2)

What happens when the power comes back? If an arrow simply led from "dark" back to the edge of the box, both lamps would begin at the black dots. The card would say "boarding", with a train hanging in the loop. UML has a sign for "go on where you were", an H in a circle, called **history**. [[3]](#r3) In a program that means: the state has to be stored before the lights go out.

Use these signs when they remove arrows. A drawing with four levels of boxes is harder to read than two small ones. A famous flat one fits on half a page: it shows how two computers open a connection on the internet, and it's drawn in [Three-Way Handshake](../../../networking/tcp/three-way-handshake/README.md). And [Raft](../../../distributed-systems/consensus/raft/README.md), a method by which several servers agree, needs three states for each server.

<a id="sm-10"></a>
## `SM-10` Choosing a Form
<!-- State Machines |  | When a flag is enough, and when a table is too little -->
A state machine costs a table, a test and a little discipline. It pays as soon as an event can come at the wrong moment.

| Your case | Take | It's too little when |
|---|---|---|
| One fact, on or off, that nothing else depends on | a flag | a second flag has a say in it |
| A few situations, and every step between them is fine | an [enum](../../building-blocks/enums/README.md) | one step is forbidden |
| Up to about 20 states, one thing at a time | a table as on this page | parts run side by side |
| Side-by-side parts, shared exits | a ready-made library for statecharts, or two small machines | the steps lie on several servers |
| Steps on several servers, such as payment, stock and parcel | a [saga](../../../distributed-systems/transaction-protocols/sagas/README.md): each step has another one that undoes it | nobody can undo a step |

- **Don't build one for things without a wrong moment.** A text that people edit in any order has versions, not states.
- **One machine per thing.** If an order can have two parcels, and one is delivered while the other is on its way, then the parcel has states and the order has two parcels. The states of an order with "partly" in their names (`partly_shipped`) are often a sign of this.
- **The table isn't free.** Whoever adds a state adds nine more pairs. With an eighth state it's 72, and each of the new ones needs an answer.

All of this held as long as one program worked on the order. What happens when Maelle presses "cancel" on the website while Goran presses "hand over" at the counter?

# Level 3: Under the hood
Maelle's finger and Goran's thumb again, now with two programs, a database and times in milliseconds.

**Words of this level.** A **transaction** is a group of changes that the database stores together or not at all, and **COMMIT** ends it. A **row lock** makes others wait who want to change the same row. The **isolation level** says how much a transaction sees of what others do at the same time. PostgreSQL's default [isolation level](../../../data-storage/isolation-locking/isolation-levels/README.md) is READ COMMITTED: each statement sees what was committed before it began.

| Where it ran | |
|---|---|
| Computer | Apple M1 Max, macOS |
| Database | PostgreSQL 17, its own server for each run, default settings except `fsync=off` (it doesn't wait for the disk, which changes no result here) |
| Smaller programs | Python 3.9 or newer, SQLite |

<a id="uh-11"></a>
## `UH-11` Cancel in Slow Motion
<!-- Under the Hood | Two programs, one order | How a mug and its money leave the shop in the same second -->
The order is packed. Maelle presses "cancel" on the website, and 0.1 seconds later Goran presses `hand_over` at the counter. Both programs do the obvious thing: they look at the state, and if it allows the step, they do the step and write the new state.

![Two programs and one order in slow motion. First both look and see packed, the counter writes shipped, and the website writes canceled over it. Then the same with a condition: the website changes one row, and the counter changes none and stops](./figures/race.svg)

*Figure 13: Above all look at 400 ms. At 1 ms the bank gets its order, and until 400 ms the website believes that nothing has changed.*

The same steps in writing:

```text
$ python3 timeline.py look
    0 ms  website  looks: packed. Canceling is fine                     row: packed
    1 ms  website  asks the bank to send 12.00 back                     row: packed
  100 ms  counter  looks: packed. Handing over is fine                  row: packed
  101 ms  counter  writes shipped. The courier takes the parcel         row: shipped
  399 ms  bank     done, 12.00 is on its way to Maelle                  row: shipped
  400 ms  website  writes canceled over it                              row: canceled
```

The parcel is on the van, 12.00 is on its way back, and the order says `canceled`. Each program followed the table. `cancel` is legal in `packed`, and so is `hand_over`. But the website looked at the lamp at 0 ms and moved it at 400 ms, and in these 0.4 seconds somebody else could move it unseen. At Goran's desk that couldn't happen, because the desk looks and moves in one go.

The cure is to do the same: one statement that moves the state **only if it's still the old one**, and the deed comes after it.

```text
$ python3 timeline.py where
    0 ms  website  UPDATE ... WHERE state = 'packed': 1 row             row: canceled
    1 ms  website  asks the bank to send 12.00 back                     row: canceled
  100 ms  counter  UPDATE ... WHERE state = 'packed': 0 rows. Stop!     row: canceled
  399 ms  bank     done, 12.00 is on its way to Maelle                  row: canceled
```

Now the finger was first. The counter learns from "0 rows" that it came too late, and Goran keeps the parcel. If the thumb is first, it's the other way round: Maelle comes 3 seconds later, the website changes 0 rows, and she gets the answer 409 of [SM-06](#sm-06) (`timeline.py late` plays it). This last case is harmless in both designs, by the way. A program that looks first would also have seen `shipped`. **The dangerous moment isn't after the other event, it's during it**, and that's why a test by hand never finds it.

<a id="uh-12"></a>
## `UH-12` All Orders of Two Programs
<!-- Under the Hood |  | How many of the possible sequences go wrong, counted and not guessed -->
Would it help to be quicker, or to write before the bank is asked? Instead of hoping for the bad moment, a program can play every order in which the steps of the two can mix. There aren't many: two programs with 3 steps each mix in 6! / (3! x 3!) = 20 ways.

```text
$ python3 orders.py
look, act, write   20 orders, refund AND parcel in 18
look, write, act   20 orders, refund AND parcel in 12
move, act           6 orders, refund AND parcel in 0
```

- **Look, act, write**: 18 of 20 orders end with a refund and a parcel. Only two are safe, those in which one program is completely done before the other one looks.
- **Look, write, act**: 12 of 20. If one program has written before the other looks, all is well, and then its deed can fall into any of 4 places. That's 2 x 4 = 8 safe orders. Better, but not good.
- **Move, act**: 0 of 6. Looking and writing are one step, and nothing fits in between.

The time between looking and writing can be made shorter, but with two separate steps it never gets to zero. Either they become one, or a lock keeps the others out between them. The next topic shows both. A tool that plays all orders like this is called a model checker. For two programs forty lines are enough. For whole protocols there are languages of their own, such as [TLA+](../../../distributed-systems/proving-a-design/tla-plus-model-checking/README.md). More about the pattern "look, then act" is in [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md).

<a id="uh-13"></a>
## `UH-13` Conditional UPDATE
<!-- Under the Hood |  | What PostgreSQL does with the second program, line by line -->
In a database the one step is a single statement:

```sql
UPDATE orders SET state = 'canceled' WHERE id = 5018 AND state = 'packed'
```

But two such statements can run at the same time on two connections. Why don't both find `packed`? Here one program has changed the row and hasn't committed yet when the other one comes:

```text
$ python3 pg.py wait
                           hand_over cancel, which waited                                         the order is
1  READ COMMITTED          COMMIT    changed 0                                                    shipped
2  READ COMMITTED          ROLLBACK  changed 1                                                    canceled
3  REPEATABLE READ         COMMIT    ERROR: could not serialize access due to concurrent update   shipped
4  SELECT, then UPDATE     COMMIT    didn't wait, saw packed before, changed 1                    canceled
5  SELECT ... FOR UPDATE   COMMIT    sees shipped, stops                                          shipped
```

The numbers are those of the output:

1. **The second one waits.** The row is locked by the first. When the first commits, PostgreSQL doesn't go on with what it saw before. It looks at the new version of the row and checks the `WHERE` again. [[4]](#r4) `shipped` isn't `packed`, so nothing is changed.
2. **If the first one takes its step back**, the row is still `packed`, and the second one succeeds.
3. **At the level REPEATABLE READ** the second one gets an error instead, and its program has to start the whole transaction again. [[4]](#r4) That's safe too, if the program expects it.
4. **A transaction alone doesn't help.** This is the usual misunderstanding. Here the `UPDATE` has no condition. Both see `packed`, and at READ COMMITTED the second `UPDATE` simply writes over the first.
5. **`SELECT ... FOR UPDATE` does help.** It looks and locks the row until the COMMIT, so the second program waits and then sees `shipped`. Take it when the decision needs more than a condition can say. But never call the bank while you hold the lock, or everybody waits for the bank.

**Zero rows are no error.** PostgreSQL reports a count of 0 and is content. [[5]](#r5) A program that doesn't read this count hands over the parcel all the same, and then the condition has protected the row and not the mug. That's the mistake to look for first in every program with this cure.

**The state must not come back.** `packed` comes only once in the life of an order, so comparing the state is enough. `paying` can come again, and [UH-17](#uh-17) shows what else has to be compared there.

How often does it go wrong without the condition? The next program lets the two meet on 1,000 orders. On each order both start at the same moment, five times over:

```text
$ python3 pg.py race
look, then write         of 1000 orders both refunded and shipped: 978 to 999 in 5 runs
write under a condition  of 1000 orders both refunded and shipped: 0 to 0 in 5 runs
```

In each run nearly all of the 1,000 orders were both refunded and shipped. That's not the rate of a real shop, because here the programs were made to collide. In the shop, a cancellation is dangerous only if `hand_over` falls into the 0.4 s between its look and its write. A parcel waits 2 hours for the courier, so that hits one cancellation in 7,200 / 0.4 = 18,000. With 50 a day it's one in 360 days. **So it passes every test, and happens once a year.** With the condition it was 0 in all five runs, and that isn't luck but the lock.

<a id="uh-14"></a>
## `UH-14` One Statement for All Arrows
<!-- Under the Hood |  | The table of transitions in the database, and a surprise with zero rows -->
Eleven arrows don't need eleven statements. The table can lie in the database, next to the orders, and one statement asks it:

```sql
UPDATE orders o SET state = t.after
FROM arrow t
WHERE o.id = 5018 AND t.state = o.state AND t.event = 'cancel'
```

It looks the arrow up and moves the state in one step. If there's no arrow, no row fits, and the count is 0. Now two programs at once:

```text
$ python3 pg.py arrows
while cancel waits, the other does  cancel      the order is
pack, COMMIT                        changed 0   packed
nothing: cancel once more           changed 1   canceled
pack, ROLLBACK                      changed 1   canceled
write only a note, COMMIT           changed 1   canceled
history of pack, hand_over, cancel: 5018|paid|pack|packed, 5018|packed|hand_over|shipped
```

The first line is worth a pause. The order was `paid`. Nilo's `pack` came first, and `cancel` is legal in `packed` as well as in `paid`. Still the answer was 0. When PostgreSQL checks the row again after the wait, it takes the new version of the order, but it keeps the line of `arrow` that it had found before, the one for `paid`. That line doesn't fit any more, and it doesn't go looking for another. This happens only if the other program changed the state while we waited. After a ROLLBACK, or if only a note was written, the line still fits and `cancel` succeeds. At REPEATABLE READ there'd be an error in its place, as before.

So the statement never does anything wrong, but it can say "no" too often. **Zero rows mean "look again"**, and there are four reasons for them:

| The order is now | Answer |
|---|---|
| not there | 404, there's no such order |
| where the event leads to | perhaps a repeat, the same answer as the first time |
| in a state with an arrow for this event | it moved while we waited, try again |
| in any other state | refused, or kept for a person ([SM-06](#sm-06)) |

[Exercise 2](#by-24) writes this down in 20 lines. The last line of the output shows the other thing that a shop needs: a history. When a customer asks in May what happened in March, the state alone can't tell. In `pg.py` the `UPDATE` stands inside a `WITH`, returns its step, and the same statement writes it into the table `history`. So there's never one without the other, and the refused `cancel` has left no line.

Can the database forbid wrong steps by itself? A `CHECK` rule sees only the new row, so it can forbid a state but not an arrow. A trigger, a small program that the database runs at each change, sees the old and the new row and can. It's a good second fence when several teams write to one table.

<a id="uh-15"></a>
## `UH-15` Run to Completion
<!-- Under the Hood | Inside one program | Why an event that's born during a step has to wait -->
Two programs aren't the only way to disturb a step. A step can disturb itself. Suppose that the shop has a full shelf of ready mugs, so a paid order needs no Nilo: the action on `confirmed` fires `pack` right away. In the program the action runs before the new state is stored.

```text
$ python3 rtc.py
at once:
  confirmed  in paying ->  paid
  pack       in paying ->  no arrow, lost
  the end: paid
in a line:
  confirmed  in paying ->  paid
  pack       in paid   ->  packed
  the end: packed
```

In the first version `pack` arrives in the middle of the step, while the order is still `paying`. There's no arrow, and the event is gone. The order stays in `paid`, and nobody ever packs it. In the second version `pack` waits in a line until the step is done, and then finds the order in `paid`.

UML makes this a rule and calls it **run to completion**: events are taken one at a time, and the next one only when the step before has ended completely. [[3]](#r3) SCXML, a standard for writing statecharts in a file, has two lines for it, one for events from inside and one for those from outside, and the inside line is emptied first. [[6]](#r6) The desk of the coaster does the same: the lamp is never between two circles when a button is read.

The price is that a long step blocks all that follow. So an action doesn't wait for a bank for 0.4 s. It writes the note, ends, and the bank's answer comes back as an event of its own. That's why `paying` is a state.

<a id="uh-16"></a>
## `UH-16` A Rule in Bytes and in Steel
<!-- Under the Hood |  | The whole machine in 63 bytes, and one that weighs a ton -->
How small can a state machine get? A state is a number from 1 to 7, so it fits in one byte. The table has 7 rows and 9 columns, and each cell needs only the number of the next state, or 0 for "no arrow":

```text
$ python3 bytes.py
events: 0 pay, 1 confirmed, 2 declined, 3 timeout, 4 cancel, 5 pack, 6 hand_over, 7 deliver, 8 returned
              0  1  2  3  4  5  6  7  8
1 placed      02 00 00 00 07 00 00 00 00
2 paying      00 03 01 01 00 00 00 00 00
3 paid        00 00 00 00 07 04 00 00 00
4 packed      00 00 00 00 07 00 05 00 00
5 shipped     00 00 00 00 00 00 00 06 07
6 delivered   00 00 00 00 00 00 00 00 00
7 canceled    00 00 00 00 00 00 00 00 00
63 bytes, 52 of them zero
packed (4) and cancel (4): byte 31 holds 7, canceled
```

That's the whole rule of the shop, 63 bytes, and 52 of them are the dead buttons. To take a step, a program computes one address and reads one byte: `(state - 1) * 9 + event`. States count from 1 and events from 0, so for `packed` (4) and `cancel` (4) that's 3 x 9 + 4 = 31. Chips, network protocols and programs that read text work with tables like this one, because the time for a step doesn't depend on how many arrows there are.

The rule is older than computers. A railway junction has points and signals, and some combinations of them send two trains into each other.

![A room in a wooden tower with a row of about fifteen long steel levers in blue, yellow, red and white, set in an iron frame on the floor](./figures/lever-frame.jpg)

*Figure 14: The lever frame of the interlocking tower Oban in the Saskatchewan Railway Museum. Each lever was one event for a set of points or a signal. Photo: SriMesh, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Lever_frame_Oban_Tower_SRM.jpg). Scaled down.*

In such a frame the levers lock each other: the position of some decides whether another one can be moved. It's called interlocking, and it kept trains off routes that they weren't meant to take. The firm Saxby & Farmer patented one kind of locking frame in 1859. [[7]](#r7) A dead button does nothing when you press it. A locked lever can't even be pulled, and that's the better answer whenever you can give it: an app that knows the state doesn't show a "cancel" button that would be refused. The server checks all the same, because the app may be 3 seconds behind.

<a id="uh-17"></a>
## `UH-17` Stuck States & Timeouts
<!-- Under the Hood | Over months and years | Why 212 orders have been paying since March, and no alarm rang -->
In May a customer calls the shop: "My order has been *in payment* since March." The programmer on duty finds no error in any log. Then she counts, and that's the first thing to do with every machine that lives in a database:

```sql
SELECT state, count(*), min(since) FROM orders GROUP BY state
```

212 orders are in `paying`, and the oldest has been there since March 3. On that day the website was down for an hour while the bank sent its messages. They never arrived. The three arrows out of `paying` were all in the drawing, `timeout` too. But nobody had built the clock that sends it. **A state that waits for somebody else needs an event that we send ourselves**, and nothing reports an event that doesn't come.

(This shop is invented. The fault isn't: every state that waits for an outside answer can end like this.)

The repair has three parts:

1. **Each waiting row gets a deadline**, a column `due_at`, written in the same step as `paying`.
2. **A small program looks every minute** for rows in `paying` whose `due_at` has passed.
3. **It asks before it decides.** If the bank says "paid", the event is `confirmed`, and if it says "failed", it's `declined`. If it knows of no payment, the event is `timeout`. If it's still at work, the row gets a new deadline. A clock that simply fires `timeout` would send orders back to `placed` whose money has already come.

There's a trap in the third part. The clock asks about Maelle's first try. While the bank looks it up, that try is declined, she presses "pay" again, and the order is `paying` once more. Now the clock comes back with an old answer, and the state fits. So the row also counts the attempts, and the clock compares both:

```text
$ python3 attempt.py
state = 'paying'                            changed 1, now placed attempt 2
state = 'paying' AND attempt = :seen        changed 0, now paying attempt 2
```

The first line threw away a payment that was still running. **Comparing the state is enough only where a state can't come back.** Our machine has one such circle, from `placed` to `paying` and back. The bank's messages carry the number of the attempt too. But a `confirmed` for an old attempt is never thrown away: it's money, and it goes to a person or back to the customer.

Can a program find a missing clock in the drawing? It can find a state without a way out. That's a search in a graph, as in [Depth-First Search](../../../data-structures-algorithms/graph-algorithms/depth-first-search/README.md). It can't know that the bank may be silent, unless we tell it who sends each event. With that one more fact it finds two places in our own machine:

```text
$ python3 step3.py waits
placed waits for others only: cancel, pay
shipped waits for others only: deliver, returned
```

`paying` isn't in the list, because its `timeout` is ours. But an order in `placed` waits for the customer forever, and one in `shipped` for the courier. Parcels do get lost. So the eleven arrows aren't enough for a real shop, and [exercise 3](#by-24) adds two. The check has a limit as well. It trusts `pack` and `hand_over`, because the shop can do them itself. If Nilo overlooks an order, it lies in `paid` forever. For that no arrow is needed, but a list for a person each morning: "not packed after two days".

<a id="uh-18"></a>
## `UH-18` Retiring a State
<!-- Under the Hood |  | How to get rid of a state that 40,000 rows are still in -->
Machines change while they run. Last year the shop had an eighth state, `on_hold`, and today nobody wants it any more. Whoever deletes its line from the table leaves 40,000 orders in a circle without arrows. The order of the steps matters:

1. **Close the way in.** Release a version without an arrow to `on_hold`, and wait until no old program is running. The ways out stay.
2. **Move the rows**, 1,000 at a time, here to `paid`, with the state in the condition, so that a customer who cancels meanwhile isn't overwritten.
3. **Count until it's really zero.** Then let the database forbid the state, first for new rows, then for all.
4. **Remove the ways out** from the table. The name stays in the list for reading the history, and its number is never given to another state.

```sql
UPDATE orders SET state = 'paid' WHERE id IN
    (SELECT id FROM orders WHERE state = 'on_hold' LIMIT 1000 FOR UPDATE SKIP LOCKED);
ALTER TABLE orders ADD CONSTRAINT no_hold CHECK (state <> 'on_hold') NOT VALID;
ALTER TABLE orders VALIDATE CONSTRAINT no_hold;
```

The first statement is repeated until it changes nothing. The second one needs the whole table for a moment and waits behind every running transaction, with all others waiting behind it. So give it a `lock_timeout` and try again if it fails. The program runs all three while others work:

```text
$ python3 pg.py retire
40 batches, 39999 rows moved, the last batch 999
still on_hold: 1 (a customer is at work on it)
after their commit: 0 | that order is canceled
a forgotten old program puts order 50001 on_hold
the rule for new rows is on
it tries 50002:    ERROR:  new row for relation "orders" violates check constraint "no_hold"
a note on 50001:   ERROR:  new row for relation "orders" violates check constraint "no_hold"
check the old rows: ERROR:  check constraint "no_hold" of relation "orders" is violated by some row
move it:           1 row | check again: ok
```

What the run shows:

- **The batches skip a row that somebody is working on** (`SKIP LOCKED`), so nobody waits. 39,999 + 1 = 40,000. After a batch of zero rows there may still be one left, so count.
- **The rule comes after the move, and not before.** `NOT VALID` means that old rows aren't checked yet. But every row that's written is checked, also an old one in which somebody only changes a note. If the rule comes while rows are still `on_hold`, a call-back note fails with an error about states.
- **An old program was still running** and had put order 50001 into the state before the rule came. The `VALIDATE` found it. Its next try, 50002, was refused. After the last row had moved, it passed.

<a id="uh-19"></a>
## `UH-19` Arrow Coverage
<!-- Under the Hood |  | What three good tests never walked -->
The shop has three tests: an order that's sold, one whose card is declined at first, and one that the customer cancels after paying. They sound complete. The drawing shows whether they are:

![The order diagram again. Seven arrows are blue because a test walked them. Four are red and broken: timeout from paying, cancel from placed, cancel from packed, and returned from shipped](./figures/coverage.svg)

*Figure 15: Red arrows were never walked by a test, among them the clock and the cancellation of a packed order. Drawn from the sets that coverage.py computes.*

```text
$ python3 coverage.py
3 tests by hand: 7 of 11 arrows, 0 of 52 empty cells
never walked: paying timeout, shipped returned, placed cancel, packed cancel
63 tests by the program: 11 of 11 arrows, 52 of 52 empty cells
the longest: pay confirmed pack hand_over deliver pay
```

Seven of eleven arrows, and not one of the 52 empty pairs. The usual measure, the share of code lines that ran, can be 100 % here, because all arrows go through the same lines. So count arrows and empty pairs. That's the least, and not everything: it finds an arrow with a wrong target, but not the race of [UH-11](#uh-11), which needs two programs, and not a clock that nobody has built.

A program can write these tests by itself. It searches the shortest way to each state and then fires all nine events there: 63 tests, none longer than six events. But what should come out? If the expected result is taken from the same table, the test can't fail. In [step 3](#by-23) it's typed by hand from the drawing.

<a id="rc-20"></a>
## `RC-20` libssh, 2018: "You're Logged In"
<!-- Real Cases | From their own reports | How a client told the server that it had been let in -->
**What was possible.** SSH is the usual way to work on a distant computer, and libssh is a library with which programs speak it, as a client or as a server. In October 2018 its makers published that a server built with libssh 0.6 or later could be entered without any password. The client had to send one message: "login successful". [[8]](#r8)

```mermaid
sequenceDiagram
    participant C as Client
    participant S as Server with libssh
    Note over C,S: as it should be
    C->>S: 50 USERAUTH_REQUEST<br/>name and proof
    S->>C: 52 USERAUTH_SUCCESS
    Note over C,S: the attack
    C->>S: 52 USERAUTH_SUCCESS
    Note over S: state is now<br/>authenticated
    C->>S: open a channel
```
*Figure 16: Message 52 is one that only a server sends. The attacker sends it to the server, and the server believes it.*

**What happened inside.** libssh had one table with a function for each message number, and it used this table on both sides of the connection. Number 52 had a function because a client needs one. On a server the program looked the number up, found the function and called it. [[9]](#r9) In version 0.7.5 that function sets the state to "authenticated", and it doesn't ask which side it's on or which state it's in. [[10]](#r10)

So the table had a column for the events, and none for the state. It said what a message does, but not when it's allowed.

**What was changed.** Versions 0.7.6 and 0.8.4 have a filter in front of the table. For each message it lists the states in which it may come, and everything else is refused. For number 52 the first lines are: [[11]](#r11)

```c
/* If this is a server, reject the message */
if (session->server) {
    rc = SSH_PACKET_DENIED;
    break;
}
```

The company NCC Group had reported the hole on June 25, 2018. The repair was ready on September 18 and published on October 16. [[9]](#r9)

At the fair: a guest calls out "the bars are open!", and the desk opens them.

<a id="rc-21"></a>
## `RC-21` TLS Libraries, 2015: Skipped Messages
<!-- Real Cases |  | What researchers found when they left messages out -->
**What was possible.** TLS is what protects the connection when a browser shows `https`. Before the first byte of a page, both sides exchange about ten messages in a fixed order: who are you, here's my certificate, here's a key, from now on we encrypt, finished. In 2015 a group of researchers showed that someone in the middle of the line could pose as any server to a Java program by leaving most of these messages out. [[12]](#r12)

```mermaid
sequenceDiagram
    participant C as Java client
    participant M as Attacker, posing<br/>as the server
    C->>M: ClientHello
    M->>C: ServerHello
    M->>C: Certificate of the real server
    Note over M: left out: the key<br/>exchange, and<br/>now we encrypt
    M->>C: Finished
    Note over C: handshake done
    C->>M: the request, readable
```
*Figure 17: A certificate is public, anybody can show it. What proves that it's yours is the exchange of keys, and that was left out.*

**What happened inside.** The client accepted "Finished" in a state in which it should still have waited for the key and for the switch to encryption. No key had been agreed on, so it compared with one of length zero, which the attacker could compute as well. Then it sent its data without encryption. [[12]](#r12)

**How they found it.** Not by reading code at first. They took valid sequences of messages and made wrong ones from them: a message skipped, one repeated, one from another variant. In our words, they walked the empty pairs. The right answer to each is an alarm. A sequence was flagged when the library went on:

| Library, all with TLS 1.0 | Wrong sequences sent | Flagged |
|---|---:|---:|
| OpenSSL 1.0.1j, client | 83 | 3 |
| OpenSSL 1.0.1j, server | 94 | 6 |
| Java 1.8.0_25, client | 71 | 6 |
| Java 1.8.0_25, server | 94 | 46 |

Several flagged sequences can have one common cause, and a flag isn't yet an attack. [[12]](#r12) The authors name the reason in their title, "composite state machines": TLS is many protocols in one, each with its own order of messages, and the libraries had mixed them by hand. That's Nilo's panel again, with a lamp for each variant.

**What was changed.** The authors told the makers before they published, and the paper reports that updates were released. [[12]](#r12)

At the fair: the train starts because somebody pressed "start", and nobody noticed that "lock" had been left out.

<a id="rc-22"></a>
## `RC-22` Stripe: Two Machines Become One
<!-- Real Cases |  | Why a payment has no state called failed -->
**What people saw.** Stripe takes payments for other companies' shops. In December 2020 it told the history of its interface. By 2017 a shop had to handle two objects for one payment: a `Source`, made in the customer's browser, and a `Charge`, made by the shop's server. Each had its own states. [[13]](#r13)

**What went wrong inside.** Between the two machines there was a gap. A customer paid on their bank's page and closed the tab. The `Source` was ready to be charged, but the browser never came back to tell the shop's server, so no `Charge` was made. The customer believed that they had paid, and after a few hours Stripe sent the money back. [[13]](#r13) No state in either machine was wrong. What was missing was an arrow between them.

**What was changed.** After three months of design at the turn to 2018 there was one object, the `PaymentIntent`, with one machine that lives on Stripe's side:

```mermaid
stateDiagram-v2
    [*] --> requires_payment_method
    requires_payment_method --> requires_confirmation: method chosen
    requires_confirmation --> requires_action: confirm,<br/>customer must act
    requires_confirmation --> processing: confirm,<br/>slow method
    requires_confirmation --> succeeded: confirm, card
    requires_action --> processing: slow method
    requires_action --> succeeded: card
    processing --> succeeded
    processing --> requires_payment_method: attempt failed
    succeeded --> [*]
```
*Figure 18: The states that the post lists, and arrows read out of its text and today's manual, neither of which draws them. A slow method is for example a bank debit. Left out: the state `canceled`, the state `requires_capture` for money that's only held at first, and the way back after an attempt that fails before `processing`. Most shops send the method and the confirmation together and skip `requires_confirmation`.*

Sources: [[13]](#r13)[[15]](#r15)

Look for `failed`. There is none, and the post says why: when an attempt fails, the payment goes back to `requires_payment_method`, and the customer tries another card with the same object. [[13]](#r13) Our `declined` does the same. A state for "failed" would be an end from which people constantly want to leave.

And the dead buttons have an answer: whoever asks for something that the state doesn't allow gets the error `payment_intent_unexpected_state`. [[14]](#r14) Canceling is possible until the payment is `processing` or `succeeded`, with exceptions for some bank debits. [[15]](#r15)

At the fair: two desks, one for the bars and one for the brake, and nobody who tells the second what the first has done.

# Build your own
Four small programs, from Goran's desk to two programs on one database. They need Python 3.9 or later and nothing else. Put them into one folder, together with the eleven lines of [SM-05](#sm-05), saved as `order.txt`. Open a terminal in that folder and type what stands behind the `$`.

<a id="by-23"></a>
## `BY-23` A Machine in Four Steps
<!-- Build Your Own | From the desk to the database | A machine that refuses, searches itself and survives a race -->
**Step 1: the desk.** The six arrows stand in a dictionary, a list in which Python looks something up by its key. The key is the pair of circle and button, and beside it stands the next circle. What isn't in it does nothing.

```python
# Step 1: Goran's desk. Six arrows, and everything else does nothing.
import sys

ARROWS = {
    ("boarding",     "lock"):  "bars locked",
    ("bars locked",  "open"):  "boarding",
    ("bars locked",  "start"): "on the track",
    ("on the track", "brake"): "back",
    ("back",         "open"):  "leaving",
    ("leaving",      "next"):  "boarding",
}

if __name__ == "__main__":
    state = "boarding"
    for button in sys.argv[1:]:
        if button not in {b for _, b in ARROWS}: sys.exit(f"the desk has no button '{button}'")
        after = ARROWS.get((state, button))      # None: no arrow starts here with this button
        print(f"{state:13}{button:7}->  {after or 'nothing happens'}")
        state = after or state
    print("the lamp is at:", state)
```

A whole ride, with Nilo pressing "open" on the track:

```text
$ python3 step1.py lock start open brake open next
boarding     lock   ->  bars locked
bars locked  start  ->  on the track
on the track open   ->  nothing happens
on the track brake  ->  back
back         open   ->  leaving
leaving      next   ->  boarding
the lamp is at: boarding
```

Maelle's finger comes first, then Goran's thumb:

```text
$ python3 step1.py lock open start
boarding     lock   ->  bars locked
bars locked  open   ->  boarding
boarding     start  ->  nothing happens
the lamp is at: boarding
```

**Step 2: the order.** Now the arrows come from the file `order.txt` ([SM-05](#sm-05)), which lies in the same folder. New is `answer`: it gives each of the 52 empty pairs one of four answers, and refuses names that it doesn't know.

```python
# Step 2: the order. Its arrows come from a file, and a refused event gets an answer.
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATES = ["placed", "paying", "paid", "packed", "shipped", "delivered", "canceled"]
EVENTS = ["pay", "confirmed", "declined", "timeout", "cancel", "pack", "hand_over", "deliver", "returned"]
WISHES = {"pay", "cancel", "pack", "hand_over"}  # somebody asks. The others report what has happened

def load(path=os.path.join(HERE, "order.txt")):
    with open(path) as f:
        return [tuple(line.split()) for line in f if line.strip() and not line.startswith("#")]

ARROWS = {(state, event): after for state, event, after in load()}

def answer(state, event):
    """What the shop does with this event: (new state, answer)."""
    if state not in STATES or event not in EVENTS:
        return state, "unknown name, refused"
    if (state, event) in ARROWS:
        return ARROWS[state, event], "done"
    if any(e == event and after == state for (_, e), after in ARROWS.items()):
        return state, "perhaps a repeat"         # this event leads to where we already are
    if event in WISHES:
        return state, "refused"                  # a wish can be turned down
    if event == "timeout":
        return state, "ignored"                  # the alarm clock rang for a wait that is over
    return state, "kept, a person looks"         # it has happened in the world, "no" doesn't undo it

if __name__ == "__main__":
    state = "placed"
    for event in sys.argv[1:]:
        after, words = answer(state, event)
        print(f"{state:10}{event:11}->  {after:10}{words}")
        state = after
```

```text
$ python3 step2.py pay confirmed pack hand_over cancel deliver
placed    pay        ->  paying    done
paying    confirmed  ->  paid      done
paid      pack       ->  packed    done
packed    hand_over  ->  shipped   done
shipped   cancel     ->  shipped   refused
shipped   deliver    ->  delivered done
```

**Step 3: search for mistakes.** The whole file has 81 lines, save it from here: [step3.py](./build/step3.py). Its heart are the first 37, with one search, used twice. Forward from the start it finds the states that can be reached. Backward from the ends it finds those from which there's a way to an end. What's missing in either is a mistake. So are two arrows for one event, and an arrow out of an end.

```python
# Step 3: a program that reads the machine and looks for mistakes in it.
import sys
from collections import Counter
from step2 import EVENTS, STATES, answer, load

ENDS = {"delivered", "canceled"}
OURS = {"timeout", "pack", "hand_over"}          # the shop can send these itself. That it really does is another question

# Typed by hand from the drawing, not made from order.txt: a number is the next state, a dot is no arrow.
DRAWN = """2...7....
.311.....
....74...
....7.5..
.......67
.........
........."""

def reach(starts, steps):
    """Every state that can be reached from the starts over these steps."""
    seen, todo = set(starts), list(starts)
    while todo:
        here = todo.pop()
        for a, b in steps:
            if a == here and b not in seen:
                seen.add(b); todo.append(b)
    return seen

def check(rows, start="placed", ends=ENDS):
    found, names = [], {start} | set(ends) | {s for a, _, b in rows for s in (a, b)}
    steps = [(a, b) for a, _, b in rows]
    for (a, event), n in Counter((a, e) for a, e, _ in rows).items():
        if n > 1: found.append(f"{n} arrows for '{event}' in {a}")
    can_start, can_end = reach([start], steps), reach(ends, [(b, a) for a, b in steps])
    found += [f"no way leads to {s}" for s in sorted(names - can_start)]
    found += [f"no way leads from {s} to an end" for s in sorted(names - can_end)]
    found += [f"'{event}' leads out of the end {a}" for a, event, _ in rows if a in ends]
    return found
```

The rest of the file prints and plants mistakes. It also walks all 63 pairs through `answer` and compares them with `DRAWN`, seven lines typed by hand from the drawing:

```text
$ python3 step3.py
7 states x 9 events = 63 pairs: 20 kept, a person looks; 18 refused; 11 done; 9 perhaps a repeat; 5 ignored
findings: none
```

**Break it.** Do these checks find anything? Five mistakes are planted, one at a time:

```text
$ python3 step3.py break
a word mistyped      no way leads to delivered; no way leads to packed; no way leads to shipped; no way leads from paked to an end
a room without door  no way leads from on_hold to an end
two that go round    no way leads from asked to an end; no way leads from on_hold to an end
two for one event    2 arrows for 'cancel' in packed
an end with an exit  'returned' leads out of the end delivered
```

The first is a slip of the finger, "paked", and it cuts the machine in two. The third is the interesting one: both states have an arrow out, so nobody looks stuck, and still no order ever comes to an end. A check that only asks "is there any arrow?" would miss it. The last one lets a delivered mug come back into a finished order, where [SM-05](#sm-05) wants a return with a machine of its own.

**Step 4: two programs, one row.** With SQLite, a small database that comes with Python. `SELECT` looks at a row, and `UPDATE ... SET ... WHERE` changes those rows for which the condition is true. The website and the counter have a connection each, and their steps are played in the bad order.

```python
# Step 4: the order lies in a database, and two programs press a button at the same moment.
import os, sqlite3, sys, tempfile

how = sys.argv[1] if len(sys.argv) > 1 else ""
if how not in ("read", "where"): sys.exit("say read or where")

with tempfile.TemporaryDirectory() as folder:
    path = os.path.join(folder, "shop.db")
    website, counter = (sqlite3.connect(path, isolation_level=None) for _ in range(2))
    website.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT NOT NULL)")
    website.execute("INSERT INTO orders VALUES (5018, 'packed')")
    done = []

    def look(program):
        return program.execute("SELECT state FROM orders WHERE id = 5018").fetchone()[0]

    if how == "read":                            # first look, then act, then write
        seen_w, seen_c = look(website), look(counter)
        print("website sees", seen_w, "| counter sees", seen_c)
        if seen_c == "packed":
            done.append("the parcel is on the van")
            counter.execute("UPDATE orders SET state = 'shipped' WHERE id = 5018")
        if seen_w == "packed":
            done.append("12.00 went back to Maelle")
            website.execute("UPDATE orders SET state = 'canceled' WHERE id = 5018")
    else:                                        # write under a condition, act only if a row changed
        move = "UPDATE orders SET state = ? WHERE id = 5018 AND state = 'packed'"
        rows_c = counter.execute(move, ("shipped",)).rowcount
        rows_w = website.execute(move, ("canceled",)).rowcount
        print("counter changed", rows_c, "row | website changed", rows_w)
        if rows_c: done.append("the parcel is on the van")
        if rows_w: done.append("12.00 went back to Maelle")
        else: print("website tells Maelle: too late to cancel, it is", look(website))
    print("state:", look(counter), "|", " AND ".join(done))
    website.close(); counter.close()
```

```text
$ python3 step4.py read
website sees packed | counter sees packed
state: canceled | the parcel is on the van AND 12.00 went back to Maelle
```

That's the mug and the money. Now with the condition:

```text
$ python3 step4.py where
counter changed 1 row | website changed 0
website tells Maelle: too late to cancel, it is shipped
state: shipped | the parcel is on the van
```

<a id="by-24"></a>
## `BY-24` Exercises
<!-- Build Your Own |  | Four changes to the machine, from easy to hard -->
**1. An emergency stop.** Goran's desk gets a sixth button, "stop", and a sixth circle, "stopped". Stop works on the track, and "start" goes on from there. How many pairs are there now, and how many without an arrow?

<details>
<summary>Answer</summary>

```python
# Exercise 1: a sixth button on Goran's desk, and a sixth circle.
from step1 import ARROWS

more = {**ARROWS, ("on the track", "stop"): "stopped", ("stopped", "start"): "on the track"}
states = {s for s, _ in more} | set(more.values())
buttons = {b for _, b in more}
print(f"{len(states)} circles x {len(buttons)} buttons = {len(states) * len(buttons)} pairs, {len(more)} arrows, {len(states) * len(buttons) - len(more)} without an arrow")
print("stop in 'bars locked':", more.get(("bars locked", "stop"), "nothing happens"))
```

```text
$ python3 ex1.py
6 circles x 6 buttons = 36 pairs, 8 arrows, 28 without an arrow
stop in 'bars locked': nothing happens
```

One button and one circle add 11 pairs and two arrows. The other nine have to be thought about, at least once. Should "stop" really be dead while the bars are locked? And how do the guests get out of a train that stands on the track?
</details>

**2. What do zero rows mean?** Write a function that fires an event at an order in a database. If no row was changed, it finds out why.

<details>
<summary>Answer</summary>

```python
# Exercise 2: "0 rows" has four reasons. Look again and say which one it was.
import sqlite3
from step2 import ARROWS, answer

db = sqlite3.connect(":memory:", isolation_level=None)
db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, state TEXT NOT NULL)")
db.execute("INSERT INTO orders VALUES (5018, 'packed'), (5019, 'shipped')")

def fire(order, event, tries=3):
    for _ in range(tries):
        row = db.execute("SELECT state FROM orders WHERE id = ?", (order,)).fetchone()
        if row is None: return "there is no such order"
        after, words = answer(row[0], event)
        if words != "done": return f"{words}, the order is {row[0]}"
        if db.execute("UPDATE orders SET state = ? WHERE id = ? AND state = ?", (after, order, row[0])).rowcount:
            return f"done, the order is {after}"
    return "the order moves too fast, try later"         # somebody else changed it between look and write, three times

for order, event in ((5018, "cancel"), (5018, "cancel"), (5019, "cancel"), (9999, "cancel"), (5018, "cancle")):
    print(order, f"{event:7}", fire(order, event))
```

```text
$ python3 ex2.py
5018 cancel  done, the order is canceled
5018 cancel  perhaps a repeat, the order is canceled
5019 cancel  refused, the order is shipped
9999 cancel  there is no such order
5018 cancle  unknown name, refused, the order is canceled
```

The second "cancel" is recognized as a possible repeat, and the third, on another order, is refused. The loop is for the case of [UH-14](#uh-14): somebody else moved the order between the look and the write, so it looks again. It gives up after three tries, because a loop without an end is a stuck state too.
</details>

**3. Nobody waits forever.** Add the two missing clocks: an order that's never paid, and a parcel that never arrives. Then let step 3 check the new machine.

<details>
<summary>Answer</summary>

```python
# Exercise 3: two more alarm clocks, each with a name of its own.
import step3
from step2 import load

rows = load()
more = rows + [("placed", "unpaid", "canceled"), ("shipped", "lost", "canceled")]
print("before:", len(rows), "arrows,", step3.check(rows) or "no findings", "|", "; ".join(step3.waits(rows)))
step3.OURS |= {"unpaid", "lost"}                 # the shop's own clocks send them
print("after: ", len(more), "arrows,", step3.check(more) or "no findings", "|", "; ".join(step3.waits(more)) or "nobody waits for others only")

def run(rows, events):
    table, state = {(a, e): b for a, e, b in rows}, "placed"
    for event in events.split(): state = table.get((state, event), state)
    return state

one_name = rows + [("placed", "timeout", "canceled"), ("shipped", "timeout", "canceled")]
late = "pay confirmed pack hand_over timeout"    # the bank's old alarm rings when the parcel is on the van
print("late alarm, one name for all clocks:", run(one_name, late), "| a name for each:", run(more, late))
assert (run(one_name, late), run(more, late)) == ("canceled", "shipped")
```

```text
$ python3 ex3.py
before: 11 arrows, no findings | placed waits for others only: cancel, pay; shipped waits for others only: deliver, returned
after:  13 arrows, no findings | nobody waits for others only
late alarm, one name for all clocks: canceled | a name for each: shipped
```

Two lines in the table, and each clock has its own name. With `timeout` for all three, a late alarm of the bank's clock would cancel an order that's on the van, as the last line of the output shows. The new arrows have a price too. Whoever fires `lost` gives money back for a parcel that may still arrive, and then `deliver` comes in the state `canceled`. That's news without an arrow, so a person looks at it. And the action isn't the same: from `placed` there's no money to return.
</details>

**4. Three tries.** The bank may decline a card three times, then the order is canceled. Do it without new states.

<details>
<summary>Answer</summary>

```python
# Exercise 4: three tries to pay. A number beside the state, and a condition on the arrow.
from step2 import ARROWS

def run(events):
    state, tries = "placed", 0
    for event in events:
        after = ARROWS.get((state, event), state)
        if (state, event) == ("paying", "declined"):
            tries += 1
            if tries == 3: after = "canceled"             # the guard: [third try]
        state = after
    return state, tries

print("two declined, then paid:", run(["pay", "declined"] * 2 + ["pay", "confirmed"]))
print("three declined:         ", run(["pay", "declined"] * 3))
```

```text
$ python3 ex4.py
two declined, then paid: ('paid', 2)
three declined:          ('canceled', 3)
```

The number `tries` is data beside the state, and `declined [third try]` is a guard. In a database the number is raised in the same `UPDATE` that moves the state, or two programs count the same try.
</details>

The other programs print the tables of Levels 2 and 3: [flags.py](./flags.py), [orders.py](./orders.py), [timeline.py](./timeline.py), [rtc.py](./rtc.py), [attempt.py](./attempt.py), [bytes.py](./bytes.py), [coverage.py](./coverage.py), and [pg.py](./pg.py), which needs PostgreSQL 17. `python3 build/step3.py mermaid` prints the machine as text that GitHub turns into a drawing.

# Reference
What goes wrong most often, the words, and where the facts come from.

<a id="rf-25"></a>
## `RF-25` Common Mistakes & Glossary
<!-- Reference | Look it up | What people get wrong about state machines -->
| What people think | What's true |
|---|---|
| "An event without an arrow is ignored." | A wish is refused with a reason, news is kept, a late clock is ignored ([SM-06](#sm-06)) |
| "Four flags are simpler than seven states." | Four flags allow 16 pictures, six allow 64, and each line of code has to exclude the wrong ones ([SM-07](#sm-07)) |
| "If the flags look right, the order is right." | Two different stories can end in the same picture ([SM-07](#sm-07)) |
| "I check the state first, so the step is safe." | Only if check and write are one step, or a lock holds the row from one to the other. A transaction alone isn't enough ([UH-13](#uh-13)) |
| "The UPDATE has a condition, so nothing can happen." | Only if the program reads the number of changed rows ([UH-13](#uh-13)) |
| "Zero rows means not allowed." | It can also be a repeat, a missing order, or an order that has just moved ([UH-14](#uh-14)) |
| "The state is the same as before, so nothing has happened." | Not if the state can come back. Compare a number too ([UH-17](#uh-17)) |
| "Every state has an arrow out, so nothing gets stuck." | Not if the arrow waits for somebody who stays silent ([UH-17](#uh-17)) |
| "Our tests cover 100 % of the lines." | All arrows share the same lines. Count arrows and empty pairs ([UH-19](#uh-19)) |

The words of Level 1 stand in [ID-04](#id-04). These came later:

| Word | Meaning | At the fair |
|---|---|---|
| Guard | a condition on an arrow | the lamp moves only when the train stands |
| Action | what's done on the way | the bars open |
| Composite state | a state with states inside | "power on" |
| Region | one of several machines side by side in a state | train and loudspeaker |
| Run to completion | one event at a time, each to its end | the lamp is never between two circles |
| Conditional UPDATE | look and write in one statement | the desk looks and moves the lamp in one go |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | RFC 9110, HTTP Semantics, 15.5.10 409 Conflict, 2022 [link](https://www.rfc-editor.org/rfc/rfc9110.txt) | `read` |
| <a id="r2"></a>2 | David Harel, "Statecharts in the Making: A Personal Account", 2007 [link](https://weizmann.ac.il/math/harel/sites/math.harel/files/users/user50/Statecharts.History.pdf) | `read` |
| <a id="r3"></a>3 | OMG, Unified Modeling Language 2.5.1, 14.2.3 on history and on run to completion, 2017 [link](https://www.omg.org/spec/UML/2.5.1/PDF) | `read` |
| <a id="r4"></a>4 | PostgreSQL 17, 13.2 Transaction Isolation [link](https://www.postgresql.org/docs/17/transaction-iso.html) | `read` |
| <a id="r5"></a>5 | PostgreSQL 17, UPDATE, Outputs [link](https://www.postgresql.org/docs/17/sql-update.html) | `read` |
| <a id="r6"></a>6 | W3C, State Chart XML (SCXML), 2015 [link](https://www.w3.org/TR/scxml/) | `read` |
| <a id="r7"></a>7 | Science Museum Group, 32 lever signal frame of Saxby & Farmer, 1869 [link](https://collection.sciencemuseumgroup.org.uk/objects/co8025359/32-lever-signal-lever-frame) | `read` |
| <a id="r8"></a>8 | libssh, advisory CVE-2018-10933, October 2018 [link](https://www.libssh.org/security/advisories/CVE-2018-10933.txt) | `read` |
| <a id="r9"></a>9 | NCC Group, Peter Winter-Smith, "Technical Advisory: Authentication Bypass in libSSH", 17 October 2018 [link](https://www.nccgroup.com/research-blog/technical-advisory-authentication-bypass-in-libssh/) | `read` |
| <a id="r10"></a>10 | libssh 0.7.5, auth.c and packet.c [link](https://raw.githubusercontent.com/libssh/libssh-mirror/libssh-0.7.5/src/auth.c) [link](https://raw.githubusercontent.com/libssh/libssh-mirror/libssh-0.7.5/src/packet.c) | `read` |
| <a id="r11"></a>11 | libssh 0.7.6, packet.c, `ssh_packet_incoming_filter` [link](https://raw.githubusercontent.com/libssh/libssh-mirror/libssh-0.7.6/src/packet.c) | `read` |
| <a id="r12"></a>12 | Beurdouche and others, "A Messy State of the Union: Taming the Composite State Machines of TLS", IEEE Symposium on Security and Privacy 2015 [link](https://www.ieee-security.org/TC/SP2015/papers-archived/6949a535.pdf) | `read` |
| <a id="r13"></a>13 | Stripe, Michelle Bu, "Stripe's payments APIs: The first 10 years", 15 December 2020 [link](https://stripe.com/blog/payment-api-design) | `read` |
| <a id="r14"></a>14 | Stripe, error codes, opened December 2026 [link](https://docs.stripe.com/error-codes) | `read` |
| <a id="r15"></a>15 | Stripe, how PaymentIntents work, opened December 2026 [link](https://docs.stripe.com/payments/paymentintents/lifecycle) | `read` |
