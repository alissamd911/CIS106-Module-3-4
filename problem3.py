#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 30 10:50:25 2026

@author: alissadinsmore
"""

# Student Grade Summary

last_name = input(("Enter student's last name: "))
midterm = float(input("Enter midterm exam score (0-100): "))
final_exam = float(input("Enter final exam score (0-100): "))

# Calculate total weighted points
total_points = (midterm * 0.40) + (final_exam * 0.60)

# Display student name and total points
print(f"\nStudent: {last_name}")
print(f"Total Exam Points: {total_points:.2f}")