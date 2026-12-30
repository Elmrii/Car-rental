import datetime

def check_files():
    #Checking if files exist
    files = ["vehicles.txt", "customers.txt", "rentedVehicles.txt", "transactions.txt"]
    try:
        for filename in files:
            file = open(filename, "r")
            file.close()
    except FileNotFoundError:
        print(f"Error: The file '{filename}' could not be found")
        return False
    return True

def options():
    #Header for the system
    print("\n" + "=" * 45)
    print("             CAR RENTAL SYSTEM")
    print("=" * 45, "\n")
    #Displaying all the options
    print("You may select one of the following options:")
    print("1) List available cars")
    print("2) Rent a car")
    print("3) Return a car")
    print("4) Count the money")
    print("0) Exit")
    #Taking user input and checking if valid
    valid = False
    while valid == False:
        try:
            choice = int(input("What is your selection? "))
            valid = True
        except ValueError:
            print("Invalid input. Please enter a number between 0 and 4")
    return choice

def available():
    #Opening and reading files
    file = open("vehicles.txt", "r")
    rented = open("rentedVehicles.txt", "r")
    rented_cars = []
    for line in rented:
        rental = line.strip().split(",")
        rented_cars.append(rental[0].strip())
    rented.close()
    found = False
    #Displaying all available cars
    for line in file:
        car = line.strip().split(",")
        if car[0].strip() not in rented_cars:
            if found == False:
                print("\nThe following cars are available:")
            found = True
            print(f"\n * Registration number: {car[0]} | Model: {car[1]} | Price per day in euro: {car[2]}")
            print(" Properties: ", end="")
            for property in car[3:]:
                print(property, end=" | ")
            print("\n")
    file.close()
    #In case no car is available currently
    if found == False:
        print("\nSorry, We currently do not have any available cars to rent.")

def rent():
    car = input("Enter the registration number of the car you would like to rent: ")

    rentedf = open("rentedVehicles.txt", "r")
    vehicles = open("vehicles.txt", "r")

    exists = False
    rented = False
    #Checking if the registration number exists
    for line in vehicles:
        cars = line.strip().split(",")
        if cars[0].strip() == car.strip():
            exists = True
    vehicles.close()

    if exists == False:
        print("The liscence plate you have entered matched no car in our inventory")
        return

    #Checking if the car is currently rented
    for line in rentedf:
        rent = line.strip().split(",")
        if rent[0].strip() == car.strip():
            rented = True
    rentedf.close()

    if rented == True:
        print("The liscence plate of the car you have entered is currently rented.")
        return

    #Asking for birthday and validating format
    birthday = input("Please enter your birthday (DD/MM/YYYY): ")

    try:
        birthday = datetime.datetime.strptime(birthday, "%d/%m/%Y")
    except ValueError:
        print("Invalid birthday format. Please use DD/MM/YYYY.")
        return
    today = datetime.date.today()

    #Checking customers birthday
    if birthday.date() >= today:
        print("Please enter a valid birthday.")
        return
    age = today.year - birthday.year
    if (today.month, today.day) < (birthday.month, birthday.day):
        age -= 1
    if age < 18:
        print("You must be at least 18 years old to rent a car.")
        return
    elif age > 100:
        print("Invalid birthday! The age cannot be over 100.")
        return

    text = birthday.strftime("%d/%m/%Y")
    customers = open("customers.txt", "r")
    found = False
    for line in customers:
        customer = line.strip().split(",")
        if customer[0].strip() == text:
            firstname = customer[1]
            lastname = customer[2]
            print(f"Welcome back, {firstname} {lastname}!")
            found = True
    customers.close()

    #Registring new customer
    if found == False:
        print("New customer registration.")
        firstname = input("Enter your first name: ")
        if not firstname or not firstname[0].isupper() or not firstname[0].isalpha():
            print("Invalid first name. It must start with a capital letter and contain only letters.")
            return
        lastname = input("Enter your last name: ")
        if not lastname or not lastname[0].isupper() or not lastname[0].isalpha():
            print("Invalid last name. It must start with a capital letter and contain only letters.")
            return

        #Verifying if email is valid
        valid = False
        while valid == False:
            email = input("Enter your email address: ")
            if "@" not in email or "." not in email.split("@")[-1] or " " in email or not email.strip():
                print("Invalid email address. It must not have any blanks in it and contain @ and at least one . after it.")
            else:
                valid = True

        print(f"Hello {firstname}!")

        customers = open("customers.txt", "a")
        customers.write(f"{text},{firstname},{lastname},{email}\n")
        customers.close()

    #Recording time and adding the rental to rentedVehicles
    time = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    rented = open("rentedVehicles.txt", "a")
    rented.write(f"{car},{text},{time}\n")
    rented.close()
    print(f"You successfully rented car {car}.")

def returncar():
    car = input("Please enter the car's registration number: ")

    #Checking if the car even exists in the inventory
    vehicles = open("vehicles.txt", "r")
    exists = False
    for line in vehicles:
        vehicle = line.strip().split(",")
        if vehicle[0].strip() == car.strip():
            exists = True
    vehicles.close()
    if exists == False:
        print("This registration number does not exist in our inventory.")
        return

    #Checking if the car is currently rented
    rentedf = open("rentedVehicles.txt", "r")
    rented = False
    remaining = []
    data = None

    #finding the rental information
    for line in rentedf:
        rent = line.strip().split(",")
        if rent[0].strip() == car.strip():
            rented = True
            data = rent
        else:
            remaining.append(line)
    rentedf.close()

    if rented == False:
        print("This car is not currently rented.")
        return

    birthday = data[1].strip()
    start_text = data[2].strip()
    start = datetime.datetime.strptime(start_text, "%d/%m/%Y %H:%M")

    #Calculating the rental duration
    returntime = datetime.datetime.now()
    duration = returntime - start
    days = duration.days
    if duration.seconds > 0 or duration.microseconds>0:
        days += 1
    if days < 1:
        days = 1

    #Finding the daily price of the returned car
    vehicles = open("vehicles.txt", "r")
    price = 0
    for line in vehicles:
        vehicle = line.strip().split(",")
        if vehicle[0].strip() == car.strip():
            price = float(vehicle[2].strip())
    vehicles.close()

    total = days * price

    #Removing the car from the list of rented cars
    rentedf = open("rentedVehicles.txt", "w")
    for line in remaining:
        rentedf.write(line)
    rentedf.close()

    #Saving the rental to history of transactions
    transactions = open("transactions.txt", "a")
    transactions.write(f"{car},{birthday},{start_text},{returntime.strftime('%d/%m/%Y %H:%M')},{days},{total:.2f}\n")
    transactions.close()

    #Return confirmation
    print(f"Car {car} succesfully returned.")
    print(f"Rental duration: {days} day(s)")
    print(f"Price per day: {price:.2f}")
    print(f"Total price: {total:.2f}")

def count():
    file = open("transactions.txt", "r")
    total = 0
    for line in file:
        transaction = line.strip().split(",")
        total += float(transaction[5])
    file.close()
    print(f"The total amount of money made is: {total:.2f}")

def main():
    #Looping options until exit choice
    run = True
    while run:
        choice = options()
        if choice == 1:
            available()
        elif choice == 2:
            rent()
        elif choice == 3:
            returncar()
        elif choice == 4:
            count()
        elif choice == 0:
            print("Thank you for using our rental car system! Goodbye!")
            run = False
        else: print("Invalid option. Please choose between from 0-4")

#If files are checked, then main function
if check_files():
    main()
