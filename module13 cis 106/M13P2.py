# -*- coding: utf-8 -*-
"""
Created on Mon Nov 30 10:51:12 2026

@author: shama
"""

def calculate_class_averages(grades_dict):
    num_students = len(grades_dict)
    num_grades = 3
    class_averages = []

    for i in range(num_grades):
        total = sum(scores[i] for scores in grades_dict.values())
        class_averages.append(total / num_students)

    return class_averages


# Dictionary with student name as key and a list of three grades as value
student_grades = {
    "Alice": list((92, 88, 95)),
    "Bob": list((85, 80, 84)),
    "Charlie": list((78, 82, 80)),
    "Diana": list((95, 91, 97)),
    "Ethan": list((88, 86, 90))
}

# Call function to get the list of three class averages
class_avgs = calculate_class_averages(student_grades)

# Print formatted table headers
print(f"{'Student Name':<15} {'Grade 1':>8} {'Grade 2':>8} {'Grade 3':>8} {'Student Avg':>13}")
print("-" * 56)

# Print each student's grades and their individual average
for name, grades in student_grades.items():
    g1, g2, g3 = grades
    student_avg = sum(grades) / len(grades)
    print(f"{name:<15} {g1:>8} {g2:>8} {g3:>8} {student_avg:>13.2f}")

# Print the class average for each of the three grades
c1, c2, c3 = class_avgs
print("-" * 56)
print(f"{'Class Average':<15} {c1:>8.2f} {c2:>8.2f} {c3:>8.2f}")