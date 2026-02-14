#Declare a function named evens_and_odds . It takes a positive integer as parameter and it counts number of evens and odds in the number.
def evens_and_odds(num):
    evens = 0
    odds = 0
    for i in range(num+1):
        if i % 2 == 0:
            evens += 1
        else:
            odds  += 1
    print(f"The number of odds are {odds}.")
    print(f"The number of evens are {evens}.")

evens_and_odds(100)

#Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
def factorial(n):
    if n == 0 or n == 1:
        return 1
    result = 1
    for i in range(2,n+1):
        result *= i 
    return result

print(factorial(5))
print(factorial(0))

#Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(param):
    if param:
        return False
    else:
        return True

print(is_empty([]))        # Output: True
print(is_empty(""))        # Output: True
print(is_empty([1, 2]))    # Output: False
print(is_empty("Hello"))   # Output: False
print(is_empty({}))        # Output: True

#Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).
def calculate_mean(lst):
    if not lst:
        return None 
    return sum(lst)/len(lst)

print(calculate_mean([1, 2, 3, 4, 5]))

def calculate_median(lst):
    if not lst:
        return None
    
    sorted_lst = sorted(lst)
    n = len(sorted_lst)
    mid = n // 2

    if n % 2 == 0:
        return (sorted_lst[mid - 1]+sorted_lst[mid])/2
    else:
        return sorted_lst[mid]

print(calculate_median([1, 2, 3, 4, 5]))     # Output: 3
print(calculate_median([1, 2, 3, 4, 5, 6]))  # Output: 3.5

def calculate_mode(lst):
    if not lst:
        return None
    
    frequency = {}
    for item in lst:
        frequency[item] = frequency.get(item, 0) + 1
    
    max_count = max(frequency.values())
    modes = [key for key, value in frequency.items() if value == max_count]
    
    return modes[0] if len(modes) == 1 else modes

print(calculate_mode([1, 2, 2, 3, 4]))        # Output: 2
print(calculate_mode([1, 1, 2, 2, 3]))        # Output: [1, 2]

def calculate_range(lst):
    if not lst:
        return None
    return max(lst) - min(lst)

print(calculate_range([1, 2, 3, 4, 5]))  # Output: 4

def calculate_variance(lst):
    if not lst:
        return None
    
    mean = calculate_mean(lst)
    variance = sum((x - mean) ** 2 for x in lst) / len(lst)
    return variance

print(calculate_variance([1, 2, 3, 4, 5]))  # Output: 2.0

def calculate_std(lst):
    if not lst:
        return None
    
    variance = calculate_variance(lst)
    return variance ** 0.5

print(calculate_std([1, 2, 3, 4, 5]))  # Output: 1.4142135623730951

data = [10, 20, 30, 40, 50]

print(f"Mean: {calculate_mean(data)}")           # Mean: 30.0
print(f"Median: {calculate_median(data)}")       # Median: 30
print(f"Mode: {calculate_mode(data)}")           # Mode: [10, 20, 30, 40, 50]
print(f"Range: {calculate_range(data)}")         # Range: 40
print(f"Variance: {calculate_variance(data)}")   # Variance: 200.0
print(f"Std Dev: {calculate_std(data)}")         # Std Dev: 14.142135623730951
