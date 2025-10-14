

# print("hello")
# print(23)
# import pandas
# print("jjkjkk")
# # hey dont remove this line
# '''hey i am here /nand dont forget to read '''
# print('I am a good boy/girl .\nplease regards')
# thisset = {"apple", "banana", "cherry"}

# # print("banana" in thisset)
# import calendar
# yy=2023
# mm=10
# print(calendar.month(yy,mm))
# int1=input('Enter the first integer')
# int2=input('Enter the second integer')
# int3=input('Enter the third integer')
# int4=input('Enter the fourth integer')
# # converting the value of int 1,int2,int3,int4 into integer
# con1=int(int1)
# con2=int(int2)
# con3=int(int3)
# con4=int(int4)
# total=con1+con2+con3+con4
# con=str(total)
# print("")
# print(con1,"+",con2,"+",con3,"+",con4,"=",con)

# data types
# a = 12
# b = "jkl"
# c = 0.3
# d = 4 + 5j
# e = True
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))

# lists
# list=['red','bed',[1,'dir']]
# print(list)
# list.append('wet')
# list.insert(1,'ghani')
# list.pop(1)
# print(list)
# a = 12
# b = 3
# print('the value of',a,'+',3 ,'is','=',a+b)
# print('the value of',a,'-',3 ,'is','=',a-b)
# print('the value of',a,'*',3 ,'is','=',a*b)
# print('the value of',a,'/',3 ,'is','=',a/b)

# apple="python programing is best"
# for character in apple:
#   print(character)
# num="ghani raja"
# ret=len(num)
# print(num)
# print(ret)
# string methods
# a="!!python !!!"
# print(a.upper())
# print(a.lower())
# print(a.rsplit(" "))
# print(a.replace("python","john"))
# print(a.rstrip("!"))
# print(a.capitalize())
# print(a.center(50))
# print(a.find("on"))
# print(a.islower())
# print(a.isalpha())
# print(a.isprintable())


# from _typeshed import ProfileFunction


# a = 23
# b = str(23),
# t = "easy"
# g = True
# c = a + b
# # print(c)
# print("class of a is ",(type( a)))
# print(type(t))
# print(type(b))
# print(type(g))

# print((5 + 4) * 10 / 2)

# print(((5 + 4) * 10) / 2)

# print((5 + 4) * (10 / 2))

# print(5 + (4 * 10) / 2)

# print(5 + 4 * 10 // 2)

# # how to find binary numbers 
# print(bin(5))
# print(int(0b101))

# my_var = 5
# my_var  *=  3
# print(my_var)

# import sys

# name = input("Enter your name: ")
# age = int(input("Enter your age: "))
# city = input("Enter your city: ")

# data = f"My name is {name.capitalize()} and my age is {age} and I live in {city.capitalize()}."
# print(data)

# if age > 18:
#     print("✅ You are eligible to vote.")
# else:
#     print("❌ You are not eligible to vote.")
#     sys.exit()   # exit program if not eligible

# self = "hi i am here!"

# print(len(self))
# print(self.upper())
# print(self.capitalize())

# birth_year = int(input("enter your birth year : "))

# age = 2025 - birth_year
# print(f"your age is {age}")

# user_name = input("enter user name :")
# password = input("enter password : ")

# password_length = len(password)
# hidden_password  = password_length * "*"

# print(f"{user_name} , your password is {hidden_password}, it is {password_length} letters long.")

# user_name = input("Enter user name: ")
# password = input("Enter password: ")

# password_length = len(password)
# hidden_password = "*" * password_length

# print(f"{user_name}, your password is {hidden_password}, it is {password_length} letters long.")

# # Simulated checkbox
# show_pass = input("Do you want to show your real password? (y/n): ")

# if show_pass.lower() == "y":
#     print(f"Your actual password is: {password}")
# else:
#     print("Password hidden.")


# print(list(range(1,100)))


# list1 = [1,2,4,5]
# list2 = [9,8,7,6]
# let = (list1,list2)
# print(let)

data = {
  "name": "ghani",
  "age": 23,
  "city": "lahore",
  "country": "pak"
}

print(f"Hello! my name is {data['name']} and I am {data['age']} years old. "
      f"I live in {data['city']}, {data['country']} is my country code.")


dict = {
  "sit" : True,
  "run" : 2/4,

}
print("the result of run is :",dict["run"])

user = {
  "name" : "jhon",
  "gender": "male",
  "age" : 22,

}

# the get method is used to get the value of a key in a dictionary in case of key not found it will return none ot the default value 

print(user.get("age" , 55))
print(user.items())

my_tuple = (1,[2,3],4,5)
print(my_tuple)
print(my_tuple[1][0])

print(4 in my_tuple)
print(my_tuple[1:3])

print(len(my_tuple))

set = {1,2,3,4,4,5,6,7,8,2}
print(set)
print(set.add(2))
list = list(set)
print(list)
print(2 in set)
print(len(set))
new_set = set.copy()

new_set.clear()
print(new_set)
