# Day 30: Check if a number is a strong number
# Topic: Basic Programs
# Approach: Add the factorial of each digit and compare the total with the original number
# Time: O(d)  Space: O(1)   (d = number of digits, each factorial takes at most 9 steps)


n = int(input("Enter a number: "))

original = n
total = 0

while n > 0:
    digit = n % 10

    f = 1
    for i in range(1, digit + 1):
        f = f * i

    total = total + f
    n = n // 10

if original > 0 and total == original:
    print(original, "is a strong number")
else:
    print(original, "is not a strong number")

# Sample run:
# Enter a number: 145
# 145 is a strong number

# Examples:
#   145 -> 1! + 4! + 5! = 1 + 24 + 120 = 145   (strong)
#   123 -> 1! + 2! + 3! = 1 + 2 + 6 = 9        (not strong)

# ---------------------------------------------------------
# Approach 2: string and math.factorial  (Time: O(d), Space: O(d))
# ---------------------------------------------------------
# import math
#
# n = int(input("Enter a number: "))
# total = sum(math.factorial(int(ch)) for ch in str(n))
# print(n, "is a strong number" if n > 0 and total == n else "is not a strong number")
