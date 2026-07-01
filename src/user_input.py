#asking user the details and storing it in a variable
name = input("what is your name: ")
age = int(input("What is your age: "))
language = input("What is your favourite programming language: ")

#printing personalised greeting
print ("Hello, "+ name , end= " . ")
print ("How are you ?", end= " ")
print ("Love to hear that you like "+ language)

#printing the year when user turns 100
print ("You will be 100 years old in "+ str ((2026-age)+100) )