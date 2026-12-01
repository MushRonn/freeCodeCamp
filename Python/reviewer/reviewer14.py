# DYNAMIC PROGRAMMING REVIEW
# ==========================
#
# INTRODUCTION
# ------------
# Dynamic programming (DP) solves complex problems by breaking them into
# smaller subproblems and storing the answers, so the same work is not
# repeated unnecessarily.
#
# Two important properties often indicate that DP can help:
#
# 1. Overlapping subproblems: the same smaller problems appear repeatedly.
#    Store an answer the first time it is computed and reuse it later.
#
# 2. Optimal substructure: an optimal solution to the larger problem can be
#    built from optimal solutions to its smaller subproblems.
#
# THE CLIMBING STAIRS PROBLEM
# ---------------------------
# Suppose there are n steps and each move can climb either 1 or 2 steps.
# The number of ways to reach step n is the sum of the ways to reach steps
# n - 1 and n - 2:
#
# ways(n) = ways(n - 1) + ways(n - 2)
#
# NAIVE RECURSION
# ---------------
# A direct recursive solution recalculates the same values many times. For
# example, calculating step 5 calls the calculation for step 3 more than once
# and the calculation for step 2 multiple times.
#
# This leads to exponential O(2^n) upper-bound time and O(n) call-stack space.
#
# def climb_stairs_recursive(n):
#     if n <= 2:
#         return n
#     return climb_stairs_recursive(n - 1) + climb_stairs_recursive(n - 2)
#
# MEMOIZATION: TOP-DOWN DP
# ------------------------
# Memoization keeps the recursive approach but caches each result. Before
# solving a subproblem, check whether its answer is already in the cache.
#
# def climb_stairs_memo(n, memo=None):
#     if memo is None:
#         memo = {}
#
#     if n in memo:
#         return memo[n]
#
#     if n <= 2:
#         return n
#
#     memo[n] = climb_stairs_memo(n - 1, memo) + climb_stairs_memo(n - 2, memo)
#     return memo[n]
#
# With a shared, initially empty cache, this takes O(n) time and O(n) space
# for the cached results and recursion stack.
#
# Avoid using a mutable dictionary as a default parameter (memo={}); default
# objects are shared between calls. Initializing memo to None and creating a
# fresh dictionary inside the function avoids that issue.
#
# TABULATION: BOTTOM-UP DP
# ------------------------
# Tabulation avoids recursion. Start with known small answers, then fill a
# table iteratively until reaching the target.
#
# def climb_stairs_tabulation(n):
#     if n <= 2:
#         return n
#
#     dp = [0] * (n + 1)
#     dp[1] = 1
#     dp[2] = 2
#
#     for i in range(3, n + 1):
#         dp[i] = dp[i - 1] + dp[i - 2]
#
#     return dp[n]
#
# Complexity: O(n) time and O(n) space for the table. Unlike memoization,
# tabulation does not use recursive call-stack space.
#
# CONSTANT-SPACE TABULATION
# -------------------------
# If the next result depends only on the previous two, store only those two
# values instead of the full table.
#
# def climb_stairs_optimized(n):
#     if n <= 2:
#         return n
#
#     prev2, prev1 = 1, 2
#     for _ in range(3, n + 1):
#         current = prev1 + prev2
#         prev2, prev1 = prev1, current
#
#     return prev1
#
# Complexity: O(n) time and O(1) auxiliary space.
#
# COIN CHANGE: MINIMUM NUMBER OF COINS
# ------------------------------------
# Given coin denominations and a target amount, find the fewest coins needed
# to make that amount. Let dp[i] be the minimum number of coins needed to make
# amount i.
#
# - Initialize all entries to infinity to mark amounts as unreachable.
# - Base case: dp[0] = 0, since zero coins make amount zero.
# - For each amount, try every coin that is no larger than the amount.
# - Keep the smallest value of dp[i - coin] + 1.
# - If the target is still infinity, return -1 because it cannot be made.
#
# def min_coins(amount, coins):
#     dp = [float('inf')] * (amount + 1)
#     dp[0] = 0
#
#     for current_amount in range(1, amount + 1):
#         for coin in coins:
#             if coin <= current_amount:
#                 dp[current_amount] = min(
#                     dp[current_amount],
#                     dp[current_amount - coin] + 1
#                 )
#
#     if dp[amount] == float('inf'):
#         return -1
#     return dp[amount]
#
# Example: min_coins(6, [1, 3, 4]) returns 2, using 3 + 3.
#
# Complexity: O(amount * number_of_coins) time and O(amount) auxiliary space.
#
# REAL-WORLD USES
# ---------------
# - Route optimization: finding shortest routes between locations.
# - Text processing: edit distance for spell checking and autocomplete.
# - Financial modeling: investment and portfolio decisions over time.
# - Resource allocation: knapsack problems, scheduling, and budgeting.
#
# WHEN TO CONSIDER DYNAMIC PROGRAMMING
# ------------------------------------
# DP may be useful when:
# - The problem has overlapping subproblems.
# - The problem has optimal substructure.
# - A straightforward recursive solution repeats calculations.
# - Trading additional memory for faster computation is appropriate.
#
# TOP-DOWN VS. BOTTOM-UP
# ----------------------
# Memoization (top-down): start with the original problem, recurse into smaller
# problems, and cache answers as they are found.
#
# Tabulation (bottom-up): start with the smallest known cases and iteratively
# build answers up to the target.
#
# QUICK REVIEW
# ------------
# - Dynamic programming stores subproblem results to avoid repeated work.
# - Overlapping subproblems and optimal substructure are key DP properties.
# - Memoization is top-down and uses a cache; tabulation is bottom-up and
#   iteratively fills a table.
# - DP often reduces exponential recursive time to polynomial or linear time.
# - A full table may use O(n) space; keeping only required prior values can
#   reduce auxiliary space to O(1).
# - Always define base cases and the meaning of each stored DP value clearly.


# My Score is 10/0 or 100%