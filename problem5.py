#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sat May 30 11:10:49 2026

@author: alissadinsmore
"""

# Stock Profit/Loss Calculator

# Get stock performance data from the user
purchase_price = float(input("Enter the purchase price per share: "))
current_price = float(input("Enter the current stock price: "))
quantity = int(input("Enter the quantity of stock: "))

# Calculate the value increase or decrease
value_change = (current_price - purchase_price) * quantity

# Display the result
print("\nIncrease (or decrease) of the value of the stock:", value_change)
