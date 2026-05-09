# Student Marks Manager
# dictionary subject name + marks store karny ke liye
dic = {}

# total marks store karne ke liye
total = 0


# user se multiple subjects lene ke liye loop
while True:

    # subject name input
    # .lower() uppercase/lowercase issue khatam karta hai
    sub = input("Enter subject name (q for quit): ").lower()

    # agar q enter kare to loop stop
    if sub == "q":
        break

    # subject marks input
    marks = int(input("Enter obtained marks: "))

    # dictionary me subject as key aur marks as value store
    dic[sub] = marks


print("\n----- RESULT -----")

# dictionary se subject + marks print karna
# sath hi total calculate karna
for subject, marks in dic.items():

    print(f"{subject:10} : {marks}")

    # har subject ke marks total me add ho rahe
    total += marks


# agar kam az kam 1 subject enter hua ho
if len(dic) > 0:

    # total possible marks
    # har subject = 100
    totalnum = len(dic) * 100

    # percentage formula
    per = total / totalnum * 100

    print(f"\nTotal Marks: {total}")
    print(f"Percentage : {per:.2f}%")



    # grade system
    # elif use kiya taake sirf 1 grade print ho
    if per < 33:
        print("Grade: F")

    elif per < 50:
        print("Grade: C")

    elif per < 70:
        print("Grade: B")

    elif per < 90:
        print("Grade: A")

    else:
        print("Grade: A+")



    # pass/fail system
    if per < 33:
        print("Oops, you're fail ❌")

    else:
        print("Congrats, you're pass ✅")


# agar user ne koi subject enter hi nahi kiya
else:
    print("GOOD BYE")
