# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 22:29:20 2026

@author: Micha
"""

fixed_costs = float(input("Enter fixed costs amount: $"))

price_per = float(input("Enter price per unit: $"))

cost_per = float(input("Enter cost per unit: $"))

print()
print(f"Break even point of sold units: {fixed_costs / (price_per - cost_per): .0f}")