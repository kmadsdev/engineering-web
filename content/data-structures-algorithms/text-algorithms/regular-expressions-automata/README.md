<!-- HP-04.57 | plan | L -->
# Regular Expressions & Automata
`HP-04.57` [Data Structures & Algorithms](../../README.md) › Algorithms › Text Algorithms

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A regular expression is a tiny program, and there are two ways to run it, one that tries and one that tracks. The page goes from a state in one bit to firewalls that inspect all traffic of a CDN, and through the two outages that made engineers choose their engine carefully.

**Needs**: [Strings](../../linear-structures/strings/README.md), [Substring Search (KMP, Rabin-Karp)](../substring-search/README.md), [Depth-First Search (DFS)](../../graph-algorithms/depth-first-search/README.md). **Leads to**: [Code Search at Scale](../../../engineering-craft/code-hosting/code-search-at-scale/README.md), [Backtracking](../../algorithm-paradigms/backtracking/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Finite Automata -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Finite Automata</h3></td>
    <td><code>FA-01</code></td><td>Regular Operators</td><td>Letter, sequence, choice and repeat as small graphs</td></tr>
    <tr><td><code>FA-02</code></td><td>Thompson's Construction</td><td>At most 2 states per symbol, built in one pass</td></tr>
    <tr><td><code>FA-03</code></td><td>NFA Simulation</td><td>Following all paths together, n × m steps, and never more</td></tr>
    <tr><td><code>FA-04</code></td><td>Subset Construction</td><td>From sets to single states, and the pattern with 2ⁿ of them</td></tr>
    <tr><td><code>FA-05</code></td><td>DFA Minimization</td><td>Merging states that nobody can tell apart</td></tr>
    <tr><td><code>FA-06</code></td><td>Pumping Lemma</td><td>What no automaton can do, nested brackets, by running out of states</td></tr>
    <!-- Backtracking Engines -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Backtracking Engines</h3></td>
    <td><code>BE-07</code></td><td>Backtracking Matcher</td><td>How Perl-style engines walk the pattern as a program</td></tr>
    <tr><td><code>BE-08</code></td><td>Greedy, Lazy & Possessive Quantifiers</td><td>What each quantifier tries first, and what it gives back</td></tr>
    <tr><td><code>BE-09</code></td><td>Backreferences</td><td>Matching the same text again, handy and NP-hard</td></tr>
    <tr><td><code>BE-10</code></td><td>Catastrophic Backtracking</td><td>Thirty letters that take a minute, (a+)+$ and a count of the paths</td></tr>
    <!-- Automata Engines -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Automata Engines</h3></td>
    <td><code>AE-11</code></td><td>Lazy DFA</td><td>States made on demand in RE2, with a cache that may be dropped</td></tr>
    <tr><td><code>AE-12</code></td><td>Literal Prefilters</td><td>How a pattern that starts with "error" becomes a plain byte search</td></tr>
    <tr><td><code>AE-13</code></td><td>Bit-Parallel NFA</td><td>Glushkov machines, 64 states in a register, shift and and</td></tr>
    <tr><td><code>AE-14</code></td><td>Capture Groups</td><td>Captures need a second engine, one-pass or tagged</td></tr>
    <tr><td><code>AE-15</code></td><td>Hyperscan</td><td>Thousands of patterns at once, for intrusion detection</td></tr>
    <!-- Regex Outages -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Regex Outages</h3></td>
    <td><code>RO-16</code></td><td>Stack Overflow Outage (2016)</td><td>20 July, 20,000 spaces, 200 million steps, 34 minutes offline</td></tr>
    <tr><td><code>RO-17</code></td><td>Cloudflare Outage (2019)</td><td>2 July, .*.*=.* used every CPU of the edge for 27 minutes</td></tr>
    <tr><td><code>RO-18</code></td><td>ReDoS Detection</td><td>Finding two ways through the same loop before a pattern ships</td></tr>
    <!-- Regex Pitfalls -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Regex Pitfalls</h3></td>
    <td><code>RP-19</code></td><td>Anchors & Unicode Classes</td><td>$ before a newline, \\w and the login check that let one through</td></tr>
    <tr><td><code>RP-20</code></td><td>Regex vs Parser</td><td>E-mail addresses, HTML and the point to stop</td></tr>
    <tr><td><code>RP-21</code></td><td>Untrusted Patterns</td><td>Engine, size, time and memory, with values</td></tr>
    <!-- Lexical Analysis -->
    <tr><td rowspan="1" align="left" valign="middle">
    <h3>Lexical Analysis</h3></td>
    <td><code>LA-22</code></td><td>Lexers</td><td>How a compiler splits a million lines into tokens with one table</td></tr>
    <!-- Reference -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-23</code></td><td>Regex Engine Comparison</td><td>Algorithm, guarantees and missing features of 9 libraries</td></tr>
    <tr><td><code>RF-24</code></td><td>Glossary</td><td>State, transition, NFA, DFA and capture</td></tr>
    <tr><td><code>RF-25</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Byte**: One input symbol
- [L1] **Transition**: From one state to the next
- [L2] **State set**: Every possibility at once, one bit each
- [L3] **Compiled table**: One load per byte
- [L4] **Engine**: Parser, optimizer, matcher
- [L5] **Library**: PCRE, RE2, Rust, Java and JavaScript
- [L6] **Edge network**: One pattern on every request of the world

## Reference patterns
(a|b)*abb and \s+$ over texts from 10 bytes to 1 GiB, in a backtracking engine and an automaton

## Running example
The pattern a(b|c)*d meets the text abcbd, once with backtracking and once with state sets
