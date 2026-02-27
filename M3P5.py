# -*- coding: utf-8 -*-
"""
Created on Thu Feb 24 19:24:45 2026

@author: Micha
"""

r = float(input("enter raius length: "))
unit = input("enter unit name: ")

area = 3.14 * (r * r)
circ = 3.14 + ( r * 2 )

print()
print("Radius: ", r, " ", unit, "squared")
print("Circumference: ", circ, unit)