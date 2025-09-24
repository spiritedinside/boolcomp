# age = int(input("Enter your age:"))
#
# # = : assignment operator. assigns values to variables. like age = 16
# # == : equality operator (true/false) gives us true if left and right are equal to one another.
# # age = 16
# # age == 16  return true
# # age == 17  return false
#
# if age == 16:
#     print("You are 16 years old.") # if block
# else:
#     print("You are not 16 years old.") # else block
#
# if age == 17:
#     print("You are 17 years old.")
#     print("congratulations!")
#
#
# favorite_color = input("Enter your favorite color:")
# if favorite_color == "red":
#     print("Red is your favorite color.")
# else:
#     print("Red is not your favorite color.")
#
# # comparison operators
# # == : equality operator (true/false) gives us true if left and right are equal to one another.
# # != not equal
# # > greater than,  < less than
# # >= greater than or equal to
# # <= less than or equal to
#
# if favorite_color != "red":
#     print("Red is not your favorite color.")
# else:
#     print("Red is your favorite color.")
#
# age = int(input("Enter your age:"))
#
# if age >= 18:
#     print("You are old enough to vote.")
# else:
#     print("You are not old enough to vote.")
#
# # comparison operators take two things and return a true or false. (boolean)
# # Logical operators. Take two booleans and return a true false. (boolean)

# SELF-GUIDED COMPONENT (20 minutes - Independent work)

print("CHALLENGE 1: GRADE CALCULATOR")
print("-" * 40)
print("Create a program that determines letter grades based on a numerical score.")
print("Grading Scale:")
print("  A: 90 or above")
print("  B: 80-89")
print("  C: 70-79")
print("  F: below 70")
print()

grade = 85
if grade >= 90:
    print("You got an A!")
else:
    if grade >= 80:
        print("You got an B!")
    else:
        if grade >= 70:
            print("You got an C!")
        else:
            print("You got an F!")