height = float(input("Enter your height in meters : "))
weight = float(input("Enter your weight in kilograms : "))

BMI = weight/height**2
print("Your BMI value is : ", BMI)
if BMI <= 19:
    print("You are underweight")
elif BMI <= 25:
    print("You are healthy.")
elif BMI <= 30:
    print("You are overweight :)")
elif BMI <= 35:
    print("You are severely overweight !!!")
elif BMI <= 40:
    print("You are OBESE")
else:
    print("YOU ARE SEVERELY OBESE!!!")