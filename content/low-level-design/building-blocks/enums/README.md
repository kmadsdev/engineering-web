<!-- HP-05.02 | deep | S -->
# Enums
`HP-05.02` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks · about 50 minutes

An enum is a short list of names for the only values that something can have: a payment is created, paid or refunded, a flag is green, yellow or red. Inside the computer a small number usually stands for each name. The trouble starts when the list grows, because it exists in several places that never change at the same moment. After this page you can explain at dinner why a new flag is dangerous, choose what a program does with a value it has never heard of, bring a new value into a running system in the right order, and find the stored number in a message, in a program's memory and in a database.

**Needs**: [Classes & Objects](../classes-objects/README.md). **Leads to**: [State](../../behavioral-patterns/state/README.md), [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Algebraic Data Types](../../../languages-compilers/types-paradigms/algebraic-data-types/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 7 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">A Fourth Flag</a></td><td>Why Ansel goes into the water although a warning is flying</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The New Poster</a></td><td>How twelve red days turn into jellyfish without a pen touching the book</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Flags to Enums</a></td><td>The same list inside a computer, its seven words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Enum Basics -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Enum Basics</h3>
    <h8>A type out of names</h8></td>
    <td nowrap><code>EN-04</code></td><td><a href="#en-04">Enum Declaration</a></td><td>What a list of names gives you that five numbers or five words don't</td></tr>
    <tr><td nowrap><code>EN-05</code></td><td><a href="#en-05">Switch & Exhaustiveness Checking</a></td><td>How a compiler finds each place that forgot the new value, and what silences it</td></tr>
    <tr><td nowrap><code>EN-06</code></td><td><a href="#en-06">Ordinal, Number or Name</a></td><td>Which of the three survives a new order, and which a new name</td></tr>
    <tr><td nowrap><code>EN-07</code></td><td><a href="#en-07">Bit Flags & Lookup Tables</a></td><td>Two lists that shouldn't be an enum: several at once, and one that the office edits</td></tr>
    <!-- Evolution -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Evolution</h3>
    <h8>When the list grows</h8></td>
    <td nowrap><code>EV-08</code></td><td><a href="#ev-08">Unknown Values</a></td><td>Three ways to go on with a 6, and what each one costs</td></tr>
    <tr><td nowrap><code>EV-09</code></td><td><a href="#ev-09">Enum Value Rollout</a></td><td>Who learns the 6 first, and what the apps get that never learn it</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 21 minutes</td></tr>
    <!-- Unknown Values -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Unknown Values</h3>
    <h8>From the wire to the decision</h8></td>
    <td nowrap><code>UV-10</code></td><td><a href="#uv-10">Unknown Value in Slow Motion</a></td><td>One 6 and three apps from last year, in 82 milliseconds</td></tr>
    <!-- Machine Representation -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Machine Representation</h3>
    <h8>A number, a pointer, a row</h8></td>
    <td nowrap><code>MR-11</code></td><td><a href="#mr-11">Enum Size</a></td><td>Where the 6 is in C++, Java, a message and a database</td></tr>
    <tr><td nowrap><code>MR-12</code></td><td><a href="#mr-12">Out-of-Range Values</a></td><td>Which languages let a 7 into a type with six names</td></tr>
    <tr><td nowrap><code>MR-13</code></td><td><a href="#mr-13">Old Class, New List</a></td><td>What a compiled Java program does when PURPLE appears in a library</td></tr>
    <tr><td nowrap><code>MR-14</code></td><td><a href="#mr-14">Jump Tables</a></td><td>What clang makes of 4 to 64 cases, and what really costs time</td></tr>
    <tr><td nowrap><code>MR-15</code></td><td><a href="#mr-15">PostgreSQL Enums & ALTER TYPE</a></td><td>Why a migration fails at its second line, and what the 4 bytes in the row are</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>It happened</h8></td>
    <td nowrap><code>RC-16</code></td><td><a href="#rc-16">Open vSwitch & the Kernel, 2022</a></td><td>Two projects gave the number 29 to two different things</td></tr>
    <tr><td nowrap><code>RC-17</code></td><td><a href="#rc-17">Facebook's SDK, May 6, 2020</a></td><td>A reader that stops everything, inside apps that had no part in the change</td></tr>
    <tr><td nowrap><code>RC-18</code></td><td><a href="#rc-18">Swift's @unknown default</a></td><td>A language that asks today what you'll do with tomorrow's name</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Python, no libraries</h8></td>
    <td nowrap><code>BY-19</code></td><td><a href="#by-19">Last Year's App in Five Steps</a></td><td>From a dictionary with else to a rollout that loses no board</td></tr>
    <tr><td nowrap><code>BY-20</code></td><td><a href="#by-20">Exercises</a></td><td>A check for posters, a careless relay, and Ansel's rule turned around</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 1 minute</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-21</code></td><td><a href="#rf-21">Common Mistakes & Glossary</a></td><td>Seven sentences that sound right, and the words of this page</td></tr>
    <tr><td nowrap><code>RF-22</code></td><td><a href="#rf-22">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A beach, a lifeguard and four flags. No computer needed.

<a id="id-01"></a>
## `ID-01` A Fourth Flag
<!-- The Idea | A scene | Why Ansel goes into the water although a warning is flying -->
Ondine is a lifeguard. Each morning she raises a flag, and for years three have been enough: green for a calm sea, yellow for some waves, red for "stay out". The hotels hand out a leaflet with the three colors, so every guest knows them.

![A white sign on a beach with the title Beach Warning Flags. It lists a double red, a red, a yellow, a green and a purple flag, each with its meaning. Purple stands for dangerous marine life](./figures/flag-sign.jpg)

*Figure 1: Such a sign on a real beach. Purple stands for dangerous marine life, for example jellyfish. The sign is a list, and whoever carries an older copy of it doesn't know what's missing. Photo: MarkBuckawicki, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Beach_Warning_Sign.jpg). Scaled down.*

Until last summer Ondine raised red on jellyfish days too. This summer the town gives her a fourth flag for them: purple. That's better, because now a guest can see what the danger is.

One morning in June she raises it for the first time. Ansel and Halle stand on the sand with leaflets from last year. Purple isn't on them.

![Four pictures. Last summer Ansel sees a red flag and stays out. This summer the flag is purple. Ansel says it isn't red and goes in. Halle says she doesn't know it and asks. A father says something is wrong and drives home](./figures/beach.svg)

*Figure 2: One flag and one old leaflet, but three ways to go on. Nobody read anything wrong. The leaflet just doesn't say what to do with a flag that isn't on it.*

- **Ansel** thinks: red means stay out, this isn't red, so I can go in. A jellyfish stings him.
- **Halle** thinks: I don't know this one. She walks to the hut and asks.
- **A father** thinks: if the flags aren't right, nothing here is right. The family packs up and drives home, on a day that would have been fine for building sandcastles.

Now look at what the town has done. Last summer the same jellyfish meant a red flag, and Ansel stayed on the sand. **The new flag says more than the old one, but whoever has the old list understands less than before.**

<a id="id-02"></a>
## `ID-02` The New Poster
<!-- The Idea |  | How twelve red days turn into jellyfish without a pen touching the book -->
In the hut lies a logbook. Every evening Ondine writes down which flag was flying, and because she's tired, she writes only a number. The numbers stand on a poster on the wall: 1 green, 2 yellow, 3 red.

For the new flag the town has the poster painted again. The painter finds that purple looks best between yellow and red. So the new poster says: 1 green, 2 yellow, **3 purple, 4 red**. Ondine writes her numbers by it all summer, and nothing seems wrong.

In September Rodrigo from the town hall adds up both summers. He reads the numbers with the poster that hangs on the wall.

![On the left the old poster, where 3 is red, and the new poster, where 3 is purple. In the middle last summer's logbook with 52 times 1, 28 times 2 and 12 times 3. Rodrigo asks: 12 days of jellyfish, and not one red day?](./figures/logbook.svg)

*Figure 3: The book was written with one list and is read with another. Nothing in the book has changed, and still it says something else.*

He finds twelve days with a purple flag in a summer in which nobody had a purple flag, and not a single red day. The book holds no mistake. **A number means nothing without the list that it was written with.**

What would have helped? Three things, and each of them helps somebody else:

![Three pictures. Ondine's poster has purple as number 4 below red. Ondine raises purple and red together, and Ansel stays out. Halle holds a new leaflet whose last line says: any other flag, stay out and ask](./figures/cure.svg)

*Figure 4: The end of the list for the logbook, a second flag for the old leaflets, and one more line for everything that is still to come.*

1. **New colors go to the end of the poster.** Purple gets the 4, and 3 stays red for all time. For this summer's pages that means one evening of work: every 3 becomes a 4 and every 4 a 3.
2. **On purple days red flies too**, as long as last year's leaflets are around. Ansel knows red.
3. **The next leaflet gets a last line**: "Any other flag: stay out and ask." It costs nothing today, and it's the only thing that helps against the fifth flag, which nobody has thought of yet.

<a id="id-03"></a>
## `ID-03` From Flags to Enums
<!-- The Idea |  | The same list inside a computer, its seven words, and where you used it today -->
Programs are full of such lists. A parcel is ordered, sent or delivered. A phone is loud, silent or vibrating. A computer usually stores a small number and keeps the list of names next to it, just as Ondine does.

And just like the poster and the leaflets, the list exists many times: in the shop's computer, in its stored records, and in the app on each phone. On the day the shop adds a new word, millions of phones still have the old list. An app then does what its programmer wrote for this case. If they wrote nothing, it often does what Ansel did.

| On the beach | In the computer | In one sentence |
|---|---|---|
| The list of flags | **Enum** | A list of names that a program accepts as the only choices for something. |
| A flag | **Value** | One name from the list. |
| 3 on the poster | **Number of the value** | What's usually stored and sent in place of the name. |
| Ondine, who raises the flag | **Writer** | The program that stores or sends a value. |
| Ansel, Halle, Rodrigo | **Reader** | A program that receives a value and acts on it. |
| Purple for an old leaflet | **Unknown value** | A value that the reader's list doesn't have. |
| "It isn't red, so I go in" | **Else** | The line of a program that says what to do with everything not named before it. |

- **Where the picture stops being true.** Halle can walk to the hut and ask what purple means. An old app has nobody to ask. Whoever writes it has to decide today what it will do with a value that doesn't exist yet. And Ansel gets a new leaflet at the hotel desk, while an app gets a new list only when its owner installs an update. Some never do.
- **Where you've met it.** The status in a parcel app, the sizes S, M and L, the knob of a washing machine, the setting "silent" on your phone. If an app has ever shown you "unknown status" or "please update this app", its programmer thought like Halle.

**In one breath**: An enum is a list of names, and the computer usually stores a number in place of the name. The list exists in many places that never change on the same day, so sooner or later a reader meets a value that isn't on its list. So never give an old number a new meaning, and decide early what happens to a value that you don't know.

How do you write such a list in a program, and in which order do you add a value when everything is already running?

# Level 2: How it works
Ansel and Halle now rent out surfboards, and so do 998 other shops along the coast. Customers pay online, often weeks before their holiday. All shops use the same payment service: its server does Ondine's work, its database is the logbook, and Rodrigo still adds up the year in a report. Each shop has an app that says whether a board may leave the counter. We follow three of them: Ansel's, Halle's, and a third one that behaves like the father on the beach.

**Words of this level.** A **server** is a computer that works for many others at once, and an **app** asks it over the network. A **database** is a program that stores records on disk, in tables with **rows** and columns. A **type** says which values a variable can hold. A **compiler** turns the text of a program into instructions for the processor and refuses text that breaks the rules of the language. A **switch** is a list of `if`s over one value: one branch, called a **case**, for each possible value, and a **default** for the rest. To **release** a program means to hand out a new version of it. A **chargeback** is money that a bank takes back from a shop, for example because the card was stolen.

![Three phones on the left with Ansel's app, Halle's app and a third app, each knowing the numbers 1 to 5. In the middle a payment server that knows 1 to 6 and sends a 6 to all three. On the right a database and Rodrigo's report](./figures/system.svg)

*Figure 5: One list of statuses in six places. The payment server is Ondine, the apps are the leaflets, the database is the logbook. This year the server has learned the number 6.*

One payment, from left to right:

1. A customer pays 90.00 for a board with a card. The server stores the status `PAID`, number 2.
2. The bank finds out that the card was stolen and takes the money back.
3. The server stores the new status. Last year that was `REFUNDED`, number 4. Since this year it's `CHARGED_BACK`, number 6, because the shop has to answer the bank within a deadline.
4. The customer comes for the board, and the shop's app asks the server for the payment.
5. The app gets a number, looks into its own list and decides: hand out the board, or keep it.

## Reference payment
| Parameter | Value | Origin |
|---|---|---|
| Statuses of last year | 1 `CREATED`, 2 `PAID`, 3 `FAILED`, 4 `REFUNDED`, 5 `EXPIRED` | set |
| New this year | 6 `CHARGED_BACK`. Until then such payments were called `REFUNDED` | set |
| 0 | `UNSPECIFIED`: nobody has set the status | set |
| The example | payment 7001, 90.00, charged back | set |
| Shops | 1,000 with last year's app. A tenth of them never updates, of the others a tenth each day | set |
| Chargebacks | 5 a day in all shops together | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="en-04"></a>
## `EN-04` Enum Declaration
<!-- Enum Basics | A type out of names | What a list of names gives you that five numbers or five words don't -->
A leaflet with printed flags is safer than a note that says "look at the 3". An enum does the same for a program: it makes a type out of the list, and only what's on the list belongs to the type.

```python
from enum import Enum

class Status(Enum):
    CREATED = 1
    PAID = 2
    FAILED = 3
    REFUNDED = 4
    EXPIRED = 5
```

You could also write `status = 2` or `status = "paid"` everywhere. Three things get worse:

| | A bare number | A bare word | An enum |
|---|---|---|---|
| Typing error | `status = 22` is accepted | `"piad"` is accepted | `Status.PIAD` is refused |
| Mixing two lists | a payment's 2 equals a parcel's 2 | "failed" equals "failed" | `Status.PAID` isn't equal to anything of another list |
| Where the list is | in people's heads | spread over the program | in one place, and a tool can print it |

When it's refused depends on the language. Java and C++ refuse an unknown name while compiling, Python when the line runs. And the second row has an exception. Python also has `IntEnum`, an enum whose names behave like their numbers, and the old `enum` of C++ does the same. There a payment's `PAID` equals a parcel's 2 again, and the mix-up is back.

**Give each value its number yourself**, as above. If you leave it out, many languages count by position, and then the painter decides what 3 means.

Sources: [[11]](#r11)

<a id="en-05"></a>
## `EN-05` Switch & Exhaustiveness Checking
<!-- Enum Basics |  | How a compiler finds each place that forgot the new value, and what silences it -->
Ansel's thought has an exact form in code. Here is the rule in his app:

```python
def ansel(number):
    name = NAMES.get(number)
    if name == "CREATED":
        return "wait"
    if name in ("FAILED", "REFUNDED", "EXPIRED"):
        return "keep the board"
    else:                                       # what's left must be PAID
        return "HAND OUT the board"
```

The comment is the mistake. "What's left must be PAID" was true on the day it was written. It's a statement about the list, and the list changed.

A compiler can watch over this. In Java a `switch` that has to produce a value must cover every name of the enum. This function was written when the beach had three flags:

```java
    static String advice(Flag flag) {               // a switch that has to give a value: javac checks the list
        return switch (flag) {
            case GREEN, YELLOW -> "swim";
            case RED -> "stay out";
        };
    }
```

Somebody adds `PURPLE` to the enum, and the next compilation stops with `the switch expression does not cover all possible input values`. That's **exhaustiveness checking**: the compiler holds the cases against the list, and you get a complete list of the places that need a decision.

- **A `default` switches it off.** With `default -> "swim"` the function covers everything, today and forever, and nobody gets a message. So over your own enum write all cases and no `default`.
- **It only sees what's compiled together.** The apps of last year were compiled with last year's list. No compiler tells them anything. For values that come from outside you need both: all known cases, and an answer for the unknown.
- **Not each form is checked.** Java's older `switch`, the one that only does something and returns nothing, may leave out names without an error. [MR-13](#mr-13) shows what happens then.

Sources: [[10]](#r10)

<a id="en-06"></a>
## `EN-06` Ordinal, Number or Name
<!-- Enum Basics |  | Which of the three survives a new order, and which a new name -->
Rodrigo's September happens to databases. Something has to be written into the row, and there are three candidates: the **ordinal** (the position in the list, counted by the language), a number that you gave out yourself, or the name.

| Stored in the row | Somebody inserts a value in the middle | Somebody renames a value | Readable without the list |
|---|---|---|---|
| Ordinal | **old rows change their meaning** | nothing happens | no |
| Your own number | nothing happens | nothing happens | no |
| Name | nothing happens | old rows don't match any more | yes |

This is the logbook of the scene, counted by the program of [BY-19](#by-19). A year is written with one poster and read with one:

| Book | Read with the old poster | with the painter's poster | with purple at the end |
|---|---|---|---|
| last summer, written with the old poster | red 12 | **purple 12** | red 12 |
| this summer, written with the painter's poster | **red 8, and ten times a 4 that has no name** | purple 8, red 10 | **red 8, purple 10** |

Neither of the first two posters reads both books. The third reads last summer's, and this summer's only after 3 and 4 have changed places in it. If Ondine had used it from the start, this summer would read red 10 and purple 8.

The Java library says about its own `ordinal()`: "Most programmers will have no use for this method." [[8]](#r8) Still, you can get the ordinal without asking for it. Many Java programs leave the writing of rows to a library that follows the standard Jakarta Persistence. It stores the ordinal of an enum, unless the programmer says otherwise. [[15]](#r15) The line for that is `@Enumerated(EnumType.STRING)` above the field, and then the name is stored.

**When each loses.** Names are longer, and renaming one means changing every stored row and every reader. Own numbers need a list next to them whenever a person looks into the table. Both are fine. The ordinal is fine only as long as nothing leaves the running program. Messages between programs have the same choice. Protocol Buffers, a common format for them, sends the number. When it writes the same message as JSON, a text format, it puts the name there. [[27]](#r27) Then a new order harms nobody, but a new name is just as unknown to an old reader as a new number.

<a id="en-07"></a>
## `EN-07` Bit Flags & Lookup Tables
<!-- Enum Basics |  | Two lists that shouldn't be an enum: several at once, and one that the office edits -->
Ondine's cure had two flags on one pole, purple and red. An enum can't say that: a status is exactly one name. Two other tools fit where an enum doesn't.

**Several at once: bit flags.** Give the flags the numbers 1, 2, 4 and 8, each the double of the one before: green 1, yellow 2, red 4, purple 8. Then add up what's flying. Purple with red is 8 + 4 = 12. No other choice of flags gives 12. If you know the whole list, take away the largest number that fits, again and again: 12 − 8 = 4, that was purple, and 4 − 4 = 0, that was red. A program asks for each flag by itself. In the computer each of the four numbers is a switch of its own (a **bit**), and `12 & 4` looks only at the switch for red. So a reader that has never heard of the 8 still finds the red, and in an 8 alone it finds none. For "read, write, execute" that's the usual way, and [Bit Manipulation](../../../data-structures-algorithms/math-bits/bit-manipulation/README.md) has the operations. It's wrong for a payment, because "paid and expired" would suddenly be possible.

It also shows something about the scene. The danger (how rough is the sea?) and its reason (are there jellyfish?) are two questions. The town pressed both into one list. **If a new value only makes sense together with an old one, it's a second field and not a new value.**

**A list that grows without a programmer: a lookup table.** Currencies, countries, product groups. Ask who adds the next one:

| | Enum | Table in the database |
|---|---|---|
| Who adds a value | a programmer, with a release | the office, on a Tuesday |
| Does the code do something else for it? | yes, there's a branch per value | no, all are treated alike |
| More facts per value | awkward | columns: name, decimals, valid until |
| Checked by | the compiler | the database, which only accepts a currency that has a row in the table (a **foreign key**) |

If the code has `if currency == ...` in ten places, the facts belong into the table's columns. If a new row would need new code anyway, it was an enum.

<a id="ev-08"></a>
## `EV-08` Unknown Values
<!-- Evolution | When the list grows | Three ways to go on with a 6, and what each one costs -->
The 6 has arrived at an app that knows 1 to 5. The app has the same three ways as the guests on the beach:

| Way | On the beach | In the app | What it costs |
|---|---|---|---|
| **Else** | Ansel goes in | "not failed, not refunded, so paid": the board leaves | silent. Nobody notices until the board is missing |
| **Stop** | the family drives home | an error, and the app closes | loud, and larger than the cause: one odd payment hides all the others in the list |
| **Ask** | Halle walks to the hut | "status 6 isn't known here, please update", and the board stays | a person has to look |

The third is right for most programs, under three conditions:

1. **The safe side is decided per action.** Keeping a board is safe. For a program that opens the emergency exit, "keep it closed" isn't.
2. **Allow by name, refuse the rest.** `if PAID: hand out`, and everything else doesn't. Ansel's rule was the other way round: it named what's forbidden and allowed the rest.
3. **Keep the number.** An app that turns 6 into "unknown" and later saves the payment writes "unknown" over a 6. [Exercise 2](#by-20) does that.

When is stopping right? When the next step can't be undone and nobody is there to ask, for example in a nightly run that pays out money. Then stop this one payment, put it aside and go on with the others.

**A number is never used twice.** If `EXPIRED` is given up one day, old rows and old apps still have the 5. Whoever finds it "free" a year later does what the painter did. So keep the dead name in the list with a note, or write its number down as taken. Protocol Buffers has the word `reserved` for that, and its compiler then refuses the number: [Field Numbers & the Wire Format](../../../apis-backend/binary-contracts/field-numbers-the-wire-format/README.md#ev-11). [Exercise 1](#by-20) checks it.

**Leave room from the first day.** The guide for Protocol Buffers wants the first value of each enum to be a 0 with the ending `_UNSPECIFIED` or `_UNKNOWN`, different from every real value. [[5]](#r5) The reason: when a message says nothing about the status, the reader gets the first name of the list. If that were `CREATED`, a forgotten status would look like a real one.

<a id="ev-09"></a>
## `EV-09` Enum Value Rollout
<!-- Evolution |  | Who learns the 6 first, and what the apps get that never learn it -->
On which day does the town raise the first purple flag? Not before the leaflets are printed. Between programs it's the same question: there's an old and a new writer, an old and a new reader, and for a while all four meet.

| Payment 7001, charged back | Old reader: else | Old reader: stops | Old reader: asks | New reader |
|---|---|---|---|---|
| **Old writer**, sends 4 | keeps the board | keeps the board | keeps the board | keeps the board |
| **New writer**, sends 6 | **hands it out** | **closes** | asks | keeps the board |

Only one row hurts, and only with old readers. So the reader comes first, the writer last:

```mermaid
flowchart LR
    A["1. database and<br/>report learn the 6"] --> B["2. every server can<br/>read 6, none writes it"]
    B --> C["3. servers store 6,<br/>still send 4"]
    C --> D["4. apps that say<br/>'I know 6' get it"]
    D --> E["5. no old app left:<br/>the 4 ends"]
```
*Figure 6: Everybody who may meet the value learns it first. The 4 for the old apps, from step 3 to step 5, is Ondine's second flag: who has the old list gets the old signal.*

**Step 2 prepares both halves of step 3.** Its version of the server understands a 6 in the database, and it already turns a 6 into a 4 for the apps. It has to, because in step 3 one server stores the first 6 while its neighbor may still run without the change, and the neighbor reads the same row.

**Step 3 is the point of no return.** From the first stored 6 on, last year's server program must not run again, because it would be an old reader of its own database. The only way back is to turn each stored 6 into a 4 first. So wait with step 3 until step 2 has run on all servers for some days and nobody wants to go back behind it. Steps 4 and 5 can be taken back at any time.

**Why waiting isn't enough.** Your own servers all have the new version after an hour. Apps on other people's phones don't. With the values of the reference table the program of [BY-19](#by-19) counts the boards that leave on charged-back payments in 90 days, if all shops have Ansel's app:

| Plan | Boards |
|---|---:|
| The server sends 6 from day 0 | 90 |
| It waits 30 days, then sends 6 to all | 32 |
| After 30 days it sends 6, but old apps still get 4 | 0 |

By hand, for the second row: after 30 days nearly only the tenth is left that never updates. 60 days × 5 chargebacks × 10 % = 30 boards, and about 2 more from the shops that are still about to update.

**What the 4 costs.** The server has to know which app is asking. The app can send its own version number along with each question, and the server compares: older than 8.0, the first version with the 6 on its list, so it gets a 4. Old apps show "refunded", which was true enough last year. And an old app may never write a status back, or its 4 would replace the stored 6. If no old value is safe for all readers, this way is closed. Which one is safe depends on what the readers do with it: [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md#ct-12) plays that with six programs. The general order of such changes is in [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md).

The table says that the number 6 travels. What does it look like on its way, and what do a processor, a Java program and a database make of a number without a name?

# Level 3: Under the hood
The 6 on its way, byte by byte. Then what C++, Java, Python and Node make of a number without a name, what a compiler turns a `switch` into, how PostgreSQL adds a value, and three real lists that grew.

**Words of this level.** A **byte** is a number from 0 to 255, written here in **hexadecimal**, two characters from 0 to 9 and a to f, so `3e` is 3 × 16 + 14 = 62. **Machine code** is the program as the processor reads it. **Undefined behavior**: the C++ standard doesn't say what happens, so a compiler may assume that it never does. A **transaction** is a group of database commands that count all together or not at all, and **commit** is its end. The **kernel** is the innermost part of an operating system. An **SDK** is a ready-made library that a company offers for use inside other people's apps.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Way between app and server | 40 ms in each direction | set |
| Work of the server, work of the app | 1 ms each | set |
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Programs | Apple clang 21, Java 26, Python 3.9 and 3.15, Node 26, PostgreSQL 17 | the computer used |
| Not run here | Swift, Rust, the Linux kernel: told from their documents and source code | |

<a id="uv-10"></a>
## `UV-10` Unknown Value in Slow Motion
<!-- Unknown Values | From the wire to the decision | One 6 and three apps from last year, in 82 milliseconds -->
This is the first purple morning once more, with bytes. The customer of payment 7001 stands at the counter. We play the moment with three apps side by side: Ansel's, Halle's and a third one that behaves like the father.

![An animation in seven steps. Three apps ask the payment server for payment 7001. It answers with the bytes 08 d9 36 10 06. Ansel's app says hand out the board, Halle's app says ask the office, the third app closes](./figures/film.svg)

*Figure 7: All three get the same five bytes at the same time. What happens afterwards was decided a year ago, when the apps were written. Times set, printed by film.py.*

| Step | Time | What happens | On the beach |
|---:|---:|---|---|
| 1 | 0 ms | the apps ask for payment 7001 | the guests look up at the pole |
| 2 | 40 ms | the question is at the server | |
| 3 | 41 ms | the server answers `08 d9 36 10 06` | Ondine raises purple |
| 4 | 81 ms | the answer is there. No list has a 6 | purple isn't on the leaflet |
| 5 | 82 ms | Ansel's app: hand out the board | "It isn't red" |
| 6 | 82 ms | Halle's app: ask the office | "I'll ask" |
| 7 | 82 ms | the third app closes | the family drives home |

The five bytes are a message of Protocol Buffers: `08` announces field 1, a number, `d9 36` is 7001, `10` announces field 2, a number, and `06` is the status. The name `CHARGED_BACK` isn't in there. How such bytes are built is told in [Field Numbers & the Wire Format](../../../apis-backend/binary-contracts/field-numbers-the-wire-format/README.md).

What the library then hands to the app depends on the kind of enum. [[4]](#r4) An **open** enum (the rule in the version proto3) puts the 6 into the field, and the app can see it. A **closed** enum (proto2) puts it aside among the unknown fields and says that the field isn't set. Then the app reads the default value, the first name on the list, and the 6 has become invisible at the moment when somebody should have asked. The documentation adds that many of the language libraries don't follow this rule exactly.

<a id="mr-11"></a>
## `MR-11` Enum Size
<!-- Machine Representation | A number, a pointer, a row | Where the 6 is in C++, Java, a message and a database -->
Ondine writes one digit. A computer needs at least one byte for it, and often takes four.

```text
$ python3 bytes.py
enum Flag                    4 bytes
enum class Wide              4 bytes
enum class Status : uint8_t  1 byte
a payment in C++             59 1b 00 00 00 00 00 00  28 23 00 00  06  + 3 empty bytes
the field status in Java     4 bytes: two payments point to the same object
the object CHARGED_BACK      ordinal at byte 12, hash at byte 16, name at byte 20, ordinal is 6
the message, 5 bytes         08 d9 36 10 06
```

![Three rows of bytes for payment 7001. In C++ the status is byte 12 of 16. In the message it's the last of five bytes. In PostgreSQL it's four bytes, 3e 40 00 00](./figures/bytes.svg)

*Figure 8: The same status in three places. In C++ and in the message you can see the 6. PostgreSQL stores the number of a row in its own list of names. Bytes printed by bytes.py and pg.py.*

- **C++**: 4 bytes with this compiler unless you say otherwise. With `: uint8_t` it's one, and here even that saves nothing: `id` (8), `cents` (4) and `status` (1) make 13 bytes, and 3 empty ones follow, so that the next payment starts at a multiple of 8. [Classes & Objects](../classes-objects/README.md#ml-14) explains the padding.
- **Java**: the field holds a reference of 4 bytes, and all payments with the same status point to the same object. That object exists once for the whole program: 12 bytes of header, then `ordinal`, `hash` and `name` with 4 bytes each, 24 in all. The first name in this Java enum is `UNSPECIFIED`, so the ordinal of `CHARGED_BACK` is 6 as well. That's luck of the order, not a rule.
- **PostgreSQL**: always 4 bytes, however long the name is. [[1]](#r1) [MR-15](#mr-15) looks at them.
- **Rust** can store "no value" for free. `Option<&T>` (a reference, or nothing) is as large as the reference itself, because a reference is never 0, and that free number means "nothing". [[25]](#r25)

<a id="mr-12"></a>
## `MR-12` Out-of-Range Values
<!-- Machine Representation |  | Which languages let a 7 into a type with six names -->
The type says "one of these six". Does the language keep the promise when the number comes from outside?

`Status` has the names 1 to 6 as above, in Python as an ordinary `Enum`. `Color` is an `IntEnum` with `RED = 3`, and `Flag` is C++'s old kind, `enum Flag { GREEN = 1, YELLOW, RED }`. The answers are those of [borders.py](./borders.py), here with a 6 that isn't on the list of Python and Node:

| Language | What the program does | What comes back |
|---|---|---|
| C++ | 7 or 200 into a `Status` | accepted, a status without a name |
| C++ | 262 into a `Status` | accepted, it's now 6, `CHARGED_BACK` |
| C++ | 4 into a `Flag`, computed while compiling | refused: "outside the valid range of values [0, 3]" |
| Python 3.9 and 3.15 | `Status(6)` | `ValueError: 6 is not a valid Status` |
| Python 3.9 and 3.15 | `Status.PAID == 2`, `Color.RED == 3` | `False`, `True` |
| Python | `6 in Status` | 3.9: `TypeError`, 3.15: `False` |
| Python | `str(Color.RED)` | 3.9: `Color.RED`, 3.15: `3` |
| Node 26 | `Status.CHARGED_BACK`, a name that's missing | `undefined` |

- **C++ doesn't look.** `static_cast<Status>(7)` is a legal value of a type with six names, because an enum with a given size may hold each number of that size. [[6]](#r6) And look at 262: it's cut to one byte before it becomes a status, 262 − 256 = 6, and a broken number turns into a charged-back payment. Check the number before the cast.
- **The old `enum` without a size is worse.** `Flag` with the names 1 to 3 has the values 0 to 3, all that fits into the same 2 bits. A 4 is undefined behavior. [[7]](#r7) Clang says so if it has to compute the value while compiling. For a number that comes from a file it says nothing.
- **Java has no cast** from a number to an enum. `values()[n]` picks by position, so it isn't for numbers that were stored or sent. Give each name its own number in a field, and look it up in a table that has an answer for a missing one. `valueOf("PAID")` goes from the name, and stops with an exception if there's none.
- **Python stops** at `Status(6)`. The question `6 in Status` changed: up to 3.11 it raised an error, since 3.12 it gives `False`. [[11]](#r11) The text of an `IntEnum` changed as well, from `Color.RED` to `3`, so don't write `str()` of one into a file.
- **JavaScript** has no enum. A frozen object is the usual stand-in, and a missing name is `undefined`, which goes on quietly through the program.

**A missing `default` in C++ can invent an answer.** `fee` gives each status a fee in cents. Its `switch` has a line for each of the six names, such as `case Status::CREATED: return 11;`, and at the end `default: return -1;`. `fee_all` is the same without that last line ([status.cpp](./status.cpp)). This is what clang makes of them with `-O2`, a usual setting for finished programs:

```text
$ python3 jump.py code
fee      sub cmp b.hi and adrp add ldr ret | for any other number: mov w0, #-0x1; ret
fee_all  sub cmp b.hi and adrp add ldr ret | for any other number: mov w0, #0xb; ret
act and act_if are the same, instruction by instruction: True
compares in act: 7  jumps through a table: 0
jump table from 10 cases on arm64, from 4 on x86-64
```

`fee` answers −1 for a number without a name. `fee_all` answers `0xb` = 11 for it, the fee of `CREATED`. A 7 is still a legal `Status`. But for a 7 the function reaches its closing brace without a `return`, and that's undefined behavior. So clang may assume that it never happens, and lets the 7 share a case that it had anyway. Without optimization (`-O0`) the same function returns whatever happened to lie in its place in memory. This clang gives no warning for it, not even with `-Wall -Wextra`. **So for numbers from outside: check them where they come in, and put a `return` behind the switch.** A compiler still tells you about a missing name if there's no `default`.

<a id="mr-13"></a>
## `MR-13` Old Class, New List
<!-- Machine Representation |  | What a compiled Java program does when PURPLE appears in a library -->
A large Java program consists of parts that are compiled at different times. Here `Beach` was compiled when the enum had three names. Then only the enum is replaced by the painter's version, `GREEN, YELLOW, PURPLE, RED`. Java counts from 0, so the 3 of the poster is a 2 here.

| `Beach`, compiled with the old list, runs with | the old enum | the painter's enum |
|---|---|---|
| the 2 in last year's file | `RED` | **`PURPLE`** |
| `RED`: its position | 2 | 3 |
| `RED`: both kinds of `switch` | stay out | stay out |
| the name `PURPLE` | stops: `IllegalArgumentException` | found, position 2 |
| `PURPLE`: the older `switch` | | **does nothing** |
| `PURPLE`: the `switch` that returns a value | | stops: `MatchException` |

*Printed by [oldclass.py](./oldclass.py) with Java 26.*

Four things happen, and each belongs to one of the three ways:

1. **`RED` still works, although its position moved from 2 to 3.** When the class is loaded, Java builds a small table from the names to its cases, so the code follows the name. The language guarantees it: adding or reordering names doesn't break compiled programs. [[9]](#r9)
2. **The 2 in last year's file has become `PURPLE`.** The guarantee covers code, not data. That's Rodrigo's logbook.
3. **The older `switch` does nothing with `PURPLE`**, without a word. It's "else" with an empty branch.
4. **The `switch` that returns a value throws a `MatchException`.** The compiler had checked that all names were covered, so it added a last branch for the day on which that's no longer true. [[10]](#r10)

Only a new compilation of `Beach` with the new list names the line that needs a decision, with the message from [EN-05](#en-05). That's why a library that adds a name to a public enum announces it like any other change that can stop its users.

<a id="mr-14"></a>
## `MR-14` Jump Tables
<!-- Machine Representation |  | What clang makes of 4 to 64 cases, and what really costs time -->
How does a processor find the right case? You could ask down the list like Ansel with his leaflet: green? yellow? red? Or you count: the third line, go there. The second is a **jump table**, a list of addresses with the enum's number as its index.

People choose `switch` over `if` for this reason, and that's no reason. The output above shows that clang turns both into the same instructions. For six statuses it's neither a list nor a table, but a small **tree of compares**: is it larger than 3? If so, is it 4, 5 or 6, and if not, is it 1, 2 or 3? On this processor clang builds a table from 10 cases on, on x86-64 from 4. Both limits stand in the source code of the compiler's core. [[16]](#r16)[[17]](#r17) If each case only gives a number, as in `fee`, there's no jump at all: clang puts the results into a table and reads one of them.

To compare the three, `jump.c` forces clang to build each of them for 4 to 64 cases. Each case adds another number, and all three give the same sum.

```text
$ python3 jump.py time
ns per choice      random order          repeating order 0, 1, 2 ...
cases   table   tree  chain          table   tree  chain
    4    7.69   7.54   6.38           1.63   1.53   1.12
    8    8.81  10.57   7.66           1.84   1.99   2.09
   16    9.35  13.46   8.90           1.94   2.43   3.81
   32    9.59  16.30  11.78           1.99   2.76   7.11
   64    9.71  19.02  18.19           2.02   3.04  13.67
```

![A graph with four lines over the number of cases. In random order the chain rises from about 6 to 18 nanoseconds and the tree from 8 to 19, while the jump table stays between 8 and 10. The jump table with an order that is easy to guess stays near 2](./figures/jump.svg)

*Figure 9: The three upper lines get their values in random order. Up to 32 cases table and chain are close, at 64 the table needs about half the time. The lowest line is the same jump table with the values 0, 1, 2 and so on. Measured by jump.py.*

- **The same code can take more than four times as long, only because of the order of the values.** The table with the same four cases needs 7.69 ns in random order and 1.63 ns in an order that repeats. Nothing else was changed. A processor starts with the next instructions before it knows which case it is. An order that repeats can be learned, a random one can't, and a wrong guess throws the started work away.
- **The table wins with many cases**: at 64 it takes 9.71 ns against 18.19 for the chain. Up to 32 cases the gap between the two is under a third in random order, which we call a tie.
- **From 8 to 32 cases the tree loses to the chain in random order**, although it asks fewer questions. Each doubling of the cases adds one question to the tree. That costs about 3 ns in random order and less than half a nanosecond in the repeating one, with the same instructions. So the extra time belongs to the order and not to the number of compares. That fits wrong guesses: the chain hears "no" again and again until the one "yes", and for the tree each level is a new toss of a coin. The wrong guesses themselves weren't counted here.
- **For a payment it doesn't matter.** Ten nanoseconds are 1 part in 8 million of the 82 milliseconds in Figure 7. Write the form in which the compiler checks the names.

<a id="mr-15"></a>
## `MR-15` PostgreSQL Enums & ALTER TYPE
<!-- Machine Representation |  | Why a migration fails at its second line, and what the 4 bytes in the row are -->
In a database the list is part of the table's definition, so the database refuses a wrong name. In return it has to learn a new name before anybody uses it. Tools that change tables for you can hide a trap here. Django, a framework for Python, runs all changes of one file in a single transaction on PostgreSQL, unless you tell it otherwise. [[28]](#r28) Then the new name and the first row that uses it stand in the same transaction:

```text
$ python3 pg.py add
BEGIN;
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
ERROR:  unsafe use of new value "charged_back" of enum type payment_status at character 29
ROLLBACK;
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
UPDATE payment SET status = 'chargedback' WHERE id = 7001;
ERROR:  invalid input value for enum payment_status: "chargedback" at character 29
ALTER TYPE payment_status DROP VALUE 'expired';
ERROR:  dropping an enum value is not implemented at character 27
```

- **The new value can't be used in the transaction that adds it.** The manual says it in one sentence, [[2]](#r2) and before version 12 the command wasn't even allowed inside a transaction block, unless the type was created in the same one. [[26]](#r26) The cure is two files: the first only adds the value, the second uses it.
- **A value can't be taken away**, nor can the order be changed, except by building a new type. [[1]](#r1) So the way back after a failed release is to leave the value where it is, unused.
- **Unknown names are refused** when they're written. The database is a reader that stops, but only this one command fails.

**What's in the row?** Not the name, and not the position either:

```text
$ python3 pg.py bytes
ALTER TYPE payment_status ADD VALUE 'charged_back';
UPDATE payment SET status = 'charged_back' WHERE id = 7001;
SELECT oid, to_hex(oid::int) AS hex, enumlabel FROM pg_enum WHERE enumlabel IN ('paid', 'charged_back') ORDER BY enumsortorder;
  oid  | hex  |  enumlabel
-------+------+--------------
 16434 | 4032 | paid
 16446 | 403e | charged_back
SELECT lp AS place, t_data AS bytes_of_the_row FROM heap_page_items(get_raw_page('payment', 0)) ORDER BY lp;
 place |  bytes_of_the_row
-------+--------------------
     1 | \x591b000032400000
     2 | \x5a1b000036400000
     3 | \x591b00003e400000
ALTER TYPE payment_status RENAME VALUE 'charged_back' TO 'disputed';
SELECT status, pg_column_size(status) AS bytes, t_data AS bytes_of_the_row FROM payment, heap_page_items(get_raw_page('payment', 0)) WHERE id = 7001 AND lp = 3;
  status  | bytes |  bytes_of_the_row
----------+-------+--------------------
 disputed |     4 | \x591b00003e400000
```

Each row starts with the payment, `591b0000` = 7001 with the smallest byte first. The other four bytes are a number that PostgreSQL gave out when the value was created, its **OID**. Place 1 is the old version of the row with `32400000`, which is `4032` = 16434, `paid`. Place 3 is the new version with `3e400000`, `403e` = 16446. The names stand once, in the system table `pg_enum`. After the `RENAME` the row still has the same bytes, and everybody reads `disputed`. No row was touched, so for a large table that's quick. For the programs that compare with the text `'charged_back'` it's a new name all the same.

**And the painter's wish?** PostgreSQL can put a value in the middle without harm, because the order is stored in a column of its own:

```text
$ python3 pg.py order
ALTER TYPE payment_status ADD VALUE 'charged_back' AFTER 'refunded';
SELECT enumlabel, enumsortorder, oid, oid::int % 2 AS odd FROM pg_enum ORDER BY enumsortorder;
  enumlabel   | enumsortorder |  oid  | odd
--------------+---------------+-------+-----
 created      |             1 | 16432 |   0
 paid         |             2 | 16434 |   0
 failed       |             3 | 16436 |   0
 refunded     |             4 | 16438 |   0
 charged_back |           4.5 | 16447 |   1
 expired      |             5 | 16440 |   0
```

`charged_back` got the place 4.5, so it's sorted before `expired`. The even OIDs go up in the same order as the values, so two even ones can be compared directly. The new one is odd, which means "look up the order first". [[3]](#r3) Such comparisons are sometimes slower. [[2]](#r2) That's how a list looks in which number and position are two different things.

<a id="rc-16"></a>
## `RC-16` Open vSwitch & the Kernel, 2022
<!-- Real Cases | It happened | Two projects gave the number 29 to two different things -->
Open vSwitch is a network switch made of software. One part runs inside the Linux kernel, the other is an ordinary program, and they tell each other about network packets in small messages. Each entry of a message has a type, and the types are an enum. The kernel's file with the list is the poster. The program had its own copy of it.

**What people saw.** With the kernel that was then under development, the program threw away the whole message for each IPv6 packet as malformed. In the words of the repair: "IPv6 support is fully broken." [[18]](#r18) No finished version of the kernel had the fault: 5.17 doesn't have the new type yet, and 5.18 came with the repair. [[21]](#r21)

**What happened inside.** Some years before, the program's authors had needed two types only for themselves. They wrote them at the end of their copy, where the next free numbers were. [[20]](#r20) The kernel knew nothing about it. In February 2022 it got a new type of its own, with 29, the next number after those that programs outside could see. (Inside the kernel 29 had belonged to a private type, which moved up to 30.) [[19]](#r19)

![Two lists side by side. In the kernel's list 28 is NSH, 29 is IPV6_EXTHDRS and 30 belongs to the kernel alone. In the copy of Open vSwitch 28 is NSH, 29 is PACKET_TYPE and 30 is ND_EXTENSIONS. An arrow with the text sends 29 connects the two 29s](./figures/openvswitch.svg)

*Figure 10: Both sides put the new name behind the last one that both could see. The rule "add at the end" was missing its other half: only one hand may write on the poster. Numbers counted from the two header files.*

**The cause** is one line, `OVS_KEY_ATTR_IPV6_EXTHDRS`, at a place that somebody else had already used. The program read a 29, looked it up in its own list, and expected the contents of a packet type.

**What was changed.** The kernel gave way, although its list wasn't at fault: the program's two types got 29 and 30 in the kernel's file as well, and the new one moved to 32. A comment in the file says that "User space decided to squat on types 29 and 30", and warns that no type may be added on one side only. [[18]](#r18) The repair was accepted two weeks after the type. That's the good part of the story: somebody tried the new list with an old reader before it was released.

On the beach: the town and the hotel each painted a fourth flag, and both called it 4.

<a id="rc-17"></a>
## `RC-17` Facebook's SDK, May 6, 2020
<!-- Real Cases |  | A reader that stops everything, inside apps that had no part in the change -->
This case isn't about a new name. A **type** changed: where a small dictionary had always been, there was suddenly a yes or no. It stands here because it shows the father's way at its largest: a reader that meets something it doesn't know, and stops everything.

**What people saw.** On a Wednesday afternoon in California apps closed right after they were opened, among them Spotify, TikTok, Pinterest and Tinder. [[22]](#r22)

**What happened inside, according to other developers.** The apps contained Facebook's SDK, which asks Facebook's server for settings. One developer saw the value `{"is_health_app":false}` among them and wrote that it "is expected to be a dictionary, not a BOOL". [[23]](#r23) The library went through all names and looked into each value without asking what it was: `restrictiveParams[eventName][@"is_deprecated_event"]`. [[24]](#r24) A `false` can't be looked into, and the program ended.

What was changed, the times of that evening, and what Facebook said are in [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md#rc-30). For this page one thing counts: the readers were on other people's phones, so only the writer could end it that evening.

On the beach: instead of a flag there's a lantern on the pole, and at every beach at once the families drive home.

<a id="rc-18"></a>
## `RC-18` Swift's @unknown default
<!-- Real Cases |  | A language that asks today what you'll do with tomorrow's name -->
**The problem.** Apple's systems grow every year, and apps from last year go on running on them. For iOS 10 the kinds of keyboard got a new name, for example. The authors of the proposal SE-0192 looked through one library of macOS and found that of about 60 enums only 6 were clearly meant to be complete for all time. [[12]](#r12) For a handful more they weren't sure. So in that one library most lists are like the flags: they can grow.

**The decision**, in Swift 5.0. An enum from Apple's libraries is either **frozen**, a promise that nothing will ever be added, or it isn't. If it isn't, a `switch` over it should have a branch for the future:

```swift
switch flag {
case .green, .yellow: swim()
case .red: stayOut()
@unknown default: stayOutAndAsk()
}
```

The word `@unknown` is the clever part. A plain `default` silences the compiler, as [EN-05](#en-05) showed. An `@unknown default` takes new names while the program runs, and still gives a warning when a name is missing that's already known. So you get both: an answer today, and a reminder at the next compilation.

**What happens without it.** With a plain `default` the app goes on, but nobody is reminded. With no branch for the rest at all, Swift 5 only warns, and the app ends by itself if a new name really arrives. The proposal had planned an error, and its authors found that "a little too aggressive". [[12]](#r12) In the source of the compiler, version 6.2.3, the same message is a warning only up to the language mode Swift 6, where it becomes an error. [[14]](#r14) Since Swift 6.2.3 other authors can mark their own public enums as growing, with `@nonexhaustive`. [[13]](#r13) None of this was run for this page.

On the beach: the printer refuses to print a leaflet without the line "any other flag".

# Build your own
You write the app of last year, send it a 6 and watch it go wrong in two ways. Then you give it Halle's answer.

<a id="by-19"></a>
## `BY-19` Last Year's App in Five Steps
<!-- Build Your Own | Python, no libraries | From a dictionary with else to a rollout that loses no board -->
You need Python 3.9 or newer and an empty folder. Save each step there under the name that stands in the line with the `$`, so `step1.py`, `step2.py` and so on, and run it from the same folder. Later steps import earlier ones.

**Step 1: the list and Ansel's rule.** The list is a dictionary, Python's table of pairs: `NAMES.get(2)` looks up the 2 and gives `"PAID"`, and for a number that isn't there it gives `None`. The `else` takes what's left.

```python
# Step 1: the list is a dictionary, and the shop's rule ends with else.
NAMES = {1: "CREATED", 2: "PAID", 3: "FAILED", 4: "REFUNDED", 5: "EXPIRED"}      # last year's list

def ansel(number):
    name = NAMES.get(number)
    if name == "CREATED":
        return "wait"
    if name in ("FAILED", "REFUNDED", "EXPIRED"):
        return "keep the board"
    else:                                       # what's left must be PAID
        return "HAND OUT the board"

if __name__ == "__main__":
    for number in (2, 4, 6):
        print(number, NAMES.get(number), "->", ansel(number))
```

```text
$ python3 step1.py
2 PAID -> HAND OUT the board
4 REFUNDED -> keep the board
6 None -> HAND OUT the board
```

The last line is the board that leaves for a payment that the bank took back.

**Step 2: a real enum.** Now an unknown number can't slip through. It stops everything instead.

```python
# Step 2: the list becomes a type. A number without a name stops the program.
from enum import Enum

class Status(Enum):
    CREATED = 1
    PAID = 2
    FAILED = 3
    REFUNDED = 4
    EXPIRED = 5

def strict(number):
    return "HAND OUT the board" if Status(number) is Status.PAID else "keep the board"

if __name__ == "__main__":
    today = {7001: 6, 7002: 2, 7003: 4}         # payment: number of its status
    try:
        for payment, advice in [(p, strict(n)) for p, n in today.items()]:
            print(payment, advice)
    except ValueError as error:
        print("the app closes:", error)
        print("payments shown: 0 of", len(today))
```

```text
$ python3 step2.py
the app closes: 6 is not a valid Status
payments shown: 0 of 3
```

Payments 7002 and 7003 were fine, and nobody sees them. The list is built completely before the first line is printed, like a screen that an app draws in one go.

**Step 3: Halle's answer.** `read` never fails. It gives the name if there is one, and always the number.

```python
# Step 3: a reader that says "I don't know this one", and keeps the number.
from step2 import Status

def read(number):
    try:
        return Status(number), number
    except ValueError:
        return None, number                     # no name, but the number isn't lost

def halle(number):
    status, number = read(number)
    if status is Status.PAID:
        return "HAND OUT the board"
    if status is None:
        return f"ASK the office (status {number}, please update)"
    return "wait" if status is Status.CREATED else "keep the board"

if __name__ == "__main__":
    for payment, number in {7001: 6, 7002: 2, 7003: 4}.items():
        print(payment, halle(number))
```

```text
$ python3 step3.py
7001 ASK the office (status 6, please update)
7002 HAND OUT the board
7003 keep the board
```

**Step 4: two writers, two readers, three ways.** Twelve combinations, one per cell, and only the three of the third row have an unknown number in them.

```python
# Step 4: old and new writer, old and new reader, three ways to go on. The bank has taken back the money of payment 7001.
from step1 import NAMES, ansel
from step2 import strict
from step3 import halle

def guarded(number):
    try:
        return strict(number)
    except ValueError:
        return "CRASH"

def new_reader(old):                            # this year's app: it knows 6, everything else is as before
    return lambda number: "keep the board" if number == 6 else old(number)

WRITER = {"old": 4, "new": 6}                   # last year's server calls it REFUNDED, this year's CHARGED_BACK
READER = {"else": ansel, "stops": guarded, "asks": halle}

if __name__ == "__main__":
    print(" " * 32 + "".join(f"{way:20}" for way in READER).rstrip())
    for writer, number in WRITER.items():
        for age in ("old", "new"):
            apps = [reader if age == "old" else new_reader(reader) for reader in READER.values()]
            print(f"{writer} writer sends {number}, {age} reader  " + "".join(f"{app(number):20}" for app in apps).rstrip())
```

```text
$ python3 step4.py
                                else                stops               asks
old writer sends 4, old reader  keep the board      keep the board      keep the board
old writer sends 4, new reader  keep the board      keep the board      keep the board
new writer sends 6, old reader  HAND OUT the board  CRASH               ASK the office (status 6, please update)
new writer sends 6, new reader  keep the board      keep the board      keep the board
```

The third row is the one to look at. The others are calm. That's the reason for the order "readers first": it goes from the first row through the second to the fourth, and never touches the third.

**Step 5: the logbook.** The same numbers under three posters.

```python
# Step 5: the logbook. The same numbers, read with three posters.
from collections import Counter
OLD = {1: "green", 2: "yellow", 3: "red"}
PAINTED = {1: "green", 2: "yellow", 3: "purple", 4: "red"}      # the painter's new poster: purple in the middle
APPENDED = {1: "green", 2: "yellow", 3: "red", 4: "purple"}     # the same flag at the end

def days(poster, flown):                        # what the lifeguard writes down
    number = {color: n for n, color in poster.items()}
    return [number[color] for color, count in flown.items() for _ in range(count)]

def season(poster, book):                       # what somebody reads later
    return ", ".join(f"{poster.get(n, f'{n} = ?')} {count}" for n, count in sorted(Counter(book).items()))

LAST = {"green": 52, "yellow": 28, "red": 12}
THIS = {"green": 47, "yellow": 27, "purple": 8, "red": 10}

if __name__ == "__main__":
    assert sum(LAST.values()) == sum(THIS.values()) == 30 + 31 + 31
    last, painted, appended = days(OLD, LAST), days(PAINTED, THIS), days(APPENDED, THIS)
    print("last summer, old poster      ", season(OLD, last))
    print("last summer, painted poster  ", season(PAINTED, last))
    print("this summer, painted poster  ", season(PAINTED, painted))
    print("this summer, old poster      ", season(OLD, painted))
    print("last summer, purple at end   ", season(APPENDED, last))
    print("painted book, purple at end  ", season(APPENDED, painted))
    print("written with purple at end   ", season(APPENDED, appended))
```

```text
$ python3 step5.py
last summer, old poster       green 52, yellow 28, red 12
last summer, painted poster   green 52, yellow 28, purple 12
this summer, painted poster   green 47, yellow 27, purple 8, red 10
this summer, old poster       green 47, yellow 27, red 8, 4 = ? 10
last summer, purple at end    green 52, yellow 28, red 12
painted book, purple at end   green 47, yellow 27, red 8, purple 10
written with purple at end    green 47, yellow 27, red 10, purple 8
```

The last line is the summer as it would have been written with purple at the end from the first day.

**Break it: the wrong order.** 1,000 shops with Ansel's app, and a server that doesn't wait.

```python
# Break it: 1,000 shops with Ansel's app, 5 charged-back payments a day. How many boards leave in 90 days?
from step1 import ansel
NEVER, PER_DAY, DAYS = 0.10, 5, 90              # a tenth of the shops never updates, of the others a tenth each day

def old_share(day):
    return NEVER + (1 - NEVER) * 0.9 ** day

def boards(start, for_old_apps):                # from day `start` on, old apps get this number for such a payment
    lost = ansel(for_old_apps).startswith("HAND OUT")
    return sum(PER_DAY * old_share(day) * lost for day in range(start, DAYS))

if __name__ == "__main__":
    assert abs(boards(0, 6) - (0.5 * 90 + 4.5 * (1 - 0.9 ** 90) / 0.1)) < 1e-9
    print(f"old apps on day 0: {old_share(0):.0%}, on day 30: {old_share(30):.0%}, on day 90: {old_share(90):.0%}")
    print(f"the server sends 6 from day 0           {boards(0, 6):3.0f} boards")
    print(f"the server sends 6 from day 30          {boards(30, 6):3.0f} boards")
    print(f"from day 30, but old apps still get 4   {boards(30, 4):3.0f} boards")
```

```text
$ python3 order.py
old apps on day 0: 100%, on day 30: 14%, on day 90: 10%
the server sends 6 from day 0            90 boards
the server sends 6 from day 30           32 boards
from day 30, but old apps still get 4     0 boards
```

The first plan loses the most, and it's the one that needs no work: somebody adds a value and releases the server. The last one loses nothing, because Ansel's rule keeps the board at a 4. It holds only as long as the server really knows the version of each app. What the count leaves out: before day 30 the shops see "refunded" and may miss the bank's deadline.

<a id="by-20"></a>
## `BY-20` Exercises
<!-- Build Your Own |  | A check for posters, a careless relay, and Ansel's rule turned around -->
**1. Easy.** Write `check(old, new)` for two posters. It names each number whose meaning changed, and lists the new ones otherwise. Then let it know the numbers that were given up in earlier years, so that nobody uses them again.

<details><summary>Answer</summary>

```python
def check(old, new, retired=()):                # retired: every number that was ever taken off the list
    problems = [f"{n} was {name}, now {new.get(n, 'gone')}" for n, name in old.items() if new.get(n, name) != name]
    problems += [f"{n} was used before, now {new[n]}" for n in new if n in retired]
    problems += [f"{n} {name} is gone, but not retired" for n, name in old.items() if n not in new and n not in retired]
    return problems or ["ok, new: " + ", ".join(f"{n} {new[n]}" for n in new if n not in old)]
```

```text
$ python3 ex1.py
painted              ['3 was red, now purple']
appended             ['ok, new: 4 purple']
shorter              ['2 yellow is gone, but not retired']
reused               ['ok, new: 2 purple']
reused, retired {2}  ['2 was used before, now purple']
```

"Shorter" is a poster on which yellow is given up. "Reused" is the one after it, where somebody found the 2 free and gave it to purple. The posters and the calls stand in [ex1.py](./build/ex1.py).

Such a check belongs into the tests of a project: the old list is the one of the last release. The fourth line shows why that isn't enough: compared with last year, the 2 looks new. Only the list of retired numbers, in the fifth line, knows better. A renamed value is refused too. That's right for names in stored rows and too strict for numbers, so decide which of the two you store.

</details>

**2. Medium.** A program in the middle reads a status and writes it back unchanged. Write one that loses the 6 and one that doesn't.

<details><summary>Answer</summary>

```python
def careless(number):
    status, _ = read(number)
    return status.value if status else 0        # unknown becomes 0

def careful(number):
    status, raw = read(number)
    return raw                                  # what came in goes out
```

```text
$ python3 ex2.py
careless 2 -> 2   6 -> 0
careful  2 -> 2   6 -> 6
```

Both use `read` from step 3, and [ex2.py](./build/ex2.py) calls them. The careless one isn't stupid: it turned "unknown" into the value that's meant for "not set". Whoever reads the row afterwards can't tell the two apart.

</details>

**3. Medium.** Turn Ansel's rule around, so that it names what's allowed. For which numbers from 0 to 7 does the answer change?

<details><summary>Answer</summary>

```python
def ansel_safe(number):
    if NAMES.get(number) == "PAID":
        return "HAND OUT the board"
    return "wait" if NAMES.get(number) == "CREATED" else "keep the board"
```

```text
$ python3 ex3.py
0 ? | HAND OUT the board | keep the board
6 ? | HAND OUT the board | keep the board
7 ? | HAND OUT the board | keep the board
```

For 0, 6 and 7, the numbers without a name ([ex3.py](./build/ex3.py)). For every status on the list the two rules agree, so a test with last year's statuses would never have found a difference. Test your readers with a number that doesn't exist.

</details>

The other programs of this page print its tables: `film.py`, `bytes.py`, `borders.py`, `oldclass.py`, `jump.py` with `code` or `time`, and `pg.py` with `add`, `order` or `bytes`. They need clang, Java, Node or PostgreSQL 17. The Java classes that two of them compile are in the folder `build/java`: [Beach.java](build/java/Beach.java), [Bytes.java](build/java/Bytes.java), and the list `Flag.java` twice, once from [last year](build/java/old/Flag.java) and once with [purple](build/java/new/Flag.java).

# Reference
The errors that sound right, the words of this page, and where its numbers come from.

<a id="rf-21"></a>
## `RF-21` Common Mistakes & Glossary
<!-- Reference | To look up | Seven sentences that sound right, and the words of this page -->
| What people say | What's true |
|---|---|
| "I only added a value, nothing can break" | Your code compiles. Readers with the old list meet a value that they don't know |
| "We have a `default`, so we're safe" | Only if it does the safe thing. Ansel had one too |
| "An enum variable always holds one of its names" | In Java yes, or `null`. In C++ any number of its size fits |
| "A crash is better than a wrong answer" | For the one odd payment. Not for the forty good ones in the same list |
| "The order of the names doesn't matter" | It doesn't for Java's compiled `switch`. It does for each stored ordinal |
| "`switch` is faster than `if`" | For our six statuses clang made the same instructions of both |
| "At the end of the list is always safe" | Only if one side gives out the numbers. Open vSwitch and the kernel both used the next number |

| Word | Meaning | On the beach |
|---|---|---|
| Enum | a type with a fixed list of named values | the poster |
| Ordinal | the position of a name in the list | "the third line" |
| Exhaustive | all names of the list have a case | a rule for every flag |
| Open enum | a reader keeps numbers that it has no name for | Halle |
| Closed enum | numbers without a name don't count as values | only flags from the leaflet |
| Frozen enum | a promise that the list never grows | "there will never be a fifth flag" |
| Jump table | list of addresses, with the value as index | "third line, go there" |
| OID | the number that PostgreSQL gives to an enum value | |

<a id="rf-22"></a>
## `RF-22` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PostgreSQL 17, 8.7 Enumerated Types [link](https://www.postgresql.org/docs/17/datatype-enum.html) | `read` |
| <a id="r2"></a>2 | PostgreSQL 17, ALTER TYPE [link](https://www.postgresql.org/docs/17/sql-altertype.html) | `read` |
| <a id="r3"></a>3 | PostgreSQL 17, 51.20 pg_enum [link](https://www.postgresql.org/docs/17/catalog-pg-enum.html) | `read` |
| <a id="r4"></a>4 | Protocol Buffers, Enum Behavior, opened December 2026 [link](https://protobuf.dev/programming-guides/enum/) | `read` |
| <a id="r5"></a>5 | Protocol Buffers, Style Guide, opened December 2026 [link](https://protobuf.dev/programming-guides/style/) | `read` |
| <a id="r6"></a>6 | C++ draft N4950, dcl.enum [link](https://timsong-cpp.github.io/cppwp/n4950/dcl.enum) | `read` |
| <a id="r7"></a>7 | C++ draft N4950, expr.static.cast, paragraph 10 [link](https://timsong-cpp.github.io/cppwp/n4950/expr.static.cast) | `read` |
| <a id="r8"></a>8 | Java 26, class Enum [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/Enum.html) | `read` |
| <a id="r9"></a>9 | Java Language Specification, Java 26, 13.4.26 Evolution of Enum Classes [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-13.html) | `read` |
| <a id="r10"></a>10 | Java Language Specification, Java 26, chapters 14 and 15 on `switch` [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-14.html) [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-15.html) | `read` |
| <a id="r11"></a>11 | Python 3.15, enum [link](https://docs.python.org/3.15/library/enum.html) | `read` |
| <a id="r12"></a>12 | Swift Evolution, SE-0192, Handling Future Enum Cases [link](https://raw.githubusercontent.com/swiftlang/swift-evolution/d0aae69cad105358714847c79c2d4be5f16019fb/proposals/0192-non-exhaustive-enums.md) | `read` |
| <a id="r13"></a>13 | Swift Evolution, SE-0487, Nonexhaustive enums [link](https://raw.githubusercontent.com/swiftlang/swift-evolution/d0aae69cad105358714847c79c2d4be5f16019fb/proposals/0487-extensible-enums.md) | `read` |
| <a id="r14"></a>14 | Swift compiler 6.2.3, TypeCheckSwitchStmt.cpp [link](https://raw.githubusercontent.com/swiftlang/swift/swift-6.2.3-RELEASE/lib/Sema/TypeCheckSwitchStmt.cpp) | `read` |
| <a id="r15"></a>15 | Jakarta Persistence 3.2, Enumerated [link](https://jakarta.ee/specifications/persistence/3.2/apidocs/jakarta.persistence/jakarta/persistence/Enumerated.html) | `read` |
| <a id="r16"></a>16 | LLVM 21.1.0, AArch64Subtarget.cpp, `aarch64-min-jump-table-entries` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/llvm/lib/Target/AArch64/AArch64Subtarget.cpp) | `read` |
| <a id="r17"></a>17 | LLVM 21.1.0, TargetLoweringBase.cpp, `min-jump-table-entries` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/llvm/lib/CodeGen/TargetLoweringBase.cpp) | `read` |
| <a id="r18"></a>18 | Linux, commit 1926407a4ab0, "net: openvswitch: fix uAPI incompatibility with existing user space", March 2022 [link](https://api.github.com/repos/torvalds/linux/commits/1926407a4ab0e59d5a27bed7b82029b356d80fa0) | `read` |
| <a id="r19"></a>19 | Linux, commit 28a3f0601727, "net: openvswitch: IPv6: Add IPv6 extension header support", February 2022 [link](https://api.github.com/repos/torvalds/linux/commits/28a3f0601727d521a1c6cce62ecbcb7402a9e4f5) | `read` |
| <a id="r20"></a>20 | Open vSwitch 2.17.0, its copy of openvswitch.h [link](https://raw.githubusercontent.com/openvswitch/ovs/v2.17.0/datapath/linux/compat/include/linux/openvswitch.h) | `read` |
| <a id="r21"></a>21 | Linux 5.17 and 5.18, openvswitch.h [link](https://raw.githubusercontent.com/torvalds/linux/v5.17/include/uapi/linux/openvswitch.h) [link](https://raw.githubusercontent.com/torvalds/linux/v5.18/include/uapi/linux/openvswitch.h) | `read` |
| <a id="r22"></a>22 | The Register, "Facebook SDK snafu breaks top iOS apps", 8 May 2020 [link](https://www.theregister.com/2020/05/08/facebook_sdk_snafu_ios) | `read` |
| <a id="r23"></a>23 | facebook-ios-sdk, issue 1373, comments of 6 and 7 May 2020 [link](https://api.github.com/repos/meta/facebook-ios-sdk/issues/1373/comments?per_page=100) | `read` |
| <a id="r24"></a>24 | facebook-ios-sdk 5.11.0, FBSDKRestrictiveDataFilterManager.m [link](https://raw.githubusercontent.com/facebook/facebook-ios-sdk/v5.11.0/FBSDKCoreKit/FBSDKCoreKit/AppEvents/Internal/RestrictiveDataFilter/FBSDKRestrictiveDataFilterManager.m) | `read` |
| <a id="r25"></a>25 | Rust standard library, module option, Representation [link](https://doc.rust-lang.org/std/option/index.html) | `read` |
| <a id="r26"></a>26 | PostgreSQL 12, release notes [link](https://www.postgresql.org/docs/12/release-12.html) | `read` |
| <a id="r27"></a>27 | Protocol Buffers, ProtoJSON Format, opened December 2026 [link](https://protobuf.dev/programming-guides/json/) | `read` |
| <a id="r28"></a>28 | Django 5.2, Migrations, Transactions [link](https://docs.djangoproject.com/en/5.2/topics/migrations/) | `read` |
