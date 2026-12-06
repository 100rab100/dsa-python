# Day 28: Convert a decimal number to binary
# Topic: Basic Programs
# Approach: Divide by 2 again and again, and collect the remainders from last to first
# Time: O(log n)  Space: O(log n)   (the binary string has about log2(n) digits)

n = int(input("Enter a decimal number: "))

if n == 0:
    print("Binary = 0")
else:
    num = abs(n)
    binary = ""

    while num > 0:
        binary = str(num % 2) + binary    # put the new digit at the front
        num = num // 2

    if n < 0:
        binary = "-" + binary

    print("Binary =", binary)

# Sample run:
# Enter a decimal number: 10
# Binary = 1010

# ---------------------------------------------------------
# Approach 2: built-in format()  (Time: O(log n), Space: O(log n))
# ---------------------------------------------------------
# print("Binary =", format(n, "b"))       # bin(n)[2:] works too for positive n

# ---------------------------------------------------------
# Approach 3: recursion  (Time: O(log n), Space: O(log n))
# ---------------------------------------------------------
# def to_binary(n):
#     if n < 2:
#         return str(n)
#     return to_binary(n // 2) + str(n % 2)
#
# print("Binary =", to_binary(abs(n)))     # positive numbers only
