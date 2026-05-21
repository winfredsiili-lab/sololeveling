#Data Types
a = 10 #int
b = 3.15 #float
c = "Hello" #str
d = 'Hi' #str
e = "1234" #str
f = True #bool
g = False #bool
h = None #NoneType
i = "" #str - blank
j = " " #str - empty space

name = input("What is your name?:")
age = "26"
height = "7.5"
student = input("Are you a student?:")
print(name, "is", age, "years old and", height, "feet tall\n\n")
      

phonenumber = "+49 (176) 123-4567"
print(phonenumber.replace("+", "").replace("(", "").replace(")", "").replace("-", "").replace(" ", ""))


#Clean this one later 
text = "968-Maria, ( D@t@ Engineer );; 27y  "
clean = text.replace("@", "a").replace(";", "").replace(")", "").replace("(", "").replace(",", "").split("-", 1)[1]

