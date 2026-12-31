# Exercise 2: four offices, and the cable tears in the middle.
from step2 import report
from step3 import majority

report(majority, [["Maren", "Signe"], ["Tadeo", "Ines"]])            # 2 + 2
report(majority, [["Maren", "Signe", "Ines"], ["Tadeo"]])            # 3 + 1
report(majority, [["Maren", "Signe", "Olaf"], ["Tadeo", "Ines"]])    # 3 + 2, a fifth office
