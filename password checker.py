print("1. your password will be greater than 8 letters")
print("2. you mush be use atleast one capital lattter")
print("3. you must be use atleast one sigh ")
print("4. you must you numbers")


while True:
    password = input("enter your password :")

    length_valid = len(password) >=8
    if not length_valid:
        print("your password os too short")

    has_capital = False    

    for letters in password:
        if letters.isupper():
            has_capital = True

    if has_capital == False:
        print("plese add the capital letter")

    has_number = False

    for numbers in password:
        if numbers.isdigit():
            has_number = True

    if has_number == False:
        print("please add the numbers")

    signs = ("@", "!", "%", "^", "&", "*", "_", "/", ",", "|", "#", "$", ":", ";", "(", ")", "[", "]")

    has_special = False

    for letters in password:
        if letters in signs:
            has_special = True

    if has_special == False:
        print("please enter special characters")

    if length_valid and has_capital and has_number and has_special:
        print("your password is accepted")
        break
    