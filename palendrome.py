n = 121
num = n
res = 0

while num > 0:
    lastDigit = num % 10
    res = res * 10 + lastDigit
    num = num // 10

if res == n:
    print("Palindrome")
else:
    print("Not a palindrome")