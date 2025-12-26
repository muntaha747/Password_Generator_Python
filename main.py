import random
###########################################In this project we are going to build the password generator project by using Python Language #########################################
############################################################################Easy Task#############################################################################################
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print ("Welcome to the Password generator application. We will generate unique password for you!")
characters = int(input("How many characters you want in the password\n"))
sign1 = int(input("How many special characters you want in the password\n"))
num1 = int(input("How many numbers you want in the password\n"))

password = ""

for i in range(characters):
    password += random.choice(letters)

for i in range(sign1):
    password += random.choice(symbols)

for i in range(num1):
    password += random.choice(numbers)

print(f"Your password is: {password}")
############################################################################Easy Task#############################################################################################

############################################################################Hard Task#############################################################################################
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']

print ("Welcome to the Password generator application. We will generate unique password for you!")
characters = int(input("How many characters you want in the password\n"))
sign1 = int(input("How many special characters you want in the password\n"))
num1 = int(input("How many numbers you want in the password\n"))

password_list = []

for i in range (characters):
    password_list.append(random.choice(letters))

for j in range (sign1):
    password_list.append(random.choice(symbols))

for k in range (num1):
    password_list.append(random.choice(numbers))

random.shuffle(password_list)
print(password_list)

password = ""
for i in password_list:
    password += i

print(f"This is the password for you: {password}")




