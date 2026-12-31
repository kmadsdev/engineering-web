<!-- HP-05.01 | deep | M -->
# Classes & Objects
`HP-05.01` [Low-Level Design](../../README.md) › Object-Oriented Design › Building Blocks · about 65 minutes

An object is a few values that belong together, plus the few pieces of program that are allowed to change them. A class is the form from which such objects are made. Most business software is written this way, from bank accounts to the buttons on a screen. After this page you can explain at dinner why the form and its rules belong together, write a class whose rule holds, read an object in memory byte by byte, and say what ten million of them cost.

**Needs**: [Stack vs Heap](../../../operating-systems-virtualization/memory-management/stack-vs-heap/README.md). **Leads to**: [Interfaces](../interfaces/README.md), [Encapsulation](../../four-pillars/encapsulation/README.md), [Object Equality & Hashing](../object-equality-hashing/README.md), [Polymorphism](../../four-pillars/polymorphism/README.md).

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
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">School Savings Bank</a></td><td>Why every card looks the same, and why only one person writes on them</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Cards on the Table</a></td><td>How a card gets to minus 20 although nobody miscalculates</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Cards to Objects</a></td><td>The same bank inside a computer, its nine words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 18 minutes</td></tr>
    <!-- Classes and Objects -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Classes and Objects</h3>
    <h8>From the form to the card</h8></td>
    <td nowrap><code>CO-04</code></td><td><a href="#co-04">Class, Object & Reference</a></td><td>What exists once, what exists per object, and what a variable really holds</td></tr>
    <tr><td nowrap><code>CO-05</code></td><td><a href="#co-05">Constructors</a></td><td>How a new object gets its first values, and why it must refuse bad ones</td></tr>
    <tr><td nowrap><code>CO-06</code></td><td><a href="#co-06">Methods & self</a></td><td>How ana.withdraw(3000) knows which card it works on</td></tr>
    <tr><td nowrap><code>CO-07</code></td><td><a href="#co-07">Private Fields</a></td><td>What "private" stops in seven languages, and what it doesn't</td></tr>
    <!-- Class Responsibility -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Class Responsibility</h3>
    <h8>What belongs into a class</h8></td>
    <td nowrap><code>CR-08</code></td><td><a href="#cr-08">Class Invariants</a></td><td>Which rule a class can promise, and which it can't</td></tr>
    <tr><td nowrap><code>CR-09</code></td><td><a href="#cr-09">Object Identity</a></td><td>Why two accounts with the same values are still two accounts</td></tr>
    <tr><td nowrap><code>CR-10</code></td><td><a href="#cr-10">Classes vs Structs vs Functions</a></td><td>When a class is worth it, and when a function is enough</td></tr>
    <tr><td nowrap><code>CR-11</code></td><td><a href="#cr-11">Object Destruction</a></td><td>Who throws the card away, when, and what to do about open files</td></tr>
    <tr><td nowrap><code>CR-12</code></td><td><a href="#cr-12">Memory per Object</a></td><td>What 21 bytes of account cost as an object in four languages</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 28 minutes</td></tr>
    <!-- Memory Layout -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Memory Layout</h3>
    <h8>From the dot to the byte</h8></td>
    <td nowrap><code>ML-13</code></td><td><a href="#ml-13">Method Call in Machine Code</a></td><td>withdraw in slow motion: eight instructions, and the rule is among them</td></tr>
    <tr><td nowrap><code>ML-14</code></td><td><a href="#ml-14">Field Alignment & Padding</a></td><td>Why the same four fields take 24 bytes in one order and 32 in another</td></tr>
    <tr><td nowrap><code>ML-15</code></td><td><a href="#ml-15">Object Header (Mark Word, Class Pointer)</a></td><td>What Java writes in front of 21 bytes of fields, bit by bit</td></tr>
    <tr><td nowrap><code>ML-16</code></td><td><a href="#ml-16">__dict__ & __slots__</a></td><td>Where Python keeps the fields, and why a typing mistake can make a fifth one</td></tr>
    <!-- Object Lifetime -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Object Lifetime</h3>
    <h8>Before it's finished</h8></td>
    <td nowrap><code>OL-17</code></td><td><a href="#ol-17">this Escape</a></td><td>How a constructor shows an account with a balance of 0 to the world</td></tr>
    <!-- Large Codebases -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Large Codebases</h3>
    <h8>Ten million cards</h8></td>
    <td nowrap><code>LC-18</code></td><td><a href="#lc-18">Small-Object Overhead</a></td><td>Every byte of an account in ten forms, and what it adds up to</td></tr>
    <tr><td nowrap><code>LC-19</code></td><td><a href="#lc-19">Array of Structs vs Struct of Arrays</a></td><td>Adding up ten million balances in four layouts, and when arrays of fields lose</td></tr>
    <tr><td nowrap><code>LC-20</code></td><td><a href="#lc-20">Object Serialization</a></td><td>What's lost when a card becomes a text and comes back</td></tr>
    <tr><td nowrap><code>LC-21</code></td><td><a href="#lc-21">God Class</a></td><td>How a class gets to 34,515 lines, and how to take one apart</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>Three days</h8></td>
    <td nowrap><code>RC-22</code></td><td><a href="#rc-22">GitHub Mass Assignment, 2012</a></td><td>How a form field gave a stranger the right to write into Ruby on Rails</td></tr>
    <tr><td nowrap><code>RC-23</code></td><td><a href="#rc-23">Parity Wallet Library, 2017</a></td><td>An object that was never initialized, and 513,774 ether that nobody could move</td></tr>
    <tr><td nowrap><code>RC-24</code></td><td><a href="#rc-24">Oyster.com Image Cache, 2013</a></td><td>One line of Python that freed 2 GB in each of four processes</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 8 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the card to the bytes</h8></td>
    <td nowrap><code>BY-25</code></td><td><a href="#by-25">School Bank in Five Steps</a></td><td>A dictionary, a class, a rule, 100,000 cards, and the class by hand</td></tr>
    <tr><td nowrap><code>BY-26</code></td><td><a href="#by-26">Three Ways Around the Rule</a></td><td>Break your own bank: past the method, eight bytes too far, one box for all</td></tr>
    <tr><td nowrap><code>BY-27</code></td><td><a href="#by-27">Exercises</a></td><td>Four tasks from a deposit to a file, with complete answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 2 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>Look it up</h8></td>
    <td nowrap><code>RF-28</code></td><td><a href="#rf-28">Common Mistakes</a></td><td>What people believe about classes, and what's true</td></tr>
    <tr><td nowrap><code>RF-29</code></td><td><a href="#rf-29">Glossary</a></td><td>Every term with its picture from the school</td></tr>
    <tr><td nowrap><code>RF-30</code></td><td><a href="#rf-30">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A savings bank in a school, with one teacher, one drawer and a card for each child. No computer needed.

<a id="id-01"></a>
## `ID-01` School Savings Bank
<!-- The Idea | A scene | Why every card looks the same, and why only one person writes on them -->
On Mondays the children of a small school bring their pocket money to Mrs. Lind. She puts it into a cash box and writes it down. Each child has a card. How does she keep the cards in order, so that she finds each number at a glance and no number is ever wrong?

![An open savings book from Poland. Both pages carry the number 880054 and the same empty table, with printed columns and empty rows](./figures/savings-book.jpg)

*Figure 1: An empty page of a savings book of the Polish postal savings bank. The columns were printed before anybody wrote in them, so everybody at every counter knew where to look. Photo: Pocztowa Kasa Oszczędności (issuing institution), [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:%D0%9A%D0%BD%D0%B8%D0%B6%D0%BA%D0%B0_%D1%81%D0%B1%D0%B5%D1%80%D0%B5%D0%B3%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%B0%D1%8F_%E2%84%96_880054_%D0%BF%D0%BE%D0%BB%D1%8C%D1%81%D0%BA%D0%BE%D0%B9_%D0%BF%D0%BE%D1%87%D1%82%D0%BE%D0%B2%D0%BE-%D1%81%D0%B1%D0%B5%D1%80%D0%B5%D0%B3%D0%B0%D1%82%D0%B5%D0%BB%D1%8C%D0%BD%D0%BE%D0%B9_%D0%BA%D0%B0%D1%81%D1%81%D1%8B._%D0%9D%D0%B5%D0%B7%D0%B0%D0%BF%D0%BE%D0%BB%D0%BD%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F_%D1%82%D0%B0%D0%B1%D0%BB%D0%B8%D1%86%D0%B0_%D0%BE%D0%BF%D0%B5%D1%80%D0%B0%D1%86%D0%B8%D0%B9--moneymuseum-by.jpg). Scaled down.*

**First, the form.** Before the bank opens, she has a form printed. It has four boxes: number, balance, currency, and whether the account is open. The form itself holds no money and belongs to nobody. It only says which boxes a card has, and where they are.

**Then the cards.** For each child she takes a fresh form and fills it in. The child gets a slip of paper that says where the card lies: "drawer, first card". Ana's card has the number 1001 and 100 euros. Ben's has 1002 and 30 euros. Cleo's has 1003 and 10 euros. One form, many cards, and each card has its own values.

![On the left an empty form with four boxes. On the right four cards made from it: Ana 1001 with 100, Ben 1002 with 30, Cleo 1003 with 10, and the next child 1004 with 0](./figures/form.svg)

*Figure 2: The form exists once, the cards as often as there are children. Because the balance is always the second box, Mrs. Lind never has to search for it.*

**And the rules.** The children never write on a card. They ask, and Mrs. Lind does it, always in the same way: look whether there's enough, subtract, write down the new balance. On Monday Ana asks for 30 euros. 100 is enough, so her card now says 70.

![Ana stands at a desk and asks for 30 euros. Her card on the desk changes from 100 to 70, next to it stands the cash box. Mrs. Lind says that 100 is enough](./figures/desk.svg)

*Figure 3: Ana says what she wants, and Mrs. Lind decides whether it's allowed. After this visit the cash box holds 110 euros, and so do the three cards together: 70 + 30 + 10.*

This last point is what the bank lives on: **the cards and the box always agree**, and no card is ever below zero. What happens when somebody else writes on the cards?

<a id="id-02"></a>
## `ID-02` Cards on the Table
<!-- The Idea |  | How a card gets to minus 20 although nobody miscalculates -->
On Tuesday Mrs. Lind is ill. She doesn't want to disappoint the children, so the cards lie on a table, next to the open cash box and a note: "Please write yourselves."

![Three pictures. The cards lie open and add up to 110 like the cash box. Ben takes 50 euros and writes minus 20 on his card. Ana wants her 70 euros, but only 60 are left in the box](./figures/table.svg)

*Figure 4: Ben subtracts correctly, and Ana's card is right. Still Ana can't have her money, because on Tuesday nobody asked whether Ben's 50 euros were there.*

Look at who made a mistake. Ben didn't lie, and 30 minus 50 really is minus 20. The rule "never below zero" was still true for everybody who knew it. But it lived in Mrs. Lind's head, and on Tuesday her head wasn't there. **A rule that lives in one place holds. A rule that everybody has to remember holds until the first one forgets.**

On Wednesday she's well again. She puts Ben's card right, he brings the 50 euros back, and the cards go back into the drawer.

![Three pictures. Ben asks for 50 euros and Mrs. Lind refuses, because his card says 30. The card stays unchanged. Then Ana gets her 70 euros, and 40 are left in the cash box for Ben and Cleo](./figures/drawer.svg)

*Figure 5: The drawer is half of the cure, the rule is the other half. With the cards out of reach, asking is the only way, and whoever asks meets the rule.*

One more thing, about the slips. Nothing about money stands on a slip, only the place of a card. Cleo copies hers, "drawer, third card", and gives the copy to her brother. On Thursday he fetches 10 euros with it. On Friday Cleo comes with her own slip and wants her 10 euros, but her card says 0. Nobody touched her slip, and nobody made a mistake. **Two slips led to one card, so what one of them changed, the other one found.** That's useful if both know about it, and a nasty surprise if one doesn't.

Now the other way round. Suppose somebody copies the card itself on the photocopier. Then there are **two cards with the same words on them**. If Mrs. Lind writes a new balance on one, the other still shows the old one. So "the same card" and "a card that says the same" are two different things. Keep that in mind, computers mix it up all the time.

<a id="id-03"></a>
## `ID-03` From Cards to Objects
<!-- The Idea |  | The same bank inside a computer, its nine words, and where you used it today -->
A computer bank has the same cards, only without paper. Each card is a small piece of the computer's memory, the place where a running program keeps everything that it's working with. The person who writes the program designs the form once, and the computer then makes as many cards as there are customers. The rules of Mrs. Lind become small pieces of program that belong to the form. And the child at the desk is another part of the program, for example the button "send 30 euros" in an app.

![Three boxes from left to right. Another part of the program asks to withdraw 30 from card 1001. The method checks, subtracts and writes down. The private object holds number 1001 and a balance that goes from 100 to 70.](./figures/computer.svg)

*Figure 6: Ana's Monday once more, inside a computer. The way to the card leads through the rule, so whoever asks also meets the rule.*

| In the school | In the computer | In one sentence |
|---|---|---|
| The printed form | **Class** | It says which boxes there are and which rules belong to them. |
| Ana's card | **Object** | One filled-in form, with its own values. |
| A box on the card | **Field** | One value of the object, such as the balance. |
| Filling in a new card | **Constructor** | The piece of program that makes a new object and gives each box its first value. |
| "Check, subtract, write down" | **Method** | A piece of program that belongs to the class and works on one object. |
| "Never below zero" | **Invariant** | A rule that is true before and after every visit. |
| The drawer | **Private** | Only the class's own methods may touch this field. |
| The slip "drawer, first card" | **Reference** | It says where an object is. Two slips can lead to the same card. |
| One card, or a copy of it | **Identity** | An object stays itself, even if another one says the same. |

- **Where the picture stops being true.** No Mrs. Lind waits inside the computer. The rules are written down once, and each time they are used, the program tells them which card is meant. Also, only one child stands at her desk at a time, while in a computer two can come at the same moment. That needs a rule of its own. And a drawer is made of wood, while "private" is a promise that some programming languages enforce and others only ask for.
- **Where you've met it.** Each contact in your phone, each figure in a computer game and each event in a calendar is usually such an object: the same boxes, other values. If an app doesn't let you end an event before it begins, somebody put that rule where the event is changed.

**In one breath**: A class is a printed form with its rules, and an object is one filled-in card. Nobody writes on a card directly, they ask, and the rules decide. The rule lives in one place, so nobody who asks can forget it, and as long as one is served after the other, no card says something that's not allowed.

How do you write such a form in a program, and which rules belong in it?

# Level 2: How it works
The bank grows. Every school in the country joins, and there are ten million cards. No Mrs. Lind can hold them, so now a program does.

**Words of this level.** **Memory** is a long row of numbered places, and each place holds one **byte**, a number from 0 to 255. Larger numbers take several bytes side by side. A **program** consists of functions, and to **call** a function means to run it with given values. The **caller** is the piece of program that does so. A **server** is a computer that works for many users at once, and a **database** is the program on it that stores data on disk, so that it survives when everything else is restarted. A **compiler** is a program that turns the text of a program into instructions for the processor, and refuses text that breaks the rules of the language. An **array** is a row of values of the same kind, directly side by side. Money is counted in **cents**, as whole numbers, because computers round fractions such as 0.10.

![Ana's app asks the bank's server. In the server the method withdraw works on Ana's object in memory, and the result is stored in the database on disk](./figures/system.svg)

*Figure 7: Where the card of Level 1 is now. The object lives in the memory of a server while somebody works with it, and the database keeps what it says.*

One visit of Ana, from the left to the right and back:

1. Ana types 30.00 into the app and presses the button.
2. The server loads the values of account 1001 from the database and makes an object out of them.
3. The method `withdraw` checks the rule: 3,000 cents are at most 10,000.
4. It writes 7,000 into the field `balance`.
5. The server stores the new balance in the database.
6. The app gets the answer "yes".

This page is about steps 2 to 4.

## Reference account
| Parameter | Value | Origin |
|---|---|---|
| Field `number` (called `id` in Level 3) | 1001 for Ana, 1002 for Ben, takes 8 bytes | set |
| Field `balance` | 10,000 cents for Ana, 3,000 for Ben, takes 8 bytes | set |
| Field `currency` | euro, takes 4 bytes. Its international number is 978 | set |
| Field `status` | open or closed, takes 1 byte | set |
| All four fields | 8 + 8 + 4 + 1 = 21 bytes | calc |
| Rule | the balance is never below 0, and a closed account has 0 | set |
| The example | Ana withdraws 30.00, so 3,000 cents. Ben tries 50.00 | set |
| Accounts in the country | 10,000,000 | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="co-04"></a>
## `CO-04` Class, Object & Reference
<!-- Classes and Objects | From the form to the card | What exists once, what exists per object, and what a variable really holds -->
The form exists once, the cards ten million times. In a program the class with its methods is stored once, and each object holds only its own values. A variable holds neither: it holds the reference, the slip that says where the object is. In most languages that's simply the number of its place in memory.

![Three names on the left: ana, same and twin. The arrows of ana and same lead to one object, whose balance goes from 4000 to 3000. The arrow of twin leads to a second one with the same number, which keeps 4000. Both objects were made from the one class Account](./figures/references.svg)

*Figure 8: Two names lead to one card, the third name to a copy. The withdrawal of 1000 through `same` changes what `ana` sees, and `twin` notices nothing.*

This is the class in Python. `self` stands for "the card that is meant". The program is step 2 of [`BY-25`](#by-25).

```python
# Step 2: the form becomes a class. Every card gets its boxes from it.
class Account:
    def __init__(self, number, balance, currency="EUR"):
        self.number = number
        self.balance = balance
        self.currency = currency
        self.open = True

    def withdraw(self, cents):
        if cents > self.balance:
            return False
        self.balance -= cents
        return True

if __name__ == "__main__":
    ana, ben = Account(1001, 10000), Account(1002, 3000)
    ana.withdraw(3000)
    print("ana.withdraw(3000)          leaves", ana.balance)
    Account.withdraw(ana, 3000)        # the same call, written out
    print("Account.withdraw(ana, 3000) leaves", ana.balance)
    same = ana                         # a second name for the same card
    twin = Account(1001, ana.balance)  # another card with the same words on it
    print("same is ana:", same is ana, "| twin is ana:", twin is ana)
    same.withdraw(1000)
    print("after same.withdraw(1000): ana", ana.balance, "| twin", twin.balance)
```

```text
$ python3 step2.py
ana.withdraw(3000)          leaves 7000
Account.withdraw(ana, 3000) leaves 4000
same is ana: True | twin is ana: False
after same.withdraw(1000): ana 3000 | twin 4000
```

This first class isn't safe yet. `ben.balance = -2000` still works, and `ben.withdraw(-5000)` even adds 50.00 to Ben's card, because −5000 isn't more than his balance. Step 3 of [`BY-25`](#by-25) closes both doors.

The last line of the output is the photocopy. `same` and `ana` are two names for one object, so 1,000 cents less through one name are 1,000 less through the other. `twin` keeps its 4000.

- **Not every language copies the slip.** In Python, Java and JavaScript `same = ana` copies the reference. In C++ and Go a variable can hold the card itself instead of a slip. Then the same line makes a photocopy: two cards, and a change to one doesn't show on the other. Rust also stores the card itself, but there each card belongs to exactly one name, its owner. The line makes `same` the new owner, and from then on the compiler refuses to run a program that still uses `ana`. So there are never two cards by accident.
- **One box for the whole form.** A field can also belong to the class instead of the object. Then all cards share it. That's right for a limit that's the same for everybody, and a classic accident for a list ([`BY-26`](#by-26)). [[1]](#r1)

<a id="co-05"></a>
## `CO-05` Constructors
<!-- Classes and Objects |  | How a new object gets its first values, and why it must refuse bad ones -->
A new card is filled in completely before it goes into the drawer. The constructor does the same: it runs once for each new object, and when it's finished, the object must obey every rule.

1. The caller writes `Account(1001, 10000)`.
2. The program reserves memory for one object.
3. The constructor (`__init__` in Python) checks the values. If they break a rule, it raises an error: the constructor stops there, and the caller gets a message instead of an object.
4. It fills in all fields.
5. The caller gets the reference.

- **Refuse, don't repair.** A new account with −20.00 is an error of the caller. If the constructor quietly makes it 0, the error shows up weeks later, somewhere else.
- **No half-finished objects.** A class that needs `a = Account()`, then `a.set_number(...)`, then `a.start()` has two moments in which the object exists and isn't valid. Somebody will use it in one of them. In 2017 this mistake locked up the money of 587 digital wallets ([`RC-23`](#rc-23)).
- **Little work.** A constructor that opens files or calls another server is slow and hard to test. Open the file outside, and give the constructor the open file as a value ([Dependency Injection](../../coupling-cohesion/dependency-injection/README.md)). If there are ten optional values, a helper object that collects them one by one reads better ([Builder](../../creational-patterns/builder/README.md)).

The four steps after the call are what Python does [[1]](#r1). Java and C++ add a rule for classes that build on other classes, see [`OL-17`](#ol-17).

Sources: [[1]](#r1)[[2]](#r2)

<a id="co-06"></a>
## `CO-06` Methods & self
<!-- Classes and Objects |  | How ana.withdraw(3000) knows which card it works on -->
Ana says "30 euros" and also "my number is 1001". A method needs both too. The part before the dot is the card: `ana.withdraw(3000)` means "run `withdraw` with `ana` and 3000". Step 2 above printed that both ways of writing do the same.

| | Ana, 30.00 | Ben, 50.00 |
|---|---|---|
| 1. The call | `ana.withdraw(3000)` | `ben.withdraw(5000)` |
| 2. Python looks for `withdraw`, first in the object, then in its class | found in the class | found in the class |
| 3. It passes the object as the first value | `self` is `ana` | `self` is `ben` |
| 4. The rule | 3000 ≤ 10000: go on | 5000 > 3000: stop |
| 5. The change | 10000 − 3000 = 7000 | none |
| 6. The answer | `True` | `False` |

- **The name of the hidden value**: `self` in Python and Rust (written out), `this` in Java, C++, JavaScript and C# (not written in the list of values). In Go the programmer chooses the name.
- **Say what you want, not how.** `ana.withdraw(3000)` leaves the check to the class. `if ana.balance >= 3000: ana.balance -= 3000` moves the rule to the caller, and then there are as many copies of the rule as callers.
- **Answer or error?** Too little money is a normal event, so the method answers `False`. An amount of −50.00 is a mistake in the calling program, so step 3 of [`BY-25`](#by-25) raises an error. An answer can be overlooked, though: a caller who doesn't look at `False` pays out money that was never subtracted. For money, many teams raise an error in both cases.

Sources: [[1]](#r1). The steps are step 2 of [`BY-25`](#by-25), followed by hand.

<a id="co-07"></a>
## `CO-07` Private Fields
<!-- Classes and Objects |  | What "private" stops in seven languages, and what it doesn't -->
The drawer keeps the children away from the cards. In a program, `private` keeps other code away from the fields. How firmly depends on the language. (A **module** or **package** is a group of program files that belong together.)

| Language | You write | Who stops a stranger |
|---|---|---|
| Python | `_balance` | nobody. The underscore is a custom [[1]](#r1) |
| TypeScript | `private balance` | only the check before the program runs. In the running program the field is open [[3]](#r3) |
| JavaScript | `#balance` | the running program itself [[4]](#r4) |
| Java | `private long balance` | the compiler and the running program. Reflection, Java's way to look into classes at run time, still gets in (`setAccessible(true)`), except into a module that isn't open to the caller [[37]](#r37) |
| C++ | `private:` | the compiler. A faulty part of the program can still write to any place in memory |
| Go | `balance`, with a small first letter | the compiler, for code outside the package [[36]](#r36). Inside the package everybody may write |
| Rust | `balance` without `pub` | the compiler, for code outside the module and the modules inside it [[34]](#r34) |

- **A setter for every field is an open drawer.** A setter is a method that only writes a value into a field. `set_balance(-2000)` breaks the rule just as well as `balance = -2000`. Offer what the business does (withdraw, deposit, close), not what the fields are called.
- **Reading can leak too.** A method that returns the internal list of bookings hands out the list itself, and the caller can delete from it. Return a copy, or a view that can't be changed.
- **Private isn't security.** It protects against mistakes of colleagues. It doesn't protect against an attacker whose code runs in the same program.

What to hide, and how to change it later without breaking the callers, is the subject of [Encapsulation](../../four-pillars/encapsulation/README.md).

Sources: [[1]](#r1)[[3]](#r3)[[4]](#r4)[[34]](#r34)[[36]](#r36)[[37]](#r37). The row for C++ is common knowledge.

<a id="cr-08"></a>
## `CR-08` Class Invariants
<!-- Class Responsibility | What belongs into a class | Which rule a class can promise, and which it can't -->
"Never below zero" is the reason why this class exists. If a class has such a rule, every way to change its fields has to go through it. If it has none, it's only a bag of values.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Open: constructor
    Open --> Open: withdraw, deposit
    Open --> Closed: close
    Closed --> [*]
```

*Figure 9: Each arrow is a method, and each one ends in a state that obeys the rule: open with 0 or more, or closed with 0, because `close` pays out the rest. There is no arrow to "below zero", so no caller can get there.*

A closed account has the balance 0. That's why `withdraw` needs no question about closed accounts: every amount above 0 is more than 0, and the normal check refuses it. **A well-chosen rule saves code.** But `deposit` has to ask, because nothing else stops money from flowing into a closed account.

| Ways in | What to do there |
|---|---|
| The constructor | check, and refuse bad values |
| Each method that changes something | check first, change after. If it fails halfway, the old state must still be there |
| Loading from a file or a database | go through the constructor or the same checks, see [`LC-20`](#lc-20) |
| Handing out an inner object | a copy, or something that can't be changed |
| A subclass, so a class that builds on this one | keep the fields private to the base class, so that the subclass has to use the methods too |

**What the class can't promise alone:**

- **Two visitors at once.** Two threads (two parts of a program that run at the same time) both withdraw 30.00 from Ana's account. Both read 10000, both find it enough, both write 7000. 60.00 are paid out, and the card has lost only 30.00. No balance is below zero, and still the cards and the cash box no longer agree. That's a [race condition](../../concurrency-basics/race-conditions-critical-sections/README.md), and the usual cure is a [mutex](../../synchronization-primitives/mutex/README.md), a lock that lets only one thread at a time to the card.
- **Two objects.** "A transfer loses no money" is a rule about two accounts. Neither of them can keep it, so it belongs to something above both, such as a class `Bank` (exercise 2). The cash box of Level 1 is such a rule: it equals the sum of all cards.
- **Two servers.** If two servers have loaded Ana's account, there are two objects for one account. Then the rule has to hold in the database, for example with this command in its language, SQL: `UPDATE accounts SET balance = balance - 3000 WHERE id = 1001 AND balance >= 3000`. It says: subtract 3000 from account 1001, but only if it has at least 3000. The database checks and changes in one step, so nobody gets in between. **Then look at how many accounts it changed** (a database says rows). 1 means paid. 0 means that there was too little money or no such account, and the command raises no error: whoever doesn't look pays out money that was never subtracted. An amount below 0 has to be refused before, or this command adds money.

Sources: [[2]](#r2). The steps are **calc**, step 3 of [`BY-25`](#by-25) runs them.

<a id="cr-09"></a>
## `CR-09` Object Identity
<!-- Class Responsibility |  | Why two accounts with the same values are still two accounts -->
The photocopy of Ana's card says the same, and is another card. So there are two questions, and each language has a sign for each of them.

| Language | The same object? | The same content? |
|---|---|---|
| Python | `a is b` | `a == b`, after the class says how to compare (`__eq__`) |
| Java | `a == b` | `a.equals(b)`, if the class says how |
| JavaScript | `a === b` | no sign for it, compare the fields |
| C++ | `&a == &b`, are the two places in memory the same? | `a == b`, if the class says how |
| Go | `p == q` for two references (Go calls them pointers, because they point to a place in memory) | `*p == *q`, if all fields can be compared |

- **Without a word from you, equal means the same object** in Python, Java and JavaScript. Two accounts with number 1001 are then unequal.
- **Which one does an account need?** An account is a thing with a life: its balance changes and it stays the same account. So two of them are the same if their **numbers** are. An amount of money is a value: 30.00 euros are 30.00 euros, and all fields count.
- **Equality has a partner.** Tables that find an object without searching (Python's `dict`, Java's `HashMap`) calculate its place from its content. Whoever defines what's equal must also define this calculation, so that equal objects get the same place. How: [Object Equality & Hashing](../object-equality-hashing/README.md).
- **Values are best made unchangeable** ([Immutable Objects](../immutable-objects/README.md)). Then nobody can tell a copy from the original, and the whole question disappears.

Sources: [[1]](#r1), Java [[45]](#r45), JavaScript [[40]](#r40), Go [[36]](#r36). The row for C++ is common knowledge. `twin is ana: False` in step 2 is the first row.

<a id="cr-10"></a>
## `CR-10` Classes vs Structs vs Functions
<!-- Class Responsibility |  | When a class is worth it, and when a function is enough -->
Mrs. Lind has a form for accounts. She needs none for "add these two numbers". The C++ Core Guidelines, a collection of advice from the makers of that language, put it in one rule: use a class if there's an invariant, and a struct, a plain bag of fields, if each field can change without the others [[2]](#r2).

| You have | Take | Changes your mind |
|---|---|---|
| Fields with a rule between them: account, date range, open connection | a class with private fields and a few methods | the rule turns out to belong to the database alone |
| Values that only travel together: a point, the settings of a program, a row for a report | a struct, `record`, `@dataclass` | a rule appears, such as "the end isn't before the start" |
| A calculation: the fee for an amount | a function | it needs a price list that changes. Then the list becomes an object |
| A class with one method besides its constructor, and no field that ever changes | probably a function | several versions of it have to be exchanged at run time |
| Ten million small things that are always processed together | arrays of numbers, one per field ([`LC-19`](#lc-19)) | single ones are looked up and changed most of the time |

**The test:** name the rule in one sentence, with the word "never" or "always". "The balance is never below zero" is a class. If no sentence comes to mind, begin with a struct and functions. A struct grows into a class more easily than a class shrinks.

Sources: [[2]](#r2)

<a id="cr-11"></a>
## `CR-11` Object Destruction
<!-- Class Responsibility |  | Who throws the card away, when, and what to do about open files -->
When a child leaves the school, somebody has to throw the card away. In a program an object is thrown away when nobody can reach it any more, and languages differ in who notices and when.

| Who frees the object | Languages | When |
|---|---|---|
| Its owner | C++, Rust | at a known line: the end of the block, or when the owner itself goes [[35]](#r35)[[43]](#r43) |
| A counter in each object. It counts the slips that lead to it | CPython (the usual Python), Swift | right after the last slip is gone, when the counter gets to 0 |
| A garbage collector: a part of the running program that looks from time to time which objects can still be reached | Java, Go, JavaScript, C# | at some later moment, when it runs |

**The counter has a gap.** If two objects hold a slip to each other, each counter stays at 1 even when nobody else knows them. CPython has an extra collector for such circles. In Swift the programmer has to break the circle.

**So don't leave anything important to the end of an object.** Closing a file is important, for example, because what was written may otherwise be lost. Java's own designers write that the collector gives no guarantee that a finalizer, the method that was meant to run at the end, will ever be called [[5]](#r5). A file, a lock or a database connection needs an end that's written in the program: `with` in Python, `try (...)` in Java, `defer` in Go, which runs at the end of the function. In C++ and Rust the end of the block does it, if the object there owns the file.

How collectors find what's unreachable: [Tracing Garbage Collection](../../../languages-compilers/runtime-memory/tracing-garbage-collection/README.md), [Reference Counting](../../../languages-compilers/runtime-memory/reference-counting/README.md).

Sources: [[5]](#r5), Python [[44]](#r44), Rust [[35]](#r35), C++ [[43]](#r43), Go [[36]](#r36), Swift [[41]](#r41)

<a id="cr-12"></a>
## `CR-12` Memory per Object
<!-- Class Responsibility |  | What 21 bytes of account cost as an object in four languages -->
A card is more than its numbers: it has a margin, a printed line on top, and somewhere a note that says where it lies. Objects have all of these too: empty bytes between the fields, a **header** with notes of the language in front of them, and the reference. With ten million objects they can cost more than the data.

![Bars for one account in seven forms. The four fields take 21 bytes in each. The whole takes 21 in arrays, 24 in C++ in a row, 40 as single C++ objects, 36 in Java with compact headers, 44 in Java 26, 136 in Python with slots and 184 as a Python class](./figures/memory.svg)

*Figure 10: The lower part is the account, the upper part is the price of the form. Computed by hand in the table of LC-18, and measured for Java and Python by bench.py and account.py.*

| Form | Bytes per account | Ten million accounts |
|---|---:|---:|
| Four arrays, one per field | 21 | 210 MB |
| C++, objects in a row | 24 | 240 MB |
| Java 27 (short header) | 36 | 360 MB |
| Java 26 (long header) | 44 | 440 MB |
| Python with `__slots__`, a line that fixes the list of fields | 136 | 1,360 MB |
| Python class | 184 | 1,840 MB |

The last row divided by the first: 184 / 21 = 8.8 times the data. For a hundred accounts none of this matters, 18 KB are nothing. For ten million it decides whether they fit into the server.

All rows are **calc**, worked out one by one in [`LC-18`](#lc-18). Where do those bytes come from, and what happens in memory during `ana.withdraw(3000)`? That's the next level.

# Level 3: Under the hood
One withdrawal, instruction by instruction. Then the bytes of the same account in C++, Java and Python, the price of ten million of them, and three days on which the rules of this page decided a lot of money or memory.

**Words of this level.** **Offset**: how many bytes after the start of the object a field begins. **Padding**: empty bytes between fields. **Header**: bytes that the language puts in front of the fields. **Heap**: the part of memory for objects whose end isn't known in advance. **Cycle**: the smallest step of a processor. **Register**: one of the few places inside the processor that hold a number while it's being used. **Cache**: small, fast memory next to the processor that keeps what was used last. **Cache line**: the packet in which it's filled. **Hexadecimal**: two characters per byte, 0 to 9 and a to f, so `2a` is 2 × 16 + 10 = 42.

## Reference machine
| Parameter | Value | Origin |
|---|---|---|
| Account in C++ | `int64_t id, balance; int32_t currency; uint8_t status;` | set |
| Computer, **LAB-MAC** | Apple M1 Max, macOS, 128-byte cache lines, clang with `-O2`, Java 26, Python 3.14.7 | the computer used |
| One cycle of LAB-MAC | 0.41 ns, measured with a chain of additions (it runs in its low-power mode) | the computer used |
| A load from the nearest cache | 4 cycles | typ |
| Java heap | below 32 GB, so a reference takes 4 bytes | set |
| Byte order | the smallest part first (**little endian**), as on nearly all computers today | the computer used |

<a id="ml-13"></a>
## `ML-13` Method Call in Machine Code
<!-- Memory Layout | From the dot to the byte | withdraw in slow motion: eight instructions, and the rule is among them -->
In the school the visit took a minute: Ana says her number, Mrs. Lind takes the card, looks, subtracts, writes. The processor makes the same visit in a few billionths of a second. "Which card?" is a number in a register, and "the second box" is the 8 in the instruction.

```cpp
struct Account {
    int64_t id, balance;        // cents
    int32_t currency;           // ISO 4217 number, 978 is EUR
    uint8_t status;             // 1 open, 2 closed
    bool withdraw(int64_t cents);
};
struct Shuffled { uint8_t status; int64_t id; int32_t currency; int64_t balance; };

bool Account::withdraw(int64_t cents) {
    if (cents <= 0 || cents > balance) return false;
    balance -= cents;
    return true;
}
```

```text
$ python3 layout.py code
   0  cmp x1, #0x1
   4  b.lt to 20
   8  ldr x8, [x0, #0x8]
  12  subs x8, x8, x1
  16  b.ge to 28
  20  mov w0, #0x0
  24  ret
  28  str x8, [x0, #0x8]
  32  mov w0, #0x1
  36  ret
```

The left column is the offset of each instruction in bytes. By the rules for calling functions, the hidden `this` arrives first, in register `x0`, and `cents` second, in `x1` [[6]](#r6).

![Slow motion of a withdrawal. On the left the registers x0, x1 and x8, on the right Ana's object with 1001, 10000 and 978. The balance is loaded, 3000 is subtracted, the result is checked and written back as 7000](./figures/withdraw.svg)

*Figure 11: The object changes in one single instruction, the store. Everything before it is asking. The times count one instruction after the other, with 0.41 ns per cycle.*

| Time | Offset | Instruction | At Mrs. Lind's desk | Cycles |
|---:|---:|---|---|---:|
| 0 ns | | the call: `x0` = Ana's place, `x1` = 3000 | "1001, 30 euros, please" | 0 |
| 0.8 ns | 0, 4 | `cmp`, `b.lt`: is the amount at least 1? | "30 is a real amount" | 2 |
| 2.5 ns | 8 | `ldr x8, [x0, #8]`: load the balance, 10000 | looks at the second box | 4 |
| 2.9 ns | 12 | `subs`: 10000 − 3000 = 7000, and note whether it's below zero | subtracts | 1 |
| 3.3 ns | 16 | `b.ge`: not below zero, go on at 28 | "that's enough" | 1 |
| 3.7 ns | 28 | `str x8, [x0, #8]`: store 7000 | writes on the card | 1 |
| 4.5 ns | 32, 36 | `mov w0, #1`, `ret`: answer yes, go back | "there you are" | 2 |

The method has ten instructions, and Ana's way through it uses eight. By hand: 2 + 4 + 1 + 1 + 1 + 2 = 11 cycles, × 0.41 ns = 4.5 ns (**calc**). That's a model with one instruction after the other. A real processor overlaps them and guesses at the branches. Ben's 5,000 cents take the other way at offset 16, and the store is never reached. That's the drawer of Level 1 in machine code.

- **What's measured**: 6.7 ns per withdrawal, if a thousand accounts lie in the nearest cache and each withdrawal has to wait for the result of the one before. That's more than 4.5 ns, because the loop around it also reads which account is next and then reads the new balance again.
- **The same method takes 143.0 ns** if there are ten million accounts and the next one lies anywhere. Nearly all of it is waiting for the load. So the place of an object matters more than the length of its method.
- **In Python the call takes 66 ns** for one account. Python looks up names and works with number objects, where C++ has an 8 in an instruction.
- **Often there's no call at all.** For a method this short the compiler usually puts the instructions right into the caller ([Inlining](../../../languages-compilers/compiler-optimization/inlining-escape-analysis/README.md)). The benchmark forbids it, so that there's a call to measure. A small method in C++ or Rust is therefore no reason to make a field public.
- **Virtual methods take a detour.** If a subclass may replace `withdraw` (`virtual` in C++), the caller doesn't know at which address the method starts. Each object then begins with a pointer of 8 bytes to its class's table of methods. The call loads this pointer, loads the address from the table and jumps there. Our account grows from 24 to 32 bytes (8 + 21 = 29, rounded up), 80 MB more for ten million. In Java most methods can be replaced, and the class in the header leads to the table. More in [Polymorphism](../../four-pillars/polymorphism/README.md).
- **Two at once**: if two threads both run the load at offset 8 before one of them reaches the store at 28, both store 7000, and one withdrawal is lost. Nothing in these instructions prevents it ([Race Conditions](../../concurrency-basics/race-conditions-critical-sections/README.md)).
- **Java does the same**: in its bytecode the object is local variable 0 of every method that belongs to an object [[7]](#r7).

Sources: [[6]](#r6)[[7]](#r7). Programs: [account.cpp](account.cpp), [bench.cpp](bench.cpp), run by [bench.py](bench.py).

<a id="ml-14"></a>
## `ML-14` Field Alignment & Padding
<!-- Memory Layout |  | Why the same four fields take 24 bytes in one order and 32 in another -->
On a printed form a long number starts at a thick line, and the few squares before it stay empty. In memory a field of 8 bytes starts at a multiple of 8, one of 4 bytes at a multiple of 4. The squares left empty are padding.

![Two layouts in rows of 8 bytes. With the large fields first the account takes 24 bytes and 3 are empty. In the shuffled order it takes 32 bytes, with 7 empty after the status and 4 after the currency](./figures/padding.svg)

*Figure 12: The same 21 bytes. Whoever writes the fields down in the wrong order pays 8 bytes per account, and 80 MB for ten million.*

```text
$ python3 layout.py cpp
Account   id 0, balance 8, currency 16, status 20, size 24
Shuffled  status 0, id 8, currency 16, balance 24, size 32
malloc(24) reserves 32 bytes
before  e9 03 00 00 00 00 00 00  10 27 00 00 00 00 00 00  d2 03 00 00 01
after   e9 03 00 00 00 00 00 00  58 1b 00 00 00 00 00 00  d2 03 00 00 01
```

Read the line `before` in groups of 8 bytes, the smallest part first:

| Bytes | Field | By hand |
|---|---|---|
| `e9 03 00 ...` | id | 0x03e9 = 3 × 256 + 233 = 1001 |
| `10 27 00 ...` | balance | 0x2710 = 39 × 256 + 16 = 10,000 |
| `d2 03 00 00` | currency | 3 × 256 + 210 = 978, the euro |
| `01` | status | open |

After the withdrawal the balance is `58 1b`, so 27 × 256 + 88 = 7,000. **Two of 24 bytes have changed.** The three bytes of padding aren't printed, because C++ doesn't promise what's in them.

- **The rule.** Go to the next multiple of the field's size, put the field there. At the end round the size up to a multiple of the largest field, so that in an array the next object starts correctly too. Shuffled: status 0, id 8 (7 empty), currency 16, balance 24 (4 empty), end 32.
- **Why at all?** A field that lies across the border between two cache lines needs two of them, and only for an aligned field can a program count on "all of it or nothing" when it's written. For others it depends on the processor and on the place.
- **Who sorts for you?** Java and Rust may put the fields in an order of their own: Java's did above in [`ML-15`](#ml-15), and Rust promises no order [[33]](#r33). C++ keeps yours [[42]](#r42), and so do C and today's Go compiler. So there: large ones first.
- **`malloc(24)` gives 32 bytes** on this Mac, and on Linux with glibc too (24 plus 8 bytes for its own notes) [[8]](#r8). One account alone costs 32 bytes, only many in a row cost 24 each.

Sources: [[8]](#r8)[[33]](#r33)[[42]](#r42). The sum is checked by exercise 3.

<a id="ml-15"></a>
## `ML-15` Object Header (Mark Word, Class Pointer)
<!-- Memory Layout |  | What Java writes in front of 21 bytes of fields, bit by bit -->
On top of the printed card stands "School Bank, form 7", so that anybody who finds it knows what it is. A Java object has such a line too. It says which class the object has, and it has room for a lock, an age for the garbage collector, and an identity number.

![Two layouts in rows of 8 bytes. In Java 26 the mark takes 8 bytes, the class 4, then come currency, id, balance and status with 7 empty bytes, 40 in all. With compact headers mark and class share 8 bytes and the object takes 32](./figures/java.svg)

*Figure 13: Java puts the currency into the gap behind the header by itself. The short header saves 4 bytes, and rounding to 8 makes 8 out of them.*

These are the real bytes, 8 per group. The program asks for the identity number (`System.identityHashCode`) and then withdraws 3000.

```text
$ python3 layout.py java
-XX:-UseCompactObjectHeaders
new            0100000000000000 10020401d2030000 e903000000000000 1027000000000000 0100000000000000
hash asked     01b8cbca35000000 10020401d2030000 e903000000000000 1027000000000000 0100000000000000
3000 withdrawn 01b8cbca35000000 10020401d2030000 e903000000000000 581b000000000000 0100000000000000
identity hash  06b95977
bits 11 to 41  06b95977
-XX:+UseCompactObjectHeaders
new            0100000000040401 e903000000000000 1027000000000000 d203000001000000
hash asked     0150fcf2f4070401 e903000000000000 1027000000000000 d203000001000000
3000 withdrawn 0150fcf2f4070401 e903000000000000 581b000000000000 d203000001000000
identity hash  7e9e5f8a
bits 11 to 41  7e9e5f8a
```

1. **`0100000000000000`** is the mark of a new object. The last bits, `01`, mean "not locked", all else is empty.
2. **Asking for the identity number writes it into the header**, in the bits 11 to 41. In front of it, counted from the low end, are 2 bits for the lock, 1 for moving objects, 4 for the age and 4 unused ones [[9]](#r9). The program cuts these bits out, and they are the same number. So `System.identityHashCode` isn't the address, and it stays when the collector moves the object.
3. **`10020401`** is the class, a shortened address of 4 bytes. All accounts have the same here.
4. **`d2030000`** is the currency, directly behind it.
5. **In the compact form** the class sits in the 22 top bits of the same 8 bytes [[9]](#r9). 22 bits can tell 2²² = 4,194,304 classes apart.
6. **The withdrawal changes `1027` to `581b`**, the same two bytes as in C++.

**By hand** (**calc**): 12 + 21 = 33 bytes, rounded up to 40. Compact: 8 + 21 = 29, rounded up to 32. Rounding gives strange prices. A fifth field of 4 bytes costs nothing with the long header (37, still 40) and 8 bytes with the short one (33, so 40).

| Java | Short header |
|---|---|
| 24 | an experiment, two options to turn it on [[10]](#r10) |
| 25 and 26 | a normal feature, `-XX:+UseCompactObjectHeaders` [[11]](#r11) |
| 27 | on from the start [[12]](#r12) |

What it's worth in a large program: in one setting the benchmark SPECjbb2015 needed 22 % less heap and 8 % less processor time, and Amazon has tested it in hundreds of services in production [[11]](#r11). Our account saves 8 of 40 bytes, 20 %. Large objects save less, because the header is a smaller part of them.

**An old idea.** In Smalltalk, a language of the 1970s that consists of objects throughout, everything is one, also a number and a window on the screen. Its implementation, as printed in the book on Smalltalk-80, puts a header of two words in front of each object in the heap: its size and its class [[13]](#r13). A word had 16 bits, so the header took 4 bytes. Only small whole numbers did without one.

![A desk with an upright screen in the format of a page, a keyboard, a mouse and a small set of five keys](./figures/xerox-alto.jpg)

*Figure 14: A Xerox Alto of 1973 in the Computer History Museum. Photo: The wub, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0), [source](https://commons.wikimedia.org/wiki/File:Xerox_Alto_I,_1973,_Computer_History_Museum.jpg). Scaled down.*

On the first machine of this kind Smalltalk was running soon after it was switched on in April 1973, and for many months it was the only software system for it, writes Alan Kay, who led the group [[14]](#r14).

Sources: [[9]](#r9) to [[14]](#r14). Program: [JavaBytes.java](JavaBytes.java), run by [layout.py](layout.py).

<a id="ml-16"></a>
## `ML-16` __dict__ & __slots__
<!-- Memory Layout |  | Where Python keeps the fields, and why a typing mistake can make a fifth one -->
Python's cards have room for notes: anybody may add a box to one card at any time. That's why `ben["balence"] = 3000` in step 1 made a fifth box instead of an error. This freedom needs a dictionary per object, or at least the possibility of one, and that takes memory.

| Part of one object, CPython 3.14 | Class | With `__slots__` |
|---|---:|---:|
| Notes for the garbage collector | 16 | 16 |
| Places for the dictionary and for weak references | 16 | none |
| Header: counter of references, class | 16 | 16 |
| The fields: references to their values | 56 (room for 5, and 16 for bookkeeping) | 32 (4 × 8) |
| **Together** | **104** | **64** |

This is step 4 of [`BY-25`](#by-25), which measures 100,000 accounts, run with Python 3.14:

```text
$ python3 sizes.py
Python 3.14.7
dictionary              184 bytes per card, without its numbers
class                   104 bytes per card, without its numbers
class with __slots__     64 bytes per card, without its numbers
balence: 'Slim' object has no attribute 'balence' and no __dict__ for setting new attributes
```

104 and 64, as by hand. The numbers themselves are extra: a Python integer takes 28 bytes, rounded to 32. The balance isn't in the object at all, only a reference to it.

- **`__slots__ = ("number", "balance", ...)`** means: these boxes and no others. Python then keeps the values at fixed offsets, like C++. `balence` becomes an error.
- **What it costs**: no new fields later, and no weak references unless you list `__weakref__`. A subclass without its own `__slots__` gets a dictionary again [[15]](#r15).
- **Who asks for `__dict__` pays.** In a normal class the dictionary itself is only made when somebody reads `obj.__dict__`. Some libraries that turn objects into JSON do. It costs 64 bytes more per account, for the rest of its life.
- **`sys.getsizeof` doesn't tell the whole story**: for the normal class it says 48, because it leaves out the inline fields.

The process as a whole, measured with a million accounts, with the numbers and the list that holds them:

```text
$ python3 account.py
Python 3.14.7  getsizeof: Slotted 64  int 28
Slotted               140.9 bytes per account
Plain                 189.7 bytes per account
Plain, __dict__ read  254.0 bytes per account
four arrays            21.7 bytes per account
```

By hand: 8 for the place in the list, 2 × 32 for id and balance, and the object. With slots 8 + 64 + 64 = 136, without 8 + 64 + 112 = 184 (104 is rounded up to 112). The measurement is 5 to 6 bytes higher. We can't explain these in detail.

Sources: [[15]](#r15)[[16]](#r16). Sizes: **calc** from [[16]](#r16), checked by [sizes.py](sizes.py). They're different in other versions of Python.

<a id="ol-17"></a>
## `OL-17` this Escape
<!-- Object Lifetime | Before it's finished | How a constructor shows an account with a balance of 0 to the world -->
Suppose Mrs. Lind hands out a new card after she has written the number, and fills in the balance while the child is already reading. That can happen in a program if the constructor gives away `this` before its last line: it registers itself somewhere, starts a thread, or calls a method that a subclass has replaced.

```text
$ python3 layout.py escape
constructor hands out this: id 1001, balance 0
one line later: id 1001, balance 10000
subclass, set after super(): limit 0
subclass, set before super(): limit 5000
```

```java
    public static class Account {
        final long id, balance;
        public Account(long id, long balance) {
            this.id = id;
            report("constructor hands out this");
            this.balance = balance;
        }
        public void report(String how) { audit(how, id, balance); }
    }
    static class Savings extends Account {
        final long limit;
        Savings(long id, long balance, long limit) { super(id, balance); this.limit = limit; }
        @Override public void report(String how) { System.out.println("subclass, set after super(): limit " + limit); }
    }
```

- **Lines 1 and 2**: `balance` is `final`, so it never changes. Yet there are two values to be seen, first 0 and then 10000. The 0 is what Java writes into fresh memory.
- **Line 3**: the constructor of the base class runs first and calls `report`, which the subclass has replaced. The subclass's own field isn't set yet.
- **Line 4**: since Java 25 a constructor may set its own fields before it calls `super(...)` [[17]](#r17). That's the cure for line 3.
- **With threads it gets worse.** Java promises that other threads see `final` fields complete, but only if no reference to the object got out before the constructor ended [[18]](#r18).
- **C++ decides differently**: while the constructor of the base class runs, a virtual call goes to the base class's own version, never to the subclass [[19]](#r19). No garbage value, but also not the method that you may have expected.

**The rule**: a constructor fills in fields. Registering and starting belong in a function that first creates the object and then announces it. `javac -Xlint:this-escape` finds the case for public constructors of public classes. In our test it said nothing about the others.

Sources: [[17]](#r17)[[18]](#r18)[[19]](#r19). Program: [Escape.java](Escape.java).

<a id="lc-18"></a>
## `LC-18` Small-Object Overhead
<!-- Large Codebases | Ten million cards | Every byte of an account in ten forms, and what it adds up to -->
A header of 12 bytes is nothing on a photo of 4 MB. On an account of 21 bytes it's more than half. So small objects in large numbers are where layout pays.

| Form | One account (**calc**) | 10 million |
|---|---|---:|
| Arrays, one per field | 8 + 8 + 4 + 1 = 21 | 210 MB |
| C++ `vector<Account>`, Go `[]Account` | 21 + 3 padding = 24 | 240 MB |
| Go `[]*Account` | reference 8 + 24 = 32 (24 is one of Go's block sizes [[20]](#r20)) | 320 MB |
| Java 27 | reference 4 + (8 + 21, rounded to 32) = 36 | 360 MB |
| C++ `vector<unique_ptr<Account>>` | reference 8 + block 32 = 40 | 400 MB |
| Java 26 | reference 4 + (12 + 21, rounded to 40) = 44 | 440 MB |
| Python with `__slots__` | reference 8 + object 64 + two integers 64 = 136 | 1,360 MB |
| Python class | reference 8 + object 112 + two integers 64 = 184 | 1,840 MB |
| Python class, `__dict__` read once | 184 + 64 = 248 | 2,480 MB |

The two Java rows are measured. The program of [`LC-19`](#lc-19) makes ten million accounts: 440.0 MB and 360.0 MB, as by hand. Go didn't run here.

- **Formula**: bytes per object = reference + round up(header + fields + padding). In Java round to 8, in C++ to the largest field.
- **More than memory**: a garbage collector has to follow ten million references. In four arrays of numbers there's nothing to follow.
- **Before you change the layout**, look whether the objects have to be there at all. A report over ten million accounts can read them one after the other, or let the database add them up.

Sources: [[8]](#r8)[[16]](#r16)[[20]](#r20)

<a id="lc-19"></a>
## `LC-19` Array of Structs vs Struct of Arrays
<!-- Large Codebases |  | Adding up ten million balances in four layouts, and when arrays of fields lose -->
On the last day of the year Mrs. Lind needs the sum of all balances. With the cards in a drawer she takes out each one and looks at the second box. If she also kept a list with nothing but balances, she'd run her finger down one column.

![Time per account against the number of accounts, from a thousand to ten million. Balances only stays below 0.2 ns, objects in a row near 0.4, pointers in order below 1, shuffled pointers climb to more than 4 ns](./figures/sum.svg)

*Figure 15: Small amounts of data are fast in every form. Large ones are fast only if they lie next to each other. Measured by bench.py on LAB-MAC, median of 7 rounds.*

```text
$ python3 bench.py
accounts   balances only   objects in a row   pointers, in order   pointers, shuffled
    1000       0.09 ns            0.27 ns              0.25 ns              0.25 ns
   10000       0.10 ns            0.37 ns              0.52 ns              0.77 ns
  100000       0.12 ns            0.37 ns              0.53 ns              0.92 ns
 1000000       0.13 ns            0.42 ns              0.73 ns              2.10 ns
10000000       0.14 ns            0.42 ns              0.78 ns              4.59 ns
one cycle 0.41 ns
one withdraw, each waits for the one before
    1000 accounts     6.7 ns
10000000 accounts   143.0 ns
  Python, one account    66 ns
Java 26, -XX:-UseCompactObjectHeaders
id 16  balance 24  currency 12  status 32
array 40,000,136 B, objects 399,991,816 B = 40.00 B each, total 440.0 MB
Java 26, -XX:+UseCompactObjectHeaders
id 8  balance 16  currency 24  status 28
array 40,000,136 B, objects 319,991,880 B = 32.00 B each, total 360.0 MB
```

**Why, by hand** (**calc**, for ten million accounts):

| Layout | Bytes that have to be fetched per balance | Balances per cache line of 128 bytes |
|---|---:|---:|
| Balances only | 8 | 16 |
| Objects in a row | 24 | 5.3 |
| Single objects | 32, and 8 for the pointer | 4 if they lie in order, about 1 if shuffled |

24 / 8 = 3, and the measured times of the first two columns are about 3 to 1. From the first to the last column it's about 33 to 1, and only the order of the pointers separates the last two. **"In order" is the state after the start of a program.** After a day of opening and closing accounts the heap looks more like the last column.

The shuffled sum is still far quicker than the 143.0 ns of a single withdrawal in [`ML-13`](#ml-13). There each address had to wait for the balance before. Here all addresses are known, so the processor fetches many accounts at the same time.

**When arrays of fields lose:**

- **Whole accounts, one at a time.** To show Ana's account you now go to four places instead of one.
- **Nobody guards the rule.** `balances[17] -= 3000` is the table with the open cards. So put the arrays into one class (`Accounts`) with `withdraw(index, cents)`. Then the rule lives in one place again, and only the layout has changed.
- **Closing an account** leaves a hole or moves another one into it, and every index that somebody noted down is wrong.

Databases make the same choice for whole tables: rows or columns. How cache lines work: [Cache Lines & False Sharing](../../../hardware-silicon/memory-hierarchy/cache-lines-false-sharing/README.md).

Sources: measured by [bench.cpp](bench.cpp), which ran alone. Right before it other programs used 27 % of the computer. Earlier runs gave the same picture.

<a id="lc-20"></a>
## `LC-20` Object Serialization
<!-- Large Codebases |  | What's lost when a card becomes a text and comes back -->
To send Ana's card to another school, somebody reads it out on the telephone. The words arrive, but not the card, and nobody at the other end knows Mrs. Lind's rules. Turning an object into bytes for a file or a network is called **serialization**. This is Ana's account as JSON, a common text format:

```json
{"version": 1, "number": 1001, "cents": 7000, "currency": "EUR"}
```

| What gets lost | What happens then | What helps |
|---|---|---|
| The rule | the text can say −2000, and a loader that fills the fields directly believes it | load through the constructor (exercise 4) |
| Identity | an account that two customers share comes back as two accounts | send the number, and join them again when loading |
| The class | the text doesn't say which version of the form it was | a version field, and a decision for old ones |
| Exact numbers | JavaScript reads the number 9007199254740993 as ...992, because it stores numbers exactly only up to 2⁵³ − 1 [[21]](#r21) | send long numbers as text |
| Fields added later | the old program doesn't know them, and may throw them away when it saves | keep unknown fields, or refuse the newer version |

- **Never send the raw 24 bytes.** They're quick to write, but they have the byte order, the padding and the field order of one compiler. And the padding can hold old memory that was never meant to leave the program.
- **Don't serialize the class itself.** If the file format is the list of private fields, every renamed field breaks old files. A small function `save` that picks the names, as in exercise 4, keeps the two apart.
- **Never load objects from strangers with a format that can create any class**, such as Python's `pickle` or Java's own serialization. With `pickle`, loading can mean running code that the sender chose. The documentation of both warns against data that you don't trust [[38]](#r38)[[39]](#r39).

Sources: [[21]](#r21)[[38]](#r38)[[39]](#r39). The number was tried with Node 26.14.

<a id="lc-21"></a>
## `LC-21` God Class
<!-- Large Codebases |  | How a class gets to 34,515 lines, and how to take one apart -->
Imagine Mrs. Lind's form after ten years: address, shoe size, lunch, library books, "because the card is there anyway". Everybody needs the card, everybody waits for it, and nobody dares to print a new one.

| `View.java`, the base class of everything visible on Android | Lines (**calc**, counted in the source) |
|---|---:|
| Android 1.6 | 8,753 [[22]](#r22) |
| Android 4.4 | 19,534 [[31]](#r31) |
| Android 10 | 29,241 [[32]](#r32) |
| Android 16 | 34,515 [[23]](#r23) |

That's 3.9 times as many. It isn't proof of bad work: a base class that millions of apps build on can hardly lose a method again. That's exactly the lesson. **What gets into a central class stays there.**

**How to see the seams**: write down which method uses which fields.

| Method | balance, status | street, city | language, layout |
|---|:---:|:---:|:---:|
| withdraw, deposit, close | x | | |
| move, address label | | x | |
| monthly statement | reads | reads | x |

The groups that don't touch each other are separate classes: `Account`, `Address`, `Statement`. The rule "never below zero" needs only the first column.

1. Make the new class with its fields and methods.
2. The old class keeps one object of it, and its old methods only pass the call on. All callers still work.
3. Move the callers, a few at a time.
4. Delete the old methods, when nobody calls them any more.

**When not to**: if two halves have to change together for one rule, they are one class, however long it is. And twenty classes of ten lines, each passing the call to the next, are as hard to read as one of a thousand ([Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md), [Single Responsibility](../../solid/single-responsibility/README.md)).

Sources: [[22]](#r22)[[23]](#r23)[[31]](#r31)[[32]](#r32). The table with account, address and statement is **set**.

<a id="rc-22"></a>
## `RC-22` GitHub Mass Assignment, 2012
<!-- Real Cases | Three days | How a form field gave a stranger the right to write into Ruby on Rails -->
**What people saw.** On Sunday, March 4, 2012, a GitHub user added their own public key to the organization `rails`. A public key is what GitHub uses to recognize who may write. Then they pushed a new file into the project, to demonstrate the weakness [[24]](#r24).

| Pacific Time | Event |
|---|---|
| two days before | the same user reports another weakness to GitHub, and it's fixed together with them [[25]](#r25) |
| 8:49 | the user takes the form for updating public keys to put their key into `rails` [[24]](#r24) |
| when it was noticed | GitHub removes the key and suspends the user. The time isn't public |
| 9:53 | the fix is live, 64 minutes after the attack. The search for further damage begins |
| later | three accounts were affected: `rails`, and two that look like tests. The user's account is reopened, because no bad intent was found [[24]](#r24)[[25]](#r25) |

**What happened inside.** GitHub names the cause: incoming form parameters weren't checked properly, "a problem known as the mass-assignment vulnerability" [[24]](#r24). The web framework could take all fields of a form and write them into the object with the same names. That's convenient, since nobody has to write `key.title = form.title` ten times. But the sender decides which fields the form has. GitHub didn't publish the request. This is how such a one works, with invented names:

```python
# Mass assignment: a form writes every field that it names. The names are invented, GitHub didn't publish the request.
from urllib.parse import parse_qsl

class PublicKey:
    def __init__(self, user_id):
        self.user_id, self.title, self.key = user_id, "", ""

def update_all(record, form):
    for name, value in form.items():
        setattr(record, name, value)            # whatever the form says

def update_allowed(record, form):
    for name in ("title", "key"):               # the fields that a user may change
        if name in form:
            setattr(record, name, form[name])

body = "title=laptop&key=ssh-rsa+AAAAB3Nza&user_id=4223"
for update in (update_all, update_allowed):
    record = PublicKey(user_id="1001")
    update(record, dict(parse_qsl(body)))
    print(f"{update.__name__:15} the key now belongs to user {record.user_id}")
```

```text
$ python3 mass.py
update_all      the key now belongs to user 4223
update_allowed  the key now belongs to user 1001
```

**The line that decides** is `setattr(record, name, value)`: every field is open to everybody who can send a form. The cure is a list of the fields that this form may change.

**What was changed.** GitHub fixed the form and began to search all of its code for the same mistake [[24]](#r24). Rails already had such a list then, `attr_accessible`, but each class had to ask for it, or the whole project had to be switched to it [[26]](#r26). Today a Rails program can't use form fields this way until it has explicitly permitted them [[27]](#r27). The safe way became the normal one.

*In the school*: the slip for a new balance had a line "belongs to" that no one had asked for, and the helper copied every line of it onto the card.

<a id="rc-23"></a>
## `RC-23` Parity Wallet Library, 2017
<!-- Real Cases |  | An object that was never initialized, and 513,774 ether that nobody could move -->
**What people saw.** On November 6, 2017, 587 wallets of the software Parity stopped working. They held 513,774.16 ether, the currency of the network Ethereum [[28]](#r28). That's 875 ether per wallet on average (**calc**). The balances could still be read. Nobody could pay anything out.

**The parts.** Ethereum runs small programs, called contracts, that everybody can call. Parity had split its wallet as this page splits class and object: each wallet was a small contract with its own data, and the methods lay in one shared **library contract** that existed once.

```mermaid
sequenceDiagram
    participant S as A stranger
    participant L as Library<br/>(methods, once)
    participant W as 587 wallets<br/>(data)
    W->>L: pay out
    L-->>W: works
    Note over L: owner: never set
    S->>L: initWallet(owner = me)
    L-->>S: done
    S->>L: kill
    Note over L: deleted
    W-xL: pay out
    Note over W: money is there,<br/>methods are gone
```

*Figure 16: The library was meant to hold methods only. But it was also an object with an owner field of its own, and nobody had filled it in.*

| Date | Event |
|---|---|
| July 19 | First attack: the functions that set up a new wallet could be called at any time and by anybody, not only during creation. The owner could be replaced. 3 of 596 vulnerable wallets are robbed [[29]](#r29) |
| July 20 | A corrected library is put into the network. It works like a wallet and would need to be initialized itself. That isn't done |
| August | A contributor recommends calling `initWallet` when the library is created. It's taken for a convenience. The code is changed, but it's to go live with a regular update later |
| November 6 | A user calls `initWallet` on the library, becomes its owner and then calls the function that deletes it. The report gives 14:33:47 UTC in its summary and 15:25:21 UTC in its account of the day, and doesn't explain the difference |
| November 15 | The report appears [[28]](#r28) |

**The cause** is a constructor that was an ordinary method. An object existed for more than three months in a state between "created" and "valid", and the first person to call the missing step owned it. The report names two things that would have prevented it: no function for deleting, or an initialized library [[28]](#r28).

**What was changed.** Parity announced that it would remove the button for new wallets of this kind, order another security audit and work out a checklist for putting contracts into the network. For the blocked money it pointed to proposals for changing Ethereum itself, without a date [[28]](#r28).

**The rules that would have helped**: [`CO-05`](#co-05), no half-finished objects, and [`CR-08`](#cr-08), every way in has to check.

*In the school*: the sheet with the rules hung on the wall, with an empty line "responsible teacher". A stranger wrote their own name on it, took the sheet down and burned it. All cards still show their balances, and nobody may pay out.

<a id="rc-24"></a>
## `RC-24` Oyster.com Image Cache, 2013
<!-- Real Cases |  | One line of Python that freed 2 GB in each of four processes -->
**What people saw.** The hotel site Oyster.com kept its content in the memory of its web servers. Four processes per server took 6 GB each [[30]](#r30).

**What happened inside.** Each process held about a million objects of a class `Image`, with an id, a caption and an address. Every one of them had a dictionary of its own for these fields.

**The line**: `__slots__ = ['id', 'caption', 'url']`. After it, each process needed over 2 GB less. The title of the report says 9 GB for all four, so 2.25 GB per process.

| | Oyster, 2013 | This page, Python 3.14 |
|---|---:|---:|
| Objects | about 1 million | 1 million |
| Saved by `__slots__` | 2.25 GB | 189.7 − 140.9 = 48.8 bytes × 1 million = 49 MB |
| Per object (**calc**) | about 2,250 bytes | 49 bytes |

**The two don't fit together, and that's the interesting part.** The report shows only the beginning of the class: the constructor also calls a method `_setup()`, whose content isn't public. A dictionary with three entries alone doesn't take 2,250 bytes. So part of the saving has a reason that the report doesn't give. What's certain is that today's Python has made the normal class much cheaper, because it keeps the fields inside the object as long as nobody asks for the dictionary ([`ML-16`](#ml-16)). Whoever repeats the trick should measure first.

The author warns against using it everywhere: it doesn't help the maintenance of the code, and pays only with thousands of objects [[30]](#r30).

*In the school*: every card came with an empty notebook for remarks. Without the notebooks the drawer was more than a third lighter (2.25 of 6 GB = 38 %).

# Build your own
The school bank in five programs. You need Python 3.9 or later and nothing else. Save each program under the name in the line that starts it (`step1.py`, `step2.py` and so on), all in one folder, because later ones use earlier ones. The first is a card without any protection, and the last is a card without any class.

<a id="by-25"></a>
## `BY-25` School Bank in Five Steps
<!-- Build Your Own | From the card to the bytes | A dictionary, a class, a rule, 100,000 cards, and the class by hand -->
**Step 1: the cards on the table.** Type this into `step1.py` and run it.

```python
# Step 1: a card is a dictionary, and everybody may write on it.
ana = {"number": 1001, "balance": 10000, "currency": "EUR", "open": True}    # money in cents
ben = {"number": 1002, "balance": 3000, "currency": "EUR", "open": True}

def withdraw(card, cents):
    if cents > card["balance"]:
        return False
    card["balance"] -= cents
    return True

print("Ana takes 30.00:", withdraw(ana, 3000), "-> balance", ana["balance"])
print("Ben takes 50.00:", withdraw(ben, 5000), "-> balance", ben["balance"])
ben["balance"] -= 5000                 # somebody writes on the card without asking
print("Ben by hand:    ", ben["balance"])
ben["balence"] = 3000                  # a typing mistake becomes a fifth box
print("Boxes on Ben's card:", len(ben), "- balance still", ben["balance"])
```

```text
$ python3 step1.py
Ana takes 30.00: True -> balance 7000
Ben takes 50.00: False -> balance 3000
Ben by hand:     -2000
Boxes on Ben's card: 5 - balance still -2000
```

The function `withdraw` knows the rule and refuses Ben's 50 euros. The line `ben["balance"] -= 5000` doesn't know it. And the wrong word `balence` isn't an error, it's a new box.

**Step 2: the form.** This is the program of [`CO-04`](#co-04), whole and with its output. Copy it from there into `step2.py`, because step 4 uses it. New: every account has the same boxes, and `withdraw` belongs to them. The rule can still be avoided: `ben.balance = -2000` works.

**Step 3: the rule moves in.** The fields get an underscore. `balance` can be read, but no longer written, and constructor and methods check.

```python
# Step 3: the rule moves in. No method leaves a card that breaks it.
class Account:
    def __init__(self, number, balance, currency="EUR"):
        if balance < 0:
            raise ValueError("a new account can't start below zero")
        self._number, self._balance = number, balance
        self._currency, self._open = currency, True

    @property
    def balance(self):                 # reading is allowed, writing isn't
        return self._balance

    def withdraw(self, cents):
        if cents <= 0:
            raise ValueError("an amount is above zero")
        if cents > self._balance:
            return False
        self._balance -= cents
        return True

    def close(self):                   # pays out the rest, so closed means zero
        rest, self._balance, self._open = self._balance, 0, False
        return rest

def attempt(words, action):
    try:
        print(f"{words:28}", action())
    except (ValueError, AttributeError) as error:
        print(f"{words:28}", type(error).__name__)

if __name__ == "__main__":
    ben = Account(1002, 3000)
    attempt("withdraw 50.00", lambda: ben.withdraw(5000))
    attempt("withdraw -50.00", lambda: ben.withdraw(-5000))
    attempt("ben.balance = -2000", lambda: setattr(ben, "balance", -2000))
    attempt("new account with -20.00", lambda: Account(1003, -2000))
    attempt("close pays out", ben.close)
    attempt("withdraw 0.01 after closing", lambda: ben.withdraw(1))
    print("balance at the end          ", ben.balance)
```

```text
$ python3 step3.py
withdraw 50.00               False
withdraw -50.00              ValueError
ben.balance = -2000          AttributeError
new account with -20.00      ValueError
close pays out               3000
withdraw 0.01 after closing  False
balance at the end           0
```

The last lines show the rule "closed means zero" at work: `withdraw` never asks whether the account is open, and still refuses.

**Step 4: 100,000 cards.** How much does each form of the card weigh?

```python
# Step 4: 100,000 cards. What does one weigh?
import sys, tracemalloc
from step2 import Account

class Slim:                            # __slots__: these boxes and no others
    __slots__ = ("number", "balance", "currency", "open")
    __init__ = Account.__init__
    withdraw = Account.withdraw

def as_dict(number, balance):
    return {"number": number, "balance": balance, "currency": "EUR", "open": True}

def bytes_each(make, n=100_000):
    numbers = list(range(1000, 1000 + n))      # exist before, so they aren't counted
    cards = [None] * n
    tracemalloc.start()
    for i in range(n):
        cards[i] = make(numbers[i], 10000)
    size = tracemalloc.get_traced_memory()[0] / n
    tracemalloc.stop()
    return size

print("Python", sys.version.split()[0])
for name, make in ("dictionary", as_dict), ("class", Account), ("class with __slots__", Slim):
    print(f"{name:22}{bytes_each(make):5.0f} bytes per card, without its numbers")
try:
    Slim(1002, 3000).balence = 1
except AttributeError as error:
    print("balence:", error)
```

```text
$ python3 step4.py
Python 3.9.6
dictionary              232 bytes per card, without its numbers
class                   152 bytes per card, without its numbers
class with __slots__     64 bytes per card, without its numbers
balence: 'Slim' object has no attribute 'balence'
```

This output comes from Python 3.9, the oldest version that these programs support. With 3.14 the class takes 104 bytes instead of 152 ([`ML-16`](#ml-16)): newer versions keep the fields inside the object. Your numbers depend on your version, their order doesn't. The last line is the typing mistake of step 1, now caught.

**Step 5: a card without a class.** Now you do what the compiler does: choose offsets, reserve bytes, and hand `this` to the function yourself. The text `<qqiB` tells Python how to write four numbers as bytes: `<` smallest part first, `q` 8 bytes, `q` 8 bytes, `i` 4 bytes, `B` 1 byte.

```python
# Step 5: a card without any class. Only bytes, places and one function.
import struct
NUMBER, BALANCE, CURRENCY, STATUS, SIZE = 0, 8, 16, 20, 24     # places inside a card
memory = bytearray(3 * SIZE)           # a drawer for three cards, all bytes zero

def new(this, number, balance):        # the constructor. 978 is the euro, 1 means open
    struct.pack_into("<qqiB", memory, this, number, balance, 978, 1)

def withdraw(this, cents):             # the method. "this" says where the card starts
    balance, = struct.unpack_from("<q", memory, this + BALANCE)          # load
    if cents <= 0 or cents > balance:                                    # compare
        return False
    struct.pack_into("<q", memory, this + BALANCE, balance - cents)      # store
    return True

def show(words, this):
    print(f"{words:10}", memory[this:this + SIZE].hex(" ", -8))

if __name__ == "__main__":
    ana, ben = 0 * SIZE, 1 * SIZE      # an object is known by its place
    new(ana, 1001, 10000)
    new(ben, 1002, 3000)
    show("Ana", ana)
    print("withdraw(ana, 3000):", withdraw(ana, 3000))
    show("Ana", ana)
    show("Ben", ben)
    print("withdraw(ben, 5000):", withdraw(ben, 5000))
```

```text
$ python3 step5.py
Ana        e903000000000000 1027000000000000 d203000001000000
withdraw(ana, 3000): True
Ana        e903000000000000 581b000000000000 d203000001000000
Ben        ea03000000000000 b80b000000000000 d203000001000000
withdraw(ben, 5000): False
```

Compare the first line with the bytes that C++ printed in [`ML-14`](#ml-14): `e903`, `1027`, `d203`, `01`. They're the same. **An object is bytes at agreed places, and a method is a function that knows these places.** Everything else on this page is protection and comfort.

<a id="by-26"></a>
## `BY-26` Three Ways Around the Rule
<!-- Build Your Own |  | Break your own bank: past the method, eight bytes too far, one box for all -->
Now break it. Save this as `break_it.py`. Before you read the output, write down what you expect.

```python
# Break it: three ways around the rule.
import step3, step5

print("1. Past the method")
ben = step3.Account(1002, 3000)
ben._balance -= 5000                   # the underline says "don't", and Python lets you
print("   Ben's balance:", ben.balance)

print("2. The wrong place: eight bytes too far")
step5.new(24, 1001, 10000)
step5.new(48, 1002, 3000)
print("   withdraw(24 + 16, 500):", step5.withdraw(24 + 16, 500))
print("   Ben's number is now", int.from_bytes(step5.memory[48:56], "little"))

print("3. One box for the whole form")
class Card:
    entries = []                       # belongs to the class, not to a card
    def note(self, words):
        self.entries.append(words)
a, b = Card(), Card()
a.note("Ana: -30.00")
print("   Ben's entries:", b.entries)
```

```text
$ python3 break_it.py
1. Past the method
   Ben's balance: -2000
2. The wrong place: eight bytes too far
   withdraw(24 + 16, 500): True
   Ben's number is now 502
3. One box for the whole form
   Ben's entries: ['Ana: -30.00']
```

1. **Past the method.** The underscore only asks. Whoever ignores it does so on purpose, and it's easy to find in a review. In step 1 it looked like any other line.
2. **The wrong place.** 24 + 16 isn't the start of a card. `withdraw` doesn't notice: it goes 8 bytes further, finds Ben's number 1002, takes it for a balance, and "pays out" 500 of it. Java and Python check every reference, so that this can't happen there. In C and C++ it's a real class of errors.
3. **One box for all.** `entries = []` stands in the class, so it was made once. Ana's booking shows up at Ben's. The cure: `self.entries = []` in the constructor.

<a id="by-27"></a>
## `BY-27` Exercises
<!-- Build Your Own |  | Four tasks from a deposit to a file, with complete answers -->
**1. Deposits (easy).** Add `deposit`, and a limit of 1,000.00 per account. Which ways in have to know the limit?

<details>
<summary>Answer</summary>

Two: the new method and the constructor. A closed account has to refuse too, because here no other rule does it.

```python
# Exercise 1: a deposit, with a limit that also holds for new accounts.
import step3

class Account(step3.Account):
    LIMIT = 100_000                    # 1,000.00, one value for all accounts

    def __init__(self, number, balance, currency="EUR"):
        if balance > self.LIMIT:
            raise ValueError("a school account holds at most 1,000.00")
        super().__init__(number, balance, currency)

    def deposit(self, cents):
        if cents <= 0:
            raise ValueError("an amount is above zero")
        if not self._open or self._balance + cents > self.LIMIT:
            return False
        self._balance += cents
        return True

if __name__ == "__main__":
    ana = Account(1001, 10000)
    print("deposit 900.00:", ana.deposit(90000), ana.balance)
    print("one cent more: ", ana.deposit(1), ana.balance)
    ana.close()
    print("after closing: ", ana.deposit(500), ana.balance)
```

```text
$ python3 ex1.py
deposit 900.00: True 100000
one cent more:  False 100000
after closing:  False 0
```

</details>

**2. Transfers (medium).** Ana sends Ben 30.00. No money may get lost, even if the target refuses. Who owns this rule?

<details>
<summary>Answer</summary>

A class above both accounts. If the deposit fails, the money goes back. The last number of each line is the sum of all accounts. It's 13000 until a third account with 99000 is opened, and no transfer changes it.

```python
# Exercise 2: money moves between two accounts, and none gets lost.
from ex1 import Account

class Bank:
    def __init__(self):
        self._accounts = {}

    def open(self, number, cents):
        if number in self._accounts:
            raise ValueError("this number is taken")
        self._accounts[number] = Account(number, cents)

    def transfer(self, source, target, cents):
        if source == target:
            return False
        a, b = self._accounts[source], self._accounts[target]
        if not a.withdraw(cents):
            return False
        if b.deposit(cents):
            return True
        a.deposit(cents)               # the target refused, so the money goes back
        return False

    def total(self):
        return sum(a.balance for a in self._accounts.values())

bank = Bank()
bank.open(1001, 10000)
bank.open(1002, 3000)
print("before:", bank.total())
print("Ana to Ben, 30.00: ", bank.transfer(1001, 1002, 3000), bank.total())
print("Ana to Ben, 300.00:", bank.transfer(1001, 1002, 30000), bank.total())
bank.open(1003, 99000)
print("Ana to Cleo, 20.00:", bank.transfer(1001, 1003, 2000), bank.total())
```

```text
$ python3 ex2.py
before: 13000
Ana to Ben, 30.00:  True 13000
Ana to Ben, 300.00: False 13000
Ana to Cleo, 20.00: False 112000
```

The program may not crash between `withdraw` and `deposit`, and no second thread may look in between. In a real bank both changes are one transaction of the database.

</details>

**3. Offsets (medium).** Write a function that gets the sizes of the fields and says where each one starts and how large the object is. Check it with [`ML-14`](#ml-14). What does another field of 4 bytes cost?

<details>
<summary>Answer</summary>

`-place % size` is the distance to the next multiple. The fifth field doesn't fit into the 3 empty bytes, so the object grows from 24 to 32.

```python
# Exercise 3: where do the fields go, and how large is the object?
def layout(*sizes):
    place, places = 0, []
    for size in sizes:
        place += -place % size         # skip to the next multiple of the field's size
        places.append(place)
        place += size
    widest = max(sizes)
    return places, place + -place % widest

for name, sizes in ("id, balance, currency, status", (8, 8, 4, 1)), ("status, id, currency, balance", (1, 8, 4, 8)), ("the first, and a limit of 4 ", (8, 8, 4, 1, 4)):
    places, size = layout(*sizes)
    print(f"{name:30} at {places}, size {size}, empty {size - sum(sizes)}")
```

```text
$ python3 ex3.py
id, balance, currency, status  at [0, 8, 16, 20], size 24, empty 3
status, id, currency, balance  at [0, 8, 16, 24], size 32, empty 11
the first, and a limit of 4    at [0, 8, 16, 20, 24], size 32, empty 7
```

</details>

**4. Save and load (harder).** Write an account as JSON and read it back. Then somebody changes the file to −20.00. What must happen?

<details>
<summary>Answer</summary>

Loading goes through the constructor, so the changed file is refused. The object that comes back is equal in content, and another object.

```python
# Exercise 4: a card goes into a file and comes back through the front door.
import json
from step3 import Account

def save(account):
    return json.dumps({"version": 1, "number": account._number, "cents": account.balance, "currency": account._currency})

def load(text):
    data = json.loads(text)
    if data["version"] != 1:
        raise ValueError("unknown version")
    return Account(data["number"], data["cents"], data["currency"])     # the constructor checks

ana = Account(1001, 7000)
text = save(ana)
print(text)
back = load(text)
print("same balance:", back.balance == ana.balance, "| same object:", back is ana)
try:
    load(text.replace("7000", "-2000"))
except ValueError as error:
    print("changed file:", error)
```

```text
$ python3 ex4.py
{"version": 1, "number": 1001, "cents": 7000, "currency": "EUR"}
same balance: True | same object: False
changed file: a new account can't start below zero
```

One rule still gets lost: a closed account would come back as an open one with 0. The format needs a field for it, and `load` has to call `close`.

</details>

More programs next to this page: `layout.py` prints the bytes and the machine code (`cpp`, `code`, `java`, `escape`), `bench.py` measures the layouts, `account.py` the memory of Python, `mass.py` is the form of [`RC-22`](#rc-22).

# Reference
What people get wrong, every term, and the source of every number.

<a id="rf-28"></a>
## `RF-28` Common Mistakes
<!-- Reference | Look it up | What people believe about classes, and what's true -->
| What people say | What's true |
|---|---|
| "A class needs a getter and a setter for each field" | Then every field is public, with more typing. Offer actions that keep the rule |
| "Each object contains its methods" | The methods exist once, in the class. The object holds its fields and, in most languages, a note of its class |
| "`b = a` makes a copy" | In Python, Java and JavaScript it makes a second name for the same object |
| "Private keeps secrets safe" | It keeps colleagues from making mistakes. An attacker inside the program can read the memory |
| "If each method checks, the rule holds" | Only for one thread at a time, and only for rules about one object |
| "The object is as large as its fields" | 21 bytes of fields are 40 bytes in Java 26, and 104 plus the numbers in Python |
| "The destructor will close the file" | In C++ and Rust yes. In Java nobody promises that a finalizer ever runs |
| "Everything belongs in a class" | A calculation without memory is a function |
| "More classes are better design" | A class is worth it if it keeps a rule or hides something hard |

<a id="rf-29"></a>
## `RF-29` Glossary
<!-- Reference |  | Every term with its picture from the school -->
| Term | Meaning | In the school |
|---|---|---|
| Class | the description of fields and methods | the printed form with the rules |
| Object, instance | one piece of memory made from a class | a filled-in card |
| Field, attribute | a value in the object | a box |
| Method | a function that gets the object as its first value | what Mrs. Lind does when somebody asks |
| `self`, `this` | the object that's meant | "number 1001" |
| Constructor | gives a new object its first valid values | filling in a new card |
| Reference | says where an object is | the slip "drawer, first card" |
| Identity | being the same object, not just an equal one | the card, not its photocopy |
| Invariant | true before and after every method | never below zero |
| Offset | distance of a field from the start of the object | "the second box" |
| Padding | empty bytes in front of a field | empty squares before a long number |
| Header | what the language writes in front of the fields | "School Bank, form 7" |
| Mark word | the part of Java's header with lock, age and identity number | the corner for stamps |
| Serialization | turning an object into bytes for a file or a network | reading the card out on the telephone |
| Mass assignment | writing all fields of a form into an object without a list of allowed ones | copying every line of a slip onto the card |
| God class | a class that collects everybody's fields | the form with shoe size and lunch |

<a id="rf-30"></a>
## `RF-30` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Python 3.14, Tutorial, chapter 9, Classes [link](https://docs.python.org/3.14/tutorial/classes.html) | `read` |
| <a id="r2"></a>2 | C++ Core Guidelines, C.2 and C.40 to C.42 [link](https://raw.githubusercontent.com/isocpp/CppCoreGuidelines/5baf9fe252d034e8363217efc6e12c2215f2a442/CppCoreGuidelines.md) | `read` |
| <a id="r3"></a>3 | TypeScript Handbook, Classes [link](https://www.typescriptlang.org/docs/handbook/2/classes.html) | `read` |
| <a id="r4"></a>4 | MDN, Private elements [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Classes/Private_elements) | `read` |
| <a id="r5"></a>5 | JEP 421, Deprecate Finalization for Removal [link](https://openjdk.org/jeps/421) | `read` |
| <a id="r6"></a>6 | Itanium C++ ABI, 3.1.2.1 [link](https://itanium-cxx-abi.github.io/cxx-abi/abi.html) | `read` |
| <a id="r7"></a>7 | Java Virtual Machine Specification, Java 26, 2.6.1 [link](https://docs.oracle.com/javase/specs/jvms/se26/html/jvms-2.html) | `read` |
| <a id="r8"></a>8 | glibc 2.41, malloc.c [link](https://raw.githubusercontent.com/bminor/glibc/glibc-2.41/malloc/malloc.c) | `read` |
| <a id="r9"></a>9 | OpenJDK 26, markWord.hpp [link](https://raw.githubusercontent.com/openjdk/jdk/jdk-26-ga/src/hotspot/share/oops/markWord.hpp) | `read` |
| <a id="r10"></a>10 | JEP 450, Compact Object Headers (Experimental) [link](https://openjdk.org/jeps/450) | `read` |
| <a id="r11"></a>11 | JEP 519, Compact Object Headers [link](https://openjdk.org/jeps/519) | `read` |
| <a id="r12"></a>12 | JEP 534, Compact Object Headers by Default [link](https://openjdk.org/jeps/534) | `read` |
| <a id="r13"></a>13 | Goldberg, Robson, "Smalltalk-80: The Language and its Implementation", 1983, chapter 30 [link](http://www.mirandabanda.org/bluebook/bluebook_chapter30.html) | `read` |
| <a id="r14"></a>14 | Alan Kay, "The Early History of Smalltalk", 1993 [link](http://worrydream.com/EarlyHistoryOfSmalltalk/) | `read` |
| <a id="r15"></a>15 | Python 3.14.0, Data model, `__slots__` [link](https://raw.githubusercontent.com/python/cpython/v3.14.0/Doc/reference/datamodel.rst) | `read` |
| <a id="r16"></a>16 | CPython 3.14.0, object_layout.md [link](https://raw.githubusercontent.com/python/cpython/v3.14.0/Objects/object_layout.md) | `read` |
| <a id="r17"></a>17 | JEP 513, Flexible Constructor Bodies [link](https://openjdk.org/jeps/513) | `read` |
| <a id="r18"></a>18 | Java Language Specification, Java 26, 17.5 [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-17.html) | `read` |
| <a id="r19"></a>19 | C++ draft N4950, class.cdtor [link](https://timsong-cpp.github.io/cppwp/n4950/class.cdtor) | `read` |
| <a id="r20"></a>20 | Go 1.27, sizeclasses.go [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/internal/runtime/gc/sizeclasses.go) | `read` |
| <a id="r21"></a>21 | RFC 8259, The JavaScript Object Notation (JSON) Data Interchange Format, section 6 [link](https://www.rfc-editor.org/rfc/rfc8259.txt) | `read` |
| <a id="r22"></a>22 | Android 1.6, View.java [link](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-1.6_r1/core/java/android/view/View.java) | `read` |
| <a id="r23"></a>23 | Android 16, View.java [link](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-16.0.0_r1/core/java/android/view/View.java) | `read` |
| <a id="r24"></a>24 | GitHub, "Public Key Security Vulnerability and Mitigation", March 4, 2012 [link](https://github.blog/2012-03-04-public-key-security-vulnerability-and-mitigation/) | `read` |
| <a id="r25"></a>25 | GitHub, "Responsible Disclosure Policy", March 5, 2012 [link](https://github.blog/news-insights/company-news/responsible-disclosure-policy/) | `read` |
| <a id="r26"></a>26 | Ruby on Rails 3.2 Security Guide, section 6 [link](https://guides.rubyonrails.org/v3.2/security.html) | `read` |
| <a id="r27"></a>27 | Rails Guides, Action Controller Overview, Strong Parameters [link](https://guides.rubyonrails.org/action_controller_overview.html) | `read` |
| <a id="r28"></a>28 | Parity Technologies, "A Postmortem on the Parity Multi-Sig Library Self-Destruct", November 15, 2017 [link](https://web.archive.org/web/2019/https://www.parity.io/a-postmortem-on-the-parity-multi-sig-library-self-destruct/) | `read` |
| <a id="r29"></a>29 | Parity Technologies, "The Multi-sig Hack: A Postmortem", July 20, 2017 [link](https://web.archive.org/web/2019/https://www.parity.io/the-multi-sig-hack-a-postmortem/) | `read` |
| <a id="r30"></a>30 | Oyster.com Tech Blog, "Saving 9 GB of RAM with Python's `__slots__`", November 17, 2013 [link](https://tech.oyster.com/save-ram-with-python-slots/) | `read` |
| <a id="r31"></a>31 | Android 4.4, View.java [link](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-4.4_r1/core/java/android/view/View.java) | `read` |
| <a id="r32"></a>32 | Android 10, View.java [link](https://raw.githubusercontent.com/aosp-mirror/platform_frameworks_base/android-10.0.0_r1/core/java/android/view/View.java) | `read` |
| <a id="r33"></a>33 | The Rust Reference, Type layout, the Rust representation [link](https://doc.rust-lang.org/reference/type-layout.html) | `read` |
| <a id="r34"></a>34 | The Rust Reference, Visibility and privacy [link](https://doc.rust-lang.org/reference/visibility-and-privacy.html) | `read` |
| <a id="r35"></a>35 | The Rust Reference, Destructors [link](https://doc.rust-lang.org/reference/destructors.html) | `read` |
| <a id="r36"></a>36 | The Go Programming Language Specification, Go 1.27, exported identifiers, comparison operators, defer [link](https://raw.githubusercontent.com/golang/go/go1.27.0/doc/go_spec.html) | `read` |
| <a id="r37"></a>37 | Java 26 API, AccessibleObject, `setAccessible` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/lang/reflect/AccessibleObject.html) | `read` |
| <a id="r38"></a>38 | Python 3.14, `pickle` [link](https://docs.python.org/3.14/library/pickle.html) | `read` |
| <a id="r39"></a>39 | Java 26 API, ObjectInputStream [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/io/ObjectInputStream.html) | `read` |
| <a id="r40"></a>40 | MDN, Strict equality [link](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Operators/Strict_equality) | `read` |
| <a id="r41"></a>41 | The Swift Programming Language, Automatic Reference Counting, read December 2026 in the book's repository [link](https://raw.githubusercontent.com/swiftlang/swift-book/16a2a4caa408c86fc85bde1e1dfff4745b6e454c/TSPL.docc/LanguageGuide/AutomaticReferenceCounting.md) | `read` |
| <a id="r42"></a>42 | C++ draft N4950, class.mem [link](https://timsong-cpp.github.io/cppwp/n4950/class.mem) | `read` |
| <a id="r43"></a>43 | C++ draft N4950, class.dtor [link](https://timsong-cpp.github.io/cppwp/n4950/class.dtor) | `read` |
| <a id="r44"></a>44 | Python 3.14, Data model, objects and garbage collection [link](https://docs.python.org/3.14/reference/datamodel.html) | `read` |
| <a id="r45"></a>45 | Java Language Specification, Java 26, 15.21.3, Reference Equality Operators [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-15.html) | `read` |
