# Day 31: Convert a binary number to decimal
# Topic: Basic Programs
# Approach: Take the last digit, multiply it by the matching power of 2, add it up, then drop the digit
# Time: O(d)  Space: O(1)   (d = number of binary digits)


n = int(input("Enter a binary number: "))

if n < 0:
    print("Enter a non-negative binary number")
else:
    decimal = 0
    power = 1                  # 2^0 for the last digit
    valid = True

    while n > 0:
        digit = n % 10
        if digit != 0 and digit != 1:
            valid = False      # a binary number has only 0s and 1s
            break
        decimal = decimal + digit * power
        power = power * 2      # next digit to the left is worth twice as much
        n = n // 10

    if valid:
        print("Decimal =", decimal)
    else:
        print("Not a valid binary number")

# Sample run:
# Enter a binary number: 1010
# Decimal = 10

# ---------------------------------------------------------
# Approach 2: built-in int() with base 2  (Time: O(d), Space: O(d))
# ---------------------------------------------------------
# s = input("Enter a binary number: ")
# print("Decimal =", int(s, 2))

# ---------------------------------------------------------
# Approach 3: string, left to right  (Time: O(d), Space: O(d))
# ---------------------------------------------------------
# s = input("Enter a binary number: ")
# decimal = 0
# for bit in s:
#     decimal = decimal * 2 + int(bit)
# print("Decimal =", decimal)
