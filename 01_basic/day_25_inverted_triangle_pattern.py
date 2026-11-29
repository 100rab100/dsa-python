# Day 25: Print an inverted triangle star pattern
# Topic: Basic Programs
# Approach: Outer loop counts down from n to 1, inner loop prints i stars in row i
# Time: O(n^2)  Space: O(1)

n = int(input("Enter number of rows: "))

for i in range(n, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()

# Sample run (n = 5):
# * * * * *
# * * * *
# * * *
# * *
# *

# ---------------------------------------------------------
# Approach 2: string multiplication  (Time: O(n^2), Space: O(n))
# ---------------------------------------------------------
# for i in range(n, 0, -1):
#     print("* " * i)
