while True:
    try:
        age = int(input("Enter your age: "))
        if age < 0:
            print("Age cannot be negative. Please enter a valid age.")
            continue
        
        if age % 2 == 0:
            print(f"{age} is even.")
        else:
            print(f"{age} is odd.")
        break
    except ValueError:
        print("Invalid input! Please enter a valid integer value for age.")
