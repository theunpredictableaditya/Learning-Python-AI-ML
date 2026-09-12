#NOTE Q9
for i in range(1, 6):
    for j in range(1, 11):
        print(f"{i} x {j} = {i * j}")
    print(" ")


#NOTE Q8
words =  ['python', 'java', 'ai', 'machine', 'data']
new_words = [x.upper() for x in words if len(x) > 3]
print(new_words)

#NOTE Q7
arr =  [12, 5, 8, 21, 14, 3, 10]
new_arr = list(filter(lambda x: x > 10, arr))
print(new_arr)

#NOTE Q6
def display_and_average(*marks, **dets):
    for det in dets:
        print(f"{det}: {dets[det]}")
    average = sum(marks) / len(marks)
    print(f"Average Mark: {average}")
    
display_and_average(78,90,95, name="aditya", faculty="csit")


#NOTE Q5
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end="")
    print()

#NOTE Q4
squares = [x**2 for x in range(1, 11)]
print(squares)

#NOTE Q3
lamsq = lambda x : x**2
print(lamsq(5))
print(lamsq(6))
print(lamsq(7))