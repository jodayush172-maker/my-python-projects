print ("===========================================")
print ("      SCHOOL MANAGEMENT SYSTEM             ")
print ("===========================================")

name = input("Enter Student Name: ")
student_class = int(input("Enter Class: "))
age = int(input("Enter Age: "))
roll_no = int(input("Enter Roll Number: "))
school = input("Enter School Name: ")
marks = int(input("Enter Marks: "))

print ("===========================================")
print ("             STUDENT REPORT                ")
print ("===========================================")

print (f"Student Name : {name}")
print (f"Class        : {student_class}")
print (f"Age          : {age}")
print (f"Roll Number  : {roll_no}")
print (f"School Name  : {school}")
print (f"Marks        : {marks}")
if marks < 0 or marks > 100:
    print ("Invalid Marks")
    exit()
elif marks >= 90 and marks <= 100:
    print (f"Grade        : A")
elif marks <= 89 and marks >= 75 :
    print (f"Grade        : B")
elif marks <= 74 and marks >= 60:
    print (f"Grade        : C")
else:
    print ("No Grades Available")
print()
if marks >= 60 and marks <= 100 :
    print ("Status        :PASS🎉")
elif marks >= 0 and marks <= 59 :
    print ("Status        :fail")
print ()
print ("==============================================")
print ("Thank you for using Student Management System.")
print ("==============================================")