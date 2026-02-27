# -*- coding: utf-8 -*-
"""
Created on Thu Feb 24 19:24:34 2026

@author: Micha
"""

make_model = input("Enter make and model of vehicle: ")
msrp = float(input("Enter MSRP amount of car: $"))
disc = float(input("Enter discount (percent off): "))
amount_off = msrp * (disc * .01)
disc_msrp = msrp - amount_off

print()
print(make_model)
print("MSRP: $", msrp)
print("Discount as percent off: ", disc)
print("Amount off with discount: $", amount_off)
print()
print("Final price with discount: $", disc_msrp)