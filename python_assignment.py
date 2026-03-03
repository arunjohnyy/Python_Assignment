# a)pattern

def print_pattern(n):
    print("\nPattern Output:\n")
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=" ")
        print()



#b)leap year
def check_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        print(f"\n{year} is a Leap Year.")
    else:
        print(f"\n{year} is NOT a Leap Year.")


#c) Factorial

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)




# a) Pattern
rows = int(input("Enter number of rows for pattern: "))
print_pattern(rows)

# b) Leap Year
year = int(input("\nEnter a year to check leap year: "))
check_leap_year(year)

# c) Factorial
num = int(input("\nEnter a number to find factorial: "))
print(f"\nFactorial of {num} is: {factorial(num)}")
