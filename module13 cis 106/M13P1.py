# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 10:34:02 2026

@author: shama
"""

names = ["Alice", "Bob", "Charlie", "Diana", "Ethan"]
grades = [92.0, 85.0, 78.0, 95.0, 88.0]

print(f"{'Student Name':<15} {'Grade':>6}")
print("-" * 22)

total = 0.0
for i in range(len(names)):
    print(f"{names[i]:<15} {grades[i]:>6.0f}")
    total += grades[i]

average = total / len(grades)
print("-" * 22)
print(f"{'Class Average':<15} {average:>6.1f}")