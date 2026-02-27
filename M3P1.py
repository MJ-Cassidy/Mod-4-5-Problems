# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

# Get user input
ticker = input("Enter stock ticker symbol: ")
shares = float(input("Enter number of shares: "))
cost_per_share = float(input("Enter cost per share: "))

# Calculate  investment 
invested_value = shares * cost_per_share

# Display results
print(ticker)
print("Amount Invested: $", invested_value)