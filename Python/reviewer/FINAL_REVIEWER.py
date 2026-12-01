# FINAL PYTHON REVIEWER
# ====================
# A topic-by-topic study guide based on the supplied Python Review notes.
# Examples are comments so this reviewer can be opened or imported without
# running demonstrations or changing data.
#
# CONTENTS
# 1. Python, variables, comments, and data types
# 2. Numbers, operators, and expressions
# 3. Strings
# 4. Functions and scope
# 5. Conditions and Boolean logic
# 6. Running Python locally and the interactive shell
# 7. Lists, tuples, dictionaries, and sets
# 8. Loops, ranges, comprehensions, and iteration helpers
# 9. Modules and regular expressions
# 10. Errors, debugging, and exception handling
# 11. Classes and object-oriented programming
# 12. Algorithms, Big O, and data structures
# 13. Recursion, searching, sorting, and graphs
# 14. Dynamic programming
#
# 1. PYTHON, VARIABLES, COMMENTS, AND DATA TYPES
# ==============================================
# Python is a general-purpose programming language known for readable syntax.
# Common uses include web development, data science, machine learning,
# cybersecurity, scripting, automation, embedded systems, and IoT.
#
# Variables
# ---------
# A variable is a name that refers to a value. Python determines the value's
# type at runtime; you usually do not declare it separately.
#
# user_age = 25
# developer = 'Jessica'
# is_ready = True
#
# Variable naming rules and conventions:
# - Start with a letter or underscore, never a digit.
# - Use letters, digits, and underscores; names are case-sensitive.
# - Do not use reserved keywords such as if, class, or def.
# - Use snake_case for multiword names, such as user_age.
# - Choose descriptive names; avoid unclear one-letter names.
# - Variable names have no 10-character limit in Python.
#
# Comments
# --------
# Use # for a comment. A comment is ignored by the Python interpreter.
# Put # on each line when writing a multi-line block of comments.
#
# print('Hello!')  # This comment explains the line.
#
# Common built-in data types
# --------------------------
# int       Whole numbers: 7, -3
# float     Numbers with a decimal point: 3.14, -0.5
# str       Text in single or double quotes: 'hello', "hello"
# bool      True or False
# NoneType  The type of the special value None (absence of a value)
#
# type(value) reports the exact type. isinstance(value, type_or_tuple) checks
# whether a value is an instance of a type; it also recognizes subclasses.
#
# type(3)                     # int
# isinstance(3, int)          # True
# isinstance(3.0, (int, float))  # True
#
# 2. NUMBERS, OPERATORS, AND EXPRESSIONS
# ======================================
# Arithmetic operators:
# + addition       - subtraction       * multiplication
# / division       // floor division   % remainder (modulo)
# ** exponentiation
#
# 7 / 2    # 3.5
# 7 // 2   # 3; rounds down to an integer quotient
# 7 % 2    # 1; remainder
# 2 ** 3   # 8
#
# Mixing an int and a float in arithmetic usually produces a float.
# Useful numeric functions: int(), float(), round(), abs(), pow().
# float('inf') creates positive infinity.
#
# Augmented assignment combines an operation and assignment:
# total += amount   # same effect as total = total + amount
# count -= 1
# product *= factor
#
# To show exactly two decimal places in an f-string, use :.2f:
# price = 12
# f'Price: ${price:.2f}'   # 'Price: $12.00'
#
# 3. STRINGS
# ===========
# A string is an immutable sequence of characters. Immutable means the string
# cannot be changed in place; string methods return new strings.
#
# greeting = 'Hello, world'
# greeting[0]    # 'H'; indexes begin at 0
# greeting[-1]   # 'd'; negative indexes count from the end
# len(greeting)  # number of characters
# 'world' in greeting  # True
#
# If a quote occurs inside a string, escape it with a backslash or use the
# other quote style:
# message = 'It\'s sunny'
# quote = "She said, \"Hello!\""
#
# Concatenation and interpolation:
# first = 'Py'
# word = first + 'thon'
# word += '!'  # concatenate and assign
# name = 'Mina'
# greeting = f'Hello, {name}!'
#
# Slicing uses text[start:stop:step]. The stop index is excluded.
# letters = 'abcdef'
# letters[1:4]   # 'bcd'
# letters[:3]   # 'abc'
# letters[::2]  # 'ace'
# letters[::-1] # 'fedcba'
#
# Common string methods:
# text.upper()                    # uppercase copy
# text.lower()                    # lowercase copy
# text.strip()                    # remove outside whitespace by default
# text.replace('old', 'new')      # replace occurrences
# text.split(',')                 # split into a list using a separator
# ', '.join(words)                # join strings with a separator
# text.startswith('pre')          # boolean prefix check
# text.endswith('.txt')           # boolean suffix check
# text.find('word')               # first index, or -1 when absent
# text.count('a')                 # number of occurrences
# text.capitalize()               # first character uppercase, rest lowercase
# text.title()                    # capitalize each word
# text.isupper() / text.islower() # check letter case
#
# str.maketrans() builds a character mapping table; translate() applies it:
# table = str.maketrans('abc', '123')
# 'abcabc'.translate(table)  # '123123'
#
# 4. FUNCTIONS AND SCOPE
# ======================
# A function is reusable code. def defines it; calling its name with
# parentheses runs it. Parameters receive inputs; return sends a result back.
#
# def add(number_a, number_b):
#     return number_a + number_b
#
# result = add(3, 4)  # 7
#
# If a function reaches its end without returning a value, it returns None.
# Default parameter values allow some arguments to be omitted:
#
# def greet(name, greeting='Hello'):
#     return f'{greeting}, {name}!'
#
# greet('Mina')  # 'Hello, Mina!'
#
# Calling a function without required arguments, or with incompatible values,
# can raise TypeError.
#
# Common built-ins include print(), input(), len(), type(), isinstance(),
# int(), float(), str(), bool(), range(), min(), max(), sum(), and sorted().
#
# Scope:
# - Local names are created inside a function and used there.
# - Function parameters are local names too.
# - Global names are created outside functions and can be read within them.
# - Prefer returning results over using globals to share function results.
#
# 5. CONDITIONS AND BOOLEAN LOGIC
# ===============================
# Comparison operators return True or False:
# == equal       != not equal       > greater than       < less than
# >= at least    <= at most
# Use == to compare values; a single = assigns a value.
#
# if / elif / else:
# age = 16
# if age >= 18:
#     category = 'adult'
# elif age >= 13:
#     category = 'teenager'
# else:
#     category = 'child'
#
# elif is checked only if earlier conditions were false. else runs if none of
# the preceding conditions matched. Conditions can be nested.
#
# Truthy and falsy values:
# Common falsy values include False, None, 0, 0.0, '', [], {}, and set().
# Nonzero numbers and nonempty strings/collections are usually truthy.
# bool(value) explicitly converts a value to True or False.
#
# Boolean operators:
# not x  # invert truth value; always returns True or False
# x and y  # stops at the first falsy operand; otherwise returns the last
# x or y   # stops at the first truthy operand; otherwise returns the last
#
# and/or short-circuit: Python evaluates left to right and may skip later
# expressions once the result is known.
#
# 6. RUNNING PYTHON LOCALLY AND THE INTERACTIVE SHELL
# ===================================================
# Download Python from the official Python website: https://www.python.org/.
# A terminal is a text interface for entering computer commands. An IDE
# (Integrated Development Environment) combines tools such as an editor,
# terminal, and debugging or testing features. Common choices: VS Code,
# PyCharm, and Spyder.
#
# To run main.py, open a terminal in its folder and run:
#     python main.py
# If needed, change folders first with cd folder-name.
#
# The interactive Python shell runs one statement at a time. Start it by
# entering python in the terminal. The >>> prompt means Python is ready for
# input. REPL means Read, Evaluate, Print, Loop: Python reads a command,
# evaluates it, displays a result when appropriate, then waits again.
#
# >>> print('Hello, world!')
# Hello, world!
# >>>
#
# 7. COLLECTIONS: LISTS, TUPLES, DICTIONARIES, AND SETS
# =====================================================
# LISTS
# -----
# A list is an ordered, mutable sequence. It can contain mixed types and
# nested collections. Indexing starts at 0.
#
# cities = ['Los Angeles', 'London', 'Tokyo']
# cities[0]     # 'Los Angeles'
# cities[-1]    # 'Tokyo'
# len(cities)   # 3
# cities[1] = 'Paris'  # update an item
# 'Paris' in cities    # membership test
#
# Out-of-range indexing raises IndexError. del can remove by index:
# del cities[0]
#
# Lists can be made from iterables with list(iterable). A nested list can be
# accessed with multiple indexes:
# developer = ['Alice', 25, ['Python', 'Rust', 'C++']]
# developer[2][1]  # 'Rust'
#
# Unpacking assigns items to variables. The counts normally must match:
# name, age, job = ['Alice', 34, 'Rust Developer']
# name, *rest = ['Alice', 34, 'Rust Developer']
# # name is 'Alice'; rest is [34, 'Rust Developer']
#
# List slicing also excludes the stop index:
# desserts = ['cake', 'pie', 'cookies', 'ice cream']
# desserts[1:3]  # ['pie', 'cookies']
# [1, 2, 3, 4, 5, 6][1::2]  # [2, 4, 6]
#
# Common list methods/functions:
# append(x)   Add x as ONE item at the end (a list argument stays nested).
# extend(xs)  Add each item from xs to the end.
# insert(i,x) Insert x at index i.
# remove(x)   Remove the first matching value; ValueError if absent.
# pop(i)      Remove and return item at i; pop() removes the last item.
# clear()     Remove every item.
# sort()      Sort the list in place; returns None.
# sorted(xs)  Return a new sorted list; original stays unchanged.
# reverse()   Reverse the list in place.
# index(x)    Return first matching index; ValueError if absent.
#
# Append vs. extend:
# nums = [1, 2]
# nums.append([3, 4])  # [1, 2, [3, 4]]
# nums.extend([3, 4])   # [1, 2, 3, 4]
#
# TUPLES
# ------
# A tuple is an ordered, immutable sequence. It can contain mixed types.
# Access and slice it like a list, but its elements cannot be assigned or
# deleted. Invalid indexes raise IndexError.
#
# developer = ('Alice', 34, 'Rust Developer')
# developer[1]            # 34
# tuple('cat')            # ('c', 'a', 't')
# 'Rust' in ('Python', 'Rust')  # True
# name, age, job = developer
# first, *remaining = developer  # remaining is a list
# (1, 2, 3, 4)[1:3]        # (2, 3)
#
# Common tuple methods:
# values.count(x)       # number of occurrences
# values.index(x)       # first index; ValueError if absent
# values.index(x, start, stop)  # optional search range
# sorted(values)        # returns a new list, not a tuple
# sorted(values, reverse=True)
# sorted(words, key=len) # custom sorting criterion
#
# DICTIONARIES
# ------------
# A dictionary stores key-value pairs. Keys are unique and must be hashable.
# Dictionaries are mutable; access and assignment use bracket notation.
#
# person = {'name': 'Mina', 'age': 21}
# person['name']          # 'Mina'
# person['age'] = 22      # update/add a value
# person.get('city')      # None if missing; optional default: get('city', '?')
# 'name' in person        # checks keys
# del person['age']       # remove one pair
#
# Common dictionary methods:
# keys()    View of keys
# values()  View of values
# items()   View of (key, value) pairs
# get(k)    Safely retrieve a value
# pop(k)    Remove a key and return its value
# update()  Add/update pairs
# clear()   Remove all pairs
#
# View objects reflect the dictionary without making a separate copy.
#
# for key in person:
#     print(key, person[key])
#
# for key, value in person.items():
#     print(key, value)
#
# SETS
# ----
# A set is a mutable, unordered collection of unique, hashable elements.
# It does not support indexing. Use set() for an empty set; {} is an empty
# dictionary. Duplicate values collapse into one set element.
#
# values = {1, 2, 3}
# empty_set = set()
# values.add(4)
# values.remove(2)   # KeyError if absent
# values.discard(9)  # no error if absent
# values.clear()
# 3 in values       # membership test
#
# Set operations:
# A | B   union: elements in either set
# A & B   intersection: elements in both
# A - B   difference: elements in A but not B
# A ^ B   symmetric difference: elements in exactly one set
# A.issubset(B), A.issuperset(B), A.isdisjoint(B)
#
# 8. LOOPS, RANGES, COMPREHENSIONS, AND ITERATION HELPERS
# ======================================================
# for loops process each item in an iterable. while loops continue while a
# condition is true. Indentation defines their bodies.
#
# for language in ['Python', 'Rust']:
#     print(language)
#
# while condition:
#     # update state so the loop can eventually stop
#     ...
#
# range(stop) begins at 0 and excludes stop. Optional form: range(start, stop,
# step). Arguments must be integers. A negative step counts down.
#
# list(range(3))          # [0, 1, 2]
# list(range(1, 5))       # [1, 2, 3, 4]
# list(range(2, 11, 2))   # [2, 4, 6, 8, 10]
# list(range(4, 0, -1))   # [4, 3, 2, 1]
#
# enumerate(iterable) produces (index, item) pairs, starting at 0 by default.
# enumerate(iterable, 1) starts counting at 1.
#
# for index, item in enumerate(['apple', 'plum'], 1):
#     print(index, item)
#
# zip(a, b) pairs items from multiple iterables and stops when the shortest
# iterable is exhausted.
#
# for name, user_id in zip(['Mina', 'Leo'], [10, 11]):
#     print(name, user_id)
#
# A list comprehension builds a list from an iterable:
# squares = [number ** 2 for number in range(5)]
# even_numbers = [number for number in numbers if number % 2 == 0]
#
# Useful iterable functions:
# len(iterable), sum(numbers), min(values), max(values), sorted(values),
# any(flags), all(flags), list(iterable), tuple(iterable), set(iterable).
# map(function, iterable) transforms items; filter(function, iterable) keeps
# items whose function result is truthy. Wrap map/filter in list() to see all
# results in Python versions where they return iterators.
#
# A lambda is a small anonymous function containing one expression:
# lambda number: number ** 2
# evens = list(filter(lambda value: value % 2 == 0, numbers))
# Use lambdas for short inline operations; use def for named or complex logic.
# Avoid assigning a lambda to a variable when a normal def is clearer.
#
# 9. MODULES AND REGULAR EXPRESSIONS
# =================================
# The Python Standard Library is a collection of modules included with Python.
# import module makes its functionality available. Import only what is needed.
#
# import random
# random.randint(1, 6)
#
# import re provides regular-expression tools for matching text patterns.
# Raw strings (r'...') are useful for regex patterns because backslashes stay
# literal. Common regex tokens: \d digit, \w word character, + one or more.
#
# re.search(pattern, text) finds a match anywhere in text.
# re.fullmatch(pattern, text) succeeds only if the entire text matches.
# re.IGNORECASE makes matching case-insensitive.
#
# import re
# re.search(r'cat', 'a cat here')       # match
# re.fullmatch(r'\d+', '123')           # entire string is digits
# re.fullmatch(r'p\d+', 'P1001', re.IGNORECASE)
#
# 10. ERRORS, DEBUGGING, AND EXCEPTION HANDLING
# =============================================
# Common errors:
# SyntaxError    Code does not follow Python grammar.
# NameError      A name/variable has not been defined.
# TypeError      An operation or call uses an incompatible type/arguments.
# ValueError     Type is acceptable, but the value is unsuitable.
# IndexError     A sequence index is outside its valid range.
# KeyError       A dictionary key is missing.
# AttributeError An object does not have the requested attribute or method.
# RecursionError Recursive calls exceed the allowed call-stack depth.
#
# Debugging habits:
# - Read the full traceback and locate the file/line where the error occurred.
# - Use print() and f-strings to inspect values and program flow.
# - Check types, indexes, indentation, variable spelling, and boundary cases.
# - Use breakpoints and a debugger to pause, inspect, and step through code.
# - pdb.set_trace() starts Python's interactive debugger.
#
# try/except handles anticipated exceptions. else runs only if try succeeds;
# finally runs whether or not an exception occurred.
#
# try:
#     number = int('abc')
#     result = 10 / number
# except ValueError as error:
#     print(f'Invalid number: {error}')
# except ZeroDivisionError:
#     print('Cannot divide by zero.')
# else:
#     print(result)
# finally:
#     print('Finished.')
#
# raise manually signals an error when a condition is invalid:
# if amount < 0:
#     raise ValueError('Amount cannot be negative')
#
# Custom exceptions inherit from Exception. super().__init__(message) stores
# the normal exception message. Extra context can be stored as attributes.
#
# class AppError(Exception):
#     def __init__(self, message, item):
#         super().__init__(message)
#         self.item = item
#
# 11. CLASSES AND OBJECT-ORIENTED PROGRAMMING
# ===========================================
# A class is a blueprint; an object is one instance of that class. Attributes
# store data; methods are functions defined in a class that use that data.
#
# class Dog:
#     species = 'canine'  # class attribute shared by instances
#
#     def __init__(self, name, age):
#         self.name = name  # instance attributes belong to this object
#         self.age = age
#
#     def bark(self):
#         return f'{self.name} says woof!'
#
# dog = Dog('Pinky', 3)
# dog.bark()  # call methods with dot notation
#
# self refers to the current instance and is the first parameter of instance
# methods. Python supplies it automatically when you call the method on an
# object. __init__ initializes an instance when it is created.
#
# Dunder (magic) methods start and end with double underscores. Examples:
# __init__ initializes; __str__ controls str(obj)/print(obj); __repr__ provides
# a developer-oriented representation; __len__ supports len(obj); __eq__
# supports equality; __iter__ and __next__ support iteration.
# Python invokes many dunder methods through ordinary operators and built-ins.
#
# OOP's four principles:
# Encapsulation: bundle data and behavior; control access to internal state.
# Inheritance: child classes reuse and customize parent behavior.
# Polymorphism: different classes respond to the same method name in their own
#                way.
# Abstraction: hide implementation details and expose essential operations.
#
# Encapsulation and underscore conventions:
# name    public by convention
# _name   intended for internal use; still accessible (convention only)
# __name  name-mangled to _ClassName__name; helps avoid accidental collisions,
#         but does not make the attribute truly inaccessible.
#
# Properties provide attribute-like access while running getter/setter logic:
#
# class Circle:
#     def __init__(self, radius):
#         self.radius = radius
#
#     @property
#     def radius(self):
#         return self._radius
#
#     @radius.setter
#     def radius(self, value):
#         if value <= 0:
#             raise ValueError('Radius must be positive')
#         self._radius = value
#
# Reading circle.radius calls the getter; circle.radius = 4 calls the setter.
# Store data in _radius inside the setter. Assigning self.radius there would
# call the setter repeatedly and cause recursion. @property_name.deleter
# defines behavior for del object.property.
#
# Inheritance syntax: class Child(Parent): ...
# super() calls parent-class behavior without explicitly naming the parent.
# Multiple inheritance uses more than one base class.
#
# isinstance(child, Parent) is True for a child of Parent.
# type(child) is Parent checks only the exact class, not its subclasses.
#
# Abstract classes define an interface. The abc module provides ABC and
# @abstractmethod. A class with unimplemented abstract methods cannot be
# instantiated; a concrete subclass implements those methods.
#
# from abc import ABC, abstractmethod
# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
#
# Docstrings are the first string in a class/function body and document it.
# They are available via ClassName.__doc__ or function.__doc__.
#
# __repr__ should ideally look like code that could recreate the object.
# repr(value) returns a representation; !r applies repr inside an f-string:
# f'Employee({self.name!r}, {self.level!r})'
#
# Type hints document expected types, but usually do not enforce them at
# runtime. Example: def add(a: int, b: int) -> int: ...
# __init__ commonly has -> None. list[Product] means a list of Product values.
#
# 12. ALGORITHMS, BIG O, AND DATA STRUCTURES
# ==========================================
# An algorithm is a finite, precise set of steps for solving a problem.
# Understand inputs/output, plan with pseudocode, choose data structures,
# implement clearly, and test examples plus valid edge cases.
#
# Big O describes an asymptotic upper bound on how time or memory grows as
# input size n increases. It ignores constant factors and lower-order terms.
# Big O may describe worst-case, average-case, or another specified scenario.
#
# Common time complexities (growth from generally smaller to larger):
# O(1)       constant work
# O(log n)   logarithmic; repeatedly reduce the search size by a fraction
# O(n)       linear; visit each input item
# O(n log n) log-linear; common in efficient sorting
# O(n^2)     quadratic; often two nested n-sized loops
# O(2^n)     exponential; doubles with each additional input item
# O(n!)      factorial; grows like permutations of n distinct values
#
# Space complexity describes memory growth. Auxiliary space means extra memory
# beyond the input (and, depending on convention, required output).
# O(1) constant; O(n) linear; O(n^2) quadratic; O(2^n) exponential; O(n!)
# factorial.
#
# ARRAYS / PYTHON LISTS
# ---------------------
# Static arrays have fixed size and contiguous storage. Dynamic arrays resize.
# Python lists are dynamic arrays, not traditional fixed-size arrays.
# Indexed access/update: O(1); append: O(1) average, O(n) during resize;
# middle insertion/deletion: O(n) because following elements shift.
#
# STACKS AND QUEUES
# -----------------
# Stack = LIFO. Use list.append() to push and list.pop() to remove the top.
# Typical top push/pop: O(1), though a list resize can make append O(n).
# Uses: undo, parsing, expression evaluation, backtracking.
#
# Queue = FIFO. Enqueue at the back, dequeue at the front. A suitable deque
# supports both in O(1). Uses: scheduling and breadth-first search.
#
# LINKED LISTS
# ------------
# A node stores data and a reference to another node. A singly linked list
# moves forward from head; the tail's next is None. A doubly linked list also
# stores previous references and can traverse backward, using more memory.
#
# Singly linked list complexities (without a tail reference): insert at head
# O(1); insert at end/middle O(n); delete at head O(1); delete at end/middle
# O(n); indexed access O(n). Traversal is required to find a position.
#
# HASH MAPS / DICTIONARIES AND SETS
# ---------------------------------
# A map is an ADT of unique keys and associated values. A hash map is an
# implementation that hashes keys to storage positions. Python dict is a
# hash map. Average insert/lookup/delete O(1); worst case O(n) with collisions.
#
# A hash collision occurs when distinct keys map to the same hash/table index.
# Chaining stores colliding entries in a bucket collection; open addressing
# probes other table positions according to a defined sequence.
#
# Sets store unique, hashable values. Average add/remove/membership O(1),
# worst case O(n) due to collisions. Set length lookup is O(1).
#
# Choose structures by needed operations:
# list: ordered and indexed; stack: LIFO; queue: FIFO; linked list: node-based
# sequential access; dict: key/value lookup; set: uniqueness/membership.
#
# 13. RECURSION, SEARCHING, SORTING, AND GRAPHS
# =============================================
# RECURSION
# ---------
# A recursive function calls itself on a smaller subproblem. It needs a base
# case that stops calls and a recursive case that moves toward that base case.
# Without a reachable base case, Python can raise RecursionError.
#
# def factorial(n):
#     if n <= 1:             # base case
#         return 1
#     return n * factorial(n - 1)  # recursive case
#
# The call stack tracks active function calls (LIFO). Code before the recursive
# call runs while descending; code after it runs as calls return.
# Recursion helps with nested structures, trees, graphs, factorial/Fibonacci,
# permutations, and combinations.
#
# SEARCHING
# ---------
# Linear search checks each item from the start. It works on unsorted data,
# takes O(n) worst-case time and O(1) auxiliary space. It often returns the
# index, or -1 if absent (check -1 before using it as a Python index).
#
# Binary search requires sorted data. It checks a midpoint and discards half
# the remaining range each time. Iterative form: O(log n) time, O(1) space.
#
# low, high = 0, len(items) - 1
# while low <= high:
#     mid = (low + high) // 2
#     if items[mid] == target:
#         return mid
#     elif items[mid] < target:
#         low = mid + 1
#     else:
#         high = mid - 1
# return -1
#
# SORTING AND DIVIDE-AND-CONQUER
# ------------------------------
# Divide-and-conquer splits a problem into smaller subproblems, solves them,
# and combines their results.
#
# Merge sort recursively splits a list until sublists have at most one item,
# then merges sorted halves by repeatedly taking the smaller next item.
# Time O(n log n); extra space O(n), so it is not in-place.
#
# Graphs
# ------
# A graph has vertices/nodes connected by edges. Graphs may be directed or
# undirected, cyclic or acyclic (a directed acyclic graph is a DAG), weighted,
# edge-labeled, or disconnected. Examples: maps, social/communication
# networks, recommendations, dependency systems.
#
# BFS uses a FIFO queue and explores level by level; it finds shortest paths
# in unweighted graphs. DFS uses a LIFO stack or recursion, follows a branch
# deeply, then backtracks; useful for path exploration and cycle detection.
#
# Adjacency list: neighbors stored for each node; space-efficient for sparse
# graphs and easy to iterate over neighbors.
# Adjacency matrix: 2D rows/columns represent nodes; fast edge checks but uses
# O(V^2) space even when few edges exist.
#
# TREES, TRIES, PRIORITY QUEUES, HEAPS
# -----------------------------------
# A tree is a connected, acyclic graph. A binary tree has at most two children
# per node. In a binary search tree, left values are smaller and right values
# are larger than the parent (under the usual unique-key rule).
#
# A trie (prefix tree) stores strings by character paths. Shared prefixes are
# stored once; search/insert are O(L) for a string of length L. Uses include
# autocomplete and spell checking.
#
# A priority queue serves items according to priority, not insertion order.
# Ordinary queues are FIFO; stacks are LIFO.
#
# A heap is a tree-based structure with a parent/child ordering property:
# max-heap: parent >= children; largest at root.
# min-heap: parent <= children; smallest at root.
# Python heapq uses a list as a min-heap:
#
# import heapq
# heap = []
# heapq.heappush(heap, 9)
# heapq.heappush(heap, 3)
# smallest = heapq.heappop(heap)  # 3
# heapq.heapify([5, 7, 3, 1])
#
# Tuples such as (priority, item) are ordered by priority first. In heapq,
# smaller values are popped first, so a smaller numeric priority is served
# first. Typical heap insertion and minimum extraction are O(log n); building
# a heap with heapify is O(n).
#
# 14. DYNAMIC PROGRAMMING
# =======================
# Dynamic programming (DP) solves problems by storing answers to smaller
# subproblems and reusing them instead of recalculating them.
#
# Two useful properties:
# - Overlapping subproblems: the same smaller problem appears repeatedly.
# - Optimal substructure: the best whole solution can be built from best
#   solutions to smaller subproblems.
#
# Naive recursive Fibonacci/climbing-stairs solutions repeat work and can
# take exponential O(2^n) time, with O(n) recursion-stack space.
#
# Memoization (top-down): recursion plus a cache. If a result is cached, return
# it immediately; otherwise compute and store it. With a correct cache this can
# reduce the climbing-stairs work to O(n) time, using O(n) cache/stack space.
#
# Tabulation (bottom-up): initialize base cases, then iteratively fill a table
# from smaller subproblems toward the target. It avoids recursion overhead.
# Climbing stairs: dp[i] = dp[i - 1] + dp[i - 2]. Complexity O(n) time and
# O(n) table space.
#
# If each new result depends only on the previous two, keep two variables
# instead of the whole table: still O(n) time but O(1) auxiliary space.
#
# Coin change example: dp[i] is the fewest coins to make amount i. Initialize
# dp[0] = 0 and other amounts to infinity. For each amount, try every coin
# that fits and minimize dp[i - coin] + 1. Return -1 if the target stays
# unreachable. Complexity: O(amount * number_of_coins) time and O(amount)
# space. For coins [1, 3, 4] and amount 6, the minimum is 2 (3 + 3).
#
# DP applications include route optimization, edit distance/spell checking,
# financial planning, knapsack, scheduling, and resource allocation.
# Consider DP when subproblems overlap, optimal substructure exists, and
# caching intermediate results is worth the extra space.
#
# FINAL QUICK CHECKLIST
# =====================
# - Know the difference between mutable lists/dicts/sets and immutable
#   strings/tuples.
# - Remember list indices start at 0, slices exclude their stop, and find()
#   returns -1 when a substring is absent.
# - Distinguish append() (one object) from extend() (each item).
# - Use a base case and progress toward it in recursion.
# - Binary search requires sorted input; linear search does not.
# - BFS uses a queue; DFS uses a stack or recursion.
# - Dictionaries map keys to values; sets keep unique hashable items.
# - Exceptions can be caught with try/except and deliberately raised with raise.
# - Properties give attribute syntax with controlled getter/setter behavior.
# - Big O describes growth; select structures and algorithms for the needed
#   operations and test edge cases.
# - DP uses memory to reuse overlapping subproblem solutions.
