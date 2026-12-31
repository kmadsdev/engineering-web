<!-- HP-05.47 | deep | M -->
# Decorator
`HP-05.47` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns · about 67 minutes

A decorator is a layer around a thing that has the same shape as the thing itself. It does one job of its own, hands the question on to the inside, and hands the answer back out. Login checks, copies, retries, time limits and counters are put around the pages of most web services in this way, and one swapped line among them has shown strangers what wasn't meant for them. After this page you can write such layers, say which order is right and why, and know when one class would be better than five layers.

**Needs**: [Interfaces](../../building-blocks/interfaces/README.md). **Leads to**: [Proxy](../proxy/README.md), [Chain of Responsibility](../../behavioral-patterns/chain-of-responsibility/README.md), [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 10 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">"I Have to Pee"</a></td><td>Why five layers can be put on one by one, and why a wish has to pass them all</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">All There, and Still Cold</a></td><td>Two ways in which five good layers fail together</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Clothes to Layers</a></td><td>The same layers around a page in an app, their words, and where you used them today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 20 minutes</td></tr>
    <!-- Function Wrapping -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Function Wrapping</h3>
    <h8>A layer in nine lines</h8></td>
    <td nowrap><code>FW-04</code></td><td><a href="#fw-04">Same Shape, One Job More</a></td><td>How to add something before and after a function without touching it</td></tr>
    <tr><td nowrap><code>FW-05</code></td><td><a href="#fw-05">Python's @ Sign</a></td><td>What happens at the def, and what happens at the call</td></tr>
    <tr><td nowrap><code>FW-06</code></td><td><a href="#fw-06">Function Metadata</a></td><td>Why a wrapped function answers to a wrong name, and what wraps repairs</td></tr>
    <!-- Layer Order -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Layer Order</h3>
    <h8>What a layer sees</h8></td>
    <td nowrap><code>LO-07</code></td><td><a href="#lo-07">Way In, Way Out</a></td><td>Why the same layer means something else in another place</td></tr>
    <tr><td nowrap><code>LO-08</code></td><td><a href="#lo-08">Retry & Timeout Order</a></td><td>One second for each try, or one second for everything</td></tr>
    <tr><td nowrap><code>LO-09</code></td><td><a href="#lo-09">Cache & Login Order</a></td><td>How one swapped line shows a stranger's page, and when a cache may stand outside</td></tr>
    <tr><td nowrap><code>LO-10</code></td><td><a href="#lo-10">Where to Count</a></td><td>Three places for one counter, and three true answers to three questions</td></tr>
    <!-- Middleware -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Middleware</h3>
    <h8>One idea, four names</h8></td>
    <td nowrap><code>MI-11</code></td><td><a href="#mi-11">Middleware</a></td><td>How web frameworks stack layers, and which end of the list is outside</td></tr>
    <!-- Choosing -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Choosing</h3>
    <h8>When not to</h8></td>
    <td nowrap><code>WH-12</code></td><td><a href="#wh-12">Five Layers or One Class</a></td><td>Which relatives the decorator has, and when a stack should be one piece</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 26 minutes</td></tr>
    <!-- One Visit -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>One Visit</h3>
    <h8>Slow motion</h8></td>
    <td nowrap><code>SL-13</code></td><td><a href="#sl-13">One Visit, Six Views</a></td><td>What each layer believes about the same 1,720 ms</td></tr>
    <!-- All Orders -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>All Orders</h3>
    <h8>Counted, not guessed</h8></td>
    <td nowrap><code>AO-14</code></td><td><a href="#ao-14">All 120 Orders</a></td><td>How many orders are right, and what to do if none is</td></tr>
    <!-- What Gets Lost -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>What Gets Lost</h3>
    <h8>Not the same any more</h8></td>
    <td nowrap><code>OB-15</code></td><td><a href="#ob-15">Object Identity & Optional Interfaces</a></td><td>Why ==, isinstance and extra abilities fail behind a layer</td></tr>
    <tr><td nowrap><code>OB-16</code></td><td><a href="#ob-16">Decorated Methods & Object Lifetime</a></td><td>How a cache around a method keeps a thousand objects alive</td></tr>
    <!-- Streams -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Streams</h3>
    <h8>Layers around bytes</h8></td>
    <td nowrap><code>ST-17</code></td><td><a href="#st-17">flush & close Propagation</a></td><td>Where the last bytes wait, and why the order of buffer and compressor counts</td></tr>
    <tr><td nowrap><code>SC-18</code></td><td><a href="#sc-18">Self-Invocation</a></td><td>Why a method that calls its own neighbor goes past every layer</td></tr>
    <!-- Cost -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Cost</h3>
    <h8>Nanoseconds</h8></td>
    <td nowrap><code>WO-19</code></td><td><a href="#wo-19">Wrapper Overhead</a></td><td>What one more layer costs in Python and in Java, and when that matters</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A layer that stood in the wrong line</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">Login Check in the Wrong Line (2026)</a></td><td>How a login check stood above its function and checked nobody</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">Progress Bar Without Progress (2022)</a></td><td>How a layer for logins stopped a live stream, and why one more method didn't help</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 9 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From one layer to 720 orders</h8></td>
    <td nowrap><code>BY-22</code></td><td><a href="#by-22">A Stack in Five Steps</a></td><td>Limit, retries, login, cache and counter, each about ten lines</td></tr>
    <tr><td nowrap><code>BY-23</code></td><td><a href="#by-23">Break It, and Exercises</a></td><td>Show a stranger's page, then four questions with answers that run</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>To look up</h8></td>
    <td nowrap><code>RF-24</code></td><td><a href="#rf-24">Common Mistakes</a></td><td>What people get wrong about decorators, and what's right</td></tr>
    <tr><td nowrap><code>RF-25</code></td><td><a href="#rf-25">Glossary</a></td><td>The words of this page, each with its picture</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A child is dressed for the snow, one layer over the other. No computer needed.

<a id="id-01"></a>
## `ID-01` "I Have to Pee"
<!-- The Idea | A scene | Why five layers can be put on one by one, and why a wish has to pass them all -->
It has snowed overnight. Gaspar dresses his daughter Fatou: undershirt, sweater, snowsuit, scarf, mittens. How can five pieces of clothing that know nothing about each other work together on one child?

![A small child seen from behind on a snowy path, in a pink snowsuit, with a wool hat, a scarf and boots](./figures/child-snow.jpg)

*Figure 1: Look at the ankles. The legs of the suit lie over the boots, so the snow slides off on the outside and doesn't fall in. The order is part of the protection. Photo: Shixart1985, [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Child_walking_along_a_snow-covered_path_beside_a_fence_in_winter.jpg). Scaled down.*

Each piece has **one job**. The sweater warms, the suit keeps the snow out, the scarf closes the gap at the neck. No piece does the job of another one, and Fatou herself knows nothing about wool. She's the same child with five layers as with none.

They fit over each other because every piece has **the same openings**: one for the head, two for the arms. A sweater doesn't care whether there's a child in it or a child in an undershirt. That's why Gaspar can leave the sweater out in April, or put on a second one in January, and nothing has to be sewn again.

Then the last mitten is on, the door is open, and Fatou says the sentence that every parent knows.

![A father stands beside a round child in a red snowsuit, in an open door with snow behind it. The child says "I have to pee". Labels number the five layers: undershirt, sweater, snowsuit, scarf, mittens](./figures/door.svg)

*Figure 2: The number says when a layer was put on. The last one is the first that everything from outside meets.*

The wish can only be granted at the very inside. But nobody gets there directly. Mittens off, scarf off, suit open, sweater up, undershirt up: five moves in. Afterwards the same five in the reverse order: undershirt, sweater, suit, scarf, mittens.

![Three pictures. Fatou says that she has to pee. Gaspar opens mittens, scarf, snowsuit, sweater, undershirt. Then he closes undershirt, sweater, snowsuit, scarf, mittens](./figures/pee.svg)

*Figure 3: What was outermost on the way in is the last one on the way back. Each layer has its turn twice, once before the wish is granted and once after.*

So every layer costs something, even when it has nothing to do. Ten moves for one small wish.

<a id="id-02"></a>
## `ID-02` All There, and Still Cold
<!-- The Idea |  | Two ways in which five good layers fail together -->
On Tuesday a knot in the scarf is wet and has frozen. The mittens come off, the scarf doesn't. The zipper of the suit is fine, the sweater is fine, and nobody gets to them. **One layer that doesn't let through what it doesn't understand is enough**, and everything under it is out of reach.

On Wednesday Gaspar is in a hurry. He has forgotten the sweater, and pulls it over the snowsuit. It fits, because the suit has the same openings as the child. After half an hour the wool is full of snow, wet and heavy.

![Three days. On Monday the snowsuit is over the sweater and Fatou is warm. On Tuesday the scarf has a frozen knot and nobody gets further in. On Wednesday the sweater is over the snowsuit and Fatou is cold](./figures/wrong.svg)

*Figure 4: Compare Monday's list with Wednesday's. The same five words are on both, only two of them have changed places.*

If somebody counts the pieces on Wednesday, nothing is missing. If somebody checks each piece alone, nothing is broken. The fault is **only in the order**. And no piece of clothing says so: the sweater went over the suit without a word.

Five pieces can be put on in 5 × 4 × 3 × 2 × 1 = 120 orders. Not every swap does harm: scarf before mittens or mittens before scarf, Fatou doesn't mind. But sweater and suit have to be the right way round. The cure is therefore not "be more careful", but to know **which pairs matter**, and why.

<a id="id-03"></a>
## `ID-03` From Clothes to Layers
<!-- The Idea |  | The same layers around a page in an app, their words, and where you used them today -->
Fatou's kindergarten has an app. Gaspar taps "Today" and reads: "Fatou slept well. She needs dry mittens." The piece of program that puts this page together does only that. Everything else is done by layers around it, and each has the same shape as the page itself: a question goes in, an answer comes out.

![Five frames, one inside the other, around the page Today: count, login, cache, retry, limit. An arrow for the question goes in through all five, an arrow for the answer comes back out through all five](./figures/shells.svg)

*Figure 5: The page doesn't know that anybody counts, checks or waits. It's Fatou under the suit.*

From outside to inside they are: one that counts the visits, one that checks who's asking, one that keeps copies so that the page isn't fetched anew each time, one that asks again if there's no answer, and one that stops waiting after a second.

The last two are needed because the notes about the children lie on another computer, in the kindergarten, and that one has its moods. This is Gaspar's first visit today:

![Three pictures. The app asks the kindergarten's computer and is told "not now". It asks again, hears nothing and stops waiting after a second. The third time the page comes](./figures/patience.svg)

*Figure 6: Three questions went in, and Gaspar knows of one. The layers around the page had all the trouble.*

Now two of them change places, as on Wednesday. The keeper of copies stands outside, the check of names further in.

![Three pictures. Gaspar asks for Today and his name is checked. A copy marked only Today stays outside. Ines asks for Today and gets the copy about Fatou, and nobody checks her name](./figures/leak.svg)

*Figure 7: Ines is the mother of Leo. All five layers do their job faultlessly, and she reads about somebody else's child.*

The right way round, the check comes before the copies, **and it writes the child's name on the question**. Then everything further in works with that name, copies included. A check that only nods and leaves the question as it was wouldn't help: the copy would again be marked "Today" and nothing more.

![Two pictures. The check of names finds that Gaspar is Fatou's father, and the copy is marked Fatou, Today. Then it finds that Ines is Leo's mother, and there is no copy for Leo yet](./figures/cure.svg)

*Figure 8: The keeper of copies is the same as before. It only hears a better question now. Both things are needed: the check stands further out, and it writes the name down.*

| With Fatou | In the computer | In one sentence |
|---|---|---|
| Fatou | **Object** | The thing itself. It does the real work and doesn't know about its layers. |
| A piece of clothing | **Decorator**, or layer, or wrapper | It has the same shape as the thing inside, and one job of its own. |
| The openings for head and arms | **Interface** | The questions that can be asked from outside, and the form of the answers. |
| Putting it on | **Wrapping** | From now on everybody who comes from outside meets the layer first. |
| "I have to pee" | **Call** | A question that goes in through all layers, and an answer that comes out through all of them. |
| Which piece over which | **Order** | It decides what each layer gets to see. |
| The frozen knot | **A forgotten question** | The layer doesn't know how to hand it on, so it never reaches the inside. |

- **Where the picture stops being true.** You see a sweater over a snowsuit from across the street. Two swapped lines in a program look like two lines. Clothes also have sizes, so a sweater over a suit is at least tight, while in a program every layer of the same shape fits over every other. And Fatou is dressed once in the morning, while thousands of questions can be on their way through the same layers at the same moment.
- **Where you've met it.** When an app sends you to its login page and afterwards to the page that you wanted, a layer stood in front of it. When a page appears at once although your phone has no signal, a layer kept a copy. And a phone case is a decorator that you can hold: it protects, it has an opening for each button, and a case that covers one of them is Tuesday's scarf.

**In one breath**: A decorator is a layer with the same shape as the thing it's put around, so layers can be stacked like clothes. Each does one job and hands everything else on to the inside. The order decides what each layer sees, and nobody warns you if it's wrong.

How does a program put such a layer around something that it isn't allowed to change?

# Level 2: How it works
The kindergarten's app as a program. It gets a question from a parent's phone, and puts its answer together with the help of a server that sometimes says no and sometimes says nothing.

**Words of this level.** **Function**: a piece of program with a name, that takes values and gives one back. **Server**: a program on another computer that answers questions. **Path**: the name of a page, such as `/today`. **Ticket**: what the app sends along so that the server knows who's asking. After a login, the phone keeps it. **ms**: a thousandth of a second. **Cache**: a store of copies. **Key**: the name under which a copy is kept. **Retry**: ask once more after a failure. **Error 503**: the usual number with which a web server says "not now". **Header**: a line with a name and a value that goes along with a question or an answer, such as `Authorization` with the ticket. **Class**: a form for objects, which says what they store and what they can be asked ([Classes & Objects](../../building-blocks/classes-objects/README.md)). **Type**: what kind of thing a value is, and so what fits where. **Compiler**: a program that translates a program for the machine and checks the types on the way.

![The phone sends /today into the app's program, through count, login, cache, retry and limit, to the server, which gets /fatou/today. Login asks a login service. The page comes back the same way](./figures/parts.svg)

*Figure 9: The page of Level 1 has become a server, a program on another computer. The path has changed on the way, and it's `login` that changed it.*

One visit goes this way:
1. The phone asks for `/today` and shows Gaspar's ticket.
2. `count` looks at the clock, `login` checks the ticket and turns `/today` into `/fatou/today`.
3. `cache` looks for a copy under that path. If there's one, the way in ends here.
4. `retry` and `limit` ask the server, up to three times, each time for at most a second.
5. The page goes back out through the same layers. `cache` keeps a copy, `count` writes down how long it took.

## Reference stack
| Parameter | Value | Origin |
|---|---|---|
| Layers, from outside to inside | `count > login > cache > retry > limit > server` | set |
| `login` | asks a login service, 20 ms, and puts the child's name in front of the path | set |
| `cache` | key: the path, exactly as it arrives. Keeps only good answers, takes no time | set |
| `retry` | 3 tries at most, 200 ms pause between two | set |
| `limit` | 1,000 ms | set |
| Server | a page after 200 ms, or an error 503 after 100 ms, or silence | set |
| Patience of a parent | 2,500 ms | set |
| Gaspar's first visit | the server answers with an error, then with silence, then with the page | set |
| Its length | 20 + 100 + 200 + 1,000 + 200 + 200 = 1,720 ms | calc |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="fw-04"></a>
## `FW-04` Same Shape, One Job More
<!-- Function Wrapping | A layer in nine lines | How to add something before and after a function without touching it -->
A piece of clothing needs the same openings as the child. A layer around a function needs the same parameters and the same kind of result. That's all.

```python
"""Step 1: a page, and one layer that counts its visits. The page knows nothing about it."""


def page(ticket, path):                  # the thing itself: a ticket and a path in, a page out
    return f"page of {path}"


def count(inner):                        # a layer takes a function and gives back one of the same shape
    def layer(ticket, path):
        layer.visits += 1                # its own work
        return inner(ticket, path)       # the question goes in, the answer comes out
    layer.visits = 0
    return layer


if __name__ == "__main__":
    visit = count(page)
    print(visit("gaspar", "/today"))
    print(visit("gaspar", "/today"))
    print("visits:", visit.visits)
    print("a layer around a layer:", count(visit)("gaspar", "/today"))
```

```text
$ python3 step1.py
page of /today
page of /today
visits: 2
a layer around a layer: page of /today
```

`count` gets a function and gives back a new one, called `layer`. The new one remembers `inner`, the function that it was put around. It has the same parameters because everybody who used `page` before now calls `layer` without knowing it. A function that remembers values from the place where it was made is called a **closure**. Before the call and after it there's room for one job of its own. `page` wasn't changed, and it can't find out that it's being counted.

![The lower half of an opened red wooden doll. In it stand the rims of several smaller halves, one inside the other, and in the middle the smallest doll](./figures/stacked-dolls.jpg)

*Figure 10: Every shell has the same shape as what it holds, so the next larger one can close around it. With dolls the size enforces one single order. Layers in a program all have the same size, and nothing enforces anything. Photo: Mullaghasturrakeen, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0), [source](https://commons.wikimedia.org/wiki/File:Stacked-matryoshka-doll.jpg). Scaled down.*

In a language or a program with classes the same thing is an object that has the interface of the object inside it. So it was described in 1994 in the book that gave the pattern its name [[22]](#r22):

```mermaid
classDiagram
    class Pages {
        <<interface>>
        get(ticket, path)
    }
    class Server {
        get(ticket, path)
    }
    class Layer {
        inner: Pages
        get(ticket, path)
    }
    Pages <|.. Server
    Pages <|.. Layer
    Layer o-- Pages : inner
```

*Figure 11: A dotted arrow means "has this interface", a diamond means "holds one of these inside". The important line leads back up. `Layer` stands for `count`, `cache` and all the others. Its `inner` isn't a `Server`, it's anything with the interface `Pages`, so also another layer. That's why the stack can have any height.*

This is also the reason for the great weakness of the pattern. Whoever checks types, a compiler or a person, sees `Pages` in every place. **All 120 orders have the correct type**, and so does the one that shows Leo's mother the page about Fatou.

Sources: [[22]](#r22)

<a id="fw-05"></a>
## `FW-05` Python's @ Sign
<!-- Function Wrapping |  | What happens at the def, and what happens at the call -->
Clothes are put on once in the morning, and the wishes come later. In Python the two moments are easy to mix up, because `@` hides the first one.

```python
@a
@b
def child(): ...

# is a short form of

def child(): ...
child = a(b(child))
```

The line that stands closest to the function is put on first, so it's the innermost [[1]](#r1). From top to bottom you read the layers as a visitor meets them, from outside to inside. In the next program two layers, `a` and `b`, print a line at each of these moments:

```text
$ python3 meta.py time
when Python carries out the def
  making the layer a
  making the layer b
  putting on b
  putting on a
at the call
  in through a
  in through b
  child
  out through b
  out through a
```

- **Making** the layers happens when Python carries out the `def`, from top to bottom. For a function at the top of a file that's once, when the program starts.
- **Putting them on** happens right after that, from the bottom to the top.
- **The way through** is the only part that runs at every call: in from the top to the bottom, and out in reverse.

So whatever stands in the decorator outside the inner function runs at the `def`, and not when somebody asks. (A `def` inside another function is carried out each time that one is called, and then its layers are made anew each time.) A decorator that opens a connection there opens it even if nobody ever calls the function. And a decorator that writes the function down in a list writes down what it gets at this moment, without the layers that are put on later. That second point is the cause of the first real case below.

Sources: [[1]](#r1). Program: [meta.py](meta.py).

<a id="fw-06"></a>
## `FW-06` Function Metadata
<!-- Function Wrapping |  | Why a wrapped function answers to a wrong name, and what wraps repairs -->
From outside you see the suit and not the child. Python functions carry a name, a description and a list of parameters, and tools read them: logs, documentation, test programs, web frameworks. After wrapping, they read those of the layer.

```text
$ python3 meta.py names
today itself
  __name__       today
  __doc__        The page of one family.
  signature      (ticket: str, path: str = '/today') -> str
  the code's own today ('ticket', 'path')
  is today       True | __wrapped__ is today False
in a bare layer
  __name__       layer
  __doc__        None
  signature      (*args, **options)
  the code's own layer ('args', 'options')
  is today       False | __wrapped__ is today False
with wraps
  __name__       today
  __doc__        The page of one family.
  signature      (ticket: str, path: str = '/today') -> str
  the code's own layer ('args', 'options')
  is today       False | __wrapped__ is today True
```

The third block uses `functools.wraps`, one line above the inner function:

```python
def neat(inner):
    @functools.wraps(inner)
    def layer(*args, **options):
        return inner(*args, **options)
    return layer
```

`*args, **options` means: take whatever parameters come, those without a name and those with one, and hand them all on unchanged. So one layer fits every function. `wraps` does the rest. It copies the labels of the inner function to the outer one: its name, the file it comes from, its description, the types of its parameters, and whatever else somebody has attached to it. And it leaves a trail: the attribute `__wrapped__` of the layer leads to the original [[2]](#r2)[[3]](#r3). `inspect.signature`, the library's way of asking "which parameters do you take?", follows this trail and finds the real ones.

What it doesn't change is in the last two lines of the block. The code inside is still called `layer`, so it's still `layer` in every error report. And the layer is another object than the function, so `is` says no. Use `wraps` in every decorator that others will read. It costs one line, and without it a log with fifty wrapped functions has fifty times the same name.

Sources: [[2]](#r2)[[3]](#r3). Program: [meta.py](meta.py).

<a id="lo-07"></a>
## `LO-07` Way In, Way Out
<!-- Layer Order | What a layer sees | Why the same layer means something else in another place -->
Under the suit it never snows. In the same way each layer sees only what the ones further out let through, and only what the ones further in hand back. This is a visit that finds a copy, and one that doesn't:

```mermaid
sequenceDiagram
    participant P as Phone
    participant L as count<br/>and login
    participant K as cache
    participant R as retry<br/>and limit
    participant S as Server
    P->>L: /today
    L->>K: /fatou/today
    K->>R: no copy
    R->>S: /fatou/today
    S-->>P: the page, back through all layers
    P->>L: /today
    L->>K: /fatou/today
    K-->>P: the copy, back through login and count
```

*Figure 12: The second question ends at the cache. For the layers further in, this visit never happened.*

From this follow three rules for reading a stack, and the next three topics are one example of each:

| Rule | Question to ask | Example |
|---|---|---|
| A layer can **end the way** | What do the layers inside miss then? | A copy outside the login check answers without a check |
| A layer can **repeat the way** | What happens several times then? | A login check inside the retries is asked three times |
| A layer can **change the question or the answer** | Who sees the old form, who the new one? | The cache sees `/today` or `/fatou/today` |

If two layers do none of the three to each other, their order is free.

<a id="lo-08"></a>
## `LO-08` Retry & Timeout Order
<!-- Layer Order |  | One second for each try, or one second for everything -->
"I'll wait a second" can mean two things: a second for each time you ask, or a second in all. In a stack this is decided by which of two lines comes first.

```text
$ python3 step2.py
retry around limit
  0 silent, then fine:   200 ms  page of /today
  1 silent, then fine:  1400 ms  page of /today
  2 silent, then fine:  2600 ms  page of /today
  3 silent, then fine:  3400 ms  no answer within 1000 ms
  error, silent, fine:  1700 ms  page of /today
limit around retry
  0 silent, then fine:   200 ms  page of /today
  1 silent, then fine:  1000 ms  no answer within 1000 ms
  2 silent, then fine:  1000 ms  no answer within 1000 ms
  3 silent, then fine:  1000 ms  no answer within 1000 ms
  error, silent, fine:  1000 ms  no answer within 1000 ms
```

**Limit inside the retries**: each try gets its own second. One silent answer costs a second and a pause, then the next try saves the visit. But if the server stays silent, the parent waits 3 × 1,000 + 2 × 200 = 3,400 ms for nothing.

**Limit around the retries**: nobody waits longer than a second. But a single silent answer uses the whole second up, and there's no time left for another try. The retries still help against quick errors, and no longer against silence.

![A line graph. With the limit inside the retries the wait grows from 200 to 1,400, 2,600 and 3,400 ms. With the limit around them it is 200 and then always 1,000 ms, without a page](./figures/wait.svg)

*Figure 13: The lower line looks better, and it's the one that gives up after the first silent answer. The upper one gets the page twice more, once later than a parent will wait. Computed by `build/step2.py`.*

Neither line is wrong. They answer different questions. A real program can choose the limit for a try so short that all tries together fit into the patience, or have two limits: one for a try inside, and one for the whole visit outside. `AO-14` counts what each way brings. Libraries have to decide this too. Resilience4j is a library for Java with ready-made layers for calls to other computers. Set up through the framework Spring Boot, they go on in this order, `Retry ( CircuitBreaker ( RateLimiter ( TimeLimiter ( Bulkhead ( Function ) ) ) ) )`, unless you set another one [[17]](#r17). `TimeLimiter` is our `limit`, so it's inside the retries, and a limit for the whole visit is something that you add yourself. (`CircuitBreaker` stops calling a server that keeps failing, `RateLimiter` allows so many calls a second, `Bulkhead` so many at once.) How long to pause, and when a repeated question does harm, is told in [Retries with Backoff & Jitter](../../../reliability-performance/resilience-patterns/retries-with-backoff-jitter/README.md) and [Idempotency](../../../apis-backend/correctness-patterns/idempotency/README.md).

Sources: [[17]](#r17)

<a id="lo-09"></a>
## `LO-09` Cache & Login Order
<!-- Layer Order |  | How one swapped line shows a stranger's page, and when a cache may stand outside -->
The keeper of copies compares names of pages. Whether the name says whose page it is depends on who stood in front of it. The program plays three visits in three designs. In the first two the cache is outside. In the third the check is outside, but it only says yes or no and leaves the path alone, and the server finds the child by the ticket:

```text
$ python3 shared.py
cache outside the login check, key: path
  gaspar /today    220 ms  login 1  page of /fatou/today
  ines   /today      0 ms  login 0  page of /fatou/today
  nobody /today      0 ms  login 0  page of /fatou/today
the same order, key: ticket and path
  gaspar /today    220 ms  login 1  page of /fatou/today
  ines   /today    220 ms  login 1  page of /leo/today
  nobody /today     20 ms  login 1  please log in
the check outside, but it leaves the path alone
  gaspar /today    220 ms  login 1  page of /fatou/today
  ines   /today     20 ms  login 1  page of /fatou/today
  nobody /today     20 ms  login 1  please log in
```

In the first block Ines gets Fatou's page after 0 ms, and so does a visitor who isn't logged in at all. The login service wasn't asked, the server wasn't asked, and nothing failed. **A log that looks for errors stays empty.** The only trace is a visit that was answered too fast. That makes this fault hard to find: a test with one parent who is logged in never shows it.

Now look at the third block. The stranger is refused, and Ines still gets Fatou's page, although the check stood outside. So the order alone isn't the cure. **What keeps two families apart is the key**: it has to say whose page it is. There are two ways to get there, and they aren't equal:

- **Put the login check outside, and let it write the identity into what the cache uses as its key.** Our `login` does this with the path. Then it's asked at every visit, also when there's a copy. That costs 20 ms each time. (A check outside that only says yes or no is enough too, if the key then holds the ticket.)
- **Leave the cache outside and put the ticket into the key.** The second block shows that nobody gets a stranger's page. But a copy is still handed out without asking whether the ticket is still good. If the kindergarten blocks a ticket, its copies go on being shown (exercise 1).

Large systems do answer from a cache before the login is checked, for its speed. Django, a framework for websites in Python, can keep the finished pages of a whole website like this. There, too, the key is the protection: each page says on which parts of the question it depends, such as the ticket, and those parts belong to the key [[23]](#r23). If one is forgotten, strangers share a copy. On June 3, 2026, Django closed a gap of this kind. Pages for questions with a ticket in the header `Authorization` could be kept without that header in the key. Django calls it a "potential exposure of private data" and rates it "low" [[13]](#r13). (Django wasn't run for this page.) How a cache keeps its copies fresh is told in [Cache-Aside](../../../system-design/caching-strategies/cache-aside/README.md).

Sources: [[13]](#r13)[[23]](#r23). Program: [build/shared.py](build/shared.py).

<a id="lo-10"></a>
## `LO-10` Where to Count
<!-- Layer Order |  | Three places for one counter, and three true answers to three questions -->
Somebody who counts mittens at the front door and somebody who counts them in the bathroom get different numbers, and both count correctly. For five visits (the first one with an error and a silence, then a copy, another family, a stranger, and three silences) the same counter notes this:

| Place of `count` | It notes | The question that this answers |
|---|---|---|
| outside everything | ok 1720, ok 20, ok 220, no 20, no 3420 | What did the parents experience? |
| between `cache` and `retry` | ok 1700, ok 200, no 3400 | How often were copies missing, and how long did getting the page take? |
| next to the server | no 100, no 1000, ok 200, ok 200, no 1000, no 1000, no 1000 | How is the server doing? |

Outside there are five visits, and three of them worked. Further in, two visits are missing: the one with the copy, and the stranger. Next to the server there are seven calls for five visits, and five of them bad. The 1,000 in this row aren't the server's own times, because it stayed silent. They're the moments when the limit gave up.

A number without its place is easily misread. "71 % errors" (5 of 7) and "40 % errors" (2 of 5, one of them a stranger who was rightly refused) describe the same five visits. If you may only have one counter, put it outside, because that's where the parents are. With two, put the second one next to the server. The difference between them is the work of the layers.

<a id="mi-11"></a>
## `MI-11` Middleware
<!-- Middleware | One idea, four names | How web frameworks stack layers, and which end of the list is outside -->
What works for one function works for all pages of a website at once. A web framework is a library that takes in the questions of browsers and finds the right function for each. Nearly every one has a list of layers that all questions pass on their way to the function. Such a layer is called **middleware**, and in some systems filter or interceptor. The idea is the same, but the list has to be read in the right direction:

| System | Where the order stands | Who is outermost |
|---|---|---|
| Python decorators | the lines above the function | the top line [[1]](#r1) |
| Django | the list `MIDDLEWARE` | the first entry. "Like an onion", says its manual [[12]](#r12) |
| Express (Node.js) | the order of the calls of `app.use` | the first call. A layer added after the page is never reached, if the page answers [[19]](#r19) |
| gRPC for Go | the arguments of `ChainUnaryInterceptor` | the first one [[18]](#r18) |
| Spring's aspects (Java, layers around methods) | `@Order(n)` at each aspect | the **lowest** number, which Spring calls the highest precedence. Between two aspects without a number the order is undefined [[16]](#r16) |
| `f = a(b(page))` | the code itself | the last one that's put on, so `a` |

If you build a stack in several steps (`call = cache(call)`, then `call = login(call)`), the **last** line is outermost, exactly the other way round than in a list. Whoever swaps these two lines has the leak of `LO-09`.

The order also belongs into the documentation, with its reasons. Django's manual does this for each of its layers in one line: `GZipMiddleware` "before any middleware that may change or use the response body", `LoginRequiredMiddleware` "after AuthenticationMiddleware: uses user object" [[11]](#r11). Such a "because" is worth more than the list, since the next person who adds a layer needs the reason and not the order. What happened when a framework could be talked into skipping its middleware is told on the page [Headers](../../../apis-backend/http-messages/headers/README.md), in its case about Next.js.

Of these, only Python was run for this page. The other rows come from the manuals.

Sources: [[1]](#r1)[[11]](#r11)[[12]](#r12)[[16]](#r16)[[18]](#r18)[[19]](#r19)

<a id="wh-12"></a>
## `WH-12` Five Layers or One Class
<!-- Choosing | When not to | Which relatives the decorator has, and when a stack should be one piece -->
A snowsuit used to be a jacket and trousers. Somebody sewed them together, because nobody ever wants them the other way round. The same question comes up with layers.

| You need | Take | Difference |
|---|---|---|
| One job more, same shape, stackable, chosen when the program starts | **Decorator** | |
| Another shape for the same thing | [Adapter](../adapter/README.md) | It changes the interface, a decorator keeps it |
| A stand-in that decides whether and when the real thing is reached | [Proxy](../proxy/README.md) | Built almost the same. The aim is access, and usually there's only one |
| A variant that's fixed when the program is written | a subclass | Five optional jobs would need up to 2⁵ = 32 classes. See [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md) |
| Steps that have to know each other | **one class** | One order, written once, tested once |

Take layers if the jobs are independent, if others should choose among them, or if the thing inside belongs to somebody else. Take one class if any of these is true:

- **Only one order is right, and everybody needs it.** Then the freedom to stack is only the freedom to get it wrong.
- **The layers need each other's knowledge.** A good retry wants to know how much of the total time is left before it pauses. The outer limit has to hand that down along with the question, as Go does with the deadline in its `context`, and the retry has to read it. That works, but now two layers have an agreement that their interface doesn't mention.
- **Nobody uses one without the others.** Five files for one decision are more to read than one.

In our stack this fits `retry` and `limit`, which only make sense together. As one piece called `fetch`, four layers remain, with 4 × 3 × 2 × 1 = 24 orders. Suppose that we want the counter to see every visit, nobody to see a stranger's page, and the login service to be asked once a visit. Then two of the 24 are right: `count > login > cache > fetch` and `count > login > fetch > cache`. Everything about waiting is now in one place, where it can be tested. What a wider or a narrower piece costs its users is the subject of [Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md).

What does one visit look like from inside each layer, and how many of the 120 orders are any good?

# Level 3: Under the hood
One visit, seen from six places. Then all orders that five layers can have, what gets lost on the way through a layer, what it costs in nanoseconds, and two cases in which a layer was there and didn't work.

**Words of this level.** **Frame**: what a running function keeps in memory until it's done, stacked one over the other. **Traceback**: the list of frames in an error report. **Exception**: a failure that travels outward from frame to frame until one of them handles it. **Buffer**: a place where bytes wait until enough have come together. **Flush**: send on now what's waiting. **ns**: a billionth of a second.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Computer | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns | the computer used |
| Python | 3.9 or later. The version stands above each measurement | the computer used |
| Java | OpenJDK 26 | the computer used |
| Times of the stack | a clock that's only a number, so every run prints the same | set |
| What the model leaves out | several visits at once (see `OB-16`), copies that get old, a login service that fails, a server that goes on working after it was cut off | set |

<a id="sl-13"></a>
## `SL-13` One Visit, Six Views
<!-- One Visit | Slow motion | What each layer believes about the same 1,720 ms -->
This is Gaspar's first visit from Level 1, now in milliseconds: "not now", then silence, then the page. He himself only waits. What do the layers think has happened?

![Slow motion in eleven steps. A question moves from count over login and cache to retry, limit and server. The server fails twice and answers the third time, then the page goes back out to count](./figures/visit.svg)

*Figure 14: Watch the two boxes on the left. During all three tries nothing changes there. Times from `views.py`.*

| t | What happens | Who learns of it |
|---:|---|---|
| 0 ms | The question arrives, `count` looks at the clock, `login` asks its service | `count`, `login` |
| 20 ms | The ticket is good. The path is now `/fatou/today`, and `cache` has no copy | `cache` |
| 20 ms | First try. `limit` sets its alarm to 20 + 1,000 = 1,020 | `retry`, `limit`, server |
| 120 ms | Error 503. `retry` pauses until 320 | `limit`, `retry` |
| 320 ms | Second try, alarm at 1,320. The server stays silent | server |
| 1,320 ms | The alarm rings, `limit` cuts the call off. Pause until 1,520 | `limit`, `retry` |
| 1,520 ms | Third try, alarm at 2,520 | server |
| 1,720 ms | The page comes. `cache` keeps a copy, `count` writes "ok, 1,720" | all |

`views.py` puts a spy between every two layers, itself a decorator with the same shape, and lets it write down what passes:

```text
$ python3 views.py
...
count  asked 1: the page 1720
login  asked 1: the page 1720
cache  asked 1: the page 1700
retry  asked 1: the page 1700
limit  asked 3: error 503 100, no answer within 1000 ms 1000, the page 200
server asked 3: error 503 100, cut off 1000, the page 200
```

Each line is true, and no two layers would tell the same story:

- `count` and `login` believe that one page took 1,720 ms. They can't tell whether the server was slow or had failed twice.
- `cache` and `retry` were asked once. Only `retry` knows from the inside that this was hard work.
- `limit` was asked three times, and for it these are three different calls that have nothing to do with each other.
- The server got three calls and doesn't know that they belong together. It isn't told either that nobody is waiting for the second answer any more, unless the limit also ends the connection. Whether it did the work nevertheless is an open question for the caller, as [Two Generals Problem](../../../distributed-systems/fundamental-limits/two-generals-problem/README.md) shows.

`python3 views.py stack` prints the list of frames at such a moment. Five of its lines say `layer`, since that's what the inner function is called in each layer, and `functools.wraps` wouldn't change it (`FW-06`). Whoever reads tracebacks at night is glad if the inner functions are called `count_layer` and `retry_layer`.

Program: [views.py](views.py).

<a id="ao-14"></a>
## `AO-14` All 120 Orders
<!-- All Orders | Counted, not guessed | How many orders are right, and what to do if none is -->
In the hall you'd try on five pieces of clothing in 120 orders only once in your life. A program does it in less than a second. But "right" has to be written down first, as promises that a machine can check. All orders get the same five visits: Gaspar with an error and a silence, Gaspar again, Ines, a stranger without a ticket, and Gaspar once more while the server stays silent.

| Promise | It's kept if | So it needs |
|---|---|---|
| **private** | Ines gets Leo's page, and the stranger gets none | `login` outside `cache`, and `login` puts the name into the path (`LO-09`) |
| **recovers** | an error and a silence still end with the page | `limit` inside `retry` |
| **patient** | nobody waits longer than 2,500 ms | `limit` outside `retry` |
| **truthful** | the counter has noted each visit, with the result and the wait that the parent had | `count` outside `login`, `cache` and `retry` |
| **modest** | a visit asks the login service at most once | `login` outside `retry` |

```text
$ python3 step4.py
120 orders
  private  kept by  60
  recovers kept by  60
  patient  kept by  60
  truthful kept by  30
  modest   kept by  60
  0 promises kept by   0
  1 promises kept by  30
  2 promises kept by  40
  3 promises kept by  40
  4 promises kept by  10
  5 promises kept by   0
```

**By hand.** Two layers stand in one order in half of all cases, and in the other order in the other half. So 120 / 2 = 60 orders each keep `private`, `recovers`, `patient` and `modest`. For `truthful`, `count` has to be the outermost of four layers, which is one case in four: 120 / 4 = 30. The program agrees.

![Bars. No order keeps no promise, 30 keep one, 40 keep two, 40 keep three, 10 keep four, none keeps five](./figures/sums.svg)

*Figure 15: The last column is empty. With one limit of 1,000 ms, no order keeps all five promises. Counted by `build/step4.py`.*

None, because `recovers` wants the limit inside the retries. There it allows three tries of a second, 3,420 ms in all, and `patient` allows 2,500. Whoever only discusses the order can go on for long: **with these five layers and these values there's no right one**. The ten best orders begin with `count` and `login`, apart from a `limit` that may stand anywhere, and each breaks one promise: three break `patient`, seven break `recovers` (`step4.py four` lists them).

Two of the orders, step by step, so that you can check the program:

| Visit | `count > login > cache > retry > limit` | `count > cache > login > limit > retry` |
|---|---|---|
| Gaspar, error and silence | 20 + 100 + 200 + 1,000 + 200 + 200 = **1,720**, page | 20, then the limit of 1,000 runs out during the second try = **1,020**, no page |
| Gaspar again | 20 for the login, then the copy = **20** | no copy yet: 20 + 200 = **220**, page, copy under `/today` |
| Ines | 20 + 200 = **220**, Leo's page | copy of `/today` = **0**, **Fatou's page** |
| A stranger | 20 = **20**, refused | **0**, **Fatou's page** |
| Gaspar, only silence | 20 + 3 × 1,000 + 2 × 200 = **3,420**, no page | 20 + 1,000 = **1,020**, no page |
| Breaks | `patient` | `private`, `recovers` |

The left column stands in the output of `build/step3.py` below. For the right one, name its layers behind the command: `python3 step3.py count cache login limit retry`.

**First way out: another value.** With the limit inside the retries, the longest visit lasts 20 + 3 × L + 2 × 200 ms. For that to stay within 2,500, L may be at most 2,080 / 3 = 693 ms. With 600 ms it's 2,220 ms:

```text
$ python3 step4.py 600
...
  5 promises kept by   3
count > login > cache > retry > limit
count > login > retry > cache > limit
count > login > retry > limit > cache
```

Three orders keep all five promises, and the same three do at every limit from 200 to 693 ms. Below 200 even a good answer is cut off. The price of 600: a good answer that takes 700 ms is now thrown away, three times in a row. And the sum has to be done again whenever somebody changes the number of tries, the pause or the promise.

**Second way out: a sixth layer.** Now one limit of 1,000 ms belongs to a try, and a second one of 2,000 ms, `total`, to everything inside it. Six layers have 720 orders, and 10 of them keep all five promises, such as `count > login > total > cache > retry > limit`. By hand: leave the two limits aside first. Of the other four, `count` has to come first and `login` second, with `cache` and `retry` behind them in either order. Now put the limits in. With `cache` before `retry`, `total` has 4 places outside `retry` (before `count`, or behind `count`, `login` or `cache`), and `limit` has 1 inside it: 4 orders. With `retry` before `cache`, `total` has 3 places and `limit` has 2: 6 orders. Together 10 of 720, about 1.4 %. In all ten the first visit still takes 1,720 ms and brings the page, and the last one ends after 2,000 or 2,020 ms, depending on whether `total` includes the login.

**Which pairs matter?** Exercise 4 swaps every two neighbors and looks whether a promise changes:

![A triangle of ten pairs. Count with login, cache and retry decides truthful, login with cache decides private, login with retry decides modest, retry with limit decides recovers and patient. The other four pairs are free](./figures/pairs.svg)

*Figure 16: Six of the ten pairs decide something, four are free. This picture is what you want to know about a stack, and it's shorter than a list of 120 orders. For a limit of 1,000 ms, computed by `build/ex4.py`.*

"Free" holds for these promises and this model. `cache` and `limit` are only free as long as the cache answers at once. If it's a server of its own that can stay silent too, the limit has to be around it.

<a id="ob-15"></a>
## `OB-15` Object Identity & Optional Interfaces
<!-- What Gets Lost | Not the same any more | Why ==, isinstance and extra abilities fail behind a layer -->
A child in a snowsuit is still Fatou. A wrapped object is a second object, and the program can tell. The page here can be read, closed, measured with `len` and compared. `Knotted` is a layer that only knows `read`. `Open` hands on every name that it doesn't know:

```python
class Knotted:                                 # knows read, and nothing else
    def __init__(self, inner):
        self.inner = inner
    def read(self):
        return self.inner.read()


class Open(Knotted):                           # hands on every name that it doesn't know
    def __getattr__(self, name):
        return getattr(self.inner, name)
```

```text
$ python3 meta.py object
the page  read True | close closed | len 16 | isinstance True | is True | == True
Knotted   read True | close AttributeError | len TypeError | isinstance False | is False | == False
Open      read True | close closed | len TypeError | isinstance False | is False | == False
```

- **`Knotted` is Tuesday's scarf.** Reading works, so all tests of reading pass. `close` fails, and in a language that asks before it calls ("can you be closed?") not even an error appears. The answer is simply no.
- **`Open` repairs `close`, but not `len`.** Python looks up methods with two underscores on the class of the object and not on the object itself, so `__getattr__` is never asked. Every such method has to be written into the layer by hand.
- **`isinstance`, `is` and `==` say no** in both cases. A set that holds the page doesn't find the wrapped page. An object that registers itself (`self`) and is later removed through its layer stays registered.

What to do depends on who's asking. Compare a number or a name instead of the object. Ask for abilities instead of classes. And if the thing inside has optional abilities, give the layer an official way inward, such as `__wrapped__` or an `Unwrap` method. How Go's `io.Copy` asks for more abilities, and gets a quiet no from a wrapper, is told in [Interfaces](../../building-blocks/interfaces/README.md), topic `BC-18`. The case `RC-21` below is about the same thing in web servers.

Program: [meta.py](meta.py).

<a id="ob-16"></a>
## `OB-16` Decorated Methods & Object Lifetime
<!-- What Gets Lost |  | How a cache around a method keeps a thousand objects alive -->
A layer belongs to the class, and the objects come and go. If the layer remembers something, it remembers for all of them. A method gets its object as the first parameter, `self`. A cache whose key consists of all parameters therefore keeps the object in the key, for as long as the cache lives.

```python
    def remember(inner):
        kept = {}
        @functools.wraps(inner)
        def layer(*args):
            if args not in kept:
                kept[args] = inner(*args)
            return kept[args]
        return layer
```

```text
$ python3 meta.py method
Album 1,000 albums, 2,000 questions, 1,000 answers worked out, 1,000 albums still in memory
Lean  1,000 albums, 2,000 questions, 1,000 answers worked out, 0 albums still in memory
```

`args` holds everything that the method was called with, and `args[0]` is `self`. In the program, `Album` has this cache around its method, one for the class. After all variables are gone, its thousand objects are still there, because the cache holds them. `Lean` makes one cache for each object, inside the object. The method in it gets only a weak reference to its album, one that doesn't keep it alive. When the album goes, its cache goes too. In both cases the answers are right and the work is done once, so no test of the results shows the difference. You see it in the memory, after days.

A second trap with methods. A layer that's a function is bound to its object like any other method. A layer that's an object with `__call__` isn't, and the call arrives without `self`:

```text
$ python3 meta.py bound
layer is a function: cover | layer is an object: TypeError
```

So write decorators for methods as functions, as on this page, or give the class a `__get__` that binds the object.

Python's `functools.lru_cache` around a method keeps objects alive as `Album` does: its manual says that it creates a reference to the instance, and that instances are kept alive until they age out of the cache or the cache is cleared [[4]](#r4). Its default size is 128, so by default at most 128 objects are kept per method. With `maxsize=None` there's no end. For a method without parameters, `functools.cached_property` keeps the value in the object itself.

**Around an `async` function** a layer has to be `async` itself. A call of such a function only gives back a **[coroutine](../../execution-models/virtual-threads-coroutines/README.md)**, a note of work that begins with `await` ([Event Loop](../../execution-models/event-loop/README.md)). A plain retry takes the note for a success and never tries again, and a plain cache keeps the note, which works only once. The cure is `async def layer` with `return await inner(...)` inside the `try`. [coroutine.py](coroutine.py) shows both.

**When many visits pass at once**, whatever the layer remembers belongs to all of them. If a hundred threads (workers of one program that run at the same time) want the same missing page, the cache of step 3 asks the server a hundred times. [crowd.py](crowd.py) compares it with one lock for each path, which asks once if the server works and a hundred times, one after the other, if it fails, and with one answer shared by all, which asks once in both cases. More is in [Cache Stampede](../../../system-design/cache-operations/cache-stampede/README.md). What belongs to a single visit, such as its start time, goes into a variable inside the function, never into the layer.

Sources: [[4]](#r4). Programs: [meta.py](meta.py), [coroutine.py](coroutine.py), [crowd.py](crowd.py).

<a id="st-17"></a>
## `ST-17` flush & close Propagation
<!-- Streams | Layers around bytes | Where the last bytes wait, and why the order of buffer and compressor counts -->
"I have to pee" has to reach the inside. For streams of bytes this sentence is called `flush` ("send on what's waiting") and `close` ("that was all"). Java's library has been built out of such layers from the beginning: each of them is an `OutputStream` around an `OutputStream`.

**First the order.** A million letters are written one by one. The target counts how often it's called:

```text
$ python3 streams.py order
no buffer       compressor called 1,000,000 times, target called  268 times, 135,538 bytes
buffer outside  compressor called       123 times, target called  268 times, 135,538 bytes
buffer inside   compressor called 1,000,000 times, target called   18 times, 135,538 bytes
```

The result has the same bytes in all three cases, and the way there doesn't. **Outside**, the buffer collects the single letters, and the compressor is called 1,000,000 / 8,192 = 122.07, so 123 times instead of a million. **Inside**, it collects what the compressor gives out, and the target is called less often. If the target is a file or a network, that's worth it as well. The two buffers don't replace each other: put one where many small calls arrive.

**Now the wish.** Seven letters go through a buffer and a compressor, and then somebody calls `flush`:

```text
$ python3 streams.py flush
GZIPOutputStream(target, false)
  after write  10 bytes  1f 8b 08 00 00 00 00 00 00 ff
  after flush  10 bytes  1f 8b 08 00 00 00 00 00 00 ff
  after close  27 bytes  1f 8b 08 00 00 00 00 00 00 ff cb cd 2c 29 49 cd 2b 06 00 69 b2 97 cc 07 00 00 00
GZIPOutputStream(target, true)
  after write  10 bytes  1f 8b 08 00 00 00 00 00 00 ff
  after flush  23 bytes  1f 8b 08 00 00 00 00 00 00 ff ca cd 2c 29 49 cd 2b 06 00 00 00 ff ff
  after close  33 bytes  1f 8b 08 00 00 00 00 00 00 ff ca cd 2c 29 49 cd 2b 06 00 00 00 ff ff 03 00 69 b2 97 cc 07 00 00 00
```

![Seven letters go into a buffer. The flush hands them on to the compressor, which keeps them. The network has ten bytes and no letter](./figures/flush.svg)

*Figure 17: The buffer did what it was asked. The compressor passed the flush on too, and kept its letters without a word.*

Look at the first block, after the flush. There are ten bytes, the header that Java writes at the start of a gzip file: `1f 8b` says gzip, `08` names the method of compression, and the other seven stand for flags, time and system. Not one letter is among them. The compressor waits for more input, because it compresses better that way. Only with `true` as second parameter, `syncFlush`, does a flush reach its inside [[21]](#r21). It then costs six bytes more in the end, 33 instead of 27, among them the mark `00 00 ff ff`. For a chat or a progress bar the parameter is needed. For a file it isn't, as long as somebody calls `close`.

Without `close`, the seven letters never arrive. The four bytes `07 00 00 00` at the end are the length of the text. A file without them is cut off, and an unpacking program says so.

Two rules follow. **Always close the outermost layer**, since it hands the call on, and each one can bring out what it still holds. And **nobody writes past the layers**: Java's manual says that a stream shouldn't be used directly any more once it's wrapped in a buffer [[20]](#r20), or bytes overtake each other.

Sources: [[20]](#r20)[[21]](#r21). Programs: [Streams.java](Streams.java), started by [streams.py](streams.py).

<a id="sc-18"></a>
## `SC-18` Self-Invocation
<!-- Streams |  | Why a method that calls its own neighbor goes past every layer -->
If Fatou scratches her own arm under the sweater, no layer notices. A layer only works on those who come **from outside**. An object that calls one of its own methods is already inside.

Java can build a layer at run time, with `java.lang.reflect.Proxy`. Here it puts "begin" and "commit" around every `add`, as a database transaction would. `addAll` calls `this.add` for each photo:

```text
$ python3 selfcall.py
add from outside
    begin
      stored snow
    commit
addAll from outside, it calls this.add
      stored sled
      stored boots
addAll in an object of its own
    begin
      stored sled
    commit
    begin
      stored boots
    commit
```

In the second block both photos are stored without a transaction. No error, no warning, and the annotation or configuration that asks for the transaction is there, for everybody to read. If the second photo fails, the first one stays.

`this` is the object inside. It has never heard of the layer around it. A layer written by hand has the same limit, see [Composition Over Inheritance](../../coupling-cohesion/composition-over-inheritance/README.md).

The framework Spring puts transactions, caches and access checks around objects with such proxies, and its manual warns of exactly this: in the default mode a call from within the same object "does not lead to an actual transaction at runtime even if the invoked method is marked with @Transactional" [[15]](#r15). Spring itself wasn't run for this page, the small proxy above shows the mechanism. The cures, in the order in which the manual prefers them [[14]](#r14):

1. **Rebuild it so that no such call is needed.** The third block does it: `addAll` lives in an object of its own and reaches `add` through the layer. Now each photo has its own transaction. If all of them should succeed or fail together, the layer has to be around `addAll`, and that's a decision, not a detail.
2. **Give the object a reference to its own proxy** and call through that.
3. The manual names a third one, asking the framework for the current proxy, and discourages it.

The other way out is to have no layer outside at all: AspectJ builds the additional code into the class itself, and then the inner call passes it too [[15]](#r15).

Python's decorators on methods behave differently. `@layer` replaces the function in the class, so `self.add()` finds the wrapped one. Only a layer around the finished **object** can be bypassed this way.

Sources: [[14]](#r14)[[15]](#r15). Programs: [SelfCall.java](SelfCall.java), started by [selfcall.py](selfcall.py).

<a id="wo-19"></a>
## `WO-19` Wrapper Overhead
<!-- Cost | Nanoseconds | What one more layer costs in Python and in Java, and when that matters -->
Ten moves for one wish: each layer costs a way in and a way out. In a program this is one more call, with its frame.

```text
$ python3 speed.py python
Python 3.15.3, ns per call, by the number of layers
                          0      1      2      3      5     10   per layer
(ticket, path)         32.6   58.2   86.9  114.4  169.5  312.1     28.0
(*args, **options)     32.5  116.0  189.3  262.3  421.6  783.3     75.1
object                 32.6  104.5  175.8  259.8  399.4 1040.4    100.8
```

![Three rising lines. A call without a layer takes 33 ns. The line of the closure that names its parameters rises least, the general form and the object with a method more than twice as steeply](./figures/speed.svg)

*Figure 18: How a layer is written matters more here than one layer more or less. Python 3.15.3, measured by `speed.py`.*

A layer that names its two parameters costs 28.0 ns, the general form with `*args, **options` 75.1 ns, because each call packs the parameters into a tuple and a dictionary and unpacks them again. An object with `__call__` costs about as much as the general form for up to five layers. From the fifth to the tenth it costs more, and why wasn't examined here. Compare that with the visit: five layers together stay far below a thousandth of a millisecond, and one call of the server takes 200 ms. Around a call to another computer, layers cost nothing that anybody could measure. Around a function that's called a hundred million times in a loop, a single one adds seconds.

In Java the compiler watches the running program. If a layer always has the same thing inside, it copies the inner code into the outer one, and the call disappears (**inlining**):

```text
$ python3 speed.py java
ns per call, by the number of layers
                                      0      5
the compiler may join calls        1.26   1.26
the same layers in four orders        -   4.70
joining switched off               3.48   8.38
```

- **First row**: five layers cost nothing that can be seen here. They're gone.
- **Last row**, the control: the same program with inlining switched off. Now the calls are really made, so it was the inlining that had removed them.
- **Second row**: the same five classes, stacked in four different orders in one program. At each `inner.get` several classes are possible now, the compiler can't join them any more, and each layer costs time again. That's the normal case in a large program, in which one class of layers is used in many places.

So "layers are free in Java" is true for a benchmark with one stack, and wrong for many a real program. In both cases it's a matter of a few nanoseconds.

Programs: [speed.py](speed.py), [Speed.java](Speed.java).

<a id="rc-20"></a>
## `RC-20` Login Check in the Wrong Line (2026)
<!-- Real Cases | A layer that stood in the wrong line | How a login check stood above its function and checked nobody -->
**What people saw.** changedetection.io is a program that watches web pages for changes and that people run on their own servers. Its owner sets a password. On April 4, 2026, its developer published a warning, rated "critical": on some of its pages the password check did nothing [[6]](#r6). Whoever could reach the server could read and delete stored data there without logging in.

**What happened inside.** The check was there, in the program text, directly above each function. But it stood one line too high. In the framework Flask, `@route` writes the function that it gets into the list of pages, and gives it back unchanged. This small program does the same:

```python
def route(path):
    def sign_up(view):
        pages[path] = view          # it stores exactly the function that it gets ...
        return view                 # ... and gives the same one back
    return sign_up
```

```python
@route("/today")
@login_required
def today(ticket):
    return "200 today"


@login_required
@route("/notes")
def notes(ticket):
    return "200 all notes"
```

```text
$ python3 route.py
/today     stored: layer     a stranger gets: 302 please log in
/notes     stored: notes     a stranger gets: 200 all notes
called by its name in the file, notes says: 302 please log in
```

![Two rows. For /today the list of pages calls the login check, and the check calls the function. For /notes the list calls the function directly, and the login check stands behind it, where nobody comes](./figures/route.svg)

*Figure 19: The lower check works faultlessly, as the last line of the output shows. The visitors take another way.*

**The cause.** Two lines in the wrong order. `@route` ran first, because it stood closer to the function, and stored the bare function. The login check was put on afterwards, around something that nobody calls. Flask's manual says that `route()` has to be the outermost decorator [[5]](#r5), and more than 30 other pages of the same program had it right [[6]](#r6).

**What was changed.** The repair swaps the two lines and adds a test that reads the program text and complains about the wrong order [[7]](#r7). A test that needs no program text finds the same mistake in any program: ask for every page in the list without a ticket, and expect the login page each time, except for those on a short list of public ones.

In the language of the scene: the suit was bought, paid for, and hung on the hook beside the door while the child was outside.

Sources: [[5]](#r5)[[6]](#r6)[[7]](#r7). Program: [route.py](route.py).

<a id="rc-21"></a>
## `RC-21` Progress Bar Without Progress (2022)
<!-- Real Cases |  | How a layer for logins stopped a live stream, and why one more method didn't help -->
**What people saw.** In March 2022 a programmer wanted to show a progress bar in the browser. The server, written in Go, was to send a line at each step, over one answer that stays open. In place of the bar the browser showed "Streaming unsupported!" [[8]](#r8). The programmer found the cause by looking for layers between the page and the browser: it was the one that takes care of logins.

**What happened inside.** A page in Go writes its answer into an object with the interface `http.ResponseWriter`, which has three methods. The real object can do more: it also has `Flush`, which sends at once what has been written. The library for live lines asks for this ability at run time. Between the two stood `scs`, a library for logins that wraps the object. Its layer, `bufferedResponseWriter`, had the three methods and no `Flush`. So the answer to the question was no. Go's own description of `Flusher` warns of it: the usual objects support it, "but ResponseWriter wrappers may not" [[10]](#r10).

**The first repair didn't work.** Another user added the missing method, five lines that hand `Flush` on to the inside. The error message was gone, and still no data came. The layer had a second secret: it collected the whole answer, because it wanted to know at the end whether the login data had changed. "There is nothing to flush", somebody noticed half a year later [[9]](#r9). An answer that never ends is never sent.

**What was changed.** In March 2023 the author of `scs` rebuilt the layer. It no longer collects, and it has a method `Unwrap`, which gives out the object inside [[25]](#r25)[[26]](#r26). Go 1.20 had just brought the counterpart, the `ResponseController`. It asks each layer for the ability, and if a layer says no but has `Unwrap`, it goes one layer further in and asks there [[27]](#r27).

![Three rows from the page over the login layer to the browser. First the layer has no Flush, and the browser shows an error. Then it has Flush but keeps all lines, and the browser stays empty. Then it keeps nothing and shows the way inward, and the lines arrive](./figures/stream.svg)

*Figure 20: The second row is the dangerous one. The error message is gone, and the fault isn't.*

The change came into a release only on October 22, 2023, as version 2.6.0. Until then, people who used the newest release still had the old layer, one of them without knowing it [[9]](#r9). And it helps only those who ask in the new way: a library that asks the outermost layer directly for `Flush` still hears no, as a user wrote in November 2023 [[9]](#r9).

**Why not simply hand on everything?** The package httpsnoop for Go lists five such additional abilities. Each can be there or not, which makes 2⁵ = 32 combinations, and a layer that wants to be honest needs a type for each. A layer that claims all five promises something that the object inside perhaps can't do [[28]](#r28). (Go isn't installed on the computer used here. All this comes from the reports and from the source of version 1.27.)

In the language of the scene: on Tuesday somebody unties the knot, and under it the zipper is sewn shut.

Sources: [[8]](#r8)[[9]](#r9)[[10]](#r10)[[25]](#r25)[[26]](#r26)[[27]](#r27)[[28]](#r28)

# Build your own
A stack of five layers with a faulty server and a clock that costs no time. Then the program that tries all orders. Everything lies in [build/](build/) and runs with Python 3.9 or later. To type along, put all files into one folder under the names `step1.py` to `step5.py`: from step 3 on, each one imports the ones before.

<a id="by-22"></a>
## `BY-22` A Stack in Five Steps
<!-- Build Your Own | From one layer to 720 orders | Limit, retries, login, cache and counter, each about ten lines -->
**Step 1** stands in `FW-04`: one function, one layer.

**Step 2: a server that fails, a limit and retries.** The clock is a number, so a second of silence takes no time. The limit is **simulated**: it sets an alarm, and when the time has come, the clock itself raises `CutOff` in the middle of the server's function. An ordinary Python function that waits can't be interrupted like this from outside. In a real program the limit is handed to the library that does the waiting (a `timeout` for the connection), or the code is `async`, and `asyncio.wait_for` cancels it at an `await` [[24]](#r24). A limit that starts a thread and stops waiting for it ends only the waiting, and the work goes on.

There are two kinds of failure. `Failed` is an ordinary one that `retry` may answer with another try. `CutOff` comes from a limit further out and has to pass through all layers inside it. Python does the same with its `CancelledError`: a retry that catches it goes on working for somebody who has already left.

```python
"""Step 2: a server that fails, and two layers against it: a time limit and retries."""

class Failed(Exception):
    """No page this time. Another try may help."""


class CutOff(BaseException):
    """A limit has ended this call. The layers inside that limit don't handle it, they pass it on."""


class World:
    """Clock, server and notes. Time is only a number, so waiting a second costs nothing."""
    def __init__(self):
        self.now, self.alarms, self.plan = 0, [], []
        self.calls, self.asked, self.notes = 0, 0, []

    def wait(self, ms):
        first = min(self.alarms, key=lambda alarm: alarm[0], default=None)
        if first and first[0] < self.now + ms:
            self.now = first[0]
            raise CutOff(first)
        self.now += ms

    def server(self, ticket, path):
        self.calls += 1
        ms, works = self.plan.pop(0) if self.plan else (200, True)
        self.wait(ms)
        if not works:
            raise Failed("error 503")
        return f"page of {path}"


def limit(inner, world, ms=1000):
    def layer(ticket, path):
        alarm = [world.now + ms]
        world.alarms.append(alarm)
        try:
            return inner(ticket, path)
        except CutOff as cut:
            if cut.args[0] is alarm:     # mine: from here on it's an ordinary failure
                raise Failed(f"no answer within {ms} ms") from None
            raise                        # it belongs to a limit further out
        finally:
            world.alarms.pop()
    return layer


def retry(inner, world, tries=3, pause=200):
    def layer(ticket, path):
        for left in range(tries - 1, -1, -1):
            try:
                return inner(ticket, path)
            except Failed:
                if not left:
                    raise
                world.wait(pause)
    return layer


ERROR, SILENCE, FINE = (100, False), (60_000, True), (200, True)     # ms until the answer, and does it work


def play(call, world, ticket="gaspar", path="/today"):
    start = world.now
    try:
        result = call(ticket, path)
    except Exception as error:
        result = str(error)
    return result, world.now - start


if __name__ == "__main__":
    for name, build in (("retry around limit", lambda w: retry(limit(w.server, w), w)),
                        ("limit around retry", lambda w: limit(retry(w.server, w), w))):
        print(name)
        for silent in range(4):
            world = World()
            world.plan = [SILENCE] * silent
            result, ms = play(build(world), world)
            print(f"  {silent} silent, then fine: {ms:5} ms  {result}")
        world = World()
        world.plan = [ERROR, SILENCE, FINE]
        result, ms = play(build(world), world)
        print(f"  error, silent, fine: {ms:5} ms  {result}")
```

The output stands in `LO-08`.

**Step 3: login, cache and counter, and the stack.** `stack` puts the layers on from the inside to the outside. `count` writes its note in `finally`, so it also notes visits that fail or are cut off.

```python
"""Step 3: the login check and the cache. Now the order decides what a layer gets to see."""
import sys

from step2 import ERROR, SILENCE, FINE, Failed, World, limit, play, retry

FAMILIES = {"gaspar": "/fatou", "ines": "/leo"}


class Refused(Exception):
    """No valid ticket. Another try won't help."""


def login(inner, world):
    def layer(ticket, path):
        world.asked += 1                 # one question to the login service, 20 ms
        world.wait(20)
        if ticket not in FAMILIES:
            raise Refused("please log in")
        return inner(ticket, FAMILIES[ticket] + path)      # "/today" becomes "/fatou/today"
    return layer


def cache(inner, world):
    kept = {}

    def layer(ticket, path):
        if path not in kept:             # its key is the path, as it arrives here
            kept[path] = inner(ticket, path)
        return kept[path]
    return layer


def count(inner, world):
    def layer(ticket, path):
        start, works = world.now, False
        try:
            result = inner(ticket, path)
            works = True
            return result
        finally:                         # also when it fails or is cut off
            world.notes.append((works, world.now - start))
    return layer


LAYERS = {"count": count, "login": login, "cache": cache, "retry": retry, "limit": limit}
ORDER = ("count", "login", "cache", "retry", "limit")      # from the outside to the inside


def stack(order, world, layers=LAYERS):
    call = world.server
    for name in reversed(order):         # the innermost is put on first
        call = layers[name](call, world)
    return call


VISITS = [("gaspar", "/today", [ERROR, SILENCE, FINE]),    # fails twice, works the third time
          ("gaspar", "/today", []),                        # the same page once more
          ("ines", "/today", []),                          # another family
          ("nobody", "/today", []),                        # not logged in
          ("gaspar", "/photos", [SILENCE] * 3)]            # the server stays silent


def run(order, layers=LAYERS, visits=VISITS):
    world = World()
    call, rows = stack(order, world, layers), []
    for ticket, path, plan in visits:
        world.plan, world.calls, world.asked = list(plan), 0, 0
        result, ms = play(call, world, ticket, path)
        rows.append((ticket, path, result, ms, world.asked, world.calls))
    return rows, world.notes


if __name__ == "__main__":
    order = tuple(sys.argv[1:]) or ORDER
    if sorted(order) != sorted(LAYERS):
        sys.exit(f"Name each layer once, from the outside to the inside: {' '.join(ORDER)}")
    print(" > ".join(order), "> server")
    rows, notes = run(order)
    for ticket, path, result, ms, asked, calls in rows:
        print(f"  {ticket:6} {path:7} {ms:5} ms  login {asked}  server {calls}  {result}")
    print("the counter noted:", ", ".join(f"{'ok' if works else 'no'} {ms}" for works, ms in notes))
```

```text
$ python3 step3.py
count > login > cache > retry > limit > server
  gaspar /today   1720 ms  login 1  server 3  page of /fatou/today
  gaspar /today     20 ms  login 1  server 0  page of /fatou/today
  ines   /today    220 ms  login 1  server 1  page of /leo/today
  nobody /today     20 ms  login 1  server 0  please log in
  gaspar /photos  3420 ms  login 1  server 3  no answer within 1000 ms
the counter noted: ok 1720, ok 20, ok 220, no 20, no 3420
```

The last visit takes 3,420 ms. That's the promise that this order breaks.

**Step 4: all orders.** Five promises, each written as one line that's true or false:

```python
"""Step 4: all 120 orders of the five layers, against the same five visits and five promises."""
import sys
from functools import partial
from itertools import permutations

from step2 import limit
from step3 import LAYERS, ORDER, VISITS, run

PATIENCE = 2500


def promises(order, layers=LAYERS):
    rows, notes = run(order, layers)
    works = [result.startswith("page of") for _, _, result, *_ in rows]
    return {
        "private": rows[2][2] == "page of /leo/today" and not works[3],
        "recovers": works[0],                                   # error, silence, fine: the page comes
        "patient": max(row[3] for row in rows) <= PATIENCE,     # nobody waits longer than this
        "truthful": notes == [(ok, row[3]) for ok, row in zip(works, rows)],
        "modest": max(row[4] for row in rows) <= 1,             # one question to the login a visit
    }


def survey(names, layers=LAYERS):
    return {order: promises(order, layers) for order in permutations(names)}


def report(found):
    print(f"{len(found)} orders")
    for name in ("private", "recovers", "patient", "truthful", "modest"):
        print(f"  {name:8} kept by {sum(kept[name] for kept in found.values()):3}")
    for number in range(6):
        print(f"  {number} promises kept by {sum(sum(kept.values()) == number for kept in found.values()):3}")


if __name__ == "__main__":
    words = sys.argv[1:]
    if words not in ([], ["four"], ["600"]):
        sys.exit("Run: step4.py [four | 600]")
    found = survey(ORDER, dict(LAYERS, limit=partial(limit, ms=600)) if words == ["600"] else LAYERS)
    if words == ["600"]:
        report(found)
        print(*(" > ".join(order) for order, kept in found.items() if all(kept.values())), sep="\n")
    elif words == ["four"]:
        for order, kept in found.items():
            if sum(kept.values()) == 4:
                print(" > ".join(order).ljust(40), "breaks", *(name for name in kept if not kept[name]))
    else:
        report(found)
```

**Step 5: a second limit.** The layer exists already. It only gets another number and a name of its own.

```python
"""Step 5: a second limit. One belongs to a try, the other one to the whole visit."""
from functools import partial

from step2 import limit
from step3 import LAYERS, ORDER
from step4 import report, survey

SIX = dict(LAYERS, total=partial(limit, ms=2000))

if __name__ == "__main__":
    found = survey(ORDER + ("total",), SIX)
    report(found)
    for order, kept in found.items():
        if all(kept.values()):
            print(" > ".join(order))
```

The output of step 4 stands in `AO-14`. Step 5 prints the same kind of table for 720 orders, and below it the ten that are right.

<a id="by-23"></a>
## `BY-23` Break It, and Exercises
<!-- Build Your Own |  | Show a stranger's page, then four questions with answers that run -->
**Break it.** Swap two words and look at the third and the fourth visit:

```text
$ python3 step3.py count cache login retry limit
count > cache > login > retry > limit > server
  gaspar /today   1720 ms  login 1  server 3  page of /fatou/today
  gaspar /today      0 ms  login 0  server 0  page of /fatou/today
  ines   /today      0 ms  login 0  server 0  page of /fatou/today
  nobody /today      0 ms  login 0  server 0  page of /fatou/today
  gaspar /photos  3420 ms  login 1  server 3  no answer within 1000 ms
the counter noted: ok 1720, ok 0, ok 0, ok 0, no 3420
```

Ines and a stranger read about Fatou, and the counter notes two especially fast, successful visits. [shared.py](build/shared.py) shows what helps, and what doesn't. Its output stands in `LO-09`. This is its cache with the larger key:

```python
def cache_by_ticket(inner, world):
    kept = {}

    def layer(ticket, path):
        if (ticket, path) not in kept:
            kept[ticket, path] = inner(ticket, path)
        return kept[ticket, path]
    return layer
```

The answers are in [ex1.py](build/ex1.py) to [ex4.py](build/ex4.py). Try it yourself first: every one of them only replaces or adds a layer and lets step 3 or step 4 run again.

**Exercise 1.** The cache stands outside the login check, with ticket and path as key. Now the kindergarten blocks Gaspar's ticket. What does he see? Write a test that tells the two orders apart.

<details><summary>Answer</summary>

With the login check outside, he's refused at once. With the cache outside, the copy is still there, and nobody asks about the ticket. A larger key repairs the mix-up of two people, and not the question whether somebody may still come in. If the cache has to stand outside, its copies need a short life, or blocking a ticket has to delete them.

```text
$ python3 ex1.py
count > login > cache > retry > limit: page of /fatou/today, then please log in
count > cache > login > retry > limit: page of /fatou/today, then page of /fatou/today
```
</details>

**Exercise 2.** Somebody finds that the cache should also keep failures, to spare the server. Which of the five numbers of the survey move, and why?

<details><summary>Answer</summary>

`recovers` falls from 60 to 20. If the cache is between `retry` and the server, the second try gets the kept error at once, and the third as well. The retries go on, and reach nobody. Now `cache` has to be outside `retry` and `retry` outside `limit`, one order of 3 × 2 × 1 = 6, so 120 / 6 = 20.

`patient` rises from 60 to 80, for the same bad reason: tries that ask nobody are quick. `modest` rises to 75, since the kept error ends the way before the login check, if the cache stands between `retry` and `login`. Better numbers for a worse program: here three promises have to be read together.

Program: [ex2.py](build/ex2.py).
</details>

**Exercise 3.** The library with which your program calls the server already tries three times by itself. Nobody has told you. How many calls does the silent server get, and how long does Gaspar wait?

<details><summary>Answer</summary>

3 × 3 = 9 calls, and 20 + 9 × 1,000 + 3 × 2 × 200 + 2 × 200 = 10,620 ms. Two layers of the same kind multiply. With a third one it would be 27. So one place in the stack repeats, and all others are told not to. The outer limit from step 5 saves the parent from waiting, but only by cutting the tries off.

```text
$ python3 ex3.py
count > login > cache > retry > limit: 3 calls, 3420 ms, no answer within 1000 ms
count > login > cache > retry > library > limit: 9 calls, 10620 ms, no answer within 1000 ms
```
</details>

**Exercise 4.** Which layers may change places? Let the program swap every two neighbors, in all orders in which they are neighbors.

<details><summary>Answer</summary>

Two given layers are neighbors, in this sequence, in 4 × 3 × 2 × 1 = 24 of the 120 orders. Four pairs move nothing: `count` with `limit`, `login` with `limit`, `cache` with `retry` and `cache` with `limit`. `count` with `login` moves `truthful` only in 8 of 24, because in the other 16 `cache` or `retry` is already further out than `count`, and the promise is broken before and after.

Program: [ex4.py](build/ex4.py). It prints the number for every pair.
</details>

The other programs lie next to the page: `views.py` (one visit from inside, any order), `meta.py` (names, time, object, method, bound), `route.py` (the mistake of `RC-20`), `coroutine.py`, `crowd.py`, `streams.py` and `selfcall.py` (both need Java 11 or later), and `speed.py` (needs Java 17 for its second part).

# Reference
What people get wrong, the words of this page, and its sources.

<a id="rf-24"></a>
## `RF-24` Common Mistakes
<!-- Reference | To look up | What people get wrong about decorators, and what's right -->
| People say | What's right |
|---|---|
| "The order is a matter of taste." | Six of the ten pairs in our stack decide something, and 60 of 120 orders show a stranger's page (`AO-14`). The values belong to it: at 1,000 ms per try no order keeps all five promises, at 600 ms three do |
| "The types fit, so it's right." | All orders have the correct type. That's what makes layers stackable (`FW-04`) |
| "The login check stands directly above the function, so it's protected." | Only if the function was stored after the check had been put on (`RC-20`) |
| "Then we'll put the retries inside the limit, and all is well." | Then one silent answer uses up the whole time. A limit for each try and one for everything do different jobs (`LO-08`) |
| "The login check stands outside the cache, so nobody sees a stranger's page." | Only if the cache's key says whose page it is. Our check writes the name into the path. If it only says yes or no, the ticket has to be in the key (`LO-09`) |
| "With the ticket in the key, the cache may stand outside." | Nobody sees a stranger's page then, but a blocked ticket keeps working for what's in the cache (exercise 1) |
| "`functools.wraps` makes the layer invisible." | Name, description and signature are right. The traceback, `is` and the extra abilities of an object aren't (`FW-06`, `OB-15`) |
| "`flush` sends everything." | Each layer decides what it does with it. Java's compressor keeps its letters by default (`ST-17`) |
| "`@Transactional` is on the method, so there's a transaction." | Not if the call comes from the same object (`SC-18`) |
| "The retry layer is there, so failures are repeated." | Not around an `async` function, if the layer itself isn't `async` (`OB-16`) |
| "Layers are slow." | In Python tens of nanoseconds each. One question to another computer takes thousands of times longer (`WO-19`) |

<a id="rf-25"></a>
## `RF-25` Glossary
<!-- Reference |  | The words of this page, each with its picture -->
| Term | In plain words | With Fatou |
|---|---|---|
| Decorator, wrapper, layer | A thing with the same interface as the one inside, that does one job more | a piece of clothing |
| Closure | A function that remembers values from the place where it was made | the sweater knows who's in it |
| Middleware | A layer around all pages of a web server | the hall that everybody walks through |
| Forwarding | Handing a question on to the inside | opening a zipper |
| Onion model | First in is last out | mittens come off first and go on last |
| Optional interface | An ability that an object may have without promising it | a hood in the collar |
| Self-invocation | An object calls its own method, past its layers | scratching under the sweater |
| Proxy (Java) | An object made at run time that takes calls for another one | a suit sewn to measure in the morning |
| Inlining | The compiler copies the inner code into the outer code | jacket and trousers sewn together |

<a id="rf-26"></a>
## `RF-26` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | PEP 318, "Decorators for Functions and Methods" [link](https://peps.python.org/pep-0318/) | `read` |
| <a id="r2"></a>2 | Python 3.15 documentation, `functools` [link](https://docs.python.org/3.15/library/functools.html) | `read` |
| <a id="r3"></a>3 | CPython 3.15.0, `Lib/functools.py`, `WRAPPER_ASSIGNMENTS` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/functools.py) | `read` |
| <a id="r4"></a>4 | Python 3.15 documentation, Programming FAQ, "How do I cache method calls?" [link](https://docs.python.org/3.15/faq/programming.html) | `read` |
| <a id="r5"></a>5 | Flask 3.1 documentation, "View Decorators" [link](https://flask.palletsprojects.com/en/stable/patterns/viewdecorators/) | `read` |
| <a id="r6"></a>6 | changedetection.io, advisory GHSA-jmrh-xmgh-x9j4 (CVE-2026-35490), "Authentication Bypass via Decorator Ordering", April 4, 2026 [link](https://github.com/dgtlmoon/changedetection.io/security/advisories/GHSA-jmrh-xmgh-x9j4) | `read` |
| <a id="r7"></a>7 | changedetection.io, commit 31a760c [link](https://github.com/dgtlmoon/changedetection.io/commit/31a760c2147e3e73a403baf6d7de34dc50429c85) | `read` |
| <a id="r8"></a>8 | r3labs/sse, issue 130, "Streaming unsupported", March 17, 2022 [link](https://github.com/r3labs/sse/issues/130) | `read` |
| <a id="r9"></a>9 | alexedwards/scs, issue 141, "http.Flusher compatiability", 2022 to 2023 [link](https://github.com/alexedwards/scs/issues/141) | `read` |
| <a id="r10"></a>10 | Go 1.27, package `net/http`, `Flusher` [link](https://pkg.go.dev/net/http@go1.27) | `read` |
| <a id="r11"></a>11 | Django 6.0 documentation, "Middleware", with "Middleware ordering" [link](https://docs.djangoproject.com/en/6.0/ref/middleware/) | `read` |
| <a id="r12"></a>12 | Django 6.0 documentation, "Middleware" (writing your own) [link](https://docs.djangoproject.com/en/6.0/topics/http/middleware/) | `read` |
| <a id="r13"></a>13 | Django 6.0.6 release notes, June 3, 2026, CVE-2026-35193 [link](https://docs.djangoproject.com/en/6.0/releases/6.0.6/) | `read` |
| <a id="r14"></a>14 | Spring Framework documentation, "Proxying Mechanisms" [link](https://docs.spring.io/spring-framework/reference/core/aop/proxying.html) | `read` |
| <a id="r15"></a>15 | Spring Framework documentation, "Using @Transactional" [link](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html) | `read` |
| <a id="r16"></a>16 | Spring Framework documentation, "Declaring Advice", with "Advice Ordering" [link](https://docs.spring.io/spring-framework/reference/core/aop/ataspectj/advice.html) | `read` |
| <a id="r17"></a>17 | Resilience4j documentation, "Getting Started", "Aspect order" [link](https://resilience4j.readme.io/docs/getting-started-3) | `read` |
| <a id="r18"></a>18 | gRPC-Go 1.76.0, `server.go`, `ChainUnaryInterceptor` [link](https://raw.githubusercontent.com/grpc/grpc-go/v1.76.0/server.go) | `read` |
| <a id="r19"></a>19 | Express documentation, "Writing middleware" [link](https://expressjs.com/en/guide/writing-middleware.html) | `read` |
| <a id="r20"></a>20 | Java 25 documentation, `BufferedOutputStream` [link](https://docs.oracle.com/en/java/javase/25/docs/api/java.base/java/io/BufferedOutputStream.html) | `read` |
| <a id="r21"></a>21 | OpenJDK 26, `DeflaterOutputStream.java` [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26+35/src/java.base/share/classes/java/util/zip/DeflaterOutputStream.java) | `read` |
| <a id="r22"></a>22 | Gamma, Helm, Johnson, Vlissides, *Design Patterns*, Addison-Wesley 1994, chapter "Decorator" | `lit` |
| <a id="r23"></a>23 | Django 6.0.6, `django/middleware/cache.py`, how a page's headers get into the key [link](https://raw.githubusercontent.com/django/django/6.0.6/django/middleware/cache.py) | `read` |
| <a id="r24"></a>24 | Python 3.15 documentation, "Coroutines and Tasks", `asyncio.wait_for` [link](https://docs.python.org/3.15/library/asyncio-task.html) | `read` |
| <a id="r25"></a>25 | alexedwards/scs, commit 62e546c, "Don't buffer responses when using LoadAndSave()" [link](https://github.com/alexedwards/scs/commit/62e546c) | `read` |
| <a id="r26"></a>26 | alexedwards/scs 2.8.0, `session.go`, `sessionResponseWriter` [link](https://raw.githubusercontent.com/alexedwards/scs/v2.8.0/session.go) | `read` |
| <a id="r27"></a>27 | Go 1.27, `net/http/responsecontroller.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/net/http/responsecontroller.go) | `read` |
| <a id="r28"></a>28 | Felix Geisendörfer, httpsnoop, README [link](https://raw.githubusercontent.com/felixge/httpsnoop/b0adf18e9f12126caa85b95413f9765100c4138c/README.md) | `read` |
