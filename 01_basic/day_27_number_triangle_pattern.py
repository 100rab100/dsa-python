# Day 27: Print the number triangle pattern (1 / 12 / 123 ...)
# Topic: Basic Programs
# Approach: Outer loop for rows, inner loop prints the numbers 1 to i in row i
# Time: O(n^2)  Space: O(1)


n = int(input("Enter number of rows: "))

for i in range(1, n + 1):
    for j in range(1, i + 1):
        print(j, end="")
    print()

# Sample run (n = 5):
# 1
# 12
# 123
# 1234
# 12345

# ---------------------------------------------------------
# Approach 2: join the numbers into one string  (Time: O(n^2), Space: O(n))
# ---------------------------------------------------------
# for i in range(1, n + 1):
#     print("".join(str(j) for j in range(1, i + 1)))
