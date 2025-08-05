import math

# ------------------------ Basic Arithmetic ------------------------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero"

def modulus(a, b):
    return a % b

# ------------------------ Advanced Math ------------------------
def power(a, b):
    return math.pow(a, b)

def square_root(a):
    return math.sqrt(a)

def factorial(n):
    try:
        return math.factorial(n)
    except ValueError:
        return "Error: Factorial of negative number"

def exponential(a):
    return math.exp(a)

# ------------------------ Logarithmic ------------------------
def log_base_10(a):
    try:
        return math.log10(a)
    except ValueError:
        return "Error: Log undefined for zero or negative numbers"

def natural_log(a):
    try:
        return math.log(a)
    except ValueError:
        return "Error: Log undefined for zero or negative numbers"

# ------------------------ Trigonometric ------------------------
def sine(x, deg=True):
    return math.sin(math.radians(x) if deg else x)

def cosine(x, deg=True):
    return math.cos(math.radians(x) if deg else x)

def tangent(x, deg=True):
    return math.tan(math.radians(x) if deg else x)

# ------------------------ Angle Conversion ------------------------
def degrees_to_radians(deg):
    return math.radians(deg)

def radians_to_degrees(rad):
    return math.degrees(rad)

# ------------------------ Number System Conversions ------------------------
def to_binary(n):
    return bin(n)

def to_octal(n):
    return oct(n)

def to_hexadecimal(n):
    return hex(n)

def from_base(number_str, base):
    try:
        return int(number_str, base)
    except ValueError:
        return "Invalid input for base conversion"

# ------------------------ Constants ------------------------
PI = math.pi
E = math.e

# ------------------------ Menu ------------------------
def menu():
    print("\nScientific Calculator - Sure Pro Education")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Square Root")
    print("8. Factorial")
    print("9. Exponential")
    print("10. Log Base 10")
    print("11. Natural Log")
    print("12. Trigonometric Functions")
    print("13. Angle Conversion")
    print("14. Number System Conversion")
    print("15. Constants")
    print("0. Exit")

# ------------------------ Main Program ------------------------
def main():
    while True:
        menu()
        choice = input("Enter your choice: ")

        try:
            if choice == '1':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", add(a, b))

            elif choice == '2':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", subtract(a, b))

            elif choice == '3':
                a = float(input("Enter first number: "))
                b = float(input("Enter second number: "))
                print("Result:", multiply(a, b))

            elif choice == '4':
                a = float(input("Enter numerator: "))
                b = float(input("Enter denominator: "))
                print("Result:", divide(a, b))

            elif choice == '5':
                a = int(input("Enter first number: "))
                b = int(input("Enter second number: "))
                print("Result:", modulus(a, b))

            elif choice == '6':
                a = float(input("Enter base: "))
                b = float(input("Enter exponent: "))
                print("Result:", power(a, b))

            elif choice == '7':
                a = float(input("Enter number: "))
                print("Result:", square_root(a))

            elif choice == '8':
                n = int(input("Enter a non-negative integer: "))
                print("Result:", factorial(n))

            elif choice == '9':
                a = float(input("Enter number: "))
                print("Result:", exponential(a))

            elif choice == '10':
                a = float(input("Enter number: "))
                print("Result:", log_base_10(a))

            elif choice == '11':
                a = float(input("Enter number: "))
                print("Result:", natural_log(a))

            elif choice == '12':
                x = float(input("Enter angle: "))
                mode = input("Is this in degrees? (yes/no): ").lower()
                deg = True if mode in ['yes', 'y'] else False
                print("sin:", sine(x, deg))
                print("cos:", cosine(x, deg))
                print("tan:", tangent(x, deg))

            elif choice == '13':
                sub = input("1. Degrees to Radians\n2. Radians to Degrees\nChoose: ")
                if sub == '1':
                    deg = float(input("Enter degrees: "))
                    print("Radians:", degrees_to_radians(deg))
                else:
                    rad = float(input("Enter radians: "))
                    print("Degrees:", radians_to_degrees(rad))

            elif choice == '14':
                sub = input("1. Decimal to Binary\n2. Decimal to Octal\n3. Decimal to Hex\n"
                            "4. Binary/Octal/Hex to Decimal\nChoose: ")
                if sub == '1':
                    n = int(input("Enter number: "))
                    print("Binary:", to_binary(n))
                elif sub == '2':
                    n = int(input("Enter number: "))
                    print("Octal:", to_octal(n))
                elif sub == '3':
                    n = int(input("Enter number: "))
                    print("Hexadecimal:", to_hexadecimal(n))
                elif sub == '4':
                    num = input("Enter number: ")
                    base = int(input("Enter base (2/8/16): "))
                    print("Decimal:", from_base(num, base))
                else:
                    print("Invalid choice.")

            elif choice == '15':
                print("π (pi) =", PI)
                print("e (Euler's Number) =", E)

            elif choice == '0':
                print("Exiting... Thank you!")
                break

            else:
                print("Invalid choice. Please try again.")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
