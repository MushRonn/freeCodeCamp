# RECURSION REVIEW
# ================
#
# What is recursion?
# ------------------
# Recursion is a technique in which a function calls itself to solve a problem.
# Each call should work on a smaller version of the problem until it reaches a
# base case that stops the recursive calls.
#
# The two important parts of a recursive function are:
#
# 1. Base case: the condition that ends recursion.
# 2. Recursive case: the call to the same function with input closer to the
#    base case.
#
# If a recursive function never reaches its base case, it can keep calling
# itself until Python raises RecursionError.
#
# COUNTING DOWN
# -------------
# The base case here is number < 1. Otherwise, print the current number and
# call the function with number - 1.
#
# def recursive_countdown(number):
#     if number < 1:                 # Base case
#         return
#     print(number)
#     recursive_countdown(number - 1)  # Recursive case
#
# recursive_countdown(5)  # Prints 5, 4, 3, 2, 1
#
# ORDER OF EXECUTION
# ------------------
# Code before a recursive call runs as the calls go deeper. Code after the
# recursive call waits until the deeper call returns. This is why moving the
# print statement below the recursive call prints values in ascending order:
#
# def recursive_countdown(number):
#     if number < 1:
#         return
#     recursive_countdown(number - 1)
#     print(number)  # Runs as each paused call resumes
#
# recursive_countdown(5)  # Prints 1, 2, 3, 4, 5
#
# THE CALL STACK
# --------------
# The call stack is a Last-In, First-Out (LIFO) structure Python uses to track
# active function calls. Every call adds a frame containing information such
# as its arguments and local variables.
#
# When a function makes a recursive call, the current call pauses. After the
# base case returns, the most recent call finishes first, then earlier calls
# resume in reverse order.
#
# Example showing calls starting and completing:
#
# def recursive_countdown(number):
#     print(f'Function call started for number: {number}')
#     if number < 1:
#         print('Base case reached')
#         return
#     print(f'Calling recursive_countdown with number: {number - 1}')
#     recursive_countdown(number - 1)
#     print(f'Function call completed for number: {number}')
#
# recursive_countdown(3)
#
# Output order:
# Function call started for number: 3
# Calling recursive_countdown with number: 2
# Function call started for number: 2
# Calling recursive_countdown with number: 1
# Function call started for number: 1
# Calling recursive_countdown with number: 0
# Function call started for number: 0
# Base case reached
# Function call completed for number: 1
# Function call completed for number: 2
# Function call completed for number: 3
#
# BUILDING A LIST RECURSIVELY
# ---------------------------
# A recursive call can return a value that the current call then uses.
# In this example, the base case returns an empty list. Each call adds its
# number to the list after the smaller call returns:
#
# def countup(number):
#     if number < 1:                 # Base case
#         return []
#     count_list = countup(number - 1)  # Recursive case
#     count_list.append(number)
#     return count_list
#
# print(countup(5))  # [1, 2, 3, 4, 5]
#
# The call for 1 receives [] and returns [1]. The call for 2 receives [1] and
# returns [1, 2], continuing until the call for 5 returns [1, 2, 3, 4, 5].
#
# RECURSION CHECKLIST
# -------------------
# - Identify the smallest or simplest case and return a result for it.
# - Make each recursive call move toward that base case.
# - Decide whether work belongs before or after the recursive call; this
#   affects the order in which operations happen.
# - Avoid global variables for collecting results when each call can return
#   its result to the previous call.
# - Consider the maximum recursion depth; recursion is not ideal for every
#   problem.
#
# WHERE RECURSION IS USEFUL
# -------------------------
# Recursion can be used for counting up or down, building results such as
# lists, and problems with unknown or nested depth, such as traversing a
# directory tree.


# My score is 100% / 10 over 10