print("Soalan 9 (Gabungan pelbagai input & pengiraan) Create a Python program that receives: the name of a student marks for three subjects Then calculate and display: the total marks the average marks")

name=input("Please enter the student name: ")
mark1=int(input("\nPlease enter the mark: "))
mark2=int(input("Please enter the mark: "))
mark3=int(input("Please enter the mark: "))
sum=mark1+mark2+mark3
min=sum//3
print(f"The total mark for {name}: {sum}/300\nThe average mark for {name}: {min}")