score = 31
while score != "":
    score = (input("Enter score: "))
    password = input("Enter score : ")
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")  # এটি প্রিন্ট হবে
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")