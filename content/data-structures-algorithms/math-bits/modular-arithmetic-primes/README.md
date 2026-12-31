<!-- HP-04.60 | deep | M -->
# Modular Arithmetic & Primes
`HP-04.60` [Data Structures & Algorithms](../../README.md) › Algorithms › Math & Bits · about 63 minutes

On a clock, 15 hours and 10 hours make 1 o'clock. Calculating like this, with what's left after full rounds, is called modular arithmetic, and it checks book numbers and bank accounts, spreads data over many computers and carries the long secret numbers behind the padlock in your browser. Prime numbers make it strong, because with a prime number of places every multiplication can be undone, except the one by 0. After this page you can explain why at dinner, use `%` without its traps in four languages, find and test primes, and read three famous failures of keys.

**Needs**: only variables, functions and loops. **Leads to**: [Hash Functions](../../hash-based-structures/hash-functions/README.md), [Public-Key Cryptography (RSA, ECC)](../../../security/cryptographic-primitives/public-key-cryptography/README.md), [Randomized Algorithms](../../algorithm-paradigms/randomized-algorithms/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <tr><td colspan="4" align="left"><b>Level 1: The idea</b> · You've never heard of it · about 8 minutes</td></tr>
    <!-- The Idea -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>The Idea</h3>
    <h8>A scene</h8></td>
    <td nowrap><code>ID-01</code></td><td><a href="#id-01">Twelve Chairs</a></td><td>Why a bowl can pass nine hungry people forever</td></tr>
    <tr><td nowrap><code>ID-02</code></td><td><a href="#id-02">Thirteen Chairs</a></td><td>Why thirteen is lucky for a bowl of potatoes, and what its chairs can tell</td></tr>
    <tr><td nowrap><code>ID-03</code></td><td><a href="#id-03">From Chairs to Remainders</a></td><td>The same table inside a computer, its seven words, and where you used it today</td></tr>
    <tr><td colspan="4" align="left"><b>Level 2: How it works</b> · You can program a little · about 14 minutes</td></tr>
    <!-- Remainders -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Remainders</h3>
    <h8>Numbers on a round table</h8></td>
    <td nowrap><code>RM-04</code></td><td><a href="#rm-04">Remainder & Modulus</a></td><td>What % does, and the everyday jobs it has in programs</td></tr>
    <tr><td nowrap><code>RM-05</code></td><td><a href="#rm-05">Splitting a Remainder</a></td><td>Why sums and products can be cut into small steps, and divisions can't</td></tr>
    <!-- Divisors & Inverses -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Divisors & Inverses</h3>
    <h8>When the bowl gets stuck</h8></td>
    <td nowrap><code>DI-06</code></td><td><a href="#di-06">Greatest Common Divisor</a></td><td>How many people a rule feeds, and Euclid's fast way to know</td></tr>
    <tr><td nowrap><code>DI-07</code></td><td><a href="#di-07">Modular Inverse</a></td><td>How to divide on a round table, and when it's impossible</td></tr>
    <!-- Primes & Check Digits -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Primes & Check Digits</h3>
    <h8>Numbers without divisors</h8></td>
    <td nowrap><code>PR-08</code></td><td><a href="#pr-08">Primes & the Sieve</a></td><td>What primes are, and two ways to find them</td></tr>
    <tr><td nowrap><code>PR-09</code></td><td><a href="#pr-09">Check Digits</a></td><td>How the last character of a book number finds your typing error</td></tr>
    <tr><td colspan="4" align="left"><b>Level 3: Under the hood</b> · You work with it, or want to · about 31 minutes</td></tr>
    <!-- Remainders in Machines -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Remainders in Machines</h3>
    <h8>Three ways to go wrong</h8></td>
    <td nowrap><code>MR-10</code></td><td><a href="#mr-10">Negative Remainders</a></td><td>Which sign -7 % 3 has, and the bucket that doesn't exist</td></tr>
    <tr><td nowrap><code>MR-11</code></td><td><a href="#mr-11">Overflow Before the Remainder</a></td><td>How a result below n is wrong because the product before it was too large</td></tr>
    <tr><td nowrap><code>MR-12</code></td><td><a href="#mr-12">Remainders Without Division</a></td><td>Why a constant modulus is faster, and how thousands of products avoid the division</td></tr>
    <!-- Powers & Exponents -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Powers & Exponents</h3>
    <h8>From passes to powers</h8></td>
    <td nowrap><code>PW-13</code></td><td><a href="#pw-13">Exponentiation by Squaring</a></td><td>3 to the power 100 in nine multiplications, step by step</td></tr>
    <tr><td nowrap><code>PW-14</code></td><td><a href="#pw-14">Extended Euclidean Algorithm</a></td><td>How to find the inverse without trying, and how many steps it takes</td></tr>
    <tr><td nowrap><code>PW-15</code></td><td><a href="#pw-15">Fermat's & Euler's Theorems</a></td><td>Why exponents have a clock of their own, one place shorter</td></tr>
    <!-- Finding Large Primes -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Finding Large Primes</h3>
    <h8>A witness is enough</h8></td>
    <td nowrap><code>PT-16</code></td><td><a href="#pt-16">Miller-Rabin Test</a></td><td>How to prove a number composite without finding a divisor</td></tr>
    <tr><td nowrap><code>PT-17</code></td><td><a href="#pt-17">Prime Density & Cost</a></td><td>How many numbers you try until one is prime, and what each way costs</td></tr>
    <!-- Randomness & Keys -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Randomness & Keys</h3>
    <h8>When all chairs should be equal</h8></td>
    <td nowrap><code>RK-18</code></td><td><a href="#rk-18">Modulo Bias</a></td><td>Why rand() % n prefers some results, and how to stop it</td></tr>
    <tr><td nowrap><code>RK-19</code></td><td><a href="#rk-19">RSA in Small Numbers</a></td><td>How two primes make a lock that everybody can close and only one can open</td></tr>
    <!-- Real Cases -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Real Cases</h3>
    <h8>A number that wasn't prime, primes with a pattern, and primes used twice</h8></td>
    <td nowrap><code>RC-20</code></td><td><a href="#rc-20">OpenSSL's Endless Loop, 2022</a></td><td>How one certificate could occupy a processor core forever</td></tr>
    <tr><td nowrap><code>RC-21</code></td><td><a href="#rc-21">ROCA & Estonia's Identity Cards, 2017</a></td><td>Primes that were prime, and still betrayed themselves</td></tr>
    <tr><td nowrap><code>RC-22</code></td><td><a href="#rc-22">Shared Prime Factors, 2012 to 2026</a></td><td>How Euclid's algorithm opened 64,000 servers without splitting a single key</td></tr>
    <tr><td colspan="4" align="left"><b>Build your own</b> · You learn by doing · about 7 minutes</td></tr>
    <!-- Build Your Own -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Build Your Own</h3>
    <h8>From the bowl to a key</h8></td>
    <td nowrap><code>BY-23</code></td><td><a href="#by-23">Number Toolbox in Six Steps</a></td><td>gcd, inverse, power, prime test, check digits and a toy key</td></tr>
    <tr><td nowrap><code>BY-24</code></td><td><a href="#by-24">Break It & Exercises</a></td><td>Fool a prime test, open a key, and three exercises with answers</td></tr>
    <tr><td colspan="4" align="left"><b>Reference</b> · You look something up · about 3 minutes</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3>
    <h8>For looking things up</h8></td>
    <td nowrap><code>RF-25</code></td><td><a href="#rf-25">What People Get Wrong</a></td><td>Twelve sentences that sound right</td></tr>
    <tr><td nowrap><code>RF-26</code></td><td><a href="#rf-26">Formulas & Glossary</a></td><td>The rules and words of this page on one screen</td></tr>
    <tr><td nowrap><code>RF-27</code></td><td><a href="#rf-27">Sources</a></td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

# Level 1: The idea
A family at a round table, on two Sundays. No computer needed.

<a id="id-01"></a>
## `ID-01` Twelve Chairs
<!-- The Idea | A scene | Why a bowl can pass nine hungry people forever -->
Grandpa Teodoro has a round table with twelve chairs, and a rule against quarrels. The bowl of potatoes never goes to the neighbor, because neighbors grab. It always goes **five chairs to the left**. The people in between hand it on and take nothing.

![A medieval painting of a round table seen from above. Fifteen people sit around it, and nobody sits at an end](./figures/round-table.jpg)

*Figure 1: Nobody sits at the end of a round table. Whoever counts on past the last chair is back at the first one. King Arthur's table in a manuscript of the 15th century. Photo: Évrard d'Espinques, [Public domain](https://creativecommons.org/publicdomain/mark/1.0/), [source](https://commons.wikimedia.org/wiki/File:Holy-grail-round-table-bnf-ms_fr-116F-f610v-15th-detail.jpg). Scaled down.*

The chairs have numbers, from 0 to 11, and Teodoro sits on chair 0. He takes the first potatoes. Then the bowl goes to chair 5 and to chair 10. Five more would be 15, but there is no chair 15: after chair 11 comes chair 0 again, and the bowl lands on chair 3. After twelve passes it's back at Teodoro, and everybody was served exactly once.

Next Sunday he wants a change: "**Four** chairs to the left!" The bowl goes to chair 4, to chair 8, and back to chair 0. Then to 4, to 8 and to 0 again.

![Two round tables seen from above, with chairs 0 to 11. With the rule five, the arrows form a star that reaches every chair. With the rule four they form a triangle between 0, 4 and 8](./figures/twelve.svg)

*Figure 2: The same table and the same bowl. Five reaches everybody, four goes round among three people.*

![Three pictures. Teodoro says "Four today!". The bowl has been at chairs 0, 4 and 8, and Smilla on chair 3 says it flew past her. After eleven passes three people have had four helpings, and Smilla tells Aunt Ilse that the bowl will never come](./figures/comic.svg)

*Figure 3: Nobody made a mistake, and everybody followed the rule. Still, nine people will never see a potato.*

Smilla, eleven years old and hungry on chair 3, takes a pencil and tries all the rules from 1 to 11. Only four of them feed everybody: 1, 5, 7 and 11. And she sees why. Twelve chairs can be cut into groups of four, and the rule "four" always jumps from one group to the same place in the next. It steps over the others each time, in every round.

So the trouble comes from a number above 1 that fits into both, into the rule **and** into the number of chairs. Is there a table at which that can't happen?

<a id="id-02"></a>
## `ID-02` Thirteen Chairs
<!-- The Idea |  | Why thirteen is lucky for a bowl of potatoes, and what its chairs can tell -->
The doorbell rings. A cousin has come, and a chair is squeezed in. "Thirteen at the table", says Aunt Ilse, "that's bad luck." Smilla tries the rules again, from 1 to 12, and this time **every one** feeds everybody. Even four: the bowl comes to chair 12, four more is chair 3, and Smilla gets her potatoes on the fourth pass.

![Left, a table with thirteen chairs and the rule four: the arrows reach every chair. Right, the same table with the number of the pass at each chair: chair 4 gets the bowl on pass 1, chair 8 on pass 2, chair 1 on pass 10](./figures/thirteen.svg)

*Figure 4: With one chair more, the rule that failed works. On the right, each chair has a pass of its own, so the chair tells you how often the bowl was passed.*

- **Why thirteen works.** No number except 1 and 13 divides 13. There are no groups in which a bowl could get stuck. Numbers like this are called **primes**: 2, 3, 5, 7, 11, 13, 17 and so on, without end.
- **One pass is undone by going on, at any table.** The bowl went four chairs too far? Nobody has to pass it backwards. At thirteen chairs it's back after nine more, because 4 + 9 = 13. At twelve, after eight more.
- **At thirteen, each chair has its own number of passes, with every rule.** At twelve chairs with the rule four, the bowl stands in front of chair 4 after 1, 4, 7 or 10 passes, and nobody can say which. At thirteen, it's there after one pass, and then not again until everybody was served.
- **A harder question.** Smilla asks: "With the rule four, after how many passes does the bowl come to chair 1?" She counts: 0, 4, 8, 12, 3, 7, 11, 2, 6, 10, 1. **Ten** passes. At twelve chairs the rule four had no answer, because it never brought the bowl to chair 1. At thirteen there's an answer for every rule.

That last question looks like a game. Many keys of the internet rest on it, because it turns a multiplication around: which number of passes, times four, ends on chair 1?

<a id="id-03"></a>
## `ID-03` From Chairs to Remainders
<!-- The Idea |  | The same table inside a computer, its seven words, and where you used it today -->
A computer never needs to walk around the table. It divides by the number of chairs and keeps only what's left. Ten passes of four chairs are 40 chairs. That's three full rounds of 13, and 1 is left: chair 1. Whether the bowl went around three times or three billion times, only the rest counts.

| At the table | In the computer | In plain words |
|---|---|---|
| The chair where the bowl lands | **Remainder** | What's left after all full rounds. |
| The number of chairs | **Modulus** | The number of places on the clock. After the last comes 0 again. |
| The rule "four to the left", passed ten times | **Multiplication** | 4 times 10, and then only the remainder. |
| A number above 1 that fits into both, like the 4 in 4 and 12 | **Common divisor** | The reason why a bowl gets stuck. |
| Thirteen | **Prime** | A number above 1 that only 1 and itself divide. |
| "Ten passes, and it's on chair 1" | **Inverse** | The number that undoes a multiplication. |
| Trying all rules with a pencil | **Search** | It works for 13 chairs. For a number with 600 digits, nobody can. |

- **Where the picture stops being true.** A bowl has to travel, and a computer calculates the last chair at once, even after a trillion passes. And the largest tables of all, those of digital keys, aren't always prime. A **key** is a very long number that locks a message or signs it, and in one common kind the number of chairs is the product of two primes that only the owner knows. Level 3 shows why.
- **Where you've met it.** Every clock starts again at 0 or 12. The last character of the number on the back of a book is calculated from the others, so that most typing errors show. Bank account numbers in many countries carry two such digits. And when your browser shows a padlock, it has checked that the website is the real one, by a calculation with remainders of very long numbers.

**In one breath**: On a round table you count on past the last chair, so only the remainder matters. If the rule and the number of chairs share a divisor above 1, the bowl goes round among the same few people. If the number of chairs is a prime, every rule short of a full round reaches everybody, and each chair has its own number of passes, so a multiplication can be undone. The checks in bank account numbers and many keys of the internet rest on that.

How do you calculate with chairs instead of numbers, and how do you find a prime?

# Level 2: How it works
The family rents a hall. Now it has 101 chairs, or a billion, and a program does the passing.

- The **remainder** operator is written `%` in most languages: `40 % 13` is 1. Read it as "40 modulo 13", or "40 on 13 places".
- **Integer division**, `//` in Python and `/` between whole numbers in C and Java, gives the full rounds: `40 // 13` is 3.
- A **divisor** of a number divides it without a remainder. Two numbers are **coprime** if 1 is their only common divisor, such as 5 and 12.
- A **composite** number is a product of smaller ones, such as 12 = 2 x 2 x 3.
- A computer writes numbers in **binary**, with the digits 0 and 1 only. Such a digit is a **bit**, and 8 of them are a **byte**. 1 MB is a million bytes, 1 KiB is 1,024 bytes.
- **2^13** is written here for 2 to the power of 13, thirteen twos multiplied.

## Reference numbers
| Number | What it is on this page | Origin |
|---|---|---|
| 12 and 13 chairs | the two tables, one composite, one prime | set |
| Rule 4 | stuck on 12 chairs, and reaches everybody on 13 | set |
| 101 places | a prime that's still small enough for a pencil | set |
| 221 = 13 x 17 and 299 = 13 x 23 | two numbers that share the prime 13 | set |
| 026204630X and 9780262046305 | the two numbers of one real book, Introduction to Algorithms, 4th edition | the publisher |
| 1,000,000,007 | a prime just above a billion, popular in programming contests | set |

**set** is a value chosen for this page, **calc** is computed here, **typ** is a usual order of magnitude.

<a id="rm-04"></a>
## `RM-04` Remainder & Modulus
<!-- Remainders | Numbers on a round table | What % does, and the everyday jobs it has in programs -->
Every whole number has exactly one chair. Divide by the number of chairs, forget the full rounds, and keep the rest:

`40 = 3 x 13 + 1`, in general `x = rounds x n + remainder`, with a remainder from 0 to n - 1.

![The numbers 0 to 51 written in four rows of thirteen. The column of chair 1 is marked and holds 1, 14, 27 and 40](./figures/rows.svg)

*Figure 5: Numbers in the same column differ by full rounds. On 13 places they are the same number.*

Mathematicians write 40 ≡ 1 (mod 13) and say "40 is congruent to 1 modulo 13". It means that both sit in the same column. Four jobs that `%` does every day:

| Job | The line of code | Example |
|---|---|---|
| Clock and calendar | `(hour + 10) % 24` | 15:00 plus 10 hours is 1:00. In 100 days it's `100 % 7` = 2 days of the week later |
| Every k-th time | `if i % 100 == 0:` | print the progress after every hundredth file |
| Spread over n places | `number % 8` | customer 483 goes to place 3 of 8 |
| Ring buffer | `end = (end + 1) % 8` | a list with 8 places that starts again at the front, below |

A [**ring buffer**](../../linear-structures/ring-buffers/README.md) is Teodoro's table as a data structure. A program keeps only the newest 8 messages. It writes them on places 0 to 7, and the ninth goes on place 0 again, over the oldest. Nothing has to be moved and nothing grows. One trap comes with it: if `start` and `end` stand on the same place, the ring is either empty or full, so the program also keeps a count.

One shortcut: on 10 places the remainder of 483 is simply its last digit, 3. In binary the same happens on 2, 4, 8 or 16 places, the powers of two: the remainder on 8 places is the last three bits. Programs can cut those bits out directly, which is written `x & 7`. [Bit Manipulation](../bit-manipulation/README.md) shows how. **calc**

<a id="rm-05"></a>
## `RM-05` Splitting a Remainder
<!-- Remainders |  | Why sums and products can be cut into small steps, and divisions can't -->
You may take the remainder early or late: for additions, subtractions and multiplications the result is the same. That's what makes huge calculations possible with small numbers.

| Rule | 17 and 25 on 13 places, where they are 4 and 12 |
|---|---|
| `(a + b) % n` = `(a % n + b % n) % n` | 42 leaves 3, and 4 + 12 = 16 leaves 3 |
| `(a - b) % n` = `(a % n - b % n) % n` | -8 leaves 5, and 4 - 12 = -8 leaves 5 |
| `(a * b) % n` = `((a % n) * (b % n)) % n` | 425 leaves 9, and 4 x 12 = 48 leaves 9 |

It works because full rounds only make more full rounds. 17 times 25 is 13 times 25, all full rounds, plus 4 times 25. And 4 times 25 is 4 times 13, full rounds again, plus 4 times 12. Only that last product can move the bowl. **calc**. (In the second line, -8 is 13 - 8 = 5 when you count backwards from chair 0. Python says so too. Some other languages print -8, and Level 3 begins with that.)

Three things can **not** be split like this:

- **Division.** On 12 chairs, 4 x 1 = 4 and 4 x 4 = 16 land on the same chair 4. Now "divide by 4": is the answer 1 or 4? The remainder has forgotten it. The next two topics show when a division exists and how it's done.
- **Comparison.** 14 is larger than 2, but on 13 places it's 1. "Larger" means nothing on a round table.
- **The exponent.** 2^13 on 13 places isn't 2^0. 2^13 = 8,192 = 630 x 13 + 2, so it's 2, and 2^0 is 1. Exponents go round on a clock of their own, with one place less. [Fermat's theorem](#pw-15) in Level 3 shows why.

<a id="di-06"></a>
## `DI-06` Greatest Common Divisor
<!-- Divisors & Inverses | When the bowl gets stuck | How many people a rule feeds, and Euclid's fast way to know -->
How many people does a rule feed? You don't have to pass the bowl to find out. Take the largest number that divides both the rule and the number of chairs, the **greatest common divisor**, or gcd. Then **people served = chairs / gcd**.

![Bars for the rules 1 to 12. With 13 chairs every rule serves 13 people. With 12 chairs only the rules 1, 5, 7 and 11 serve all 12, the rule 4 serves 3 and the rule 6 serves 2](./figures/served.svg)

*Figure 6: On 12 chairs the rule 4 serves 12 / 4 = 3 people and the rule 9 serves 12 / 3 = 4. On 13 chairs all bars are equally high. Counted by build/step1.py.*

A program meets this as a pattern in its data. If all customer numbers are multiples of 4 and you spread them over 12 places with `% 12`, only 3 places are used. With 13 places, all of them are. That's the old advice to give a table a prime number of places. Modern **hash maps**, the tables in which programs look things up by name, mostly turn the key into a well-mixed number first, its **hash**. Then no pattern is left, and they can take a power of two: [Hash Maps & Sets](../../hash-based-structures/hash-maps-sets/README.md).

For large numbers you find the gcd with a method that Euclid wrote down 2,300 years ago: **replace the larger number by the remainder of the division, until nothing is left.** Here are the two numbers 299 and 221:

![A rectangle of 299 by 221. One square of 221 fits, then two of 78, one of 65 and five of 13](./figures/euclid.svg)

*Figure 7: Tile a floor of 299 by 221 with squares, always the largest that fits. The last size, 13, measures all the others, so it's the greatest common divisor.*

It works because a number that divides 299 and 221 also divides what's left, 299 - 221 = 78. So each line has the same common divisors as the line before. And it's fast: after two divisions the larger number is less than half of what it was. In 1844 Gabriel Lamé proved that Euclid never needs more divisions than five times the number of digits of the smaller number. For two numbers with 20 digits that's at most 100 divisions.

Sources: [[1]](#r1)[[32]](#r32)

<a id="di-07"></a>
## `DI-07` Modular Inverse
<!-- Divisors & Inverses |  | How to divide on a round table, and when it's impossible -->
Smilla's question was: with the rule 4 on 13 chairs, after how many passes does the bowl come to chair 1? The answer 10 is called the **inverse** of 4 modulo 13, because 4 x 10 = 40 = 3 x 13 + 1.

With the inverse you can divide. After how many passes does the bowl come to chair 7? You look for x with 4x ≡ 7. Multiply both sides by 10, because 10 undoes the 4: x ≡ 70, and 70 = 5 x 13 + 5. After 5 passes. Check it: 4 x 5 = 20 = 13 + 7. **calc**

![Two multiplication tables, for 12 and for 13 chairs, with every product replaced by its remainder. On 12 chairs, only the rows 1, 5, 7 and 11 hold a 1. On 13 chairs, every row holds exactly one](./figures/tables.svg)

*Figure 8: Look for the orange 1 in the row of your rule: its column is the inverse. In the rows with red numbers there's none, and each of them has a 0 instead.*

- **When does an inverse exist?** Exactly if the number and the modulus are coprime, so if their gcd is 1. The rule 4 on 12 chairs only reaches multiples of 4, and 1 isn't one.
- **On a prime number of places, every number except 0 has one.** A prime shares no divisor except 1 with a smaller number. So the bowl reaches all chairs, and chair 1 is one of them. That's why primes are so useful: you can add, subtract, multiply **and divide**.
- **On a composite number of places, a product can be 0 although no factor is.** 3 x 4 = 12, that's chair 0. On 13 places that never happens.

Python has it built in: `pow(4, -1, 13)` gives 10, and `pow(4, -1, 12)` raises an error. How it's found without trying is told in [Extended Euclidean Algorithm](#pw-14).

<a id="pr-08"></a>
## `PR-08` Primes & the Sieve
<!-- Primes & Check Digits | Numbers without divisors | What primes are, and two ways to find them -->
A **prime** is a number above 1 that only 1 and itself divide. Every other number above 1 is a product of primes, and in only one way: 12 = 2 x 2 x 3, 221 = 13 x 17. The 1 isn't counted, or else 12 would also be 1 x 2 x 2 x 3, and so on. There's no last prime.

**One number: trial division.** Divide by 2, 3, 5 and so on. You can stop at the square root, for 100 that's 10, because 10 x 10 = 100. Divisors come in pairs, such as 4 x 25 = 100, and one of the two is never larger than the root. For 101 the root is just above 10, and 2, 3, 5 and 7 all leave a remainder: 101 is prime after four divisions.

**All primes up to a limit: the sieve of Eratosthenes.** Write down all the numbers. Take the first that isn't crossed out, it's a prime, and cross out its multiples. Repeat until the square of the next prime is beyond the limit.

![The numbers 1 to 100 in a square. The multiples of 2, 3, 5 and 7 are crossed out in four colors, and 25 numbers are left](./figures/sieve.svg)

*Figure 9: Four rounds are enough for 100 numbers. Each prime p starts at p x p, because the smaller multiples were crossed out by smaller primes.*

A sieve divides nothing, it only steps through memory, and memory is its price:

| All primes below 1,000,000,000 | Memory |
|---|---:|
| One byte per number | 1,000 MB |
| One bit per number | 125 MB |
| One bit per odd number | 62.5 MB |
| In blocks of 128 KiB, one after the other | 128 KiB, plus the 3,400 odd primes up to 31,622 |

**calc**. The last row, the **segmented sieve**, is what real programs do. For each prime they remember where its next multiple lies, and carry on there in the next block. There are 50,847,534 primes below a billion, about one number in 20.

| You want to know | Take |
|---|---|
| all primes up to some billions | the sieve |
| whether one number up to about 7 digits is prime | trial division |
| whether one larger number is prime | the [Miller-Rabin test](#pt-16) of Level 3, which looks for signs of a divisor without searching for one |

Sources: [[2]](#r2)

<a id="pr-09"></a>
## `PR-09` Check Digits
<!-- Primes & Check Digits |  | How the last character of a book number finds your typing error -->
The last character of a book number says nothing about the book. It's chosen so that a certain sum leaves the remainder 0. Whoever types a digit wrong gets another remainder, and the computer refuses the number. Here is the book *Introduction to Algorithms*, 4th edition, with the old and the new form of its number, the ISBN.

**The old form, 026204630X, uses the prime 11.** The digits are multiplied by 10, 9, 8 down to 1. The last character is a remainder on 11 places, so it can be 0 to 10, and the 10 is written as X to save space.

`0x10 + 2x9 + 6x8 + 2x7 + 0x6 + 4x5 + 6x4 + 3x3 + 0x2 + 10x1 = 143 = 13 x 11`, remainder 0. **calc**

**The new form, 9780262046305, uses 10**, to avoid the X. The digits are multiplied by 1, 3, 1, 3 and so on, and the sum is 90, remainder 0. But 10 = 2 x 5 isn't prime, and that has a price:

| Typed | Sum | Remainder | Result |
|---|---:|---:|---|
| 97802620463**05** | 90 | 0 modulo 10 | right |
| 97802620463**50** | 100 | 0 modulo 10 | **accepted, although two digits are swapped** |
| 026**20**4630X | 143 | 0 modulo 11 | right |
| 026**02**4630X | 141 | 9 modulo 11 | refused |

The new form's weights are 1 and 3, so a swap of two neighbors changes the sum by twice their difference. If they differ by 5, that's 10, a full round, and nobody sees it. On 11 places, a swap changes the sum by the difference itself, 1 to 10, and that's never a full round. So the old form finds **every** swap of neighbors and **every** single wrong digit, and the new one finds every wrong digit, but not every swap.

**Bank account numbers use the prime 97.** An IBAN, the account number of many countries, carries two check digits after the country. This is the example for Germany in the public registry of SWIFT, the network between banks, moved and turned into digits as the rule says: the first four characters go to the end, and A becomes 10, B becomes 11, up to Z = 35.

```text
$ python3 iban.py
DE89370400440532013000 -> 370400440532013000DE89 -> 370400440532013000131489
 - and 370400440  370400440 = 3818561 x 97 + 23
23 and 5320130    235320130 = 2425980 x 97 + 70
70 and 0013148    700013148 = 7216630 x 97 + 38
38 and 9                389 =       4 x 97 +  1
```

Each line takes the remainder of the last one and appends the next digits. That's allowed because a remainder may be taken early. At the end 1 is left, and an IBAN is right if exactly 1 is left. A single wrong digit or two swapped digits next to each other always leave something else. (Only a letter beside a digit can slip through. B is 11, so B1 becomes 11 and 1, and 1B becomes 1 and 11: both are 111.) A number made up at random passes about once in 97 times. So a check digit protects against typing errors, and never against somebody who wants to cheat: they calculate it too.

Sources: [[3]](#r3)[[4]](#r4)[[5]](#r5)[[6]](#r6)[[34]](#r34)

You can now pass the bowl, undo a multiplication and find small primes. What does a real machine do if the number is negative, or too long for it, and how does it test a number with 300 digits?

# Level 3: Under the hood
Now the hall is a processor. Its numbers have 32 or 64 bits, it rounds in its own way, and a division costs it more than anything else in this page's loops.

| Value | What it is | Origin |
|---|---|---|
| 2,147,483,647 | the largest signed number with 32 bits, 2^31 - 1 | calc |
| 9,007,199,254,740,992 | 2^53, up to which JavaScript's Number holds every whole number | calc |
| 9,223,372,036,854,775,783 | the largest prime below 2^63, for the measurements | calc |
| 2,048 bits | the usual size of an RSA modulus, a number with 617 digits, made of two primes of 1,024 bits | typ |
| The computer of all measurements | Apple M1 Max in the energy-saving mode of macOS: its fast cores run at 2.44 GHz, 1 cycle is 0.41 ns. clang with -O2 | set |

<a id="mr-10"></a>
## `MR-10` Negative Remainders
<!-- Remainders in Machines | Three ways to go wrong | Which sign -7 % 3 has, and the bucket that doesn't exist -->
Four chairs to the **right** of chair 0 is chair 9 of 13. In Python, `-4 % 13` is 9. In C, Java, Go and JavaScript it's -4, and there is no chair -4.

```text
$ python3 languages.py negative
                   -7 % 3, 7 % -3, -6 % 3
Python             2 -2 0
C                  -1 1 0
Java               -1 1 0
Java, floorMod     2 -2 0
Java, abs of the lowest int, % 10    -8
JavaScript         -1 1 -0
```

Both answers are honest. The rule `x = rounds x n + remainder` holds for each, but they round in different directions. C, Java, Go and JavaScript cut the quotient off toward 0: -7 / 3 is -2, and -1 is left. Python rounds down: -7 // 3 is -3, and 2 is left. So in the first group the result has the sign of the left number, in Python that of the right one. JavaScript even keeps the sign of a zero: its `-0` equals 0 in every comparison with `===`.

**The bug that takes hours.** A program spreads keys over 10 buckets with `buckets[hash % 10]`. Hash values are often signed numbers, and about half of them are negative. For the hash -13 the bucket is -3. Java and Go stop with an error, JavaScript returns `undefined`, and C reads whatever lies in memory in front of the table. In a test with a few small positive numbers, all of this works.

| Cure | Good for | Its trap |
|---|---|---|
| `r = h % n; if (r < 0) r += n;` | C, Go, JavaScript | none for n > 0 |
| `Math.floorMod(h, n)` | Java | none for n > 0 |
| `(h & 0x7fffffff) % n` | what Kafka does to choose a partition | another bucket than floorMod: for h = -7 and n = 10 it's 1 and not 3 |
| `Math.abs(h) % n` | **nothing** | the lowest number has no positive partner, so its "absolute value" stays negative, and the output above shows -8 |

Two programs that share data must use the same line. Kafka's source says so in a comment: a change there would send messages to other partitions than before. And the test for odd numbers, `x % 2 == 1`, fails in the first group for -7, because the remainder is -1. Write `x % 2 != 0`.

One special case is left: the lowest number `% -1`. Java promises 0. In C the behavior is undefined, because the quotient doesn't fit.

Sources: [[7]](#r7)[[8]](#r8)[[9]](#r9)[[10]](#r10)[[11]](#r11)

<a id="mr-11"></a>
## `MR-11` Overflow Before the Remainder
<!-- Remainders in Machines |  | How a result below n is wrong because the product before it was too large -->
`a * b % n` is always smaller than n, but on the way there stands the whole product `a * b`. If it doesn't fit, the `%` works on garbage and returns a number that looks perfectly normal.

Take n = 1,000,000,007 and a = n - 1. On the table, a is "one chair to the right", so a x a must be 1.

```text
$ python3 languages.py product
Python             1
C, 32 bits         923446813
C, 64 bits         1
C, 64 bits         676   n near 2^63
C, 128 bits        1   n near 2^63
Java, int          923446813
Java, long         1
Java, long         676   n near 2^63
Java, BigInteger   1   n near 2^63
JavaScript, Number 999999972
JavaScript, BigInt 1
```

Every other number is wrong, and there's no error message. In 32 bits the product was cut off. JavaScript's Number kept its size but rounded its last digits, because a product near 10^18 is far above 2^53. And 64 bits only move the border: with a modulus near 2^63 the same line fails in C and Java again, until the product gets 128 bits or grows freely.

| Type of the product | Largest safe modulus for `a * b % n` | Why |
|---|---:|---|
| 32 bits, signed | 46,341 | 46,340 x 46,340 is just below 2^31 |
| JavaScript's Number | 94,906,266 | the product stays below 2^53 |
| 64 bits, signed | 3,037,000,500 | the product stays below 2^63 |
| 64 bits, unsigned | 4,294,967,296 | the product stays below 2^64 |
| Python's `int`, JavaScript's `BigInt` | any | they grow |

**calc**. That's why contests like 1,000,000,007: a sum of two remainders still fits in 32 signed bits, and a product in 64. For a modulus of 64 bits, C has `unsigned __int128` in clang and gcc, and Java has `BigInteger`. In C the overflow of signed numbers is [undefined behavior](../../../languages-compilers/compiler-optimization/undefined-behavior/README.md), so the compiler may do anything. The page's program shows the low bits by calculating without a sign. Widen the number **before** the multiplication: `(long) a * b % n` is right, `(long) (a * b) % n` is too late.

Sources: [[8]](#r8)

<a id="mr-12"></a>
## `MR-12` Remainders Without Division
<!-- Remainders in Machines |  | Why a constant modulus is faster, and how thousands of products avoid the division -->
A processor adds in one cycle, multiplies in three, and divides in many more. Here each step needs the result of the one before, as in a power:

```text
$ python3 speed.py
one step, the next waits for it
  x + 1                                             0.41 ns     1 cycles
  x * x + 1; & 1023                                 1.63 ns     4 cycles
  x * x + 1; % 1000000007 known to the compiler     4.08 ns    10 cycles
  x * x + 1; % n read at run time                   6.13 ns    15 cycles
  x * x; % n with 63-bit n through 128 bits        21.67 ns    53 cycles
  x * x; Montgomery with the same n                 5.86 ns    14 cycles
...
```

- **A power of two** needs only the last bits, so the `%` is almost free. For unsigned types the compiler turns `x % 8` into `x & 7` by itself. Signed types cost a few more instructions, because -1 % 8 is -1 in C, while -1 & 7 is 7.
- **A modulus that the compiler knows** becomes a multiplication and a shift. This is what clang makes of `x % 10` for a 32-bit number:

```text
$ python3 divide.py
        mov     w8, #52429
        movk    w8, #52428, lsl #16
        umull   x8, w0, w8
        lsr     x8, x8, #35
        mov     w9, #10
        msub    w0, w8, w9, w0
        ret
3,435,973,837 is (2^35 + 2) / 10, and the trick was right for 200,000 numbers at both ends
```

There's no division in it. 52,429 and 52,428 are the two halves of 3,435,973,837, which is almost exactly 2^35 / 10. So x times that number, shifted right by 35 bits, is x / 10 rounded down. The last multiplication and subtraction (`msub`) take 10 times this quotient away from x. The error is x / (5 x 2^35), below 1/40, and it could only do harm from 1/10 on.

- **A modulus that's known only when the program runs**, but is used for thousands of products, gets **Peter Montgomery's trick** of 1985. Everything is kept multiplied by a power of two, here 128. Then a multiple of n is added so that the last 7 bits become zeros, and dividing by 128 is a shift. If the quotient is still n or more, n is subtracted once.

We want 81 x 54 on 101 places. Multiplied by 128 first, they are 66 and 44, and 66 x 44 = 2,904. How many times 101 has to be added? A helper, calculated once, knows: 19, because 101 x 19 leaves 127 on 128 places, which is -1. 2,904 leaves 88 on 128 places, and 88 x 19 = 1,672 leaves 8. So add 8 x 101:

```text
$ python3 montgomery.py
helper 19; 81 becomes 66, 54 becomes 44, their product is 2,904
add 8 x 101 = 808: 3,712 = 29 x 128
back from the form: 31, and 81 x 54 % 101 = 31
```

29 stands for the result 31 in that form, because 31 x 128 = 3,968 leaves 29 on 101 places. The trick needs an odd n, and the way into the form costs real divisions. For a single product it loses, for a power with 2,048 steps it wins. In the measurement above, with a 63-bit modulus, it takes 5.86 ns instead of 21.67 ns. Libraries for long keys calculate this way.

Sources: [[12]](#r12)[[33]](#r33)

<a id="pw-13"></a>
## `PW-13` Exponentiation by Squaring
<!-- Powers & Exponents | From passes to powers | 3 to the power 100 in nine multiplications, step by step -->
So far the bowl moved by adding. Now each pass **multiplies** the chair number by 3: 1, 3, 9, 27, 81, and on 101 places the next is 243 - 202 = 41. Where is it after 100 passes? The number 3^100 has 48 digits, and nobody wants to do 100 passes.

The trick: square. From 3^1 you get 3^2, from that 3^4, 3^8, 3^16, 3^32 and 3^64, always with the remainder at once. Then 100 = 64 + 32 + 4, so you multiply just these three.

![Slow motion in seven steps. The second row fills with 3, 9, 81, 97, 16, 54 and 88. At 3^4 the result becomes 81, at 3^32 it becomes 31, and at 3^64 it becomes 1](./figures/power.svg)

*Figure 10: No number on the way is larger than 100 x 100. The result changes only where the exponent has a 1 in binary: 100 is 1100100. Values from build/step3.py.*

The same steps as text, one line per digit of the exponent, from the last to the first:

```text
$ python3 step3.py
3^1   leaves   3   skip      result   1
3^2   leaves   9   skip      result   1
3^4   leaves  81   take it   result  81
3^8   leaves  97   skip      result  81
3^16  leaves  16   skip      result  81
3^32  leaves  54   take it   result  31
3^64  leaves  88   take it   result   1
3^100 on 101 places: 1
```

By hand, the three lines that count: 81 is taken. 81 x 54 = 4,374 = 43 x 101 + 31. 31 x 88 = 2,728 = 27 x 101 + 1. Six squarings and three multiplications, instead of 99. (The program squares once more at the end, for nothing.) For an exponent with 2,048 bits it's 2,047 squarings and, if half of the bits are 1, about 1,024 multiplications. Nobody could make 2^2048 steps.

**With a secret exponent this loop leaks.** It does the extra multiplication only where a bit is 1, and whoever measures the time or the power of the chip can learn about the bits. Libraries such as OpenSSL have a version that does the same work for each bit (`BN_mod_exp_mont_consttime`). Python's `pow` makes no such promise.

Sources: [[12]](#r12)[[13]](#r13)

<a id="pw-14"></a>
## `PW-14` Extended Euclidean Algorithm
<!-- Powers & Exponents |  | How to find the inverse without trying, and how many steps it takes -->
On 101 chairs with the rule 37, after how many passes does the bowl come to chair 1? Trying takes up to 100 passes. Euclid finds it on the way, if you write down for each remainder **how many times 37 it is**.

| Division | What's left | times 37, on 101 places | Check |
|---|---:|---:|---|
| start | 101 | 0 | 0 x 37 is chair 0, the same as 101 |
| start | 37 | 1 | 1 x 37 |
| 101 = 2 x 37 + 27 | 27 | 0 - 2 x 1 = -2 | -74 + 101 = 27 |
| 37 = 1 x 27 + 10 | 10 | 1 - 1 x (-2) = 3 | 111 - 101 = 10 |
| 27 = 2 x 10 + 7 | 7 | -2 - 2 x 3 = -8 | -296 + 303 = 7 |
| 10 = 1 x 7 + 3 | 3 | 3 - 1 x (-8) = 11 | 407 - 404 = 3 |
| 7 = 2 x 3 + 1 | 1 | -8 - 2 x 11 = **-30** | -1,110 + 1,111 = 1 |

The number of times is always calculated like the remainder itself: the second last minus the quotient times the last. -30 passes are the same as 101 - 30 = **71**. Check it: 37 x 71 = 2,627 = 26 x 101 + 1. **calc**

If Euclid ends on something larger than 1, there's no inverse, and the program should say so instead of returning a number. How long does it take?

```text
$ python3 euclid.py
bits  average  formula  most possible
  32     18.8     18.7      45
  64     37.4     37.4      91
1024    597.8    598.2    1474
2048   1196.3   1196.4    2949
```

On average 0.58 divisions per bit, by the formula 12 ln 2 / π² times the natural logarithm of the number. The slowest pairs are neighbors in the Fibonacci numbers 1, 2, 3, 5, 8, 13, where each quotient is only 1. Even for 2,048 bits it's never more than 2,949 divisions. That's what makes the third case of this page possible.

Sources: [[1]](#r1)

<a id="pw-15"></a>
## `PW-15` Fermat's & Euler's Theorems
<!-- Powers & Exponents |  | Why exponents have a clock of their own, one place shorter -->
In the slow motion, 3^100 on 101 places was 1. That's no accident. **Fermat's little theorem**: if p is prime and doesn't divide a, then a^(p - 1) leaves 1 on p places.

You can see why at the table with 13 chairs. The rule 4 reaches each chair from 1 to 12 exactly once, in another order:

| Passes | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Chair | 4 | 8 | 12 | 3 | 7 | 11 | 2 | 6 | 10 | 1 | 5 | 9 |

So the product of the second row equals 1 x 2 x ... x 12. But that row is also (4 x 1) x (4 x 2) x ... x (4 x 12), that is 4^12 times the same product. That product isn't 0, so it can be divided away, and 4^12 leaves 1.

- **Exponents run on p - 1 places.** On 13 places a^12 is 1, so 12 can be taken off as often as you like: 3^100 = 3^(8 x 12 + 4), which is 3^4 = 81 = 6 x 13 + 3. So 3. The common mistake is to reduce the exponent by 13.
- **A second way to the inverse.** a x a^(p - 2) = a^(p - 1) = 1, so a^(p - 2) is the inverse: 4^11 leaves 10. It works only on a prime.
- **Euler's version for every modulus.** Count the numbers below n that are coprime to n, and call it φ(n), "phi of n". Then a^φ(n) leaves 1 for each a that's coprime to n. φ(12) = 4: Smilla's rules 1, 5, 7 and 11. For a prime it's p - 1, and for two different primes multiplied (p - 1) x (q - 1), so φ(221) = 12 x 16 = 192.

**calc**. This is the engine of the next topics: prime tests look for a number that breaks Fermat's rule, and RSA uses Euler's to come back to where it started.

<a id="pt-16"></a>
## `PT-16` Miller-Rabin Test
<!-- Finding Large Primes | A witness is enough | How to prove a number composite without finding a divisor -->
Fermat's rule turned around is a test. Take a base, calculate a^(n - 1), and if it isn't 1, then n is composite. You know it for certain, and you haven't seen a single divisor.

But some composite numbers pretend. 561 = 3 x 11 x 17 passes this test for **every** base that's coprime to it. Such numbers are called **Carmichael numbers**, and there are infinitely many. So Gary Miller and Michael Rabin look at the way as well, not only at the end. n - 1 is even, so halve the exponent until it's odd, and get back to n - 1 by squaring. On a prime p, only two numbers leave 1 when squared: 1 and p - 1. If the square of y leaves 1, then p divides (y - 1) x (y + 1), and a prime has to divide one of the two.

That's the whole test: on a prime n, the row of squares either **starts with 1**, or **shows n - 1 before its last place**. If neither happens, n is composite.

![Two rows of squarings with base 2. For 101: 10, then 100, then 1. For 561: 263, 166, 67, 1, 1. The 100 is green, the 67 is red](./figures/miller.svg)

*Figure 11: 561 ends on 1 like a prime, and still gives itself away: in front of the first 1 stands 67 instead of 560. Values from miller.py.*

A base that proves n composite in this way is a **witness**. If n is composite and the base sees nothing, it's fooled:

```text
$ python3 miller.py
n = 101, base 2: n - 1 = 25 * 2^2, powers [10, 100, 1], no witness
n = 561, base 2: n - 1 = 35 * 2^4, powers [263, 166, 67, 1, 1], witness
n = 561, base 50: n - 1 = 35 * 2^4, powers [560, 1, 1, 1, 1], no witness
561: Fermat's test is fooled by 320 of 560 bases, Miller-Rabin by 10: [1, 50, 101, 103, 256, 305, 458, 460, 511, 560]
worst odd composite below 3,000: 9, fooled by 25.0% of its bases
...
```

- **With random bases**, a composite number survives one round with a chance of at most 1/4, whatever the number is. The 9 reaches that bound, most numbers stay far below it: 561 fools 10 bases of 560. After 64 rounds the chance is at most 4^-64 = 2^-128, and that's what OpenSSL promises for numbers up to 2,048 bits.
- **With fixed bases it's a proof, up to a limit.** Jonathan Sorenson and Jonathan Webster showed in 2015 that the smallest composite that fools the first 12 primes, 2 to 37, is 318,665,857,834,031,151,167,461. That's above 2^64, so these 12 bases settle every 64-bit number. Fewer aren't enough if they're the first primes: 3,825,123,056,546,413,051 fools all from 2 to 31, and only 37 finds it. Jim Sinclair's seven bases, 2, 325, 9375, 28178, 450775, 9780504 and 1795265022, also cover 64 bits. They rest on a list of all composites below 2^64 that fool base 2.
- **Never fixed bases for numbers that a stranger chose.** Above the limit, composites can be built that fool known bases. In 2018 Martin Albrecht and colleagues did that to real libraries: GNU GMP, with the recommended minimum of rounds, always accepted 1,024-bit composites that they had made. Go's documentation says that its test isn't suitable for such numbers. Random bases, chosen after the number is known, keep the 1/4.

Sources: [[2]](#r2)[[14]](#r14)[[15]](#r15)[[16]](#r16)[[17]](#r17)[[18]](#r18)

<a id="pt-17"></a>
## `PT-17` Prime Density & Cost
<!-- Finding Large Primes |  | How many numbers you try until one is prime, and what each way costs -->
Nobody calculates a large prime. You draw random odd numbers of the right length and test each one until one passes. That only works because primes don't get rare quickly. Near x, about one number in ln x is prime (ln is the natural logarithm), and among the odd ones it's two in ln x.

For 1,024 bits, by hand: ln(2^1024) = 1,024 x 0.6931 = 709.8. The numbers with exactly 1,024 bits lie between half of that and 2^1024, and their mean logarithm is 0.3 smaller, 709.5. Half of it is **355 tries** on average. **calc**

![A straight line from about 11 tries at 32 bits to 710 at 2,048 bits. Dots for measured values lie on it up to 512 bits. 1,024 bits are marked with 355 tries](./figures/density.svg)

*Figure 12: Twice the length needs only twice the tries. Dots measured by density.py with 100 to 1,000 primes each, line from the formula. At 512 bits the scatter is about 10 %.*

These are averages. In about one search of 20, a prime takes three times as long. And most tries are cheap: after dividing by the primes below 2,000, only about 15 % are left for the expensive test. For 1,024 bits that's about 53 powers.

Which way is the fastest for a number that fits in 64 bits? A prime is the worst case for trial division, because no divisor ends the search early:

```text
$ python3 speed.py
...
proving that a number is prime    trial division   divisions   12 bases
  65521                  16 bits         220 ns          127     2.5 us
  16777213               24 bits         3.4 us        2,047     4.4 us
  4294967291             32 bits        53.8 us       32,767     6.1 us
  1099511627689          40 bits       857.0 us      524,287    10.1 us
  281474976710597        48 bits        13.8 ms    8,388,607    12.9 us
  72057594037927931      56 bits       223.8 ms   134,217,727    15.7 us
  9223372036854775783    63 bits         2.52 s   1,518,500,249    14.9 us
counting all primes below
    100,000,000   bytes   100 MB              5,761,455 primes     327 ms,  56.8 ns per prime
    100,000,000   blocks  128 KiB at a time   5,761,455 primes     184 ms,  31.9 ns per prime
  1,000,000,000   blocks  128 KiB at a time  50,847,534 primes    1935 ms,  38.1 ns per prime
```

![Two lines over the length of the prime, with a logarithmic time axis. Trial division climbs steadily from below a microsecond to seconds at 63 bits. Miller-Rabin stays between 2 and 16 microseconds. They cross near 25 bits](./figures/cost.svg)

*Figure 13: Eight more bits cost trial division 16 times the work, and Miller-Rabin a few more squarings. They meet near 25 bits, at about 30 million. Measured by speed.py, the axis is logarithmic.*

The sieve wins where you want them **all**: for all primes below a billion it needs 38.1 ns per prime, while one test with 12 bases takes 14.9 us at 63 bits. In the photo is its ancestor, a machine from the days before computers.

![Wooden box with loops of white film hanging over a metal roller. Round holes are punched along each strip, and wooden weights pull the loops tight](./figures/lehmer-sieve.jpg)

*Figure 14: Look at the holes. Each loop of film is a round table of its own: its length is the modulus, and its holes are the remainders that are allowed. All loops turn together, and where holes line up in all of them, a number fits all conditions at once. Derrick H. Lehmer's sieve of 16 mm film, 1936, which searched for the factors of large numbers. Photo: Marcin Wichary from San Francisco, Calif., [CC BY 2.0](https://creativecommons.org/licenses/by/2.0), [source](https://commons.wikimedia.org/wiki/File:Computer_History_Museum_%284145886786%29.jpg). Scaled down.*

Sources: [[2]](#r2)[[19]](#r19)[[20]](#r20)

<a id="rk-18"></a>
## `RK-18` Modulo Bias
<!-- Randomness & Keys | When all chairs should be equal | Why rand() % n prefers some results, and how to stop it -->
You want a random number below 100 and have a random byte, 0 to 255. `byte % 100` looks fair and isn't. Two full rounds use up 0 to 199. The third round breaks off at 255, so the chairs 0 to 55 are served a third time.

![Bars for the results 0 to 99. The first 56 are three high, the others two high](./figures/bias.svg)

*Figure 15: The results 0 to 55 come up 1.5 times as often as the others. Counted over all 256 bytes by bias.py.*

```text
$ python3 bias.py
random values   % n            the first results come up   the others      odds
256             100            0 to 55                  3x           2x   1.5000000
256             62             0 to 7                   5x           4x   1.2500000
32,768          52             0 to 7                 631x         630x   1.0015873
4,294,967,296   52             0 to 47            82,595,525x   82,595,524x   1.0000000
4,294,967,296   3,000,000,000  0 to 1,294,967,295       2x           1x   2.0000000
a byte below 100: throw away 200 to 255, keep 78.1% of the bytes, 1.28 bytes per result
x -> (5x + 3) % 16: 8 11 10 5 12 15 14 9 0 3 2 13 4 7 6 1
their last bits:    0  1  0 1  0  1  0 1 0 1 0  1 0 1 0 1
```

- **Read the columns.** With 32 random bits and 52 cards the difference is 1 in 82 million, and no game will ever notice it. But C only promises that `rand()` reaches 32,767. And the last row shows that many bits don't help if n is large too: there the first 1.3 billion results come up twice as often as the other 1.7 billion.
- **The cure: throw away the broken round.** Draw again until the number is below the last full round. Python's `random` draws exactly as many bits as n needs and repeats while the result is n or more. In the worst case that's two draws on average.
- **For passwords and keys**, use the function made for it: `secrets.randbelow(n)` in Python. Fair odds alone don't make a number unpredictable.

**Remainders make the random numbers, too.** The last two lines come from a **linear congruential generator**: multiply, add, take the remainder. With good constants it visits every place once before it repeats. Java's `java.util.Random` is one, with 2^48 places. Its weakness is in the last line: with a power of two as the modulus, the last bit simply alternates, 0, 1, 0, 1. So Java hands out the upper bits. And whoever sees a few outputs can calculate the next ones, so it's never for secrets.

Sources: [[8]](#r8)[[21]](#r21)[[22]](#r22)

<a id="rk-19"></a>
## `RK-19` RSA in Small Numbers
<!-- Randomness & Keys |  | How two primes make a lock that everybody can close and only one can open -->
> **A toy.** Everybody can split 221 in their head. Real RSA uses primes with 1,024 bits or more, random padding around each message, and code that hides its timing. For anything that matters take a tested library, such as `cryptography` for Python or libsodium for C, and never this code.

Ana wants everybody to be able to send her a secret number. She picks two primes, 13 and 17, and keeps them to herself.

1. She multiplies them: n = 221. That's the number of chairs, and it's public.
2. She picks e = 5, also public. It has to be coprime to φ(221) = 12 x 16 = 192.
3. She calculates the inverse of 5 on 192 places: d = 77, because 5 x 77 = 385 = 2 x 192 + 1. That's her private key.
4. Ben wants to send 100. He calculates 100^5, which leaves **172** on 221 places, and sends that.
5. Ana calculates 172^77 and gets **100** back.

| Number | Value | Who knows it |
|---|---|---|
| n, e | 221, 5 | everybody |
| the secret on its way | 172 | everybody who listens |
| p, q, φ(n), d | 13, 17, 192, 77 | only Ana |

**Why it comes back.** Ana's result is 100^(5 x 77) = 100^385 = 100 x (100^192)^2. By Euler's theorem 100^192 leaves 1, so 100 is left. (For the few messages that share a divisor with 221 it works too, by the same reasoning on 13 and on 17 separately. The program tries all 221.)

**Why nobody else can do it.** For d you need 192, and for 192 you need 13 and 17. With 221 anybody finds them. With a product of 617 digits, no known method on today's computers does it in any useful time, although testing and multiplying the two primes takes only moments. Nobody has proven that it must stay so.

- **Two small clocks instead of one large.** Ana may calculate on 13 and on 17 places and put the two results together, by the **Chinese remainder theorem**: a pair of remainders on 13 and 17 places fits exactly one number below 221. For real keys the numbers and the exponents are then half as long. A multiplication costs a quarter and there are half as many, so each power costs 1/8, and both together 1/4. **calc**
- **The accident of the two clocks.** The key also signs: Ana calculates 100^77, that's 172 again, and everybody can check that 172^5 leaves 100. If a bug or a voltage dip spoils only the half on 17 places, say 3 instead of 2, she sends the signature 3. Then 3^5 - 100 = 143, and gcd(143, 221) = **13**: one wrong signature gives away the key to everybody who knows the message. Dan Boneh, Richard DeMillo and Richard Lipton found this kind of attack in 1997, with a right and a wrong signature of the same message. Arjen Lenstra saw that the wrong one is enough. So check the signature with the public key before it leaves the house.
- **What the toy leaves out.** The same message always becomes the same secret, and 25 of the 221 messages don't change at all, such as 0, 1 and 220. That's one reason for the padding. Real keys and protocols are a subject of their own: [Public-Key Cryptography](../../../security/cryptographic-primitives/public-key-cryptography/README.md).

Sources: [[12]](#r12)[[31]](#r31)

<a id="rc-20"></a>
## `RC-20` OpenSSL's Endless Loop, 2022
<!-- Real Cases | A number that wasn't prime, primes with a pattern, and primes used twice | How one certificate could occupy a processor core forever -->
**What people saw.** On March 15, 2022, OpenSSL published CVE-2022-0778, severity high. A crafted certificate could make a program loop forever. Certificates are read before their signature is checked, so anybody could send one: to clients that read a server's certificate, to servers that ask clients for one, and to hosting companies and certificate authorities that accept them. Affected were the versions 1.0.2, 1.1.0, 1.1.1 and 3.0. Tavis Ormandy of Google had reported it on February 24. The advisory names no attack that had happened.

**What happened inside.** Some certificates carry a point of an elliptic curve in a short form. To unpack it, OpenSSL needs a square root on p places: which number, multiplied by itself, leaves a? The function `BN_mod_sqrt` finds it with the method of Tonelli and Shanks, and says in a comment that p must be prime. But p came out of the certificate, and nobody tested it.

**The cause** is this loop, in OpenSSL 1.1.1m, shortened by its error handling:

```c
i = 1;                               /* find smallest i such that b^(2^i) = 1 */
BN_mod_sqr(t, b, p, ctx);
while (!BN_is_one(t)) {
    i++;
    if (i == e) { goto end; }        /* not a square */
    BN_mod_mul(t, t, t, p, ctx);
}
```

On a prime, the 1 always comes before i reaches e, or a isn't a square. On a composite p, e can already be 1. Then i is 2 when it's first compared, runs past, and never meets e again. It takes no long number. A port of the function to Python hangs on p = 65 = 5 x 13:

```text
$ python3 loop.py
11 primes, every a: 729 roots found, before = after, no endless loop
composite p below 1,500 that hang: [65, 161, 185, 209, 217, 305, 329, 377, 425, 473, 481, 497, 545, 553, 649, 665, 689, 697, 713, 737, 785, 793, 817, 833, 905, 913, 1001, 1025, 1057, 1073, 1081, 1121, 1145, 1169, 1177, 1241, 1265, 1273, 1313, 1337, 1385, 1393, 1417, 1441, 1457]
p = 65, a = 14
  outer loop, turn 1: e = 6, b = 14
  outer loop, turn 2: e = 1, b = 9
  inner loop: i = 1: t = 16, i = 2: t = 61, i = 3: t = 16, i = 4: t = 61, i = 5: t = 16, i = 6: t = 61 ...
before the repair: never ends (stopped by hand at i = 1001, while e = 1)
after the repair:  error: not a square
```

![Circles with the numbers 9, 16 and 61. An arrow leads from 9 to 16, one from 16 to 61, and one from 61 back to 16](./figures/loop.svg)

*Figure 16: 61 x 61 = 3,721 = 57 x 65 + 16. The squares go round between two chairs, as the bowl did between three. Values from loop.py.*

**What was changed.** The loop became `for (i = 1; i < e; i++)`, and after it stands `if (i >= e)` with the error "not a square". It ends for every input. OpenSSL 1.1.1n and 3.0.2 came out on the same day.

**The rule.** A loop whose end rests on a mathematical fact needs that fact checked, or a limit. Compare with `<`, not with `==`. In the language of the table: the program waited for the bowl to come to chair 1, and somebody had sent it a table with the wrong number of chairs.

Sources: [[23]](#r23)[[24]](#r24)[[25]](#r25)

<a id="rc-21"></a>
## `RC-21` ROCA & Estonia's Identity Cards, 2017
<!-- Real Cases |  | Primes that were prime, and still betrayed themselves -->
**What people saw.** On August 30, 2017, a researcher told Estonia that the chips of its identity cards had a flaw. About 800,000 cards issued since October 2014 were affected, in a country where the card signs contracts and opens the health system. No misuse was known.

**What happened inside.** The chips came from Infineon, and their software made RSA keys on the card. Researchers at Masaryk University in Brno and their colleagues looked at many such keys and found that all the primes had the form

`p = k x M + (65537^a on M places)`

where M is the product of the first primes, for 512-bit keys the first 39: 2 x 3 x 5 x ... x 167. The authors think it was most likely done for speed: a number like that is never divisible by a small prime, so fewer candidates fail the test. But only k and a are random. For a prime of 256 bits, k has 37 bits and a has 62, together 99.

![Two circles with 37 chairs. Left, all chairs except 0 are in use. Right, only the chairs 1, 10 and 26](./figures/roca.svg)

*Figure 17: On 37 places, the powers of 65537 only reach 1, 10 and 26. Every prime from such a chip sat on one of these three chairs, and so did the product of two. Computed by roca.py.*

The small primes behave like tables with a stuck bowl, and there are 39 of them. So the public key alone betrays the chip:

```text
$ python3 roca.py
remainders that a power of 65537 can leave:
  mod 11: 2 of 10   [1, 10]
  mod 13: 6 of 12   [1, 3, 4, 9, 10, 12]
  mod 37: 3 of 36   [1, 10, 26]
a prime made this way: 256 bits, but only 37 + 62 = 99 of them are chosen
weak keys with the pattern:   20 of 20
random keys with the pattern: 0 of 200
a random key passes this check once in 2^28
```

This check looks at one small prime after the other, and a random key passes it once in 2^28. The paper asks for more, for one exponent a that fits all 39 at once, and gives 1 in 2^154.

And it opens the key. A method by Don Coppersmith calculates a whole prime from half of its bits. Whoever guesses a knows p on M places, and that's enough bits. The authors found a smaller M that still gives enough, so that few enough guesses are left. The paper's worst case is 97 days of one processor core for a key of 1,024 bits and 141 years for 2,048 bits, on average half of that, and the work can be split over many machines.

| 2017 to 2018 | |
|---|---|
| January, February 1 | flaw found, Infineon informed |
| August 30 | Estonia informed |
| October 16 | flaw made public, without the method |
| October 30 | paper published |
| November 3 | Estonia blocks the certificates of 740,000 cards. They can be updated online |
| April 1, 2018 | certificates that weren't updated are revoked. 494,000 cards had been renewed, 354,000 of them from home |

**What was changed.** The new certificates use another kind of key, on elliptic curves, made by another part of the chip's software. Estonia's report counts about 800,000 affected cards and 740,000 blocked ones. The researchers' own count of about 760,000 is another thing: all the weak keys that they had found, in any country and product.

**The rule.** "Is it prime?" isn't the only question about a prime for a key. It also has to be drawn from **all** primes of its length. These primes sat at the round table like everybody else, but always on the same few chairs.

Sources: [[26]](#r26)[[27]](#r27)[[28]](#r28)

<a id="rc-22"></a>
## `RC-22` Shared Prime Factors, 2012 to 2026
<!-- Real Cases |  | How Euclid's algorithm opened 64,000 servers without splitting a single key -->
**What people saw.** In 2012 Nadia Heninger, Zakir Durumeric, Eric Wustrow and J. Alex Halderman collected public keys from the whole internet. With an older collection added, they had 11,170,883 different RSA numbers from web and SSH servers. (SSH is the usual way to log in to a distant machine.) From them they calculated the private keys of 0.50 % of the web servers with encryption, 64,081 machines, and of 0.03 % of the SSH servers.

**What happened inside.** Splitting one such number is hopeless. But if two keys share a prime, no splitting is needed. Look at figure 7 again: 221 and 299 are the public numbers of two people who don't know each other, and four divisions show the 13 that both use. Then 221 / 13 = 17, and the first key is open. The second one too.

**The cause** was a lack of randomness. Nearly all of the affected machines were small devices without screen and keyboard, such as routers and firewalls. They often made their key when they were first switched on, when the system had hardly collected anything random. Two devices then drew the same first prime. A moment later something differed, such as the clock, and the second prime was another one. So the keys looked different, and shared a factor.

```mermaid
flowchart LR
  S["two routers,<br/>first start,<br/>same inner state"] --> P["both draw<br/>p = 13"]
  P --> A["router A draws<br/>q = 17"] --> NA["public key 221"]
  P --> B["router B, a moment<br/>later, draws q = 23"] --> NB["public key 299"]
  NA --> G["gcd(221, 299) = 13"]
  NB --> G
```

*Figure 18: One shared draw is enough. The numbers are the toy numbers of this page.*

**How 62 trillion pairs were compared.** 11,170,883 keys make about 6 x 10^13 pairs, at 15 µs for each gcd nearly 30 years. **calc** The authors calculated one gcd per key instead of one per pair: each key N against the product of all the others. They multiplied everything into one huge number and took its remainder modulo N x N, in the form of a tree that shares the work. That remainder divided by N is the product of the others, on N places. With three small keys:

```text
$ python3 batch.py
all keys multiplied: 38,920,531
router A  221: the others leave 195, gcd 13
router B  299: the others leave 104, gcd 13
another   589: the others leave 111, gcd 1
```

For 11 million keys it took 1.3 hours on rented computers, for about 5 dollars. It found 2,314 primes that divided 16,717 different keys. A second team, with Arjen Lenstra, published the same discovery in the same year: 2 of every 1,000 RSA numbers in its collection offered no security.

**What was done.** The authors wrote to the makers of the devices that they could identify, and opened a website where people could test their own keys.

**Another flaw at the same place, 2026.** In June 2026, Trail of Bits and Hanno Böck described "short-sleeve" keys. No prime is shared here. Blocks of zeros stand at regular distances in the numbers, and that lets each key be split on its own. The researchers recovered 603 RSA keys made by old versions of the file server CompleteFTP, where a mistake with number types let the random bits fill only a part of each block, and 26 more of unknown origin. Since version 12.1.0 the program leaves the making of RSA keys to the library of .NET, and its maker offers a tool that checks old keys.

**The rule.** Every bit of a prime for a key must be random. With too little randomness somebody else draws the same prime, or the pattern gives it away. Two families bought their tables in different shops, and both have thirteen chairs.

Sources: [[29]](#r29)[[30]](#r30)[[35]](#r35)

# Build your own
A toolbox for numbers on a round table, in six small files of Python. It needs nothing but the standard library. Save the files under the names `step1.py` to `step6.py` in one folder, because later ones use earlier ones. Open a terminal in that folder and type what stands after the `$`.

<a id="by-23"></a>
## `BY-23` Number Toolbox in Six Steps
<!-- Build Your Own | From the bowl to a key | gcd, inverse, power, prime test, check digits and a toy key -->
**Step 1: the table.** `served` passes the bowl, `gcd` knows the answer without passing.

```python
"""Step 1: the round table. Who gets the bowl?"""

def served(seats, rule):
    """The seats that get the bowl, in order, starting at seat 0."""
    got, seat = [], 0
    while seat not in got:
        got.append(seat)
        seat = (seat + rule) % seats
    return got

def gcd(a, b):
    """Euclid: the largest number that divides both."""
    while b:
        a, b = b, a % b
    return abs(a)

if __name__ == "__main__":
    for seats in (12, 13):
        for rule in range(1, seats):
            got = served(seats, rule)
            assert len(got) == seats // gcd(seats, rule)
            print(f"{seats} seats, rule {rule:2}: {len(got):2} fed   {' '.join(map(str, got))}")
```

```text
$ python3 step1.py
12 seats, rule  1: 12 fed   0 1 2 3 4 5 6 7 8 9 10 11
12 seats, rule  2:  6 fed   0 2 4 6 8 10
12 seats, rule  3:  4 fed   0 3 6 9
12 seats, rule  4:  3 fed   0 4 8
12 seats, rule  5: 12 fed   0 5 10 3 8 1 6 11 4 9 2 7
...
```

**Step 2: the inverse.** Euclid again, with the second column of [Extended Euclidean Algorithm](#pw-14). It refuses where there's no answer.

```python
"""Step 2: the inverse, the step that undoes a multiplication."""

def inverse(a, n):
    """The x between 0 and n with a * x % n == 1."""
    if n < 2:
        raise ValueError("a clock needs at least 2 places")
    old, new = n, a % n
    x_old, x_new = 0, 1                 # always true: a * x_new leaves the remainder new
    while new:
        times = old // new
        old, new = new, old - times * new
        x_old, x_new = x_new, x_old - times * x_new
    if old != 1:
        raise ValueError(f"{a} has no inverse on {n} places, both are divisible by {old}")
    return x_old % n

if __name__ == "__main__":
    assert inverse(3, 13) == 9 and inverse(37, 101) == 71
    print("13 seats:", {a: inverse(a, 13) for a in range(1, 13)})
    for a, n in ((37, 101), (4, 12)):
        try:
            print(f"inverse of {a} on {n} places: {inverse(a, n)}")
        except ValueError as problem:
            print("refused:", problem)
```

```text
$ python3 step2.py
13 seats: {1: 1, 2: 7, 3: 9, 4: 10, 5: 8, 6: 11, 7: 2, 8: 5, 9: 3, 10: 4, 11: 6, 12: 12}
inverse of 37 on 101 places: 71
refused: 4 has no inverse on 12 places, both are divisible by 4
```

**Step 3: the power.** The loop looks at the last binary digit of the exponent and then drops it. The output is the one in [Exponentiation by Squaring](#pw-13). The last line of the program compares 26,100 powers with Python's own.

```python
"""Step 3: a power by squaring."""

def power(base, exponent, n, show=False):
    """base ** exponent % n, without ever holding a large number."""
    if exponent < 0 or n < 1:
        raise ValueError("needs an exponent from 0 and a clock from 1")
    result, square, worth = 1 % n, base % n, 1
    while exponent:
        if exponent % 2:                # the last binary digit is 1: this square is needed
            result = result * square % n
        if show:
            print(f"{base}^{worth:<3} leaves {square:3}   {'take it' if exponent % 2 else 'skip   '}   result {result:3}")
        square = square * square % n
        exponent, worth = exponent // 2, worth * 2
    return result

if __name__ == "__main__":
    print("3^100 on 101 places:", power(3, 100, 101, show=True))
    assert all(power(a, b, n) == a ** b % n for a in range(30) for b in range(30) for n in range(1, 30))
```

**Step 4: the prime test.** 12 bases, proven below 3.18 x 10^23. Above that it refuses, instead of guessing.

```python
"""Step 4: is it prime? Proven for every number below 318665857834031151167461."""
from step3 import power

BASES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)

def is_witness(a, n):
    """True if a proves that the odd number n is composite."""
    odd, halvings = n - 1, 0
    while odd % 2 == 0:
        odd, halvings = odd // 2, halvings + 1
    x = power(a, odd, n)
    if x in (1, n - 1):
        return False
    for _ in range(halvings - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

def is_prime(n):
    if n < 2:
        return False
    for p in BASES:
        if n % p == 0:
            return n == p
    if n >= 318665857834031151167461:
        raise ValueError("too large: these 12 bases are proven only below 3.18 * 10^23")
    return not any(is_witness(a, n) for a in BASES)

if __name__ == "__main__":
    print("primes below 1,000,000:", sum(map(is_prime, range(1_000_000))))
    for n in (561, 1_000_000_007, 3825123056546413051, 2**64 - 59, 2**64 - 57):
        found = [a for a in BASES if n % a and is_witness(a, n)]
        print(f"{n}: {'prime' if is_prime(n) else 'composite'}, witnesses {found or 'none'}")
```

```text
$ python3 step4.py
primes below 1,000,000: 78498
561: composite, witnesses [2, 5, 7, 13, 19, 23, 29, 31, 37]
1000000007: prime, witnesses none
3825123056546413051: composite, witnesses [37]
18446744073709551557: prime, witnesses none
18446744073709551559: composite, witnesses [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
```

The first number is the known count, 78,498. The third is the one that only the base 37 finds.

**Step 5: check digits.** The pattern in front of each sum is as important as the sum: it refuses letters, line breaks and empty text. For an IBAN, `00`, `01` and `99` are refused, because they leave the same remainder as `97`, `98` and `02`, and only those three are ever issued.

```python
"""Step 5: check digits of books and bank accounts."""
import re

def isbn10(text):
    s = text.replace("-", "")
    if not re.fullmatch("[0-9]{9}[0-9X]", s):
        return False
    digits = [10 if c == "X" else int(c) for c in s]
    return sum((10 - i) * d for i, d in enumerate(digits)) % 11 == 0

def isbn13(text):
    s = text.replace("-", "")
    return bool(re.fullmatch("[0-9]{13}", s)) and sum((1, 3)[i % 2] * int(c) for i, c in enumerate(s)) % 10 == 0

def iban_remainder(text):
    s = text.replace(" ", "")
    if not re.fullmatch("[A-Z]{2}[0-9]{2}[A-Z0-9]{11,30}", s):
        raise ValueError("not the form of an IBAN")
    remainder = 0
    for c in s[4:] + s[:4]:                          # country and check digits go to the end
        for digit in str(int(c, 36)):                # A is 10, B is 11 ... Z is 35
            remainder = (remainder * 10 + int(digit)) % 97
    return remainder

def iban(text):
    try:
        return iban_remainder(text) == 1 and text.replace(" ", "")[2:4] not in ("00", "01", "99")
    except ValueError:
        return False

if __name__ == "__main__":
    for check, text in ((isbn10, "026204630X"), (isbn10, "026240630X"), (isbn13, "9780262046305"),
                        (isbn13, "9780262046350"), (iban, "DE89 3704 0044 0532 0130 00"),
                        (iban, "DE89 3704 0044 0523 0130 00"), (iban, "DE89 3704 0044 0532 0180 00")):
        print(f"{check.__name__:7} {text:28} {'accepted' if check(text) else 'refused'}")
```

```text
$ python3 step5.py
isbn10  026204630X                   accepted
isbn10  026240630X                   refused
isbn13  9780262046305                accepted
isbn13  9780262046350                accepted
iban    DE89 3704 0044 0532 0130 00  accepted
iban    DE89 3704 0044 0523 0130 00  refused
iban    DE89 3704 0044 0532 0180 00  refused
```

Two things are missing for real use: the length that each country prescribes, and the question whether the account exists.

**Step 6: a key.** All tools together, in 15 lines. The warning in [RSA in Small Numbers](#rk-19) belongs to it: the primes are tiny, nothing is padded, and the time of `power` depends on the secret exponent.

```python
"""Step 6: RSA with two-digit primes. A TOY: anybody can find 13 and 17."""
from step1 import gcd
from step2 import inverse
from step3 import power

p, q, e = 13, 17, 5
n, phi = p * q, (p - 1) * (q - 1)
assert gcd(e, phi) == 1
d = inverse(e, phi)
print(f"public: n = {n}, e = {e}    private: d = {d}")

for message in (100, 7, 0, 220):
    secret = power(message, e, n)
    print(f"{message:3} -> {secret:3} -> {power(secret, d, n):3}")
assert all(power(power(m, e, n), d, n) == m for m in range(n))
```

```text
$ python3 step6.py
public: n = 221, e = 5    private: d = 77
100 -> 172 -> 100
  7 ->  11 ->   7
  0 ->   0 ->   0
220 -> 220 -> 220
```

The page's other programs print its tables: `languages.py`, `iban.py`, `sieve_facts.py`, `divide.py`, `montgomery.py`, `euclid.py`, `miller.py`, `density.py`, `bias.py`, `roca.py`, `loop.py`, `batch.py`, and `speed.py` with `speed.c` for the times.

<a id="by-24"></a>
## `BY-24` Break It & Exercises
<!-- Build Your Own |  | Fool a prime test, open a key, and three exercises with answers -->
**Break it, first: believe in Fermat alone.** [break1.py](./build/break1.py) only looks at the end of the power, not at the way, and counts the composites that get through.

```text
$ python3 break1.py
 1 bases: 78 composites below 100,000 pass, the first [341, 561, 645]
 4 bases:  3 composites below 100,000 pass, the first [29341, 46657, 75361]
25 bases:  0 composites below 100,000 pass, the first []
561 against base 2, 5, 7: True   561 = 3 * 11 * 17
```

Against 561 more bases help only because one of them sooner or later shares a divisor with it. A Carmichael number made of three large primes passes nearly every base. In Miller-Rabin, at least 3 of 4 bases see through each of them.

**Break it, second: draw the same prime twice.** The numbers are those of figure 7. The attacker sees 221, 299, 5 and 172, and nothing else.

The program is [break2.py](./build/break2.py). Its heart is one line, `p = gcd(ana, ben)`. The rest is step 6 again.

```text
$ python3 break2.py
the wire carries 172
299 = 1 * 221 + 78
221 = 2 * 78 + 65
78 = 1 * 65 + 13
65 = 5 * 13 + 0
shared prime 13, so 221 = 13 * 17. Ana's secret d is 77, the message was 100
```

**Exercise 1.** A table has 30 chairs. Which rules feed everybody, and how many are there?

<details><summary>Answer</summary>

Those that share no divisor with 30 = 2 x 3 x 5. There are φ(30) = 1 x 2 x 4 = 8.

[exercise1.py](./build/exercise1.py) passes the bowl and compares: `[r for r in range(1, 30) if len(served(30, r)) == 30]`.

```text
$ python3 exercise1.py
8 rules: 1 7 11 13 17 19 23 29
```

</details>

**Exercise 2.** In Java or C, write a function that turns every hash into a bucket from 0 to n - 1. Test it with the lowest number of 32 bits.

<details><summary>Answer</summary>

Correct the remainder, not the hash. The same line works in Java and C, for n above 0:

```c
int bucket(int h, int n) { int r = h % n; return r < 0 ? r + n : r; }
```

[exercise2.py](./build/exercise2.py) plays that rule in Python and compares the result with Python's own `%`.

```text
$ python3 exercise2.py
h        C, Java    bucket    Python
-7            -7         3         3
-6            -6         4         4
7              7         7         7
0              0         0         0
-2147483648   -8         2         2
```

The short form `((h % n) + n) % n` is also right, as long as n is at most 2^30. Above that the sum can overflow in 32 bits.

</details>

**Exercise 3.** Try every single wrong digit and every swap of neighbors on the two book numbers and on the IBAN. What slips through? And how many swaps of two different digits does ISBN-13 miss in general?

<details><summary>Answer</summary>

Exactly one error slips through, the swap of the last two digits of the new book number. In general it's 10 of 90, the pairs that differ by 5.

[exercise3.py](./build/exercise3.py) builds every wrong text and asks the three checks of step 5. This line makes the swaps:

```python
swaps = [s[:i] + s[i + 1] + s[i] + s[i + 2:] for i in range(len(s) - 1) if s[i] != s[i + 1]]
```

```text
$ python3 exercise3.py
isbn10: 81 wrong digits, 9 swaps, missed nothing
isbn13: 117 wrong digits, 12 swaps, missed ['9780262046350']
iban: 180 wrong digits, 17 swaps, missed nothing
ISBN-13 misses 10 of 90 swaps of two different digits
```

</details>

# Reference
The errors, rules, words and sources of this page, for looking things up.

<a id="rf-25"></a>
## `RF-25` What People Get Wrong
<!-- Reference | For looking things up | Twelve sentences that sound right -->
| People say | Correct is |
|---|---|
| "`%` never returns a negative number." | Only in Python, for a positive modulus. C, Java, Go and JavaScript keep the sign of the left number. |
| "`Math.abs(hash) % n` is safe." | Not for the lowest number. Use `Math.floorMod`. |
| "The result is smaller than n, so nothing can overflow." | The product before the `%` can. |
| "Only at a prime table can a step be undone." | Adding can be undone at every table. Multiplying by every number except 0 can be undone only at a prime one. |
| "1 is a prime." | No. Then a number would have many splittings into primes. |
| "A number that passes Fermat's test is prime." | 561 passes it for all 320 bases that are coprime to it. |
| "Miller-Rabin is only probable." | For numbers below 3.18 x 10^23, twelve fixed bases are a proof. |
| "An error of 1/4 means that a quarter of its answers are wrong." | It's the upper bound for one base and the worst composite number. "Composite" is always right. |
| "Large primes are so rare that you can't find them." | One odd number in 355 is prime at 1,024 bits. |
| "`rand() % n` is random, so it's fair." | Only if n divides the number of possible values. |
| "A hash table needs a prime size." | It helps against patterns if the hash is weak. Tables that mix the hash first take a power of two. |
| "A right check digit means that the number exists." | It only means that it probably wasn't mistyped. |

Each row is worked out in its topic: **calc**, with the sources there.

<a id="rf-26"></a>
## `RF-26` Formulas & Glossary
<!-- Reference |  | The rules and words of this page on one screen -->
| Rule | Example |
|---|---|
| (a x b) mod n = ((a mod n) x (b mod n)) mod n, the same for + and - | 17 x 25 on 13 places: 4 x 12 = 48, so 9 |
| places reached by steps of a = n / gcd(a, n) | 12 / gcd(4, 12) = 3 |
| a has an inverse mod n exactly if gcd(a, n) = 1 | 4 x 10 = 40, 1 on 13 places |
| a^(p-1) = 1 mod p, for p prime and a not divisible by p | 3^100 = 1 on 101 places |
| a^φ(n) = 1 mod n if gcd(a, n) = 1, φ(pq) = (p - 1)(q - 1) | φ(221) = 192 |
| primes near x: one in ln x | 1 in 710 near 2^1024, 1 in 355 of the odd ones |
| error of Miller-Rabin after k random bases: at most 4^-k | k = 64: 2^-128 |

| Word | Meaning |
|---|---|
| **Carmichael number** | a composite that passes Fermat's test for every coprime base, such as 561 |
| **Certificate** | a file that says which key belongs to which website or person, signed by an authority |
| **Congruent**, ≡ | with the same remainder |
| **Coprime** | without a common divisor except 1 |
| **CVE** | the public list of security flaws, with a number for each |
| **Montgomery form** | a number multiplied by a power of two, so that no division by n is needed |
| **RSA** | a kind of key made from two secret primes |
| **Witness** | a base that proves a number composite |

<a id="rf-27"></a>
## `RF-27` Sources
<!-- Reference |  | Where every number comes from -->
| # | Source | Mark |
|---:|---|---|
| <a id="r1"></a>1 | Knuth, "The Art of Computer Programming", volume 2, 3rd edition, sections 4.5.2 and 4.5.3 (Euclid, the average number of steps) | `lit` |
| <a id="r2"></a>2 | OEIS A006880, number of primes below 10^n [link](https://oeis.org/A006880) | `read` |
| <a id="r3"></a>3 | Hakala, Walravens, "Using International Standard Book Numbers as Uniform Resource Names", RFC 3187, 2001 [link](https://www.rfc-editor.org/rfc/rfc3187.txt) (the check digit modulo 11) | `read` |
| <a id="r4"></a>4 | MIT Press, "Introduction to Algorithms", 4th edition [link](https://mitpress.mit.edu/9780262046305/introduction-to-algorithms/) (the ISBN) | `seen` |
| <a id="r5"></a>5 | SWIFT, IBAN Registry, the entry for Germany [link](https://www.swift.com/sites/default/files/files/iban-registry_1.pdf) | `read` |
| <a id="r6"></a>6 | Wikipedia, "International Bank Account Number", validation [link](https://en.wikipedia.org/wiki/International_Bank_Account_Number) | `read` |
| <a id="r7"></a>7 | Python 3.15, "Expressions" [link](https://docs.python.org/3.15/reference/expressions.html) | `read` |
| <a id="r8"></a>8 | ISO C11, draft N1570, 6.5.5 and 7.22.2 [link](https://www.open-std.org/jtc1/sc22/wg14/www/docs/n1570.pdf) | `read` |
| <a id="r9"></a>9 | Java Language Specification, SE 26, 15.17.3 [link](https://docs.oracle.com/javase/specs/jls/se26/html/jls-15.html) | `read` |
| <a id="r10"></a>10 | The Go Programming Language Specification, go1.27.0, integer operators [link](https://raw.githubusercontent.com/golang/go/go1.27.0/doc/go_spec.html) | `read` |
| <a id="r11"></a>11 | Apache Kafka 4.1.0, `Utils.toPositive` [link](https://raw.githubusercontent.com/apache/kafka/4.1.0/clients/src/main/java/org/apache/kafka/common/utils/Utils.java) | `read` |
| <a id="r12"></a>12 | Menezes, van Oorschot, Vanstone, "Handbook of Applied Cryptography", chapter 14, 1996 [link](https://cacr.uwaterloo.ca/hac/about/chap14.pdf) (Montgomery, powers, Chinese remainders) | `read` |
| <a id="r13"></a>13 | OpenSSL 3.5.0, `crypto/bn/bn_exp.c` [link](https://raw.githubusercontent.com/openssl/openssl/openssl-3.5.0/crypto/bn/bn_exp.c) | `read` |
| <a id="r14"></a>14 | Menezes, van Oorschot, Vanstone, "Handbook of Applied Cryptography", chapter 4, 1996 [link](https://cacr.uwaterloo.ca/hac/about/chap4.pdf) (Carmichael numbers, the bound 1/4) | `read` |
| <a id="r15"></a>15 | Sorenson, Webster, "Strong Pseudoprimes to Twelve Prime Bases", 2015 [link](https://arxiv.org/abs/1509.00864) | `read` |
| <a id="r16"></a>16 | "Deterministic variants of the Miller-Rabin primality test", the best known bases [link](http://miller-rabin.appspot.com/) | `read` |
| <a id="r17"></a>17 | Albrecht, Massimo, Paterson, Somorovsky, "Prime and Prejudice: Primality Testing Under Adversarial Conditions", 2018 [link](https://eprint.iacr.org/2018/749) | `read` |
| <a id="r18"></a>18 | OpenSSL 3.5, `BN_generate_prime` [link](https://docs.openssl.org/3.5/man3/BN_generate_prime/) and Go 1.27.0, `math/big/prime.go` [link](https://raw.githubusercontent.com/golang/go/go1.27.0/src/math/big/prime.go) | `read` |
| <a id="r19"></a>19 | Handbook of Applied Cryptography, chapter 4, section 4.4.1: random search for primes [link](https://cacr.uwaterloo.ca/hac/about/chap4.pdf) | `read` |
| <a id="r20"></a>20 | Williams, "Lehmer Sieves" [link](https://www.ed-thelen.org/comp-hist/Mike-Williams-Lehmer.html) | `read` |
| <a id="r21"></a>21 | CPython 3.15.0, `Lib/random.py`, `_randbelow_with_getrandbits` [link](https://raw.githubusercontent.com/python/cpython/v3.15.0/Lib/random.py) | `read` |
| <a id="r22"></a>22 | Java SE 26, `java.util.Random` [link](https://docs.oracle.com/en/java/javase/26/docs/api/java.base/java/util/Random.html) | `read` |
| <a id="r23"></a>23 | OpenSSL Security Advisory, March 15, 2022 [link](https://www.openssl.org/news/secadv/20220315.txt) | `read` |
| <a id="r24"></a>24 | OpenSSL, commit 3118eb64, "Fix possible infinite loop in BN_mod_sqrt()" [link](https://github.com/openssl/openssl/commit/3118eb64934499d93db3230748a452351d1d9a65.patch) | `read` |
| <a id="r25"></a>25 | OpenSSL 1.1.1m, `crypto/bn/bn_sqrt.c` [link](https://raw.githubusercontent.com/openssl/openssl/OpenSSL_1_1_1m/crypto/bn/bn_sqrt.c) | `read` |
| <a id="r26"></a>26 | Nemec, Sys, Svenda, Klinec, Matyas, "The Return of Coppersmith's Attack: Practical Factorization of Widely Used RSA Moduli", CCS 2017 [link](https://crocs.fi.muni.cz/_media/public/papers/nemec_roca_ccs17_preprint.pdf) | `read` |
| <a id="r27"></a>27 | CRoCS, Masaryk University, "ROCA: Vulnerable RSA generation" [link](https://crocs.fi.muni.cz/public/papers/rsa_ccs17) | `read` |
| <a id="r28"></a>28 | Estonian Information System Authority, "ROCA Vulnerability and eID: Lessons Learned", 2018 [link](https://www.ria.ee/sites/default/files/content-editors/kuberturve/roca-vulnerability-and-eid-lessons-learned.pdf) | `read` |
| <a id="r29"></a>29 | Heninger, Durumeric, Wustrow, Halderman, "Mining Your Ps and Qs", extended version, 2012 [link](https://factorable.net/weakkeys12.extended.pdf) | `read` |
| <a id="r30"></a>30 | Trail of Bits, "Factoring short-sleeve RSA keys with polynomials", June 12, 2026 [link](https://blog.trailofbits.com/2026/06/12/factoring-short-sleeve-rsa-keys-with-polynomials/) | `read` |
| <a id="r31"></a>31 | Boneh, DeMillo, Lipton, "On the Importance of Eliminating Errors in Cryptographic Computations", Journal of Cryptology 14, 2001, the longer form of their paper of 1997 [link](https://link.springer.com/content/pdf/10.1007/s001450010016.pdf) (with Lenstra's improvement) | `read` |
| <a id="r32"></a>32 | Wikipedia, "Euclidean algorithm" [link](https://en.wikipedia.org/wiki/Euclidean_algorithm) (Lamé 1844, the average number of steps) | `read` |
| <a id="r33"></a>33 | Montgomery, "Modular Multiplication Without Trial Division", Mathematics of Computation, 1985 [link](https://doi.org/10.1090/s0025-5718-1985-0777282-x) (the year and title, from Crossref's record) | `seen` |
| <a id="r34"></a>34 | Banco de Portugal, "International Bank Account Number", 2014 [link](https://www.bportugal.pt/sites/default/files/anexos/documentos-relacionados/international_bank_account_number_en.pdf) (the check digits follow ISO/IEC 7064, MOD 97-10) | `read` |
| <a id="r35"></a>35 | Lenstra and others, "Ron was wrong, Whit is right", 2012 [link](https://eprint.iacr.org/2012/064) (the summary) | `read` |
