#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 30 10:37:07 2026

@author: alissadinsmore
"""

# Stock Investment Calculator
ticker = input("Enter the stock ticker symbol: ")
shares = int(input("Enter the number of shares: "))
cost_per_share = float(input("Enter the cost per share: "))

# Calculate amount invested
amount_invested = shares * cost_per_share

# Display the result
print("\nAmount Invested", amount_invested)