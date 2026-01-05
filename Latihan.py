print("\nSoalan 1 (Input & Output asas) Create a Python program that receives one number from the user and displays the number back to the screen.")

number=input("\nPlease enter a number to be displayed: ")
print(f"The number you entered: {number}")







print("\nSoalan 6 (Pengendalian input jenis teks & nombor) Create a Python program that receives: the user’s name the user’s age Then display a message in the format: Hello <name>, you are <age> years old.")

name=input("\nPlease enter you name: ")
age=input("Please enter your age: ")
print(f"Hi {name}, you are {age} years old.")

print("\nSoalan 7 (Penukaran unit) Create a Python program that receives a temperature in Celsius and converts it to Fahrenheit. Formula: F = (C × 9/5) + 32")

cel=int(input("\nPlease enter the temperature in celcius: "))
fah=(cel*9/5)+32
print(f"The temperature in fahrenheit: {fah}")

print("\nSoalan 8 (Pengiraan kewangan mudah) Create a Python program that receives: the price of an item the quantity purchased Then calculate and display the total price.")

price=float(input("\nPlease enter the price of the item: "))
qty=int(input("Please enter the quantity of item: "))
total=price*qty
print(f"The total price: {total}")

print("\nSoalan 9 (Gabungan pelbagai input & pengiraan) Create a Python program that receives: the name of a student marks for three subjects Then calculate and display: the total marks the average marks")

mark1=int(input("\nPlease enter the mark: "))
mark2=int(input("Please enter the mark: "))
mark3=int(input("Please enter the mark: "))
sum=mark1+mark2+mark3
min=sum//3
print(f"The total mark: {sum}/300\nThe average mark: {min}")

print("\nSoalan 10 (Masalah dunia sebenar – lengkap & berurutan) Create a Python program that receives: the distance (in km) travelled the time (in hours) taken Then calculate and display the average speed (km/h) with a clear output message.")

dis=int(input("\nPlease enter the distance in km: "))
time=int(input("Please enter the time in hours: "))
speed=dis/time
print(f"The average speed: {speed}km/h")