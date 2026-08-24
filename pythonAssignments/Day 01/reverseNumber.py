number = int(input("Enter Your Number"))
reversed = 0

while number!=0:
    remainder = number % 10
    number = number // 10
    reversed = reversed * 10 + remainder

print(reversed)