#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 30 11:02:05 2026

@author: alissadinsmore
"""

# Job Payout Splitter

# Get total amount received from the user
total_amount = float(input("Enter the amount received for the job: "))

# Calculate the split for three people
share = total_amount / 3

# Display the result
print("\nEach person will receive:", share)