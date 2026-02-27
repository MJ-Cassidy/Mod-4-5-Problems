# -*- coding: utf-8 -*-
"""
Created on Thu Feb 23 15:20:14 2026

@author: Micha
"""

total_pay = float(input("Input total pay for job: $"))
n_workers = float(input("Input number of workers for job: "))

pay_per = total_pay / n_workers

print()
print("total pay per worker: $", pay_per)