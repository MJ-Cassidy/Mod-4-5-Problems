# -*- coding: utf-8 -*-
"""
Created on Fri Feb 13 18:18:33 2026

@author: Micha
"""

exam_one = float(input("Enter exam one score (0-100): "))
exam_two = float(input("Enter exam two score (0-100): "))

total_score = (exam_one * .60) + (exam_two * .40)

print("Exam one score: ", exam_one)
print("Exam two score: ", exam_two)
print("Final score: ", total_score)