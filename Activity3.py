#BMI IS WEIGHT/(HEIGHT/100)**2
print("\tBMI CHECKER")
h=float(input("Enter your height(cm): "))
w=float(input("Enter your weight(kg): "))
bmi=w/(h/100)**2
if bmi<=18.5:
    print(f"Your BMI is {bmi} and you are underweight.")
elif bmi<=21.5:
    print(f"Your BMI is {bmi} and you are very fit")
elif bmi<=26.5:
    print(f"Your BMI is {bmi} and you are over weight")
elif bmi<=29.7:
    print(f"Your BMI is {bmi} and you are obese")
else:
    print(f"Your BMI is {bmi} and you are extremely unhealthy.")