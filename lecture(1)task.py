#Check whether employee age is above 21 and salary is above 30000
age = int(input("enter age: "))
salary = int(input("enter salary: "))
if age > 21 and salary > 30000:
    print("True")
else:
    print("false")
#Check whether student passed in two subjects
var = int(input("sub1: "))
var1 = int(input("sub2: "))
if (var >= 40  and  var1 >= 35 ):
    print("pass")
else:
    print("fail")   

#Check whether entered value is between two ranges
min_val = int(input("enter min value: "))
max_val = int(input("enter max value: "))
num = int (input("enter number: "))
if num >= min_val and num <= max_val:
    print("it is in range")
else:
   print("not in range")

#Check whether username and password are correct
username = "manvitha"
password = "123"
user = input("enter username: ")
passw = input("enter password: ")
if user == username and passw == password:
    print("login successful")
else:
    print("login failed")

#Check whether temperature is within safe range
low_temp = int(input("enter min value: "))
high_temp= int(input("enter max value: "))
temp = int (input("enter temp: "))
if temp >= low_temp and temp <= high_temp:
    print("temparature is greater than lower limit")
else:
   print("temparature is less than upper limit")
   
#Check whether both entered numbers are even
num1 = int(input("enter number1: "))
num2 = int(input("enter number2: "))
if num1 % 2 == 0 and num2 % 2 == 1:
    print("even")
else:
    print("odd")
    
#Check whether both entered numbers are positive
num1 = int(input("enter number: "))
num2 = int(input("enter number: "))
if num1 > 0 and num2 < 0:
    print("positive")
else:
    print("negative")
    
#Check whether person is eligible for driving
age = int(input("enter age: "))
license = int(input("enter license: "))
if age > 18 and license == 1:
    print("True")
else:
    print("false")
    
# Check whether project progress meets deadline condition
remaining_days = int(input("enter remaining days: "))
progress_percentage = int(input("enter progress percentage: "))
if remaining_days < 7 and progress_percentage >= 80:
    print("on track")
else:
    print("not on track")

# Check whether attendance and marks satisfy eligibility
attendance = int(input("Enter attendance percentage: "))
marks = int(input("Enter marks: "))
if attendance >= 75 and marks >= 35:
    print("Eligible")
else:
    print("Not eligible")

#Check whether entered role is Admin or Manager
role = input("enter role: ")
if role == "admin"  or  role == "manager":
    print("granted")
else:
    print("not granted")
# Check whether student scored distinction in any one subject
stu_score = int(input("enter student score: "))
if stu_score >= 75 or stu_score <= 100:
    print("student scored distinction")
else:
    print("student scored less than distinction")

#Check whether entered day is weekend
day = input("enter day: ")
if day == "saturday" or day == "sunday":
    print("weekend")
else:
    print("weekday")
    
    # Check whether selected category matches two possible values
category = input("enter category: ")
if category == "electronics" or category == "furniture" or category == "clothing":
    print("in category")
else:
    print("not in category")
    
#Check whether salary or experience satisfies requirement
salary = int(input("enter salary: "))
experience = int(input("enter experience: "))
if salary >= 300000 or experience >= 3:
    print("requirement met")
else:
    print("requirement not met")

# Check whether temperature is extremely low or high
temperature = int(input("Enter temperature: "))
if temperature < 10 or temperature > 40:
    print("Extreme temperature")
else:
    print("Normal temperature")


# Check whether entered username matches predefined values
username = input("Enter username: ")
if username == "admin" or username == "manager" or username == "user":
    print("Valid username")
else:
    print("Invalid username")


# Check whether selected option belongs to given choices
option = input("Enter option: ")
if option == "A" or option == "B" or option == "C":
    print("Option allowed")
else:
    print("Option not allowed")

 #Check whether entered city matches allowed cities
city = input("enter city: ")
if city == "new york" or city == "bengaluru":
    print("city is in the list")
else:
    print("city is not in the list")
  
 #Check whether entered number matches predefined values
num = int(input("enter number: "))
if num == 2 or num == 3:
    print("equal")
else:
    print("not equal")
    
#Check whether user is not admin
user = input("enter username: ")
if user != "admin":
    print("access denied")
else:
    print("access granted")
  
#Check whether entered number is not positive
num = int(input("enter numb: "))
if not(num > 0):
    print("number is not positive")
else:
    print("number is positive")
    
#Check whether entered value is not empty

value = input("enter value: ")
if not(value == " "):
    print("value is  not empty")
else:
    print("value is empty")
    
#Check whether file is not available
file = "false"
if not(file == "True"):
    print("file is not available")
else:
    print("file is available")

# Check whether employee is not active
active = False
if not(active):
    print("Employee is not active")
else:
    print("Employee is active")

# Check whether project status is not completed
status = input("Enter project status: ")
if not(status == "completed"):
    print("Project is not completed")
else:
    print("Project completed")
    
#Check whether password is not correct
password = input("enter password: ")
if password != "1234":
    print("password is not correct")  
else:
    print("password is correct")
    
# Check whether temperature is not safe
temperature = int(input("Enter temperature: "))
safe = temperature >= 20 and temperature <= 30
if not(safe):
    print("Temperature is not safe")
else:
    print("Temperature is safe")

# Check whether selected option is not allowed
option = input("Enter option: ")
if not(option == "YES"):
    print("Option is not allowed")
else:
    print("Option allowed")

#Check whether marks are not passing marks
passing_marks = int(input("enter marks: "))
if passing_marks != 35:
    print("marks are not passing marks")
else:
    print("marks are passing marks")
    

