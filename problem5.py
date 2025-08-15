# Write a python program to calculate a student's grade based on their marks.
# the program should:
# Take the student's mark (0-100) as input.
# Use conditional statements to determine the grade according to the following rules :
#     a. 90-100: Grade A
#     b. 80-89: Grade B
#     c. 70-79: Grade C
#     d. 60-69: Grade D
#     e. Below 69: Grade F
# print the grade.

num=float(input("Enter the number:"))
if (num>=90 and num<=100):
  print("Grade:A")
elif (num>=80 and num<=89):
  print("Grade:B")
elif (num>=70 and num<=79):
  print("Grade:C")  
elif (num>=60 and num<=69):
  print("Grade:D")  
else:
  print("Grade:F")