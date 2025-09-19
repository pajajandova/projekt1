def display_person_info(name, age, height=0):
    print()
    print("Your name is " + name + " and you are " + str(age))
    # print(f"Your name is {name} and you are {age})
    # print("Your name is %s and you are %s" % (name, age))
    print("Soon you will be " + str(age + 1))



    if age <= 10:
        print("You are a kid")
    elif age > 10 and age < 17:     # 10 < age < 17:
        print("You are a minor")
    elif age == 17:
        print("You are almost an adult")
    elif age == 18:
        print("You are now and adult, CONGRATS!!")
    elif age > 18 and age < 60:     # 18 < age < 60:
        print("You are an adult")
    else:
        print("You are a senior")

    if height != 0:
        print("Your height is " + str(height) + "m")


def ask_for_the_name():
    name_string = ""
    while name_string == "":
        name_string = input("What is your name? ")

    return name_string


def ask_for_the_age(person_name):
    age_int = 0
    while age_int == 0:
        age_str = input(person_name + " what is your age? ")
        try:
            age_int = int(age_str)  # covert from string to integer (number)
            if age_int == 0:
                print("Age can not be a 0!")
        except:
            print("ERROR: Age must be a number!")
    return age_int

# ask for the name
#name1 = ask_for_the_name()
#name2 = ask_for_the_name()

# ask for the age
#age1 = ask_for_the_age(name1)
#age2 = ask_for_the_age(name2)

#display the results
##display_person_info(name2, age2)

NB_PERSON = input("How many people are there? ")

for i in range(0, int(NB_PERSON)):
    name = ask_for_the_name()
    age = ask_for_the_age(name)
    display_person_info(name, age)


""""
while n < 5:
   print("Value of n: " + str(n))
   n = n + 1
print("End of the loop")
"""


"""
password = ""
while not password == "1234":
   password = input("What is the password? ")

print("Password is correct!")
"""