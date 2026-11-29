# Day 26: Print a pyramid star pattern
# Topic: Basic Programs
# Approach: For each row, print (n - i) spaces first, then i stars
# Time: O(n^2)  Space: O(1)

n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for s in range(n - i):
        print(" ", end="")
    for j in range(i):
        print("*", end=" ")
    print()

# Sample run (n = 5):
#     *
#    * *
#   * * *
#  * * * *
# * * * * *

# ---------------------------------------------------------
# Approach 2: string multiplication  (Time: O(n^2), Space: O(n))
# ---------------------------------------------------------
# for i in range(1, n + 1):
#     print(" " * (n - i) + "* " * i)
