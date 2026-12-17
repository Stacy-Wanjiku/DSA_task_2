
# DATA STRUCTURES AND ALGORITHMS - TASK TWO
# Factorial Using Forward and Backward Stacks
# Multimedia University of Kenya


# MODULE 1: Forward Stack Implementation
def forward_stack(n):
    stack = []

    # Push numbers from 1 to n
    for i in range(1, n + 1):
        stack.append(i)

    factorial = 1

    # Pop elements and calculate factorial
    while stack:
        number = stack.pop()
        factorial = factorial * number

    return factorial


# MODULE 2: Backward Stack Implementation
def backward_stack(n):
    stack = []

    # Push numbers from n down to 1
    for i in range(n, 0, -1):
        stack.append(i)

    factorial = 1

    # Pop elements and calculate factorial
    while stack:
        number = stack.pop()
        factorial = factorial * number

    return factorial


# MODULE 3: Main Program
def main():
    print("===================================")
    print(" FACTORIAL USING STACKS")
    print(" DATA STRUCTURES AND ALGORITHMS")
    print("===================================")

    try:
        n = int(input("Enter a non-negative integer: "))

        if n < 0:
            print("Error: Please enter a non-negative number.")

        else:
            forward_result = forward_stack(n)
            backward_result = backward_stack(n)

            print("\n---------- RESULTS ----------")
            print("Input Number:", n)
            print("Forward Stack Factorial:", forward_result)
            print("Backward Stack Factorial:", backward_result)
            print("-----------------------------")

    except ValueError:
        print("Invalid input! Please enter a whole number.")


# Execute the main program
if __name__ == "__main__":
    main()
