# Check Even Or Odd


# num = int(input("Enter Number:"))

# if(num % 2 ==0):
#     print("Even")
# else:
#     print("odd")


# Print Series Upto N numbers and the sum of the series

# num = int(input("Enter Number:"))
# sum = 0

# for i in range(num + 1):
#     print(i)
#     sum += i

# print(sum)

# thislist = list(("apple", "banana", "cherry"))

thislist = ["apple", 1, "banana", 2, "cherry", 3]
# thislist.insert(2, "hello")
# newlist = ["kya", "be", "halwe"]
# thislist.extend(newlist)
# thislist.remove("apple")
# thislist.pop(1)

# for item in thislist:
#     print(item)

# for i in range(len(thislist)):
#     print(thislist[i])

# i =  0
# while i < len(thislist):
#     print(thislist[i])
#     i += 1

# [print(x) for x in thislist]

# fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

# newlist = [x for x in fruits if "a" in x]

# print(newlist)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = [num for num in numbers if num % 2 == 0]

odds = [num if num % 2 != 0 else "hello" for num in numbers]

print(type(numbers))