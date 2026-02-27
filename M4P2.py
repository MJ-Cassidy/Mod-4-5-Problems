# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 20:45:47 2026

@author: Micha
"""
ticker = input("Enter stock ticker: ")

stock_quantity = float(input("Enter stock quantity: "))

og_value = float(input("Enter original price per stock: "))
nu_value = float(input("Enter new price per stock: "))

price_diff = (nu_value - og_value) * stock_quantity


print(ticker)
#print("Difference in stock value: ",  (f"{price_diff: .2f}"))
print(f"difference in stock value is {price_diff: .2f}")