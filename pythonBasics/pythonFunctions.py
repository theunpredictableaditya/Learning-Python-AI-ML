# def myName(x):
#     print(x)
#     return
#     print(x)

# myName("Aditya")


# # return values
# def return1():
#     return 1

# var = return1()

# print(var)



# # Positional Arguments Only
# def positionalOnly(name, /):
#     print(name)

# positionalOnly(name = "Aditya")

# # KeyWord Arguments Only
# def keywordOnly(*, name):
#     print(name)

# keywordOnly(name="aditya")


# # Combination Of Both Positional And Keyword Only
# def combined(name, /, *, age):
#     print(f"Name {name} Age {age}")

# combined("aditya", age=18)




# # Python Args And Kwargs
#     #Args
# def args(*names):
#     for name in names:
#         print(name)

# # args("aditya", "abhinandan", "anup", "abhishek", "abdul")

#     #kwargs
# def kwargs(**dict):
#     keyList = (list(dict.keys()))

#     # Rough Approach

#     # for key in keyList:
#     #     print(f"{key}: {dict[key]}")

#     # Clean Approach
#     print(type(dict.items()), dict.items())
#     for key, value in dict.items():
#         print(f"{key}: {value}")

# kwargs(name = "aditya", age = 18)



# Python decorators
