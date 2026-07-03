def login(age):
    try:
        age = int(input("enter your age: "))
        if age < 0:
            raise ValueError("age cannot be negative")
        if age >= 18:
            print("you are eligible")
        else:
            print("you must be 18 or older")

    except ValueError:
        print("invalid input")        