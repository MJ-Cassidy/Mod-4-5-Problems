# -*- coding: utf-8 -*-
"""
Created on Fri Feb  6 14:44:11 2026

@author: Micha
"""

#The student will enter their last name, midterm and final exam scores (0 – 100 points). Compute
#the total exam points to be the sum of 40% of midterm and 60% of the final exam. Display
#student last name and total exam points


#get student info

last_name = input("Enter Student Last Name: ")

#exam_one_score = float(input("Exam One Score (0-100): ")) while exam_one_score > 100 or exam_one_score < 0:
    #print("Please input valid test score")
exam_one_score = float(input("Exam One Score (0-100): "))

#exam_two_score = float(input("Exam Two Score (0-100): ")) while exam_two_score > 100 or exam_two_score < 0:
    #print("Please input valid test score")
exam_two_score = float(input("Exam Two Score (0-100): "))

total_score = (exam_one_score * .40) + (exam_two_score * .60)

print("Exam one score: ", exam_one_score)
print("Exam two score: ", exam_two_score)
print("Overall class score: ", total_score)
#get student info

