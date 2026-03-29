# user_manager.py

def build_user(name, age, role):
    return {
        "name": name.strip().title(),
        "age": int(age),
        "role": role.strip().title()
    }


def display_users(user_list):
    print("\n--- User Details ---")
    for idx, person in enumerate(user_list, start=1):
        print(f"{idx}. {person['name']} | Age: {person['age']} | Role: {person['role']}")


def main():
    users = []

    # Adding sample users
    users.append(build_user("sai saran", 23, "data analyst"))
    users.append(build_user("john doe", 28, "developer"))
    users.append(build_user("meena kumari", 25, "tester"))

    display_users(users)


if __name__ == "__main__":
    main()
    
    
#dynamic calculator
# dynamic_calculator.py

def calculate_total(*numbers):
    total = sum(numbers)
    
    if len(numbers) == 0:
        average = 0
    else:
        average = total / len(numbers)
    
    return total, average


def main():
    # Example inputs
    result_sum, result_avg = calculate_total(10, 20, 30, 40)

    print("Numbers: 10, 20, 30, 40")
    print("Total:", result_sum)
    print("Average:", result_avg)


if __name__ == "__main__":
    main()
    
#keyword config system
# config_system.py

def system_config(**settings):
    print("\n--- System Configuration ---")
    
    if not settings:
        print("No settings provided.")
        return
    
    for key, value in settings.items():
        print(f"{key}: {value}")


def main():
    # Example configuration
    system_config(
        mode="debug",
        version="1.0",
        user="admin",
        timeout=30
    )


if __name__ == "__main__":
    main()
    
    
#Factorial Service (Recursion):
# factorial_service.py

def factorial(n):
    # Handle negative numbers
    if n < 0:
        return "Error: Factorial is not defined for negative numbers."
    
    # Base case
    if n == 0:
        return 1
    
    # Recursive case
    return n * factorial(n - 1)


def main():
    num = int(input("Enter a number: "))
    
    result = factorial(num)
    print(f"Factorial of {num} is: {result}")


if __name__ == "__main__":
    main()
    
#Memory Optimization (Generator):
# generator_example.py

# Generator function (memory efficient)
def square_generator(n):
    for i in range(n):
        yield i * i


def main():
    n = 5

    # Using normal list
    square_list = [i * i for i in range(n)]

    # Using generator
    square_gen = square_generator(n)

    print("--- Output ---")
    
    print("\nList values:")
    for num in square_list:
        print(num, end=" ")

    print("\n\nGenerator values:")
    for num in square_gen:
        print(num, end=" ")

    print("\n\n--- Type Comparison ---")
    print("Type of list:", type(square_list))
    print("Type of generator:", type(square_gen))


if __name__ == "__main__":
    main()
    
#Exception Handling Module:

# exception_handling.py

def divide_numbers():
    try:
        numerator = float(input("Enter numerator: "))
        denominator = float(input("Enter denominator: "))
        
        result = numerator / denominator
        print("Result:", result)

    except ZeroDivisionError:
        print("Error: Cannot divide by zero.")

    except ValueError:
        print("Error: Invalid input. Please enter numbers only.")

    finally:
        print("Program Completed")


def main():
    divide_numbers()


if __name__ == "__main__":
    main()
    
    
#File Handling:

# file_handling.py

def write_to_file(filename, users):
    file = open(filename, "w")
    
    for user in users:
        file.write(f"Name: {user['name']}, Age: {user['age']}, Role: {user['role']}\n")
    
    print("File closed after writing:", file.closed)
    file.close()
    print("File closed after closing:", file.closed)


def read_from_file(filename):
    file = open(filename, "r")
    
    print("\n--- File Content ---")
    content = file.read()
    print(content)
    
    print("File closed after reading:", file.closed)
    file.close()
    print("File closed after closing:", file.closed)


def main():
    filename = "team_data.txt"

    users = [
        {"name": "Sai Saran", "age": 23, "role": "Data Analyst"},
        {"name": "John Doe", "age": 28, "role": "Developer"},
        {"name": "Meena Kumari", "age": 25, "role": "Tester"}
    ]

    write_to_file(filename, users)
    read_from_file(filename)


if __name__ == "__main__":
    main()
    