# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 21:35:26 2026

@author: Micha
"""

total = float(input("Enter Dinner Bill: "))

print()
#total, tip, and total with tip at 15%

print(f"Total: {total}")
print(f"Tip at 15%: {(total * .15): .2f}")
print(f"Total with tip: {total + (total * .15): .2f}")

print()
#total, tip, and total with tip at 18%

print(f"Total: {total}")
print(f"Tip at 18%: {(total * .18): .2f}")
print(f"Total with tip: {total + (total * .18): .2f}")

print()
#total, tip, and total with tip at 20%

print(f"Total: {total}")
print(f"Tip at 20%: {(total * .20): .2f}")
print(f"Total with tip: {total + (total * .20): .2f}")
