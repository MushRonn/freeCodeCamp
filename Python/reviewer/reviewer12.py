# SEARCHING AND SORTING ALGORITHMS REVIEW
# ======================================
#
# 1. Searching Algorithms
# -----------------------
# Searching algorithms find a target value in a collection of items.
# Two common approaches are Linear Search and Binary Search.
#
# LINEAR SEARCH
# -------------
# Linear search checks items one at a time, from the beginning, until the
# target is found or the list ends. It does not require the list to be sorted.
#
# A typical implementation returns the target's index when found and -1 when
# it is absent:
#
# def linear_search(items, target):
#     for index, item in enumerate(items):
#         if item == target:
#             return index
#     return -1
#
# Time complexity: O(n), because in the worst case every item is checked.
# Auxiliary space: O(1), because only a fixed amount of extra memory is used.
#
# Important Python detail: -1 is also a valid index for the last list item.
# Check for the -1 failure result before using it as an index.
#
# BINARY SEARCH
# --------------
# Binary search repeatedly halves the remaining search area. It requires the
# list to be sorted in ascending order.
#
# Steps:
#   1. Set low = 0 and high = len(items) - 1.
#   2. Continue while low <= high; this is the inclusive search interval.
#   3. Find mid = (low + high) // 2.
#   4. If items[mid] is the target, return mid.
#   5. If items[mid] < target, search right by setting low = mid + 1.
#   6. If items[mid] > target, search left by setting high = mid - 1.
#   7. If low > high, the interval is empty and the target was not found.
#
# def binary_search(items, target):
#     low = 0
#     high = len(items) - 1
#
#     while low <= high:
#         mid = (low + high) // 2
#
#         if items[mid] == target:
#             return mid
#         elif items[mid] < target:
#             low = mid + 1
#         else:
#             high = mid - 1
#
#     return -1
#
# Time complexity: O(log n), because each comparison cuts the search area
# roughly in half.
# Auxiliary space for this iterative version: O(1).
#
# A path-tracking variation can append each midpoint value to a list. It may
# return that path together with a success message/index. The workshop version
# returns an empty path and a "Value not found" message when there is no match.
# Such a path list uses O(log n) additional space because it stores the values
# visited at each midpoint.
#
# LINEAR SEARCH VS. BINARY SEARCH
# -------------------------------
# Linear search:
#   - Works with sorted or unsorted input.
#   - Checks values sequentially.
#   - O(n) time in the worst case.
#
# Binary search:
#   - Requires input sorted in ascending order.
#   - Repeatedly discards half of the remaining range.
#   - O(log n) time; generally scales better for large sorted collections.
#
# 2. Divide-and-Conquer
# ---------------------
# Divide-and-conquer solves a problem by dividing it into smaller subproblems,
# solving those subproblems (often recursively), and combining their results.
# Merge sort is a common divide-and-conquer sorting algorithm.
#
# 3. Merge Sort
# -------------
# Merge sort sorts by dividing a list into halves, sorting each half, and
# merging the sorted halves back together.
#
# Base case: A list with zero or one element is already sorted. Stop dividing
# when len(array) <= 1.
#
# Divide: Find the midpoint and make two slices, left and right.
# Sort: Recursively apply merge sort to each half.
# Merge: Compare the next unmerged item from each half. Copy the smaller one
# into the next output position, then advance that half's index. Once one half
# runs out, copy the remaining items from the other half.
#
# The workshop implementation uses indices such as left_array_index,
# right_array_index, and sorted_index to track progress while merging. It
# writes the merged values back into the original list.
#
# Complexity:
#   Time: O(n log n). There are about log n levels of splitting, and merging
#         across each level takes O(n) total work.
#   Space: O(n). The sliced halves and merge work require extra storage.
#
# Even when the final values are written back to the original list, using
# slices means the algorithm is not an in-place sort: the halves occupy extra
# memory.
#
# QUICK REVIEW
# ------------
# - Linear search checks one element at a time; it does not need sorted input.
# - Binary search needs sorted input and keeps narrowing an inclusive interval.
# - In binary search, low = mid + 1 searches right; high = mid - 1 searches left.
# - Returning -1 means "not found"; check it before using it as a Python index.
# - Divide-and-conquer breaks a task into smaller tasks and combines results.
# - Merge sort's base case is a list of size zero or one.
# - Merge sort runs in O(n log n) time and needs O(n) extra space.

# My Score is 10 out of 10 / 100%