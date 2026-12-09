# Day 28: Print a diamond star pattern
# Topic: Basic Programs
# Approach: Print an upper pyramid (n rows), then a lower inverted pyramid (n - 1 rows)
# Time: O(n^2)  Space: O(1)





n = int(input("Enter number of rows for the upper half: "))

# Upper half: widening pyramid
for i in range(1, n + 1):
    print(" " * (n - i) + "* " * i)

# Lower half: narrowing pyramid
for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "* " * i)

# Sample run (n = 4):
#    *
#   * *
#  * * *
# * * * *
#  * * *
#   * *
#    *

# ---------------------------------------------------------
# Approach 2: nested loops  (Time: O(n^2), Space: O(1))
# ---------------------------------------------------------
# for i in range(1, n + 1):
#     for s in range(n - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end=" ")
#     print()
#
# for i in range(n - 1, 0, -1):
#     for s in range(n - i):
#         print(" ", end="")
#     for j in range(i):
#         print("*", end=" ")
#     print()
