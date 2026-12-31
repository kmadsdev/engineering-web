<!-- HP-05.48 | plan | S -->
# Facade
`HP-05.48` [Low-Level Design](../../README.md) › Design Patterns › Structural Patterns

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

A facade turns the twelve calls that everybody copies into one. The page goes from a sequence that must run in the right order to the front door of a subsystem owned by another team.

**Needs**: [Deep vs Shallow Modules](../../coupling-cohesion/deep-vs-shallow-modules/README.md). **Leads to**: [Adapter](../adapter/README.md), [Mediator](../../behavioral-patterns/mediator/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Simplified Interface -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Simplified Interface</h3></td>
    <td><code>SI-01</code></td><td>Copied Call Sequences</td><td>How copied sequences show that a facade is missing</td></tr>
    <tr><td><code>SI-02</code></td><td>Default Settings</td><td>Which settings convert must choose, and for whom</td></tr>
    <tr><td><code>SI-03</code></td><td>Escape Hatches</td><td>Why experts must still reach the scaler</td></tr>
    <!-- Hidden Behaviour -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Hidden Behaviour</h3></td>
    <td><code>HB-04</code></td><td>Error Translation</td><td>How to report a failure in the caller's words</td></tr>
    <tr><td><code>HB-05</code></td><td>Hidden Latency</td><td>How one convenient call hides four seconds and a lot of memory</td></tr>
    <!-- Facade Evolution -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Facade Evolution</h3></td>
    <td><code>FE-06</code></td><td>Facade Bloat</td><td>How one function grows to 90 methods and a second subsystem</td></tr>
    <tr><td><code>FE-07</code></td><td>requests & urllib</td><td>A facade that became the standard</td></tr>
    <tr><td><code>FE-08</code></td><td>Strangler Facade</td><td>Replacing the inside while callers stay</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-09</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-10</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Call order**: Twelve steps, of which two may not be swapped
- [L1] **Defaults**: The choices made for the caller
- [L2] **Facade**: One function, no new power
- [L3] **Subsystem**: 80 classes that can now move
- [L4] **Team border**: One entry that can be promised and measured

## Reference facade
Video.convert(in, out) over a demuxer, two decoders, a scaler, two encoders and a muxer

## Running example
Converting holiday.mov to a 720p MP4 with one call, then with one unusual setting
