# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 2 - Python Collections, Modules & Functions
# Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit

# ---------- Global state (used to demonstrate scope) ----------
total_operations = 0          # global counter of operations executed
operations_log = []           # global list recording which operations ran
GLOBAL_LABEL = "I am a GLOBAL variable"


def track(op_name):
    """Increase the global counter. The 'global' keyword is needed to rebind it."""
    global total_operations
    total_operations += 1
    operations_log.append(op_name)  # mutating a list needs no 'global' keyword


# ---------- (a) Recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)


def recursive_sum(items):
    if not items:
        return 0
    return items[0] + recursive_sum(items[1:])


def binary_search(items, target, low, high):
    """Recursive binary search on a sorted list. Returns index or -1."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


# ---------- (b) Arguments and scope ----------
def calculate_price(price, discount_pct=10, tax_pct=18):
    """Default arguments: discount_pct and tax_pct are optional."""
    discounted = price * (1 - discount_pct / 100)
    return round(discounted * (1 + tax_pct / 100), 2)


def read_global():
    return GLOBAL_LABEL  # reading a global needs no keyword


def shadow_global():
    GLOBAL_LABEL = "I am a LOCAL variable with the same name"  # shadows the global
    return GLOBAL_LABEL


# ---------- Input helpers ----------
def read_int(prompt, minimum, maximum):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if minimum <= value <= maximum:
            return value
        print(f"  Enter a value between {minimum} and {maximum}.")


def read_number_list(prompt):
    while True:
        raw = input(prompt).replace(",", " ").split()
        if not raw:
            print("  Please enter at least one number.")
            continue
        try:
            return [int(x) for x in raw]
        except ValueError:
            print("  Only whole numbers separated by spaces or commas, please.")


# ---------- Menu handlers ----------
def run_fibonacci():
    track("fibonacci")
    n = read_int("How many Fibonacci terms (1-20)? ", 1, 20)
    print("Series:", [fibonacci(i) for i in range(n)])


def run_factorial():
    track("factorial")
    n = read_int("Enter n (0-100): ", 0, 100)
    print(f"{n}! = {factorial(n)}")


def run_list_sum():
    track("recursive_sum")
    numbers = read_number_list("Enter numbers: ")
    print(f"Recursive sum of {numbers} = {recursive_sum(numbers)}")


def run_binary_search():
    track("binary_search")
    numbers = sorted(read_number_list("Enter numbers (will be sorted): "))
    target = read_int("Number to search for: ", -10**9, 10**9)
    index = binary_search(numbers, target, 0, len(numbers) - 1)
    print(f"Sorted list: {numbers}")
    print(f"{target} found at index {index}." if index != -1 else f"{target} not found in the list.")


def run_arguments_scope():
    track("arguments_and_scope")
    print("\n-- Default & keyword arguments (calculate_price) --")
    print("calculate_price(1000)                          ->", calculate_price(1000))
    print("calculate_price(1000, 20)                      ->", calculate_price(1000, 20))
    print("calculate_price(1000, tax_pct=5)               ->", calculate_price(1000, tax_pct=5))
    print("calculate_price(tax_pct=12, price=1000, discount_pct=0) ->",
          calculate_price(tax_pct=12, price=1000, discount_pct=0))

    print("\n-- Local vs global scope --")
    print("Inside read_global()  :", read_global())
    print("Inside shadow_global():", shadow_global())
    print("Global after both calls:", GLOBAL_LABEL, "(unchanged)")
    print(f"total_operations (global, changed via 'global' keyword): {total_operations}")


def run_pipeline():
    track("data_pipeline")
    numbers = read_number_list("Enter numbers (negatives allowed): ")
    cleaned = list(filter(lambda x: x >= 0, numbers))                 # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, cleaned))               # keep evens
    discounted = list(map(lambda x: round(x * 0.90, 2), evens))       # 10% discount
    squared = list(map(lambda x: x ** 2, evens))                      # squares
    print(f"Original           : {numbers}")
    print(f"After removing negatives: {cleaned}")
    print(f"Even numbers       : {evens}")
    print(f"10% discounted     : {discounted}")
    print(f"Squared            : {squared}")


def show_operations():
    print(f"\nTotal operations executed so far: {total_operations}")
    for i, name in enumerate(operations_log, start=1):
        print(f"  {i}. {name}")


def main():
    actions = {
        "1": run_fibonacci,
        "2": run_factorial,
        "3": run_list_sum,
        "4": run_binary_search,
        "5": run_arguments_scope,
        "6": run_pipeline,
        "7": show_operations,
    }
    print("=== Functional Data Pipeline & Recursive Toolkit ===")
    while True:
        print("\nMENU")
        print(" 1. Fibonacci series (recursive)")
        print(" 2. Factorial (recursive)")
        print(" 3. List sum (recursive)")
        print(" 4. Binary search (recursive)")
        print(" 5. Default/keyword arguments & scope demo")
        print(" 6. Data pipeline (lambda + filter + map)")
        print(" 7. Show total operations executed")
        print(" 0. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "0":
            print(f"Goodbye! Total operations executed: {total_operations}")
            break
        action = actions.get(choice)
        if action is None:
            print("  Invalid choice. Try again.")
            continue
        action()


if __name__ == "__main__":
    main()
