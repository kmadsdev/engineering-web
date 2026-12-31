<!-- HP-05.10 | deep | L -->
# Polymorphism
`HP-05.10` [Low-Level Design](../../README.md) › Object-Oriented Design › Four Pillars · about 75 minutes

Polymorphism means: one word, many jobs. You double-click a photo and it opens, you double-click a song and it plays, and the hand did the same thing both times. In a program, one line can stand for work that nobody had invented yet when the line was written. After this page you can explain at dinner why a list with a single word on it can weigh a parrot and a horse, choose between the four ways in which programs pick the right job, read the table of addresses behind a call, and say when that choice costs nothing and when it costs more than the job.

**Needs**: [Classes & Objects](../../building-blocks/classes-objects/README.md), [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Strategy](../../behavioral-patterns/strategy/README.md), [Visitor](../../behavioral-patterns/visitor/README.md), [State](../../behavioral-patterns/state/README.md), [Liskov Substitution](../../solid/liskov-substitution/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">One Word at Twelve Doors</a></td><td>Why Rina can weigh a parrot and a horse with the same word</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">The Wrong Scale at the Door</a></td><td>Why the same twelve animals take 64 minutes in one order and 36 in another</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From "Weigh!" to Polymorphism</a></td><td>The same corridor inside a computer, its eight words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Ways to Choose -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Ways to Choose</h3>
    <h8>One word, four ways</h8></td>
    <td nowrap><code>CH-04</code></td><td><a href="#ch-04">One Loop, Three Kinds</a></td><td>How the round along the doors looks in a program</td></tr>
    <tr><td nowrap><code>CH-05</code></td><td><a href="#ch-05">Dynamic Dispatch</a></td><td>The first way: the object itself decides, at the moment of the call</td></tr>
    <tr><td nowrap><code>CH-06</code></td><td><a href="#ch-06">Overloads & Generics</a></td><td>The second way: the types in the text decide, before the program runs</td></tr>
    <tr><td nowrap><code>CH-07</code></td><td><a href="#ch-07">Tag & switch</a></td><td>The third way: the thing carries a word for its kind, and one place lists all cases</td></tr>
    <tr><td nowrap><code>CH-08</code></td><td><a href="#ch-08">A Table of Your Own</a></td><td>The fourth way: a dictionary from a name to a function, filled while the program runs</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">Duck Typing</a></td><td>What Python really asks, and when it notices that a method is missing</td></tr>
    <!-- New Kinds & New Words -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>New Kinds & New Words</h3>
    <h8>What has to change</h8></td>
    <td nowrap><code>NK-10</code></td><td><a href="#nk-10">New Kind or New Word?</a></td><td>Which design lets you add a ring, and which one lets you add posts</td></tr>
    <tr><td nowrap><code>NK-11</code></td><td><a href="#nk-11">Choosing by Two Things</a></td><td>Who may share the yard? When one card isn't enough</td></tr>
    <tr><td nowrap><code>NK-12</code></td><td><a href="#nk-12">Which Way to Take</a></td><td>Four questions that settle it, and what each way costs</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 37 minutes</td></tr>
    <!-- The Table -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Table</h3>
    <h8>Eight bytes at the front</h8></td>
    <td nowrap><code>TB-13</code></td><td><a href="#tb-13">vptr & vtable Layout</a></td><td>What a circle looks like in memory, and what stands on its card</td></tr>
    <tr><td nowrap><code>TB-14</code></td><td><a href="#tb-14">A Call in Slow Motion</a></td><td>Two doors on weighing day, in cycles: one right guess and one wrong one</td></tr>
    <tr><td nowrap><code>TB-15</code></td><td><a href="#tb-15">Object Slicing</a></td><td>A fault that takes hours: all pens are in the list, and the sum is 0</td></tr>
    <!-- Guessing the Jump -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Guessing the Jump</h3>
    <h8>What the processor remembers</h8></td>
    <td nowrap><code>GJ-16</code></td><td><a href="#gj-16">Indirect Branch Prediction</a></td><td>How a processor knows where a call will go before the card has arrived</td></tr>
    <tr><td nowrap><code>GJ-17</code></td><td><a href="#gj-17">Kinds Against Order</a></td><td>Is it the number of kinds that costs, or their order?</td></tr>
    <tr><td nowrap><code>GJ-18</code></td><td><a href="#gj-18">The Price of a Wrong Guess</a></td><td>A formula with two numbers that meets the measurement, from two kinds on</td></tr>
    <!-- Speed -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Speed</h3>
    <h8>The same sum, five designs</h8></td>
    <td nowrap><code>SP-19</code></td><td><a href="#sp-19">Five Designs for One Sum</a></td><td>What a switch, a table, a formula and one list per kind really save</td></tr>
    <tr><td nowrap><code>SP-20</code></td><td><a href="#sp-20">Devirtualization</a></td><td>One word, final, and the compiler makes seven instructions out of a call</td></tr>
    <tr><td nowrap><code>SP-21</code></td><td><a href="#sp-21">One Place in the Text, Three Classes</a></td><td>Why Java's fast call becomes four times slower when a third class comes by, and stays so</td></tr>
    <tr><td nowrap><code>SP-22</code></td><td><a href="#sp-22">Monomorphization</a></td><td>What it costs to choose before the program runs: one copy of the loop for each type</td></tr>
    <tr><td nowrap><code>SP-23</code></td><td><a href="#sp-23">What Python Remembers</a></td><td>An instruction that rewrites itself after it has met a circle</td></tr>
    <!-- Real Systems -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Systems</h3>
    <h8>Cards in C</h8></td>
    <td nowrap><code>RS-24</code></td><td><a href="#rs-24">file_operations in Linux</a></td><td>How a kernel without classes writes to a disk, a network and nowhere with one line</td></tr>
    <tr><td nowrap><code>RS-25</code></td><td><a href="#rs-25">Guarding the Card</a></td><td>What happens if somebody else writes on the card, and three locks for it</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three reports</h8></td>
    <td nowrap><code>RC-26</code></td><td><a href="#rc-26">Linux Asks First, December 2018</a></td><td>How an if in front of a call won more than 10 % in one network benchmark</td></tr>
    <tr><td nowrap><code>RC-27</code></td><td><a href="#rc-27">"Clean" Code, Horrible Performance, 2023</a></td><td>A sum of areas, 35 cycles against 3, and what can be concluded from it</td></tr>
    <tr><td nowrap><code>RC-28</code></td><td><a href="#rc-28">The Wrong Card in Chrome, June 2023</a></td><td>CVE-2023-3079: an object that looked like an array got the array's shortcut</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>In C, by hand</h8></td>
    <td nowrap><code>BY-29</code></td><td><a href="#by-29">A Card in Forty Lines</a></td><td>Two kinds, one loop, and a third kind that moves in without touching it</td></tr>
    <tr><td nowrap><code>BY-30</code></td><td><a href="#by-30">A Test That Doesn't Trust the Card</a></td><td>1,093 rows against a plain switch, and a second check that needs no right answers</td></tr>
    <tr><td nowrap><code>BY-31</code></td><td><a href="#by-31">Break It: Two Swapped Entries</a></td><td>The compiler is silent, one test is blind, and the other one sees it</td></tr>
    <tr><td nowrap><code>BY-32</code></td><td><a href="#by-32">Exercises</a></td><td>A ring, a new word and the corridor</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-33</code></td><td><a href="#rf-33">What People Get Wrong</a></td><td>Nine sentences about polymorphism that are often heard, and what's true</td></tr>
    <tr><td nowrap><code>RF-34</code></td><td><a href="#rf-34">Formulas & Glossary</a></td><td>Four sums, and every term with its picture from the shelter</td></tr>
    <tr><td nowrap><code>RF-35</code></td><td><a href="#rf-35">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
Weighing day at the animal shelter. No computer needed.

<a id="id-01"></a>
## `ID-01` One Word at Twelve Doors
<!-- The Idea | A scene | Why Rina can weigh a parrot and a horse with the same word -->
The town helps the shelter to pay for feed: a few cents for each kilo of animal, whatever animal it is. So once a year somebody has to find out what all of them weigh together. This year it's Rina. She has a list with twelve doors, a pencil, and Kwabena, who does the weighing.

![A brown and white dog sits on a flat metal floor scale in a room with a speckled floor](./figures/dog-scale.jpg)

*Figure 1: How a dog is weighed: on a flat scale on the floor that it can step onto. A parrot would fly off, and a horse wouldn't fit. Photo: Veterinarian Pet Alliance, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Dog_on_a_veterinary_floor_scale_in_Newark,_New_Jersey.jpg). Scaled down.*

At each door Rina says the same word: "Weigh!" Kwabena looks at the card that hangs on the door and does what it says.

- **Parrot**: "Kitchen scale. Wait until it stops flapping."
- **Dog**: "Floor scale. Hold a piece of sausage above it."
- **Horse**: "The platform on wheels. Lead it on slowly, one hoof after the other."

![Rina stands with her list and says weigh. Kwabena stands before three doors. On each door hangs a card: parrot with the kitchen scale, dog with the floor scale, horse with the platform on wheels](./figures/word.svg)

*Figure 2: One word, three completely different jobs. What the word means here stands on the door, not on Rina's list.*

He calls out a number, she writes it down and adds it up. The four parrots make 1.6 kilos, the four dogs 80, the four horses 1,920. Together that's 2,001.6 kilos. Rina doesn't know how to weigh a horse. She doesn't even look whether there's a horse behind the door. **All she needs is that every door understands the word and answers with a number.**

In spring a donkey moves in, behind a thirteenth door. Somebody who knows donkeys writes a card: "Platform on wheels, carrot first." Rina's list gets one more line, but what she does at a door stays the same: she says "Weigh!"

Then the vet wants something else: every animal has to be brushed. "Brush!" says Rina at the first door, and Kwabena looks at the card. It says nothing about brushing. Now somebody has to write a second line on *every* card: for parrots, dogs, horses and donkeys.

![Three pictures. The donkey moves in, and one new card is written. Rina says weigh at the new door as always. Then she says brush, and the card has no line for it: all four cards need a new one](./figures/donkey.svg)

*Figure 3: A new animal is one new card, and nothing else changes. A new word is a visit to all the cards.*

Keep this in mind. It's the question that decides how you build such a thing: **what will come more often, new animals or new words?**

<a id="id-02"></a>
## `ID-02` The Wrong Scale at the Door
<!-- The Idea |  | Why the same twelve animals take 64 minutes in one order and 36 in another -->
Now watch Kwabena's legs. The three scales stand in a storeroom at the end of the corridor. To carry one back and bring another takes him four minutes. The weighing itself takes two.

The animals live in the order in which they arrived: parrot, dog, dog, horse, parrot, horse, dog, parrot, parrot, horse, dog, horse. After each door Kwabena keeps the last scale in his hands and walks on. He guesses: "The next one is probably the same again." At the third door that's right. He stands there with the floor scale, and behind the door sits another dog. He can begin at once.

![Three pictures. At door two and three live dogs, and Kwabena already has the right scale. At door four he arrives with the floor scale, and the card says horse. At door five he arrives with the heavy horse platform, and a parrot looks at him](./figures/wrong-scale.svg)

*Figure 4: The guess costs nothing when it's right. When it's wrong, he has carried something heavy for nothing, and the way to the storeroom comes on top.*

But at most doors the guess is wrong. He has to fetch a scale ten times: once in the morning, when his hands are empty, and nine times because the kind changes. 10 × 4 minutes of walking and 12 × 2 minutes of weighing are **64 minutes**.

The year after, Rina sorts her list. First all parrots, then all dogs, then all horses. Now he fetches three scales: 3 × 4 + 12 × 2 = **36 minutes**. Same animals, same cards, same sum.

![Two rows of twelve doors. Above, in the order of arrival, the kind changes at almost every door, with ten ways to the storeroom, 64 minutes. Below, sorted by kind, there are three ways, 36 minutes](./figures/rows.svg)

*Figure 5: Nothing about the weighing became faster. What's gone is the changing.*

Reading a card takes a second, and nobody would think of saving that. **The choice costs almost nothing. What costs is that nobody can prepare for what comes next.** You'll meet this sentence again in a computer. There the times are billionths of a second instead of minutes, and the gap between the two orders is even wider.

<a id="id-03"></a>
## `ID-03` From "Weigh!" to Polymorphism
<!-- The Idea |  | The same corridor inside a computer, its eight words, and where you used it today -->
Rina's round is a small program. It walks along a row of things, asks each one the same question, and adds up the answers. The things are of different kinds, and each kind knows its own way to the answer.

![On the left a loop that says weigh to one thing after the other. Three things point to three cards, and each card points to a different piece of work](./figures/computer.svg)

*Figure 6: The corridor in a computer. The loop on the left has no idea what a horse is. That's why it still works when the donkey comes.*

| At the shelter | In the computer | In one sentence |
|---|---|---|
| Rina with her list | **Caller** | The part of the program that asks, here a loop over many things. |
| "Weigh!" | **Method** | A word that things understand, with work behind it. |
| Parrot, dog, horse | **Type** | What kind of thing something is. |
| What Kwabena does for a horse | **Implementation** | The work that one type does for one word. |
| The card on the door | **Method table** | For one type: which word means which work. |
| Looking at the card at each door | **Dispatch** | To choose the right work for this thing, at this moment. |
| The scale already in his hands | **Prediction** | To begin with what's probably next, before it's certain. |
| One word, many jobs | **Polymorphism** | From the Greek for "many forms": the same line does different work for different types. |

- **Where the picture stops being true.** Kwabena has to walk for every change of the scale, even if he knows the corridor by heart. The part of a computer that does the work, the **processor**, also gets the next job ready before it knows what it is. But if it expects a change and is right, it loses only little time. So for a computer, an order that it has learned is far better than one that nobody can guess, though often not quite as good as a sorted one. A wrong guess is stranger there: the processor doesn't stand at the door with the wrong scale. It has already weighed the horse as if it were a dog, throws the result away and starts again.
- **Where you've met it.** A double-click opens a photo, a song and a letter, each in its own program. "Print" works in every program and on every printer. The plus sign adds numbers, and in many languages it joins two texts.

**In one breath**: Rina says one word at every door, and the card on the door says what it means for the animal behind it. So a new animal needs only a new card, but a new word needs a new line on all of them. Reading the card costs nearly nothing: what costs is arriving with the wrong scale, and that happens when nobody can tell what's behind the next door.

How does a program hang a card on a thing, and is a card the only way?

# Level 2: How it works
The town was content with the kilos, and now it also pays for new floors, by the square meter. So Rina walks along the same twelve doors with a new word: "Area!" The parrots live in round aviaries, the dogs in kennels with four corners, the horses in paddocks with three. From here on each of them is called a **pen**, whatever its shape.

**Words of this level.** A **function** is a piece of program with a name. To **call** it means to let it run, and it gives back a result. A **type** is a kind of value. A **class** is a type that you write yourself: a form for objects, with their fields (the values that each object holds) and their **methods** (functions that belong to them). An **object** is one filled-in form ([Classes & Objects](../../building-blocks/classes-objects/README.md)). A **parent** class says what a group of classes has in common, and each **child** can fill it in differently. To **override** a method means that the child brings its own version of it. A **compiler** turns the text of a program into instructions for the processor, before the program runs, and refuses text that breaks the rules of the language. An **interface** (Rust says **trait**) is only a list of methods, and any type that has them all counts as one of its kind, without a parent class. A **pointer** is the address of an object in memory: whoever has it can reach the object itself, not a copy. A **dictionary** is a table in memory that finds a value by its key. C++, Java, Rust, Go and Julia are programming languages like Python.

![The row of pens in the middle, four of them drawn: a circle, two rectangles, a triangle. Each points to the card of its kind, and the cards point to the functions circle area, rect area and tri area. The loop asks each pen and adds up](./figures/system.svg)

*Figure 7: The parts. Twelve pens, but only three cards and three functions for "area", because all pens of a kind share theirs.*

One round of the loop, for the fourth pen, a paddock:

1. The loop takes the next pen from the row. It knows that this is *some* pen.
2. It says `pen.area()`.
3. The program looks at the pen: which kind is it? A triangle.
4. On the card of the triangles it finds the entry for `area`.
5. It runs that function with this pen's sizes: 30 × 40 / 2 = 600.
6. The loop adds 600 to the sum and takes the next pen.

Steps 3 and 4 are the dispatch. The rest of this level is about who does them, and when.

## Reference row
| Parameter | Value | Origin |
|---|---|---|
| Pens | 12, in the order C R R T C T R C C T R T, the same as on weighing day: C for parrots, R for dogs, T for horses | set |
| Circle | radius 3 m: 28.27 m² of floor, 18.85 m of fence | set, calc |
| Rectangle | 3 m × 4 m: 12 m², 14 m | set, calc |
| Triangle | 30 m and 40 m at a right angle: 600 m², 120 m | set, calc |
| All twelve | 4 × (28.27 + 12 + 600) = 2,561.1 m² | calc |
| Words | `area()` for the floor, `fence()` for the fence around it, later `posts()` | set |
| A fourth kind | the ring-shaped track on which the donkey walks | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="ch-04"></a>
## `CH-04` One Loop, Three Kinds
<!-- Ways to Choose | One word, four ways | How the round along the doors looks in a program -->
Rina's round fits on one page. Each class has a method called `area`, and each does something else in it. The loop has one line of work.

```python
# One loop, three kinds of pens. Each kind answers the word "area" in its own way.
import math, sys

class Circle:
    def __init__(self, radius): self.radius = radius
    def area(self): return math.pi * self.radius ** 2

class Rect:
    def __init__(self, a, b): self.a, self.b = a, b
    def area(self): return self.a * self.b

class Triangle:
    def __init__(self, a, b): self.a, self.b = a, b
    def area(self): return self.a * self.b / 2

def total(pens):
    square_meters = 0
    for pen in pens:
        square_meters += pen.area()          # one line, three jobs
    return square_meters

kinds = {"C": Circle(3), "R": Rect(3, 4), "T": Triangle(30, 40)}
row = [kinds[letter] for letter in "CRRTCTRCCTRT"]
if __name__ == "__main__":
    if sys.argv[1:] == ["bench"]:
        class Bench: pass                    # somebody forgot the method
        row[8] = Bench()
    try: print(f"{len(row)} pens, {total(row):.1f} m2")
    except AttributeError as problem: print("stopped:", problem)
```

```text
$ python3 loop.py
12 pens, 2561.1 m2
```

Look for the place where the program asks "is this a circle?" There is none. `pen.area()` is the question and the choice at once. **If somebody writes a class `Ring` with a method `area` tomorrow, `total` can add it up without being touched, and without knowing that rings exist.** That's the whole use of polymorphism: old text calls new text.

There are four ways to get there. They differ in what the choice looks at, and in the moment when it's made.

![Four ways in four rows. By the types in the text: decided when the program is compiled. By a tag and a switch: the cases are fixed when it's compiled, the choice is made at each call. By a table of one's own: filled when the program starts, looked up at each call. By the object: tables made by the compiler, looked up at each call](./figures/ways.svg)

*Figure 8: Three ways choose at each call. Whether a new kind can still come depends on something else: when the list of kinds is closed. A `switch` has its cases fixed when it's compiled, while your own table and the virtual methods stay open.*

<a id="ch-05"></a>
## `CH-05` Dynamic Dispatch
<!-- Ways to Choose |  | The first way: the object itself decides, at the moment of the call -->
Kwabena reads the card at the door, not on Rina's list. **Dynamic dispatch** is the same: the program looks at the object when the call happens, and takes the version of the method that belongs to the object's own class. What the variable is called, or which type the text gives it, plays no part.

| Language | Which methods can be overridden | How you say "I mean to override" |
|---|---|---|
| Java | all, except those marked `static` (belongs to the class, not to an object), `private` (hidden from others) or `final` ("nobody may override this") | `@Override` above the method. It can be left out, and then the compiler doesn't check it |
| C++ | only those with the word `virtual` in the parent: "a child may bring its own version" | `override` behind the method. It can be left out as well |
| Python | all | a comment, or `@override` since Python 3.12, which only checking tools read |
| Rust, Go | all methods of a trait or interface. There are no parent and child classes, each type brings its own version | Rust: `impl Pen for Circle`. Go: nothing to say, the compiler compares the methods where the type is used |

Two habits save hours:

- **Always write `@Override` or `override`.** Say the parent has `area()` and you write `aera()` in the child. Without the word that isn't an error: it's a second method that nobody calls, and the parent's version runs. With it, the compiler refuses. The C++ Core Guidelines, a collection of rules edited by the language's inventor, ask for exactly one of the words `virtual`, `override` or `final` at each such method [[1]](#r1).
- **In C++, hand over the pen itself, never a copy of it.** A function that takes `Pen *` (a pointer) or `Pen &` (another name for the same object) gets the pen itself. One that takes a plain `Pen` gets a copy made after the parent's form, and the copy loses its kind. What that does to a sum stands in `TB-15`.

This way is called **subtype polymorphism**. A subtype is a kind of something, as a circle is a kind of pen, and wherever a pen is wanted, a circle will do. What the parent promises, the child has to keep: how to write that down and test it stands in [Interfaces](../../building-blocks/interfaces/README.md).

<a id="ch-06"></a>
## `CH-06` Overloads & Generics
<!-- Ways to Choose |  | The second way: the types in the text decide, before the program runs -->
Imagine that Rina writes on her list at home: "Door 4: horse, platform on wheels." Then nobody has to read a card. But if somebody swaps the animals on the way, the list is wrong.

Some choices are made like that, from the types that stand in the text. **Overloading** means: several functions with one name, and the compiler picks one by the types of the arguments. This program asks both questions about the same object.

```java
// Two questions, two moments: which pen.area(), and which label(pen)?
class Pen { double area() { return 0; } }
class Circle extends Pen { @Override double area() { return Math.PI * 9; } }

class Choose {
    static String label(Pen p) { return "some pen"; }
    static String label(Circle c) { return "a round pen"; }

    public static void main(String[] args) {
        Circle round = new Circle();
        Pen pen = round;                                   // the same object, under a wider name
        System.out.printf("round: %s, %.1f m2%n", label(round), round.area());
        System.out.printf("pen:   %s, %.1f m2%n", label(pen), pen.area());
    }
}
```

```text
$ python3 sites.py choose
round: a round pen, 28.3 m2
pen:   some pen, 28.3 m2
```

There's one circle in memory, and it has two names here. `area()` gives 28.3 both times, because the *object* is asked. `label` gives two answers, because the compiler looked only at the *variable*: `pen` has the type `Pen`, so it chose the function for some pen, before the program ran. Java's manual splits the work in the same way: the compiler picks the name and the types of the parameters, and at run time the object's class decides which body is run [[2]](#r2).

**So an overload is never a substitute for overriding.** If you see several functions with the same name and the parameter types `Circle`, `Rect` and `Triangle`, and somebody calls them with a variable of type `Pen`, the wrong one runs or the compiler complains.

**Generics** (called templates in C++) are the other choice made in the text: one function written for a type `T` that's filled in later, such as "the largest of a list of `T`". The compiler checks that `T` can do what the function needs. In C++ and Rust it also writes the function out once for each type that's used, one for circles and one for rectangles, as if you had typed both. So no choice is left at run time. What these copies cost stands in `SP-22`.

The names for the three kinds are old. In 1967 Christopher Strachey called operators like `+`, which do something else for each type, **ad hoc** polymorphism, and functions that work for every type alike, such as "the length of a list", **parametric** polymorphism [[3]](#r3). Overloads are the first kind: different work under one name. Generics are the second: the same work for many types.

<a id="ch-07"></a>
## `CH-07` Tag & switch
<!-- Ways to Choose |  | The third way: the thing carries a word for its kind, and one place lists all cases -->
Now Rina carries a sheet of her own: "If it's a parrot, then this. If it's a dog, then that." There are no cards on the doors, only the name of the animal, and all the knowledge about weighing lies in one place.

In a program, each thing carries a **tag**, a small value for its kind, and a `switch` (Python and Rust say `match`) lists what to do for each. This is how it looks in Java. `sealed ... permits` means "these are all the kinds there are", a `record` is a short way to write a class that only holds values, and `case Circle c` means "if it's a circle, call it `c`":

```java
sealed interface Pen permits Circle, Rect, Triangle {}
record Circle(double r) implements Pen {}
record Rect(double a, double b) implements Pen {}
record Triangle(double a, double b) implements Pen {}

static double area(Pen pen) {
    return switch (pen) {
        case Circle c   -> Math.PI * c.r() * c.r();
        case Rect r     -> r.a() * r.b();
        case Triangle t -> t.a() * t.b() / 2;
    };
}
```

- **The compiler counts the cases, in some languages.** The kinds are a closed list: nobody can add one without changing this text. So Java and Rust refuse the program: "you forgot the ring" [[4]](#r4)[[31]](#r31). That's gone as soon as you write a `default` branch: then the ring falls into it silently. C++ compilers such as clang only warn, and only if the tag is an `enum`. Go and Python say nothing [[32]](#r32). In Python a `match` without a fitting case simply does nothing, so end it with `case _:` and raise an error there.
- **You see the whole rule at once.** Three lines side by side are easier to compare than three files.
- **Nobody outside can add a kind.** That's the point of a closed list, and also its limit.
- What an unknown tag does to a reader when it arrives from outside, in a file or from another program, is the subject of [Enums](../../building-blocks/enums/README.md).

<a id="ch-08"></a>
## `CH-08` A Table of Your Own
<!-- Ways to Choose |  | The fourth way: a dictionary from a name to a function, filled while the program runs -->
Sometimes the kind arrives as a word: `"circle"` in a file, or `.png` at the end of a file's name. Then the simplest card is a dictionary from the word to a function. You fill it yourself.

```python
AREAS = {}                                   # the name of a kind -> what to do

def kind(name):
    def enter(function):
        if name in AREAS: raise ValueError(f"{name} already has an entry: {AREAS[name].__name__}")
        AREAS[name] = function
        return function
    return enter

@kind("circle")
def circle_area(pen): return math.pi * pen["radius"] ** 2

@kind("rect")
def rect_area(pen): return pen["a"] * pen["b"]

def area(pen):
    try: rule = AREAS[pen["kind"]]
    except KeyError: raise ValueError(f"no rule for {pen.get('kind')!r}, I know {', '.join(sorted(AREAS))}") from None
    return rule(pen)
```

```text
$ python3 table.py
40.3 m2
```
```text
$ python3 table.py unknown
refused: no rule for 'hexagon', I know circle, rect
```
```text
$ python3 table.py twice
refused: rect already has an entry: rect_area
```

The lines above are the core of [table.py](table.py). `@kind("rect")` above a function means "enter this function in the table under `rect`". The second run asks for a hexagon, the third enters `rect` twice.

- **Anybody can add an entry**, also a file that's loaded much later. That's how a program takes in additions that other people wrote.
- **Nobody counts the cases.** The compiler can't warn about the missing hexagon, so the program has to refuse it with a sentence that names what it knows. Both checks above are yours to write. Without the check in `enter`, the second `rect` silently replaces the first, and which one wins depends on the order in which files are loaded.
- **The function has to be loaded.** An entry in a file that nobody imports doesn't exist. It's the most common reason for "no rule for ...".

<a id="ch-09"></a>
## `CH-09` Duck Typing
<!-- Ways to Choose |  | What Python really asks, and when it notices that a method is missing -->
In `loop.py` the three classes have no parent in common. Python doesn't mind. It looks for the name `area` in the object and then in its class, and if it finds something that can be called, it calls it. The saying goes: if it walks like a duck and quacks like a duck, it's a duck.

The price is the moment of the discovery. Here somebody put a bench into the ninth place of the row and gave it no `area`:

```text
$ python3 loop.py bench
stopped: 'Bench' object has no attribute 'area'
```

Eight pens were already added when the program stopped at the ninth. If the loop had written each result into a file, eight lines would be there now. With a compiler the program would never have started. For Python there are checking programs that read the text beforehand and find the bench, if you write down which methods you expect. The page about [Interfaces](../../building-blocks/interfaces/README.md) shows both styles side by side.

<a id="nk-10"></a>
## `NK-10` New Kind or New Word?
<!-- New Kinds & New Words | What has to change | Which design lets you add a ring, and which one lets you add posts -->
The donkey needed one new card. "Brush!" needed a new line on every card. Draw it as a table: a row for each kind, a column for each word, and in each field a small piece of work. Every design has to fill all the fields. It can only choose how to cut the table into files.

![A table with the kinds circle, rect, triangle and ring as rows and the words area, fence and posts as columns. On the left it's cut into rows, one class per kind: a new row is one new file. On the right it's cut into columns, one function per word: a new column is one new file](./figures/matrix.svg)

*Figure 9: The same twelve fields, cut in two directions. Whatever runs across your cut is expensive.*

This isn't only an opinion. The program [adding.py](adding.py) writes the shelter in both designs, adds a ring and then a word, and lets Java's compiler count the old places that are now wrong:

```text
$ python3 adding.py
                       new kind Ring   new word posts
methods in the kinds    0 to change       3 to change
a switch per word       2 to change       0 to change
Circle is not abstract and does not override abstract method posts() in Pen
the switch expression does not cover all possible input values
```

- **Methods in the kinds** (rows): a new kind touches nothing old. A new word touches all three classes. The last line but one is what the compiler says at the first of them.
- **A `switch` per word** (columns): a new word is one new function. A new kind touches both switches, `area` and `fence`.

In 1998 Philip Wadler gave this the name **expression problem**: to add rows *and* columns without touching old text and without losing the compiler's checks [[5]](#r5). Languages have found ways around it, each with a price. A **default method** is a version in the parent that all children get who don't bring a better one: `posts()` could count one post for every two meters of fence, whatever the shape. Rust lets you write a new trait for types that somebody else made. The pattern [Visitor](../../behavioral-patterns/visitor/README.md) turns the table on its side, so that classes get cheap new words and expensive new kinds.

**The practical question**: which list is really closed? The kinds of a traffic light, a payment's states or the nodes of a language's grammar change rarely, and people always want to do new things with them: cut by words. Drivers, file formats and payment providers keep coming, and what they have to do stays the same: cut by kinds.

<a id="nk-11"></a>
## `NK-11` Choosing by Two Things
<!-- New Kinds & New Words |  | Who may share the yard? When one card isn't enough -->
"May these two share the yard?" No single card can answer that. It depends on both animals. A call such as `a.share(b)` looks at the card of `a` only. Java, C++, Python, Go and Rust all choose by one object, the one before the dot.

Three ways out:

1. **A table with two keys.** The clearest one if there are few kinds.
2. **Two calls in a row** (**double dispatch**): `a.share(b)` finds out what `a` is and then calls `b.share_with_dog(self)`, which finds out what `b` is. No table is needed, but each new kind gives every other class a new method.
3. **A language that looks at all arguments.** In Julia, a language for numerical work, a function can have many versions, and the types of *all* arguments choose one. Its manual calls this **multiple dispatch** [[6]](#r6). Such a rule reads `share(a::Dog, b::Horse) = "only on a lead"` there (not run here).

```python
class Animal: pass
class Horse(Animal): pass
class Pony(Horse): pass
class Dog(Animal): pass

RULES = {(Horse, Horse): "yes", (Dog, Dog): "yes", (Dog, Horse): "only on a lead"}

def share(a, b):
    found = {}                                      # how far away a rule is -> its answers
    for i, x in enumerate(type(a).__mro__):         # a pony is also a horse: its own kind, then the wider ones
        for j, y in enumerate(type(b).__mro__):
            for pair in ((x, y), (y, x)):           # dog and horse is the same question as horse and dog
                if pair in RULES: found.setdefault(i + j, set()).add(RULES[pair])
    if not found: return "nobody has decided"
    nearest = found[min(found)]                     # the rule that fits most closely
    return nearest.pop() if len(nearest) == 1 else "two rules disagree"
```

```text
$ python3 pairs.py
Horse  Horse  yes
Horse  Dog    only on a lead
Dog    Pony   only on a lead
Dog    Animal nobody has decided
```

`__mro__` is Python's list of a class and all its parents, from near to far. Two details in this program are where such tables usually fail. Dog and horse is the same question as horse and dog, so it tries both orders. And a pony is a kind of horse, so it also tries the wider kinds, and the closest rule wins. If two rules are equally close and say different things, the program says so and doesn't pick one by chance. Julia does the same: it stops with "is ambiguous" [[6]](#r6). With `n` kinds there are n × (n + 1) / 2 different pairs: 10 for 4 kinds, 210 for 20 (**calc**). Nobody fills in 210 fields without a mistake, so "nobody has decided" has to be an answer of its own.

<a id="nk-12"></a>
## `NK-12` Which Way to Take
<!-- New Kinds & New Words |  | Four questions that settle it, and what each way costs -->
Speed is rarely what decides. Ask in this order:

```mermaid
flowchart TB
  A["Does the kind arrive as a<br/>word from outside?"] -->|yes| T["Table of your own"]
  A -->|no| B["Will strangers add kinds,<br/>or will you, often?"]
  B -->|yes| O["Methods in the kinds:<br/>dynamic dispatch"]
  B -->|no| C["Is the type known where<br/>the call is written?"]
  C -->|yes| G["Generics, or a plain<br/>function"]
  C -->|no| S["Tag and switch"]
```

*Figure 10: Most programs use all four, each in its place.*

| Way | New kind | New word | Forgotten case | Loses when |
|---|---|---|---|---|
| By the object | one new class | every class | the compiler finds it, in Python only the call | words keep coming, or tiny work is called hundreds of millions of times in mixed order |
| By the types in the text | one new type | one new function | the compiler finds it | the kinds are only known at run time, or stand mixed in one list |
| Tag and `switch` | every `switch` | one new function | Java and Rust refuse it if there's no `default`, C++ warns, Go and Python say nothing | strangers want to add kinds |
| Table of your own | one new entry | one new table | only at run time | you'd like the compiler to help |

**What about the simplest way, an `if`?** For two kinds in one place it's the best of all. The second place in which the same `if` appears is the moment to choose one of the four.

So the choice is made at a card, in a table, or before the program starts. What does the processor see of all this, and why did Kwabena's walking come to 64 minutes?

# Level 3: Under the hood
What lies in the first eight bytes of an object, what the processor does while it waits for them, and what the advice "virtual calls are slow" looks like when it's measured. Then three cases: a kernel that won back speed with an `if`, a benchmark that people still argue about, and a browser that hung the wrong card on a door.

**Words of this level.** An **address** is the number of a place in memory, and a **pointer** is a value that holds one. A **register** (`x0`, `x8`, `d0`) is one of the few places inside the processor that hold a value while it's being used. To **load** means to bring a value from memory into a register. A **cycle** is the processor's smallest step. A **jump** goes on at another place in the program. A **direct** jump has its goal written into the instruction, an **indirect** one takes it from a register. **vtable** is C++'s name for the card, **vptr** for the pointer to it. **Inlining** means that the compiler puts a function's text right into its caller, so that there's no call at all.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Programs | clang with `-O2`, Java 26, Python 3.15 | the computer used |
| Load from the nearest cache | 4 cycles, 1.6 ns | typ |
| Row for measurements | 65,536 pens, up to 24 bytes each, all in the processor's caches | set |
| Shortest time per pen in a plain sum | 3 cycles, 1.2 ns, because each addition waits for the one before it | measured |

<a id="tb-13"></a>
## `TB-13` vptr & vtable Layout
<!-- The Table | Eight bytes at the front | What a circle looks like in memory, and what stands on its card -->
The card hangs on the door, so you find it before you know what's behind it. C++ does the same: every object of a class with virtual methods begins with a pointer to the table of its class. Whoever has the address of the object has the address of the card, without knowing the kind.

This program looks at the bytes of two circles and a rectangle. Addresses change at every start, so it prints distances and names.

```text
$ python3 layout.py
circle one, 16 bytes
   0  -> table of Circle
   8  3
rect, 24 bytes
   0  -> table of Rect
   8  3
  16  4
table of Circle
 -16  0
  -8  typeinfo for Circle
   0  Circle::area() const
   8  Circle::fence() const
table of Rect
 -16  0
  -8  typeinfo for Rect
   0  Rect::area() const
   8  Rect::fence() const
both circles point to the same table: yes
a circle without virtual methods: 8 bytes
```

![Three objects on the left: two circles of 16 bytes and a rectangle of 24 bytes. Each begins with a pointer. Both circles point to the same table, the rectangle to another one. In each table stand, from minus 16 on: offset to top, type information, area and fence. The pointer aims at area, in the middle of the table](./figures/layout.svg)

*Figure 11: The arrow ends at distance 0, where `area` stands. Two more entries lie in front of it. Printed by [layout.py](layout.py).*

- **0 and 8 are the words.** `area` is the first virtual method in the text, `fence` the second. Each class has the same order, so the caller needs only the number of the entry. The caller's compiled code holds "the entry at 8" and no name.
- **In front of it stand two entries for special questions** [[7]](#r7). At −8 is the type information, for `dynamic_cast` ("is this pen really a circle?") and for exceptions. At −16 is the distance to the start of the whole object. It's 0 here, and gets interesting when a class has several parents and the pointer aims into the middle of the object.
- **The price is one pointer per object.** A circle grows from 8 to 16 bytes. For a million circles that's 8 MB more, and only half as many fit into a cache (**calc**). The tables themselves don't count: there's one per class.
- **Go and Rust keep the pointer beside the object, Java in the object's header.** The three ways are drawn and compared in [Interfaces](../../building-blocks/interfaces/README.md).

Sources: [[7]](#r7).

<a id="tb-14"></a>
## `TB-14` A Call in Slow Motion
<!-- The Table |  | Two doors on weighing day, in cycles: one right guess and one wrong one -->
Kwabena walks from door three to door four. He has the floor scale in his hands. At door three sits a dog, at door four a horse. This is the same moment in the processor. The loop is compiled to seven instructions per pen:

```text
$ python3 machine.py loop
ldr   x0, [x19], #0x8
ldr   x8, [x0]
ldr   x8, [x8]
blr   x8
fadd  d8, d8, d0
subs  x20, x20, #0x1
b.ne  to the first line
```

`x0` gets the address of the pen. The first `ldr x8` fetches the pointer to the card, the second one the entry for `area` from it. `blr x8` jumps there. The result comes back in `d0`, and `fadd` adds it to the sum.

The two loads depend on each other, and each takes 4 cycles. Only after 8 cycles is it certain where to jump. A processor that starts several instructions in each cycle doesn't wait for that. **It guesses the goal of the jump and works on.** The times come from a small model in [guess.py](guess.py). In it the cards of the row lie one pointer closer than in the code above: the pens stand in the row themselves, as in Build your own.

```text
$ python3 guess.py
...
 0.0 ns  cycle  0  door 3 begins, guess rect_area
 1.2 ns  cycle  3  door 4 begins, guess rect_area
 1.6 ns  cycle  4  door 3: its card is here
 2.9 ns  cycle  7  door 4: its card is here
 3.3 ns  cycle  8  door 3: address = rect_area, right
 4.5 ns  cycle 11  door 4: address = tri_area, wrong
 8.2 ns  cycle 20  door 4: tri_area begins
```

![Slow motion with two pens and the row of guesses. The processor begins rect area for door three and for door four. The card of door three arrives and confirms the guess. The card of door four says triangle: the work for door four and all that followed it is thrown away, and tri area begins 17 cycles after the door was reached](./figures/slow.svg)

*Figure 12: Door three costs nothing extra. At door four the processor has already multiplied 30 × 40 = 1,200 with the rule for rectangles, and throws it away.*

| Time | What the processor does | At the shelter |
|---:|---|---|
| 0.0 ns | door 3: starts `rect_area`, because the last one was a rectangle too. Meanwhile it loads the card | arrives with the floor scale |
| 1.2 ns | door 4: starts `rect_area` once more, before door 3 is certain | would love to be at two doors at once |
| 1.6 ns | door 3: the pointer to the card is here | reads "Dog" |
| 2.9 ns | door 4: the pointer to the card is here | reads "Horse" |
| 3.3 ns | door 3: the entry is `rect_area`. The guess was right, the result 12 counts | weighs at once |
| 4.5 ns | door 4: the entry is `tri_area`. The 1,200 is thrown away, and so is everything begun for the doors behind it | carries the scale back |
| 8.2 ns | door 4: the first instruction of `tri_area` runs | begins with the platform |

By hand: door 4 was reached in cycle 3, its real function begins in cycle 20. That's 17 cycles × 0.41 ns = 7.0 ns: 8 for the two loads, and 9 until the right instructions have come in. The 8 comes from the reference table, the 17 is the price measured in `GJ-18`. So the 9 is only what's left, chosen to fit, and not a number from Apple.

**The loads aren't the problem.** At door three they took just as long, and nobody noticed, because the work went on beside them.

<a id="tb-15"></a>
## `TB-15` Object Slicing
<!-- The Table |  | A fault that takes hours: all pens are in the list, and the sum is 0 -->
Somebody copies a horse onto a sheet of paper that only has a field "animal". What's left is an animal without a kind, and at its door hangs a card on which nothing useful stands.

In C++ an object can be copied into a variable of the parent's type. The variable has room for the parent's part, so the rest is cut off. This is called **slicing**. The new object is a real, valid `Pen`, and so its vptr points to the table of `Pen`.

```cpp
struct Pen {
    virtual ~Pen() = default;
    virtual double area() const { return 0; }                          // "nobody asks a plain pen"
};
struct Circle : Pen { double r; Circle(double r) : r(r) {} double area() const override { return 3.14159265358979323846 * r * r; } };
struct Rect : Pen { double a, b; Rect(double a, double b) : a(a), b(b) {} double area() const override { return a * b; } };

double by_copy(Pen pen) { return pen.area(); }                          // one & is missing
double by_reference(const Pen &pen) { return pen.area(); }

```

The rest of [slice.cpp](slice.cpp) puts a circle and a rectangle into a `std::vector<Pen>`, a list with room for plain pens and nothing else, then into a list of pointers, and adds up both.

```text
$ python3 slice.py
warnings: 0
circle.area()           28.27
by_copy(circle)          0.00
by_reference(circle)    28.27
sum over the copies      0.00
sum over the pointers   40.27
a Pen has 8 bytes, a Circle 16, a Rect 24
```

![On the left the circle: a pointer to the table of Circle, then the radius 3. It's copied into a place of 8 bytes. On the right the copy: a pointer to the table of Pen, and the radius is gone. Its area is 0](./figures/slice.svg)

*Figure 13: The copy isn't damaged. It's a perfect object of the wrong kind. That's why no tool complains.*

**Why it takes hours**: `circle.area()` in the debugger is right. The list has the right length. Nothing crashes, and the compiler gave 0 warnings with `-Wall -Wextra`. Only the sum is 0.00. In a real program the parent's version seldom returns such an honest 0. It returns a standard price or an empty text, and that looks nearly right.

| Where it hides | Cure |
|---|---|
| a function takes `Pen pen` | `const Pen &pen` |
| `std::vector<Pen>` | a list of pointers, `std::vector<std::unique_ptr<Pen>>`, or `std::variant` for a closed list of kinds |
| `catch (Error e)` | `catch (const Error &e)` |
| the parent can be made at all | make it abstract: `virtual double area() const = 0;` |

The last cure is the strongest, because it turns the silent fault into an error of the compiler. With it, the same file isn't compiled any more, and the first complaint is:

```text
$ python3 slice.py cure
parameter type 'Pen' is an abstract class
...
```

It doesn't help if the parent has to be usable on its own. Then forbid copying in the parent. The C++ Core Guidelines ask for exactly that, and have a rule with the short title "Don't slice" [[1]](#r1).

**Other languages**: a variable in Java, Python and C# (for classes) holds a reference, so nothing is cut off. In Rust a list of mixed kinds has to hold pointers, and the compiler insists. In Go a value put into an interface keeps its kind.

**Two neighbors of this fault** are worth knowing. The line `virtual ~Pen() = default;` in the program isn't decoration: whoever deletes a child through a pointer to the parent needs it, or C++ promises nothing about what happens. And a virtual method called in a constructor runs in the parent's version in C++, but in the child's version in Java, before the child's fields are set ([Classes & Objects](../../building-blocks/classes-objects/README.md)).

Sources: [[1]](#r1).

<a id="gj-16"></a>
## `GJ-16` Indirect Branch Prediction
<!-- Guessing the Jump | What the processor remembers | How a processor knows where a call will go before the card has arrived -->
To guess the goal of a jump is called [Branch Prediction](../../../hardware-silicon/cpu-execution/branch-prediction/README.md). Kwabena's rule was "the same as last time". A processor's rule is better: "what came last time after *this* kind of beginning?" Whoever walks the same corridor every week knows that after two dogs comes the horse.

- **A table in the processor** remembers where jumps went. It's looked up with the address of the jump itself, before the instruction has even been understood.
- **The recent past is part of the question.** A design published by André Seznec in 2011, ITTAGE, has several tables: one is asked with the last few jumps, the next with more of them, the next with many more. The longest past that has an entry wins [[8]](#r8). So one and the same call in a loop can have different guesses, one for each stretch of the corridor. How Apple's processors do it isn't public, but the measurements below fit this picture.
- **The check comes later.** The guess is held against the address from the card when it has arrived. If both agree, nothing happens. If not, everything after the jump is thrown away.
- **It's only memory, so it has an end.** This is what the end looks like. The row has three kinds in random order, and after some number of pens the same row begins again:

```text
$ python3 speed.py repeat
3 kinds at random, the same row again after
    12 pens    2.59 ns
   100 pens    2.64 ns
   500 pens    3.81 ns
  1000 pens    5.92 ns
  2000 pens    6.75 ns
  4000 pens    6.84 ns
  8000 pens    6.81 ns
 16000 pens    6.83 ns
 65536 pens    6.86 ns
```

![A curve of the time per pen against the length of the row that repeats. Up to 100 pens it stays near 2.6 nanoseconds, then it climbs, and from 2,000 pens on it stays near 6.8](./figures/repeat.svg)

*Figure 14: Up to about 100 pens the processor knows the corridor by heart. At 2,000 it's as lost as in a row that never repeats. The horizontal axis has equal steps for equal factors. Measured by [kinds.c](kinds.c).*

That also is a warning for benchmarks: **a test with twelve pens in a loop shows the speed of a processor that knows the answers.** Real rows are long and don't repeat.

Sources: [[8]](#r8).

<a id="gj-17"></a>
## `GJ-17` Kinds Against Order
<!-- Guessing the Jump |  | Is it the number of kinds that costs, or their order? -->
"Virtual calls get slow when there are many types." Is that so? This program calls the smallest possible method, one multiplication, for 1 to 16 kinds. Once they come in turns (circle, rectangle, triangle, circle, ...), once at random. The kinds, the tables and the memory are the same in both columns. Only the order changes.

```text
$ python3 speed.py kinds
kinds   in turns   at random
    1    1.23 ns     1.23 ns
    2    2.25 ns     5.62 ns
    3    3.27 ns     6.85 ns
    4    3.27 ns     7.45 ns
    8    3.27 ns     8.26 ns
   16    3.27 ns     8.64 ns
```

![Two curves against the number of kinds. In turns the time goes from 1.2 to 3.3 nanoseconds at three kinds and then stays level up to 16. At random it jumps to 5.6 at two kinds and climbs to 8.6 at 16](./figures/kinds.svg)

*Figure 15: Sixteen kinds in turns are faster than two at random. Measured by [kinds.c](kinds.c).*

- **The order costs most.** At 16 kinds, 3.27 ns in turns stand against 8.64 at random.
- **From three kinds on, their number costs nothing more**, as long as the order can be learned.
- **But learned isn't free here.** One kind takes 1.23 ns, three in turns 3.27. Whether some guesses are still wrong or a right guess from a larger table simply comes later, this measurement can't tell. The value for turns also moves a little between runs of the program: 2.9 to 3.3 ns from three kinds on.
- **At random the curve flattens out**, and the next topic says at which height.

The measurement in [Interfaces](../../building-blocks/interfaces/README.md) had three kinds sorted and mixed, 1.23 against 8.11 ns. There one more value had to be loaded for each call, so its mixed row isn't this one.

<a id="gj-18"></a>
## `GJ-18` The Price of a Wrong Guess
<!-- Guessing the Jump |  | A formula with two numbers that meets the measurement, from two kinds on -->
If the next kind is drawn at random from `k` kinds, no memory helps. Whatever the processor guesses, it's right once in `k` times. So the share of wrong guesses is 1 − 1/k, and the time should be

**time per call = base + (1 − 1/k) × price of a wrong guess**

There are two unknown numbers. Take them from two rows of the measurement, k = 2 and k = 16: base + 0.5 × price = 5.62 and base + 0.9375 × price = 8.64. The difference is 0.4375 × price = 3.02, so a wrong guess costs **6.9 ns**, or 17 cycles, and the base is 5.62 − 3.45 = 2.2 ns (**calc**, from a run with these values). The other rows weren't used, so they can test the formula:

```text
$ python3 guess.py
kinds  wrong guesses  1 - 1/k   expected time
    2       50.0%      50.0%      5.65 ns
    3       66.6%      66.7%      6.80 ns
    4       74.8%      75.0%      7.38 ns
    8       87.5%      87.5%      8.24 ns
   16       93.7%      93.8%      8.67 ns
...
```

For 3, 4 and 8 kinds it says about 6.8, 7.4 and 8.2 ns. Measured were 6.85, 7.45 and 8.26. **For one kind it fails.** It says 2.2 ns, and 1.23 were measured. So the base isn't the time of a well-guessed call. It belongs to rows in which wrong guesses keep happening. Why it's higher there isn't explained by this measurement.

With a thousand kinds at random, a call would take about 2.2 + 6.9 = 9.1 ns, and never much more, as long as the tables and functions stay in the cache.

**When does it matter?** Compare the 6.9 ns with the work behind the call. For one multiplication it's most of the time. For a method that works for 1 µs it's 0.7 %, even if every single guess is wrong (**calc**). And a program that makes 10,000 such calls to answer a request loses 0.07 ms.

<a id="sp-19"></a>
## `SP-19` Five Designs for One Sum
<!-- Speed | The same sum, five designs | What a switch, a table, a formula and one list per kind really save -->
Rina's cure was to sort the list. A program has more cures. The five designs below add up the floors of the same 65,536 pens, once in mixed order and once sorted by kind. Three of them run a second time with four sums side by side, so that an addition needn't wait for the one before it. The program first checks that all eight get the same sum, except for rounding in the ninth digit.

```text
$ python3 speed.py designs
same sum in all eight
                       mixed    by kind
virtual call          7.69 ns   1.23 ns
table of one's own    7.12 ns   1.23 ns
switch                5.36 ns   1.23 ns
one formula           1.22 ns   1.22 ns
one array per kind    1.22 ns   1.22 ns
virtual, 4 sums       8.63 ns   1.04 ns
formula, 4 sums       0.59 ns   0.59 ns
per kind, 4 sums      0.31 ns   0.32 ns
```

![Pairs of bars for eight runs. In mixed order: virtual call 7.7, own table 7.1, switch 5.4, one formula 1.2, one array per kind 1.2 nanoseconds. Sorted by kind these five all take 1.2. With four sums: virtual call 8.6 mixed and 1.0 sorted, one formula 0.6, one array per kind 0.3](./figures/designs.svg)

*Figure 16: Sorted by kind, the first five are a tie, but only because all of them wait for the additions. The three on the right don't wait, and there the call shows. Measured by [designs.cpp](designs.cpp).*

- **The tie on the sorted side hides something.** With one sum, each addition waits 1.2 ns for the one before, and a call that's guessed right fits into this wait. With four sums the wait is gone: the virtual call takes 1.04 ns per pen, the plain arithmetic of one array per kind 0.32. So a call that's guessed right is cheap, but it isn't free: you see it as soon as nothing else is slower.
- **Virtual call and table of one's own are a tie.** Both load an address and jump to it.
- **The `switch` has to guess as well.** The compiler makes comparisons out of it here (`python3 machine.py choose` shows `cmp` and `b.eq`), and each of them is a jump that can go wrong. In mixed order it's 1.4 times faster than the virtual call. Against the table of one's own the gap is just under a third, too small to lean on. One difference is that the kind lies in the pen itself, one load away. Whether that's the reason, this program doesn't test. How such guesses work is told in [Quicksort](../../../data-structures-algorithms/sorting-selection/quicksort-quickselect/README.md).
- **One formula** has nothing left to choose. All three floors are "a number × a × b": π for the circle (whose radius stands there twice), 1 for the rectangle, ½ for the triangle. The kind picks a *number* and not a *function*, and a number can't be jumped to wrongly. It loses on the day when a kind doesn't fit the formula. The ring already doesn't: its floor is π × (a² − b²).
- **One array per kind** is Rina's sorted list, built into the data. In mixed order it gains the most, because there is no mixed order any more. It's also the design that gains most from four sums. The price: whoever needs the pens in their old order (to draw them from back to front, for example) has lost it, and each new kind needs an array and a loop in every function.
- **Sorting itself costs time.** It pays if the row is walked many times, or if it's kept sorted.

How data is laid out for loops like these is the subject of [Cache-Friendly Layouts](../../../data-structures-algorithms/optimization/cache-friendly-layouts/README.md).

<a id="sp-20"></a>
## `SP-20` Devirtualization
<!-- Speed |  | One word, final, and the compiler makes seven instructions out of a call -->
What the processor can't see past, the compiler can't either. If it knows which function will run, it can put its text into the caller and then simplify both together. That's often worth more than the jump. Here's the same line, `return p->area() + 1`, compiled twice. (In this file π is written as 3, so that it fits into one instruction. It's the `#3.0` below.) In the first, `p` points to a `Circle`, and somebody might still write a child of `Circle`:

```text
$ python3 machine.py open_class
   0  stp    x29, x30, [sp, #-0x10]!
   4  mov    x29, sp
   8  ldr    x8, [x0]
  12  ldr    x8, [x8]
  16  blr    x8
  20  fmov   d1, #1.00000000
  24  fadd   d0, d0, d1
  28  ldp    x29, x30, [sp], #0x10
  32  ret
```

In the second the class is marked `final`, "nobody will ever inherit from this":

```text
$ python3 machine.py final_class
   0  ldr    d0, [x0, #0x8]
   4  fmov   d1, #3.00000000
   8  fmul   d1, d0, d1
  12  fmul   d0, d0, d1
  16  fmov   d1, #1.00000000
  20  fadd   d0, d0, d1
  24  ret
```

No table, no jump, no call: three multiplications and additions on the radius at distance 8. The compiler also needn't save anything before a call that doesn't happen.

| What tells the compiler | Where |
|---|---|
| `final` at the class or method | C++, Java |
| `sealed`: this class has no children | C# [[33]](#r33). In Java and Kotlin the same word means "these are all the children" [[4]](#r4)[[34]](#r34) |
| only one class that has the method is loaded so far. If a second comes, the code is thrown away | Java [[10]](#r10) |
| the object is made in the same function, so its type is known | C++ |
| the whole program is compiled at once, and there's only one child | C++ with `-fwhole-program-vtables` and [Link-Time Optimization](../../../languages-compilers/compiler-optimization/link-time-optimization/README.md) |
| what was seen while the program ran | Java, the next topic |

The last row is the most interesting one, because it's a guess with a check, like Kwabena's: "if it's a circle, do this right here, otherwise make the normal call."

<a id="sp-21"></a>
## `SP-21` One Place in the Text, Three Classes
<!-- Speed |  | Why Java's fast call becomes four times slower when a third class comes by, and stays so -->
Java writes down at each call which classes come by there. Its compiler, HotSpot, trusts this note. The program walks along a row of circles, then a mixed row of circles and rectangles, then one with triangles too, and then *the first row again*. It's always the same line of text, in the function `total`.

```text
$ python3 sites.py speed
phase 1: circles                          1.23 ns
phase 2: circles and rectangles           4.58 ns
phase 3: triangles too                   12.07 ns
phase 4: only circles again               4.50 ns
phase 5: only circles, at another place   1.23 ns
```

![Five bars. Only circles 1.2 nanoseconds. Circles and rectangles 4.6. Triangles too 12. Only circles again 4.5. Only circles, at another place in the text, 1.2](./figures/java.svg)

*Figure 17: The first and the fourth bar are the same row of the same circles. The place remembers what it has seen. Measured by [Sites.java](Sites.java).*

The compiler tells what it decided, if you ask with `-XX:+PrintInlining`. The program keeps the lines about our call and leaves out the counts:

```text
$ python3 sites.py decisions
phase 1: circles
    @ 27 Circle::area (14 bytes) inline (hot)
    old code thrown away
phase 2: circles and rectangles
    old code thrown away
    @ 27 Circle::area (14 bytes) inline (hot)
    Rect::area (10 bytes) inline (hot)
phase 3: triangles too
    old code thrown away
    @ 27 Pen::area (2 bytes) failed to inline: virtual call
phase 4: only circles again
    nothing new
phase 5: only circles, at another place
    @ 27 Circle::area (14 bytes) inline (hot)
```

- **One class seen**: the body of `Circle::area` is copied into the loop, behind a check "is it really a circle?" In phase 1 the code was thrown away once as well. Why, the output doesn't say, and the next version decided the same.
- **Two classes**: both bodies are copied, with a comparison in front. In a random row that comparison is guessed wrongly half of the time.
- **Three classes**: HotSpot gives up. It writes down two classes per call (`TypeProfileWidth`), and a third doesn't fit [[9]](#r9). "Failed to inline: virtual call." One exception: if one class makes up at least 90 % of the calls, its body is still copied [[10]](#r10)[[11]](#r11).
- **Circles again**: the code isn't made anew. Every guess of the processor is right now, and still each call takes 4.50 ns instead of 1.23, because it's a real call and no longer part of the loop.
- **Another place**: the same text in the function `other` has seen only circles. It's as fast as at the beginning. So neither the circles nor the computer got slower.

**What to do with it.** Small helpers that everybody uses (`forEach`, a comparison, `equals`) see all classes of the program, so they're the first ones to be given up. If a measurement shows such a place, give the hot loop its own copy of the helper. Don't do it on suspicion: a benchmark that runs only one class shows the first bar, and the real program lives in the third. The idea of remembering several types at a call is from 1991, from the language Self [[12]](#r12).

Sources: [[9]](#r9)[[10]](#r10)[[11]](#r11)[[12]](#r12).

<a id="sp-22"></a>
## `SP-22` Monomorphization
<!-- Speed |  | What it costs to choose before the program runs: one copy of the loop for each type -->
Rina could also have a list of her own for each kind, with the whole instruction written on it: one for parrots, one for dogs, one for horses. No card is read any more. But there are three lists now, and with twenty kinds there'd be twenty.

C++ and Rust do that with generics. For each type that's used, the compiler writes a copy of the function. Rust's book calls it **monomorphization**, and says that generic code runs as fast as if it had been written for the type by hand [[13]](#r13). Here are the sizes of our loop, once with virtual calls, and three copies from one C++ template:

```text
$ python3 machine.py sizes
  92 bytes  one_loop(Pen const* const*, int)
 236 bytes  copied_loop<Circle>(Circle const*, int)
 216 bytes  copied_loop<Rect>(Rect const*, int)
 244 bytes  copied_loop<Triangle>(Triangle const*, int)
```

One loop for all kinds takes 92 bytes, the copies between 216 and 244 each, because the compiler has unrolled them to do several pens per round. For one small loop nobody cares. For a large function that's used with 50 types, it makes the program longer, the build slower, and fills the cache for instructions.

So there are two ends, and languages choose differently:

| | One copy per type | One body for all types |
|---|---|---|
| Who | C++ templates, Rust's generics | Java's generics, Rust's `dyn`, C++'s virtual methods |
| At run time | no choice left, everything can be inlined | a card is read at each call |
| Size | grows with the number of types | stays |

**Go stands in between.** It makes one copy per *shape* of memory, not per type. All pointers have the same shape and share one copy, which gets a **dictionary** as a hidden argument that says which type it is this time [[14]](#r14). So a generic function over pointers isn't automatically faster than an interface in Go.

Sources: [[13]](#r13)[[14]](#r14).

<a id="sp-23"></a>
## `SP-23` What Python Remembers
<!-- Speed |  | An instruction that rewrites itself after it has met a circle -->
Python looks up a name at each call, which sounds hopelessly slow. Since version 3.11 it does the same as Kwabena: it keeps the last scale in its hands. An instruction that has run a few times replaces itself by a special version for the kind it has met, with a check in front [[15]](#r15). You can watch it:

```text
$ python3 remember.py
before the first call: LOAD_ATTR
after circles only:    LOAD_ATTR_METHOD_WITH_VALUES
one kind          37.5 ns per pen
three, by kind    38.5 ns per pen
three, in turns   47.8 ns per pen
```

`LOAD_ATTR` means "look for `area` in the object, then in its class". The long name means "the class is the one I know, so take the method that I noted down". The three kinds here do the same work, so only the meeting of the kinds differs. In turns the note is wrong again and again, and a pen takes 47.8 ns instead of 37.5. That's less than a third more, and little beside the cost of a call in Python. **Here the order of the kinds isn't worth a thought.**

Sources: [[15]](#r15).

<a id="rs-24"></a>
## `RS-24` file_operations in Linux
<!-- Real Systems | Cards in C | How a kernel without classes writes to a disk, a network and nowhere with one line -->
C has no classes, and still `write` works on a file, on a terminal and on a line to another computer. Linux hangs a card on each open file. The card is a struct full of pointers to functions, filled in by hand.

![A tall wooden telephone switchboard with rows of small sockets. Below them stand plugs on cords, and on the desk lies a headset](./figures/switchboard.jpg)

*Figure 18: A switchboard for the telephones of one house or company. The caller says a name, and the operator puts the plug into the socket that belongs to it. A table of functions does the same with an entry. Photo: ArnoldReinhold, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Switchboard_3_TMW.agr.jpg). Scaled down.*

This is a complete card from Linux 6.18: the one of `/dev/null`, the file that swallows everything [[16]](#r16).

```c
static const struct file_operations null_fops = {
	.llseek		= null_lseek,
	.read		= read_null,
	.write		= write_null,
	.read_iter	= read_iter_null,
	.write_iter	= write_iter_null,
	.splice_write	= splice_write_null,
	.uring_cmd	= uring_cmd_null,
};
```

Behind `read_null` stands one line, `return 0`: "the file ends here". Behind `write_null` stands `return count`: "I took all the bytes", and it does nothing with them. And this is the caller, the part of the kernel that every `write` goes through [[17]](#r17):

```c
	if (file->f_op->write)
		ret = file->f_op->write(file, buf, count, pos);
	else if (file->f_op->write_iter)
		ret = new_sync_write(file, buf, count, pos);
	else
		ret = -EINVAL;
```

- **`f_op` is the pointer to the card**, `write` the entry. It's our `pens[i].card->area(...)` with other names.
- **An empty entry is allowed and has a meaning.** The struct has 33 pointers to functions in this version [[18]](#r18), and `/dev/null` fills in 7. The rest are 0, so the caller has to ask before it jumps, and has an answer for "can't do that": `-EINVAL`. A compiler that makes the table itself leaves no entry empty.
- **The names in front (`.write = `) are a protection.** They tie each function to its entry, whatever the order in the struct. Leave them out, and two functions of the same type can change places without a word from the compiler. You do exactly that in `BY-31`.
- **`const`** puts the card into memory that can't be written while the kernel runs. The next topic says why that matters.

A driver written today by somebody who has never talked to the authors of `write` works with it, because it brings its card along. That's the donkey behind the thirteenth door.

Sources: [[16]](#r16)[[17]](#r17)[[18]](#r18).

<a id="rs-25"></a>
## `RS-25` Guarding the Card
<!-- Real Systems |  | What happens if somebody else writes on the card, and three locks for it -->
Rina does what the card says, whatever it says. If a stranger hangs up another card, Kwabena follows it. In a program that has a fault in its memory handling, an attacker may be able to overwrite a pointer to a table, or make the program treat an object as another kind. Then the next harmless call runs what the attacker chose.

| Lock | What it checks | What it costs, what it leaves open |
|---|---|---|
| **Tables that can't be written** | `const` tables lie in memory for reading only | nothing. The *pointer* to the table lies in the object, and that can be written |
| **Control-flow integrity** (clang: `-fsanitize=cfi-vcall`) | before each virtual call: is this really the table of `Pen` or one of its children? | under 1 % in one browser benchmark with Chromium, and up to 15 % more code [[19]](#r19). A table of the right family but the wrong child passes |
| **Signed pointers** (Apple's arm64e) | the pointer in the object and the entries in the table both carry a signature. It's made with a secret key, the place in memory where the pointer lies, and the name of the class or method [[20]](#r20) | needs a processor that can do it. The programs of this page run without it |

A fourth protection isn't about the card but about the guess. Since January 2018 it's been known that an attacker can teach the processor's memory of jumps a wrong goal, and then read traces of the work that's thrown away (**Spectre**, variant 2). One cure for older x86 processors is the **retpoline**: the compiler replaces each indirect jump by a detour that catches the guess in a place where it does no harm [[21]](#r21). The program is safe, and every indirect jump now costs like a wrong guess. What that did to Linux is the first case. Newer x86 processors have a protection of their own, and the kernel's manual calls it more efficient [[21]](#r21).

**The rule for the third case**: whoever picks a function by the kind of an object has to pick it for *exactly* this kind. "Nearly an array" isn't an array.

Sources: [[19]](#r19)[[20]](#r20)[[21]](#r21).

<a id="rc-26"></a>
## `RC-26` Linux Asks First, December 2018
<!-- Real Cases | Three reports | How an if in front of a call won more than 10 % in one network benchmark -->
Imagine a rule at the shelter: "For safety, Kwabena may no longer carry anything before he has read the card." Now even the third dog in a row costs a full walk.

**What people saw.** The year began with Spectre, and Linux put retpolines in front of its indirect jumps. The network code is full of such jumps: each kind of packet has its card. In December, LWN wrote that retpolines had taken much of the pain out of the protection, but still hurt [[22]](#r22).

**What happened inside.** On its way in, a packet passes several places that call "the function for this kind of packet". There could be many kinds. In practice, nearly all packets are of a few well-known ones, such as IPv4 or IPv6, with TCP or UDP. With retpolines, each of these calls paid the full price, although the next kind was so easy to guess.

**The cure.** Paolo Abeni's patches ask first, with a comparison [[23]](#r23):

```c
#define INDIRECT_CALL_1(f, f1, ...)					\
	({								\
		typeof(f) __f1 = (f);					\
		likely(__f1 == f1) ? f1(__VA_ARGS__) : __f1(__VA_ARGS__); \
	})
```

"If the pointer on the card is the address of `f1`, call `f1` directly. Otherwise go the slow way." A comparison with a direct call has no indirect jump, so the detour isn't needed, and the processor may guess again. The kernel builds this comparison in only together with the retpolines (`CONFIG_MITIGATION_RETPOLINE`). Without them the macro is the plain call. (`likely` tells the compiler which way is the usual one. The copy `__f1` came later, so that the pointer is read only once.)

```mermaid
flowchart LR
  P["Packet with its card"] --> Q{"Entry = the function<br/>for IPv6?"}
  Q -->|yes| A["direct call"]
  Q -->|no| R{"= the one<br/>for IPv4?"}
  R -->|yes| B["direct call"]
  R -->|no| S["detour: safe,<br/>but slow"]
```

*Figure 19: The card stays, and strangers can still bring their own. Only the best-known answers get a short way.*

| When | What |
|---|---|
| 3 December 2018 | Abeni posts the patches: "> 10%" more for UDP in a benchmark of GRO, the step that joins small packets into larger ones, and a smaller but measurable gain for a flood of new TCP connections [[24]](#r24) |
| 14 December | LWN describes them, beside a second idea: calls whose goal is written into the program's text while it runs, with 10 % for the web server nginx [[22]](#r22) |
| 15 December | the helpers are taken into the network developers' tree [[25]](#r25) |
| 10 April 2026 | another place gets the helper, for the opening of TCP connections [[26]](#r26) |

**What to take from it.** This is `SP-21` by hand: two known kinds are compared, the rest takes the card. It helps where a few kinds make up nearly all calls. With many equally frequent kinds, most packets would pay for the comparisons and take the detour all the same. And each place has to be chosen by a person who knows which packets are common, which is why the list still grows after seven years.

*At the shelter*: Kwabena may not carry anything in advance, but at the door he may ask "a dog?" before he reads the whole card. The dogs' scale stands right there.

Sources: [[22]](#r22)[[23]](#r23)[[24]](#r24)[[25]](#r25)[[26]](#r26).

<a id="rc-27"></a>
## `RC-27` "Clean" Code, Horrible Performance, 2023
<!-- Real Cases |  | A sum of areas, 35 cycles against 3, and what can be concluded from it -->
In February 2023 Casey Muratori, who teaches programming for speed, published a text and a video that took on a well-known rule: "Prefer polymorphism to `if`/`else` and `switch`" [[27]](#r27). His example is this page's example: shapes, `Area()`, one sum.

**What he measured**, on his computer and in his words "a rough measure" [[27]](#r27):

![Four bars in cycles per shape, from the report. Virtual methods 35, switch 24, table of factors 3 to 3.5. Beside them this page's values in cycles: 19, 13 and 3](./figures/muratori.svg)

*Figure 20: In each pair his number stands on the left and that of `SP-19`, converted to cycles, on the right. Other processors, compilers and rows: don't compare the two colors with each other, but how each one steps down from pair to pair. His 3.0 to 3.5 is drawn in the middle. Sources: [[27]](#r27) and [designs.cpp](designs.cpp).*

| Version | Cycles per shape | His conclusion |
|---|---:|---|
| Classes with virtual methods | about 35 | following all the rules |
| One struct with a tag, and a `switch` | about 24 | 1.5 times faster |
| A table of *factors*, one formula | 3.0 to 3.5 | 10 times faster |
| With the number of corners as a second property | not given in cycles | `switch` nearly 2 times, table nearly 15 times |
| The same with the processor's wide instructions (AVX) | not given in cycles | 20 to 25 times |

**What holds up.** Our own measurement shows the same order and similar steps: 7.69 ns, 5.36 ns and 1.22 ns in mixed order. His strongest point isn't the `switch`. With all three rules in one place, he *saw* that they're one formula. Spread over four classes, that's hard to see.

**What it doesn't show.**

- **The first step changes two things at once.** The classes are reached through a list of pointers, the tagged structs lie side by side in one array. So the 1.5 is the price of virtual calls *plus* another layout.
- **The work is nearly nothing.** One multiplication is the worst case for any call. He says himself that the test only does "a very simple operation". With 1 µs of work behind each call, the difference would vanish.
- **The order isn't mentioned.** In our sorted row all three steps are gone, as long as the additions set the pace (`SP-19`). His text doesn't say in which order his shapes stand.
- **What the classes are for isn't measured**: a stranger who adds a shape without touching the loop.

**The answer from the other side.** Robert Martin, whose book "Clean Code" made the rules popular, discussed it with Muratori in writing. He agreed that such structures cost nanoseconds and aren't the way to squeeze out the last ones. He held against it that for most organizations it's cheaper to save the programmers' time than the computer's. Muratori listed programs where the nanoseconds do count, from compilers to browsers. Martin answered that it depends on the single module: some have to be that fast, others in the same program don't [[28]](#r28).

*At the shelter*: Muratori weighs a thousand mice that hold still. There the walking is everything. Martin weighs horses.

Sources: [[27]](#r27)[[28]](#r28).

<a id="rc-28"></a>
## `RC-28` The Wrong Card in Chrome, June 2023
<!-- Real Cases |  | CVE-2023-3079: an object that looked like an array got the array's shortcut -->
Behind one door lives a pony. Somebody hung the card for horses on it, because the two look so much alike. It goes well for a long time.

**What people saw.** On 5 June 2023 Google published a new version of Chrome with a short note: "High CVE-2023-3079: Type Confusion in V8", reported on 1 June by Clément Lecigne of Google's own Threat Analysis Group. And: "Google is aware that an exploit for CVE-2023-3079 exists in the wild" [[29]](#r29). Who was attacked isn't said there.

**What type confusion is.** A program treats an object as a kind that it isn't. Its fields then mean something else: a length is read where an address lies. In this way a mistake about a *type* becomes access to foreign memory.

**What was mixed up.** V8 is the part of Chrome that runs JavaScript. Where a program stores a value into an object, V8 does what Java and Python did above: it notes the kind of the object, and beside it a **handler**, a ready piece of code for this kind. JavaScript has arrays, and it has the **arguments object**, the list of values with which a function was called. That one looks like an array and is numbered like one, but it isn't one. The rule that picks the handler gave it one that was right only for arrays.

![Before the repair, arrays and arguments objects both get the handler for arrays. After it, arrays keep theirs, and arguments objects get the standard handler](./figures/chrome.svg)

*Figure 21: The wrong entry was chosen, by a rule that was right for the neighbor. Drawn after the public commit [[30]](#r30).*

**How it was repaired.** The rule now asks whether the object is an arguments object, and gives it the standard handler. The change was written on 2 June, one day after the report [[30]](#r30). It doesn't explain what the mix-up did to the object, so this page doesn't either.

**What to take from it.** A shortcut belongs to exactly one kind. Whoever adds one has to hold it against *every* kind that can come by, above all the ones that are nearly like the one it was made for.

*At the shelter*: the pony got the horses' card because it looks like a horse. The cure is a card of its own.

Sources: [[29]](#r29)[[30]](#r30).

# Build your own
You build the card by hand, in C, because there nothing is hidden: two functions, a struct with their addresses, a loop. Then a third kind moves in, a test guards the table, and you swap two entries and watch what notices it.

You need a C compiler. On a Mac, `xcode-select --install` brings one, on Linux it's in the package `gcc` or `clang`. The small starter [run.py](build/run.py) does both steps for you, compiling and running: `python3 run.py step1`. By hand it would be `cc step1.c -o step1 -lm` and then `./step1`. All files lie in the folder `build/`.

<a id="by-29"></a>
## `BY-29` A Card in Forty Lines
<!-- Build Your Own | In C, by hand | Two kinds, one loop, and a third kind that moves in without touching it -->
**Step 1.** First the card and the loop, in `pens.h`. This file will never change again.

```c
// The card that hangs on a door, and the loop that walks past all doors. It never changes again.
#include <math.h>
#include <stdio.h>
typedef struct Pen Pen;
typedef struct { double (*area)(const Pen *), (*fence)(const Pen *); } Card;   // one word, one entry
struct Pen { const Card *card; double a, b; };                                  // the card first, then two sizes

static double total_area(const Pen *pens, int n) {
    double sum = 0;
    for (int i = 0; i < n; i++) sum += pens[i].card->area(&pens[i]);
    return sum;
}
```

`double (*area)(const Pen *)` reads: `area` is a pointer to a function that takes a pointer to a pen and gives back a `double`. In `total_area` stands the whole of dynamic dispatch: go to the card, take the entry, call it, and hand over the pen itself, because the function has to know *whose* floor it computes. C++ writes the same as `pen->area()` and passes the pen silently, as `this`.

Then two kinds, each with its functions and its card, in `shapes.h`, and a short program that uses them, `step1.c`:

```c
// Two kinds. Each has its two functions and one card for all pens of its kind.
#define PI 3.14159265358979323846
static double circle_area(const Pen *p)  { return PI * p->a * p->a; }           // a = radius
static double circle_fence(const Pen *p) { return 2 * PI * p->a; }
static const Card circle = { circle_area, circle_fence };

static double rect_area(const Pen *p)  { return p->a * p->b; }                  // a, b = the two sides
static double rect_fence(const Pen *p) { return 2 * (p->a + p->b); }
static const Card rect = { rect_area, rect_fence };
```

```c
// Step 1: a table of methods by hand. Two kinds of pens, one loop that knows neither.
#include "pens.h"
#include "shapes.h"
int main(void) {
    Pen pens[] = { { &circle, 3, 0 }, { &rect, 3, 4 }, { &rect, 5, 2 } };
    for (int i = 0; i < 3; i++) printf("pen %d  %6.2f m2\n", i + 1, pens[i].card->area(&pens[i]));
    printf("total  %6.2f m2\n", total_area(pens, 3));
}
```

```text
$ python3 run.py step1
pen 1   28.27 m2
pen 2   12.00 m2
pen 3   10.00 m2
total   50.27 m2
```

By hand: π × 9 = 28.27, 3 × 4 = 12 and 5 × 2 = 10. Both rectangles share one card.

**Step 2.** The horses come. A new file, `triangle.h`, and no change to the old ones. `step2.c` builds the whole row:

```c
// A third kind, written later: a paddock with three corners and one right angle.
static double tri_area(const Pen *p)  { return p->a * p->b / 2; }               // a, b = the sides at the right angle
static double tri_fence(const Pen *p) { return p->a + p->b + hypot(p->a, p->b); }
static const Card triangle = { tri_area, tri_fence };
```

```c
// Step 2: a third kind moves in. pens.h and shapes.h stay as they are.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
int main(void) {
    Pen c = { &circle, 3, 0 }, r = { &rect, 3, 4 }, t = { &triangle, 30, 40 };
    Pen row[] = { c, r, r, t, c, t, r, c, c, t, r, t };                         // the twelve doors of weighing day
    printf("12 pens, %.1f m2, all in the same loop\n", total_area(row, 12));
}
```

```text
$ python3 run.py step2
12 pens, 2561.1 m2, all in the same loop
```

The same 2,561.1 m² as in Python. `total_area` was written before triangles existed, and it adds them up.

<a id="by-30"></a>
## `BY-30` A Test That Doesn't Trust the Card
<!-- Build Your Own |  | 1,093 rows against a plain switch, and a second check that needs no right answers -->
**Step 3.** Is the table right? The first check writes the three rules a second time, as a plain `switch`, and compares the sums for *every* row of up to six pens. Those are 1 + 3 + 9 + 27 + 81 + 243 + 729 = 1,093 rows, the empty one included (**calc**). The second check knows no areas at all. It knows only what has to be true for any shape: **if every side doubles, the floor becomes four times as large and the fence twice as long.** Its condition is written as `!(... <= ...)`, because a function that always answers 0 gives 0 / 0, which is no number, and every comparison with that is false.

Both checks stand in `checks.h`, and `step3.c` calls them with the right cards:

```c
// Two checks. Neither knows which mistake it is looking for.
static double by_switch(int kind, double a, double b) {                          // the same three rules, written a second time
    switch (kind) {
        case 0: return PI * a * a;
        case 1: return a * b;
        case 2: return a * b / 2;
    }
    return NAN;
}
static int same_as_switch(const Card *const cards[3], const double sizes[3][2]) {   // all rows of 0 to 6 pens
    int rows = 0, wrong = 0;
    for (int n = 0, count = 1; n <= 6; n++, count *= 3)
        for (int code = 0; code < count; code++, rows++) {
            Pen row[6]; double want = 0;
            for (int i = 0, c = code; i < n; i++, c /= 3) {
                row[i] = (Pen){ cards[c % 3], sizes[c % 3][0], sizes[c % 3][1] };
                want += by_switch(c % 3, sizes[c % 3][0], sizes[c % 3][1]);
            }
            wrong += !(fabs(total_area(row, n) - want) <= 1e-9 * (1 + want));
        }
    printf("  %d rows against the switch: %d wrong\n", rows, wrong);
    return wrong;
}
static int twice_as_large(const Card *const cards[3], const double sizes[3][2]) {   // all sides doubled: floor x 4, fence x 2
    int wrong = 0;
    for (int k = 0; k < 3; k++) {
        Pen p = { cards[k], sizes[k][0], sizes[k][1] }, q = { cards[k], 2 * p.a, 2 * p.b };
        double area = p.card->area(&q) / p.card->area(&p), fence = p.card->fence(&q) / p.card->fence(&p);
        wrong += !(fabs(area - 4) <= 1e-9 && fabs(fence - 2) <= 1e-9);         // 0 / 0 counts as wrong too
    }
    printf("  every side doubled, 3 kinds: %d wrong\n", wrong);
    return wrong;
}
```

```c
// Step 3: the table by hand has to give what a plain switch gives.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
#include "checks.h"
int main(void) {
    const Card *cards[3] = { &circle, &rect, &triangle };
    const double sizes[3][2] = { { 3, 0 }, { 3, 4 }, { 30, 40 } };
    int wrong = same_as_switch(cards, sizes) + twice_as_large(cards, sizes);
    puts(wrong ? "BROKEN" : "all good");
    return 0;
}
```

```text
$ python3 run.py step3
  1093 rows against the switch: 0 wrong
  every side doubled, 3 kinds: 0 wrong
all good
```

<a id="by-31"></a>
## `BY-31` Break It: Two Swapped Entries
<!-- Build Your Own |  | The compiler is silent, one test is blind, and the other one sees it -->
**Step 4.** In `step4.c`, `fence` stands where `area` belongs on the circles' card. Both have the same type, so there's no warning. At the end a second mistake: the rectangles' card has `area` in both places.

```c
// Break it: the two entries on the circle's card are swapped. The compiler says nothing, both have the same type.
#include "pens.h"
#include "shapes.h"
#include "triangle.h"
#include "checks.h"
int main(void) {
    static const Card swapped = { circle_fence, circle_area };
    const Card *cards[3] = { &swapped, &rect, &triangle };
    const double usual[3][2] = { { 3, 0 }, { 3, 4 }, { 30, 40 } }, unlucky[3][2] = { { 2, 0 }, { 3, 6 }, { 6, 8 } };
    static const Card twice = { rect_area, rect_area };
    const Card *doubled[3] = { &circle, &twice, &triangle };
    puts("circle with radius 3:");
    same_as_switch(cards, usual);
    twice_as_large(cards, usual);
    puts("circle with radius 2:");
    same_as_switch(cards, unlucky);
    twice_as_large(cards, unlucky);
    puts("rectangle with area in both entries:");
    same_as_switch(doubled, usual);
    twice_as_large(doubled, usual);
}
```

```text
$ python3 run.py step4
circle with radius 3:
  1093 rows against the switch: 966 wrong
  every side doubled, 3 kinds: 1 wrong
circle with radius 2:
  1093 rows against the switch: 0 wrong
  every side doubled, 3 kinds: 1 wrong
rectangle with area in both entries:
  1093 rows against the switch: 0 wrong
  every side doubled, 3 kinds: 1 wrong
```

- **With radius 3 the first check finds it**, in 966 of the 1,093 rows. The other 127 are the rows without a circle: 1 + 2 + 4 + 8 + 16 + 32 + 64 (**calc**).
- **With radius 2 it finds nothing.** The floor is π × 2² = 12.57 m², the fence 2 × π × 2 = 12.57 m. Two different things, one number. The rectangle of 3 × 6 (18 and 18) and the triangle with the sides 6, 8 and 10 (24 and 24) have the same property. **Whoever happens to choose these three sizes has a green test and a wrong table.**
- **The doubling check finds it both times.** It has no right answers in it that could agree by chance. Twice the radius made the "floor" only twice as large.
- **One entry twice**: now the first check is the blind one, because it never asks for a fence. The doubling check sees a "fence" that grew by four.
- **An entry that's missing**, `{ rect_area }`, leaves a 0 in the table. `-Wextra`, which `run.py` sets, warns about it. Without that warning the program crashes at the first call of `fence`.
- **What the doubling check wouldn't find**: a wrong factor, or the card of another shape. If the circle's `area` returned 3 × a², it would still grow by four. The two checks need each other. And the fence has only one of them: a wrong factor there passes both.

The cure in the program is a word in front: `{ .area = circle_area, .fence = circle_fence }`. Then the order doesn't matter any more. It doesn't help against `.area = circle_fence`, and that's what the test is for.

<a id="by-32"></a>
## `BY-32` Exercises
<!-- Build Your Own |  | A ring, a new word and the corridor -->
**1. The donkey's track.** Add a ring with an outer and an inner radius, 10 m and 7 m, without touching an old file. What should come out if both radii are the same?

<details><summary>Answer</summary>

`ex1.c`:

```c
// Exercise 1: a fourth kind, the ring-shaped track on which the donkey walks. No old file changes.
#include "pens.h"
static double ring_area(const Pen *p)  { return 3.14159265358979 * (p->a * p->a - p->b * p->b); }   // a = outer radius, b = inner radius
static double ring_fence(const Pen *p) { return 2 * 3.14159265358979 * (p->a + p->b); }              // one fence outside, one inside
static const Card ring = { ring_area, ring_fence };
int main(void) {
    Pen track = { &ring, 10, 7 }, none = { &ring, 10, 10 };
    printf("track %.1f m2, fence %.1f m, width 0: %.1f m2\n", total_area(&track, 1), track.card->fence(&track), total_area(&none, 1));
}
```

```text
$ python3 run.py ex1
track 160.2 m2, fence 106.8 m, width 0: 0.0 m2
```

By hand: π × (100 − 49) = 160.2. A ring without width has no floor, and that's a good border to test. Avoid a ring of exactly 2 m width: its floor and its fence are the same number again, since π × (a − b) × (a + b) = 2π × (a + b) if a − b = 2.

</details>

**2. A new word.** The fence needs posts, one at least every 2 m. Not every kind will have its own rule. How do you add the word without breaking the cards that already exist?

<details><summary>Answer</summary>

`ex2.c`:

```c
// Exercise 2: a new word, "posts": a post at least every 2 m. Old cards don't have it, and the loop has to live with that.
#include "pens.h"
#include "shapes.h"
typedef struct { Card old; double (*posts)(const Pen *); } Card2;                 // new entries only at the end
static double posts_usual(const Pen *p) { return ceil(p->card->fence(p) / 2); }  // the answer for all who have no better one
static double posts_rect(const Pen *p)  { return 2 * (ceil(p->a / 2) + ceil(p->b / 2)); }   // a corner needs a post
static const Card2 circle2 = { { circle_area, circle_fence }, NULL };            // forgotten, or not needed
static const Card2 rect2   = { { rect_area, rect_fence }, posts_rect };
static double posts(const Pen *p) {
    const Card2 *card = (const Card2 *)p->card;                                  // right only if every pen here has a Card2
    return card->posts ? card->posts(p) : posts_usual(p);
}
int main(void) {
    Pen pens[] = { { &circle2.old, 3, 0 }, { &rect2.old, 3, 4 } };
    printf("circle %.0f posts, rectangle %.0f posts, area as before %.2f m2\n", posts(&pens[0]), posts(&pens[1]), total_area(pens, 2));
}
```

```text
$ python3 run.py ex2
circle 10 posts, rectangle 8 posts, area as before 40.27 m2
```

The new entry stands at the end, so the old ones keep their places. An empty entry means "I have nothing better", and the caller has an answer for it, as in Linux. The circle has 18.85 m of fence, so 9.4 becomes 10 posts. The dangerous line is the one with the cast: if a pen comes along with an old, shorter card, it reads behind the end of it. That's why tables that cross the border between two programs carry their own size or a version number as the first entry.

</details>

**3. Kwabena's legs.** Write a program that counts how often he has to fetch a scale, for the row as it came and for the sorted one. Four minutes for a change, two for weighing.

<details><summary>Answer</summary>

`ex3.c`:

```c
// Exercise 3: weighing day. How often does Kwabena have to fetch a scale?
#include <assert.h>
#include <stdio.h>
#include <string.h>
static int fetches(const char *doors) {
    int n = 0; char hand = 0;                                                    // nothing in his hand at the start
    for (; *doors; doors++) if (*doors != hand) { hand = *doors; n++; }
    return n;
}
static void day(const char *name, const char *doors) {
    int f = fetches(doors), minutes = 4 * f + 2 * (int)strlen(doors);            // 4 to change the scale, 2 to weigh
    printf("%-14s %s  %2d fetches  %2d minutes\n", name, doors, f, minutes);
}
int main(void) {
    assert(fetches("") == 0 && fetches("P") == 1 && fetches("PDP") == 3);
    day("as they came", "PDDHPHDPPHDH");
    day("by species", "PPPPDDDDHHHH");
}
```

```text
$ python3 run.py ex3
as they came   PDDHPHDPPHDH  10 fetches  64 minutes
by species     PPPPDDDDHHHH   3 fetches  36 minutes
```

These are the two years of Level 1. The first scale counts as a fetch too, because his hands are empty in the morning.

</details>

The other programs of this page print the tables of Levels 2 and 3: [adding.py](adding.py), [table.py](table.py), [pairs.py](pairs.py), [layout.py](layout.py), [slice.py](slice.py), [machine.py](machine.py), [guess.py](guess.py), [speed.py](speed.py), [sites.py](sites.py) and [remember.py](remember.py). They lie one folder above `build/`.

# Reference
What's often said and isn't true, the four formulas, every term with its picture, and the sources.

<a id="rf-33"></a>
## `RF-33` What People Get Wrong
<!-- Reference | To look up | Nine sentences about polymorphism that are often heard, and what's true -->
| What people say | What's true |
|---|---|
| "Polymorphism needs inheritance." | Linux does it with a struct of pointers, Python with a name, Go with an interface and no parent classes (`CH-09`, `RS-24`). |
| "Virtual calls are slow." | A call that's guessed right took about 1 ns here in C++ and often hides behind other work. Wrong guesses and the lost inlining are slow (`GJ-17`, `SP-19`, `SP-20`). |
| "Many types make it slow." | Sixteen kinds in turns were faster than two at random (`GJ-17`). |
| "A `switch` doesn't have to guess." | It does, as long as the compiler makes jumps out of it. In mixed order it took 5.4 ns here, sorted by kind 1.2 (`SP-19`). |
| "Every `switch` over a kind is bad design." | If the list of kinds is closed and new words keep coming, it's the better cut, and the compiler counts the cases (`NK-10`). |
| "The overload with the best type is called." | The best for the type *in the text*, not for the object (`CH-06`). |
| "Without `@Override` it's the same." | Until a parameter has another type. Then it's a second method, and no error (`CH-05`). |
| "The benchmark says the call is free." | It ran with one class, or with a short row that the processor knew by heart (`GJ-16`, `SP-21`). |
| "The test with real numbers passed, so the table is right." | A circle with radius 2 can't tell floor from fence (`BY-31`). |

<a id="rf-34"></a>
## `RF-34` Formulas & Glossary
<!-- Reference |  | Four sums, and every term with its picture from the shelter -->
| Question | Formula | On this page |
|---|---|---|
| Share of wrong guesses, `k` equally frequent kinds at random | 1 − 1/k | 3 kinds: 67 % |
| Time per call at random, from 2 kinds on | base + share × price | 3 kinds: 2.2 + 0.667 × 6.9 = 6.8 ns |
| Memory for the pointers | objects × 8 bytes | 1 million: 8 MB |
| Different pairs of `n` kinds | n × (n + 1) / 2 | 4 kinds: 10 |

| Term | In plain words | At the shelter |
|---|---|---|
| **Polymorphism** | one line, different work for different types | "Weigh!" at twelve doors |
| **Dynamic dispatch** | the object decides at the moment of the call | reading the card at the door |
| **Static dispatch** | the compiler decides, from the types in the text | the list written at home |
| **Overriding** | a child class brings its own version of a method | the donkey's own card |
| **Overloading** | several functions with one name, chosen by the types of the arguments | |
| **Generics, templates** | one text for many types, filled in later | |
| **Tag** | a small value that names the kind | the name on the door |
| **vtable, vptr** | the table of a class, and the pointer to it in each object | the card, and the nail it hangs on |
| **Slicing** | a copy into a variable of the parent's type cuts off the child's part | a horse noted down as "animal" |
| **Expression problem** | to add kinds and words without touching old text | the donkey and "Brush!" |
| **Multiple dispatch** | the types of all arguments choose | "May these two share the yard?" |
| **Branch prediction** | the processor begins with the probable way | the scale already in his hands |
| **Devirtualization** | the compiler replaces a call through the table by a direct one | "there are only dogs in this corridor" |
| **Monomorphization** | one copy of the function per type | a list of her own for each kind |
| **Retpoline** | a detour for indirect jumps that catches the guess | "carry nothing before you've read the card" |
| **Type confusion** | an object is treated as another kind | the horses' card on the pony's door |

<a id="rf-35"></a>
## `RF-35` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | C++ Core Guidelines, C.67, C.128 and ES.63, at commit 5baf9fe [link](https://raw.githubusercontent.com/isocpp/CppCoreGuidelines/5baf9fe252d034e8363217efc6e12c2215f2a442/CppCoreGuidelines.md) | `read` |
| <a id="r2"></a>2 | Java Language Specification 26, 8.4.9 Overloading [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-8.html) | `read` |
| <a id="r3"></a>3 | Christopher Strachey, "Fundamental Concepts in Programming Languages", lectures of 1967, printed in Higher-Order and Symbolic Computation 13, 2000 [link](https://www.cs.cmu.edu/~crary/819-f09/Strachey67.pdf) | `read` |
| <a id="r4"></a>4 | JEP 409, Sealed Classes [link](https://openjdk.org/jeps/409) | `read` |
| <a id="r5"></a>5 | Philip Wadler, "The Expression Problem", mail of 12 November 1998 [link](https://homepages.inf.ed.ac.uk/wadler/papers/expression/expression.txt) | `read` |
| <a id="r6"></a>6 | Julia manual, Methods [link](https://docs.julialang.org/en/v1/manual/methods/) | `read` |
| <a id="r7"></a>7 | Itanium C++ ABI, 2.5 Virtual Table Layout [link](https://itanium-cxx-abi.github.io/cxx-abi/abi.html) | `read` |
| <a id="r8"></a>8 | André Seznec, "A 64-Kbytes ITTAGE indirect branch predictor", 2011 [link](https://www.jilp.org/jwac-2/program/cbp3_07_seznec.pdf) | `read` |
| <a id="r9"></a>9 | OpenJDK 26, runtime/globals.hpp, TypeProfileWidth [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/runtime/globals.hpp) | `read` |
| <a id="r10"></a>10 | OpenJDK 26, opto/doCall.cpp [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/opto/doCall.cpp) | `read` |
| <a id="r11"></a>11 | OpenJDK 26, opto/c2_globals.hpp, TypeProfileMajorReceiverPercent [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/opto/c2_globals.hpp) | `read` |
| <a id="r12"></a>12 | Hölzle, Chambers, Ungar, "Optimizing Dynamically-Typed Object-Oriented Languages With Polymorphic Inline Caches", ECOOP 1991 [link](https://bibliography.selflanguage.org/_static/pics.pdf) | `read` |
| <a id="r13"></a>13 | The Rust Programming Language, 10.1 Generic Data Types [link](https://doc.rust-lang.org/book/ch10-01-syntax.html) | `read` |
| <a id="r14"></a>14 | Go 1.18 Implementation of Generics via Dictionaries and Gcshape Stenciling, at commit 83ee2aa [link](https://raw.githubusercontent.com/golang/proposal/83ee2aaf9fdcc1a1cf4bb4d20216fc979635cf04/design/generics-implementation-dictionaries-go1.18.md) | `read` |
| <a id="r15"></a>15 | CPython 3.15.0, InternalDocs/interpreter.md [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/InternalDocs/interpreter.md) | `read` |
| <a id="r16"></a>16 | Linux 6.18, drivers/char/mem.c [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/drivers/char/mem.c) | `read` |
| <a id="r17"></a>17 | Linux 6.18, fs/read_write.c, vfs_write [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/fs/read_write.c) | `read` |
| <a id="r18"></a>18 | Linux 6.18, include/linux/fs.h, struct file_operations [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/linux/fs.h) | `read` |
| <a id="r19"></a>19 | Clang documentation, Control Flow Integrity [link](https://clang.llvm.org/docs/ControlFlowIntegrity.html) | `read` |
| <a id="r20"></a>20 | Clang documentation, Pointer Authentication [link](https://clang.llvm.org/docs/PointerAuthentication.html) | `read` |
| <a id="r21"></a>21 | Linux kernel documentation, Spectre Side Channels [link](https://docs.kernel.org/admin-guide/hw-vuln/spectre.html) | `read` |
| <a id="r22"></a>22 | Jonathan Corbet, "Relief for retpoline pain", LWN, 14 December 2018 [link](https://lwn.net/Articles/774743/) | `read` |
| <a id="r23"></a>23 | Linux 7.4, include/linux/indirect_call_wrapper.h [link](https://raw.githubusercontent.com/torvalds/linux/v7.4/include/linux/indirect_call_wrapper.h) | `read` |
| <a id="r24"></a>24 | Paolo Abeni, "net: mitigate retpoline overhead", 3 December 2018 [link](https://lwn.net/ml/netdev/cover.1543836966.git.pabeni@redhat.com/) | `read` |
| <a id="r25"></a>25 | Linux commit 283c16a2dfd3, "indirect call wrappers: helpers to speed-up indirect calls of builtin" [link](https://api.github.com/repos/torvalds/linux/commits/283c16a2dfd332bf5610c874f7b9f9c8b601ce53) | `read` |
| <a id="r26"></a>26 | Linux commits that name "indirect call wrappers", among them 29703d7813f9 of 10 April 2026 [link](https://api.github.com/search/commits?q=repo:torvalds/linux+%22indirect+call+wrappers%22) | `read` |
| <a id="r27"></a>27 | Casey Muratori, "'Clean' Code, Horrible Performance", 2023 [link](https://www.computerenhance.com/p/clean-code-horrible-performance) | `read` |
| <a id="r28"></a>28 | Robert Martin and Casey Muratori, a discussion in writing, at commit 28736d3 [link](https://raw.githubusercontent.com/unclebob/cmuratori-discussion/28736d3dd699ae22ae494d9dcbcee48071d36187/cleancodeqa.md) | `read` |
| <a id="r29"></a>29 | Chrome Releases, posts of 4 to 8 June 2023 [link](https://chromereleases.googleblog.com/feeds/posts/default?published-min=2023-06-04T00:00:00Z&published-max=2023-06-08T00:00:00Z) | `read` |
| <a id="r30"></a>30 | V8 commit e144f3b71e64, "[ic] Fix store handler selection for arguments objects", 2 June 2023 [link](https://api.github.com/repos/v8/v8/commits/e144f3b71e64e01d6ffd247eb15ca1ff56f6287b) | `read` |
| <a id="r31"></a>31 | The Rust Programming Language, 6.2 The match Control Flow Construct [link](https://doc.rust-lang.org/book/ch06-02-match.html) | `read` |
| <a id="r32"></a>32 | The Go Programming Language Specification, Switch statements, Go 1.25 [link](https://raw.githubusercontent.com/golang/go/go1.25.0/doc/go_spec.html) | `read` |
| <a id="r33"></a>33 | C# reference, sealed modifier [link](https://learn.microsoft.com/en-us/dotnet/csharp/language-reference/keywords/sealed) | `read` |
| <a id="r34"></a>34 | Kotlin documentation, Sealed classes and interfaces [link](https://kotlinlang.org/docs/sealed-classes.html) | `read` |
