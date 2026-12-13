def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


# dictionary of functions
operations = {"+": add, "-": subtract, "*": multiply, "/": divide}


def call_calculator():
    n1 = None
    symbol = None
    should_continue = True

    while should_continue:
        if n1 == None:
            n1 = float(input("What's the first number? "))

        symbol = str(input("+\n-\n*\n/\nPick an operation: ")).strip()
        while symbol not in operations:
            symbol = str(input("Invalid operation. Try again: ")).strip()

        n2 = float(input("What's the second number? "))

        answer = operations[symbol](n1, n2)  # type: ignore

        print(f"{n1} {symbol} {n2} = {answer}")

        # Attempting to add 'exit' here to exit the program doesn't always work becuase there are nested while loops
        # This is seen when we initially choose 'y', then 'n', then 'exit' - it jumps to the outer loop as if 'y' were chosen w/ the original n1
        # TODO: Determine how to break out of nested loops and add 'exit' here to cleanly break out of the program
        choice = input(
            f"Type 'y' to continue calculating with {answer}, or 'n' to start a new calculation: "
        ).strip()
        while choice not in ["y", "n"]:
            choice = str(input("Invalid choice. Try again: ")).strip()

        if choice == "y":
            n1 = answer
        elif choice == "n":
            call_calculator()


call_calculator()
