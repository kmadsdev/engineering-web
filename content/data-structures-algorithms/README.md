# Data Structures & Algorithms
`HP-04` [Engineering Archive](../README.md)

The subjects of Data Structures & Algorithms. `plan` pages have the structure, `base` pages the facts with their sources. `deep` pages are learning paths that start from zero: a scene from real life, how it works, the deep dive, and something to build.

## Start here
The pages that most others stand on, in the order to read them: [Arrays & Dynamic Arrays](linear-structures/arrays-dynamic-arrays/README.md) → [Bit Manipulation](math-bits/bit-manipulation/README.md) → [Stacks](linear-structures/stacks/README.md) → [Hash Functions](hash-based-structures/hash-functions/README.md) → [Graph Representations](graphs/graph-representations/README.md) → [Hash Maps & Sets](hash-based-structures/hash-maps-sets/README.md) → [Directed Acyclic Graphs (DAGs)](graphs/directed-acyclic-graphs/README.md) → [Recursion](algorithm-paradigms/recursion/README.md) → [Binary Trees & Traversals](trees/binary-trees-traversals/README.md).

```mermaid
flowchart TD
    nHP_04_09(["✓ Arrays #amp; Dynamic Arrays"])
    nHP_04_59(["✓ Bit Manipulation"])
    nHP_04_12["Stacks"]
    nHP_04_16(["✓ Hash Functions"])
    nHP_04_27(["✓ Graph Representations"])
    nHP_04_15(["✓ Hash Maps #amp; Sets"])
    nHP_04_28(["✓ Directed Acyclic Graphs (DAGs)"])
    nHP_04_40(["✓ Recursion"])
    nHP_04_19(["✓ Binary Trees #amp; Traversals"])
    nHP_04_09 --> nHP_04_12
    nHP_04_59 --> nHP_04_16
    nHP_04_09 --> nHP_04_27
    nHP_04_09 --> nHP_04_15
    nHP_04_16 --> nHP_04_15
    nHP_04_27 --> nHP_04_28
    nHP_04_12 --> nHP_04_40
    nHP_04_40 --> nHP_04_19
    nHP_04_12 --> nHP_04_19
```
*Figure 1: The start pages. An arrow goes from what a page needs to the pages that build on it. A check mark and a rounded box mean a finished learning path.*

## Subjects
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Subject</th>
    <th>What it answers</th>
    <th>Depth</th>
</tr></thead><tbody>
    <!-- Asymptotic Analysis -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Asymptotic Analysis</h3>
    <h8>Complexity</h8></td>
    <td nowrap><code>HP-04.01</code></td><td><a href="asymptotic-analysis/big-o-omega-theta/README.md">Big O, Omega & Theta</a></td><td>What a growth rate promises, what it hides, and when the hidden constant wins</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.02</code></td><td><a href="asymptotic-analysis/best-average-worst-case/README.md">Best, Average & Worst Case</a></td><td>Which input you're promising about, and who gets to choose it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.03</code></td><td><a href="asymptotic-analysis/time-vs-space-trade-offs/README.md">Time vs Space Trade-offs</a></td><td>How many bytes buy how many nanoseconds, and when more memory makes code slower</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.04</code></td><td><a href="asymptotic-analysis/amortized-analysis/README.md">Amortized Analysis</a></td><td>Why an operation that is sometimes terrible can be promised as cheap</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.05</code></td><td><a href="asymptotic-analysis/recurrences-the-master-theorem/README.md">Recurrences & the Master Theorem</a></td><td>How a function that calls itself turns into a running time</td><td>plan</td></tr>
    <!-- Limits of Computation -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Limits of Computation</h3>
    <h8>Complexity</h8></td>
    <td nowrap><code>HP-04.06</code></td><td><a href="limits-of-computation/p-np-np-completeness/README.md">P, NP & NP-Completeness</a></td><td>Why some problems have no known fast algorithm, and what to do on Monday with one of them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.07</code></td><td><a href="limits-of-computation/reductions/README.md">Reductions</a></td><td>How to solve a new problem with old code, or prove that nobody can</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.08</code></td><td><a href="limits-of-computation/approximation-heuristics/README.md">Approximation & Heuristics</a></td><td>How to get a good answer to a hard problem, and how to know how good it is</td><td>plan</td></tr>
    <!-- Linear Structures -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Linear Structures</h3>
    <h8>Data Structures</h8></td>
    <td nowrap><code>HP-04.09</code></td><td><a href="linear-structures/arrays-dynamic-arrays/README.md">Arrays & Dynamic Arrays</a></td><td>Why the simplest structure wins so often, and what it costs when it has to grow</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.10</code></td><td><a href="linear-structures/strings/README.md">Strings</a></td><td>Where a runtime keeps the bytes of a text, and what comparing, joining and slicing cost</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.11</code></td><td><a href="linear-structures/linked-lists/README.md">Linked Lists</a></td><td>Why the textbook's favorite structure is slow, and why kernels are full of it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.12</code></td><td><a href="linear-structures/stacks/README.md">Stacks</a></td><td>Why last in, first out is the order of everything that nests</td><td>base</td></tr>
    <tr><td nowrap><code>HP-04.13</code></td><td><a href="linear-structures/queues-deques/README.md">Queues & Deques</a></td><td>How to add at one end and take from the other without ever moving the middle</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.14</code></td><td><a href="linear-structures/ring-buffers/README.md">Ring Buffers</a></td><td>How a fixed block of memory carries an endless stream</td><td>plan</td></tr>
    <!-- Hash-Based Structures -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Hash-Based Structures</h3>
    <h8>Data Structures</h8></td>
    <td nowrap><code>HP-04.15</code></td><td><a href="hash-based-structures/hash-maps-sets/README.md">Hash Maps & Sets</a></td><td>How a table finds one key among a million with about one cache miss</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.16</code></td><td><a href="hash-based-structures/hash-functions/README.md">Hash Functions</a></td><td>How to turn any key into 64 bits that look random, in a few cycles, even against an attacker</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.17</code></td><td><a href="hash-based-structures/collision-handling/README.md">Collision Handling</a></td><td>Where the second key goes when two keys want the same slot</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.18</code></td><td><a href="hash-based-structures/load-factor-rehashing/README.md">Load Factor & Rehashing</a></td><td>How full a table may get, and what happens in the moment it grows</td><td>plan</td></tr>
    <!-- Trees -->
    <tr><td rowspan="8" align="left" valign="middle">
    <h3>Trees</h3>
    <h8>Data Structures</h8></td>
    <td nowrap><code>HP-04.19</code></td><td><a href="trees/binary-trees-traversals/README.md">Binary Trees & Traversals</a></td><td>How two pointers per node describe everything that nests, and in which order to visit it</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.20</code></td><td><a href="trees/binary-search-trees/README.md">Binary Search Trees</a></td><td>How an ordered set stays searchable while it changes, and why shape is everything</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.21</code></td><td><a href="trees/self-balancing-trees/README.md">Self-Balancing Trees (AVL, Red-Black)</a></td><td>How a few pointer changes after every insert keep a million keys within 40 steps</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.22</code></td><td><a href="trees/heaps-priority-queues/README.md">Heaps & Priority Queues</a></td><td>How to always know the smallest item without sorting the rest</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.23</code></td><td><a href="trees/tries/README.md">Tries</a></td><td>How the key itself becomes the path, and why routers look up addresses this way</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.24</code></td><td><a href="trees/segment-fenwick-trees/README.md">Segment & Fenwick Trees</a></td><td>How to ask for the sum of any range while the numbers keep changing</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.25</code></td><td><a href="trees/quadtrees-k-d-trees/README.md">Quadtrees & k-d Trees</a></td><td>How to find what is near without measuring the distance to everything</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.26</code></td><td><a href="trees/merkle-trees/README.md">Merkle Trees</a></td><td>How 32 bytes can vouch for a petabyte, and how to find the one part that differs</td><td>plan</td></tr>
    <!-- Graphs -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Graphs</h3>
    <h8>Data Structures</h8></td>
    <td nowrap><code>HP-04.27</code></td><td><a href="graphs/graph-representations/README.md">Graph Representations</a></td><td>How a network becomes bytes, and why the layout decides more than the algorithm</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.28</code></td><td><a href="graphs/directed-acyclic-graphs/README.md">Directed Acyclic Graphs (DAGs)</a></td><td>What you can compute once nothing depends on itself</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.29</code></td><td><a href="graphs/disjoint-sets/README.md">Disjoint Sets (Union-Find)</a></td><td>How to merge groups and ask "same group?" in almost no time</td><td>plan</td></tr>
    <!-- Probabilistic Structures -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Probabilistic Structures</h3>
    <h8>Data Structures</h8></td>
    <td nowrap><code>HP-04.30</code></td><td><a href="probabilistic-structures/bloom-filters/README.md">Bloom Filters</a></td><td>How 10 bits per key can say "definitely not here" and save a trip to disk</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.31</code></td><td><a href="probabilistic-structures/count-min-sketch/README.md">Count-Min Sketch</a></td><td>How to count millions of different things in a table that never grows</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.32</code></td><td><a href="probabilistic-structures/hyperloglog/README.md">HyperLogLog</a></td><td>How 12 KiB can count a billion different visitors with less than 1 % error</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.33</code></td><td><a href="probabilistic-structures/quantile-sketches/README.md">Quantile Sketches (t-digest)</a></td><td>How to know the p99 of a billion requests without keeping a billion numbers</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.34</code></td><td><a href="probabilistic-structures/skip-lists/README.md">Skip Lists</a></td><td>How coin tosses replace the balancing of a tree</td><td>plan</td></tr>
    <!-- Sorting & Selection -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Sorting & Selection</h3>
    <h8>Algorithms</h8></td>
    <td nowrap><code>HP-04.35</code></td><td><a href="sorting-selection/merge-sort/README.md">Merge Sort</a></td><td>How to sort by zipping sorted pieces, and why real data makes it faster than theory</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.36</code></td><td><a href="sorting-selection/quicksort-quickselect/README.md">Quicksort & Quickselect</a></td><td>Why splitting around a guess beats everything else in memory, and how to survive a bad guess</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.37</code></td><td><a href="sorting-selection/heapsort/README.md">Heapsort</a></td><td>Why a sort with perfect guarantees is almost never the first choice, and where it still rules</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.38</code></td><td><a href="sorting-selection/counting-radix-bucket-sort/README.md">Counting, Radix & Bucket Sort</a></td><td>How to sort without comparing, by using the key as an address</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.39</code></td><td><a href="sorting-selection/external-sorting/README.md">External Sorting</a></td><td>How to sort a terabyte with 64 GB of memory by reading everything only twice</td><td>plan</td></tr>
    <!-- Algorithm Paradigms -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Algorithm Paradigms</h3>
    <h8>Algorithms</h8></td>
    <td nowrap><code>HP-04.40</code></td><td><a href="algorithm-paradigms/recursion/README.md">Recursion</a></td><td>What happens in memory when a function calls itself, and how deep it may go</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.41</code></td><td><a href="algorithm-paradigms/divide-conquer/README.md">Divide & Conquer</a></td><td>When cutting a problem in half makes it cheaper instead of just smaller</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.42</code></td><td><a href="algorithm-paradigms/binary-search/README.md">Binary Search</a></td><td>How 20 questions find one key in a million, and why most first attempts are wrong</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.43</code></td><td><a href="algorithm-paradigms/greedy-algorithms/README.md">Greedy Algorithms</a></td><td>When taking the best next step is also the best plan, and how to prove it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.44</code></td><td><a href="algorithm-paradigms/dynamic-programming/README.md">Dynamic Programming</a></td><td>How to solve an exponential problem by never solving the same part twice</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.45</code></td><td><a href="algorithm-paradigms/backtracking/README.md">Backtracking</a></td><td>How to search a space of trillions by refusing early</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.46</code></td><td><a href="algorithm-paradigms/randomized-algorithms/README.md">Randomized Algorithms</a></td><td>How a coin makes code simpler, faster and safe from bad input</td><td>plan</td></tr>
    <!-- Graph Algorithms -->
    <tr><td rowspan="7" align="left" valign="middle">
    <h3>Graph Algorithms</h3>
    <h8>Algorithms</h8></td>
    <td nowrap><code>HP-04.47</code></td><td><a href="graph-algorithms/breadth-first-search/README.md">Breadth-First Search (BFS)</a></td><td>How to reach everything in rings, and why the first arrival is the shortest</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.48</code></td><td><a href="graph-algorithms/depth-first-search/README.md">Depth-First Search (DFS)</a></td><td>What a walk that always goes deeper can tell you about a graph's structure</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.49</code></td><td><a href="graph-algorithms/topological-sort/README.md">Topological Sort</a></td><td>In which order to do things that wait for each other, and how to report that it's impossible</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.50</code></td><td><a href="graph-algorithms/shortest-paths/README.md">Shortest Paths (Dijkstra, Bellman-Ford, A*)</a></td><td>How to find the best route through millions of roads, in seconds first and then in microseconds</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.51</code></td><td><a href="graph-algorithms/minimum-spanning-trees/README.md">Minimum Spanning Trees (Kruskal, Prim)</a></td><td>How to connect everything for the least total cost, and what else the tree reveals</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.52</code></td><td><a href="graph-algorithms/strongly-connected-components/README.md">Strongly Connected Components (Tarjan)</a></td><td>How to find every knot of mutual dependency in a single pass</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.53</code></td><td><a href="graph-algorithms/maximum-flow/README.md">Maximum Flow</a></td><td>How much fits through a network, and which links are to blame that it isn't more</td><td>plan</td></tr>
    <!-- Text Algorithms -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Text Algorithms</h3>
    <h8>Algorithms</h8></td>
    <td nowrap><code>HP-04.54</code></td><td><a href="text-algorithms/substring-search/README.md">Substring Search (KMP, Rabin-Karp)</a></td><td>How to find a phrase in gigabytes without looking at every letter</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.55</code></td><td><a href="text-algorithms/edit-distance/README.md">Edit Distance</a></td><td>How to measure how different two texts are, and how to show the difference</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.56</code></td><td><a href="text-algorithms/suffix-arrays-suffix-trees/README.md">Suffix Arrays & Suffix Trees</a></td><td>How to index a text so that any substring is found without reading the text again</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.57</code></td><td><a href="text-algorithms/regular-expressions-automata/README.md">Regular Expressions & Automata</a></td><td>How a pattern becomes a machine, and why the wrong machine can stop a website</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.58</code></td><td><a href="text-algorithms/compression/README.md">Compression (Huffman, LZ77)</a></td><td>How to make data smaller without losing a bit, and what each saved byte costs in time</td><td>plan</td></tr>
    <!-- Math & Bits -->
    <tr><td rowspan="5" align="left" valign="middle">
    <h3>Math & Bits</h3>
    <h8>Algorithms</h8></td>
    <td nowrap><code>HP-04.59</code></td><td><a href="math-bits/bit-manipulation/README.md">Bit Manipulation</a></td><td>How to work on 64 yes-or-no facts with one instruction</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.60</code></td><td><a href="math-bits/modular-arithmetic-primes/README.md">Modular Arithmetic & Primes</a></td><td>How to calculate with remainders, and why the internet rests on numbers with no divisors</td><td>deep</td></tr>
    <tr><td nowrap><code>HP-04.61</code></td><td><a href="math-bits/combinatorics/README.md">Combinatorics</a></td><td>How to count without listing, so you know whether a search, a key or a test plan is big enough</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.62</code></td><td><a href="math-bits/reservoir-sampling/README.md">Reservoir Sampling</a></td><td>How to pick a fair sample from a stream when nobody knows how long it is</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.63</code></td><td><a href="math-bits/computational-geometry/README.md">Computational Geometry</a></td><td>How to ask whether something is left, inside or crossing, and get the right answer from rounded numbers</td><td>plan</td></tr>
    <!-- Coding Patterns -->
    <tr><td rowspan="12" align="left" valign="middle">
    <h3>Coding Patterns</h3>
    <h8>Problem Solving</h8></td>
    <td nowrap><code>HP-04.64</code></td><td><a href="coding-patterns/two-pointers/README.md">Two Pointers</a></td><td>How order lets two indexes discard a whole row of possibilities at every step</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.65</code></td><td><a href="coding-patterns/sliding-window/README.md">Sliding Window</a></td><td>How to know something about the last k items without looking at them again</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.66</code></td><td><a href="coding-patterns/fast-slow-pointers/README.md">Fast & Slow Pointers</a></td><td>How to detect a loop with two pointers and no memory</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.67</code></td><td><a href="coding-patterns/prefix-sums/README.md">Prefix Sums</a></td><td>How one pass of additions answers every later question about a range with one subtraction</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.68</code></td><td><a href="coding-patterns/merge-intervals/README.md">Merge Intervals</a></td><td>How sorting by start turns overlapping ranges into a single comparison with the last one</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.69</code></td><td><a href="coding-patterns/monotonic-stack/README.md">Monotonic Stack</a></td><td>How to find the next larger value for everyone in a single pass</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.70</code></td><td><a href="coding-patterns/top-k-elements/README.md">Top-K Elements</a></td><td>How to find the ten best of ten million without sorting them</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.71</code></td><td><a href="coding-patterns/two-heaps/README.md">Two Heaps</a></td><td>How to stay at the border between two halves while everything keeps moving</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.72</code></td><td><a href="coding-patterns/k-way-merge/README.md">K-Way Merge</a></td><td>How to join many sorted streams with one compare per level and no wasted reads</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.73</code></td><td><a href="coding-patterns/subsets-permutations/README.md">Subsets & Permutations</a></td><td>How to visit every selection or order exactly once, or one of them at random</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.74</code></td><td><a href="coding-patterns/grid-traversal/README.md">Grid Traversal</a></td><td>How a picture or a map becomes a graph with no stored edges, and how to walk it fast</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.75</code></td><td><a href="coding-patterns/sweep-line/README.md">Sweep Line</a></td><td>How to turn a problem in the plane into a sorted list of events and a small set of active things</td><td>plan</td></tr>
    <!-- Optimization -->
    <tr><td rowspan="6" align="left" valign="middle">
    <h3>Optimization</h3>
    <h8>Problem Solving</h8></td>
    <td nowrap><code>HP-04.76</code></td><td><a href="optimization/reading-the-constraints/README.md">Reading the Constraints</a></td><td>How the size of the input tells you the algorithm before you think of one</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.77</code></td><td><a href="optimization/removing-repeated-work/README.md">Removing Repeated Work</a></td><td>How to see that a program computes the same thing again, and how to make it stop</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.78</code></td><td><a href="optimization/precomputation-lookup-tables/README.md">Precomputation & Lookup Tables</a></td><td>Which answers to compute before anyone asks, and what happens when one entry is wrong</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.79</code></td><td><a href="optimization/space-reduction/README.md">Space Reduction</a></td><td>How to fit a problem into a tenth of its memory, and what each trick takes away</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.80</code></td><td><a href="optimization/search-pruning/README.md">Search Pruning</a></td><td>How to prove that a whole region can't contain the answer, without visiting it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.81</code></td><td><a href="optimization/cache-friendly-layouts/README.md">Cache-Friendly Layouts</a></td><td>How to arrange data so that the processor finds the next byte before it asks</td><td>deep</td></tr>
    <!-- Working Method -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Working Method</h3>
    <h8>Problem Solving</h8></td>
    <td nowrap><code>HP-04.82</code></td><td><a href="working-method/clarifying-inputs-edge-cases/README.md">Clarifying Inputs & Edge Cases</a></td><td>Which inputs the specification forgot, and how to find them before a customer does</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.83</code></td><td><a href="working-method/starting-from-brute-force/README.md">Starting from Brute Force</a></td><td>Why the slow, obvious solution is the best first step, and sometimes the last one</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.84</code></td><td><a href="working-method/loop-invariants/README.md">Loop Invariants</a></td><td>What stays true in every round of a loop, and how that proves the code without running it</td><td>plan</td></tr>
    <tr><td nowrap><code>HP-04.85</code></td><td><a href="working-method/dry-runs/README.md">Dry Runs</a></td><td>How to execute code with a pencil and catch what a test run would only show once every four years</td><td>plan</td></tr>
</tbody></table>
