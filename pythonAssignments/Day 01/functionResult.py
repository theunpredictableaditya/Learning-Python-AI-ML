"""Question: Create functions get_marks(), calculate_total(), calculate_percentage(), calculate_grade(), and display_result(). Produce a formatted student result."""

subject_nd_marks = {
    "Physics": 0,
    "Chemistry": 0,
    "Mathematics": 0,
    "English": 0,
    "Nepali": 0
}

def get_marks():
    for subject in subject_nd_marks.keys():
        mark = int(input(f"Enter the Mark Of {subject}: "))
        subject_nd_marks[subject] = mark

def calculate_total():
    global total
    total = sum(subject_nd_marks.values())


def calculate_percentage():
    global percentage
    percentage = total / 5

def calculate_grade():
    if percentage > 80 and percentage <=100:
        return 'A'
    elif percentage > 60 and percentage <=80:
        return 'B'
    elif percentage > 40 and percentage <=60:
        return 'C'
    else:
        return 'Fail'

def display_result():
    print("\n\n---------Student's Result---------")
    for subject in subject_nd_marks.keys():
        print(f"Mark Of {subject}: {subject_nd_marks[subject]}")
    print(f"Total: {total}")
    print(f"Percenatge: {percentage}")
    print(f"Grade: {calculate_grade()}")



get_marks()
calculate_total()
calculate_percentage()
display_result()