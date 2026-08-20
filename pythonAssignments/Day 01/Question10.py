'''Complete User Profile & BMI Calculator • Collect name → str, age → int, address → str, phone number → str, weight in kg → float, and height in
 meters → float. • Calculate BMI using: BMI = weight / (height × height). • Classify: below 18.5 → Underweight; 18.5–24.9 → Normal; 25–29.9 → 
 Overweight; 30 or above → Obese. • Display a complete user profile using f-strings. • Additional Challenge: Understand why "22" is a string, 22 
 is an integer, 65.5 is a float, and "9812345678" should normally be stored as a string.'''


class Person:
    def __init__(self, n, a, add, ph, w, h):
        self.name = n
        self.age = a
        self.addresss = add
        self.phone_number = ph
        self.weight = w
        self.height = h
        self.bmi_score = None

    def calculateBMI(self):
        self.bmi_score = self.weight/(self.height ** 2)
        return self.bmi_score

    def classifyCategory(self):
        if self.bmi_score is None:
            self.calculateBMI()

        if self.bmi_score < 18.5:
            return "Underweight"
        elif 18.5 <= self.bmi_score < 24.9:
            return "Normal"
        elif 24.9 <= self.bmi_score < 25.9:
            return "Overweight"
        else:
            return "Obese"

    def displayProfile(self):
        print(f"Name: {self.name} \n Age: {self.age} \n Address: {self.addresss} \n Phone Number: {self.phone_number} \n Weight: {self.weight} \n Height: {self.height} \n BMI-Score: {self.bmi_score} \n \n Category: {self.classifyCategory()}")


name = input("Enter Your Name")
age = int(input("Enter Your Age"))
address = input("Enter Your Address")
phone_number = input("Enter Your Phone Number")
weight = float(input("Enter Your Body Weight( in Kg )"))
height = float(input("Enter Your Height( in Meters )"))

user = Person(name, age, address, phone_number, weight, height)

user.calculateBMI();

user.displayProfile();