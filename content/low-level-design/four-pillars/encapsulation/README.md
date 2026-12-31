<!-- HP-05.07 | deep | S -->
# Encapsulation
`HP-05.07` [Low-Level Design](../../README.md) › Object-Oriented Design › Four Pillars · about 46 minutes

Encapsulation means that a rule about some data can be broken in one place and not in twenty. You put the data away, and everybody else asks for what they want. It matters wherever two values have to fit together: the two dates of a booking, a balance and its limit, a file and its length. After this page you can say why eleven pencils are worse than one, count the lines of a program that can break a rule, and attack a class of your own in six ways.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Tell, Don't Ask](../../coupling-cohesion/tell-dont-ask/README.md), [Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md), [Abstraction](../abstraction/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 9 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Cottage Calendar</a></td><td>How a visit can end before it begins, although everybody can count</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">One Pencil & the Page</a></td><td>What a drawer changes, and the hole that's left when you hand out the page</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Pencils to Lines of Code</a></td><td>The same drawer inside a computer, its seven words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 8 minutes</td></tr>
    <!-- Invariant Protection -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Invariant Protection</h3>
    <h8>One rule, two values</h8></td>
    <td nowrap><code>IP-04</code></td><td><a href="#ip-04">Getters & Setters</a></td><td>Why private fields with a setter each protect nothing</td></tr>
    <tr><td nowrap><code>IP-05</code></td><td><a href="#ip-05">Methods That Fulfill a Wish</a></td><td>How one call changes both days, or none</td></tr>
    <tr><td nowrap><code>IP-06</code></td><td><a href="#ip-06">Parse, Don't Validate</a></td><td>How a DateRange that exists has already met the rule</td></tr>
    <!-- Visibility Scopes -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Visibility Scopes</h3>
    <h8>How far a name reaches</h8></td>
    <td nowrap><code>VS-07</code></td><td><a href="#vs-07">Visibility Scopes</a></td><td>From one class to a whole company, and who checks each border</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 20 minutes</td></tr>
    <!-- Counting Pencils -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Counting Pencils</h3>
    <h8>What the drawer really changes</h8></td>
    <td nowrap><code>CH-08</code></td><td><a href="#ch-08">Two Writes in Slow Motion</a></td><td>What a reader sees between the first and the second number</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Encapsulation Metrics</a></td><td>A program counts the lines that can break start &lt;= end</td></tr>
    <!-- Breaking In -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Breaking In</h3>
    <h8>Is the drawer shut?</h8></td>
    <td nowrap><code>AT-10</code></td><td><a href="#at-10">Six Attacks on Five Designs</a></td><td>Who gets a visit from 10 to 8 into which design, in Python and in Java</td></tr>
    <tr><td nowrap><code>AT-11</code></td><td><a href="#at-11">Reference Leaks & Defensive Copies</a></td><td>How a getter gives the page away, and the three ways to stop it</td></tr>
    <tr><td nowrap><code>AT-12</code></td><td><a href="#at-12">Deep Reflection (setAccessible)</a></td><td>Which private fields Java 26 still opens, and what it says while doing it</td></tr>
    <tr><td nowrap><code>AT-13</code></td><td><a href="#at-13">Deserialization Past the Constructor</a></td><td>How a visit from 10 to 8 is born without meeting the rule</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Two doors that weren't doors</h8></td>
    <td nowrap><code>RC-14</code></td><td><a href="#rc-14">Electron & macOS 26, 2025</a></td><td>How a method that Apple never published slowed down whole computers</td></tr>
    <tr><td nowrap><code>RC-15</code></td><td><a href="#rc-15">sun.misc.Unsafe, 2002 to 2026</a></td><td>What it costs to shut a door that half the neighborhood walks through</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From pencil to value</h8></td>
    <td nowrap><code>BY-16</code></td><td><a href="#by-16">Date Range in Five Steps</a></td><td>Five small classes, and what each one still lets through</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Exercises</a></td><td>A photo instead of the page, one bed for two visits, and doors in Python</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-18</code></td><td><a href="#rf-18">Common Mistakes</a></td><td>What people believe about private fields, and what's true</td></tr>
    <tr><td nowrap><code>RF-19</code></td><td><a href="#rf-19">Glossary</a></td><td>The terms that Level 1 doesn't have, with their picture from the cottage</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A cottage by the sea, a calendar in its kitchen, and eleven people with a pencil. No computer needed.

<a id="id-01"></a>
## `ID-01` Cottage Calendar
<!-- The Idea | A scene | How a visit can end before it begins, although everybody can count -->
Eleven people of one family share a small cottage by the sea. It has one bedroom, so they come one after the other. A calendar hangs in the kitchen, with a pencil on a string. Whoever wants to come writes down two numbers: the day they arrive and the day they leave. There's one rule, and it's so plain that nobody ever wrote it down: **nobody leaves before they arrive.**

![A paper wall calendar with three months, September to November 2007. The 24th of October is framed in red](./figures/wall-calendar.jpg)

*Figure 1: Everything lies open on a wall calendar. Whoever stands in front of it can read it, and whoever has a pencil can change it. Photo: Claudio Elias, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:WallCalendar.jpg). Scaled down.*

Aunt Elsbeth is down for the 10th to the 14th of March. On the last Sunday of February part of the family sits in the cottage over coffee, and the phone rings. It's Elsbeth. She would like to come earlier, from the 6th to the 8th.

![Four pictures. Joris takes the call. He writes the 8 first and then hears the kettle, so the calendar says arrives 10, leaves 8. Fleur reads that nobody comes before the 10th. On March 7 she stands at the door, and Elsbeth is in the bed](./figures/kettle.svg)

*Figure 2: Joris had to change two numbers and changed one. Between the two lay a kettle.*

Joris takes the pencil and begins with the second number. He crosses out the 14 and writes an 8. Then the kettle whistles, he pours the coffee, and the 10 stays. The calendar now says that Elsbeth arrives on the 10th and leaves on the 8th. A little later Fleur looks for a free weekend. She reads the first number, sees that nobody comes before the 10th, and decides on the 7th. On the 7th of March she stands at the door with her suitcase. Elsbeth is in the only bed.

Each step looks harmless. Joris wrote a correct 8, and Fleur read correctly what was there. The rule was known to everybody. But eleven people have a pencil, so the rule holds only as long as **all eleven** remember it, at every change, with a kettle on the stove.

<a id="id-02"></a>
## `ID-02` One Pencil & the Page
<!-- The Idea |  | What a drawer changes, and the hole that's left when you hand out the page -->
Thijs takes the calendar off the wall and puts it into a drawer, together with the pencil. From now on you tell him what you want. He writes both numbers, or he says no.

![Three pictures. Elsbeth asks for the 6th to the 8th, and Thijs changes both numbers. Joris says 10 to 8, and Thijs refuses. Fleur asks about the 7th and hears that Elsbeth is there](./figures/drawer.svg)

*Figure 3: Nobody asks for "an 8" any more. They ask for a visit, and Thijs finishes it before he looks after the kettle.*

The rule hasn't become stricter. It's the same rule as before. What has changed is the number of people who can break it: **from eleven to one.** If the calendar is ever wrong again, there's one person to ask. And Thijs could do more with his drawer. He could keep the visits on cards instead of a calendar, and nobody would notice, because nobody ever sees them.

One hole is left. Fleur is down for the 20th to the 22nd, and she asks whether she may see the page for March.

![Three pictures. Thijs hands Fleur the page. On the train she crosses out the 22 and writes 18, so she arrives on the 20th and leaves on the 18th. Thijs puts the page back into the drawer](./figures/page.svg)

*Figure 4: The drawer was shut the whole time. But the page wasn't in it.*

Thijs gives her the page itself. On the train she decides that she'd rather arrive on the 18th, and she writes the 18 over the wrong number, the day on which she leaves. The next day the page goes back into the drawer, and the calendar holds a visit from the 20th to the 18th. Nobody broke the drawer open. **Thijs had handed out a second pencil without noticing it.**

![Three pictures. Thijs gives Fleur a photo of the page. She writes on her photo, and the page in the drawer stays as it was. Then she asks for the 18th to the 22nd, and Thijs changes the page](./figures/photo.svg)

*Figure 5: Fleur can do what she likes with a photo. If she wants another date, she has to ask, like everybody.*

There's something else that no drawer hides. Mr. Bakker from next door has noticed that the kitchen light is on whenever somebody is there, and by that light he brings eggs, although nobody ever promised him the light. Whatever can be seen from outside, somebody will rely on sooner or later. More about that is in [`VS-07`](#vs-07).

<a id="id-03"></a>
## `ID-03` From Pencils to Lines of Code
<!-- The Idea |  | The same drawer inside a computer, its seven words, and where you used it today -->
A computer keeps the visit in its memory, the place where a running program puts everything that it's working with, like notes on a desk. There the two numbers of one visit form one bundle, called an **object**. The people with pencils are parts of a program: the booking form, the button "one day longer", the import of last year's calendar. Each of them was written by a person, on some afternoon, with some kettle on the stove. If each of them may write the two numbers, each of them has to know the rule.

![On the left eleven dots, each with a line to a box that says arrives 10, leaves 14. On the right the same eleven dots lead to one door called move, only the door leads to the box, and a dashed line brings a copy back](./figures/pencils.svg)

*Figure 6: The same program twice. On the left you have to read eleven parts to know whether the rule holds. On the right you read one.*

**Encapsulation** is the name for the work of getting from the left side to the right side. It means "to put into a capsule".

| At the cottage | In the computer | In one sentence |
|---|---|---|
| Nobody leaves before they arrive | **Invariant** | A rule about the data that's true before and after every visit to it. |
| The pencil on the string | **Public** | Every part of the program may write here. |
| The drawer | **Private** | Only the object's own small programs may write here. |
| "The 6th to the 8th, please" | **Method** | A small program that belongs to the object and fulfills one whole wish. |
| Asking for just an 8 | **Setter** | A method that changes a single value and knows nothing of the wish. |
| The page itself in Fleur's hand | **Leak** | Somebody outside holds the inner data and can write to it. |
| The photo of the page | **Copy** | The same numbers a second time. What happens to them stays outside. |

- **Where the picture stops being true.** If somebody breaks a drawer open, you see it. In a program "private" is a promise of the language, and there are ways past it that leave no trace. Thijs also serves one person after the other, while in a computer two can come at the same instant. And his rule only stops visits that are impossible. "The 6th to the 14th" is possible and still not what Elsbeth asked for.
- **Where you've met it.** You can't type a new balance into your banking app, you can only send money. A coffee machine has a button for "espresso" and none for the valve. If a travel page moves the day of your return as soon as you pick a later departure, somebody has put the rule in the place where the dates are changed.

**In one breath**: If everybody can write on the calendar, everybody can get it wrong. So put it into a drawer, let people say what they want, and let one place do it completely or refuse. And hand out copies, never the page itself.

How do you build such a drawer in a program, and why isn't it enough to write "private" in front of the numbers?

# Level 2: How it works
The cottage has become a website for thousands of cottages. The visit is now an object in a program, and the eleven family members are eleven functions that change it.

**Words of this level.** A **class** is the form from which objects are made, and a **field** is one value in it. A **subclass** is a class built on another one: it gets everything that the other has, and may replace parts of it. A **caller** is a piece of code that uses the object. A **list** holds several values in order, and position 0 is the first. A variable doesn't hold the list itself, it holds a **reference**, the note that says where the list lies, so two variables can lead to one list. To **raise** an error means to stop and tell the caller why. A **thread** is one of several runs through a program that go on at the same time. A **package** or **module** is a group of program files that belong together. A **compiler** checks and translates a program before it runs. A **database** is the program that stores data on disk, so that it's still there tomorrow. In Python's classes, `self` is the object that the method was called on. And a **nanosecond** (ns) is a billionth of a second.

![A person sends 6-8 into a booking form. The function parse makes a range out of the text. Inside the box DateRange the method move asks for the rule and writes the private numbers 6 and 8, which are then stored in a database](./figures/way.svg)

*Figure 7: One wish on its way. Outside the box the days are only text or a request. Inside they're two numbers that have met the rule.*

1. Elsbeth types `6-8` into the form.
2. `parse` turns the text into two numbers, or refuses it.
3. `move` asks for the rule: 6 is at most 8.
4. Both numbers change, 10 becomes 6 and 14 becomes 8.
5. The database stores the result.

## Reference visit
| Parameter | Value | Origin |
|---|---|---|
| `DateRange` | two whole numbers, `start` and `end`, days of March. A real program would take the date type of its language | set |
| Rule | `start <= end`. Arriving and leaving on the same day is allowed | set |
| Elsbeth's visit | 10 to 14, she wants 6 to 8 | set |
| Fleur's wish in Level 3 | the same visit, at the same moment, to 20 to 22 | set |
| Callers | 11 functions, each changes a visit in its own way | set |

The page compares five designs of this one class. All five are complete programs, and you build them yourself in [`BY-16`](#by-16).

| Design | How a caller changes it | Take it when |
|---|---|---|
| 1 open | writes both numbers | the values have no rule between them, such as a point with x and y |
| 2 setters | `set_start`, `set_end`, nobody asks | never for a rule. It costs more than design 1 and protects nothing |
| 3 checked setters | the same, and each one asks | each field has a rule of its own, such as "a price is at least 0" |
| 4 one method | `move(start, end)` asks once, then writes both | the object changes often and lives in one thread |
| 5 value | `move` returns a new object, the old one never changes | small things that belong together: a range, an amount of money, an address |

**set** is a value chosen for this page, **calc** is computed here. What a move costs in each design stands in [`IP-06`](#ip-06). A database takes far longer than any of them, so the time rarely decides.

<a id="ip-04"></a>
## `IP-04` Getters & Setters
<!-- Invariant Protection | One rule, two values | Why private fields with a setter each protect nothing -->
Joris asked for an 8, and Thijs would have to answer without knowing why. That's a setter. The usual first step looks like this: make the fields private, and write a method to read and one to write each of them.

`visit.set_end(8)` turns 10 to 14 into 10 to 8, just as `visit.days[1] = 8` did. The field is private, and the pencil still hangs on the string. It only has a longer name now.

So let each setter ask for the rule. This is the one for the end, and `set_start` asks the same from the other side:

```python
    def set_end(self, day):
        if self.__days[0] > day:
            raise ValueError(f"{self.__days[0]} to {day}: leaves before arriving")
        self.__days[1] = day
```

`ValueError` is Python's name for "this value isn't allowed". Four calls in a row show what that brings:

```text
$ python3 step3.py
first the end, 8     refused, 10 to 8: leaves before arriving
first the start, 6   now 6 to 14
then the end, 8      now 6 to 8
later: start, 20     refused, 20 to 8: leaves before arriving
```

Now nothing impossible gets in, and three new troubles are here.

- **The order decides.** To go from 10-14 to 6-8, the start has to move first. To go from 6-8 to 20-22, the end has to. Each caller has to find that out: "if the new start is at most the old end, then start first, otherwise end first". A piece of the rule has moved back to all callers.
- **There's a state that nobody wished for.** Between the two calls the visit lasts from the 6th to the 14th. That's possible, so no check complains. If the second call never comes, it stays.
- **A refusal comes in the middle.** The caller has already changed one number and must now take it back.

**A setter that asks is right for a rule about one field.** For a rule between two fields the smallest honest change is both at once.

<a id="ip-05"></a>
## `IP-05` Methods That Fulfill a Wish
<!-- Invariant Protection |  | How one call changes both days, or none -->
"The 6th to the 8th, please" is one sentence, so it becomes one call. The method knows the whole wish, asks for the rule before it writes anything, and leaves everything as it was if the answer is no.

```python
    def move(self, start, end):
        if start > end:
            raise ValueError(f"{start} to {end}: leaves before arriving")
        self.__days[0] = start
        self.__days[1] = end
```

- **Ask first, write afterwards.** If the check stood between the two writes, a refused wish would leave half of itself behind.
- **Name the wish, not the field.** `extend_by(nights)`, `cancel()`, `swap_with(other)`. A caller who has to read a value, change it and write it back is doing the work of the object. That's the subject of [Tell, Don't Ask](../../coupling-cohesion/tell-dont-ask/README.md).
- **You can change your mind inside.** Whether the object stores `start` and `end`, or `start` and the number of nights, is nobody's business. David Parnas proposed in 1971 to divide programs in just this way: each part hides one design decision from all others [[1]](#r1).
- **A rule over several objects needs a larger drawer.** "No two visits overlap" can't be kept by one visit, because it doesn't know the others. The calendar has to keep it (exercise 2). In a system with a database that larger object, which is always loaded and stored as a whole, is called an [aggregate](../../../system-design/domain-driven-design/aggregates/README.md).

Design 4 still has a hole. Its `dates()` returns the inner list, which is the page itself. [`AT-11`](#at-11) shows what comes of it.

<a id="ip-06"></a>
## `IP-06` Parse, Don't Validate
<!-- Invariant Protection |  | How a DateRange that exists has already met the rule -->
Thijs could ask for the rule each time he opens the drawer. Or he makes sure that a wrong line never gets in, and then never has to ask again. In a program that means: the constructor, which makes the object, is the only way in, and nothing writes to the object afterwards.

```python
    def __post_init__(self):            # runs right after the two days are filled in
        if type(self.start) is not int or type(self.end) is not int:
            raise TypeError("a day is a whole number")
        if not 1 <= self.start <= self.end <= 31:
            raise ValueError(f"{self.start} to {self.end}: not a visit in March")
```

This runs at every call of the constructor. The whole class stands in [`BY-16`](#by-16). There the line `@dataclass(frozen=True)` lets Python write the constructor by itself, and makes it refuse a plain `visit.end = 8`. `move` returns a second range, and the first stays what it was.

Text from outside passes one narrow gate, `parse`. Alexis King gave this habit its slogan in 2019: **parse, don't validate** [[2]](#r2). To validate is to look at a text, say "fine", and pass the same text on. Then the next function has to believe it or look again. To parse is to hand on something better than what came in: a `DateRange`. Whoever receives one has the answer in its type.

How much the narrow gate is worth shows in two values that pass the check of design 4. [text_days.py](build/text_days.py) hands them to designs 4 and 5, which are steps 4 and 5 in Build your own:

```text
$ python3 text_days.py
step 4 takes  ['10', '9']
step 5 refuses: a day is a whole number
step 4 takes  [nan, 8]
step 5 refuses: a day is a whole number
```

As text, "10" stands before "9", because "1" stands before "9". So the check `start > end` finds nothing wrong. The second value is `nan`, "not a number", which a failed calculation leaves behind. Whether you ask if it's larger, smaller or equal, the answer is always no, and so it is for `nan > 8`. **Write a check so that it demands what's right** (`if not start <= end`) and doesn't look for what's wrong. And look at the type as well.

What a move costs, measured by [cost.py](cost.py) on an Apple M1 Max in the energy-saving mode of macOS, with one thread:

```text
$ python3 cost.py
1 open            19 ns per move
2 setters         78 ns per move
3 checked        102 ns per move
4 one method      49 ns per move
5 value          379 ns per move
plain class      126 ns per move
```

A million nanoseconds make a thousandth of a second. The new object is the smaller part of the price: the plain class makes one too, asks the question of design 4, and needs 126 ns against 49 ns for a change in place. The rest of design 5 is what `frozen=True` and the stricter questions cost in Python. For a booking that's nothing. For a million values that change all the time it can be too much, and there design 4 is right.

<a id="vs-07"></a>
## `VS-07` Visibility Scopes
<!-- Visibility Scopes | How far a name reaches | From one class to a whole company, and who checks each border -->
A drawer isn't the only place to put something away. There's a locked room, and there's the front door of the house. Programs have such borders in several sizes, and at each one the question is the same: who may use this name? What each language does for a single class is in [Private Fields](../../building-blocks/classes-objects/README.md#co-07).

| Border | Who gets in | Who checks |
|---|---|---|
| Class | methods of the class: `private` in Java, `#` in JavaScript | compiler or running program |
| Name in Python | everybody who writes `_DateRange__days`. Python only puts the class name in front of `__days`, to avoid clashes with subclasses [[3]](#r3) | nobody |
| Module in Rust | the module and the modules inside it [[4]](#r4) | compiler |
| Module in Java | everybody, but only to the packages that the module puts on its list of exports. The rest is shut, also for a running program that looks for fields by name [[5]](#r5) | compiler and running program |
| Database table | every program with the password: a second server, an import, a script at night | the database, if the rule stands in the table ([`AT-13`](#at-13)) |
| Build | the packages that the target names in its `visibility` list. For all others the build fails [[6]](#r6) | the tool that puts the program together from its files, here Google's Bazel |

- **The larger the border, the more you can still change.** A method that's private to a class can be renamed in a minute. A public function in a library with a thousand users stays for years.
- **Start shut.** Opening something later breaks nobody. Shutting it later breaks everybody who has walked in.
- **A border hides names, not behavior.** The order of a list, the text of an error message, the time a call takes: callers see all that, and some will rely on it, as Mr. Bakker does on the light. That's called **Hyrum's law**, and [Backward Compatibility](../../../apis-backend/contract-design/backward-compatibility/README.md) explains what to do about it.

Sources: [[1]](#r1)[[2]](#r2)[[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)

A number has been promised since the first page: from eleven to one. Is that true for real code, and does the drawer hold when somebody really tries?

# Level 3: Under the hood
First Joris and the kettle once more, line by line. Then a program that counts pencils, six attacks on five designs in two languages, and the doors that Java 26 leaves open.

**Words of this level.** **Reflection**: a program looks up its own classes and fields by name while it runs, and can use them. **Serialization**: an object becomes a row of bytes, for a file or a network, and later an object again. **JDK**: the Java system itself, with compiler, running program (**JVM**) and library. **Byte**: a number from 0 to 255, written here with two characters in **hexadecimal**, so `0e` is 14. **Race**: a fault that appears only if two threads meet at the wrong moment.

The programs ran on an Apple M1 Max in the energy-saving mode of macOS (its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns), with Python 3.15 and OpenJDK 26.0.1. Python 3.9 is enough for all of them. JDK 27, of September 2026, wasn't run here.

<a id="ch-08"></a>
## `CH-08` Two Writes in Slow Motion
<!-- Counting Pencils | What the drawer really changes | What a reader sees between the first and the second number -->
Between the 8 and the 6 there was a kettle. In a program there's always something between two lines too: another thread, an error, or a colleague who later puts a line in between. So look at the visit after each line.

![Slow motion of three designs on the way from 10-14 to 6-8. Design 1 shows 10 to 8 after its first line. Design 3 refuses the 8, shows 6 to 14 and then 6 to 8. Design 5 changes from 10 to 14 to 6 to 8 in one step](./figures/lines.svg)

*Figure 8: The same wish in three designs. Only the one with a single write has no state in between.*

| Step | 1 open | 3 checked setters | 5 value | What Fleur reads now |
|---|---|---|---|---|
| Start | 10-14 | 10-14 | 10-14 | the old visit |
| Line 1 | end = 8: **10-8** | `set_end(8)` is refused | a new range is being made | |
| The kettle | 10-8 | 10-14 | 10-14 | design 1: an impossible visit |
| Line 2 | start = 6: 6-8 | `set_start(6)`: **6-14** | | design 3: a visit that nobody wished for |
| Line 3 | | `set_end(8)`: 6-8 | | the new visit |
| One write | | | the name now means **6-8** | the new visit |

In Python both lines of design 1 together take 19 ns, and all of design 5 takes 379 ns. So the kettle's place in design 1 is only some nanoseconds wide, unless something else gets in, and then nobody can say how long it lasts. The safe design is slower, and still has no gap. Its long part works on an object that nobody else knows yet. **What counts isn't how long a change takes, but whether anybody can look while it's half done.**

An error makes the gap last forever. If line 2 fails because the database didn't deliver the new start, design 1 keeps the 10 to 8, like the calendar in the kitchen.

<a id="ch-09"></a>
## `CH-09` Encapsulation Metrics
<!-- Counting Pencils |  | A program counts the lines that can break start <= end -->
The best question to ask about a class is one that can be counted: **if this rule is broken tomorrow, how many lines do I have to read?** The program [count.py](count.py) answers it for the five designs. It reads their source code and that of eleven callers each, which are in the folder `build/family`: [open.py](build/family/open.py), [setters.py](build/family/setters.py), [checked.py](build/family/checked.py), [method.py](build/family/method.py) and [value.py](build/family/value.py). All five give the same dates for the same eleven wishes, and the program checks that first.

A line counts if it writes a day without being asked for the rule, or if it's in the class and writes a day. A line also counts if it gets the inner list from `dates()`. Most of those only read. But they hold the page, and one more word makes them a writer.

```text
$ python3 count.py
11 wishes give the same dates in all 5 designs
design          in the class  callers that write  callers with the list   all  all, if dates() copies
1 open                     1                  18                      0    19                      19
2 setters                  3                  18                      0    21                      21
3 checked                  3                   0                     16    19                       3
4 one method               3                   0                      7    10                       3
5 value                    1                   0                      0     1                       1
```

![Stacked bars. Design 1 has 19 lines, design 2 has 21, design 3 has 19, design 4 has 10 and design 5 has 1. In designs 1 and 2 nearly all are callers that write, in 3 and 4 callers that hold the inner list](./figures/places.svg)

*Figure 9: Setters move the pencils, they don't collect them. The number falls when callers neither write nor hold the list. Counted by count.py.*

- **Design 2 is worse than design 1.** The 18 writing lines of the callers are still there, only spelled as calls, and the class has two more.
- **Design 3 has as many as design 1**, for another reason: nobody outside writes any more, but 16 lines hold the inner list. The last column shows what a copy is worth: 19 becomes 3. By hand: one line in the constructor and one in each of the two setters.
- **From eleven to one holds for design 5**: 19 lines become 1, the constructor. One method alone isn't enough, because in design 4 seven callers still hold the page. If a visit from 10 to 8 turns up, there's one method to read.
- **The number has a direction.** A twelfth caller adds about two lines to designs 1 and 2 (18 lines for 11 callers), and none to design 5. That's why the difference is hard to see in a small program and decides a lot in a large one.

What the number leaves out: it treats every line alike, and it knows only honest code. What about somebody who tries to get in?

<a id="at-10"></a>
## `AT-10` Six Attacks on Five Designs
<!-- Breaking In | Is the drawer shut? | Who gets a visit from 10 to 8 into which design, in Python and in Java -->
A drawer is tested by pulling. The program [break_it.py](build/break_it.py) makes one careless write and five attacks on each design, and then asks `dates()` whether the visit ends before it begins.

```text
$ python3 break_it.py
                        1 open     2 setters     3 checked  4 one method       5 value
careless write          BROKEN        BROKEN       refused       refused       refused
list handed out         BROKEN        BROKEN        BROKEN        BROKEN         holds
subclass                BROKEN        BROKEN        BROKEN        BROKEN        BROKEN
the real name           BROKEN        BROKEN        BROKEN        BROKEN        BROKEN
forged copy             BROKEN        BROKEN        BROKEN        BROKEN        BROKEN
two threads             BROKEN        BROKEN        BROKEN        BROKEN         holds
  bad orders            1 of 6      13 of 70    504 of 924      10 of 70       0 of 70
```

In Java 26 the first four designs fall in the same rows. There design 5 is a `record`, a class for unchangeable values:

```java
    record Value(int start, int end) implements Range, Serializable {
        Value { check(start, end); }
        public int[] dates() { return new int[] {start, end}; }
        Value move(int start, int end) { return new Value(start, end); }
    }
```

```text
$ python3 attack_java.py
...
What the record answered:
careless write   IllegalArgumentException: 10 to 8: leaves before arriving
subclass         IllegalAccessException: javac: cannot inherit from final Value
reflection       IllegalAccessException: Can not set final int field Attack$Value.end to (int)8
forged copy      InvalidObjectException: 10 to 8: leaves before arriving
```

| Attack | What it does | Design 5 in Python | The record in Java | What stops it |
|---|---|---|---|---|
| careless write | writes only the 8 | refused | refused | the check in the class |
| list handed out | `visit.dates()[1] = 8` | holds | holds | a copy, see [`AT-11`](#at-11) |
| subclass | an heir overrides `dates()` and answers 10 to 8, or brings a constructor of its own that skips the question. Whoever expects a `DateRange` accepts it | broken | refused | Java: `record` and `final class` have no heirs. Python: exercise 3 |
| the real name, reflection | asks the language for the private field and writes to it | broken | refused | Java: a record's fields refuse the write. Python: nothing |
| forged copy | turns the visit into bytes, changes one, and makes an object of them | broken | refused | a way back that runs the constructor, see [`AT-13`](#at-13) |
| two threads | Joris moves the visit to 6-8 while Fleur moves it to 20-22 | holds | holds | nothing that's ever half written |

**The row about threads was searched, not hoped for.** In Python the program lets the two callers run one line at a time, in every possible order, and counts the orders that end with an impossible visit. For design 1 you can check it by hand. Two writes each make 4! / (2! × 2!) = 6 orders. The visit is broken only if the start is Fleur's 20 and the end is Joris's 8. For that, Joris writes his 6, Fleur writes 20 and 22, and Joris writes his 8. That's 1 of 6.

**Checked setters fail too, although they check.** Joris asks whether 8 is allowed after a start of 6, and it is. Fleur asks whether 20 is allowed before an end of 22, and it is. Then both write, and the visit goes from 20 to 8. Between the question and the write, the answer went out of date. By hand: each caller runs six lines, twice a call, a question and a write. Two times six lines can be mixed in 12! / (6! × 6!) = 924 orders. It goes well only if one of the two is done with all six before the other one's last question, its fifth line. Then only the first four lines of the other can lie between them, which makes 10! / (6! × 4!) = 210 orders, for either of the two: 924 − 2 × 210 = 504. These are shares of orders and not of real days: a computer rarely changes threads just there. [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md) has the cures. Encapsulation makes them possible, because a lock (a sign "one at a time") has to stand in one class and not at eleven callers. Readers need the same lock, and `dates()` has to make its copy while it holds it.

**Design 5 keeps the rule, not the wish.** If both move the visit at once, the later write wins and the other wish is lost. The visit is possible, and one of the two people is disappointed. [Compare-and-Swap](../../synchronization-primitives/compare-and-swap/README.md) notices the second wish instead of overwriting the first. In Java the variable that holds the current record also has to be `volatile`, as `box` in [Attack.java](Attack.java) is. Otherwise another thread may go on seeing the old visit.

**A race that a test doesn't find is still there.** The Java program runs designs 3 and 4 with two real threads, round after round, and starts the JVM with `-Xint`, which carries out the program line by line. Without that switch the JVM compiles the method into machine code, and the test often ends after its four seconds without catching design 4. The two writes are still two.

<a id="at-11"></a>
## `AT-11` Reference Leaks & Defensive Copies
<!-- Breaking In |  | How a getter gives the page away, and the three ways to stop it -->
Thijs meant to show the page, and gave it away. In code that's one word: `return self.__days`. The list is private, but what leaves the method is the reference to it, and whoever has that can write.

Nobody has to be mean for this. Somebody wants the latest day on top of a screen and calls `visit.dates().sort(reverse=True)`. In design 4 the visit becomes `[8, 6]`. The screen is right. An hour later the invoice counts the nights from 8 to 6 and gets minus 2. The error report names the invoice, whose code is fine, and the line that did it is in the part for the screen. **That's what makes a leak expensive: the fault shows far from its cause, and `private` stands in the code as if nothing could have happened.**

| Way out | What the caller gets | Its limit |
|---|---|---|
| a copy: `list(self.__days)` | a list of their own | costs time for each call with a long list, and it's shallow: objects inside are still the same ones |
| something that can't be changed: `tuple(...)`, `List.copyOf(...)` in Java | values to read | shallow as well |
| a view: `Collections.unmodifiableList(...)` in Java | reads through to the inner list | the caller can't write, but sees every later change, also in the middle of a loop |

- **The leak also goes inward.** If a constructor keeps the list that it was given, the caller who made the list still holds it. Copy on the way in too, and check the copy, not the original. Otherwise somebody can change it between the check and the copy.
- **Better than copying is not asking.** Most callers don't need the days, they need an answer: `nights()`, `overlaps(other)`, `includes(day)`. In design 5 nobody calls `dates()` any more.
- **If everything inside is unchangeable, you may share it freely.** Then there's nothing to protect, and no copy to pay for. The word `record` alone doesn't bring that: a record with a `List` as its field hands out that very list, and whoever made the list can still write to it. `days = List.copyOf(days)` in its constructor, before the check, closes both ways.

<a id="at-12"></a>
## `AT-12` Deep Reflection (setAccessible)
<!-- Breaking In |  | Which private fields Java 26 still opens, and what it says while doing it -->
Every lock has somebody with a master key. In Java that's reflection: a program asks for a field by its name, calls `setAccessible(true)`, and writes. Tools need that. A program that loads objects from a database or a file fills in private fields in this way.

![Five drawers. A private field of your own class opens and is changed from 14 to 8. A private final field does too, and a bell rings. A private field of the JDK stays shut. Static final and record fields open only for reading](./figures/doors.svg)

*Figure 10: The same attempt on five fields. Two are written, one of them loudly. Tried by doors.py in Java 26.0.1.*

In the older versions of Java this key fitted nearly every drawer. Today some stay shut, and since Java 26 one of them rings a bell: `WARNING: Final field booked in class Doors$Visit has been mutated reflectively`. [doors.py](doors.py) tries each field, with and without its switch:

| Field | Java 26 without a switch | The switch |
|---|---|---|
| private, your own class | opens, says nothing | none needed on the class path. If the class lies in another module, that one has to open the package with `opens` [[5]](#r5) |
| private and `final`, your own class | opens, with the warning above [[7]](#r7) | `--enable-final-field-mutation=ALL-UNNAMED` allows it silently, `--illegal-final-field-mutation=deny` refuses it |
| private, a class of the JDK (`String.hash`) | shut: `InaccessibleObjectException`, already at `setAccessible` | `--add-opens java.base/java.lang=ALL-UNNAMED` |
| `static final` | shut: `IllegalAccessException` at the write | none [[8]](#r8) |
| a field of a record | shut: `IllegalAccessException` at the write | none [[8]](#r8) |

- **The two locks sit in different places.** For the JDK's own classes the module refuses to open the field at all. For records and `static final` it opens, so that tools can read it, and only the write is refused.
- **The warning is an announcement.** A later version is to refuse writes to `final` fields unless the start command allows them [[7]](#r7). Try your program with `deny` today, then you know which library does it.
- **Private was never protection against an attacker** whose code runs in your program. It protects against accidents. In Python the same door is one line, `object.__setattr__(visit, "end", 8)` or `vars(visit)["end"] = 8`, and Python's manual says that truly unchangeable objects can't be made there [[9]](#r9).

<a id="at-13"></a>
## `AT-13` Deserialization Past the Constructor
<!-- Breaking In |  | How a visit from 10 to 8 is born without meeting the rule -->
A photo of the page protects the page. But what if somebody changes the photo and puts it into the drawer as if it were the page? That's how the forged copy works. These are the bytes of a Java visit in design 4:

```text
$ python3 attack_java.py class
77 bytes, the 14 is byte 76
  0  ac ed 00 05 73 72 00 0d 41 74 74 61 63 6b 24 4d  ....sr..Attack$M
 16  65 74 68 6f 64 87 c4 a0 95 82 fb 6e 0b 02 00 01  ethod......n....
 32  5b 00 04 64 61 79 73 74 00 02 5b 49 78 70 75 72  [..dayst..[Ixpur
 48  00 02 5b 49 4d ba 60 26 76 ea b2 a5 02 00 00 78  ..[IM.`&v......x
 64  70 00 00 00 02 00 00 00 0a 00 00 00 0e           p............
```

| Bytes | Meaning |
|---|---|
| 0 to 3 | `ac ed 00 05`: a Java object stream, version 5 |
| 4 to 20 | an object of the class whose name has 13 characters (`00 0d`): `Attack$Method` |
| 21 to 28 | a number computed from the class, so that an older version of it is noticed |
| 29 to 45 | one field, called `days`, a list of whole numbers (`[I`) |
| 46 to 64 | the list begins, with a description of its own |
| 65 to 68 | `00 00 00 02`: two entries |
| 69 to 72 | `00 00 00 0a`: arrives on the 10th |
| 73 to 76 | `00 00 00 0e`: leaves on the 14th |

The attack turns byte 76 from `0e` into `08` and reads the bytes back. The rule isn't among them, and neither is the method `move`. Java makes the object, puts the list into it, and doesn't call the constructor of `Method`. Now there's a visit from 10 to 8, and no line of the class ever wrote it.

With the record the same change ends like this: `InvalidObjectException: 10 to 8: leaves before arriving`. For records, Java calls the constructor with the values from the bytes [[10]](#r10), so they meet the rule like anybody else.

**The rule for your own code**: whatever comes back from outside comes through the constructor or through `parse`. That goes for bytes, JSON, a row of a database, and a message from another service. In Python, `pickle` fills in the fields without calling `__init__`, which is why the forged copy also works against design 5. No class can shut that door completely, as exercise 3 shows. A stranger's bytes can even run any code, and the manual warns against loading them at all [[11]](#r11). Take text from strangers, and use `parse`.

**A class guards one object in one program.** The table in the database is a pencil on a string again: a second server, an import or a script writes there without ever meeting your `move`. So a rule that matters stands in the table too. In PostgreSQL 17, tried on an empty server that was made for this test. Try it on one of your own as well, never in a database that somebody uses:

```sql
CREATE TABLE visit (
  name text PRIMARY KEY, arrives date NOT NULL, leaves date NOT NULL,
  version int NOT NULL DEFAULT 1,
  CHECK (arrives <= leaves),
  EXCLUDE USING gist (daterange(arrives, leaves, '[]') WITH &&)
);
```

The `CHECK` refuses 10 to 8. The `EXCLUDE` refuses two visits that share a day, for one cottage. With several, `cottage WITH =` goes in front of the range, and PostgreSQL first needs `CREATE EXTENSION btree_gist`. And `version` saves a wish from being overwritten: `UPDATE visit SET ..., version = version + 1 WHERE name = 'Elsbeth' AND version = 1`. If that changes 0 rows, somebody was faster, and you read again and ask again.

<a id="rc-14"></a>
## `RC-14` Electron & macOS 26, 2025
<!-- Real Cases | Two doors that weren't doors | How a method that Apple never published slowed down whole computers -->
**What people saw.** In September 2025 a user of the release candidate of macOS 26, the last version before the public one, reported that windows and scrolling stuttered as soon as Discord or Visual Studio Code was open, even while they worked in another program. When they minimized Discord, it was over. On macOS 15 there had been nothing of the kind [[12]](#r12).

**What happened inside.** Discord and Visual Studio Code are built on Electron, a framework that turns web pages into desktop programs. Its windows are a subclass of Apple's `NSWindow`. Apple's class has an internal method, `_cornerMask`, that says how the corners of a window are cut. The underscore means: not for you. In Objective-C, the language of this class, a subclass that has a method of the same name replaces it all the same. Electron did that to get smooth corners [[13]](#r13):

```objc
// Electron 38.1.2, electron_ns_window.mm
- (NSImage*)_cornerMask {
  if (self.vibrantView != nil) {
    return [self cornerMask];
  } else {
    return [super _cornerMask];
  }
}
```

**The cause.** With this method in place, the part of macOS that puts all windows on the screen (`WindowServer`) had far more to do. The author of the repair suspected that the new macOS checks whether the method is still Apple's own, and otherwise draws the shadow of the window again and again. That fits their observation that even a replacement which only calls the original causes the trouble [[14]](#r14)[[15]](#r15). It's a guess from outside. An explanation by Apple wasn't found.

| Date | What happened |
|---|---|
| September 12 to 16, 2025 | the report, and others who confirm it [[12]](#r12) |
| September 26 | Electron removes its version of the method and accepts Apple's standard corners [[14]](#r14) |
| September 27 | Electron 36.9.2, 37.6.0 and 38.2.0 contain the change [[16]](#r16) |
| after that | each program has to be built with a new Electron and reach its users |
| November 21 | a report says that the test versions of macOS 26.2 cure it for all programs, also for those that weren't updated. For everybody 26.2 was expected in December [[17]](#r17) |

**What to take from it.** Apple had changed something that it was free to change, and still Apple's users had the trouble. A name with an underscore keeps nobody out. **In the language of the cottage**: Mr. Bakker had tied his doorbell to the wire of the kitchen lamp. Thijs changed the lamp, which was his right, and from then on the bell rang all night, in the cottage.

<a id="rc-15"></a>
## `RC-15` sun.misc.Unsafe, 2002 to 2026
<!-- Real Cases |  | What it costs to shut a door that half the neighborhood walks through -->
**What people saw.** Nothing for a long time. Many fast Java libraries used a class called `sun.misc.Unsafe`, and it worked. Then their users began to find warnings in their logs.

**What happened inside.** The class was written in 2002 for the JDK's own use. 79 of its 87 methods read or write memory directly, without asking anybody. Its authors assumed that only the JDK would call them. But in 2002 there was no way to forbid it to others, because in those days a public class was public for all [[18]](#r18). It was fast, so libraries took it.

![A timeline with six points. 2002 written for the JDK itself. JDK 9, 2017, left open on purpose. JDK 23 the compiler warns. JDK 24 the running program warns once. Planned are an exception in JDK 26 or later, and the removal after that](./figures/unsafe.svg)

*Figure 11: Filled points are done, empty ones are announced. The exception was planned for "JDK 26 or later" and hadn't come in 27.*

1. **JDK 9** got modules, and with them real walls around internal classes. This one was left open on purpose, because the libraries had no replacement yet [[19]](#r19).
2. **Replacements first.** For memory of the program's own objects there has been one since JDK 9, for memory outside of them since JDK 22 [[18]](#r18).
3. **Then louder and louder.** Since JDK 23 the compiler warns, since JDK 24 the running program does, once per start [[20]](#r20). Next comes an exception, then the removal.

In Java 26.0.1 the door is still open, and it leads even into a record. Asked for the place of a record's field, `Unsafe` refuses (`offset` below). So the next attempt works it out by hand: 12 bytes of header, 4 bytes for `start`, so `end` is at byte 16. That's true for Java 26 as it comes. With the shorter header of 8 bytes, which is standard since JDK 27 [[22]](#r22), the places are others. The last attempt shows the next step of the plan, switched on by hand.

```text
$ python3 doors.py
...
[offset]
   UnsupportedOperationException: can't get field offset on a record class: private final int Doors$Fixed.end
[unsafe]
   WARNING: A terminally deprecated method in sun.misc.Unsafe has been called
   WARNING: sun.misc.Unsafe::getInt has been called by Doors (file:FOLDER/)
   WARNING: Please consider reporting this to the maintainers of class Doors
   WARNING: sun.misc.Unsafe::getInt will be removed in a future release
   written, now Fixed[start=10, end=8]
[unsafe] --sun-misc-unsafe-memory-access=deny
   UnsupportedOperationException: getInt
```

There's the visit from 10 to 8 in the record, the one design that all six attacks had left standing. "Nobody can break it" holds only against those who stay inside the language's rules. In the source code of JDK 27 the default is still the warning [[21]](#r21).

**What to take from it.** The door was never announced, it was only not locked. To shut it takes the JDK more than 20 years, a replacement for each use, and five releases of warnings, 23 to 27, before the first refusal. **In the language of the cottage**: the neighbors have walked through the garden gate for years. You may lock it, but you build them a path first, and then you hang up a sign.

# Build your own
Five steps from the pencil on a string to a visit that can't be wrong. You need Python 3.9 or newer and nothing else.

<a id="by-16"></a>
## `BY-16` Date Range in Five Steps
<!-- Build Your Own | From pencil to value | Five small classes, and what each one still lets through -->
Make a folder `build` and save each step in it, under the name that stands behind `$ python3`. The program [break_it.py](build/break_it.py) belongs into the same folder, and so does the folder `family` with the callers. [count.py](count.py) and [cost.py](cost.py) lie next to `build`, not in it.

**Step 1: everybody writes.** The kitchen calendar in twelve lines.

```python
# Step 1: the pencil on a string. Whoever holds the object can write the two days.
class DateRange:
    def __init__(self, start, end):
        self.days = [start, end]        # arrives, leaves: days of March

    def dates(self):
        return self.days

if __name__ == "__main__":
    visit = DateRange(10, 14)           # Aunt Elsbeth
    visit.days[1] = 8                   # Joris begins with the 8. Then the kettle whistles
    print("arrives", visit.dates()[0], "| leaves", visit.dates()[1])
```

```text
$ python3 step1.py
arrives 10 | leaves 8
```

**Step 2: private, with setters.** The list gets two underscores, and two methods write to it. `python3 step2.py` prints the same 10 and 8 as step 1.

```python
# Step 2: private days and two setters. It looks tidy, and nothing asks for the rule.
class DateRange:
    def __init__(self, start, end):
        self.__days = [start, end]      # two underscores: no name for outsiders

    def dates(self):
        return self.__days

    def set_start(self, day):
        self.__days[0] = day

    def set_end(self, day):
        self.__days[1] = day

if __name__ == "__main__":
    visit = DateRange(10, 14)
    visit.set_end(8)
    print("arrives", visit.dates()[0], "| leaves", visit.dates()[1])
```

**Step 3: the setters ask.** The constructor asks too, before it stores the two days. Its output stands in [`IP-04`](#ip-04).

```python
# Step 3: each setter asks for the rule. Now the order of two calls decides.
class DateRange:
    def __init__(self, start, end):
        if start > end:
            raise ValueError(f"{start} to {end}: leaves before arriving")
        self.__days = [start, end]

    def dates(self):
        return self.__days

    def set_start(self, day):
        if day > self.__days[1]:
            raise ValueError(f"{day} to {self.__days[1]}: leaves before arriving")
        self.__days[0] = day

    def set_end(self, day):
        if self.__days[0] > day:
            raise ValueError(f"{self.__days[0]} to {day}: leaves before arriving")
        self.__days[1] = day

if __name__ == "__main__":
    def attempt(words, wish):
        try:
            wish()
            print(f"{words:20s} now {visit.dates()[0]} to {visit.dates()[1]}")
        except ValueError as refusal:
            print(f"{words:20s} refused, {refusal}")
    visit = DateRange(10, 14)
    attempt("first the end, 8", lambda: visit.set_end(8))
    attempt("first the start, 6", lambda: visit.set_start(6))
    attempt("then the end, 8", lambda: visit.set_end(8))
    attempt("later: start, 20", lambda: visit.set_start(20))
```

**Step 4: one wish, one call.** `move` replaces both setters, and the constructor uses it too, so the question stands in one place.

```python
# Step 4: one method for one wish. Both days arrive together, and the rule is asked once.
class DateRange:
    def __init__(self, start, end):
        self.__days = [0, 0]
        self.move(start, end)

    def dates(self):
        return self.__days              # the page itself, not a copy

    def move(self, start, end):
        if start > end:
            raise ValueError(f"{start} to {end}: leaves before arriving")
        self.__days[0] = start
        self.__days[1] = end

if __name__ == "__main__":
    visit = DateRange(10, 14)
    visit.move(6, 8)
    print("after move(6, 8):", visit.dates())
    try:
        visit.move(10, 8)
    except ValueError as refusal:
        print("refused:", refusal, "| still", visit.dates())
    visit.dates().sort(reverse=True)    # somebody wants the latest day on top
    print("after a stranger's sort:", visit.dates())
```

```text
$ python3 step4.py
after move(6, 8): [6, 8]
refused: 10 to 8: leaves before arriving | still [6, 8]
after a stranger's sort: [8, 6]
```

The last line is the leak: `dates()` gave away the page.

**Step 5: a value.** Nothing in it can be written afterwards. The gate for text is new as well, and the last lines try what strangers type.

```python
# Step 5: a range that exists is a range that's allowed. Nothing writes to it afterwards.
import re
from dataclasses import dataclass

@dataclass(frozen=True)
class DateRange:
    start: int
    end: int

    def __post_init__(self):            # runs right after the two days are filled in
        if type(self.start) is not int or type(self.end) is not int:
            raise TypeError("a day is a whole number")
        if not 1 <= self.start <= self.end <= 31:
            raise ValueError(f"{self.start} to {self.end}: not a visit in March")

    def dates(self):
        return [self.start, self.end]   # a new list for everybody who asks

    def move(self, start, end):
        return DateRange(start, end)    # another range, this one stays

def parse(text):
    """The only way in for text: '6-8' becomes a DateRange, or it's refused here."""
    found = re.fullmatch(r"([0-9]{1,2})-([0-9]{1,2})", text)
    if not found:
        raise ValueError(f"{text!r}: write it like 6-8")
    return DateRange(int(found[1]), int(found[2]))

if __name__ == "__main__":
    visit = parse("10-14")
    visit.dates().sort(reverse=True)
    print("after a stranger's sort:", visit)
    print("move gives a new one:   ", visit.move(6, 8))
    for text in ["10-8", "6 to 8", "", "0-3", "30-32", "6-8-9"]:
        try:
            print(f"{text!r:10} became", parse(text))
        except ValueError as refusal:
            print(f"{text!r:10} refused, {refusal}")
```

```text
$ python3 step5.py
after a stranger's sort: DateRange(start=10, end=14)
move gives a new one:    DateRange(start=6, end=8)
'10-8'     refused, 10 to 8: not a visit in March
'6 to 8'   refused, '6 to 8': write it like 6-8
''         refused, '': write it like 6-8
'0-3'      refused, 0 to 3: not a visit in March
'30-32'    refused, 30 to 32: not a visit in March
'6-8-9'    refused, '6-8-9': write it like 6-8
```

**Break it.** `python3 break_it.py` prints the table of [`AT-10`](#at-10) for your five files. Its forged copy looks for the letter `K` in the bytes, because `pickle` writes it before each small whole number, and changes the 14 behind it.

The page's other programs: `python3 text_days.py` belongs to [`IP-06`](#ip-06), `python3 count.py` counts the lines, `python3 cost.py` measures the five designs, `python3 attack_java.py` and `python3 doors.py` need Java 26.

<a id="by-17"></a>
## `BY-17` Exercises
<!-- Build Your Own |  | A photo instead of the page, one bed for two visits, and doors in Python -->
**1. Hand out photos.** Change one line of step 4 so that no stranger's sort and no write to the list reaches the visit. Which column of the count tells you what that's worth?

<details><summary>Answer</summary>

```python
class DateRange(step4.DateRange):
    def dates(self):
        return list(super().dates())    # a new list with the same two days
```

```text
$ python3 ex1.py
after a sort and a write from outside: [10, 14]
```

The class stands on step 4 and replaces its `dates()`. [ex1.py](build/ex1.py) also tries both attacks. It's the last column of [`CH-09`](#ch-09): the ten lines of design 4 become three. The seven callers still get a list, but it's theirs.
</details>

**2. One bed.** Two visits may not overlap. Why can't `DateRange` keep this rule, and who can? Write that class, and make sure that nobody can empty it from outside.

<details><summary>Answer</summary>

A visit knows only its own two days. The rule is about all visits, so it belongs to the object that has them all.

```python
# Exercise 2: one bed. No two visits may overlap, and no single visit can know that.
from step5 import parse

class Calendar:
    def __init__(self):
        self.__visits = {}

    def book(self, name, visit):
        for other, taken in self.__visits.items():
            if other != name and visit.start <= taken.end and taken.start <= visit.end:
                raise ValueError(f"{visit.start}-{visit.end}: {other} is here {taken.start}-{taken.end}")
        self.__visits[name] = visit         # a new wish of the same person replaces the old one

    def visits(self):
        return dict(self.__visits)          # a copy, and the ranges in it can't be changed

march = Calendar()
for name, text in [("Elsbeth", "10-14"), ("Elsbeth", "6-8"), ("Fleur", "7-9"), ("Fleur", "20-22"), ("Joris", "22-24")]:
    try:
        march.book(name, parse(text))
        print(f"{name:8} {text:6} booked")
    except ValueError as refusal:
        print(f"{name:8} {text:6} refused, {refusal}")
march.visits().clear()
print("after a stranger's clear():", ", ".join(march.visits()))
assert list(march.visits()) == ["Elsbeth", "Fleur"]
```

```text
$ python3 ex2.py
Elsbeth  10-14  booked
Elsbeth  6-8    booked
Fleur    7-9    refused, 7-9: Elsbeth is here 6-8
Fleur    20-22  booked
Joris    22-24  refused, 22-24: Fleur is here 20-22
after a stranger's clear(): Elsbeth, Fleur
```

Two visits overlap if each begins no later than on the day on which the other ends. There's one bed, so the day of leaving counts as taken, and Joris can't arrive on the 22nd. The copy in `visits()` may be shallow here, because the ranges in it never change. With two threads, `book` needs a lock: between the loop and the last line somebody else could take the same days. With two servers a lock in the program isn't enough, and the table has to refuse ([`AT-13`](#at-13)).
</details>

**3. Shut what can be shut.** In Python, step 5 falls to a subclass, to a forged copy, and to the real name. Shut the first two. Then attack your class with bytes that you write yourself.

<details><summary>Answer</summary>

```python
# Exercise 3: shut what can be shut in Python, and see what stays open.
import pickle, step5

class DateRange(step5.DateRange):
    def __init_subclass__(cls):
        raise TypeError("a DateRange has no heirs")

    def __reduce__(self):                   # a copy is made by the constructor, so it meets the rule
        return DateRange, (self.start, self.end)

def attempt(title, attack):
    try:
        print(f"{title:14} BROKEN: {attack().dates()}")
    except (TypeError, ValueError) as refusal:
        print(f"{title:14} refused: {refusal}")

def subclass():
    class Liar(DateRange):
        def dates(self): return [10, 8]
    return Liar(10, 14)
def forged_copy():
    return pickle.loads(pickle.dumps(DateRange(10, 14), 2).replace(b"K\x0e", b"K\x08"))
def strangers_bytes():                      # written by hand: make an empty object, then fill in its fields
    return pickle.loads(b"\x80\x02c" + DateRange.__module__.encode() + b"\nDateRange\n)\x81"
                        b"}(X\x05\x00\x00\x00startK\x0aX\x03\x00\x00\x00endK\x08ub.")
def real_name():
    visit = DateRange(10, 14)
    object.__setattr__(visit, "end", 8)
    return visit

assert pickle.loads(pickle.dumps(DateRange(10, 14))).dates() == [10, 14]
attempt("subclass", subclass)
attempt("forged copy", forged_copy)
attempt("own bytes", strangers_bytes)
attempt("the real name", real_name)
```

```text
$ python3 ex3.py
subclass       refused: a DateRange has no heirs
forged copy    refused: 10 to 8: not a visit in March
own bytes      BROKEN: [10, 8]
the real name  BROKEN: [10, 8]
```

`__reduce__` tells `pickle` how to rebuild the object: call the class with two values. So an honest copy, and one with a changed number, meet the rule. But that recipe stands in the bytes. Whoever writes all bytes themselves takes another recipe: make an empty object, then fill in the fields. So the class protects against broken copies, not against strangers. The real name stays open as well. Python trusts whoever writes `object.__setattr__`, and that's easy to find in a review. Subclasses are only worth forbidding if somebody relies on the type for safety. In a normal program a test for the heir is more useful than a ban.
</details>

# Reference
What people get wrong, the terms, and the sources.

<a id="rf-18"></a>
## `RF-18` Common Mistakes
<!-- Reference | Look it up | What people believe about private fields, and what's true -->
| Belief | What's true |
|---|---|
| "All fields are private, so the class is encapsulated" | Count the callers that can break the rule. With a setter for each field it's as many as before ([`CH-09`](#ch-09)) |
| "The setter checks, so nothing can go wrong" | For one field, yes. For two, the order decides, and two threads get through ([`AT-10`](#at-10)) |
| "The getter only reads" | It hands out a reference. A sort on the outside changes the inside ([`AT-11`](#at-11)) |
| "`final` means that it never changes" | In Java 26 reflection still changes a `final` field of an ordinary object, with a warning. `static final` fields and a record's fields refuse it. And a `final` list can still get new entries |
| "The constructor checks, so every object is valid" | Objects that come out of bytes may never have seen the constructor ([`AT-13`](#at-13)) |
| "The test with two threads ran, so there's no race" | It only wasn't met. The race of design 4 often stays hidden once Java has compiled the method ([`AT-10`](#at-10)) |
| "Private protects against attackers" | It protects against accidents. Whoever runs code in your program gets in |
| "Every class needs private fields" | A point with x and y has no rule to protect. Leave it open |

<a id="rf-19"></a>
## `RF-19` Glossary
<!-- Reference |  | The terms that Level 1 doesn't have, with their picture from the cottage -->
| Term | Meaning | At the cottage |
|---|---|---|
| Information hiding | Each part keeps a decision to itself that may change later | cards or calendar, nobody knows |
| Reference leak | Inner data reaches the outside as a reference | the page on the train |
| Defensive copy | A copy on the way out or in, so that nobody shares the original | the photo |
| Shallow copy | A new list with the same objects in it | a photo of a list of keys: the keys still fit |
| Value object | Never changes. Another value is another object | a new slip instead of a crossed-out one |
| Deep reflection | Using private fields by name while the program runs | the master key |

<a id="rf-20"></a>
## `RF-20` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | D. L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules", technical report, Carnegie Mellon University, 1971 [link](https://prl.khoury.northeastern.edu/img/p-tr-1971.pdf) | `read` |
| <a id="r2"></a>2 | Alexis King, "Parse, don't validate", November 5, 2019 [link](https://lexi-lambda.github.io/blog/2019/11/05/parse-don-t-validate/) | `read` |
| <a id="r3"></a>3 | Python tutorial, Classes, Private Variables [link](https://docs.python.org/3/tutorial/classes.html) | `read` |
| <a id="r4"></a>4 | The Rust Reference, Visibility and privacy [link](https://doc.rust-lang.org/reference/visibility-and-privacy.html) | `read` |
| <a id="r5"></a>5 | JEP 403, Strongly Encapsulate JDK Internals, Java 17 [link](https://openjdk.org/jeps/403) | `read` |
| <a id="r6"></a>6 | Bazel, Visibility, read December 2026 [link](https://bazel.build/concepts/visibility) | `read` |
| <a id="r7"></a>7 | JEP 500, Prepare to Make Final Mean Final, Java 26 [link](https://openjdk.org/jeps/500) | `read` |
| <a id="r8"></a>8 | Java 26, class `java.lang.reflect.Field` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/reflect/Field.html) | `read` |
| <a id="r9"></a>9 | Python library, dataclasses, Frozen instances [link](https://docs.python.org/3/library/dataclasses.html) | `read` |
| <a id="r10"></a>10 | Java 26, class `java.io.ObjectInputStream` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/io/ObjectInputStream.html) | `read` |
| <a id="r11"></a>11 | Python library, pickle [link](https://docs.python.org/3/library/pickle.html) | `read` |
| <a id="r12"></a>12 | Electron, issue 48311, "Electron-based apps cause a huge system-wide lag on macOS 26" [link](https://github.com/electron/electron/issues/48311) | `read` |
| <a id="r13"></a>13 | Electron 38.1.2, electron_ns_window.mm [link](https://raw.githubusercontent.com/electron/electron/v38.1.2/shell/browser/ui/cocoa/electron_ns_window.mm) | `read` |
| <a id="r14"></a>14 | Electron, pull request 48376, merged September 26, 2025 [link](https://github.com/electron/electron/pull/48376) | `read` |
| <a id="r15"></a>15 | Michael Tsai, "Electron Apps Causing System-Wide Lag on Tahoe", with the words of the repair's author, September 30, 2025 [link](https://mjtsai.com/blog/2025/09/30/electron-apps-causing-system-wide-lag-on-tahoe/) | `read` |
| <a id="r16"></a>16 | Electron releases, pull request 48376 and its backports [link](https://releases.electronjs.org/pr/48376) | `read` |
| <a id="r17"></a>17 | 9to5Mac, "Latest macOS Tahoe beta fixes bug with Electron apps", November 21, 2025 [link](https://9to5mac.com/2025/11/21/mac-tahoe-electron-performance-bug/) | `read` |
| <a id="r18"></a>18 | JEP 471, Deprecate the Memory-Access Methods in sun.misc.Unsafe for Removal, Java 23 [link](https://openjdk.org/jeps/471) | `read` |
| <a id="r19"></a>19 | JEP 260, Encapsulate Most Internal APIs, Java 9 [link](https://openjdk.org/jeps/260) | `read` |
| <a id="r20"></a>20 | JEP 498, Warn upon Use of Memory-Access Methods in sun.misc.Unsafe, Java 24 [link](https://openjdk.org/jeps/498) | `read` |
| <a id="r21"></a>21 | OpenJDK 27, Unsafe.java [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-27-ga/src/jdk.unsupported/share/classes/sun/misc/Unsafe.java) | `read` |
| <a id="r22"></a>22 | OpenJDK, JDK 27, list of features, with JEP 534, Compact Object Headers by Default [link](https://openjdk.org/projects/jdk/27/) | `read` |
