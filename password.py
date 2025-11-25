money = True
while money: 
    print("Welcome to a password checker")
    password = input("Enter the password : ")
    if len(password)< 8 :  
        print("Password is too short (must be at least 8 characters)")
        
    has_upper = False
    has_lower = False
    has_digit = False
    
    for char in password : 
        if char.isupper():
            has_upper = True 
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
            
            
    if not has_upper:
        print("Password needs at least one uppercase letter")
    if not has_lower:
        print("Password needs at least one lowercase letter")
    if not has_digit:
        print("Password needs at least one digit")
    
    if len(password) >= 8 and has_upper and has_lower and has_digit:
        print(f"The password '{password}' is STRONG!")
        
    while True:
        status = input("Press 1 to continue or 0 to exit: ")
        if status == "1":
            break
        elif status == "0":
            print("Program ends")
            money = False
            break
        else:
            print("Invalid number entered")