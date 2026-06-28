# ██╗  ██╗ ██████╗ ███╗   ███╗██╗███████╗ ██████╗██╗██████╗
# ╚██╗██╔╝██╔═══██╗████╗ ████║██║██╔════╝██╔════╝██║██╔══██╗
#  ╚███╔╝ ██║   ██║██╔████╔██║██║███████╗██║     ██║██║  ██║
#  ██╔██╗ ██║   ██║██║╚██╔╝██║██║╚════██║██║     ██║██║  ██║
# ██╔╝ ██╗╚██████╔╝██║ ╚═╝ ██║██║███████║╚██████╗██║██████╔╝
# ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚═╝╚══════╝ ╚═════╝╚═╝╚═════╝
#
#              Crafted by XOMISCID

#Third python project
#An password match verification

print("== WELCOME :) ==")
print()
print("Please fill the registration form below :")
print()
#The user enters their name
first_name = input("Enter your first name :")
name = input("Enter your name :")
#A loop is created for the user to enter their age, to prevent them from entering letters
while True:
    try:
     age = int(input("Enter your age :"))
     break
    except ValueError :
     print("The age have to be a number :")

#The user enters their password and confirms it
password = input("Enter your password :")
password_confirmation = input("Confirm your password :")
#A loop is created so that, as long as the password and the password confirmation do not match, the user is repeatedly asked to try again
while(password != password_confirmation):
 print("Sorry but the password confirmation and the password have to be the same !")
 password = input("Enter your password :")
 password_confirmation = input("Confirm your password :")
if password == password_confirmation:
 print()
 print(f"Thank you {first_name +" "+ name} ! You're successfully registered :)")

#Merci:) !


