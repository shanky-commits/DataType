value = input("Enter any value: ")

try:
    # Try integer
    num = int(value)
    print("Type: Integer")

    if num > 0:
        print("Positive number")
    elif num < 0:
        print("Negative number")
    else:
        print("Zero")

except ValueError:
    try:
        # Try float
        num = float(value)
        print("Type: Float")

        if num > 0:
            print("Positive number")
        elif num < 0:
            print("Negative number")
        else:
            print("Zero")

    except ValueError:
        try:
            # Try complex number
            num = complex(value)
            print("Type: Complex number")
            print("Real part:", num.real)
            print("Imaginary part:", num.imag)

        except ValueError:
            try:
                # Try expression like 8-9
                result = eval(value)
                print("Type: Expression")
                print("Result:", result)

            except:
                print("Invalid input ❌")
