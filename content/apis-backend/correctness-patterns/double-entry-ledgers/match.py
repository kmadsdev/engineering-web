"""Compares a line of the bank's statement with our entries on the account "bank". Run: python3 match.py"""
import xml.etree.ElementTree as ET
from decimal import Decimal

STATEMENT = """
<Stmt>
<Id>2026-03-23</Id>
<Ntry>
  <NtryRef>1</NtryRef>
  <Amt Ccy="EUR">64.90</Amt>
  <CdtDbtInd>CRDT</CdtDbtInd>
  <Sts><Cd>BOOK</Cd></Sts>
  <BookgDt><Dt>2026-03-23</Dt></BookgDt>
  <ValDt><Dt>2026-03-23</Dt></ValDt>
  <AcctSvcrRef>NORDEN-26032300417</AcctSvcrRef>
  <BkTxCd><Domn><Cd>PMNT</Cd><Fmly><Cd>RCDT</Cd><SubFmlyCd>ESCT</SubFmlyCd></Fmly></Domn></BkTxCd>
  <NtryDtls><TxDtls>
    <Refs><EndToEndId>SETTLE-20260320</EndToEndId></Refs>
    <RmtInf><Ustrd>129.90 captured, 65.00 refunded</Ustrd></RmtInf>
  </TxDtls></NtryDtls>
</Ntry>
</Stmt>
"""

ours = [("statement/2026-03-23/1", "2026-03-23", 6490), ("payout/817", "2026-03-31", -6083)]
statement = ET.fromstring(STATEMENT)
line = statement.find("Ntry")
cents = int(Decimal(line.findtext("Amt")) * 100)                       # never through a float
cents = cents if line.findtext("CdtDbtInd") == "CRDT" else -cents      # their credit is our debit: +
theirs = [(f"statement/{statement.findtext('Id')}/{line.findtext('NtryRef')}", line.findtext("ValDt/Dt"), cents)]
for row in ours:
    print(f"{row[0]:<24}{row[1]}  {row[2] / 100:>7.2f}  {'matches the bank' if row in theirs else 'open: not on the statement yet'}")
for row in set(theirs) - set(ours):
    print(f"{row[0]:<24}{row[1]}  {row[2] / 100:>7.2f}  only the bank knows it")
assert theirs[0] == ours[0]
