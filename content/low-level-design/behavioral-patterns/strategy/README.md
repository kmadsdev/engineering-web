<!-- HP-05.53 | deep | S -->
# Strategy
`HP-05.53` [Low-Level Design](../../README.md) › Design Patterns › Behavioral Patterns · about 44 minutes

A strategy is a piece of work that somebody hands in from outside: a rule, a formula, an opinion. The one who receives it knows only when to use it, not what's in it. Every sorted list, every price with a discount and every "sort by" button works this way. After this page you can explain at dinner how a lantern won a pumpkin show, hand a rule to a program in three forms, say what such a rule looks like in memory, and test the one promise that no programming language checks for you.

**Needs**, for Level 2: [Polymorphism](../../four-pillars/polymorphism/README.md) (one word, and each kind of thing does its own job when it hears it). **Leads to**: [State](../state/README.md), [Template Method](../template-method/README.md), [Design a Rules Engine](../../hard-problems/design-a-rules-engine/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Two Judges, One Carrier</a></td><td>How somebody can sort pumpkins without knowing anything about pumpkins</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">First Prize for a Lantern</a></td><td>How honest answers can send a pumpkin off the table</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Judges to Strategies</a></td><td>The same tent inside a computer, its seven words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 13 minutes</td></tr>
    <!-- Passing Functions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Passing Functions</h3>
    <h8>From a class to a line</h8></td>
    <td nowrap><code>PF-04</code></td><td><a href="#pf-04">Function as an Argument</a></td><td>How three classes became three lines</td></tr>
    <tr><td nowrap><code>PF-05</code></td><td><a href="#pf-05">Key or Comparison</a></td><td>Why Python asks once per element, and what can't be asked that way</td></tr>
    <tr><td nowrap><code>PF-06</code></td><td><a href="#pf-06">What a Function Remembers</a></td><td>Where the 20 percent live, and why three rules can all say 30</td></tr>
    <!-- Choosing the Rule -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Choosing the Rule</h3>
    <h8>Who decides, and when</h8></td>
    <td nowrap><code>CH-07</code></td><td><a href="#ch-07">Choosing by Name</a></td><td>Four moments to choose, and what to do with an unknown name</td></tr>
    <tr><td nowrap><code>CH-08</code></td><td><a href="#ch-08">Price Calculator</a></td><td>Three price rules against sums by hand, and what a rule may look at</td></tr>
    <tr><td nowrap><code>CH-09</code></td><td><a href="#ch-09">When an if Is Enough</a></td><td>One rule, five rules, sixty rules, and the pattern's look-alikes</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 16 minutes</td></tr>
    <!-- One Sort, Step by Step -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>One Sort, Step by Step</h3>
    <h8>From the question to the byte</h8></td>
    <td nowrap><code>SL-10</code></td><td><a href="#sl-10">Eleven Questions</a></td><td>What Veit's method asks, what it concludes, and where it trusts the rule</td></tr>
    <tr><td nowrap><code>SL-11</code></td><td><a href="#sl-11">Bytes of a Rule</a></td><td>What's in memory when a rule with 20 percent and 17 o'clock is handed over</td></tr>
    <tr><td nowrap><code>SL-12</code></td><td><a href="#sl-12">One Million Numbers, Eight Ways</a></td><td>What it costs to ask twenty million times, and which strategy costs nothing</td></tr>
    <!-- What No Type Says -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What No Type Says</h3>
    <h8>The promise behind the question</h8></td>
    <td nowrap><code>PR-13</code></td><td><a href="#pr-13">Promise of a Comparison</a></td><td>Four rules for a comparison, and a program that finds who breaks them</td></tr>
    <tr><td nowrap><code>PR-14</code></td><td><a href="#pr-14">return a - b</a></td><td>A comparison that is right for years, until two numbers are far apart</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A circle leaves the array</h8></td>
    <td nowrap><code>RC-15</code></td><td><a href="#rc-15">glibc's qsort, 1992 to 2024</a></td><td>How a comparison wrote in front of an array, and why nobody saw it for thirty years</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 4 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>Carrier, judges, check, checkout</h8></td>
    <td nowrap><code>BY-16</code></td><td><a href="#by-16">Pumpkin Show in Four Steps</a></td><td>From Veit's eleven questions to a checkout with three rules</td></tr>
    <tr><td nowrap><code>BY-17</code></td><td><a href="#by-17">Break It, and Exercises</a></td><td>Three tasks, from a fourth price rule to a judge who adds up points</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-18</code></td><td><a href="#rf-18">What People Get Wrong</a></td><td>Seven beliefs about strategies, and what's true</td></tr>
    <tr><td nowrap><code>RF-19</code></td><td><a href="#rf-19">Glossary</a></td><td>The terms beyond the seven words of Level 1, with their picture from the tent</td></tr>
    <tr><td nowrap><code>RF-20</code></td><td><a href="#rf-20">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A pumpkin show in a village tent, with one strong man and two judges. No computer needed.

<a id="id-01"></a>
## `ID-01` Two Judges, One Carrier
<!-- The Idea | A scene | How somebody can sort pumpkins without knowing anything about pumpkins -->
Five pumpkins lie on a long table, with the letters A to E. By evening they have to lie in a row, the best one on the left. Veit is the one who carries them. He's strong, he's careful, and he has no opinion on pumpkins at all.

![A show table with a striped marrow, a cucumber, an onion, a potato and a pea pod on black cloth. White cards lie beside them, one says Second Prize](./figures/vegetable-show.jpg)

*Figure 1: Somebody decided here what a second prize is, and somebody put things on the table. That needn't be the same person. Photo: Rept0n1x, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0), [source](https://commons.wikimedia.org/wiki/File:Wirral_flower_and_vegetable_show_-_DSC08216.JPG). Scaled down.*

What Veit does have is a method. He knows which two pumpkins to look at next:

1. He walks along the table once, always remembering the best one so far. At the end of the walk it changes places with the pumpkin at the left end.
2. Then he takes the others one after the other. Each one moves to the left, place by place, as long as it's better than its left neighbor.

For the word "better" he needs somebody else. In the morning that's Oksana, who has brought a scale. For her the heavier pumpkin is the better one. Veit asks "Is this one better than that one?", and she says yes or no. A weighs 14 kg, B 9, C 22, D 17 and E 11. After eleven questions the row is C, D, A, E, B, and it's right.

![A tent. Veit holds pumpkin A up behind a table with the others and asks whether this one is better than that one. Oksana stands beside a scale and says yes. Quirin waits with a magnifying glass for the afternoon](./figures/tent.svg)

*Figure 2: Veit knows when to ask, the judge knows what to answer. Neither has to know what the other one knows.*

He never asked about D and E. D was heavier than A, and A was heavier than E, so D before E needed no question. A good carrier saves questions by drawing conclusions from the old answers.

He has a second trick. The best pumpkin already lies at the left end, so every other one has to stop there at the latest. That's why Veit never looks where the table ends. He only looks at the pumpkin in front of him.

In the afternoon there's a second prize, for beauty. Oksana goes home, and Quirin takes her chair. Now see what changes in Veit's work: nothing. The same walk, the same question, another answer. **To get a new order, nobody had to teach the carrier anything. Somebody only changed the judge.**

<a id="id-02"></a>
## `ID-02` First Prize for a Lantern
<!-- The Idea |  | How honest answers can send a pumpkin off the table -->
Quirin takes beauty seriously. He looks at three things: color, shape and stem. The pumpkin that wins in at least two of them is the more beautiful one. That sounds fair.

![Three pumpkins in a triangle. A beats C in color and shape, C beats D in color and stem, D beats A in shape and stem. The arrows form a circle](./figures/circle.svg)

*Figure 3: Each answer is honest and has two good reasons. Together they form a circle, and a circle has no best one.*

The pumpkins lie in the order A to E again, and it's getting dark in the tent.

![Four pictures. D goes to the left end because it beats A. C is better than D and moves past it. C is also better than something dark on a stool. In the morning a lantern lies on the table with the first prize](./figures/dark.svg)

*Figure 4: Veit draws a conclusion that was always right with Oksana: D has won, so nobody passes D. Then C passes it.*

Follow him. On his first walk A beats C, and then D beats A, so D and A change places, and D lies at the left end. Nobody has asked about C and D. Why should he? D is better than A, and A is better than C. When it's C's turn, he asks all the same, because he asks until he hears a no. "C better than D?" "Yes", says Quirin. So C goes one place further to the left, and there the table ends. On a stool next to it stands a lantern that has gone out. Veit doesn't notice, he only asks: "Is C better than this one?" Quirin sees no color, no shape and no stem that could compete. "Of course!" So the two change places. Now Veit stands at the wall of the tent, and has to stop.

The next morning the first prize lies in front of a lantern. The most beautiful pumpkin, at least by three of Quirin's answers, sits outside on a stool and isn't in the row at all.

Nobody lied, and Veit carried exactly as he had in the morning. What broke is something that nobody had ever said aloud: **the answers have to fit together.** If D is better than A, and A is better than C, then D has to be better than C.

![Two pictures. Below each pumpkin hangs a card with its points for color: A 5, B 2, C 4, D 3, E 1. In the end the row is A, C, D, B, E and the lantern still stands on its stool](./figures/cards.svg)

*Figure 5: The cure belongs to the judge. With one ordered value on each pumpkin there can't be a circle, just as numbers can't form one.*

The next year Quirin decides by color first. Only if two pumpkins have the same color does he look at the shape, and then at the stem. Now each pumpkin has its own fixed place, and the answers fit together. The row is A, C, D, B, E.

And Veit? He could look for the end of the table at each step. That's wise, because then the lantern stays where it is. But it doesn't make Quirin's old answers right: with the circle, A, C or D wins, depending on the order in which they lay on the table.

<a id="id-03"></a>
## `ID-03` From Judges to Strategies
<!-- The Idea |  | The same tent inside a computer, its seven words, and where you used it today -->
A program that sorts is Veit. It's written once, by people who will never see your data, and it knows which two things to compare next. What "better" means, it can't know: cheaper, newer, closer, first in the alphabet? So it asks. The answer comes from a small piece of program that somebody else wrote and handed in. That piece is the strategy.

![On the left a list of entries, in the middle the sort, which knows when. On the right two rules, by weight and by beauty, which know what. The sort asks one of them: is this one better? A dashed arrow shows that the rule can be exchanged](./figures/computer.svg)

*Figure 6: The rule is plugged in from outside. The sort in the middle is the same program for both.*

| In the tent | In the computer | In one sentence |
|---|---|---|
| "Is this one better than that one?" | **Call** | A program runs another piece of program and waits for its answer. |
| Somebody who answers that question | **Function** | A piece of program with a name, which takes values and gives one back. |
| Oksana, Quirin | **Strategy** | A piece of program that's handed in from outside and does one part of the work. |
| Veit | **Context** | The program that receives the strategy and decides when it's used. |
| Asking about two pumpkins | **Comparison** | A strategy that says which of two things comes first. |
| "The answers have to fit together" | **Contract** | What both sides rely on, even if nobody checks it. |
| The table and the stool next to it | **Memory** | A long row of places. The table is your list. In the place right in front of it lies something that belongs to somebody else. |

- **Where the picture stops being true.** Veit would notice that a lantern isn't a pumpkin. Not every program does: some languages, such as C, let it compare whatever lies in the next place, because in memory everything is only numbers. Others stop with an error. And asking takes a person seconds and a computer a few billionths of a second, so a computer asks twenty million times without thinking about it.
- **Where you've met it.** "Sort by price, by rating, by distance" is one sort with three strategies. "Fastest route, avoid tolls" on a map is another: the same search for a way, with another opinion on what a road costs.

**In one breath**: One side knows when, the other knows what. So the carrier can stay the same while the judges change. But the judge's answers have to fit together, and nobody notices by themselves if they don't.

How do you hand a rule to a program, and who decides which one it gets?

# Level 2: How it works
The show gets a website. Visitors sort the entries by weight or by beauty, and the stall at the entrance sells pumpkins by the kilo, with a price rule that changes during the day.

**Words of this level.** To **pass** something to a function means to hand it over when calling. An **argument** is what's passed. An **object** is a few values together with the functions that work on them, and a **class** is the form from which objects are made. A **key** is one value per thing that is used instead of the thing when sorting. The **configuration** is a file with settings that a program reads when it starts. A **server** is a computer that works for many visitors at once. **O(n log n)** says how the work grows with the number n of things, see [Big O](../../../data-structures-algorithms/asymptotic-analysis/big-o-omega-theta/README.md).

![The browser sends sort=beauty. In the server a table of names turns the word into the function by_beauty. The sort gets it, asks it, and the sorted list goes back to the browser. The function by_weight isn't used this time](./figures/system.svg)

*Figure 7: Out of a word in the address comes a function. After the table, no part of the program asks which rule it is.*

One click of a visitor, from left to right:

1. The visitor presses "by beauty", and the browser asks for `/entries?sort=beauty`.
2. The server looks up `beauty` in a table of names and functions. A name that isn't there ends here, with an error.
3. It passes the function to the sort, together with the entries.
4. The sort calls the function each time it needs an answer.
5. The sorted list goes back to the browser.

## Reference show
| Parameter | Value | Origin |
|---|---|---|
| Entries A, B, C, D, E | 14, 9, 22, 17, 11 kg | set |
| Points for color, shape, stem | A 5 4 3, B 2 1 2, C 4 3 5, D 3 5 4, E 1 2 1 | set |
| Regular price | 3.00 euros per kg | set |
| Evening price | 20 % off from 17:00 on | set |
| Third free | of every three pumpkins, the lightest costs nothing | set |
| Basket of the examples | A, B and E: 14 + 9 + 11 = 34 kg | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="pf-04"></a>
## `PF-04` Function as an Argument
<!-- Passing Functions | From a class to a line | How three classes became three lines -->
The judge can come into the tent in three forms. In the well-known book on design patterns of 1994 a strategy is an object: one common class, and one child class for each rule [[1]](#r1). In most languages of today, a function can be passed like a number, and then the classes are often superfluous. Peter Norvig counted Strategy among the patterns that get simpler or invisible in such languages [[16]](#r16).

```mermaid
classDiagram
    class Context { sort(entries) }
    class Strategy { better(a, b) }
    Context --> Strategy : asks
    Strategy <|-- ByWeight
    Strategy <|-- ByBeauty
    Strategy <|-- ByName
```

*Figure 8: The form of 1994. The context knows only the upper box, and never which of the three it got.*

Here's one price rule in all three forms:

```python
# One rule in three forms, and what a function remembers. Run: python3 forms.py
class Evening:                                  # form 1: a class with one method, as in the book of 1994
    def __init__(self, percent):
        self.percent = percent
    def price(self, full):
        return full - full * self.percent // 100

def evening(percent):                           # form 2: a function that remembers its percent
    def price(full):
        return full - full * percent // 100
    return price

short = lambda full: full - full * 20 // 100    # form 3: no name, nothing to set

def pay(full, rule):                            # the calculator needs only "something to call"
    return rule(full)
```

`pay` is the context. It doesn't care what it gets, as long as it can call it with a price and gets a price back. This **shape** (what goes in, what comes out) is all that both sides must agree on in writing.

- **A plain function or a lambda** (a function without a name) is enough for a rule that does one thing. It's the usual choice today.
- **A function that remembers something** fits when the rule has settings, such as the 20 percent.
- **An object with a class** pays off when the rule has several functions that belong together, when it has a name to show in a list, or when somebody must open and close something for it. What a call through such an object costs is told in [Polymorphism](../../four-pillars/polymorphism/README.md#tb-14).

Sources: [[1]](#r1)[[16]](#r16)

<a id="pf-05"></a>
## `PF-05` Key or Comparison
<!-- Passing Functions |  | Why Python asks once per element, and what can't be asked that way -->
Oksana could answer every question by weighing two pumpkins. Or she weighs each one once and pins a number on it. Then Veit needs no judge at all, he compares the numbers. The second way is a **key**.

```python
sorted(entries, key=lambda p: p.kg, reverse=True)                  # Oksana: C D A E B
sorted(entries, key=lambda p: (p.color, p.shape, p.stem), reverse=True)   # color first: A C D B E
```

The second line gives three values as a key. Python compares the first ones, and only if they're equal the next: exactly Quirin's cure.

| | Key | Comparison |
|---|---|---|
| Question | "What's your number?" | "Which of you two comes first?" |
| Calls for 1 million numbers in Python 3.15 | 1,000,000, "exactly once for each input record" [[2]](#r2) | 18,622,044 (measured in `SL-12`) |
| Can form a circle | no: numbers and texts have an order of their own | yes |
| Costs | keeps one more value per element | a call for each question |

A comparison often answers with a number instead of yes and no: below 0 means "the first one comes first", 0 means "equal", above 0 "the second one comes first".

A sort is **stable** if equal elements keep their old order. Python's `sorted` promises that [[2]](#r2), `qsort` and `std::sort` don't, see [Stability](../../../data-structures-algorithms/sorting-selection/merge-sort/README.md#ms-07). So if a strategy says "equal", the old order or the library decides.

Take a key whenever there is one. Python's `sorted` only accepts keys. For an old comparison, `functools.cmp_to_key` wraps each element so that it can be compared by calling your function [[3]](#r3).

Not every opinion has a key, and that tells you something. For "wins in two of three points" you'll find no number per pumpkin that gives the same answers, because numbers can't form a circle. **If you can't write a rule as a key, check first whether it's an order at all.** One trap remains: a key that is "not a number" (NaN) isn't in order with anything, see [Zero & NaN](../../building-blocks/object-equality-hashing/README.md#bt-15).

Sources: [[2]](#r2)[[3]](#r3)

<a id="pf-06"></a>
## `PF-06` What a Function Remembers
<!-- Passing Functions |  | Where the 20 percent live, and why three rules can all say 30 -->
"20 % off" is a rule with a setting. Where does the 20 live, if the context passes only a price? The function carries it along. A function together with the variables that it remembers is called a **closure**. In `forms.py`, `evening(20)` makes such a function.

What it remembers is the variable, not always the value. This is the best-known trap:

```python
late = [lambda full: full - full * percent // 100 for percent in (10, 20, 30)]
now = [evening(percent) for percent in (10, 20, 30)]
print("one variable:", [rule(10000) for rule in late])
print("one each:    ", [rule(10000) for rule in now])
assert [rule(10000) for rule in now] == [9000, 8000, 7000]
```

```text
$ python3 forms.py
three forms:  8160 8160 8160
one variable: [7000, 7000, 7000]
one each:     [9000, 8000, 7000]
```

In the row "one variable", all three rules share a single `percent`. The loop ended at 30, so all of them take 30 % off. In the last row each call of `evening` makes a variable of its own. (`assert` stops the program if what follows it isn't true.)

The second trap is a rule that changes what it remembers, such as a counter of discounts given. On a server many visitors share one rule object, and their threads (several runs through the program at the same time) then write into the same place, see [Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md). **A rule that everybody uses remembers only what never changes.** What belongs to one visit comes in as an argument.

<a id="ch-07"></a>
## `CH-07` Choosing by Name
<!-- Choosing the Rule | Who decides, and when | Four moments to choose, and what to do with an unknown name -->
Somebody has to say "today Quirin". The later that's decided, the more freely you can change your mind, and the later you notice a mistake.

| When | Who decides | Example | A wrong choice shows |
|---|---|---|---|
| While writing | the programmer | `sorted(entries, key=by_weight)` | in the test |
| At the start of the program | the operator | `price_rule = evening` in the configuration | at the start, if you check there |
| At each call | the visitor | `?sort=beauty` | in this one answer |
| While it runs | the program itself | a sort that changes its method when the data are bad for it, see [Inside Real Libraries](../../../data-structures-algorithms/sorting-selection/quicksort-quickselect/README.md#in-25) | in the time it takes |

For the second and third row a rule needs a name, and the names need a table:

```python
RULES = {"regular": regular, "evening": evening, "third-free": third_free}

def find_rule(name):
    if name not in RULES:
        raise ValueError(f"no rule called {name!r}, there are: {', '.join(RULES)}")
    return RULES[name]
```

```text
$ python3 step4.py gold
not started: no rule called 'gold', there are: regular, evening, third-free
```

The table is also a gate. Only what stands in it can be chosen, so a visitor can't call just any function of your program. And a name in the configuration is looked up at the start, not at the first customer: a program that refuses to start is noticed at once. When rules are renamed, old names stay in the table for as long as somebody may still send them.

![A tool changer of a milling machine. Two chains hold dozens of drills and cutters, each in a numbered holder. An arm with two grippers turns between the chain and the machine](./figures/tool-changer.jpg)

*Figure 9: The same idea in steel. The holders have numbers, and all of them fit the same grippers, so the machine only needs a number to work with another tool. Photo: GaspariniMB, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Chain_type_changer_and_arm_with_two_grippers.jpg). Scaled down.*

Linux does this for every TCP connection, the kind that carries most web pages. How fast to send is decided by a strategy. In the source it's a list of functions that belong together (one says what to do when data gets lost, another when it arrives), called `tcp_congestion_ops` [[4]](#r4). A program picks one per connection by its name, a text such as `bbr`, with the option `TCP_CONGESTION`. Without special rights it can only choose names from a list that the operator allows [[5]](#r5). What these strategies do is told in [Congestion Control](../../../networking/tcp/congestion-control/README.md).

Sources: [[4]](#r4)[[5]](#r5)

<a id="ch-08"></a>
## `CH-08` Price Calculator
<!-- Choosing the Rule |  | Three price rules against sums by hand, and what a rule may look at -->
At the checkout of the stall the question isn't "which is better" but "how much". The pattern is the same: the checkout knows when a price is needed, the rule knows what it is.

```python
def regular(visit):
    return CENTS_PER_KG * sum(p.kg for p in visit.basket)

def evening(visit):                         # 20 % off from 17:00 on
    full = regular(visit)
    return full - full * 20 // 100 if visit.hour >= 17 else full

def third_free(visit):                      # of each three, the lightest costs nothing
    kgs = sorted((p.kg for p in visit.basket), reverse=True)
    return CENTS_PER_KG * (sum(kgs) - sum(kgs[2::3]))
```

Now the sums by hand, for A, B and E at 18:00. They're worked out on paper first, and the program has to agree:

- **Regular**: 14 + 9 + 11 = 34 kg, times 3.00 is 102.00 euros.
- **Evening**: 20 % of 102.00 is 20.40, so 81.60 remain. At 16:00 it's still 102.00.
- **Third free**: the lightest of the three is B with 9 kg. 25 kg times 3.00 is 75.00.

```text
$ python3 step4.py evening
nothing  at 18:00     0.00 euros
A        at 18:00    33.60 euros
A B E    at 16:00   102.00 euros
A B E    at 18:00    81.60 euros
```

Money is counted in cents, as whole numbers. `//` divides and rounds down, so here the discount is rounded down and not the price. That's a decision, and it belongs in the rule.

**What may a rule look at?** The regular price needs the basket. The evening price also needs the hour, and the next rule will need the customer. If each of these is an argument of its own, every new wish changes all rules and the checkout. Three ways out, each with a price:

| Way | Good for | What it costs |
|---|---|---|
| One object with everything about the visit (`Visit` in the program: a basket and an hour) | values that differ per visit | a rule can see more than it needs, and a test has to build a whole visit |
| The rule remembers it from the start (`evening(20)`) | settings that stay the same | somebody has to build the rule before it's used |
| The rule fetches it itself, such as the time | nothing | the same basket has two prices, and a test can't set the clock |

**Two rules at once** aren't a matter of course. "Third free" and then 20 % off gives 75.00 − 15.00 = 60.00 euros. If each discount is taken from the full price, it's 102.00 − 27.00 − 20.40 = 54.60. One calculator with one slot forces you to say which. How to put rules around each other is told in [Decorator](../../structural-patterns/decorator/README.md#lo-07).

<a id="ch-09"></a>
## `CH-09` When an if Is Enough
<!-- Choosing the Rule |  | One rule, five rules, sixty rules, and the pattern's look-alikes -->
Nobody hires a judge to say which of two numbers is larger. If there are two cases that never change, an `if` in one place is shorter and easier to read than any strategy. Each form has its time:

| Situation | Take | Because |
|---|---|---|
| Two or three cases, one place, one team | `if` | everything stands on one screen |
| The same `if` in several places, or rules from other teams | strategies in a table | a new rule is one function and one line, and the checkout stays as it is |
| Sixty rules that differ only in numbers ("10 % from 30 kg", "15 % from 50 kg") | one rule with a table of data | sixty functions with the same body are data in disguise |
| People outside the team write rules, with conditions and priorities | a rules engine, a program that reads rules as data and decides which one applies | then rules need versions, tests and an order among themselves |

The step from the second to the third row is missed most often. Once somebody copies a rule to change a number, the number belongs in the data.

**Its neighbors look alike in a drawing**: a box that holds another box. The difference is who does the exchange and why.

| Pattern | Who changes the inner part | In the tent |
|---|---|---|
| **Strategy** | somebody outside chooses it, and no rule knows the others | the show's committee chooses the judge |
| [State](../state/README.md) | the inner part itself: each state names the next one, while the thing lives | a judge who gets up after the first prize and says who judges next |
| [Decorator](../../structural-patterns/decorator/README.md) | nobody, a layer is put around it and does something more | somebody who writes down each of the judge's answers |
| [Template Method](../template-method/README.md) | nobody, a child class has filled the gap for good | a Veit who was born with an opinion |
| [Polymorphism](../../four-pillars/polymorphism/README.md) (one word, many kinds of things) | nobody, each thing brings its own version along | each pumpkin says itself how it's weighed |

What happens inside the computer when the sort asks its question twenty million times? And what does it do with a judge like Quirin?

# Level 3: Under the hood
Eleven questions one by one, the bytes of a rule in memory, one million numbers sorted in eight ways, and a circle that got out of an array in one of the most used libraries of the world.

**Words of this level.** A **pointer** is a number that says where something lies in memory. A **function pointer** says where the instructions of a function begin. A **register** is one of the few places inside the processor that hold a number while it's used. A **compiler** turns the text of a program into instructions, and to **build in** (inline) a function means that it copies the function's instructions to the place of the call. An **overflow** happens when a result is too large for its place. **32 bits** hold whole numbers from −2,147,483,648 to 2,147,483,647. **Hexadecimal** writes a byte with two characters, so `14` is 1 × 16 + 4 = 20.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Compiler | Apple clang 21.0.0, `-O2`, with Apple's `qsort` and libc++ | the computer used |
| Java, Python | 26 and 3.15.3. The programs of Build your own run from 3.9 on | the computer used |
| Numbers to sort | 1,000,000 random whole numbers of 32 bits, the same for each row of a language | set |
| One question in the slow motion | 5 ns, close to the 5.5 ns of sorting time per question with `qsort` | set |

<a id="sl-10"></a>
## `SL-10` Eleven Questions
<!-- One Sort, Step by Step | From the question to the byte | What Veit's method asks, what it concludes, and where it trusts the rule -->
In the tent the morning took a few minutes. Our program asks the same eleven questions in about 55 billionths of a second. The sort never sees a weight. It sees places, and a yes or no. First Oksana's morning:

| Time | Questions | Answers | Row afterwards |
|---:|---|---|---|
| 0 to 20 ns | Is B better than A? C than A? D than C? E than C? | no, yes, no, no | C B A D E |
| 20 to 30 ns | A than B? A than C? | yes, no | C A B D E |
| 30 to 45 ns | D than B? D than A? D than C? | yes, yes, no | C D A B E |
| 45 to 55 ns | E than B? E than A? | yes, no | C D A E B |

Two pairs were never asked, B with C and D with E. Three others were asked twice, so Veit's way saves little: for a million things in random order it would need about 250 billion questions, or 20 minutes at 5 ns each. Libraries use it only for short pieces. Long lists are sorted by merge sort or quicksort, with about twenty million questions, and these draw conclusions too.

Now the afternoon, the same program with Quirin:

![Slow motion of ten questions. The pumpkins A to E lie in five places, the lantern in a place in front of them. D goes to the left end. C passes B, then D, then the lantern, and lies outside. In the end the row is lantern, D, A, B, E](./figures/questions.svg)

*Figure 10: Up to 30 ns the sort behaves as in the morning. The seventh question is about something outside of the table, and nothing in the sort notices.*

| Time | Question | Answer | What the sort does |
|---:|---|---|---|
| 0 to 20 ns | Is B better than A? C than A? D than A? E than D? | no, no, yes, no | D and A change places: D B C A E |
| 20 to 25 ns | C than B? | yes | C goes one place further left |
| 25 to 30 ns | C than D? | yes | C is in the first place of the table |
| 30 to 35 ns | C than the lantern? | yes | it has read a place in front of the array, and writes to it |
| 35 to 50 ns | A than B? A than D? E than B? | yes, no, no | the row is lantern, D, A, B, E |

The sort relies on "nobody beats the first one". It's a conclusion from old answers, and with a circle it's false. A test for the end of the table in each step would have stopped C, and the author of a fast sort leaves out just this test, because it seems to be superfluous.

<a id="sl-11"></a>
## `SL-11` Bytes of a Rule
<!-- One Sort, Step by Step |  | What's in memory when a rule with 20 percent and 17 o'clock is handed over -->
What exactly is handed over? For Oksana an address is enough: "the instructions begin there". A rule that remembers something also needs its values. The evening price remembers two: 20 percent, from 17 o'clock on.

```text
$ python3 bytes.py
C: function pointer                 8 bytes  an address, different in each run
C: what void * points to            8 bytes  14 00 00 00 11 00 00 00
C++: lambda with two values         8 bytes  14 00 00 00 11 00 00 00
C++: lambda without values          1 byte   nothing to remember
C++: std::function                 32 bytes  holds any rule of this shape
Python: function with 2 cells       {'percent': 20, 'start': 17}

std::sort with a function pointer   77 calls through a register in the machine code
std::sort with a lambda              0 calls through a register in the machine code
```

The eight bytes `14 00 00 00 11 00 00 00` are the numbers 20 and 17, each in four bytes with the smallest part first.

![Three forms side by side. C: an address of the code and an address of eight bytes with 20 and 17. C++: only the eight bytes, the code is known from the type. Python: a function object that points to its code and to two cells](./figures/bytes.svg)

*Figure 11: The same rule three times. In C code and memory travel apart, in C++ only the memory travels, in Python one object points to both.*

- **C** has only the address of the code. That's why library functions with a good design take a second argument, a `void *` (address of anything), and pass it on to the rule with each call. The old `qsort` has no place for it. `qsort_r` does, and it became part of the POSIX standard in 2024, with the memory as the last argument [[6]](#r6). In the header of macOS (SDK 26.5) it stands first, so the two aren't exchangeable.
- **A lambda in C++** is a small struct with the remembered values. The address of its code isn't stored anywhere, because each lambda has a type of its own, and the type tells the compiler which code it is. `std::function` is for the case that any rule must fit into the same variable. Here that takes 32 bytes.
- **Python** keeps each remembered variable in a cell. The function points to the cell, not to the value. That's the reason for the three equal discounts in `PF-06`.

The last two lines count what's left of the question in machine code. With a function pointer, the compiler's `std::sort` contains many calls through a register, `blr` on this processor. With a lambda there are none: the comparison was built in. (Counted in the whole object file, by [bytes.py](bytes.py) with [calls.cpp](calls.cpp).)

Sources: [[6]](#r6)

<a id="sl-12"></a>
## `SL-12` One Million Numbers, Eight Ways
<!-- One Sort, Step by Step |  | What it costs to ask twenty million times, and which strategy costs nothing -->
How much slower is a sort that has to ask? The programs [speed.cpp](speed.cpp) and [speed.py](speed.py) sort the same million numbers with rules handed over in different ways.

```text
$ python3 speed.py
rule handed over as                     time  calls of it  time / calls
qsort, function pointer               114 ms   20,867,338        5.5 ns
std::sort, function pointer            86 ms   22,240,098        3.9 ns
std::sort, lambda never built in       85 ms   22,240,098        3.8 ns
std::sort, lambda                      70 ms   22,240,098        3.1 ns
std::sort, no rule given               27 ms      unknown
Python, cmp_to_key                   2361 ms   18,622,044      126.8 ns
Python, key                           417 ms    1,000,000
Python, no rule given                 362 ms            0
control: a rule of our own that carries the library's mark takes 25 ms
(smallest of 5 rounds in C++, of 5 in Python 3.15.3, of 2 for cmp_to_key)
```

The last column is the whole sort shared out over the questions, with all moving of numbers. It isn't the price of one call.

![Bars for eight ways to sort a million numbers. In C and C++ between about 25 and 115 ms, in Python about 400 ms with a key or without a rule, and more than 2,000 ms with a comparison. The two groups have scales of their own](./figures/speed.svg)

*Figure 12: The large steps aren't where one expects them. Whether the rule is built in hardly shows, being recognized by the library saves much, and a comparison in Python costs most. Measured by speed.py.*

- **Function pointer or lambda.** The third row is a control: a lambda whose comparison the compiler wasn't allowed to build in. Only this separates the third and the fourth row, and they lie less than a third apart. On this page that's a tie: with random numbers, the way to the rule isn't what costs the time. What a call costs by itself is measured in [Interfaces](../../building-blocks/interfaces/README.md#iv-14).
- **`qsort` against `std::sort`** isn't a comparison of calls alone. They're different sorts from different libraries, and they ask a different number of questions.
- **No rule given** is by far the fastest in C++, although the lambda says exactly the same. In LLVM's libc++, numbers with a rule that the library knows (its own `less` or `greater`) get another method, which swaps without jumps. The condition in the source asks for a mark on the type of the rule [[7]](#r7). A lambda has no such mark, so the library can't know what it means. The control in the last lines of the output has one: it's a rule of our own, `a < b` like the lambda, and with the mark alone it takes 25 ms instead of 70. (The mark is an inner part of the library. It has no place in a real program.) Why a sort without jumps is faster is told in [Quicksort](../../../data-structures-algorithms/sorting-selection/quicksort-quickselect/README.md#us-14). (Read in version 21.1.0. Apple's copy, 21.1.6 in the SDK used here, has the same condition.)
- **Python** calls the comparison 18.6 million times, and each call is a whole Python function. The key is called once per number, and the row with a key and the row without a rule are a tie.

**A strategy is a closed door.** Whoever stands in front of it can use it, but can't see what it means. Two things help. Ask less: a key is called once per element. Or use a rule that the library already knows: `std::less` instead of a lambda, or in a database `ORDER BY` with a plain column instead of a function of your own.

Sources: [[7]](#r7)

<a id="pr-13"></a>
## `PR-13` Promise of a Comparison
<!-- What No Type Says | The promise behind the question | Four rules for a comparison, and a program that finds who breaks them -->
Quirin's rule takes two pumpkins and answers yes or no. So does Oksana's. To a compiler, both are the same type. That one of them is unusable stands in no type, only in the manuals.

The C and POSIX standards demand that the answers "shall define a total ordering on the array" [[6]](#r6). C++ and Java say the same in more detail [[8]](#r8)[[9]](#r9). For a comparison that answers below 0, 0 or above 0, these are four rules:

1. Everything is equal to itself.
2. If a comes before b, then b comes after a.
3. **No circle**: if a comes before b and b before c, then a comes before c.
4. **Equal passes on**: if a equals b and b equals c, then a equals c.

There are only finitely many threes in a small set of values, so a program can try them all. This is the core of [step3.py](build/step3.py):

```python
def check(compare, values):
    """compare(a, b) is below 0 if a comes first, 0 if they're equal, above 0 if b comes first."""
    values = list(values)                   # all of them are needed several times
    sign = lambda a, b: (compare(a, b) > 0) - (compare(a, b) < 0)
    for a in values:
        if sign(a, a) != 0:
            return f"{a} isn't equal to itself"
    for a, b in product(values, repeat=2):
        if sign(a, b) != -sign(b, a):
            return f"{a} and {b}: the answer depends on who is asked about first"
    for a, b, c in product(values, repeat=3):
        if sign(a, b) < 0 and sign(b, c) < 0 and sign(a, c) >= 0:
            return f"circle: {a} before {b}, {b} before {c}, but not {a} before {c}"
        if sign(a, b) == 0 and sign(b, c) == 0 and sign(a, c) != 0:
            return f"{a} equals {b}, {b} equals {c}, but {a} doesn't equal {c}"
    return "keeps the promise"
```

```text
$ python3 step3.py
Oksana            keeps the promise
Quirin            circle: A before C, C before D, but not A before D
color first       keeps the promise
at least as heavy A isn't equal to itself
a - b, small      keeps the promise
a - b, large      circle: -2000000000 before 0, 0 before 2000000000, but not -2000000000 before 2000000000
closer than 0.1   0.0 equals 0.08, 0.08 equals 0.16, but 0.0 doesn't equal 0.16
coin              B isn't equal to itself
```

- **"At least as heavy"** breaks the first rule: it says yes to A against A. That's the most common slip with a yes or no rule, `>=` in place of `>`. If two pumpkins of 22 kg are the heaviest, the second one passes the first, and then the lantern.
- **"Closer than 0.1"** breaks the fourth rule. 0.00 and 0.08 count as equal, 0.08 and 0.16 too, but 0.00 and 0.16 don't. Round the values to a grid first, and compare the rounded ones.
- **The coin** stands for every rule that depends on something else than its two arguments: a random number, the clock, a table that changes during the sort. The check only finds one that changes its mind while the check runs, so read the rule as well. Values that change while they're sorted once stopped Hadoop's scheduler, see [Hadoop's Moving Values](../../../data-structures-algorithms/sorting-selection/merge-sort/README.md#rc-20).
- **"a - b"** passes with small values and fails with large ones. A check is only as good as its values, so give it the smallest, the largest, zero, equal ones and missing ones.

With n values the check tries n × n × n threes. For 30 values that's 27,000, for a million it's hopeless. Such a check belongs in a test, with values from real data, and not in front of each sort. What happens with a wrong comparison inside a search tree is told in [Contradicting Comparisons](../../../data-structures-algorithms/trees/binary-search-trees/README.md#cc-19).

And if the sort looks for the end of the table? [winners.py](build/winners.py) lets a careful Veit and Python's `sorted` work on all 120 orders of the five pumpkins. With Oksana, C wins every time. With Quirin, A, C and D win 40 times each, in both sorts. Nothing falls off the table, and nothing is right either. Who gets Quirin's first prize depends only on how the pumpkins lay there before.

Sources: [[6]](#r6)[[8]](#r8)[[9]](#r9)

<a id="pr-14"></a>
## `PR-14` return a - b
<!-- What No Type Says |  | A comparison that is right for years, until two numbers are far apart -->
Many people write a comparison of whole numbers in one short line: `return a - b`. Below 0 if a is smaller, 0 if they're equal. It passes every test with weights of pumpkins. With −2,000,000,000 and 2,000,000,000 it doesn't.

By hand: the difference is −4,000,000,000. 32 bits hold nothing below −2,147,483,648, so the result wraps around, by 2³² = 4,294,967,296. What's left is +294,967,296, and the smaller number is called the larger one.

```text
$ python3 minus.py
-2000000000 - 2000000000 = 294967296
C, a - b:              14 of 24 orders end up wrong
  such as              -2000000000 2000000000 14 22 -> 2000000000 -2000000000 14 22
C, (a > b) - (a < b):  0 of 24
C, a > b:              14 9 22 17 11 -> 9 11 14 17 22
Java, a - b:           10 of 24
Java, Integer.compare: 0 of 24
```

The programs [minus.c](minus.c) and [Minus.java](Minus.java) sort four numbers, −2,000,000,000, 14, 22 and 2,000,000,000, in all 24 orders. In the others the wrong rule gives the right row, by luck. Nothing reports an error.

- **When does it break?** Only if the two numbers are more than 2,147,483,647 apart. If all are zero or larger, that can't happen, and this explains why the line survives for years. Then somebody uses the lowest number as a mark for "no value".
- **How often?** With two numbers taken at random from all 32-bit values, in one of four pairs: the difference is evenly spread in the shape of a triangle, and the part beyond half of its width is ½ × ½ = ¼.
- **In C it's worse than wrong.** An overflow of signed numbers isn't defined there, so a compiler may assume that it never happens. The program above was built with `-fwrapv`, which defines the wrapping. In Java the wrapping is part of the language.
- **The cure** is as short: `(a > b) - (a < b)` in C, `Integer.compare(a, b)` in Java. Neither can overflow.

<a id="rc-15"></a>
## `RC-15` glibc's qsort, 1992 to 2024
<!-- Real Cases | A circle leaves the array | How a comparison wrote in front of an array, and why nobody saw it for thirty years -->
**What people saw.** The security company Qualys read in the history of the mail server Postfix, under February 2002, that comparisons had to be made transitive, because `qsort` on Solaris crashed otherwise. They wondered how a sort can crash because of a comparison, and tried it on Linux. Their program sorted zeros and one lowest number, −2,147,483,648, with `return a - b`. It ran in a loop, and nothing happened [[10]](#r10).

**Why nothing happened.** `qsort` in glibc, the C library of most Linux systems, wasn't a quicksort at all. It was a merge sort, which needs a second array as a helper. It changed its strategy and took quicksort in two cases: if the helper needed more than a quarter of the machine's memory, or if the memory couldn't be had [[17]](#r17). So they gave the program too little memory for a second array. Almost at once it stopped: a number beside the array, put there as a guard, had been overwritten.

**The cause** is Veit's second trick. Quicksort left the small groups to an insertion sort, which first put the smallest element to the front. Its comment says that this "speeds up insertion sort's inner loop", and the loop looks like this [[11]](#r11):

```c
while ((*cmp) ((void *) run_ptr, (void *) tmp_ptr, arg) < 0)
  tmp_ptr -= size;
```

No line asks whether `tmp_ptr` is still inside the array. The program [case.py](case.py) repeats this part with a list instead of real memory. In the lower half of the next figure, the row "after" begins with the same four words that Qualys printed from the debugger: `00528002`, `80000000`, `00000000` and `c6109e4c`. **The row "before" is partly our assumption**: the report shows only the state afterwards and the first value of the guard. It doesn't say what lay in the two places above, nor where in the array the lowest number stood. Two places in front of the array were written, and the guard's number was read from outside and moved into the array.

![Two rows of places. Above the tent: stool with the lantern, then D, B, C. Afterwards C is on the stool and the lantern on the table. Below the memory: canary and zeros, afterwards the lowest number lies in front of the array and the canary inside](./figures/memory.svg)

*Figure 13: The canary (a known number that is put next to an array to notice such accidents) is the lantern. It ended up in the first place of the array. The state before is partly assumed, as in case.py.*

| Date | What happened |
|---|---|
| September 1992 | The oldest version that Qualys found, 1.04, already had the fault |
| October 31, 2023 | The developers replace merge sort in `qsort`, so the insertion sort is used every time [[12]](#r12) |
| December 4, 2023 | They repair the check in the insertion sort. The one before "did not do anything" [[13]](#r13) |
| December 12, 2023 | Qualys sends its draft to the security team of glibc |
| December 19, 2023 | The team decides that this isn't a vulnerability of glibc |
| January 15, 2024 | Merge sort comes back, because programs relied on its being stable, which no standard promises. Without memory, heapsort takes over [[14]](#r14) |
| January 16, 2024 | Qualys carries the check over to the older versions and sends it to the Linux distributions |
| January 30, 2024 | The report is published. Affected: 1.04 to 2.38 |

**Who was wrong?** The glibc team pointed to the standard: a comparison with a circle is undefined there, so the fault lies with the program that passes it. They also called it "a quality of implementation issue" and had already repaired it. Qualys writes that it hasn't looked for a program that can be attacked this way. Both sides of a contract can be right and the memory is still overwritten.

**Afterwards.** Version 2.42 of glibc, the newest that we read, has merge sort, and heapsort if there's no memory [[15]](#r15). Other libraries answer a circle in other ways, some with an error. That's told in [Merge Sort](../../../data-structures-algorithms/sorting-selection/merge-sort/README.md) and [Quicksort](../../../data-structures-algorithms/sorting-selection/quicksort-quickselect/README.md).

In the language of the tent: the carrier trusted the judge, the judge had never been told the rule, and the lantern had stood there since 1992.

Sources: [[10]](#r10)[[11]](#r11)[[12]](#r12)[[13]](#r13)[[14]](#r14)[[15]](#r15)[[17]](#r17)

# Build your own
A carrier, two judges, a check and a checkout, in four files. You need Python 3.9 or later. Type the first two. Of the other two the page shows the core, and the whole files are linked. Each imports those before it, so put them into the same folder.

<a id="by-16"></a>
## `BY-16` Pumpkin Show in Four Steps
<!-- Build Your Own | Carrier, judges, check, checkout | From Veit's eleven questions to a checkout with three rules -->
**Step 1: Veit and Oksana.** A `namedtuple` is a small object with named values, such as `a.kg`. `veit` is the context and `oksana` the strategy. The list `room` holds more than the table, as real memory does: a wall, then a lantern, then the pumpkins.

```python
# Step 1: Veit sorts. He knows which two to compare next, and nothing about pumpkins.
from collections import namedtuple

Thing = namedtuple("Thing", "name kg color shape stem")
WALL, LANTERN = Thing("wall", 0, 0, 0, 0), Thing("lantern", 0, 0, 0, 0)
ENTRIES = [Thing("A", 14, 5, 4, 3), Thing("B", 9, 2, 1, 2), Thing("C", 22, 4, 3, 5),
           Thing("D", 17, 3, 5, 4), Thing("E", 11, 1, 2, 1)]
FIRST = 2                                   # places 0 and 1 of the room aren't the table

def oksana(a, b):                           # a rule: is a better than b?
    return a.kg > b.kg

def veit(room, better):
    best = FIRST
    for i in range(FIRST + 1, len(room)):   # the best one goes to the left end
        if better(room[i], room[best]):
            best = i
    room[FIRST], room[best] = room[best], room[FIRST]
    for i in range(FIRST + 2, len(room)):   # each further one goes left while it's better
        j = i
        while room[j - 1] is not WALL and better(room[i], room[j - 1]):
            j -= 1
        room.insert(j, room.pop(i))

def show(judge):
    def asked(a, b):                        # the same rule, and it prints what it's asked
        answer = judge(a, b)
        asked.count += 1
        print(f"{asked.count:3}  {a.name} better than {b.name}?  {'yes' if answer else 'no'}")
        return answer
    asked.count = 0
    room = [WALL, LANTERN] + ENTRIES
    veit(room, asked)
    print("stool:", room[1].name, "  table:", *(t.name for t in room[FIRST:]))

if __name__ == "__main__":
    show(oksana)
```

```text
$ python3 step1.py
...
  9  D better than C?  no
 10  E better than B?  yes
 11  E better than A?  no
stool: lantern   table: C D A E B
```

`show` wraps the judge in a second function that has the same shape and prints each question. Veit doesn't notice. The two lines `while` and `better(...)` are the whole pattern: the loop belongs to Veit, the answer to the judge.

**Step 2: Quirin.** One new function. `veit` isn't touched.

```python
# Step 2: another judge, the same Veit. Quirin prefers whatever wins in two of three points.
from step1 import show

def quirin(a, b):
    return (a.color > b.color) + (a.shape > b.shape) + (a.stem > b.stem) >= 2

if __name__ == "__main__":
    show(quirin)
```

```text
$ python3 step2.py
...
stool: C   table: lantern D A B E
```

Above this line the program prints the ten questions of `SL-10`. The seventh, "C better than lantern?", is the accident. Python itself would have hidden it: in a list, the place −1 is the last element, so without the wall Veit would go on asking at the other end of the table.

**Step 3: the check.** `check` is printed in `PR-13`, with its output. It wants answers below 0, 0 or above 0, and the judges say yes or no. `wins` in [step3.py](build/step3.py) translates: if b is better, the answer is 1, and b comes first. A judge who says yes both ways gives 1 both times, and the check notices. The offenders and the tests stand in the same file.

**Step 4: the checkout.** The core and its output stand in `CH-07` and `CH-08`. The whole file is [step4.py](build/step4.py). Start it with the name of a rule, such as `python3 step4.py third-free`.

<a id="by-17"></a>
## `BY-17` Break It, and Exercises
<!-- Build Your Own |  | Three tasks, from a fourth price rule to a judge who adds up points -->
**Break it.** The check is easy to fool. Leave out the one value that matters, and `a - b` keeps the promise, although nothing about it was repaired. [weak.py](build/weak.py) shows both:

```text
$ python3 weak.py
0 and two billion:   keeps the promise
and minus two billion: circle: -2000000000 before 0, 0 before 2000000000, but not -2000000000 before 2000000000
```

**1. A fourth rule.** ([answer1.py](build/answer1.py)) From 30 kg on, 10 % off. Add it without changing the checkout. What do A, B and E cost?

<details><summary>Answer</summary>

```python
def heavy(visit):                           # 10 % off from 30 kg on
    full = regular(visit)
    return full - full * 10 // 100 if sum(p.kg for p in visit.basket) >= 30 else full

RULES["heavy"] = heavy
```

```text
$ python3 answer1.py
A B E 91.8
A B 69.0
```

34 kg cost 102.00, and 10 % less is 91.80. A and B weigh 23 kg and stay at 69.00.

</details>

**2. True or false.** ([answer2.py](build/answer2.py)) Somebody writes `return a > b` as a comparison. In Python and C, true counts as 1 and false as 0. Which of the four rules breaks, and what does a sort do with it?

<details><summary>Answer</summary>

```text
$ python3 answer2.py
9 and 14: the answer depends on who is asked about first
[14, 9, 22, 17, 11]
```

The second rule breaks. For 14 and 9 the answer is 1, "14 comes after 9". For 9 and 14 it's 0, "equal". Python's `sorted` only looks whether the answer is below 0. That never happens, so for Python all numbers are equal and stay where they are. In `PR-14` the `qsort` of macOS puts the same five numbers in order. So this mistake can pass a test in C and still be one.

</details>

**3. Points.** ([answer3.py](build/answer3.py)) Quirin adds up his points for color, shape and stem, and the highest sum wins. Does that keep the promise? Is it a good rule?

<details><summary>Answer</summary>

It keeps the promise, because a sum is a key. But A, C and D are equal with 12 points each. Over all 120 orders each of them wins 40 times, so the first prize again depends on where they lay. A rule can be free of contradictions and still leave the question open. A second value in the key decides it: `key=lambda p: (points(p), p.color)`.

</details>

The other programs of the page: `forms.py`, `bytes.py`, `minus.py` and `case.py` run in a second or a few, `speed.py` takes about a quarter of a minute. `bytes.py`, `minus.py` and `speed.py` need a C++ compiler, `minus.py` also Java.

# Reference
The usual mistakes, the words of the page and its sources.

<a id="rf-18"></a>
## `RF-18` What People Get Wrong
<!-- Reference | Look it up | Seven beliefs about strategies, and what's true -->
| Belief | What's true |
|---|---|
| A strategy needs an interface and a class for each rule | That's the form of 1994. In most languages a function is enough |
| A comparison that takes two things and returns a number is correct | It also has to keep four rules that no type mentions |
| With a wrong comparison the sort gives a wrong order, at worst | In C it can read and write outside of the array. Elsewhere it may stop with an error, or say nothing |
| `return a - b` is the short form of a comparison | Only if the two are never more than 2,147,483,647 apart |
| Function pointers make a sort slow | On random numbers, function pointer and built-in rule were a tie. That the library knew the rule saved far more |
| In Python, key and comparison are a matter of taste | One call per element against nearly nineteen, for a million random numbers |
| A rule may count its uses | Not if several visitors share it. What changes comes in as an argument |

<a id="rf-19"></a>
## `RF-19` Glossary
<!-- Reference |  | The terms beyond the seven words of Level 1, with their picture from the tent -->
| Term | Meaning | In the tent |
|---|---|---|
| Key | one value per thing, by which it's sorted | the number on the card |
| Closure | function together with the variables that it remembers | a judge with a note in their pocket |
| To build in (inline) | the compiler copies the function to the place of the call | Veit learns the rule by heart |
| Total order | the answers fit together, for every three things | the row that everybody would find again |
| Stable | equal elements keep their old order | two equal pumpkins aren't exchanged |
| Overflow | a result is too large for its place | a scale whose pointer goes round once and starts again |
| Canary | known number beside an array, to notice when somebody writes there | the lantern on its stool |

<a id="rf-20"></a>
## `RF-20` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Gamma, Helm, Johnson, Vlissides, "Design Patterns: Elements of Reusable Object-Oriented Software", Addison-Wesley 1994, chapter "Strategy" | `lit` |
| <a id="r2"></a>2 | Python 3.15 documentation, "Sorting Techniques" [link](https://docs.python.org/3/howto/sorting.html) | `read` |
| <a id="r3"></a>3 | Python 3.15 documentation, `functools.cmp_to_key` [link](https://docs.python.org/3/library/functools.html) | `read` |
| <a id="r4"></a>4 | Linux 6.18, `include/net/tcp.h`, `struct tcp_congestion_ops` [link](https://raw.githubusercontent.com/torvalds/linux/v6.18/include/net/tcp.h) | `read` |
| <a id="r5"></a>5 | Linux manual, tcp(7), `TCP_CONGESTION` and `tcp_allowed_congestion_control` [link](https://man7.org/linux/man-pages/man7/tcp.7.html) | `read` |
| <a id="r6"></a>6 | The Open Group, POSIX.1-2024 (Issue 8), `qsort`, `qsort_r` [link](https://pubs.opengroup.org/onlinepubs/9799919799/functions/qsort.html) | `read` |
| <a id="r7"></a>7 | LLVM 21.1.0, libc++ `__algorithm/sort.h`, `__use_branchless_sort` [link](https://raw.githubusercontent.com/llvm/llvm-project/llvmorg-21.1.0/libcxx/include/__algorithm/sort.h) | `read` |
| <a id="r8"></a>8 | Working draft of the C++ standard, [alg.sorting.general], strict weak ordering [link](https://eel.is/c++draft/alg.sorting.general) | `read` |
| <a id="r9"></a>9 | Java SE 25, `Comparator.compare` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/util/Comparator.html) | `read` |
| <a id="r10"></a>10 | Qualys Security Advisory, "Nontransitive comparison functions lead to out-of-bounds read & write in glibc's qsort()", January 30, 2024 [link](https://www.qualys.com/2024/01/30/qsort.txt) | `read` |
| <a id="r11"></a>11 | glibc 2.37, `stdlib/qsort.c` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.37/stdlib/qsort.c) | `read` |
| <a id="r12"></a>12 | glibc, commit 03bf8357e8, "stdlib: Remove use of mergesort on qsort (BZ 21719)" [link](https://api.github.com/repos/bminor/glibc/commits/03bf8357e8291857a435afcc3048e0b697b6cc04) | `read` |
| <a id="r13"></a>13 | glibc, commit b9390ba936, "stdlib: Fix array bounds protection in insertion sort phase of qsort" [link](https://api.github.com/repos/bminor/glibc/commits/b9390ba93676c4b1e87e218af5e7e4bb596312ac) | `read` |
| <a id="r14"></a>14 | Zanella, "stdlib: Reinstate stable mergesort implementation on qsort", libc-alpha, January 15, 2024 [link](https://sourceware.org/pipermail/libc-alpha/2024-January/154051.html) | `read` |
| <a id="r15"></a>15 | glibc 2.42, `stdlib/qsort.c` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.42/stdlib/qsort.c) | `read` |
| <a id="r16"></a>16 | Norvig, "Design Patterns in Dynamic Programming", slides [link](https://norvig.com/design-patterns/design-patterns.pdf) | `read` |
| <a id="r17"></a>17 | glibc 2.37, `stdlib/msort.c`, `__qsort_r` [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.37/stdlib/msort.c) | `read` |
