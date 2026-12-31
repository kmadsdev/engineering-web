<!-- HP-05.116 | plan | M -->
# Design an ATM
`HP-05.116` [Low-Level Design](../../README.md) › LLD Practice Problems › Medium Problems

> This is the plan of the page. Its structure is settled, its numbers aren't checked yet.

Money leaves the machine as paper, and no transaction can roll that back. The page goes from one banknote under a sensor to a network of 3,000 machines that sometimes lose the bank.

**Needs**: [State Machine Diagrams](../../uml-diagrams/state-machine-diagrams/README.md), [Use Case Diagrams](../../uml-diagrams/use-case-diagrams/README.md). **Leads to**: [Design a Digital Wallet](../design-a-digital-wallet/README.md), [Design a Vending Machine](../../easy-problems/design-a-vending-machine/README.md).

## Topics
<!-- topics -->
<table><thead><tr><th></th>
    <th>Code</th>
    <th>Topic</th>
    <th>What it answers</th>
</tr></thead><tbody>
    <!-- Cash Dispensing -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Cash Dispensing</h3></td>
    <td><code>CD-01</code></td><td>Debit-Dispense Order</td><td>Why this order, and what each crash leaves behind</td></tr>
    <tr><td><code>CD-02</code></td><td>Transaction Reversal</td><td>Reversal messages, sent until somebody confirms</td></tr>
    <tr><td><code>CD-03</code></td><td>Dispense Journal</td><td>What the journal must say before the motor turns</td></tr>
    <tr><td><code>CD-04</code></td><td>Cash Retraction</td><td>Retracted money and who owns it now</td></tr>
    <!-- Customer Session -->
    <tr><td rowspan="4" align="left" valign="middle">
    <h3>Customer Session</h3></td>
    <td><code>CS-05</code></td><td>Session State Machine</td><td>Every way a customer can stop halfway</td></tr>
    <tr><td><code>CS-06</code></td><td>Card-Before-Cash Rule</td><td>A rule that stopped people from forgetting the card</td></tr>
    <tr><td><code>CS-07</code></td><td>PIN Retry Counter</td><td>Where the counter lives, and why not in the machine</td></tr>
    <tr><td><code>CS-08</code></td><td>Concurrent Withdrawals</td><td>Overdrawing at the same second</td></tr>
    <!-- Banknote Selection -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Banknote Selection</h3></td>
    <td><code>BS-09</code></td><td>Bounded Note Combinations</td><td>180 euros with 3 fifties left</td></tr>
    <tr><td><code>BS-10</code></td><td>Cassette Balancing</td><td>Why the best mix isn't the fewest notes</td></tr>
    <!-- Implementation -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Implementation</h3></td>
    <td><code>IM-11</code></td><td>ATM in Java & Python</td><td>Session, dispenser, journal and a bank that can be told to fail</td></tr>
    <tr><td><code>IM-12</code></td><td>Crash Injection Tests</td><td>A test that crashes after each line of the journal</td></tr>
    <!-- Extensions -->
    <tr><td rowspan="3" align="left" valign="middle">
    <h3>Extensions</h3></td>
    <td><code>EX-13</code></td><td>Cash Deposits</td><td>Notes that must be believed by a machine</td></tr>
    <tr><td><code>EX-14</code></td><td>Offline Authorization</td><td>Limits for offline payouts and their risk</td></tr>
    <tr><td><code>EX-15</code></td><td>ATM Fleet Operations</td><td>Cash forecasts, balancing at night and suspicious patterns</td></tr>
    <!-- Reference -->
    <tr><td rowspan="2" align="left" valign="middle">
    <h3>Reference</h3></td>
    <td><code>RF-16</code></td><td>Glossary</td><td>Terms with an everyday image</td></tr>
    <tr><td><code>RF-17</code></td><td>Sources</td><td>Where every number comes from</td></tr>
</tbody></table>
<!-- /topics -->

## Levels
- [L0] **Note**: Counted by a sensor on its way out
- [L1] **Cassette**: A count that must match the paper
- [L2] **Session**: Card, PIN, choice, money, card back
- [L3] **Transaction**: Debit first, paper second, reversal if needed
- [L4] **Host**: An account and a daily limit
- [L5] **Network**: 3,000 machines and other banks' cards

## Reference machine
4 cassettes of 2,000 notes (10, 20, 50, 100 euro), a card reader and one bank host

## Running example
180 euros are debited, and the power fails while the notes are in the slot
