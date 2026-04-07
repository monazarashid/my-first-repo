print ("hello world")
name = "Mona" 
age = "30"
height = 1.72
is_student=True

print(type(name))
print(type(age))
print(type(height))
print(type(is_student))  
price   = 19.99
quantity = 3
total = price*quantity 
print(f"Total:{total}")  

age = 30
birth_year =2026 - age
print(f"Born in:{birth_year}")

minutes =137
hours = minutes//60
remaining = minutes % 60
print(f"{hours}h{remaining}min")

total = price + price+ price + price
#print(f"Total:{total}")  

first = "Hello" 
second = "World"

print(first+ "   " + second)

print ("ha" * 3)
#print (len("Python"))

name = " mona "

print(name.upper())
print(name.lower())
print(name. strip())
print(name.strip().capitalize())

greeting = "Hello,World!"
print(greeting.replace("World", "Python"))

sentence = "I went to school today"
print(sentence)
print(sentence.replace("schooltoday", "work tomorrow"))

name = input("What is your name?")
print("Hello,"name)
print(type(name))

age = input("What is your age?")
print(age)
print(type(age))

age_double = int(age) + int(age)
print(age_double)
print(type(age_double)