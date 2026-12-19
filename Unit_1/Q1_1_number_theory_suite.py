# Name: M.Sai Neeraj
# Roll Number: RU-25-10760
# Unit: 1 - Python Fundamentals, Strings & Tuples
# Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite


def read_int(prompt, minimum=None, maximum=None):
    """Read input as str, explicitly cast it to int, and validate the range."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)  # explicit type casting: str -> int
        except ValueError:
            print(f"  '{raw}' is not a whole number. Please try again.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Please enter a number >= {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  Please enter a number <= {maximum}.")
            continue
        return value


def prime_factors(n):
    """Return the list of prime factors of n (n >= 2) using trial division."""
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def prime_option():
    """(a) Prime factors & prime check."""
    n = read_int("Enter an integer (>= 2): ", minimum=2)
    factors = prime_factors(n)
    print(f"Prime factors of {n}: {' x '.join(str(f) for f in factors)}")
    if len(factors) == 1:
        print(f"{n} is a PRIME number.")
    else:
        print(f"{n} is NOT a prime number.")


def armstrong_palindrome_option():
    """(b) Armstrong & palindrome verification."""
    n = read_int("Enter a non-negative integer: ", minimum=0)
    digits = str(n)  # int -> str casting
    power = len(digits)
    armstrong_sum = sum(int(d) ** power for d in digits)
    verdict = "an Armstrong number" if armstrong_sum == n else "NOT an Armstrong number"
    print(f"Sum of digits^{power} = {armstrong_sum}  ->  {n} is {verdict}.")
    reversed_digits = digits[::-1]
    verdict = "a palindrome" if digits == reversed_digits else "NOT a palindrome"
    print(f"Reversed = {reversed_digits}  ->  {n} is {verdict}.")


def gcd_lcm_option():
    """(c) GCD / LCM using the %, // and * operators (Euclid's algorithm)."""
    a = read_int("Enter first number (>= 1): ", minimum=1)
    b = read_int("Enter second number (>= 1): ", minimum=1)
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


def pyramid_option():
    """(d) Nested-loop numeric pyramid."""
    rows = read_int("Enter number of rows (1-9): ", minimum=1, maximum=9)
    print()
    for i in range(1, rows + 1):
        line = " " * (rows - i)
        for j in range(1, i + 1):          # ascending half
            line += str(j)
        for j in range(i - 1, 0, -1):      # descending half
            line += str(j)
        print(line)


def main():
    print("=== Number Theory & Pattern Suite ===")
    while True:
        print("\nMENU")
        print(" 1. Prime factors & prime check")
        print(" 2. Armstrong & palindrome check")
        print(" 3. GCD & LCM")
        print(" 4. Numeric pyramid pattern")
        print(" 0. Exit")
        choice = input("Enter your choice: ").strip()

        if choice not in ("0", "1", "2", "3", "4"):
            print("  Invalid choice! Please pick a number from the menu.")
            continue  # re-prompt without running anything

        if choice == "0":
            print("Thank you! Exiting...")
            break  # leave the menu loop
        elif choice == "1":
            prime_option()
        elif choice == "2":
            armstrong_palindrome_option()
        elif choice == "3":
            gcd_lcm_option()
        elif choice == "4":
            pyramid_option()


if __name__ == "__main__":
    main()
