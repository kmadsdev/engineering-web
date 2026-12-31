<!-- HP-05.32 | deep | M -->
# Composition Over Inheritance
`HP-05.32` [Low-Level Design](../../README.md) › Design Principles › Coupling & Cohesion · about 64 minutes

There are two ways to make something new out of something that exists: let it descend from the old thing, or put it together from parts. The first way feels natural and ties your hands. After this page you can say why, count what each way costs, find the mistakes that a parent class hands down in silence, and tell when a parent is right all the same.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md). **Leads to**: [Strategy](../../behavioral-patterns/strategy/README.md), [Decorator](../../structural-patterns/decorator/README.md), [Entity Component Systems](../../../internet-platforms/game-engines/entity-component-systems/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">The Bath Duck That Has Wings</a></td><td>Why a painted sign says "not really"</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Cut Book</a></td><td>How thirty strips of paper make a thousand animals</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Strips to Parts</a></td><td>The same two ways in a program, their nine words, and where you met them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 15 minutes</td></tr>
    <!-- Two Ways -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Two Ways</h3>
    <h8>Inherit or hold</h8></td>
    <td nowrap><code>TW-04</code></td><td><a href="#tw-04">Being One or Having One</a></td><td>What the two ways look like in code, and what each one hands over</td></tr>
    <tr><td nowrap><code>TW-05</code></td><td><a href="#tw-05">Class Explosion</a></td><td>Why four abilities need sixteen classes or five</td></tr>
    <tr><td nowrap><code>TW-06</code></td><td><a href="#tw-06">Empty Overrides</a></td><td>What the sign "not really" does to everybody who calls the method</td></tr>
    <tr><td nowrap><code>TW-07</code></td><td><a href="#tw-07">A Figure Made of Parts</a></td><td>How to write parts, give them to a figure, and exchange one while the game runs</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>With or without a parent</h8></td>
    <td nowrap><code>CH-08</code></td><td><a href="#ch-08">When a Parent Is Right</a></td><td>One question that decides, and five cases in which inheritance wins</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Embedding, Delegation & Mixins</a></td><td>Languages that write the forwarding for you, and who wins if two names are the same</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- Inherited Surprises -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Inherited Surprises</h3>
    <h8>The same wishes, slowly</h8></td>
    <td nowrap><code>IN-10</code></td><td><a href="#in-10">Four Wishes</a></td><td>What each new figure costs in a family tree and in a box of parts</td></tr>
    <tr><td nowrap><code>IN-11</code></td><td><a href="#in-11">Counting Twice</a></td><td>Why a child counts six strips when three went in, and in how many cases it's wrong</td></tr>
    <tr><td nowrap><code>IN-12</code></td><td><a href="#in-12">Doors Past an Override</a></td><td>The opposite trap: a parent that never calls the method you replaced</td></tr>
    <tr><td nowrap><code>IN-13</code></td><td><a href="#in-13">A Door That Came Later</a></td><td>How a correct child turns wrong without a changed line</td></tr>
    <tr><td nowrap><code>IN-14</code></td><td><a href="#in-14">Self Problem</a></td><td>What a part can't do that a child can: change what the inner object says to itself</td></tr>
    <tr><td nowrap><code>IN-15</code></td><td><a href="#in-15">Lookup Order & Two Stomachs</a></td><td>Where a call is really looked up, and what two parents leave in memory</td></tr>
    <!-- Parts -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Parts</h3>
    <h8>Parts from below</h8></td>
    <td nowrap><code>PT-16</code></td><td><a href="#pt-16">Rows Instead of Objects</a></td><td>The four figures of the pond as bytes in three arrays</td></tr>
    <tr><td nowrap><code>PT-17</code></td><td><a href="#pt-17">Forwarding Cost</a></td><td>What one more call costs, in bytecode and in the finished machine code</td></tr>
    <tr><td nowrap><code>PT-18</code></td><td><a href="#pt-18">Behavior Traceability</a></td><td>Why nobody finds where an ability comes from, in deep trees and in loose parts</td></tr>
    <tr><td nowrap><code>PT-19</code></td><td><a href="#pt-19">Replace a Parent with a Part</a></td><td>Five steps from a child to a class with a part inside</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>What happened</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Dungeon Siege</a></td><td>169 components, and data files that make more than 7,300 kinds of objects</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">java.util.Stack</a></td><td>A stack that can be opened in the middle, and why it stays that way</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">React Hooks</a></td><td>Three tries at sharing a piece of behavior between parts of a web page</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 6 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>A small pond</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Four Steps to a Pond</a></td><td>From a family tree to parts, and a counter that survives its library's next version</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It & Exercises</a></td><td>The mistake that only parts can make, and four exercises with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Nine sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>Three sums and the words of this page, each with an image from the scene</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A grandfather paints animals, and a book from the flea market can do more than he can. No computer needed.

<a id="id-01"></a>
## `ID-01` The Bath Duck That Has Wings
<!-- The Idea | A scene | Why a painted sign says "not really" -->
Aristide paints animals for his granddaughter Juniper. He's careful and a little lazy. When she wants something new, he takes a picture that he already has and changes it.

On Monday she wants a duck. He has a bird, so he copies the bird and gives it a flat beak. Done, and it's a good duck: whatever he once got right about the bird, the legs and the wings, is right in the duck too.

On Wednesday she wants a duck for the bathtub, like the one on the edge of the tub. A bath duck is a duck. So he copies the duck, paints it yellow, and paints over the legs, because a bath duck has none.

![A yellow rubber duck with an orange beak floats in a glass bowl of water. On its side a wing is molded into the rubber](./figures/rubber-duck.jpg)

*Figure 1: Look at its side. There's a wing, molded in rubber. This duck has never flown and never will, but ducks have wings, so it got some. Photo: User:Nanda93, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Rubber_duck_in_glass_bowl_crop.jpg).*

"Can it fly?", asks Juniper. It's a fair question. It has wings because ducks have wings, and ducks have wings because birds have wings. Aristide could paint them over like the legs. But then he'd have to paint the duck's whole side again, so he puts a little sign across them: "not really".

![Three paintings in frames: a bird, a duck with a flat beak, and a yellow duck without legs whose wing is covered by a sign that says not really. Below, Juniper asks whether it can fly, it has wings. Aristide says he'll put a little sign there](./figures/paintings.svg)

*Figure 2: Each picture begins as a copy of the one before. The third one gets something that it shouldn't have, and a sign takes it back.*

The sign works, as long as everybody reads it. Somebody who only sees the outline from across the room will say: a duck, so it flies.

On Sunday Juniper wants a crocodile with wings. That's a hard one. He has a picture of a crocodile and one of a bird. Does he begin with the crocodile or with the bird? If he begins with the crocodile, he has to paint the wings again. If he begins with the bird, he has to paint nearly everything again. So he cuts both pictures in half and glues the halves together.

![A painted animal whose back half is a blue bird with a wing and whose front half is a green crocodile. A red dashed line marks where they're glued. Each half has a stomach, numbered 1 and 2. Juniper asks why it has two stomachs](./figures/crocodile.svg)

*Figure 3: Half a bird and half a crocodile make one animal with wings, and with two stomachs. Whoever wants to feed it has to know which one.*

Aristide didn't make a mistake in any single step. His way has one: **every new animal has to descend from an old one, and takes everything along**. That's wonderful for a blue duck and a green duck. It gets difficult when an animal needs a little from here and a little from there.

<a id="id-02"></a>
## `ID-02` The Cut Book
<!-- The Idea |  | How thirty strips of paper make a thousand animals -->
Juniper's other grandmother brings a book from the flea market. Each page is cut across twice, so that it falls into three strips: a head on top, a body in the middle, legs at the bottom. There are ten pages.

![A book of three strips, opened three times. First a duck's head on a green body with flat orange feet. Then the top strip is turned and shows a crocodile's head. Then the middle strip is turned and shows a body with wings](./figures/cut-book.svg)

*Figure 4: Two turns, and there's the crocodile with wings. Nobody had to paint it, and it has one body and so one stomach.*

Somebody once painted ten animals and cut them. That's 10 + 10 + 10 = 30 strips. But each head goes with each body, and each of these with each pair of legs: 10 × 10 × 10 = 1,000 animals. If Aristide painted one animal every evening, he'd need almost three years for as many.

And look at what happens when she wants something else. A bath duck? She turns to a body without wings, and no sign is needed. Another head on the same body? She turns one strip, and the other two stay where they are. Even an eleventh head is only one more strip, and at once there are 100 new animals.

The book isn't better at painting. It asks another question. Aristide asks: **what is it a kind of?** The book asks: **what is it made of?**

<a id="id-03"></a>
## `ID-03` From Strips to Parts
<!-- The Idea |  | The same two ways in a program, their nine words, and where you met them today -->
Programs are full of animals like these: figures in a game, buttons on a screen, kinds of bank accounts. Whoever writes the program describes each kind once, and that description is called a class. For a new kind there are the same two ways as in the scene. Either the new class descends from an old one and gets everything that it can do. Or it's put together from parts, and each part can do one thing. Here are both ways for the bath duck, which programs call a rubber duck.

![Two groups. On the left a family tree: RubberDuck is a Duck, Duck is a Bird, and RubberDuck has walk and fly crossed out. On the right a rubber duck has one part, Swim, while the parts Walk and Fly stay in the box](./figures/computer.svg)

*Figure 5: On the left the rubber duck inherits walking and flying and has to cancel both, as Aristide did with the legs and the wings. On the right it never got them.*

| In the scene | In the computer | In plain words |
|---|---|---|
| The description of a kind of animal | **Class** | It says what all things of this kind have and can do |
| "A duck is a bird with a flat beak" | **Inheritance** | A new class gets everything from an old one and adds something |
| The bird and the duck | **Parent** and **child** | The class that gives, and the one that receives |
| Painting a flat beak over the pointed one | **Override** | The child replaces one thing that it received |
| The sign "not really", and the legs painted over | **Empty override** | The child replaces an ability with nothing |
| A strip | **Part** | A small thing that can do one thing, and belongs to no kind of animal |
| Three strips make one animal | **Composition** | Something new is put together from parts |
| All strips are cut at the same height | **Interface** | The agreement about how a part has to look so that it fits |
| Turning one strip | **Exchange** | One part is replaced, and the others don't notice |

And the glued crocodile? That's a class with two parents. It gets both of them whole, and not half of each. So it can have the same thing twice, and then somebody has to say which one counts.

- **Where the picture stops being true.** A copied painting stays as it is. A child class isn't a copy: if somebody changes the parent next year, every child changes with it, untouched and unasked. The worst surprises come from there. The strips, for their part, fit because somebody cut all pages at the same height. In a program nobody has made the cut for you. Somebody has to decide what a part is, and that's the real work. A paper head also does nothing to a paper body. The parts of a program do things to each other: one part doubles a number, the next one takes 5 off, and it makes a difference which of them comes first. And in the book every animal has exactly one of each. In a program a figure may have no wings at all.
- **Where you've met it.** A lamp takes any bulb with the right thread, and nobody makes a kind of lamp for each bulb. A bicycle gets another saddle without becoming another bicycle. The sign "not really" you know from the button in an app that's there because all screens have it, and that does nothing on this one.

**In one breath**: If a new thing descends from an old one, it takes everything along, also what it shouldn't have, and taking after two old things at once is awkward. If it's put together from parts, it has only what you gave it, and any part can be exchanged. So take parts when several things vary, and keep a parent for the case in which the child really is one of them in everything.

How does such a part look in a program, who calls it, and when is the parent the better choice after all?

# Level 2: How it works
Juniper's animals have become a small game called Pond. A figure in it may walk, fly, swim or shoot. The players wish for new figures all the time, and somebody has to write them.

The words for this level. An **object** is one figure in the running program, and its **class** says what it has and can do. A **method** is something it can do: a named piece of program, called with `duck.fly()`. A **field** is a value that it carries, such as its name. Inside a method, Python calls the object that was asked `self`, and `__init__` is the method that runs when an object is made. A **subclass** is the child, and `class Duck(Bird)` in Python or `class Duck extends Bird` in Java names its parent. **To forward** a call, or to **delegate** it, means to hand it on to somebody who does the work. The **library** is code that somebody else writes and that you use, and a **framework** is a library that calls your code instead of the other way round. The **compiler** translates a program before it runs, and refuses it if something doesn't fit. A **wrapper** is an object that holds another one and stands in front of it.

![Two ways of a call. Left, being one: d.fly() reaches Duck, which has no fly, and goes on to the parent Bird, where fly is found. Right, having one: d.do("fly") reaches Figure, which looks into its parts and hands the call on to Fly](./figures/two-ways.svg)

*Figure 6: On the left the language looks for the method in the parent. On the right the figure itself hands the call on, to a part that somebody gave it.*

With parts, one wish of a player goes through these steps:

1. When the figure is made, it gets its parts: `Figure("duck", Walk(), Fly(), Swim())`.
2. A player presses "fly", and the game calls `duck.do("fly")`.
3. The figure looks whether it has a part for `fly`.
4. If it does, it forwards the call to the part, and the part does the work.
5. If it doesn't, the figure says so. No part, no ability, and no sign is needed.

## Reference pond
| Parameter | Value | Origin |
|---|---|---|
| Abilities | 4: walk, fly, swim, shoot | set |
| Figures wanted, in this order | duck, rubber duck, winged crocodile, drone that shoots | set |
| Possible combinations of the abilities | 2 × 2 × 2 × 2 = 16, one of them without any | calc |
| The drone's shots | 2 | set |
| The cut book | 3 strips a page, 10 pages, 30 strips, 1,000 animals | set, calc |

**set** is a value chosen for this page, **calc** is computed here. The programs count classes and calls. No time is measured on this page.

<a id="tw-04"></a>
## `TW-04` Being One or Having One
<!-- Two Ways | Inherit or hold | What the two ways look like in code, and what each one hands over -->
"A duck is a bird" is one sentence, and in code it does two things at once. The child **gets the parent's code**, and it **may be used wherever the parent may be used**. Composition separates the two: a part gives you its code, and nothing else.

```python
# Step 1: every animal is a class with a parent.
class Figure:
    def __init__(self, name):
        self.name = name

class Bird(Figure):
    def walk(self): return "walks"
    def fly(self): return "flies"

class Duck(Bird):
    def swim(self): return "swims"

class RubberDuck(Duck):
    def walk(self): return None         # not really
    def fly(self): return None          # not really

if __name__ == "__main__":
    for figure in (Duck("duck"), RubberDuck("rubber duck")):
        for ability in ("walk", "fly", "swim"):
            has = hasattr(figure, ability)
            print(f"{figure.name:12} {ability:5} has the method: {has}   does: {getattr(figure, ability)()}")
```

```text
$ python3 step1.py
duck         walk  has the method: True   does: walks
duck         fly   has the method: True   does: flies
duck         swim  has the method: True   does: swims
rubber duck  walk  has the method: True   does: None
rubber duck  fly   has the method: True   does: None
rubber duck  swim  has the method: True   does: swims
```

`Duck` never mentions walking or flying and can do both. That's what makes inheritance so tempting. The last class is Aristide's sign: `RubberDuck` replaces two methods with nothing.

| | Inheritance: is a | Composition: has a |
|---|---|---|
| Written as | `class Duck(Bird)` | `Figure("duck", Fly())` |
| What you get | everything the parent has, now and later | what you hand on, and nothing else |
| When it's fixed | when the program is written | when the object is made, and it can change later |
| How many sources | one parent in Java, C# and Swift | as many parts as you like |
| Who may use it | everybody who wants the parent | only who knows the new class, or an interface that it fulfills |
| Work for you | hardly any | one line for each call that you hand on |

Who owns a part, and what happens to it when the whole ends, is another question. [Composition](../../class-relationships/composition/README.md) answers it. Here it's about where an ability comes from.

The advice is old. In 1994 the book *Design Patterns* put it into one line, "Favor object composition over class inheritance" [[1]](#r1). One of its authors, Erich Gamma, still explained it in an interview eleven years later [[27]](#r27). It says favor, not "never inherit".

Sources: [[1]](#r1)[[27]](#r27)

<a id="tw-05"></a>
## `TW-05` Class Explosion
<!-- Two Ways |  | Why four abilities need sixteen classes or five -->
The book had 30 strips for 1,000 animals because the strips multiply. With a family tree it's the classes that multiply. Each ability can be there or not, independently of the others. So every new ability doubles the number of possible figures.

By hand, for the four abilities of the pond: one figure can do nothing, 4 can do one thing, 6 can do two, 4 can do three, and 1 can do everything. 1 + 4 + 6 + 4 + 1 = **16 classes**. With parts it's one class for each ability and one for the figure, 4 + 1 = **5**.

This program doesn't compute a formula. It really builds the classes, and checks for each one that it can do exactly what it should:

```text
$ python3 wishes.py explode
abilities  classes  methods written  with parts: classes
        1        2                1                    2
        2        4                3                    3
        3        8                7                    4
        4       16               15                    5
        5       32               31                    6
        6       64               63                    7
        7      128              127                    8
        8      256              255                    9
```

![Two curves over 1 to 8 abilities. Classes for every combination rise from 2 to 256. Classes with parts rise from 2 to 9 and look flat. At 4 abilities it's 16 against 5](./figures/explosion.svg)

*Figure 7: Up to three abilities the difference hardly matters. After that, one way doubles with each ability and the other adds one. Built and counted by wishes.py.*

- **The third column is the one that hurts.** With one parent per class and no empty overrides, each class adds one method to its parent. So for 4 abilities somebody writes 15 methods although there are only 4 different ones. In this tree `ability3` stands in 8 classes, word for word. A mistake in it has to be repaired 8 times.
- **You never need all combinations.** Nobody wants all 16 figures, and the four wanted ones need fewer classes. The curve shows where the trouble comes from, not what your project will have. [Four Wishes](#in-10) counts the real case.
- **It takes two things that vary independently.** If only one thing varies, say five kinds of ducks that differ in color, there's nothing to multiply.

<a id="tw-06"></a>
## `TW-06` Empty Overrides
<!-- Two Ways |  | What the sign "not really" does to everybody who calls the method -->
The sign over the wings is a method that does nothing. In [Being One or Having One](#tw-04) you saw its output: the rubber duck **has** the method `fly`, and calling it gives `None`. No error, no message. The figure just stays where it is.

Why is this bad, if it works? Because the promise is made in one place and taken back in another. Everybody who writes `def migrate(bird): bird.fly()` relies on `Bird`. They can't know that somebody, in another file and a year later, made a bird that doesn't.

There are three ways to write the sign, and each one hurts somebody else:

| The child's `fly` | Who notices, and when |
|---|---|
| does nothing | nobody. The flock arrives in the south and one is missing |
| raises an error | the player, in the middle of the game |
| returns `False` | whoever checks the result, so nobody who wrote code before the rubber duck existed |

**What to do instead.** Move the promise to where it's true. The rubber duck gets no part `Fly`, and `can("fly")` says so before anybody calls. If you must stay with classes, then `fly` doesn't belong in `Bird`, because not every bird in this game flies. The rule behind it has its own name, [Liskov Substitution](../../solid/liskov-substitution/README.md): wherever the parent works, a child must work too, so it has to keep all of the parent's promises. For abilities that only some have, see [Optional Interfaces](../../building-blocks/interfaces/README.md#bc-18).

**The test for your own code**: search for overrides whose body is empty, returns a constant "no" or only throws "not supported". Each one is a child that isn't one.

<a id="tw-07"></a>
## `TW-07` A Figure Made of Parts
<!-- Two Ways |  | How to write parts, give them to a figure, and exchange one while the game runs -->
Now the cut book in code. All parts agree on two things, and this is the height at which the pages are cut: each has a name for its ability, and a method `run()`.

```python
# Step 2: every ability is a part, and a figure is a name with a few parts.
class Walk:
    ability = "walk"
    def run(self): return "walks"

class Fly:
    ability = "fly"
    def __init__(self, how="with wings"): self.how = how
    def run(self): return f"flies {self.how}"

class Swim:
    ability = "swim"
    def run(self): return "swims"

class Shoot:
    ability = "shoot"
    def __init__(self, shots): self.shots = shots
    def run(self):
        if self.shots <= 0: return "clicks, empty"
        self.shots -= 1
        return f"shoots, {self.shots} left"

class Figure:
    def __init__(self, name, *parts):
        self.name, self.parts = name, {}
        for part in parts: self.add(part)

    def add(self, part):
        if part.ability in self.parts:
            raise ValueError(f"{self.name} already has a part for {part.ability}")
        self.parts[part.ability] = part

    def can(self, ability): return ability in self.parts

    def do(self, ability):
        if not self.can(ability): return f"{self.name} can't {ability}"
        return f"{self.name} {self.parts[ability].run()}"

def pond():
    return [Figure("duck", Walk(), Fly(), Swim()),
            Figure("rubber duck", Swim()),
            Figure("winged crocodile", Walk(), Fly(), Swim()),
            Figure("drone", Fly("with propellers"), Shoot(2))]

if __name__ == "__main__":
    for figure in pond():
        print("; ".join(figure.do(a) for a in ("walk", "fly", "swim", "shoot")))
```

```text
$ python3 step2.py
duck walks; duck flies with wings; duck swims; duck can't shoot
rubber duck can't walk; rubber duck can't fly; rubber duck swims; rubber duck can't shoot
winged crocodile walks; winged crocodile flies with wings; winged crocodile swims; winged crocodile can't shoot
drone can't walk; drone flies with propellers; drone can't swim; drone shoots, 1 left
```

- **A new kind of figure is a line, not a class.** The rubber duck is `Figure("rubber duck", Swim())`. This line could stand in a file that a designer edits, and a real game did just that: [Dungeon Siege](#rc-20).
- **A part has its own values.** `Shoot(2)` counts its shots itself, and `Fly` knows how it flies. The figure doesn't have to know.
- **Two parts for the same ability are refused, loudly.** With a glued crocodile one of the two `walk` methods wins in silence. Here somebody has to decide.

And Juniper's turning of a strip:

```python
# Step 3: a part is exchanged while the program runs.
from step2 import Figure, Fly, Swim

def take(figure, ability):
    if not figure.can(ability):
        raise ValueError(f"{figure.name} has no part for {ability}")
    return figure.parts.pop(ability)

if __name__ == "__main__":
    toy = Figure("rubber duck", Swim())
    print("bought:     ", toy.do("fly"))
    toy.add(Fly("with a propeller"))
    print("one part in:", toy.do("fly"))
    old = take(toy, "fly")
    toy.add(Fly("with paper wings"))
    print("exchanged:  ", toy.do("fly"))
    print("same object, same name:", toy.name, "- the old part flew", old.how)
    try:
        toy.add(Fly())
    except ValueError as error:
        print("refused:    ", error)
```

```text
$ python3 step3.py
bought:      rubber duck can't fly
one part in: rubber duck flies with a propeller
exchanged:   rubber duck flies with paper wings
same object, same name: rubber duck - the old part flew with a propeller
refused:     rubber duck already has a part for fly
```

The object stays the same, so everybody who knew this rubber duck still knows it. With inheritance you'd have to make a new object of another class and give it to everybody who held the old one. If the parts that you exchange are different ways to do one job, that's the pattern [Strategy](../../behavioral-patterns/strategy/README.md).

**What it costs you.** The type no longer says what a figure can do. `do` only answers "can't fly", and whoever ignores the answer loses a duck as silently as before. So ask `can` first. Where flying is required, demand it as a type: a small interface with the one method `fly`, which only things that fly fulfill, as in [Interfaces](../../building-blocks/interfaces/README.md). And somebody has to put the figures together. That code has to be somewhere, and a forgotten part shows only when it's called. So keep all recipes in one place, as `pond()` does, and test there that each figure has what it needs.

<a id="ch-08"></a>
## `CH-08` When a Parent Is Right
<!-- Choosing | With or without a parent | One question that decides, and five cases in which inheritance wins -->
Aristide's way was wonderful for the blue duck and the green duck. So when is a child really one? One question decides:

> Would you pass the child everywhere the parent goes, today **and after the parent's next version**?

```mermaid
flowchart TB
    A["Is the child one of them,<br/>in everything the parent promises?"] -->|no| P["Hold it as a part"]
    A -->|yes| B["Do two or more things<br/>vary independently?"]
    B -->|yes| P
    B -->|no| C["Do you write the parent too, or does<br/>it say in writing how to extend it?"]
    C -->|no| P
    C -->|yes| I["Inherit"]
```

*Figure 8: Three ways lead to a part and only one to a parent. The third question is the one that's usually forgotten.*

| Inheritance wins | Because |
|---|---|
| The parent was made for it, and its manual says which methods to write | Java's `AbstractList` asks for two, `get` and `size`, and gives you a whole list that can be read [[2]](#r2) |
| A small, closed family in one file, for example the four kinds of a payment | you change parent and children together, and nobody else inherits |
| Kinds of errors | whoever catches the parent wants to catch all children. That's "used everywhere the parent goes" and nothing else |
| The framework demands it | React, a framework for web pages, builds a page from components. One that catches the errors of others still has to be a child of its class `Component` [[3]](#r3) |
| The child should have all 30 methods of its parent, also those that come later, and the parent is yours or says how to extend it | then 30 forwarding lines are only 30 places for a mistake |

And here **composition loses**, even if the principle says otherwise:

- **Only one thing varies, and it's settled.** Five ducks that differ only in how they quack: that's a parent and five children, or a duck, an interface for quacking and five parts. One more name to know, and nothing gained.
- **Others want the parent's type.** A function that wants a set, a collection in which each thing is once, doesn't take your class with a set inside, unless you also write all methods that a set has to have.
- **The object is compared.** In Java `a.equals(b)` asks whether two objects say the same. A set says yes only to other sets, and your wrapper isn't one. [Replace a Parent with a Part](#pt-19) runs into it.

If you inherit, say so: mark every other class as closed (`final` in Java, `sealed` in C#). The compiler then refuses every child of it. Then a parent is a decision and not an accident.

Sources: [[2]](#r2)[[3]](#r3)

<a id="ch-09"></a>
## `CH-09` Embedding, Delegation & Mixins
<!-- Choosing |  | Languages that write the forwarding for you, and who wins if two names are the same -->
Composition has one tiresome side: for each call that you hand on, you write a line that says only "you do it". Some languages write these lines for you. You don't need to know any of them, the idea fits into plain words.

Say a drone has a motor, and the motor can start. In the language Go you write the motor into the drone without giving it a name of its own. From then on you can say `drone.Start()`, and the compiler has added the line that hands the call to the motor. This is called **embedding**. Kotlin has the little word `by` for it: "a loud duck is a duck, and this inner duck answers for it, except where I write something myself". It looks like inheritance, and isn't: the motor and the inner duck are parts.

What if a drone has two motors, and both have a method called `Start`? Then `drone.Start()` could mean either of them. Each language decides differently. If you use one of these, read its row. (Go, Kotlin and Rust weren't run for this page, their rows follow the manuals.)

| Way | What it really is | Two parts bring the same name |
|---|---|---|
| Go, embedding | a field, and forwarding written by the compiler | an error, but only if somebody uses the name [[4]](#r4) |
| Kotlin, `by` | a field, and forwarding written by the compiler [[5]](#r5) | if two interfaces bring code for the same method, the manual demands your own version [[28]](#r28). Two `by` with the same name weren't tried |
| Python, mixin: `class A(Swims, Flies)` | real inheritance from several parents. A **mixin** is a small class that's only written to be added as a further parent | the first in the list wins, in silence |
| Rust, trait with default methods | an interface that brings code but no fields | the caller has to say which one is meant [[6]](#r6) |
| Java, `default` methods | the same: code, but no fields | the class has to write its own, or it doesn't compile |

**The line that matters** is in Go's manual: when `drone.Start()` runs, it runs on the `Motor` inside and not on the `Drone` [[4]](#r4). So the motor sees only its own fields and calls only its own methods. It doesn't know who holds it. What follows from that is the [Self Problem](#in-14).

**Mixins** are Aristide's glue. They solve "a little from here and a little from there", but everything ends up in one object with one set of names. A post on React's blog from 2016 tells what comes of it: two mixins bring the same name and can't be used together, and nobody sees who needs whom [[7]](#r7). [React Hooks](#rc-22) tells how it went on.

What happens inside, when the parent and the child meet in one object, and why can a child count wrong although each of its lines is right?

Sources: [[4]](#r4)[[5]](#r5)[[6]](#r6)[[7]](#r7)[[28]](#r28)

# Level 3: Under the hood
What a parent hands down that nobody asked for, shown with real classes of Java, Python and C++, and what parts look like in memory.

| Machine and versions | |
|---|---|
| Java | OpenJDK 26.0.1. `java.py` compiles and starts all Java programs of this page |
| Python | 3.9.6 and 3.15.3, the outputs that name no version are the same in both |
| C++ | Apple clang 21, C++17, arm64 |
| Not run here | Go, Kotlin, Rust, React: what's said about them follows their manuals |

<a id="in-10"></a>
## `IN-10` Four Wishes
<!-- Inherited Surprises | The same wishes, slowly | What each new figure costs in a family tree and in a box of parts -->
Monday's duck, Wednesday's bath duck, Sunday's crocodile, and now a fourth wish: a drone that shoots. Both programs fulfill all four. Look at what each wish leaves behind.

![Slow motion in eight steps. On the left a family tree grows from 3 to 4, 6 and 7 classes, with 0, 2, 2 and 3 emptied methods. On the right the box of parts stays at 4 classes for three wishes and grows to 5 with the part Shoot](./figures/wishes.svg)

*Figure 9: Each wish first in the tree, then in the box of parts. Counted by wishes.py.*

| Wish | In the tree | Classes, emptied methods | With parts | Classes |
|---|---|---:|---|---:|
| Monday: a duck | `Bird` walks and flies, `Duck` adds swimming | 3, 0 | the figure, `Walk`, `Fly`, `Swim` | 4 |
| Wednesday: a rubber duck | child of `Duck`, walk and fly emptied | 4, 2 | one figure with `Swim` | 4 |
| Sunday: a winged crocodile | `Crocodile`, then a child of `Crocodile` and `Bird` | 6, 2 | one figure with three parts | 4 |
| Next: a drone that shoots | `fly` lives in `Bird`, so the drone is a bird that can't walk | 7, 3 | the new part `Shoot` | 5 |

```text
$ python3 wishes.py
after the wish        classes  written  emptied | with parts: classes
duck                        3        3        0 |                   4
rubber duck                 4        3        2 |                   4
winged crocodile            6        5        2 |                   4
drone that shoots           7        6        3 |                   5
```

- **After the first wish the tree is smaller**, 3 classes against 4. If the wishes had ended on Monday, the tree would have been the better program. Parts pay off with the second thing that varies.
- **The drone shows how a tree goes bad.** Nobody believes that a drone is a bird. But `fly` is written there, and writing it again would be a copy. The other way out is to move `fly` up into `Figure`, and then every figure can fly, on paper. Each step is sensible, and after some years the class at the top can do everything.
- **The program with parts also got a new class**, for shooting. That's how it should be: a really new ability needs new code. The difference is that from now on everybody can have it, the duck too.

<a id="in-11"></a>
## `IN-11` Counting Twice
<!-- Inherited Surprises |  | Why a child counts six strips when three went in, and in how many cases it's wrong -->
A program wants to know how many strips were ever put into a set. (A set is a collection that keeps each thing once.) Java has `HashSet`. So somebody writes a child that counts in `add` and in `addAll`, and hands both on to the parent. Each line is right. The example follows one in Joshua Bloch's book *Effective Java* [[8]](#r8).

```java
    static class CountsBoth extends HashSet<String> implements Counter {
        private int count;
        @Override public boolean add(String e) { count++; return super.add(e); }
        @Override public boolean addAll(Collection<? extends String> c) { count += c.size(); return super.addAll(c); }
        public int count() { return count; }
    }
```

Three strips go in, and the counter says 6.

![A sequence. The caller calls addAll with three strips on the child, count becomes 3. The child calls super.addAll. The parent calls add three times, each call lands in the child, and count goes to 4, 5 and 6](./figures/twice.svg)

*Figure 10: Steps in order, not in time. The parent does its work with `add`, and `add` belongs to the child now.*

The cause stands in Java's own source, in `AbstractCollection`, a grandparent of `HashSet` [[9]](#r9):

```java
public boolean addAll(Collection<? extends E> c) {
    boolean modified = false;
    for (E e : c)
        if (add(e))            // this.add, and "this" is the counting child
            modified = true;
    return modified;
}
```

**The parent calls itself, and doesn't know that somebody stands in between.** This is called a self-call, and it's the center of the whole subject: a child doesn't only depend on what its parent does, but on **how** it does it. It can even happen before the child is finished: `new HashSet<>(start)` calls `addAll`, and so your `add`, while your own fields are still empty. [Classes & Objects](../../building-blocks/classes-objects/README.md#ol-17) shows that trap.

How often is that wrong? The program tries it instead of guessing: eight different calls (add one of two strips, `addAll` with 0, 1 or 2 strips, remove one), in every sequence of one to four calls. That's 8 + 64 + 512 + 4,096 = 4,680 sequences, each compared with a plain count of what was handed in.

```text
$ python3 java.py counting
three strips in one addAll: size 3, counted 6
sequences of 1 to 4 calls: 4680
wrong: child, counts in both 3900 | child, counts in add 0 | set inside 0
too many by 0: 780
too many by 1: 1172
too many by 2: 1250
too many by 3: 832
too many by 4: 434
too many by 5: 158
too many by 6: 45
too many by 7: 8
too many by 8: 1
```

![Bars: 780 sequences are right, 1,172 are too high by 1, 1,250 by 2, 832 by 3, 434 by 4, 158 by 5, 45 by 6, 8 by 7 and 1 by 8](./figures/errors.svg)

*Figure 11: The child that counts in both methods is right in 780 of 4,680 sequences. Counted by Counting.java.*

- **Right only if `addAll` brings nothing.** Five of the eight calls hand nothing over through `addAll`: 5 + 25 + 125 + 625 = 780. All others are wrong, 3,900 of 4,680. The error is exactly the number of strips that came through `addAll`, so the last row is four calls with two strips each: 8 too many.
- **A test with `add` alone finds nothing.** That's why the bug lives long.
- **Counting only in `add` is right today**, in all 4,680. But it rests on the sentence "`addAll` calls `add`". Java's manual states it for `AbstractCollection`, in a paragraph on how this implementation works [[9]](#r9). If your parent's manual has no such paragraph, you're relying on a habit.
- **The set inside is right in all 4,680, whatever the parent does.** The inner set calls its own `add`, and the counter stands outside.

Sources: [[8]](#r8)[[9]](#r9)

<a id="in-12"></a>
## `IN-12` Doors Past an Override
<!-- Inherited Surprises |  | The opposite trap: a parent that never calls the method you replaced -->
In Java the parent called the child too often. Python's own dictionary has the opposite trap: it doesn't call the child at all. (A dictionary, `dict`, stores values under keys.) Suppose every key should be written in small letters. So a child replaces the method behind `d[key] = value`:

```python
class Lower(dict):
    def __setitem__(self, key, value): super().__setitem__(key.lower(), value)
```

Six doors lead into a dictionary. The program puts the key `A` in through each, and looks whether `a` or `A` lies inside:

```text
$ python3 doors.py
key A goes in by        child of dict  child of UserDict
d[key] = value                a               a
d.update(...)                 A               a
d.setdefault(...)             A               a
Lower({...})                  A               a
d |= {...}                    A               A
Lower.fromkeys(...)           a               a
```

```text
$ python3 doors.py /usr/bin/python3 /opt/homebrew/bin/python3
Python 3.9.6 a A A A A a
Python 3.15.3 a A A A A a
```

(The second call takes any Pythons that you name, and prints the column of the child of `dict` as one row.)

- **Four of six doors lead past the override**, in both versions, and one of them is the front door: `Lower({"A": 1})`. No error is raised, and later a search for `a` finds nothing.
- **There's no rule.** `update` ignores the child, `fromkeys` calls it. The authors of PyPy, another Python, had to find out what to imitate. Their manual says that CPython officially has no rule at all for when such a method is called [[10]](#r10).
- **`UserDict` is Python's own answer**, a dictionary with a `dict` inside, made to have children. It closes three doors and leaves one open: `|=` writes straight into the inner `dict`. Its source shows it: `self.data |= other` [[11]](#r11).
- **What closes all of them** is a class of your own that holds a dictionary and lets in only what you wrote. `|=` then is an error instead of a hole. That's exercise 3.

So a child can be wrong because the parent calls too much, and because it calls too little. **Which of the two happens isn't visible from outside.**

Sources: [[10]](#r10)[[11]](#r11)

<a id="in-13"></a>
## `IN-13` A Door That Came Later
<!-- Inherited Surprises |  | How a correct child turns wrong without a changed line -->
"Counting only in `add` is right today." Here's tomorrow. This child of `LinkedHashSet` (a set that remembers the order) was written for Java 17. There, `add` and `addAll` were the ways to put something in, and both end in `add`:

```python
CHILD = """import java.util.*;
public class CountingSet extends LinkedHashSet<String> {
    private int count;
    @Override public boolean add(String e) { count++; return super.add(e); }
    public int count() { return count; }
}"""
```

In 2023, Java 21 gave its ordered collections new methods, among them `addFirst` [[12]](#r12). In `LinkedHashSet` it doesn't call `add`. It goes straight to the map inside [[13]](#r13):

```java
public void addFirst(E e) {
    map().putFirst(e, PRESENT);
}
```

```text
$ python3 java.py door
the child, compiled for Java 17: fine
a caller of addFirst, for Java 17: cannot find symbol
a caller of addFirst, for today's Java: fine
[head, body, legs, tail] size 4, counted 3
a list inside, but as a child of AbstractList, addFirst never written: [head, body]
```

Four strips are in the set, and three are counted. The child wasn't changed, it wasn't even compiled again. **Its parent got a new door, and the child inherited it open.**

This has a name, the **fragile base class problem**: a parent can't change safely without knowing all its children. Mikhajlov and Sekerinski studied it in 1998: a new version of the parent that looks acceptable may damage children that its authors know nothing about [[14]](#r14). With a library that's the normal case.

What would a class with a set inside do? If it writes each method itself, it has no `addFirst`. Whoever calls it gets an error from the compiler, and somebody decides. The new door is closed until you open it. **That holds only as long as nobody forwards for you.** The last line of the output is a class that holds a list, but descends from `AbstractList`: it got `addFirst` unasked, because the interface `List` brings the code along. Embedding in Go hands on new methods too.

That's the real difference:

| The parent's next version | The child | The class that holds it, and forwards by hand |
|---|---|---|
| gets a new method | has it too, unchecked | doesn't have it |
| stops calling its own `add` in `addAll` | one that counts only in `add` misses things, without a message | counts right |
| gets a method with your method's name, but another result type | doesn't compile any more | doesn't notice |
| gets a method with your method's name, parameters and result type | yours replaces it in silence, also for the parent's own calls, though you wrote it for something else | doesn't notice |
| changes what `add` means | is wrong | **is wrong too**: parts don't protect against this one |

Whether the second row is only theory, [Step 4](#by-23) tries with a library of its own.

Sources: [[12]](#r12)[[13]](#r13)[[14]](#r14)

<a id="in-14"></a>
## `IN-14` Self Problem
<!-- Inherited Surprises |  | What a part can't do that a child can: change what the inner object says to itself -->
For counting it was a blessing that the inner set doesn't know its holder. Sometimes you want the opposite. A duck greets by calling its own `sound()`. A loud duck should replace only the sound.

```python
class Duck:
    def sound(self): return "quack"
    def greet(self): return f"{self.sound()}, I'm here"     # calls itself

class LoudChild(Duck):
    def sound(self): return "QUACK"

class LoudWrapper:
    def __init__(self, duck): self.duck = duck
    def sound(self): return "QUACK"
    def greet(self): return self.duck.greet()               # the duck inside knows no wrapper

class AskingDuck:
    def __init__(self, voice): self.voice = voice           # the voice is a part, and it's named
    def greet(self): return f"{self.voice()}, I'm here"
```

```text
$ python3 own_calls.py
child            QUACK, I'm here
wrapper          quack, I'm here
voice as a part  QUACK, I'm here
```

The child replaces `sound`, and the parent's `greet` uses it. The wrapper replaces `sound` too, but `greet` runs inside the inner duck, and there "self" is the inner duck. It quacks as it always did. Henry Lieberman described this difference as early as 1986: in his delegation the call takes along who was asked first, and whoever helps comes back to that object with every further question [[15]](#r15). The forwarding on this page forgets it. Go's manual warns of it, and Kotlin's says that a member you override can't be reached by the object inside [[4]](#r4)[[5]](#r5).

So the same mechanism is a trap and a tool:

| You want | Then |
|---|---|
| your version to be used everywhere, also by the parent's own code | a child, if the parent's manual names this method as made to be replaced |
| to be independent of what happens inside | a wrapper |
| one behavior to vary, inside the object | neither: make it a part that the object asks. That's the last row, `voice as a part` |

The third way is the best of the three if you may change the class. It turns a secret ("I call `sound` internally") into an agreement that stands in the constructor.

Sources: [[4]](#r4)[[5]](#r5)[[15]](#r15)

<a id="in-15"></a>
## `IN-15` Lookup Order & Two Stomachs
<!-- Inherited Surprises |  | Where a call is really looked up, and what two parents leave in memory -->
Back to Sunday's crocodile, now as a real object in Python. This is all there is of it:

```text
$ python3 chain.py
its own fields: {'x': 3.0, 'y': 4.0}
searched in this order: WingedCrocodile > Crocodile > Bird > Figure > object
  walk  found in Crocodile, hidden: Bird
  fly   found in Bird
  swim  found in Crocodile
  shoot nowhere: AttributeError
```

The object itself holds two numbers. Its abilities lie in the classes, and Python searches them in the printed order, its **method resolution order** [[16]](#r16). The first hit wins. `Bird` has a `walk` too, and nobody ever sees it: no warning. If the class had been written with `Bird` first, it would walk like a bird.

Java searches by the same principle with only one chain: first the object's class, then its parent, then the parent's parent, and only then the interfaces [[17]](#r17). That's the rule. A running Java needn't walk this way for each call: OpenJDK keeps a table with each class, in which every method has its fixed place, and a child's table holds its own version in the same place [[29]](#r29).

And the stomachs? In C++ they're really there. `Animal` has a field `stomach`, `Crocodile` and `Bird` are its children, and `Winged` descends from both:

```cpp
struct Animal { int stomach = 0; };
struct Crocodile : Animal { void eat_fish() { stomach += 1; } };
struct Bird : Animal { void eat_seeds() { stomach += 1; } };
struct Winged : Crocodile, Bird {};
```

```text
$ python3 stomachs.py
plain:   8 bytes, stomachs 1 and 1
virtual: 24 bytes, one stomach 2
w.stomach: non-static member 'stomach' found in multiple base-class subobjects of type 'Animal'
```

![Left, 8 bytes with two stomachs of value 1 at offsets 0 and 4. Right, 24 bytes with two table pointers at 0 and 8, one stomach of value 2 at 16, and 4 empty bytes](./figures/stomachs.svg)

*Figure 12: The glued animal ate twice, and each stomach got one meal. With a shared grandparent there's one stomach. The object pays 16 bytes for two pointers to lookup tables, which say where the shared stomach lies, and 4 bytes for filling up.*

- **8 bytes, two stomachs.** `eat_fish` fills one, `eat_seeds` the other. Whoever asks for "the" stomach gets an error from the compiler, and that's the lucky case. Through a method you get one of them, and no hint.
- **`virtual` repairs it**, if the authors of `Crocodile` and `Bird` wrote it beforehand. The author of `Winged`, who has the problem, can't.
- **Python would have one stomach** for both, because an object has only one field of a name. Then two parents write into it, and neither knows about the other.
- **Java allows only one parent class**, so this can't happen there. The price is Aristide's: the wings have to be written again, or become a part.

Sources: [[16]](#r16)[[17]](#r17)[[29]](#r29)

<a id="pt-16"></a>
## `PT-16` Rows Instead of Objects
<!-- Parts | Parts from below | The four figures of the pond as bytes in three arrays -->
If a figure is only a name with parts, does it have to be an object at all? Turn the table around: not each figure with its parts, but each kind of part with its figures. Then a figure is only a number: duck 0, rubber duck 1, winged crocodile 2, drone 3.

```text
$ python3 chain.py rows
position: x, y   (32 bytes)
  00  00 00 80 3f  00 00 80 3f
  08  00 00 00 40  00 00 80 3f
  10  00 00 40 40  00 00 80 40
  18  00 00 a0 40  00 00 a0 40
wings: figure, speed   (24 bytes)
  00  00 00 00 00  00 00 00 40
  08  02 00 00 00  00 00 c0 3f
  10  03 00 00 00  00 00 00 41
weapon: figure, shots   (8 bytes)
  00  03 00 00 00  02 00 00 00
can fly: duck, winged crocodile, drone
the rubber duck gets a propeller: wings 24 -> 32 bytes, no new class
```

![Three arrays. Position has four rows, one per figure. Wings has the rows 0, 2 and 3, and a highlighted new row for figure 1. Weapon has one row, figure 3 with 2 shots](./figures/rows.svg)

*Figure 13: "Can it fly?" has become "is there a row?". Nobody needs a sign that says "not really".*

Read the second row of `wings`: `02 00 00 00` is the whole number 2, so the winged crocodile, with the smallest byte first. `00 00 c0 3f` is the number 1.5 in the usual format for floating point numbers, its speed. All four figures together, without their names, need 32 + 24 + 8 = **64 bytes**. When the rubber duck gets a propeller, 8 bytes are added at the end.

Games call this an **entity component system**: the numbers are entities, the arrays are components, and a system is a loop that goes over one or two arrays. [Entity Component Systems](../../../internet-platforms/game-engines/entity-component-systems/README.md) is its page.

Is it also faster? That's a question of memory, not of design. [Cache-Friendly Layouts](../../../data-structures-algorithms/optimization/cache-friendly-layouts/README.md#me-19) measured it: for a million records of 64 bytes, adding up one number took 1.07 ns per record if the records lie whole, and 0.07 ns if this number has an array of its own. A single record in random order takes longer that way, 168.1 instead of 97.6 ns. So arrays win where one step is done for all. The parts of [step 2](#tw-07) are objects in ordinary memory, and get none of this.

<a id="pt-17"></a>
## `PT-17` Forwarding Cost
<!-- Parts |  | What one more call costs, in bytecode and in the finished machine code -->
Composition adds a line that only says "you do it". Is that slow? Look at what such a line becomes. `Forward.java` has a class that holds a list and hands `size()` on. Java's compiler makes **bytecode** of it, a compact in-between form. While the program runs, a second compiler turns the busy parts into machine code, and there it can copy a small method into its caller. That's called **inlining**, and Java prints it on request (here with only its strongest compiler, so that the output stays short):

```text
$ python3 java.py forward
int size();
Code:
0: aload_0
1: getfield      #10                 // Field list:Ljava/util/ArrayList;
4: invokevirtual #20                 // Method java/util/ArrayList.size:()I
7: ireturn
@ 4 java.util.ArrayList::size (5 bytes) accessor
@ 11 Forward$Holder::size (8 bytes) inline (hot)
```

- **The forwarding method has 8 bytes**: load this object, get its list, call `size` on it, return the number.
- **The last two lines say what became of it.** `Holder::size` was inlined into the loop of its caller, and the list's `size` into `Holder::size`. No call is left. A number at the front says at which byte the call stood.
- **When it isn't free**: if parts of many different classes turn up at the same place. Java's compiler bets on the one or two classes that it has seen most often there. Without such a favorite, the call stays a call, by way of a table [[30]](#r30). And code that runs only a few times is never compiled. For Python nothing was tried here. A cost that you do feel is memory: each part that's an object of its own needs its own piece of it, and an address to find it.

So speed is seldom a reason against a part. Lines to write and lines to read are.

Sources: [[30]](#r30)

<a id="pt-18"></a>
## `PT-18` Behavior Traceability
<!-- Parts |  | Why nobody finds where an ability comes from, in deep trees and in loose parts -->
Both ways can end in a program that nobody understands, each in its own manner.

![The front of a Moog synthesizer: many identical black modules with knobs and sockets, connected by loose red, blue, yellow and gray cables, above a keyboard](./figures/modular-synthesizer.jpg)

*Figure 14: A musical instrument made of parts. All sockets take the same plug, so any module can be connected to any other. But no single module tells you how the instrument sounds. That's decided by the cables. Photo: kpr2, [CC0](https://creativecommons.org/publicdomain/zero/1.0/), [source](https://commons.wikimedia.org/wiki/File:Moog_modular_synthesizer_details_%282016-08_by_kpr2_@pixabay_1573329%29.jpg). Scaled down.*

**In a deep tree** you read up and down. `stack.add(0, x)` isn't in `Stack`, so you open `Vector`. There a method calls another one, and you go down again to see whether a child replaced it. Java's `Stack` has 5 public methods of its own, and 64 can be called on it. They come from a chain of four classes and several interfaces.

**In loose parts** each part is easy, and the question is who plugged what into what, and in which order. Two parts that both change a hit show it. 20 points hit a figure. The part `Shield` takes off 5, the part `Rubber` halves:

```python
class Shield:                       # takes 5 off each hit
    def hit(self, points): return max(0, points - 5)
class Rubber:                       # halves each hit
    def hit(self, points): return points // 2
```

```text
$ python3 break_it.py order
Shield then Rubber -> a hit of 20 costs 7
Rubber then Shield -> a hit of 20 costs 5
```

By hand: (20 − 5) / 2 = 7.5, rounded down to 7. The other way round 20 / 2 − 5 = 5. No part is wrong. The order is part of the program, and it stands in no part. Scott Bilas, whose game has a chapter below, names just this among his pitfalls: the C++ components tend to grow into each other, and operations can end up depending on their order. He adds that this isn't special to components [[18]](#r18).

**What helps:**

- One place where figures are put together, and a way to print a figure's parts, in their order. It's the first thing you need when something is wrong.
- Parts that don't know each other. If `Swim` asks for `Fly`, you've built a tree again, only an invisible one.
- If the order matters, the figure decides it, not whoever adds the parts: first all that take off, then all that halve.

Sources: [[18]](#r18)

<a id="pt-19"></a>
## `PT-19` Replace a Parent with a Part
<!-- Parts |  | Five steps from a child to a class with a part inside -->
You have the wrong child already, and other code uses it. Martin Fowler's catalog calls the way out **Replace Superclass with Delegate**, and its example is a `Stack` that descends from `List` [[19]](#r19). `java.py replace` goes this way with the counting set:

This is the test, `Report.java`, and it's also the only caller. `java.py` keeps the Java files of this topic as text between three quotation marks and writes them into a folder. Line 1 is the one with `import`. Lines 7 and 8 need more than `StripCounter` itself has:

```python
REPORT = """import java.util.*;
public class Report {
    static String all(Collection<String> c) { return String.join(" ", new TreeSet<>(c)); }
    public static void main(String[] a) {
        StripCounter s = new StripCounter();
        s.addAll(List.of("head", "body", "legs"));
        System.out.println("  counted " + s.count() + ", size " + s.size());
        System.out.println("  strips: " + all(s));
        System.out.println("  equal to a set of the same strips: " + Set.of("head", "body", "legs").equals(s));
    }
}"""
```

And this is where the way leads:

```python
NEW = """import java.util.*;
public class StripCounter {
    private final Set<String> set = new HashSet<>();
    private int count;
    public boolean add(String e) { count++; return set.add(e); }
    public boolean addAll(Collection<? extends String> c) { count += c.size(); return set.addAll(c); }
    public int count() { return count; }
    public int size() { return set.size(); }
    public Set<String> view() { return Collections.unmodifiableSet(set); }
}"""
```

```text
$ python3 java.py replace
before, the child:
  counted 6, size 3
  strips: body head legs
  equal to a set of the same strips: true
without its parent, the compiler lists what the callers need:
  line 7: cannot find symbol method size()
  line 8: incompatible types: StripCounter cannot be converted to Collection<String>
with size() handed on, still open: line 8
after, with a set inside:
  counted 3, size 3
  strips: body head legs
  equal to a set of the same strips: false
with a set inside and AbstractSet as its parent, callers unchanged:
  counted 3, size 3
  strips: body head legs
  equal to a set of the same strips: true
```

1. **Write down what it does today**, with tests that go through all doors that callers use. The first block is such a test, and it already shows the bug: 6 instead of 3.
2. **Take the parent away on a copy, and compile the callers.** The compiler then lists everything they got from it. Here it's two things: `size()`, and one place that wants a `Collection`.
3. **Put the parent inside as a private field, and hand on only what's on the list.** Not all of the parent's methods, or you've built the open doors again.
4. **Move the callers that want the parent's type.** They get a view that can only be read (`view()`), or your class fulfills the interface. Then the class may be used.
5. **Compare old and new**, and look for what the compiler can't see.

The last line of the first two blocks is why step 5 exists. The child was **equal** to every set with the same strips, because it inherited `equals` from its parent. The new class isn't equal to any of them. No compiler complains: `equals` takes any object, so it compiles and says `false`. The same goes for the question `x instanceof HashSet` where `x` can be anything, and for objects that were stored in files under the old form.

**If callers need equality**, the last block has the cure. `AbstractSet` is a parent that was made for children: write `add`, `iterator` and `size` over the inner set, and it brings `equals`, `addAll` and the rest. What it brings for `contains` and `remove` walks through the whole set, one strip after the other, so these two are handed on as well. It counts 3, is equal again, and the callers stay as they were. The price is known by now: a parent again, whose next version may bring a new door, but one whose manual says how it works.

```python
SET = """import java.util.*;
public class StripCounter extends AbstractSet<String> {
    private final Set<String> set = new HashSet<>();
    private int count;
    @Override public boolean add(String e) { count++; return set.add(e); }
    @Override public Iterator<String> iterator() { return set.iterator(); }
    @Override public int size() { return set.size(); }
    @Override public boolean contains(Object o) { return set.contains(o); }
    @Override public boolean remove(Object o) { return set.remove(o); }
    public int count() { return count; }
}"""
```

**When these steps aren't enough**: if programs that you can't compile use your class, step 2 lists only your own callers. Then keep the old class, write the new one beside it, and let people move over, as in [Expand & Contract](../../../system-design/system-evolution/expand-contract/README.md). What happens to somebody who doesn't is the case [java.util.Stack](#rc-21).

Sources: [[19]](#r19)

<a id="rc-20"></a>
## `RC-20` Dungeon Siege
<!-- Real Cases | What happened | 169 components, and data files that make more than 7,300 kinds of objects -->
In 2002, Scott Bilas of Gas Powered Games told a conference of game developers how the game *Dungeon Siege* builds its objects. All numbers are from the slides [[18]](#r18).

**What the team faced.** The world of the game holds everything that can be placed in it: heroes, doors, markers for the way. The slides count more than 7,300 kinds of objects, meaning kinds that can be placed in the editor, and more than 100,000 objects placed in the two maps.

**What was wrong with a tree.** The slides draw an old-fashioned one, `Missile` and `Spaceship` below `Object`, and then a newfangled one, with `Drawable`, `Collidable` and `Chewable` in between. The verdict: "It won't work". There are hundreds of ways to cut such a system into classes, and all are wrong. They don't start out wrong. Games change all the time, and the people who design them decide independently of the class tree. Rearranging a tree in C++ is a lot of work, so the code hardens: classes are merged or moved up, and overrides pile up. This is an argument about class trees in general. The slides show no tree of this game that failed.

**What they built instead.** An object is a container for components. 21 components are written in C++, among them `body`, `inventory`, `magic` and `physics`, and 148 more in the game's own script language. Which components an object gets stands in data files, not in code. New ones derive from the common base class and from nothing else: specializing an existing component is "just asking for trouble".

Two pieces of these files, shortened, as the slides show them. The first describes a kind, the second one single chicken in the world:

```text
[t:template,n:chicken_white]
{
  specializes = base_chicken;
  [aspect] { [textures] { 0=b_c_na_ckn_white; } }
}

[t:chicken_red,n:0x837FD928]
{
  [placement] { p position = 1.3,0,1.8,0x1738FFDB; }
  [common]    { screen_name = "Super Chicken"; }
  [body]      { avg_move_velocity = 18.000000; }
}
```

Each word in square brackets inside is a component, and below it stand only the values that differ. `n:` is the name, of a kind or of a single object. A chicken that runs faster is one line of text.

![On the left the data: base_chicken, and chicken_red and chicken_white below it. In the middle a single chicken with the components placement, common, body and aspect. On the right the code: 21 components in C++ and 148 in the script language](./figures/dungeon-siege.svg)

*Figure 15: A tree of values on the left, a box of code on the right, and one chicken made from both. Drawn after the slides [[18]](#r18).*

**What went less well**, by the slides' own account: it was a little too easy to add kinds. The system was designed for fewer than 100, and many of the 7,300 were generated automatically. And components in C++ tend to become entangled.

**The detail that's often left out**: inheritance didn't disappear. The kinds in the data files still specialize each other in a tree, as the white chicken does with `base_chicken`. A kind takes over the values of another one and changes a few. That works, because rearranging this tree is easy: it holds values, not code that calls itself. The slides say that nearly anyone can maintain it once it's set up.

**In Aristide's words**: they cut the book, and then a new animal was so easy to make that there were thousands, many of them put together by a machine.

Sources: [[18]](#r18)

<a id="rc-21"></a>
## `RC-21` java.util.Stack
<!-- Real Cases |  | A stack that can be opened in the middle, and why it stays that way -->
A stack is a pile: what's put on last is taken off first. Java has had a class for it since version 1.0, and it's a child of `Vector`, a list that lets you reach any place [[20]](#r20). Its documentation says that it extends `Vector` with five operations that allow a vector to be treated as a stack. But a stack isn't a list with five things more. It's a list with nearly everything **forbidden**.

**What people see:**

```text
$ python3 java.py stack
Java 26
Stack > Vector > AbstractList > AbstractCollection > Object
public methods: written in Stack 5, callable on a stack 64
add(0, ...) and remove(2): [slipped under, bottom, top]
addFirst(...):             [since Java 21, slipped under, bottom, top]
ArrayDeque, addLast(...):  [top, middle, bottom, slipped under]
```

![A pile of top, middle, bottom, and a fourth thing slipped under it. Five methods of its own work at the top. Of the 59 methods from its parents, remove(2) takes out the middle, add(0, x) and addFirst(x) slip something under the bottom](./figures/stack.svg)

*Figure 16: The five doors at the top keep the promise of a stack. The other 59 don't know it. Counted by OpenStack.java with Java 26, without static methods and those of Object.*

A `Stack` prints from the bottom to the top, an `ArrayDeque` from the top to the bottom. So in the last row, too, "slipped under" lies beneath everything.

- `add(0, ...)` slips something under the bottom, `remove(2)` takes the third thing from below out of the pile. Neither is an error.
- `addFirst` puts its element **under** the pile as well. It's the door that came in 2023, and the old class got it from the interface `List`, without anybody touching it.

**The cause** is one line: `public class Stack<E> extends Vector<E>`.

**Why isn't it repaired?** The documentation gives no reason. But "is a `Vector`" is a promise too, and compiled programs rely on it. Java's language specification describes what happens if a class loses one of its parents: programs that were compiled before may fail when they're linked, and such changes aren't recommended for widely distributed classes [[21]](#r21). We can cause it, with a small `Stack2`, a client that's compiled once, and a library that's replaced afterwards:

```text
$ python3 java.py relink
Stack2 is a Vector:
push works, size 2
add(0, ...) works, size 3
Stack2 has a Vector, the client is the old file:
push works, size 2
Exception in thread "main" java.lang.NoSuchMethodError: 'void Stack2.add(int, java.lang.Object)'
```

`push` still works. At `add` the old program dies while it's running, with a method that no longer exists.

**What was done instead**: the class is still a child of `Vector` in Java 26, and its own documentation sends people elsewhere. It says that `Deque` should be used in preference [[20]](#r20). The last row of the first output shows the catch, though: a `Deque` is open at both ends, and `addLast` slips something under the pile too. Only a class of your own with `push`, `pop` and `peek` and nothing else is closed. That's exercise 2.

`java.util.Properties` is the second case of this kind. It's a child of `Hashtable` and wants only text. Its manual strongly discourages `put` and `putAll`, which come from the parent and take anything. And inside, today's version doesn't use its parent's table at all: a comment in the source says that the values lie in a separate map [[22]](#r22). The parent is still there because of the promise, and the work is done by a part.

**In Aristide's words**: the sign "not really" hangs in the manual, and the doors are open.

Sources: [[20]](#r20)[[21]](#r21)[[22]](#r22)

<a id="rc-22"></a>
## `RC-22` React Hooks
<!-- Real Cases |  | Three tries at sharing a piece of behavior between parts of a web page -->
React is a library for user interfaces. A page is put together from **components**: a button, a chat window, a list. Those are parts, and they fit well. Facebook wrote that among its thousands of components it had found no case in which it would recommend a tree of component classes [[23]](#r23). The trouble was one level deeper: how do two components share a piece of **behavior**, for instance "know how wide the window is"?

| When | How behavior was shared | What was wrong with it, in their own words |
|---|---|---|
| first, advised against in 2016 | **Mixins**: the behavior is mixed into the component | names collide, hidden dependencies, complexity that snowballs [[7]](#r7) |
| then | **Wrappers**: a component around the component | components have to be restructured, and one ends in a "wrapper hell" of layers [[24]](#r24) |
| 16.8, February 6, 2019 | **Hooks**: a function that the component calls | [[25]](#r25) |

![Left, Chat lies inside withUser, inside withWidth, inside withStore. Right, Chat calls useStore, useWidth and useUser, which stand side by side](./figures/hooks.svg)

*Figure 17: On the left each new ability adds a layer around everything. On the right it adds a line. The names are examples.*

**The cause**, as the team wrote in the introduction to hooks in its manual: React had no way to attach reusable behavior to a component. They gave two more reasons, both about classes. The code for one concern was scattered over several methods, and unrelated things stood together in one. And classes confused both people and tools [[24]](#r24).

**What was changed.** Behavior with its own state became a function whose name begins with `use`. This one follows the official pattern and wasn't run here:

```js
function useWidth() {
  const [width, setWidth] = useState(window.innerWidth);      // a value of its own
  useEffect(() => {
    const onResize = () => setWidth(window.innerWidth);
    window.addEventListener("resize", onResize);              // begin to listen
    return () => window.removeEventListener("resize", onResize);  // and stop, in the same place
  }, []);
  return width;
}

function Chat() {
  const width = useWidth();                                   // that's the whole strip
  return width < 600 ? <Small /> : <Large />;
}
```

Each component that calls `useWidth` gets its own `width`. That's the difference to a shared part, and what [Break It](#by-24) shows.

**What it cost.** The new parts have a rule of their own: hooks may only be called at the top level, never inside a condition or a loop [[26]](#r26). React finds the state of a hook by the order of the calls. Exercise 4 rebuilds it. And classes stayed. The same text said that there were no plans to remove them, and none to rewrite the tens of thousands of components that Facebook had written as classes [[24]](#r24). For catching errors a class is needed to this day [[3]](#r3).

**In Aristide's words**: first they glued, then they put one frame around the other, and then they cut strips.

Sources: [[3]](#r3)[[7]](#r7)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26)

# Build your own
You've already seen the first three steps. Here's the fourth, the mistakes that parts make possible, and four exercises. Python 3.9 is enough.

<a id="by-23"></a>
## `BY-23` Four Steps to a Pond
<!-- Build Your Own | A small pond | From a family tree to parts, and a counter that survives its library's next version -->
Put all files into one folder. Each step runs alone.

| Step | File | What's new |
|---|---|---|
| 1 | `step1.py`, shown in [Being One or Having One](#tw-04) | a family tree, and the sign "not really" |
| 2 | `step2.py`, shown in [A Figure Made of Parts](#tw-07) | parts, and a figure that forwards |
| 3 | `step3.py`, same place | exchanging a part while the program runs |
| 4 | `step4.py`, below | a counter as a child and as a holder, with two versions of a library |

The fourth step repeats the counting set, but now **you** also write the library, and you change it. Version 1 of the bag calls its own `add`, like Java's. Version 2 is faster and doesn't. For everybody who only uses the bag, both do the same. In the children, `super().add(x)` means: now do what the parent does. The holder has no parent, so it calls its bag by name.

```python
# Step 4: count what's put into a bag, as a child and with a bag inside.
class Bag:                                  # somebody else's library, version 1
    def __init__(self): self.items = []
    def add(self, x): self.items.append(x)
    def add_all(self, xs):
        for x in xs: self.add(x)            # calls its own add

class Bag2(Bag):                            # stands for version 2 of the same library
    def add_all(self, xs): self.items.extend(xs)    # faster, and no add any more

def children_of(Parent):
    class CountsBoth(Parent):
        count = 0
        def add(self, x): self.count += 1; super().add(x)
        def add_all(self, xs): xs = list(xs); self.count += len(xs); super().add_all(xs)

    class CountsAdd(Parent):
        count = 0
        def add(self, x): self.count += 1; super().add(x)

    return CountsBoth(), CountsAdd()

class Holder:                               # has a bag, isn't one
    def __init__(self, bag): self.bag, self.count = bag, 0
    def add(self, x): self.count += 1; self.bag.add(x)
    def add_all(self, xs): xs = list(xs); self.count += len(xs); self.bag.add_all(xs)

def table():
    rows = []
    for version, Parent in ((1, Bag), (2, Bag2)):
        counters = [*children_of(Parent), Holder(Parent())]
        for counter in counters: counter.add_all(["head", "body", "legs"])
        rows.append((version, *(counter.count for counter in counters)))
    return rows

if __name__ == "__main__":
    print("three strips go in     child, both  child, add only  bag inside")
    for version, both, only, holder in table():
        print(f"library version {version} {both:16} {only:16} {holder:11}")
    assert table() == [(1, 6, 3, 3), (2, 3, 0, 3)]
```

```text
$ python3 step4.py
three strips go in     child, both  child, add only  bag inside
library version 1                6                3           3
library version 2                3                0           3
```

Read the table by columns. The child that counts in both methods first adds 3 in `add_all`. Version 1 then calls `add` three times, which adds 3 more, so it says 6. Version 2 doesn't call `add`, and it says 3, which is right. The child that counts only in `add` is the other way round. **Each of them is right once, and neither can know when.** Only the counter with the bag inside gives 3 twice.

The page's other programs print the tables above: `wishes.py`, `doors.py`, `own_calls.py`, `chain.py`, `stomachs.py` (needs a C++ compiler) and `java.py` (needs Java 21 or newer).

<a id="by-24"></a>
## `BY-24` Break It & Exercises
<!-- Build Your Own |  | The mistake that only parts can make, and four exercises with answers -->
**Break it.** A part is an object, and an object can be given to two figures. Nobody complains:

```python
def shared():
    one = Shoot(2)
    a, b = Figure("drone A", one), Figure("drone B", one)
    for figure in (a, a, b): print(figure.do("shoot"))
```

```text
$ python3 break_it.py shared
drone A shoots, 1 left
drone A shoots, 0 left
drone B clicks, empty
```

Drone B has never shot, and its magazine is empty. In the cut book this can't happen, because a strip hangs in one place. In a program it happens as soon as somebody writes the part into a variable and uses it twice. The cure: make a new part for each figure, at the place where the figure is made, so `Figure("drone A", Shoot(2))` and `Figure("drone B", Shoot(2))`. A part without values of its own, such as `Swim`, may be shared. The whole file is [break_it.py](./build/break_it.py).

**Exercise 1.** The next wish is a submarine that swims and shoots. Add it to the tree of step 1 and to the parts of step 2. How many new classes, how many empty methods?

<details><summary>Answer</summary>

```python
class Submarine(Duck):                          # swim lives in Duck, so a duck it is
    def walk(self): return None                 # not really
    def fly(self): return None                  # not really
    def shoot(self): return "shoots"            # written again, the drone has one too
```

```text
$ python3 ex1.py
child: 1 new class, 2 empty methods: walk, fly
parts: 0 new classes; submarine swims; submarine shoots, 7 left; submarine can't fly
```

`swim` lives in `Duck`, so the submarine becomes a duck, with two signs. A tidier tree would need a new class above `Duck` that only swims, and then `Bird` is in the way. With parts it's one line: `Figure("submarine", Swim(), Shoot(8))`. The whole file is [ex1.py](./build/ex1.py).

</details>

**Exercise 2.** Write a stack, a pile from which only the thing on top can be taken, that can't be opened in the middle, and compare its doors with those of a child of `list`.

<details><summary>Answer</summary>

```python
class Stack:
    def __init__(self): self._items = []
    def push(self, x): self._items.append(x)
    def pop(self):
        if not self._items: raise IndexError("the stack is empty")
        return self._items.pop()
    def peek(self):
        if not self._items: raise IndexError("the stack is empty")
        return self._items[-1]
    def __len__(self): return len(self._items)

class ListStack(list):
    def push(self, x): self.append(x)
```

```text
$ python3 ex2.py
ListStack: 12 doors, opened: ['under the bottom', 'bottom', 'middle', 'top']
Stack: 3 doors (peek, pop, push), 'Stack' object has no attribute 'insert'
```

The child has 11 methods of `list` and one of its own. The other one has three doors. (In Python somebody can still reach `_items`. The underscore is a request, not a lock.) The whole file is [ex2.py](./build/ex2.py).

</details>

**Exercise 3.** Close all doors of the dictionary with the small letters, `update` and `setdefault` too, without writing each one yourself.

<details><summary>Answer</summary>

```python
from collections.abc import MutableMapping

class Lower(MutableMapping):
    def __init__(self, *args, **kw): self._data = {}; self.update(*args, **kw)
    def __setitem__(self, key, value): self._data[key.lower()] = value
    def __getitem__(self, key): return self._data[key.lower()]
    def __delitem__(self, key): del self._data[key.lower()]
    def __iter__(self): return iter(self._data)
    def __len__(self): return len(self._data)
```

```text
$ python3 ex3.py
['bird', 'boat', 'drone', 'duck'] | asked for dUcK: 1
|= is refused: TypeError
```

`MutableMapping` is a parent that was made for children: its manual names five methods to write (the five below `__init__`), and builds all others from them. So this is composition (`_data` is a part) and inheritance (with a parent that says how it works) in one class. `|=` isn't among them, and it's refused instead of slipping through. The whole file is [ex3.py](./build/ex3.py).

</details>

**Exercise 4.** A hook is a function that a component of React calls to get a value of its own, for example `useState` ([React Hooks](#rc-22)). React keeps these values in a row, one place (slot) for each call: the first call gets slot 0, the second one slot 1, and at the next drawing it counts from 0 again. Build a toy that does the same, and show what happens to a hook inside an `if`.

<details><summary>Answer</summary>

```python
class Component:
    def __init__(self, render): self.render, self.slots = render, []
    def use_state(self, first):
        if self.at == len(self.slots): self.slots.append(first)
        self.at += 1
        return self.slots[self.at - 1]
    def draw(self, **props):
        self.at = 0
        return self.render(self, **props)
```

```python
def bad(me, named):
    if named: name = me.use_state("duck")       # a hook inside an if
    score = me.use_state(7)
    return f"{name}: {score}" if named else f"score {score}"
```

```text
$ python3 ex4.py
good  duck: 7 -> score 7
bad   duck: 7 -> score duck
```

`good` calls both hooks each time. In `bad` the first hook is left out the second time. So the second one gets slot 0, where "duck" still lies from the first drawing, and that's the score now. A slot doesn't know what it's for, so there's no error. The parts lie side by side, and yet they depend on each other, through their order. The whole file is [ex4.py](./build/ex4.py).

</details>

# Reference
The nine sentences that go wrong most often, the sums and words of this page, and where its facts come from.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | Look it up | Nine sentences that sound right -->
| People say | What's true |
|---|---|
| "Composition over inheritance means: never inherit" | It says favor. A parent that was made for children, a closed family, kinds of errors: there inheritance is shorter and right ([When a Parent Is Right](#ch-08)) |
| "Parts always mean fewer classes" | Not at the beginning: 3 against 4 after the first wish ([Four Wishes](#in-10)) |
| "It's about the number of classes" | The larger harm is silent: self-calls, doors past an override, doors that come later |
| "An empty override is harmless" | It takes back a promise that others rely on, and nobody hears about it |
| "If I replace `add`, everything goes through my `add`" | The parent decides. In Python's `dict`, four of six doors led past the override |
| "A wrapper behaves like a child" | Not when the inner object calls itself ([Self Problem](#in-14)), and not when it's compared |
| "Several parents solve the problem" | They bring abilities, and also two stomachs, or one `walk` that hides another |
| "Forwarding is slow" | Java's compiler removed the call in our test. What costs is writing and reading the lines |
| "Parts make the game fast" | Only rows in arrays do, and only for work on many figures at once ([Rows Instead of Objects](#pt-16)) |

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | Three sums and the words of this page, each with an image from the scene -->
| To compute | Formula | In the example |
|---|---|---|
| Classes for all combinations of n abilities | 2ⁿ | 4 abilities: 16 |
| Methods written in a tree with one parent each and no empty overrides | 2ⁿ − 1 | 15 |
| Classes with parts | n + 1 | 5 |
| Strips and animals of a cut book, with s strips a page and k pages | s × k and kˢ | 3 × 10 = 30 and 10³ = 1,000 |

| Word | Means | In the scene |
|---|---|---|
| Class | the description of a kind of object | what a duck looks like |
| Inheritance | a class takes over all of another one | the duck begins as a copy of the bird |
| Superclass, base class, parent | the class that's inherited from | the bird |
| Subclass, child | the class that inherits | the duck |
| Override | a child replaces a method of its parent | the flat beak |
| Composition | an object holds others and uses them | three strips |
| Delegation, forwarding | a call is handed on to a part. In the strict sense, delegation also passes on who was asked first | asked for a head, the book shows the strip that lies there |
| Self-call | an object calls one of its own methods | the duck that greets with its own sound |
| Fragile base class | a parent that can't change without breaking unknown children | as if repainting the bird repainted every duck that was ever copied from it |
| Mixin | a class that's only meant to be added to others as a further parent | the glued wings |
| Embedding (Go) | a field whose methods can be called directly on the whole | a strip that answers for the page |
| Method resolution order | the order in which Python searches the classes | first the crocodile, then the bird |
| Entity component system | figures are numbers, abilities are rows in arrays | the box of strips, sorted by kind |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Gamma, Helm, Johnson, Vlissides, "Design Patterns", Addison-Wesley 1994, chapter 1 | `lit` |
| <a id="r2"></a>2 | OpenJDK 26, `AbstractList.java`, its introduction [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/AbstractList.java) | `read` |
| <a id="r3"></a>3 | React manual, "Component", section on error boundaries [link](https://react.dev/reference/react/Component) | `read` |
| <a id="r4"></a>4 | Go, "Effective Go", section Embedding, at commit 540d4ee [link](https://raw.githubusercontent.com/golang/website/540d4ee795d9944453a4432cd4b5a21c2cbd105e/_content/doc/effective_go.html) | `read` |
| <a id="r5"></a>5 | Kotlin manual, "Delegation" [link](https://kotlinlang.org/docs/delegation.html) | `read` |
| <a id="r6"></a>6 | "The Rust Programming Language", Advanced Traits [link](https://doc.rust-lang.org/book/ch20-02-advanced-traits.html) | `read` |
| <a id="r7"></a>7 | Dan Abramov, "Mixins Considered Harmful", React blog, July 13, 2016 [link](https://legacy.reactjs.org/blog/2016/07/13/mixins-considered-harmful.html) | `read` |
| <a id="r8"></a>8 | Joshua Bloch, "Effective Java", 3rd edition, Addison-Wesley 2018, item 18 | `lit` |
| <a id="r9"></a>9 | OpenJDK 26, `AbstractCollection.java`, method `addAll` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/AbstractCollection.java) | `read` |
| <a id="r10"></a>10 | PyPy manual, "Differences between PyPy and CPython", subclasses of built-in types [link](https://doc.pypy.org/en/latest/cpython_differences.html) | `read` |
| <a id="r11"></a>11 | CPython 3.15.0, `Lib/collections/__init__.py`, class `UserDict` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/collections/__init__.py) | `read` |
| <a id="r12"></a>12 | JEP 431, "Sequenced Collections", delivered in Java 21 [link](https://openjdk.org/jeps/431) | `read` |
| <a id="r13"></a>13 | OpenJDK 26, `LinkedHashSet.java`, method `addFirst` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/LinkedHashSet.java) | `read` |
| <a id="r14"></a>14 | Mikhajlov, Sekerinski, "A Study of the Fragile Base Class Problem", ECOOP 1998, the authors' copy, abstract [link](https://www.cas.mcmaster.ca/~emil/Publications_files/MikhajlovSekerinski98FragileBaseClassProblem.pdf) | `read` |
| <a id="r15"></a>15 | Henry Lieberman, "Using Prototypical Objects to Implement Shared Behavior in Object-Oriented Systems", OOPSLA 1986, the author's copy [link](http://web.media.mit.edu/~lieber/Lieberary/OOP/Delegation/Delegation.html) | `read` |
| <a id="r16"></a>16 | Michele Simionato, "The Python 2.3 Method Resolution Order", in the Python manual [link](https://docs.python.org/3/howto/mro.html) | `read` |
| <a id="r17"></a>17 | Java Virtual Machine Specification, Java 26, 5.4.6 [link](https://docs.oracle.com/javase/specs/jvms/se26/html/jvms-5.html) | `read` |
| <a id="r18"></a>18 | Scott Bilas, "A Data-Driven Game Object System", slides, Game Developers Conference 2002 [link](https://www.gamedevs.org/uploads/data-driven-game-object-system.pdf) | `read` |
| <a id="r19"></a>19 | Martin Fowler, catalog of refactorings, "Replace Superclass with Delegate" [link](https://refactoring.com/catalog/replaceSuperclassWithDelegate.html) | `read` |
| <a id="r20"></a>20 | OpenJDK 26, `Stack.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/Stack.java) | `read` |
| <a id="r21"></a>21 | Java Language Specification, Java 26, 13.4.4 [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-13.html) | `read` |
| <a id="r22"></a>22 | OpenJDK 26, `Properties.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/java.base/share/classes/java/util/Properties.java) | `read` |
| <a id="r23"></a>23 | React manual (older edition), "Composition vs Inheritance" [link](https://legacy.reactjs.org/docs/composition-vs-inheritance.html) | `read` |
| <a id="r24"></a>24 | React manual (older edition), "Introducing Hooks" [link](https://legacy.reactjs.org/docs/hooks-intro.html) | `read` |
| <a id="r25"></a>25 | Dan Abramov, "React v16.8: The One With Hooks", February 6, 2019 [link](https://legacy.reactjs.org/blog/2019/02/06/react-v16.8.0.html) | `read` |
| <a id="r26"></a>26 | React manual, "Rules of Hooks" [link](https://react.dev/reference/rules/rules-of-hooks) | `read` |
| <a id="r27"></a>27 | Bill Venners, "Design Principles from Design Patterns", a conversation with Erich Gamma, June 6, 2005 [link](https://www.artima.com/articles/design-principles-from-design-patterns) | `read` |
| <a id="r28"></a>28 | Kotlin manual, "Interfaces", resolving overriding conflicts [link](https://kotlinlang.org/docs/interfaces.html) | `read` |
| <a id="r29"></a>29 | OpenJDK wiki, "VirtualCalls", as of April 12, 2013 [link](https://wiki.openjdk.org/display/HotSpot/VirtualCalls) | `read` |
| <a id="r30"></a>30 | OpenJDK wiki, "PerformanceTechniques", section Methods [link](https://wiki.openjdk.org/display/HotSpot/PerformanceTechniques) | `read` |
